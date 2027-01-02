# Site Sync — how the fleet numbers stay true

**The failure this fixes (Jan 1, 2027):** `static/counts.json` was generated
once on Dec 28, 2026 and never re-run. The homepage kept showing
78 live / 85 in review / 149 listings while the real fleet moved to
151 live / 12 in review. There was no mechanism — only a one-time pass.

**The mechanism:** `tools/sync_site_counts.py` (stdlib only, no credential)

1. Probes the public Play Store listing for every package in
   `apps/apps_data.json` — HTTP 200 = live in production, HTTP 404 = in
   review / not yet public, anything else aborts the run before any write.
   (On Jan 1, 2027 this probe reproduced the Play Console read exactly:
   151 production / 12 in review.)
2. Rewrites the per-app badges in `apps/apps_data.json` to match
   (`LIVE ON GOOGLE PLAY` / `IN REVIEW ON GOOGLE PLAY`). For apps whose
   subtitle and description are both the exact boilerplate
   "<Name> — live on Google Play from Sovereign Developers.", it also swaps
   that boilerplate's state phrase to match the probe (both directions);
   hand-written copy is never touched.
3. Rewrites `static/counts.json` from the probe plus the Console reference
   in `tools/console_reference.json` — Console totals come from a verified
   Play Console read because the Play Developer API has no global
   list-all endpoint. **When a fresher Console read is taken, update that
   one small file** (value, as_of, console_read) and the next sync
   republishes it.
4. Regenerates `index.html` (`tools/build_index.py`) and the app pages,
   sitemap, llms.txt and feed.xml (`tools/build_pages.py`).
5. With `--publish`: pushes the change set (computed against the last
   published tree, tracked in `refs/site-sync/published`) onto the current
   GitHub main via the Git Data API (ghj), preserving unrelated paths from
   other lanes' commits (the SEO regenerator also lands on main), and
   verifying every changed file's blob SHA in the new tree before moving
   the ref.

**Cadence:** the scheduled job `site-fleet-sync-daily` (app-pipeline goal)
runs it with `--publish` every morning ~06:15 America/New_York and verifies
the live homepage afterwards. A run that changes nothing files nothing.

**Manual run:**

```
python3 tools/sync_site_counts.py            # update working tree only
python3 tools/sync_site_counts.py --publish  # update + commit + push
```

**Deeper check (optional):** `tools/sync_play_counts.py` on Ninja still
produces full Play Developer API track diagnostics (its service-account key
lives at `C:\pipe\resources\play-api\` on Ninja). The store probe above is
the standing public-numbers basis; the API script is the audit path.
