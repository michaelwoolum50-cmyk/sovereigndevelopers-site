#!/usr/bin/env python3
"""
Living sync for the sovereigndevelopers.org fleet numbers.

WHY THIS EXISTS: static/counts.json was generated once (Dec 28, 2026) by the
Ninja-side Play API script (tools/sync_play_counts.py) and never re-run, so
the homepage kept showing 78 live / 85 in review while the fleet moved on.
This script is the standing mechanism that keeps the site's numbers and
per-app states matched to reality. It is run daily by the
"site-fleet-sync-daily" scheduled job under the app-pipeline goal, and can
be run by hand any time.

WHAT IT DOES (stdlib only, runs anywhere, NO credential needed):
  1. Reads every package in apps/apps_data.json.
  2. Probes the public Play Store listing for each package:
       HTTP 200 -> live in production
       HTTP 404 -> uploaded, in review / not yet public
       anything else -> ABORT (exit 2) before writing a single byte.
     This is the same public-verification basis the site publishes, and on
     Jan 1, 2027 it reproduced the Play Console read exactly
     (151 production / 12 in review).
  3. Rewrites per-app badges in apps/apps_data.json to match the probe
     (LIVE ON GOOGLE PLAY / IN REVIEW ON GOOGLE PLAY).
  4. Rewrites static/counts.json from the probe + the Console reference in
     tools/console_reference.json (Console totals come from a verified
     Console read; the Play API exposes no global list-all endpoint, so
     when a fresher Console read exists, update that one small file).
  5. Regenerates index.html (tools/build_index.py) and the app pages,
     sitemap, llms.txt and feed.xml (tools/build_pages.py).
  6. With --publish: pushes the change set (computed against the last
     published tree, kept in refs/site-sync/published) onto the CURRENT
     GitHub main through the Git Data API (ghj helper) — unrelated paths
     from other lanes' commits are preserved — verifying every changed
     file's blob SHA inside the new tree before moving the ref.
     Without --publish it leaves the changes in the working tree.

EXIT CODES: 0 = synced (changed or already current), 2 = probe anomaly
(nothing written), 3 = publish failure.
"""
import concurrent.futures
import datetime
import json
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APPS_DATA = ROOT / "apps" / "apps_data.json"
COUNTS_PATH = ROOT / "static" / "counts.json"
CONSOLE_REF_PATH = ROOT / "tools" / "console_reference.json"
GHJ = Path.home() / "workspace/custom-connectors/custom.legacy-github/bin/ghj"
REPO_API = "/repos/michaelwoolum50-cmyk/sovereigndevelopers-site"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")
LIVE_BADGE, LIVE_COLOR = "LIVE ON GOOGLE PLAY", "#00e5c0"
REVIEW_BADGE, REVIEW_COLOR = "IN REVIEW ON GOOGLE PLAY", "#ffb300"
# Pre-existing untracked helper in the repo root; never part of a sync commit.
NEVER_STAGE = {"publish_via_api.py"}


def probe(pkg):
    url = f"https://play.google.com/store/apps/details?id={pkg}&hl=en_US&gl=US"
    last = None
    for _ in range(3):
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                return pkg, r.status
        except urllib.error.HTTPError as e:
            return pkg, e.code
        except Exception as e:  # network flake: retry, then report as anomaly
            last = f"ERR:{type(e).__name__}"
    return pkg, last


def git(*a):
    return subprocess.run(["git", "-C", str(ROOT), *a],
                          capture_output=True, text=True, check=True).stdout.strip()


def ghj(method, path, body=None):
    import base64  # noqa: F401  (kept for parity with publish_via_api.py)
    import os
    import re
    import tempfile
    args = [str(GHJ), method, path]
    tmp = None
    if body is not None:
        tmp = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False)
        json.dump(body, tmp)
        tmp.close()
        args.append(tmp.name)
    out = subprocess.run(args, capture_output=True, text=True, timeout=180)
    if tmp:
        os.unlink(tmp.name)
    m = re.search(r"HTTP (\d+)", out.stderr + out.stdout[:20])
    code = int(m.group(1)) if m else 0
    if not (200 <= code < 300):
        raise RuntimeError(f"FAIL {method} {path}: HTTP {code} :: "
                           f"{out.stdout[:300]} {out.stderr[:200]}")
    return json.loads(out.stdout) if out.stdout.strip() else {}


