#!/usr/bin/env python3
"""
F-7 Auto-Sync Play Counts Generator for sovereigndevelopers.org
Pulls LIVE Google Play Android Publisher v3 API track state using the
official service-account key AND verifies live public Play Store HTTP 200
availability across every API-registered package, writing one canonical
single-source JSON file: E:\\neon-site\\sovereigndevelopers-site\\static\\counts.json.

Strict separation of bases (NEVER blended):
  1. live_in_production       : API production track active AND public Play Store HTTP 200
  2. in_review_or_unreleased  : API production track uploaded, public Play Store HTTP 404
  3. api_production_registered: Total packages accessible in Play Developer API v3 production track
  4. site_catalog_profiled    : Apps currently profiled in apps/apps_data.json detail pages
  5. console_total_listings   : Play Console active-listings reference (Console-only; API v3 has no list-all endpoint)

If Play Developer API auth/query fails completely, exits non-zero with exact error (WALL — never silent fallback).
"""
import concurrent.futures
import datetime
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from google.oauth2 import service_account
from google.auth.transport.requests import Request

KEY_PATH = Path(r"C:\pipe\resources\play-api\play-publisher-key.json")
SITE_DIR = Path(r"E:\neon-site\sovereigndevelopers-site")
APPS_DATA = SITE_DIR / "apps" / "apps_data.json"
MANIFEST_PATH = Path(r"C:\pipe\outbox\CONSOLE-FLIP-READY-MANIFEST.json")
OUT_PATH = SITE_DIR / "static" / "counts.json"
SCOPES = ["https://www.googleapis.com/auth/androidpublisher"]

# Verified Play Console active-listings reference (Play Developer API v3 does not expose a global Console list endpoint)
CONSOLE_TOTAL_LISTINGS_REF = 149
CONSOLE_TOTAL_LISTINGS_AS_OF = "Dec 27, 2026"


def get_access_token():
    if not KEY_PATH.exists():
        raise FileNotFoundError(f"WALL: Play Publisher service-account key not found at {KEY_PATH}")
    creds = service_account.Credentials.from_service_account_file(str(KEY_PATH), scopes=SCOPES)
    creds.refresh(Request())
    return creds.token, creds.service_account_email


def collect_known_packages():
    pkgs = set()
    catalog_count = 0
    if APPS_DATA.exists():
        data = json.loads(APPS_DATA.read_text(encoding="utf-8"))
        rows = data if isinstance(data, list) else data.get("apps", [])
        catalog_count = len(rows)
        for item in rows:
            pkg = item.get("packageName") or item.get("package") or item.get("pkg")
            if not pkg:
                pl = item.get("playLink") or ""
                if "id=" in pl:
                    pkg = pl.split("id=")[1].split("&")[0].strip()
            if pkg:
                pkgs.add(pkg)
    if MANIFEST_PATH.exists():
        m = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        if isinstance(m, list):
            for x in m:
                if isinstance(x, dict) and x.get("package"):
                    pkgs.add(x["package"])
        elif isinstance(m, dict):
            for k in ("packages", "apps", "items"):
                if isinstance(m.get(k), list):
                    for x in m[k]:
                        if isinstance(x, str):
                            pkgs.add(x)
                        elif isinstance(x, dict):
                            p = x.get("package") or x.get("packageName") or x.get("pkg")
                            if p:
                                pkgs.add(p)
    return sorted(pkgs), catalog_count


def api_req(method, url, token, body=None, retries=4):
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    data = json.dumps(body).encode("utf-8") if body is not None else None
    last = (0, "unknown")
    for attempt in range(retries):
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=15) as r:
                raw = r.read().decode("utf-8", errors="replace")
                return r.status, (json.loads(raw) if raw.strip() else {})
        except urllib.error.HTTPError as e:
            body_txt = e.read().decode("utf-8", errors="replace")
            last = (e.code, body_txt)
            if e.code in (429, 500, 502, 503, 504) and attempt < retries - 1:
                time.sleep(0.8 * (2 ** attempt))
                continue
            return last
        except Exception as e:
            last = (0, str(e))
            if attempt < retries - 1:
                time.sleep(0.8 * (2 ** attempt))
                continue
            return last
    return last


def inspect_play_api_package(pkg, token):
    base = f"https://androidpublisher.googleapis.com/androidpublisher/v3/applications/{pkg}/edits"
    st, res = api_req("POST", base, token, {})
    if st != 200 or not isinstance(res, dict) or "id" not in res:
        return {"package": pkg, "api_ok": False, "api_status": st, "error": str(res)[:240]}
    eid = res["id"]
    try:
        tst, tres = api_req("GET", f"{base}/{eid}/tracks", token)
        if tst != 200 or not isinstance(tres, dict):
            return {"package": pkg, "api_ok": False, "api_status": tst, "error": str(tres)[:240]}
        tracks = {}
        for tr in tres.get("tracks", []):
            tname = tr.get("track")
            rels = []
            for rel in tr.get("releases", []):
                rels.append({
                    "status": rel.get("status"),
                    "versionCodes": rel.get("versionCodes", []),
                    "name": rel.get("name"),
                })
            tracks[tname] = rels
        return {"package": pkg, "api_ok": True, "tracks": tracks}
    finally:
        api_req("DELETE", f"{base}/{eid}", token)


