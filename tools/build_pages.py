#!/usr/bin/env python3
"""Build SEO pages for sovereigndevelopers.org from apps/apps_data.json.

Generates (all static, GitHub Pages friendly):
  apps/<id>/index.html   one real landing page per app (JSON-LD, Open Graph,
                         Twitter card, canonical URL, related-app links)
  sitemap.xml            every public page
  robots.txt             allows all crawlers, points at the sitemap
  llms.txt               plain-text app catalog for AI assistants
  feed.xml               RSS feed of the apps (lets feed readers / aggregators
                         pick the catalog up)

Stdlib only. Safe to re-run; output is deterministic so unchanged data produces
no git diff.
"""
import html
import json
import os
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://sovereigndevelopers.org"
DATA = ROOT / "apps" / "apps_data.json"
BRAND = "Sovereign Developers"
# Community links shown on every app page (leave "" to hide one).
YOUTUBE_URL = "https://www.youtube.com/@sovereignibot"
TELEGRAM_URL = "https://t.me/sovereignapps"
MASTODON_URL = "https://mastodon.social/@sovereign_developers"
BLUESKY_URL = "https://bsky.app/profile/sovereigndeveloper.bsky.social"
DISCORD_URL = ""


def community_links():
  links = []
  if YOUTUBE_URL:
    links.append(f'<a href="{YOUTUBE_URL}" rel="noopener">YouTube</a>')
  if TELEGRAM_URL:
    links.append(f'<a href="{TELEGRAM_URL}" rel="noopener">Telegram</a>')
  if MASTODON_URL:
    links.append(f'<a href="{MASTODON_URL}" rel="me noopener">Mastodon</a>')
  if BLUESKY_URL:
    links.append(f'<a href="{BLUESKY_URL}" rel="noopener">Bluesky</a>')
  if DISCORD_URL:
    links.append(f'<a href="{DISCORD_URL}" rel="noopener">Discord</a>')
  return links


def community_block():
  links = community_links()
  if not links:
    return ""
  return ('<section style="background:#0a1f3a;border:1px solid #0d2847;border-radius:12px;padding:16px 18px">'
          '<h2>Get a free app pick every day</h2>'
          f'<p>Follow {BRAND} on ' + " or ".join(links) +
          ' for a new free Android app every day, plus updates on new releases.</p></section>')

E = html.escape


