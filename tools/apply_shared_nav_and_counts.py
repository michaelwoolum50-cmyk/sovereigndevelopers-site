#!/usr/bin/env python3
"""Update F-4 shared flagship top nav (SWEAT, iBOT, YouTube, ACI + WHOP, $HOPE) and
F-7 single-source counts (from static/counts.json) across /apps/index.html,
all 74 /apps/<slug>/index.html via build_pages.py, and policy/error pages.
"""
import json, re
from pathlib import Path

REPO = Path(r"E:\neon-site\sovereigndevelopers-site")
counts_doc = json.loads((REPO / "static" / "counts.json").read_text(encoding="utf-8"))
c = counts_doc["counts"]
LIVE_PROD = int(c["live_in_production"]["value"])
IN_REVIEW = int(c["in_review"]["value"])
CONSOLE_TOTAL = int(c["console_total_listings"]["value"])
SITE_PROFILED = int(c["site_catalog_profiled"]["value"])
DATE_LABEL = counts_doc["date_label"]

SHARED_NAV_CSS = """
.sd-header{position:sticky;top:0;z-index:120;background:rgba(3,5,10,0.94);backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);border-bottom:1px solid rgba(255,255,255,0.09);font-family:Inter,system-ui,-apple-system,sans-serif}
.sd-header-inner{max-width:1380px;margin:0 auto;padding:10px 18px;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}
.sd-brand{display:inline-flex;align-items:center;gap:9px;text-decoration:none;padding:5px 10px 5px 5px;border-radius:11px;border:1px solid rgba(0,240,216,0.24);background:rgba(0,240,216,0.05);color:#fff;font-weight:800;letter-spacing:0.08em;font-size:0.88rem;flex-shrink:0}
.sd-brand-mark{width:30px;height:30px;border-radius:8px;background:linear-gradient(135deg,#091326,#0f253d);border:1px solid rgba(0,240,216,0.5);display:grid;place-items:center}
.sd-flagships{display:flex;align-items:center;gap:7px}
.sd-door{display:inline-flex;align-items:center;justify-content:center;min-height:36px;padding:6px 13px;border-radius:10px;font-size:0.78rem;font-weight:700;letter-spacing:0.04em;text-decoration:none;border:1px solid rgba(255,255,255,0.16);white-space:nowrap}
.sd-door-sweat{background:rgba(255,77,46,0.16);border-color:rgba(255,77,46,0.5);color:#ffc1b3}
.sd-door-ibot{background:rgba(0,240,216,0.14);border-color:rgba(0,240,216,0.48);color:#9bfef3}
.sd-door-yt{background:rgba(255,30,86,0.18);border-color:rgba(255,30,86,0.52);color:#ffb5c7}
.sd-door-aci{background:rgba(245,197,66,0.16);border-color:rgba(245,197,66,0.5);color:#fde68a}
.sd-actions{display:flex;align-items:center;gap:7px;flex-shrink:0}
.sd-btn{display:inline-flex;align-items:center;justify-content:center;min-height:36px;padding:6px 14px;border-radius:10px;font-size:0.78rem;font-weight:800;text-decoration:none;white-space:nowrap}
.sd-btn-whop{background:linear-gradient(135deg,#0ea5e9,#00f0d8);color:#030712}
.sd-btn-hope{background:linear-gradient(135deg,#f5c542,#ff9a2e);color:#090602}
@media(max-width:900px){.sd-header-inner{padding:8px 12px}.sd-flagships{order:3;width:100%;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px}.sd-door{padding:6px 4px;font-size:0.74rem;min-height:34px}}
"""

SHARED_NAV_HTML = """<!-- F-4 SHARED FLAGSHIP HEADER -->
<header class="sd-header">
  <div class="sd-header-inner">
    <a href="/" class="sd-brand" aria-label="Sovereign Developers Home">
      <span class="sd-brand-mark" aria-hidden="true"><svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M18.178 8c5.096 0 5.096 8 0 8-5.095 0-7.133-8-12.739-8-4.585 0-4.585 8 0 8 5.606 0 7.644-8 12.74-8z" stroke="#00f0d8" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
      <span>SOVEREIGN</span>
    </a>
    <nav class="sd-flagships" aria-label="Flagship doors">
      <a href="/#coming-soon" class="sd-door sd-door-sweat">SWEAT</a>
      <a href="https://play.google.com/store/apps/details?id=com.base6a110c4a0e2c0b52f6e01e32.app" target="_blank" rel="noopener" class="sd-door sd-door-ibot">iBOT</a>
      <a href="https://www.youtube.com/@sovereignibot" target="_blank" rel="noopener" class="sd-door sd-door-yt">YouTube</a>
      <a href="/aci-demo/" class="sd-door sd-door-aci">ACI</a>
    </nav>
    <div class="sd-actions" role="group" aria-label="Whop and HOPE doors">
      <a href="https://whop.com/sovereigndevelopers" target="_blank" rel="noopener" class="sd-btn sd-btn-whop">WHOP</a>
      <a href="https://pump.fun/coin/5nCAk8Hv2Kburi58gemitNykTEVDE2Qj6nTz2mk6pump" target="_blank" rel="noopener" class="sd-btn sd-btn-hope">$HOPE</a>
    </div>
  </div>
</header>"""

# 1. Update /apps/index.html with F-4 header + F-7 counts.json hydration
apps_idx = REPO / "apps" / "index.html"
html_txt = apps_idx.read_text(encoding="utf-8")
if "/* F-4 SHARED CSS */" not in html_txt:
    html_txt = html_txt.replace("</style>", f"\n/* F-4 SHARED CSS */\n{SHARED_NAV_CSS}\n</style>", 1)