def check_public_play_store(pkg):
    url = f"https://play.google.com/store/apps/details?id={pkg}&hl=en&gl=US"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"})
    try:
        with urllib.request.urlopen(req, timeout=12) as r:
            return pkg, r.status
    except urllib.error.HTTPError as e:
        return pkg, e.code
    except Exception as e:
        return pkg, str(e)


def main():
    try:
        token, email = get_access_token()
    except Exception as e:
        print(f"WALL: Play Developer API authentication failed: {e}", file=sys.stderr)
        sys.exit(2)

    pkgs, catalog_count = collect_known_packages()
    print(f"AUTH OK ({email}) | Querying {len(pkgs)} packages via Android Publisher v3 API...")

    api_results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(inspect_play_api_package, p, token) for p in pkgs]
        for f in concurrent.futures.as_completed(futs):
            api_results.append(f.result())

    api_ok_rows = [r for r in api_results if r.get("api_ok")]
    api_err_rows = [r for r in api_results if not r.get("api_ok")]

    if not api_ok_rows:
        print(f"WALL: 0/{len(pkgs)} packages succeeded against Play Developer API. Sample error: {api_err_rows[:3]}", file=sys.stderr)
        sys.exit(3)

    prod_track_pkgs = []
    draft_only_pkgs = []
    halted_only_pkgs = []
    other_track_only_pkgs = []

    for r in api_ok_rows:
        pkg = r["package"]
        prod_rels = r["tracks"].get("production", [])
        statuses = [rel.get("status") for rel in prod_rels]
        if "completed" in statuses or "inProgress" in statuses:
            prod_track_pkgs.append(pkg)
        elif "draft" in statuses:
            draft_only_pkgs.append(pkg)
        elif "halted" in statuses:
            halted_only_pkgs.append(pkg)
        else:
            other_track_only_pkgs.append(pkg)

    prod_track_pkgs.sort()
    print(f"Play API v3 OK: {len(api_ok_rows)}/{len(pkgs)} accessible | production-track active={len(prod_track_pkgs)}")
    print("Verifying live public Play Store HTTP 200 status across production-track packages...")

    with concurrent.futures.ThreadPoolExecutor(max_workers=20) as ex:
        store_checks = dict(ex.map(check_public_play_store, prod_track_pkgs))

    live_public_pkgs = sorted([p for p in prod_track_pkgs if store_checks.get(p) == 200])
    pending_review_pkgs = sorted([p for p in prod_track_pkgs if store_checks.get(p) == 404])
    store_other = {p: store_checks[p] for p in prod_track_pkgs if store_checks.get(p) not in (200, 404)}

    now = datetime.datetime.now(datetime.timezone.utc)
    iso_now = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    date_label = now.strftime("%b %d, %Y").replace(" 0", " ")

    payload = {
        "schema_version": "2.0",
        "generated_at_utc": iso_now,
        "date_label": date_label,
        "generator": "tools/sync_play_counts.py",
        "source_key_email": email,
        "api_sync_live": True,
        "counts": {
            "live_in_production": {
                "value": len(live_public_pkgs),
                "basis": "Google Play Android Publisher v3 API production track active AND public Play Store HTTP 200 verified live",
                "as_of": date_label,
                "source": "Play Developer API v3 + Play Store public listing verification",
            },
            "in_review": {
                "value": len(pending_review_pkgs),
                "basis": "Google Play Android Publisher v3 API production track uploaded, public Play Store HTTP 404 (pending review / not yet public)",
                "as_of": date_label,
                "source": "Play Developer API v3 + Play Store public listing verification",
            },
            "api_production_registered": {
                "value": len(prod_track_pkgs),
                "basis": "Total packages accessible on Google Play Android Publisher v3 API production track (live + in review)",
                "as_of": date_label,
                "source": "Play Developer API v3 edits/tracks",
            },
            "site_catalog_profiled": {
                "value": catalog_count,
                "basis": "Apps with full detail cards profiled in apps/apps_data.json on sovereigndevelopers.org",
                "as_of": date_label,
                "source": "apps/apps_data.json",
            },
            "console_total_listings": {
                "value": CONSOLE_TOTAL_LISTINGS_REF,
                "basis": "Google Play Console active-listings total (Play Console UI metric; API v3 has no global list-all endpoint)",
                "as_of": CONSOLE_TOTAL_LISTINGS_AS_OF,
                "source": "Play Console verified read (Dec 27, 2026)",
            },
        },
        "api_diagnostics": {
            "total_manifest_packages_queried": len(pkgs),
            "api_200_accessible": len(api_ok_rows),
            "api_errors_count": len(api_err_rows),
            "api_production_active": len(prod_track_pkgs),
            "api_production_draft_only": len(draft_only_pkgs),
            "api_production_halted_only": len(halted_only_pkgs),
            "api_non_production_tracks_only": len(other_track_only_pkgs),
            "store_http_200_live": len(live_public_pkgs),
            "store_http_404_pending": len(pending_review_pkgs),
            "store_http_other": store_other,
            "api_errors": api_err_rows,
        },
        "live_public_packages": live_public_pkgs,
        "pending_review_packages": pending_review_pkgs,
    }

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"WROTE {OUT_PATH}")
    print(json.dumps(payload["counts"], indent=2))


if __name__ == "__main__":
    main()