def slug(app):
  s = app.get("id") or app["name"]
  return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def is_live(app):
  return bool(app.get("playLink")) and "LIVE ON GOOGLE PLAY" in (app.get("badge") or "")


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{meta_desc}">
<link rel="canonical" href="{url}">
<meta name="robots" content="{robots}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{brand}">
<meta property="og:title" content="{og_title}">
<meta property="og:description" content="{meta_desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{image}">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{og_title}">
<meta name="twitter:description" content="{meta_desc}">
<meta name="twitter:image" content="{image}">
<meta name="theme-color" content="#020818">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<script type="application/ld+json">{jsonld}</script>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#020818;color:#e0eaff;font-family:Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;line-height:1.6}}
a{{color:#00d4ff}}
nav{{display:flex;justify-content:space-between;align-items:center;padding:16px 24px;border-bottom:1px solid rgba(0,212,255,.12)}}
nav a{{text-decoration:none;font-weight:700;letter-spacing:2px;color:#fff}}
main{{max-width:860px;margin:0 auto;padding:40px 20px 64px}}
.hero{{display:flex;gap:24px;align-items:center;flex-wrap:wrap}}
.hero img{{width:112px;height:112px;border-radius:24px;background:#0a1f3a}}
h1{{font-size:clamp(1.7rem,4vw,2.5rem);line-height:1.2}}
.sub{{color:#7a9cc0;font-size:1.1rem;margin-top:6px}}
.store-doors{{display:flex;flex-wrap:wrap;align-items:center;gap:12px;margin-top:22px}}
.cta{{display:inline-flex;align-items:center;justify-content:center;gap:8px;background:#00d4ff;color:#020818;font-weight:700;padding:14px 26px;border-radius:10px;text-decoration:none;min-height:48px}}
.cta:hover{{background:#00ff88}}
.cta-ios-soon{{display:inline-flex;align-items:center;justify-content:center;gap:8px;background:linear-gradient(135deg,rgba(226,232,240,0.12),rgba(148,163,184,0.06));border:1px dashed rgba(226,232,240,0.4);color:#e2e8f0;font-weight:700;padding:13px 22px;border-radius:10px;min-height:48px;cursor:default}}
.soon{{display:inline-block;margin-top:22px;border:1px solid #7a9cc0;color:#7a9cc0;padding:12px 22px;border-radius:10px}}
section{{margin-top:40px}}
h2{{font-size:1.25rem;margin-bottom:12px;color:#fff}}
.tags{{display:flex;flex-wrap:wrap;gap:8px}}
.tags span{{background:#0a1f3a;border:1px solid #0d2847;padding:4px 12px;border-radius:999px;font-size:.9rem}}
.rel{{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px}}
.rel a{{display:flex;gap:10px;align-items:center;background:#0a1f3a;border:1px solid #0d2847;border-radius:12px;padding:10px;text-decoration:none;color:#e0eaff}}
.rel img{{width:40px;height:40px;border-radius:10px}}
footer{{text-align:center;color:#7a9cc0;font-size:.85rem;padding:24px;border-top:1px solid rgba(0,212,255,.12)}}
p,h1{{overflow-wrap:anywhere}}

.sd-header{{position:sticky;top:0;z-index:120;background:rgba(3,5,10,0.94);backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);border-bottom:1px solid rgba(255,255,255,0.09);font-family:Inter,system-ui,-apple-system,sans-serif}}
.sd-header-inner{{max-width:1380px;margin:0 auto;padding:10px 18px;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}}
.sd-brand{{display:inline-flex;align-items:center;gap:9px;text-decoration:none;padding:5px 10px 5px 5px;border-radius:11px;border:1px solid rgba(0,240,216,0.24);background:rgba(0,240,216,0.05);color:#fff;font-weight:800;letter-spacing:0.08em;font-size:0.88rem;flex-shrink:0}}
.sd-brand-mark{{width:30px;height:30px;border-radius:8px;background:linear-gradient(135deg,#091326,#0f253d);border:1px solid rgba(0,240,216,0.5);display:grid;place-items:center}}
.sd-flagships{{display:flex;align-items:center;gap:7px}}
.sd-door{{display:inline-flex;align-items:center;justify-content:center;min-height:36px;padding:6px 13px;border-radius:10px;font-size:0.78rem;font-weight:700;letter-spacing:0.04em;text-decoration:none;border:1px solid rgba(255,255,255,0.16);white-space:nowrap}}
.sd-door-sweat{{background:rgba(255,77,46,0.16);border-color:rgba(255,77,46,0.5);color:#ffc1b3}}
.sd-door-ibot{{background:rgba(0,240,216,0.14);border-color:rgba(0,240,216,0.48);color:#9bfef3}}
.sd-door-yt{{background:rgba(255,30,86,0.18);border-color:rgba(255,30,86,0.52);color:#ffb5c7}}
.sd-door-aci{{background:rgba(245,197,66,0.16);border-color:rgba(245,197,66,0.5);color:#fde68a}}
.sd-actions{{display:flex;align-items:center;gap:7px;flex-shrink:0}}
.sd-btn{{display:inline-flex;align-items:center;justify-content:center;min-height:36px;padding:6px 14px;border-radius:10px;font-size:0.78rem;font-weight:800;text-decoration:none;white-space:nowrap}}
.sd-btn-whop{{background:linear-gradient(135deg,#0ea5e9,#00f0d8);color:#030712}}
.sd-btn-hope{{background:linear-gradient(135deg,#f5c542,#ff9a2e);color:#090602}}
@media(max-width:900px){{.sd-header-inner{{padding:8px 12px}}.sd-flagships{{order:3;width:100%;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px}}.sd-door{{padding:6px 4px;font-size:0.74rem;min-height:34px}}}}

</style>
</head>
<body>
<!-- F-4 SHARED FLAGSHIP HEADER -->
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
</header>
<main>
<div class="hero">
<img src="{icon}" alt="{name} app icon" width="112" height="112">
<div><h1>{name}</h1><p class="sub">{subtitle}</p></div>
</div>
{cta}
<section><h2>About {name}</h2><p>{description}</p></section>
{tags_block}
<section><h2>Details</h2>
<p>Category: {category}<br>Platforms: Android ({platform_state}) &middot; iOS (Apple &mdash; Coming Soon)<br>Developer: {brand} (DiGiTalSoul)</p></section>
{community_block}
{related_block}
</main>
<footer>&copy; {year} {brand} &middot; <a href="/privacy-policy.html">Privacy</a> &middot; <a href="/terms.html">Terms</a> &middot; <a href="/apps/">All apps</a>{community_footer}</footer>
</body>
</html>
"""


def build_app_page(app, all_apps):
  s = slug(app)
  url = f"{SITE}/apps/{s}/"
  live = is_live(app)
  icon = app.get("icon") or "/favicon.svg"
  image = SITE + icon if icon.startswith("/") else icon
  name = app["name"]
  subtitle = app.get("subtitle") or ""
  desc = app.get("description") or subtitle
  title = f"{name} — {subtitle} | Android App" if subtitle else f"{name} | Android App"
  meta_desc = (desc[:155] + "…") if len(desc) > 158 else desc

  ld = {
      "@context": "https://schema.org",
      "@type": "SoftwareApplication",
      "name": name,
      "description": desc,
      "applicationCategory": app.get("category") or "Application",
      "operatingSystem": "Android",
      "url": url,
      "image": image,
      "author": {"@type": "Organization", "name": BRAND, "url": SITE},
      "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
  }
  if live:
    ld["downloadUrl"] = app["playLink"]
    ld["installUrl"] = app["playLink"]
    ld["sameAs"] = [app["playLink"]]

  APPLE_SVG = '<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18.71 19.5c-.83 1.24-1.71 2.45-3.05 2.47-1.34.03-1.77-.79-3.29-.79-1.53 0-2 .77-3.27.82-1.31.05-2.3-1.32-3.14-2.53C4.25 17 2.94 12.45 4.7 9.39c.87-1.52 2.43-2.48 4.12-2.51 1.28-.02 2.5.87 3.29.87.78 0 2.26-1.07 3.81-.91.65.03 2.47.26 3.64 1.98-.09.06-2.17 1.28-2.15 3.81.03 3.02 2.65 4.03 2.68 4.04-.03.07-.42 1.44-1.38 2.83M13 3.5c.73-.83 1.94-1.46 2.94-1.5.13 1.17-.34 2.35-1.04 3.19-.69.85-1.83 1.51-2.95 1.42-.15-1.15.41-2.35 1.05-3.11z"/></svg>'
  if live:
    play = app["playLink"] + ("&" if "?" in app["playLink"] else "?") + "referrer=utm_source%3Dsovereigndevelopers.org%26utm_medium%3Dapp_page"
    cta = (
        '<div class="store-doors" aria-label="Store availability">'
        f'<a class="cta" href="{E(play)}" rel="noopener">Get it on Google Play</a>'
        f'<span class="cta-ios-soon" role="status" aria-disabled="true" data-ios-door="{E(s)}" '
        'title="Coming with the iOS launch — no App Store listing yet">'
        f'{APPLE_SVG}<span>Apple &mdash; Coming Soon</span></span>'
        '</div>'
    )
  else:
    cta = (
        '<div class="store-doors" aria-label="Store availability">'
        f'<span class="soon">{E(app.get("badge") or "Coming soon")}</span>'
        f'<span class="cta-ios-soon" role="status" aria-disabled="true" data-ios-door="{E(s)}" '
        'title="Coming with the iOS launch — no App Store listing yet">'
        f'{APPLE_SVG}<span>Apple &mdash; Coming Soon</span></span>'
        '</div>'
    )

  tags = app.get("tags") or []
  tags_block = ""
  if tags:
    tags_block = '<section><h2>Highlights</h2><div class="tags">' + "".join(
        f"<span>{E(t)}</span>" for t in tags) + "</div></section>"

  same_cat = [a for a in all_apps if a is not app and is_live(a) and a.get("category") == app.get("category")]
  others = [a for a in all_apps if a is not app and is_live(a) and a not in same_cat]
  related = (same_cat + others)[:6]
  related_block = ""
  if related:
    related_block = '<section><h2>More apps from ' + BRAND + '</h2><div class="rel">' + "".join(
        f'<a href="/apps/{slug(a)}/"><img src="{E(a.get("icon") or "/favicon.svg")}" alt="" width="40" height="40" loading="lazy">'
        f'<span>{E(a["name"])}</span></a>' for a in related) + "</div></section>"

  pkg = app.get("packageName")
  return s, PAGE.format(
      title=E(title), meta_desc=E(meta_desc), url=url, brand=BRAND,
      robots="index,follow" if live else "noindex,follow",
      platform_state="Live on Google Play" if live else "In Review on Google Play",
      og_title=E(f"{name} — {subtitle}" if subtitle else name),
      image=E(image), icon=E(icon), name=E(name), subtitle=E(subtitle),
      jsonld=json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"),
      cta=cta, description=E(desc), tags_block=tags_block,
      category=E(app.get("category") or "Apps"),
      related_block=related_block, year=date.today().year,
      community_block=community_block(),
      community_footer="".join(" &middot; " + l for l in community_links()),
  ), live


def main():
  apps = json.loads(DATA.read_text(encoding="utf-8"))
  try:
    counts_doc = json.loads((ROOT / "static" / "counts.json").read_text(encoding="utf-8"))
    console_total = int(counts_doc["counts"]["console_total_listings"]["value"])
  except Exception:
    console_total = len(apps)
  urls = [f"{SITE}/", f"{SITE}/apps/", f"{SITE}/aci-demo/", f"{SITE}/ainews/", f"{SITE}/ainews/privacy/"]
  live_apps = []
  for app in apps:
    s, page, live = build_app_page(app, apps)
    out = ROOT / "apps" / s / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    if not out.exists() or out.read_text(encoding="utf-8") != page:
      out.write_text(page, encoding="utf-8", newline="\n")
    if live:
      urls.append(f"{SITE}/apps/{s}/")
      live_apps.append((s, app))

  for extra in ("privacy-policy.html", "terms.html", "child-safety-standards.html", "data-deletion.html"):
    if (ROOT / extra).exists():
      urls.append(f"{SITE}/{extra}")

  sm = ['<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
  sm += [f"  <url><loc>{E(u)}</loc></url>" for u in urls]
  sm.append("</urlset>")
  (ROOT / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8", newline="\n")

  (ROOT / "robots.txt").write_text(
      f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8", newline="\n")

  llms = [f"# {BRAND}", "",
          f"> Autonomous AI software studio publishing under DiGiTalSoul. {len(live_apps)} Android apps live on Google Play, more in review across a {console_total}-listing developer account.", "",
          f"- Catalog: {SITE}/apps/", "", "## Apps on Google Play", ""]
  for s, a in live_apps:
    llms.append(f"- [{a['name']}]({SITE}/apps/{s}/): {a.get('subtitle') or ''} — Google Play: {a['playLink']}")
  (ROOT / "llms.txt").write_text("\n".join(llms) + "\n", encoding="utf-8", newline="\n")

  items = []
  for s, a in live_apps:
    items.append(
        f"<item><title>{E(a['name'])}</title><link>{SITE}/apps/{s}/</link>"
        f"<guid isPermaLink=\"true\">{SITE}/apps/{s}/</guid>"
        f"<description>{E(a.get('description') or '')}</description></item>")
  rss = ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel>'
         f"<title>{BRAND} — Android Apps</title><link>{SITE}/apps/</link>"
         f"<description>Apps by {BRAND} on Google Play</description>" + "".join(items) +
         "</channel></rss>\n")
  (ROOT / "feed.xml").write_text(rss, encoding="utf-8", newline="\n")

  print(f"pages: {len(apps)} (indexable: {len(live_apps)}), sitemap urls: {len(urls)}")
  rebuild_apps_directory(apps)
  inject_links(live_apps)
  upgrade_legacy_root_app_pages(apps)


def rebuild_apps_directory(apps):
  idx = ROOT / "apps" / "index.html"
  if not idx.exists():
    return
  src = idx.read_text(encoding="utf-8")
  # Ensure dual-path door CSS exists in apps/index.html
  ios_css = """
/* DUAL-PATH STORE DOORS (GOOGLE PLAY + APPLE APP STORE IOS LAUNCH) */
.app-doors{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;width:100%;margin-top:auto}
.app-door-play{display:inline-flex;align-items:center;justify-content:center;min-height:42px;padding:7px 10px;border-radius:8px;background:rgba(0,212,255,0.12);border:1px solid rgba(0,212,255,0.5);color:#00d4ff;font-family:'Orbitron',monospace;font-size:0.64rem;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;text-decoration:none}
.app-door-play:hover{background:#00d4ff;color:#020818}
.app-door-ios{display:inline-flex;align-items:center;justify-content:center;gap:6px;min-height:42px;padding:6px 10px;border-radius:8px;background:linear-gradient(135deg,rgba(226,232,240,0.11),rgba(148,163,184,0.06));border:1px dashed rgba(226,232,240,0.38);color:#e2e8f0;font-size:0.72rem;font-weight:700;cursor:default;line-height:1.12;text-align:left}
.app-door-ios small{display:block;font-family:'JetBrains Mono',monospace;font-size:0.56rem;color:#94a3b8;text-transform:uppercase;letter-spacing:0.04em}
.app-door-details{grid-column:1 / -1;display:inline-flex;align-items:center;justify-content:center;min-height:36px;padding:7px 12px;border-radius:8px;background:rgba(255,255,255,0.06);border:1px solid rgba(255,255,255,0.16);color:#e0eaff;font-size:0.74rem;font-weight:600;text-decoration:none}
.app-door-details:hover{border-color:#00d4ff;color:#fff}
"""
  if "/* DUAL-PATH STORE DOORS" in src:
    src = re.sub(r"/\* DUAL-PATH STORE DOORS.*?(?=</style>)", ios_css + "\n", src, count=1, flags=re.S)
  else:
    src = src.replace("</style>", ios_css + "\n</style>", 1)

  apple_svg = '<svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18.71 19.5c-.83 1.24-1.71 2.45-3.05 2.47-1.34.03-1.77-.79-3.29-.79-1.53 0-2 .77-3.27.82-1.31.05-2.3-1.32-3.14-2.53C4.25 17 2.94 12.45 4.7 9.39c.87-1.52 2.43-2.48 4.12-2.51 1.28-.02 2.5.87 3.29.87.78 0 2.26-1.07 3.81-.91.65.03 2.47.26 3.64 1.98-.09.06-2.17 1.28-2.15 3.81.03 3.02 2.65 4.03 2.68 4.04-.03.07-.42 1.44-1.38 2.83M13 3.5c.73-.83 1.94-1.46 2.94-1.5.13 1.17-.34 2.35-1.04 3.19-.69.85-1.83 1.51-2.95 1.42-.15-1.15.41-2.35 1.05-3.11z"/></svg>'
  cards = []
  for a in apps:
    s = slug(a)
    icon = a.get("icon") or "/favicon.svg"
    if "/apps/icons/" in icon and "/thumbs/" not in icon:
      pkg_stem = Path(icon).stem
      thumb = ROOT / "apps" / "icons" / "thumbs" / f"{pkg_stem}.webp"
      if thumb.exists():
        icon = f"/apps/icons/thumbs/{pkg_stem}.webp?v=20261225b"
    play = a.get("playLink") or ""
    play_btn = f'<a href="{E(play)}" target="_blank" rel="noopener" class="app-door-play">Google Play</a>' if play else '<span class="app-door-details">Coming Soon</span>'
    ios_btn = (
        f'<span class="app-door-ios" role="status" aria-disabled="true" data-ios-door="{E(s)}" '
        f'title="Coming with the iOS launch — no App Store listing yet">{apple_svg}<span>Apple<small>Coming Soon</small></span></span>'
    )
    cards.append(
        f'      <article class="app-card" id="{E(s)}">\n'
        f'        <img class="app-icon" src="{E(icon)}" alt="{E(a["name"])} icon" loading="lazy" />\n'
        f'        <div class="app-name">{E(a["name"])}</div>\n'
        f'        <div class="app-desc">{E(a.get("subtitle") or a.get("description") or "")}</div>\n'
        f'        <div class="app-doors">\n'
        f'          {play_btn}\n'
        f'          {ios_btn}\n'
        f'          <a href="/apps/{E(s)}/" class="app-door-details">Details</a>\n'
        f'        </div>\n'
        f'      </article>'
    )
  grid_html = '<div class="apps-grid">\n\n' + "\n\n".join(cards) + "\n\n    </div>"
  new_src = re.sub(r'<div class="apps-grid">.*?(?=\s*<!-- APP-PAGES:START -->)', grid_html + "\n    ", src, count=1, flags=re.S)
  idx.write_text(new_src, encoding="utf-8", newline="\n")
  print(f"Rebuilt apps/index.html with {len(cards)} dual-path cards (Google Play + Apple App Store iOS Launch)")


def upgrade_legacy_root_app_pages(apps):
  """Ensure every legacy root-level /<slug>/index.html app page also carries the Apple dual-path door beside Google Play."""
  apple_svg = '<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18.71 19.5c-.83 1.24-1.71 2.45-3.05 2.47-1.34.03-1.77-.79-3.29-.79-1.53 0-2 .77-3.27.82-1.31.05-2.3-1.32-3.14-2.53C4.25 17 2.94 12.45 4.7 9.39c.87-1.52 2.43-2.48 4.12-2.51 1.28-.02 2.5.87 3.29.87.78 0 2.26-1.07 3.81-.91.65.03 2.47.26 3.64 1.98-.09.06-2.17 1.28-2.15 3.81.03 3.02 2.65 4.03 2.68 4.04-.03.07-.42 1.44-1.38 2.83M13 3.5c.73-.83 1.94-1.46 2.94-1.5.13 1.17-.34 2.35-1.04 3.19-.69.85-1.83 1.51-2.95 1.42-.15-1.15.41-2.35 1.05-3.11z"/></svg>'
  css_add = ".store-doors{display:flex;flex-wrap:wrap;align-items:center;gap:12px;margin-top:22px}.store-doors .cta{margin-top:0;display:inline-flex;align-items:center;justify-content:center;min-height:48px}.cta-ios-soon{display:inline-flex;align-items:center;justify-content:center;gap:8px;background:linear-gradient(135deg,rgba(226,232,240,0.12),rgba(148,163,184,0.06));border:1px dashed rgba(226,232,240,0.4);color:#e2e8f0;font-weight:700;padding:13px 22px;border-radius:10px;min-height:48px;cursor:default}"
  updated = 0
  for a in apps:
    s = slug(a)
    p = ROOT / s / "index.html"
    if not p.exists():
      continue
    t = p.read_text(encoding="utf-8", errors="ignore")
    if 'data-ios-door="' in t:
      continue
    if ".cta-ios-soon" not in t and "</style>" in t:
      t = t.replace("</style>", "\n" + css_add + "\n</style>", 1)
    m = re.search(r'<a class="cta" href="https://play\.google\.com/store/apps/details\?[^"]+"[^>]*>Get it on Google Play</a>', t)
    if m:
      repl = (
          '<div class="store-doors" aria-label="Store availability">'
          + m.group(0)
          + f'<span class="cta-ios-soon" role="status" aria-disabled="true" data-ios-door="{E(s)}" '
          + 'title="Coming with the iOS launch — no App Store listing yet">'
          + f'{apple_svg}<span>Apple &mdash; Coming Soon</span></span>'
          + '</div>'
      )
      t = t[:m.start()] + repl + t[m.end():]
      t = t.replace("Platform: Android<br>", "Platforms: Android (Live on Google Play) &middot; iOS (Apple &mdash; Coming Soon)<br>")
      p.write_text(t, encoding="utf-8", newline="\n")
      updated += 1
  print(f"Upgraded {updated} legacy root-level app pages with Apple dual-path doors")


def inject_links(live_apps):
  idx = ROOT / "apps" / "index.html"
  if not idx.exists():
    return
  with open(idx, encoding="utf-8", newline="") as fh:
    src = fh.read()
  block = ("<!-- APP-PAGES:START -->\n"
           '<section style="max-width:1240px;margin:40px auto 0;padding:0 32px;font-size:.9rem;color:#7a9cc0">'
           '<h2 style="font-size:1rem;margin-bottom:8px;color:#e0eaff">App pages</h2><p>' +
           " &middot; ".join(f'<a href="/apps/{s}/" style="color:#00d4ff">{E(a["name"])}</a>' for s, a in live_apps) +
           "</p>" +
           ("<p style=\"margin-top:10px\">Free app pick every day: " + " &middot; ".join(community_links()) + "</p>"
            if community_links() else "") +
           "</section>\n<!-- APP-PAGES:END -->")
  if "<!-- APP-PAGES:START -->" in src:
    new = re.sub(r"<!-- APP-PAGES:START -->.*?<!-- APP-PAGES:END -->", lambda m: block, src, flags=re.S)
  elif "</main>" in src:
    new = src.replace("</main>", block + "\n</main>", 1)
  else:
    new = src.replace("</body>", block + "\n</body>", 1)
  if new != src:
    with open(idx, "w", encoding="utf-8", newline="") as fh:
      fh.write(new)


if __name__ == "__main__":
  main()