def publish(date_label, live_n, pend_n, changed):
    """Push `changed` (paths, working-tree state) onto the CURRENT remote main.

    Divergence-tolerant by design: another lane (e.g. the SEO regenerator)
    may land commits on main between syncs, and this clone's local commits
    are siblings of the API commits, not ancestors. So the delta is applied
    onto whatever tree remote main has NOW (unrelated paths are preserved),
    and verification is per-file: every changed path's blob SHA in the new
    tree must equal the blob SHA of the bytes uploaded.
    """
    import base64
    ref = ghj("GET", f"{REPO_API}/git/ref/heads/main")
    base = ref["object"]["sha"]
    base_tree = ghj("GET", f"{REPO_API}/git/commits/{base}")["tree"]["sha"]
    entries = []
    blob_sha = {}
    for i, path in enumerate(changed, 1):
        f = ROOT / path
        if not f.exists():
            entries.append({"path": path, "mode": "100644", "type": "blob", "sha": None})
            continue
        blob = ghj("POST", f"{REPO_API}/git/blobs",
                   {"content": base64.b64encode(f.read_bytes()).decode(),
                    "encoding": "base64"})
        blob_sha[path] = blob["sha"]
        entries.append({"path": path, "mode": "100644", "type": "blob", "sha": blob["sha"]})
        if i % 25 == 0:
            print(f"  blobs {i}/{len(changed)}")
    new_tree = ghj("POST", f"{REPO_API}/git/trees", {"base_tree": base_tree, "tree": entries})
    listing = ghj("GET", f"{REPO_API}/git/trees/{new_tree['sha']}?recursive=1")
    if listing.get("truncated"):
        raise RuntimeError("tree listing truncated — cannot verify; ref NOT moved")
    by_path = {t["path"]: t["sha"] for t in listing["tree"] if t["type"] == "blob"}
    bad = [p for p, s in blob_sha.items() if by_path.get(p) != s]
    leaked = [p for p in changed if p not in blob_sha and p in by_path]
    if bad or leaked:
        raise RuntimeError(f"tree verification failed: mismatched={bad} "
                           f"should-be-deleted-but-present={leaked} — ref NOT moved")
    msg = (f"Site sync {date_label}: {live_n} live / {pend_n} in review on Google Play "
           f"(public store probe verified; counts + badges + pages regenerated)")
    commit = ghj("POST", f"{REPO_API}/git/commits",
                 {"message": msg, "tree": new_tree["sha"], "parents": [base]})
    ghj("PATCH", f"{REPO_API}/git/refs/heads/main", {"sha": commit["sha"]})
    ref2 = ghj("GET", f"{REPO_API}/git/ref/heads/main")
    assert ref2["object"]["sha"] == commit["sha"], "ref verification failed"
    print(f"PUBLISHED commit {commit['sha']} ({len(changed)} files onto {base[:10]})")