# Replace existing <nav>...</nav> or existing F-4 header
if "<!-- F-4 SHARED FLAGSHIP HEADER -->" in html_txt:
    html_txt = re.sub(r"<!-- F-4 SHARED FLAGSHIP HEADER -->.*?</header>", SHARED_NAV_HTML, html_txt, flags=re.S)
else:
    html_txt = re.sub(r"<nav>.*?</nav>", SHARED_NAV_HTML, html_txt, count=1, flags=re.S)

# Sync title, meta description, and page-desc from static/counts.json
html_txt = re.sub(
    r"<title>.*?</title>",
    f"<title>The Sovereign App Fleet — {LIVE_PROD} Live Apps on Google Play ({DATE_LABEL})</title>",
    html_txt, count=1
)
html_txt = re.sub(
    r'<meta name="description" content=".*?" />',
    f'<meta name="description" content="Explore {SITE_PROFILED} profiled Android apps ({LIVE_PROD} live in production on Google Play, {IN_REVIEW} in review, {CONSOLE_TOTAL} Console account listings as of {DATE_LABEL}) by Sovereign Developers (DiGiTalSoul)." />',
    html_txt, count=1
)
html_txt = re.sub(
    r'<p class="page-desc"[^>]*>.*?</p>',
    f'<p class="page-desc" id="fleetDesc"><strong><span data-count-key="live_in_production">{LIVE_PROD}</span> Android apps live in production</strong> on Google Play under DiGiTalSoul as of <span data-count-date>{DATE_LABEL}</span> (<span data-count-key="site_catalog_profiled">{SITE_PROFILED}</span> profiled below, <span data-count-key="in_review">{IN_REVIEW}</span> in review, <span data-count-key="console_total_listings">{CONSOLE_TOTAL}</span> Console listings) &mdash; with the <strong>Apple App Store</strong> dual path coming with the iOS launch.</p>',
    html_txt, count=1, flags=re.S
)
if "fetch('/static/counts.json" not in html_txt:
    sync_js = """
<script>
fetch('/static/counts.json?v=20261227',{cache:'no-store'}).then(r=>r.ok?r.json():null).then(d=>{
  if(!d||!d.counts)return;
  document.querySelectorAll('[data-count-key]').forEach(el=>{const k=el.getAttribute('data-count-key');if(d.counts[k])el.textContent=d.counts[k].value;});
  document.querySelectorAll('[data-count-date]').forEach(el=>{el.textContent=d.date_label;});
}).catch(()=>{});
</script>
"""
    html_txt = html_txt.replace("</body>", sync_js + "</body>", 1)

apps_idx.write_text(html_txt, encoding="utf-8", newline="\n")
print("Updated apps/index.html with F-4 header + F-7 counts.json sync")

# 2. Update tools/build_pages.py so ALL 74 /apps/<slug>/index.html pages also carry F-4 header + synced llms.txt counts
bp_path = REPO / "tools" / "build_pages.py"
bp_txt = bp_path.read_text(encoding="utf-8")
if "sd-header" not in bp_txt:
    nav_css_escaped = SHARED_NAV_CSS.replace("{", "{{").replace("}", "}}")
    bp_txt = bp_txt.replace(
        "p,h1{{overflow-wrap:anywhere}}\n</style>",
        f"p,h1{{{{overflow-wrap:anywhere}}}}\n{nav_css_escaped}\n</style>",
        1
    )
    bp_txt = bp_txt.replace(
        '<nav><a href="/">SOVEREIGN DEVELOPERS</a><a href="/apps/">All apps</a></nav>',
        SHARED_NAV_HTML,
        1
    )
    bp_path.write_text(bp_txt, encoding="utf-8", newline="\n")
    print("Updated tools/build_pages.py with F-4 shared header")

# 3. Inject F-4 shared header into secondary standalone pages (privacy-policy, terms, data-deletion, child-safety-standards, 404)
for fname in ("privacy-policy.html", "privacy.html", "terms.html", "data-deletion.html", "child-safety-standards.html", "404.html"):
    fp = REPO / fname
    if not fp.exists():
        continue
    t = fp.read_text(encoding="utf-8", errors="ignore")
    if "/* F-4 SHARED CSS */" not in t and "</style>" in t:
        t = t.replace("</style>", f"\n/* F-4 SHARED CSS */\n{SHARED_NAV_CSS}\n</style>", 1)
    elif "/* F-4 SHARED CSS */" not in t and "</head>" in t:
        t = t.replace("</head>", f"<style>\n/* F-4 SHARED CSS */\n{SHARED_NAV_CSS}\n</style>\n</head>", 1)
    if "<!-- F-4 SHARED FLAGSHIP HEADER -->" in t:
        t = re.sub(r"<!-- F-4 SHARED FLAGSHIP HEADER -->.*?</header>", SHARED_NAV_HTML, t, flags=re.S)
    elif "<nav" in t and "</nav>" in t:
        t = re.sub(r"<nav\b.*?</nav>", SHARED_NAV_HTML, t, count=1, flags=re.S)
    elif "<body" in t:
        t = re.sub(r"(<body[^>]*>)", r"\1\n" + SHARED_NAV_HTML, t, count=1)
    fp.write_text(t, encoding="utf-8", newline="\n")
    print(f"Updated {fname} with F-4 header")