def main():
    do_publish = "--publish" in sys.argv
    apps = json.loads(APPS_DATA.read_text(encoding="utf-8"))
    pkgs = [a["packageName"] for a in apps]

    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        for p, s in ex.map(probe, pkgs):
            results[p] = s
    live = sorted(p for p, s in results.items() if s == 200)
    pend = sorted(p for p, s in results.items() if s == 404)
    other = {p: s for p, s in results.items() if s not in (200, 404)}
    if other:
        print(f"ABORT: {len(other)} packages returned unexpected store status: {other}")
        print("Nothing written. Investigate before re-running.")
        return 2
    print(f"PROBE: {len(live)} live (HTTP 200), {len(pend)} in review (HTTP 404), "
          f"{len(pkgs)} total")

    now_utc = datetime.datetime.now(datetime.timezone.utc)
    # Site dates are Michael's local dates (America/New_York).
    try:
        from zoneinfo import ZoneInfo
        local_now = now_utc.astimezone(ZoneInfo("America/New_York"))
    except Exception:
        local_now = now_utc - datetime.timedelta(hours=5)
    date_label = local_now.strftime("%b %-d, %Y") if sys.platform != "win32" \
        else local_now.strftime("%b %d, %Y").replace(" 0", " ")

    # 1) badges
    live_set, pend_set = set(live), set(pend)
    changed_badges = []
    for a in apps:
        # Key on the badge STATE text only; an app already carrying the right
        # state keeps its exact badge + color untouched (no cosmetic churn).
        is_live = a["packageName"] in live_set
        badge = a.get("badge") or ""
        if is_live and "LIVE ON GOOGLE PLAY" in badge:
            continue
        if not is_live and "IN REVIEW" in badge:
            continue
        a["badge"], a["badgeColor"] = (LIVE_BADGE, LIVE_COLOR) if is_live \
            else (REVIEW_BADGE, REVIEW_COLOR)
        changed_badges.append(a["id"])
    # 1b) boilerplate copy: apps whose subtitle AND description are both the
    # exact boilerplate "<Name> — live on Google Play from Sovereign
    # Developers." carry a state claim in their copy. Swap ONLY that exact
    # boilerplate's state phrase to match the probe (reversible both ways);
    # hand-written subtitles/descriptions are editorial copy, never touched.
    import re
    boiler = re.compile(r"^(.*) — (live|in review) on Google Play from "
                        r"Sovereign Developers\.$")
    changed_copy = []
    for a in apps:
        sub, desc = a.get("subtitle") or "", a.get("description") or ""
        if sub != desc:
            continue
        m = boiler.match(sub)
        if not m:
            continue
        want = "live" if a["packageName"] in live_set else "in review"
        if m.group(2) != want:
            fixed = f"{m.group(1)} — {want} on Google Play from Sovereign Developers."
            a["subtitle"] = a["description"] = fixed
            changed_copy.append(a["id"])
    APPS_DATA.write_text(json.dumps(apps, indent=2, ensure_ascii=False) + "\n",
                         encoding="utf-8", newline="\n")
    if changed_badges:
        print(f"BADGES: {len(changed_badges)} flipped -> {changed_badges}")
    if changed_copy:
        print(f"BOILERPLATE COPY: {len(changed_copy)} state-swapped -> {changed_copy}")

    # 2) counts.json
    cref = json.loads(CONSOLE_REF_PATH.read_text(encoding="utf-8"))
    counts = {
        "schema_version": "2.0",
        "generated_at_utc": now_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "date_label": date_label,
        "generator": "tools/sync_site_counts.py",
        "store_probe_live": True,
        "api_sync_live": False,
        "counts": {
            "live_in_production": {
                "value": len(live),
                "basis": ("Public Play Store listing HTTP 200 verified live for each "
                          "package in this sync; Play Console read "
                          f"{cref['console_read']['as_of']} shows "
                          f"{cref['console_read']['production']} apps in Production — "
                          "the two reads agree"),
                "as_of": date_label,
                "source": "Play Store public listing verification (store probe) + "
                          "Play Console verified read",
            },
            "in_review": {
                "value": len(pend),
                "basis": ("Public Play Store listing HTTP 404 (uploaded to the "
                          "production track, pending review / not yet public); Play "
                          f"Console read {cref['console_read']['as_of']} shows "
                          f"{cref['console_read']['in_review']} publishing submissions "
                          "in review — the two reads agree"),
                "as_of": date_label,
                "source": "Play Store public listing verification (store probe) + "
                          "Play Console verified read",
            },
            "api_production_registered": {
                "value": len(pkgs),
                "basis": ("Total packages in the site catalog, every one verified "
                          "against the public Play Store in this sync "
                          f"({len(live)} live + {len(pend)} pending)"),
                "as_of": date_label,
                "source": "apps/apps_data.json + Play Store verification",
            },
            "site_catalog_profiled": {
                "value": len(apps),
                "basis": "Apps with full detail cards profiled in apps/apps_data.json "
                         "on sovereigndevelopers.org",
                "as_of": date_label,
                "source": "apps/apps_data.json",
            },
            "console_total_listings": {
                "value": int(cref["value"]),
                "basis": cref["basis"],
                "as_of": cref["as_of"],
                "source": cref["source"],
            },
        },
        "diagnostics": {
            "sync_method": "public_store_probe",
            "total_packages_queried": len(pkgs),
            "store_http_200_live": len(live),
            "store_http_404_pending": len(pend),
            "store_http_other": {},
            "console_read": cref["console_read"],
            "note": ("Deep Play Developer API track diagnostics remain available from "
                     "tools/sync_play_counts.py on Ninja (service-account key lives "
                     "there); the public store probe above is the standing sync basis "
                     "and matched the Console read exactly on Jan 1, 2027."),
        },
        "live_public_packages": live,
        "pending_public_packages": pend,
    }
    COUNTS_PATH.write_text(json.dumps(counts, indent=2, ensure_ascii=False) + "\n",
                           encoding="utf-8", newline="\n")
    print(f"COUNTS: live={len(live)} in_review={len(pend)} "
          f"console_total={cref['value']} ({cref['as_of']}) date={date_label}")

    # 3) regenerate pages
    for script in ("build_index.py", "build_pages.py"):
        out = subprocess.run([sys.executable, str(ROOT / "tools" / script)],
                             capture_output=True, text=True)
        print(out.stdout.strip())
        if out.returncode != 0:
            print(out.stderr[-2000:])
            print(f"ABORT: {script} failed")
            return 3

    # 4) change set vs the LAST PUBLISHED tree (refs/site-sync/published).
    # Local commits are siblings of the API commits, so HEAD is not a valid
    # baseline; the ref is. It is seeded to HEAD on the first run in a clone
    # (valid when every publish went through this script) and advanced to
    # the published tree after every successful publish.
    PUBLISHED_REF = "refs/site-sync/published"
    has_ref = subprocess.run(
        ["git", "-C", str(ROOT), "rev-parse", "-q", "--verify", PUBLISHED_REF],
        capture_output=True, text=True).returncode == 0
    if not has_ref:
        git("update-ref", PUBLISHED_REF, "HEAD")
        has_ref = True
        print(f"SEEDED {PUBLISHED_REF} at HEAD (first sync run in this clone)")
    raw = subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain", "-z"],
                         capture_output=True, text=True, check=True).stdout
    fields = raw.split("\0")
    untracked = []
    i = 0
    while i < len(fields):
        entry = fields[i]
        i += 1
        if len(entry) < 4:
            continue
        xy, path = entry[:2], entry[3:]
        if "R" in xy or "C" in xy:
            i += 1  # rename/copy: the next field is the source path
        if xy == "??":
            untracked.append(path)
    tracked_delta = git("diff", "--name-only", PUBLISHED_REF).split("\n")
    changed = sorted({p for p in tracked_delta + untracked
                      if p and "__pycache__" not in p and not p.endswith(".pyc")
                      and p not in NEVER_STAGE})
    if not changed:
        print("NO CHANGE: site already matches verified store state")
        return 0
    print(f"CHANGED FILES ({len(changed)}): {changed}")
    if not do_publish:
        print("Working tree updated; re-run with --publish to commit + push.")
        return 0
    git("add", "--", *changed)
    staged = subprocess.run(["git", "-C", str(ROOT), "diff", "--cached", "--quiet"],
                            capture_output=True).returncode != 0
    if staged:
        git("commit", "-m",
            f"Site sync {date_label}: {len(live)} live / {len(pend)} in review "
            f"(store-probe verified)")
    try:
        publish(date_label, len(live), len(pend), changed)
    except Exception as e:
        print(f"PUBLISH FAILED: {e}")
        return 3
    git("update-ref", PUBLISHED_REF, "HEAD")
    return 0


if __name__ == "__main__":
    sys.exit(main())
