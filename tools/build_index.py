#!/usr/bin/env python3
"""Generate E:/neon-site/sovereigndevelopers-site/index.html from single-source data:
  - static/counts.json (auto-synced via tools/sync_play_counts.py — ZERO hand-typed counts!)
  - apps/apps_data.json (profiled live app cards)

Implements ALL 11 fixes in FROM-TWO-NEON-20261227-SITE-FIXES.md:
  F-3: Zero prices on our site's Whop cards; updated lineup (NFL AI Predictor VIP Pass first -> Titan VIP suite -> Nexus/NYX/Warden); stale engine counts killed
  F-4: Flagship doors (SWEAT, iBOT, YouTube, ACI) in top-middle nav alongside WHOP & $HOPE, desktop + mobile
  F-5: 15/15 Founders obey the Drone Rule (character's left / viewer's right) in group hero + all 15 singles
  F-6: Full-figure, full-block Founder portraits on Sector Zero pedestal + fluid 360° click-drag/swipe turntable (PRIME 8-angle proof + all 14 Founders 4-angle)
  F-7: Single-source auto-synced counts from static/counts.json with separate labeled bases + dates (never blended, never hand-typed)
  F-8: Full-width glowing SOVEREIGN DEVELOPERS brand signature band at the VERY TOP above Door 01 (Whop) & Door 02 ($HOPE)
  A-1: Every claim traced to a verified source; unsourced/stale numbers removed
  A-2: Truthful SWEAT · iBOT · YOUTUBE banner (Sweat Coming Soon; iBot Live on Play with v53 in submission; @sovereignibot Live)
  A-3: Full desktop (1440x900) and phone (390x844) parity
"""
import json
from pathlib import Path

REPO = Path(r"E:\neon-site\sovereigndevelopers-site")
COUNTS_PATH = REPO / "static" / "counts.json"
counts_doc = json.loads(COUNTS_PATH.read_text(encoding="utf-8"))
c = counts_doc["counts"]

LIVE_PROD = int(c["live_in_production"]["value"])
IN_REVIEW = int(c["in_review"]["value"])
CONSOLE_TOTAL = int(c["console_total_listings"]["value"])
SITE_PROFILED = int(c["site_catalog_profiled"]["value"])
DATE_LABEL = counts_doc["date_label"]
CONSOLE_DATE = c["console_total_listings"]["as_of"]

raw_apps = json.loads((REPO / "apps" / "apps_data.json").read_text(encoding="utf-8"))

VANGUARD_ORDER = [
    "forever-spark", "forever-love", "forever-us", "full-metal",
    "chore-root", "scholar-vault", "echo", "multimind",
    "midnight-confession", "secure-match", "ibot-social", "ai-forge",
    "parcel-ping",
]
rank = {aid: i for i, aid in enumerate(VANGUARD_ORDER)}
ordered = sorted(raw_apps, key=lambda a: (0 if a["id"] in rank else 1, rank.get(a["id"], 999)))

public_apps = []
for a in ordered:
    assert a.get("playLink", "").startswith("https://play.google.com/store/apps/details?id="), a["id"]
    item = {
        "id": a["id"],
        "name": a["name"],
        "category": a["category"],
        "subtitle": a["subtitle"],
        "icon": a.get("thumb") or a["icon"],
        "playLink": a["playLink"],
        "tags": a.get("tags") or [],
        "flagship": a["id"] in rank and a["id"] != "parcel-ping",
    }
    if a.get("demoLink"):
        item["demoLink"] = a["demoLink"]
    public_apps.append(item)

assert len(public_apps) == SITE_PROFILED, f"apps_data count {len(public_apps)} != counts.json {SITE_PROFILED}"
APPS_JSON = json.dumps(public_apps, separators=(",", ":"), ensure_ascii=False)
COUNTS_INLINE_JSON = json.dumps({
    "date_label": DATE_LABEL,
    "live_in_production": LIVE_PROD,
    "in_review": IN_REVIEW,
    "console_total_listings": CONSOLE_TOTAL,
    "console_date": CONSOLE_DATE,
    "site_catalog_profiled": SITE_PROFILED,
}, separators=(",", ":"))

HTML_TEMPLATE = r'''<!doctype html>
<html lang="en" class="scroll-smooth">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
  <title>Sovereign Developers — Autonomous AI Studio | __LIVE_PROD__ Live Google Play Apps</title>
  <meta name="description" content="Sovereign Developers (DiGiTalSoul): __LIVE_PROD__ Android apps live in production on Google Play (__IN_REVIEW__ in review, __CONSOLE_TOTAL__ Console account listings as of __DATE_LABEL__), NFL AI Predictor VIP & Titan Crypto VIP on Whop, $HOPE charity coin, iBot Social live on Play, and Sweat: Sector Zero Coming Soon." />
  <meta name="keywords" content="Sovereign Developers, DiGiTalSoul, Autonomous AI Studio, NFL AI Predictor VIP, Titan Crypto VIP, Whop, HOPE Charity Coin, Sweat Sector Zero, iBot Social, ACI University, Google Play Apps" />
  <meta name="author" content="Sovereign Developers LLC" />
  <meta name="theme-color" content="#03050a" />
  <link rel="canonical" href="https://sovereigndevelopers.org/" />

  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Sovereign Developers" />
  <meta property="og:title" content="Sovereign Developers — Autonomous AI Fleet Building Real Software" />
  <meta property="og:description" content="__LIVE_PROD__ Android apps live on Google Play (__IN_REVIEW__ in review as of __DATE_LABEL__), NFL AI Predictor VIP & Titan Crypto VIP on Whop, $HOPE for pediatric health, iBot Social live on Play, and Sweat: Sector Zero Coming Soon." />
  <meta property="og:url" content="https://sovereigndevelopers.org/" />
  <meta property="og:image" content="https://sovereigndevelopers.org/static/hero-chip.jpg" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="Sovereign Developers — Autonomous AI Studio" />
  <meta name="twitter:description" content="__LIVE_PROD__ live Google Play apps, NFL AI Predictor VIP & Titan Crypto VIP on Whop, $HOPE charity coin, iBot Social live, and Sweat: Sector Zero Coming Soon." />
  <meta name="twitter:image" content="https://sovereigndevelopers.org/static/hero-chip.jpg" />

  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@600;700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet" />
  <script type="module" src="https://ajax.googleapis.com/ajax/libs/model-viewer/4.0.0/model-viewer.min.js"></script>

  <style>
    :root {
      --bg-void: #03050a;
      --bg-surface: rgba(10, 17, 31, 0.86);
      --bg-surface-strong: rgba(13, 21, 38, 0.95);

      --cyan: #00f0d8;
      --cyan-glow: rgba(0, 240, 216, 0.4);
      --ion: #38bdf8;
      --gold: #f5c542;
      --gold-hot: #ff9a2e;
      --ember: #ff4d2e;
      --crimson: #ff1e56;
      --violet: #9b6dff;
      --emerald: #10b981;

      --text-primary: #f8fbff;
      --text-secondary: #dce7f7;
      --text-muted: #9eb3d0;

      --border-subtle: rgba(255, 255, 255, 0.11);
      --border-cyan: rgba(0, 240, 216, 0.36);
      --border-gold: rgba(245, 197, 66, 0.4);

      --radius-md: 16px;
      --radius-lg: 22px;
      --radius-xl: 28px;

      --font-display: 'Space Grotesk', system-ui, -apple-system, sans-serif;
      --font-tech: 'Chakra Petch', 'Space Grotesk', system-ui, sans-serif;
      --font-heading: 'Space Grotesk', system-ui, sans-serif;
      --font-body: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      --font-mono: 'JetBrains Mono', ui-monospace, monospace;
    }

    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

    html {
      background: var(--bg-void);
      color: var(--text-primary);
      scroll-padding-top: 96px;
      -webkit-text-size-adjust: 100%;
    }

    body {
      background-color: var(--bg-void);
      color: var(--text-primary);
      font-family: var(--font-body);
      line-height: 1.6;
      overflow-x: clip;
      min-height: 100vh;
      position: relative;
    }

    /* Atmospheric Spatial Background */
    .cosmos-bg { position: fixed; inset: 0; z-index: 0; pointer-events: none; overflow: hidden; }
    .cosmos-grid {
      position: absolute; inset: 0;
      background-image:
        linear-gradient(rgba(0, 240, 216, 0.032) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0, 240, 216, 0.032) 1px, transparent 1px);
      background-size: 56px 56px;
      mask-image: radial-gradient(ellipse 92% 72% at 50% 14%, #000 35%, transparent 95%);
      -webkit-mask-image: radial-gradient(ellipse 92% 72% at 50% 14%, #000 35%, transparent 95%);
    }
    .cosmos-orb { position: absolute; border-radius: 50%; filter: blur(115px); opacity: 0.44; }
    .orb-cyan { width: min(680px, 95vw); height: 520px; top: -190px; left: -80px; background: radial-gradient(circle, rgba(0, 240, 216, 0.25), transparent 70%); }
    .orb-gold { width: min(560px, 90vw); height: 460px; top: -130px; right: -120px; background: radial-gradient(circle, rgba(245, 197, 66, 0.18), transparent 70%); }
    .orb-ember { width: min(680px, 95vw); height: 520px; top: 680px; left: 50%; transform: translateX(-50%); background: radial-gradient(circle, rgba(255, 77, 46, 0.15), rgba(155, 109, 255, 0.09) 45%, transparent 72%); }

    #neuralCanvas { position: fixed; inset: 0; width: 100%; height: 100%; z-index: 0; pointer-events: none; opacity: 0.45; }

    /* Specular Pointer Highlight */
    .glow-card { --mx: 50%; --my: 50%; position: relative; }
    .glow-card::after {
      content: ''; position: absolute; inset: 0; border-radius: inherit;
      background: radial-gradient(380px circle at var(--mx) var(--my), rgba(0, 240, 216, 0.09), transparent 60%);
      opacity: 0; transition: opacity 0.3s ease; pointer-events: none;
    }
    .glow-card.glow-gold::after { background: radial-gradient(380px circle at var(--mx) var(--my), rgba(245, 197, 66, 0.12), transparent 60%); }
    .glow-card:hover::after { opacity: 1; }

    /* Universal Button System */
    .btn {
      display: inline-flex; align-items: center; justify-content: center; gap: 8px;
      min-height: 44px; max-width: 100%; padding: 11px 18px; border-radius: 12px;
      font-family: var(--font-heading); font-size: 0.875rem; font-weight: 700;
      letter-spacing: 0.015em; line-height: 1.25; text-align: center; text-decoration: none;
      cursor: pointer; border: 1px solid transparent;
      transition: transform 0.2s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.2s ease, border-color 0.2s ease, background 0.2s ease, color 0.2s ease;
      position: relative; overflow: hidden; white-space: normal; user-select: none; -webkit-tap-highlight-color: transparent;
    }
    .btn:hover { transform: translateY(-2px); }
    .btn:active { transform: translateY(0) scale(0.985); }
    .btn:focus-visible { outline: 2px solid var(--cyan); outline-offset: 2px; }
    .btn svg { flex-shrink: 0; }

    .btn-cyan { background: linear-gradient(135deg, #00f0d8 0%, #22c1f1 100%); color: #030712; box-shadow: 0 6px 24px rgba(0, 240, 216, 0.34); }
    .btn-whop { background: linear-gradient(135deg, #0ea5e9 0%, #00f0d8 100%); color: #030712; box-shadow: 0 6px 24px rgba(14, 165, 233, 0.36); }
    .btn-hope { background: linear-gradient(135deg, #f5c542 0%, #ff9a2e 100%); color: #090602; box-shadow: 0 6px 24px rgba(245, 197, 66, 0.38); }
    .btn-youtube { background: linear-gradient(135deg, #ff1e56 0%, #ff5722 100%); color: #ffffff; box-shadow: 0 8px 28px rgba(255, 30, 86, 0.45); }
    .btn-glass { background: rgba(255, 255, 255, 0.06); border-color: rgba(255, 255, 255, 0.16); color: var(--text-primary); backdrop-filter: blur(12px); }
    .btn-glass:hover { background: rgba(0, 240, 216, 0.14); border-color: rgba(0, 240, 216, 0.48); color: #fff; }
    .btn-glass-gold { background: rgba(245, 197, 66, 0.09); border-color: rgba(245, 197, 66, 0.4); color: #fde68a; }
    .btn-glass-gold:hover { background: rgba(245, 197, 66, 0.22); border-color: var(--gold); color: #fff; }
    .btn-outline-cyan { background: rgba(0, 240, 216, 0.075); border-color: rgba(0, 240, 216, 0.4); color: var(--cyan); }
    .btn-outline-cyan:hover { background: var(--cyan); color: #030712; }
    .btn-ios-soon {
      background: linear-gradient(135deg, rgba(226, 232, 240, 0.11), rgba(148, 163, 184, 0.06));
      border: 1px dashed rgba(226, 232, 240, 0.36);
      color: #e2e8f0;
      cursor: default;
    }
    .btn-ios-soon:hover { transform: none; border-color: rgba(226, 232, 240, 0.5); }
    .btn-ios-soon:active { transform: none; }
    .btn-sm { min-height: 38px; padding: 8px 13px; font-size: 0.78rem; border-radius: 10px; }
    .btn-lg { min-height: 50px; padding: 13px 22px; font-size: 0.94rem; border-radius: 14px; }

    /* ================= F-4: STICKY COMMAND HEADER WITH FLAGSHIP DOORS (DESKTOP + MOBILE) ================= */
    .site-header {
      position: sticky; top: 0; z-index: 120;
      background: rgba(3, 5, 10, 0.92);
      backdrop-filter: blur(20px); -webkit-backdrop-filter: blur(20px);
      border-bottom: 1px solid rgba(255, 255, 255, 0.09);
    }

    .header-inner {
      max-width: 1380px; margin: 0 auto; padding: 10px 20px;
      display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap;
    }

    .brand-btn {
      display: inline-flex; align-items: center; gap: 10px; text-decoration: none;
      padding: 5px 11px 5px 5px; border-radius: 12px;
      border: 1px solid rgba(0, 240, 216, 0.22); background: rgba(0, 240, 216, 0.05);
      transition: border-color 0.2s, background 0.2s; flex-shrink: 0;
    }
    .brand-btn:hover { border-color: var(--cyan); background: rgba(0, 240, 216, 0.11); }
    .brand-mark {
      width: 34px; height: 34px; border-radius: 9px;
      background: linear-gradient(135deg, #091326 0%, #0f253d 100%);
      border: 1px solid rgba(0, 240, 216, 0.5);
      display: grid; place-items: center; box-shadow: 0 0 18px rgba(0, 240, 216, 0.28);
    }
    .brand-copy { display: flex; flex-direction: column; line-height: 1.1; }
    .brand-name { font-family: var(--font-tech); font-size: 0.94rem; font-weight: 700; letter-spacing: 0.09em; color: #ffffff; }
    .brand-tag { font-family: var(--font-mono); font-size: 0.58rem; color: var(--cyan); letter-spacing: 0.12em; text-transform: uppercase; margin-top: 2px; }

    /* F-4 Top-Middle Flagship Doors (SWEAT, iBOT, YouTube, ACI) styled to belong with WHOP & $HOPE */
    .flagship-doors-nav {
      display: flex; align-items: center; gap: 8px; flex-wrap: nowrap;
    }

    .nav-door {
      display: inline-flex; align-items: center; justify-content: center; gap: 6px;
      min-height: 38px; padding: 7px 14px; border-radius: 10px;
      font-family: var(--font-heading); font-size: 0.8rem; font-weight: 700; letter-spacing: 0.04em;
      text-decoration: none; border: 1px solid rgba(255, 255, 255, 0.15);
      transition: transform 0.18s ease, box-shadow 0.18s ease, border-color 0.18s ease, background 0.18s ease;
      white-space: nowrap;
    }
    .nav-door:hover { transform: translateY(-1px); color: #ffffff; }

    .nav-door-sweat {
      background: linear-gradient(135deg, rgba(255, 77, 46, 0.2), rgba(245, 197, 66, 0.12));
      border-color: rgba(255, 77, 46, 0.52); color: #ffc1b3;
    }
    .nav-door-sweat:hover { border-color: #ff7b54; box-shadow: 0 6px 20px rgba(255, 77, 46, 0.28); }

    .nav-door-ibot {
      background: linear-gradient(135deg, rgba(0, 240, 216, 0.18), rgba(56, 189, 248, 0.14));
      border-color: rgba(0, 240, 216, 0.5); color: #9bfef3;
    }
    .nav-door-ibot:hover { border-color: var(--cyan); box-shadow: 0 6px 20px rgba(0, 240, 216, 0.28); }

    .nav-door-yt {
      background: linear-gradient(135deg, rgba(255, 30, 86, 0.22), rgba(255, 87, 34, 0.14));
      border-color: rgba(255, 30, 86, 0.55); color: #ffb5c7;
    }
    .nav-door-yt:hover { border-color: #ff3c6d; box-shadow: 0 6px 20px rgba(255, 30, 86, 0.3); }

    .nav-door-aci {
      background: linear-gradient(135deg, rgba(245, 197, 66, 0.2), rgba(155, 109, 255, 0.14));
      border-color: rgba(245, 197, 66, 0.52); color: #fde68a;
    }
    .nav-door-aci:hover { border-color: var(--gold); box-shadow: 0 6px 20px rgba(245, 197, 66, 0.28); }

    .headline-doors-bar { display: flex; align-items: center; gap: 8px; flex-shrink: 0; }
    .headline-doors-bar .btn { min-height: 38px; padding: 7px 15px; font-size: 0.8rem; border-radius: 10px; white-space: nowrap; }

    /* Main Container */
    main { position: relative; z-index: 2; max-width: 1380px; margin: 0 auto; padding: 18px 20px 36px; }

    /* ================= F-8: FULL-WIDTH GLOWING BRAND SIGNATURE BAND AT THE VERY TOP ================= */
    .brand-signature-band {
      position: relative;
      width: 100%;
      margin: 2px 0 18px;
      border-radius: var(--radius-xl);
      padding: 2px;
      background: linear-gradient(120deg, var(--cyan) 0%, #38bdf8 34%, var(--gold) 70%, var(--cyan) 100%);
      box-shadow:
        0 26px 80px rgba(0, 0, 0, 0.72),
        0 0 64px rgba(0, 240, 216, 0.22),
        0 0 42px rgba(245, 197, 66, 0.14);
    }

    .brand-signature-inner {
      position: relative;
      border-radius: calc(var(--radius-xl) - 2px);
      padding: clamp(24px, 3.6vw, 44px) clamp(20px, 3.8vw, 48px);
      background:
        radial-gradient(ellipse 68% 85% at 14% 48%, rgba(0, 240, 216, 0.18), transparent 62%),
        radial-gradient(ellipse 60% 75% at 88% 24%, rgba(245, 197, 66, 0.16), transparent 62%),
        linear-gradient(150deg, #071022 0%, #040813 55%, #070d1b 100%);
      overflow: hidden;
    }

    .brand-signature-inner::before {
      content: '';
      position: absolute; inset: 0;
      background-image:
        linear-gradient(rgba(0, 240, 216, 0.035) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0, 240, 216, 0.035) 1px, transparent 1px);
      background-size: 40px 40px;
      pointer-events: none;
    }

    .brand-top-grid {
      position: relative; z-index: 2;
      display: grid;
      grid-template-columns: auto minmax(0, 1fr);
      gap: clamp(20px, 3.2vw, 40px);
      align-items: center;
    }

    .brand-emblem-stage {
      position: relative;
      width: clamp(148px, 16vw, 224px);
      aspect-ratio: 1 / 1;
      border-radius: 26px;
      padding: 4px;
      background: linear-gradient(135deg, rgba(0, 240, 216, 0.85), rgba(56, 189, 248, 0.25) 48%, rgba(245, 197, 66, 0.85));
      box-shadow: 0 0 54px rgba(0, 240, 216, 0.34), 0 0 32px rgba(245, 197, 66, 0.22);
      flex-shrink: 0;
    }

    .brand-emblem-core {
      position: relative; width: 100%; height: 100%;
      border-radius: 22px; overflow: hidden; background: #04070e;
    }

    .brand-emblem-core img {
      width: 100%; height: 100%; object-fit: cover; object-position: center 47%;
      display: block; transform: scale(1.09);
      animation: coreFloat 9s ease-in-out infinite alternate;
    }

    @keyframes coreFloat {
      0% { transform: scale(1.08) translateY(0px); }
      100% { transform: scale(1.13) translateY(-5px); }
    }

    .brand-wordmark-col { min-width: 0; }

    .telemetry-pill {
      display: inline-flex; flex-wrap: wrap; align-items: center; gap: 9px;
      padding: 6px 14px; border-radius: 999px;
      background: rgba(0, 240, 216, 0.11); border: 1px solid rgba(0, 240, 216, 0.38);
      font-family: var(--font-mono); font-size: 0.72rem; font-weight: 700;
      letter-spacing: 0.08em; text-transform: uppercase; color: var(--cyan);
      margin-bottom: 12px; max-width: 100%;
    }

    .pulse-dot {
      width: 8px; height: 8px; border-radius: 50%;
      background: var(--cyan); box-shadow: 0 0 12px var(--cyan);
      animation: pulseGlow 2.2s ease-in-out infinite; flex-shrink: 0;
    }

    @keyframes pulseGlow {
      0%, 100% { transform: scale(0.9); opacity: 0.75; }
      50% { transform: scale(1.3); opacity: 1; }
    }

    .hero-title {
      font-family: var(--font-tech);
      font-size: clamp(2.4rem, 5.8vw, 5.2rem);
      font-weight: 700;
      line-height: 0.94;
      letter-spacing: 0.02em;
      color: #ffffff;
      text-transform: uppercase;
      margin-bottom: 12px;
      text-shadow: 0 0 38px rgba(0, 240, 216, 0.28);
      overflow-wrap: break-word;
    }

    .hero-title .grad-cyan {
      background: linear-gradient(115deg, #ffffff 0%, #8bfcf0 38%, #38bdf8 72%, #f5c542 100%);
      -webkit-background-clip: text; background-clip: text; -webkit-text-fill-color: transparent;
    }

    .hero-lead {
      font-size: clamp(0.98rem, 1.38vw, 1.15rem);
      color: var(--text-secondary);
      max-width: 820px; line-height: 1.58;
    }
    .hero-lead strong { color: #ffffff; font-weight: 700; }

    /* F-7 Single-Source Auto-Synced Telemetry Strip Inside Brand Band */
    .brand-telemetry-strip {
      position: relative; z-index: 2;
      margin-top: 24px;
      padding-top: 20px;
      border-top: 1px solid rgba(255, 255, 255, 0.11);
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 12px;
    }

    .sync-stat {
      background: rgba(255, 255, 255, 0.045);
      border: 1px solid rgba(255, 255, 255, 0.1);
      border-radius: 14px;
      padding: 12px 15px;
    }

    .sync-stat-val {
      font-family: var(--font-tech);
      font-size: clamp(1.55rem, 2.5vw, 2.1rem);
      font-weight: 700; line-height: 1; color: #ffffff; margin-bottom: 5px;
    }
    .sync-stat-val.accent-cyan { color: var(--cyan); }
    .sync-stat-val.accent-gold { color: var(--gold); }
    .sync-stat-val.accent-emerald { color: #34d399; }

    .sync-stat-lbl {
      font-family: var(--font-mono); font-size: 0.65rem; font-weight: 700;
      color: #dce7f7; letter-spacing: 0.06em; text-transform: uppercase;
    }
    .sync-stat-basis {
      font-family: var(--font-mono); font-size: 0.6rem;
      color: var(--text-muted); margin-top: 3px; line-height: 1.35;
    }

    /* ================= DUAL DOORS BELOW THE BRAND SIGNATURE BAND ================= */
    .doors-row-section {
      margin: 0 0 28px;
    }

    .dual-doors {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 16px;
    }

    .door-card {
      border-radius: 20px; padding: 20px 22px;
      display: flex; flex-direction: column; justify-content: space-between; gap: 14px;
      overflow: hidden; border: 1px solid var(--border-subtle);
      background: var(--bg-surface); backdrop-filter: blur(18px);
      transition: transform 0.24s cubic-bezier(0.16, 1, 0.3, 1), border-color 0.24s ease, box-shadow 0.24s ease;
      min-width: 0;
    }
    .door-card:hover { transform: translateY(-3px); }
    .door-card-whop {
      border-color: rgba(0, 240, 216, 0.36);
      background: linear-gradient(145deg, rgba(14, 165, 233, 0.14) 0%, rgba(7, 13, 25, 0.94) 62%);
    }
    .door-card-whop:hover { border-color: var(--cyan); box-shadow: 0 16px 42px rgba(0, 240, 216, 0.18); }
    .door-card-hope {
      border-color: rgba(245, 197, 66, 0.4);
      background: linear-gradient(145deg, rgba(245, 197, 66, 0.14) 0%, rgba(12, 10, 18, 0.94) 62%);
    }
    .door-card-hope:hover { border-color: var(--gold); box-shadow: 0 16px 42px rgba(245, 197, 66, 0.2); }

    .door-top { display: flex; align-items: center; justify-content: space-between; gap: 8px; margin-bottom: 6px; }
    .door-kicker { font-family: var(--font-mono); font-size: 0.68rem; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase; }
    .door-card-whop .door-kicker { color: var(--cyan); }
    .door-card-hope .door-kicker { color: var(--gold); }
    .door-badge { font-family: var(--font-mono); font-size: 0.64rem; font-weight: 700; padding: 3px 9px; border-radius: 999px; text-transform: uppercase; letter-spacing: 0.06em; flex-shrink: 0; }
    .door-card-whop .door-badge { background: rgba(0, 240, 216, 0.15); color: var(--cyan); border: 1px solid rgba(0, 240, 216, 0.34); }
    .door-card-hope .door-badge { background: rgba(245, 197, 66, 0.16); color: var(--gold); border: 1px solid rgba(245, 197, 66, 0.38); }
    .door-title { font-family: var(--font-heading); font-size: 1.24rem; font-weight: 700; color: #ffffff; line-height: 1.2; margin-bottom: 6px; }
    .door-desc { font-size: 0.88rem; color: var(--text-secondary); line-height: 1.52; }
    .door-card .btn { width: 100%; }

    /* ================= A-2 + F-5 + F-6: TRIO ECOSYSTEM BANNER + ALL-15 FOUNDERS + 360° TURNTABLE ================= */
    .launch-banner {
      position: relative; margin: 0 0 34px; border-radius: var(--radius-xl); padding: 2px;
      background: linear-gradient(125deg, var(--ember) 0%, var(--gold) 32%, var(--cyan) 68%, var(--violet) 100%);
      box-shadow: 0 28px 90px rgba(0, 0, 0, 0.72), 0 0 70px rgba(255, 77, 46, 0.15), 0 0 55px rgba(0, 240, 216, 0.12);
    }

    .launch-banner-inner {
      position: relative; border-radius: calc(var(--radius-xl) - 2px);
      background:
        radial-gradient(ellipse 75% 65% at 15% 15%, rgba(255, 30, 86, 0.17), transparent 62%),
        radial-gradient(ellipse 65% 60% at 85% 25%, rgba(0, 240, 216, 0.15), transparent 62%),
        #060913;
      padding: clamp(22px, 3.6vw, 42px);
      overflow: hidden;
    }

    .launch-header { position: relative; z-index: 2; }
    .launch-eyebrow {
      display: inline-flex; flex-wrap: wrap; align-items: center; gap: 9px;
      padding: 7px 14px; border-radius: 999px;
      background: rgba(0, 240, 216, 0.12); border: 1px solid rgba(0, 240, 216, 0.42);
      font-family: var(--font-mono); font-size: 0.7rem; font-weight: 700;
      letter-spacing: 0.08em; text-transform: uppercase; color: #9bfef3;
      margin-bottom: 14px; max-width: 100%;
    }
    .launch-eyebrow .beacon { width: 9px; height: 9px; border-radius: 50%; background: var(--emerald); box-shadow: 0 0 12px var(--emerald); animation: pulseGlow 1.5s infinite; flex-shrink: 0; }
    .launch-headline { font-family: var(--font-tech); font-size: clamp(2.1rem, 4.6vw, 3.9rem); font-weight: 700; line-height: 0.98; color: #ffffff; margin-bottom: 10px; text-transform: uppercase; }
    .launch-headline .sep { color: var(--gold); margin: 0 3px; }
    .launch-status-line {
      font-family: var(--font-heading); font-size: clamp(1.05rem, 1.9vw, 1.42rem); font-weight: 700;
      background: linear-gradient(90deg, #ff7b54 0%, #f5c542 48%, #00f0d8 100%);
      -webkit-background-clip: text; background-clip: text; -webkit-text-fill-color: transparent;
      margin-bottom: 12px;
    }
    .launch-desc { font-size: 0.96rem; color: var(--text-secondary); max-width: 860px; line-height: 1.62; margin-bottom: 20px; }

    .launch-pillars { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; }
    .pillar-box { background: rgba(255, 255, 255, 0.045); border: 1px solid rgba(255, 255, 255, 0.12); border-radius: 16px; padding: 15px 16px; }
    .pillar-tag { display: inline-block; font-family: var(--font-mono); font-size: 0.62rem; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; padding: 3px 8px; border-radius: 6px; margin-bottom: 8px; }
    .tag-soon { background: rgba(255, 77, 46, 0.2); color: #ffab98; border: 1px solid rgba(255, 77, 46, 0.45); }
    .tag-live { background: rgba(16, 185, 129, 0.18); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.42); }
    .tag-yt { background: rgba(255, 30, 86, 0.2); color: #ffb5c7; border: 1px solid rgba(255, 30, 86, 0.45); }
    .pillar-box h3 { font-family: var(--font-heading); font-size: 0.98rem; font-weight: 700; color: #ffffff; margin-bottom: 5px; }
    .pillar-box p { font-size: 0.83rem; color: var(--text-secondary); line-height: 1.5; }

    /* F-5 & F-6: ALL-15 FOUNDER HANGAR + FULL-FIGURE FULL-BLOCK 360° TURNTABLE */
    .founders-showcase { position: relative; z-index: 2; margin-top: 24px; display: flex; flex-direction: column; gap: 20px; }
    .founders-group-stage { display: flex; flex-direction: column; gap: 10px; }
    .founders-group-bar { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px 14px; }
    .founders-group-kicker { font-family: var(--font-mono); font-size: 0.72rem; font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase; color: var(--cyan); }
    .founders-group-pill { font-family: var(--font-mono); font-size: 0.62rem; font-weight: 700; letter-spacing: 0.07em; text-transform: uppercase; color: var(--gold); padding: 4px 10px; border-radius: 999px; background: rgba(245, 197, 66, 0.13); border: 1px solid rgba(245, 197, 66, 0.36); white-space: nowrap; }

    .founders-group-frame {
      width: 100%; aspect-ratio: 16 / 9; border-radius: 18px; overflow: hidden;
      background: #040710; border: 1px solid rgba(0, 240, 216, 0.3);
      box-shadow: 0 22px 54px rgba(0, 0, 0, 0.64);
    }
    .founders-group-frame img { width: 100%; height: 100%; object-fit: cover; object-position: center center; display: block; }

    .founder-stage {
      position: relative;
      display: grid;
      grid-template-columns: minmax(0, 400px) minmax(0, 1fr);
      gap: 20px;
      align-items: start;
      min-width: 0;
    }

    /* F-6 + FOLD-FIX: ONE UNIFIED FULL-FIGURE 2:3 360° TURNTABLE COMPONENT (x15 FOUNDERS) */
    .founder-spotlight {
      position: relative;
      display: flex; flex-direction: column;
      border-radius: 20px; overflow: hidden; width: 100%;
      background: #040710;
      border: 1px solid rgba(0, 240, 216, 0.38);
      box-shadow: 0 24px 60px rgba(0, 0, 0, 0.65), 0 0 32px rgba(0, 240, 216, 0.1);
      min-width: 0;
    }

    .turntable-stage {
      position: relative;
      width: 100%;
      aspect-ratio: 2 / 3;
      overflow: hidden;
      background: #040710;
      cursor: grab;
      touch-action: pan-y;
      user-select: none;
      -webkit-user-select: none;
      outline: none;
    }
    .turntable-stage:focus-visible { box-shadow: inset 0 0 0 2px var(--cyan); }
    .turntable-stage.dragging { cursor: grabbing; }

    /* EXACT 2:3 FULL-FIGURE CONTAINMENT: FILLS 100% EDGE-TO-EDGE, ZERO CROPPING AT ANY VIEWPORT */
    .turntable-stage img {
      width: 100%;
      height: 100%;
      object-fit: contain;
      object-position: center center;
      display: block;
      pointer-events: none;
      -webkit-user-drag: none;
    }

    /* REAL 3D GLB FOUNDER VIEWER INSIDE THE EXACT SAME 2:3 UNIFIED TURNTABLE SLOT */
    .turntable-stage model-viewer {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      display: none;
      background:
        radial-gradient(ellipse 70% 55% at 50% 82%, rgba(0, 240, 216, 0.14), transparent 70%),
        radial-gradient(ellipse 75% 65% at 50% 28%, rgba(245, 197, 66, 0.09), transparent 72%),
        url('/static/founders/turntable/prime/0.webp?v=20261227f7') center center / cover no-repeat;
      --poster-color: #040710;
      --progress-bar-color: #00f0d8;
      --progress-bar-height: 3px;
    }
    .turntable-stage.mode-3d model-viewer { display: block; background: radial-gradient(ellipse 74% 50% at 50% 86%, rgba(0, 240, 216, 0.17), transparent 68%), radial-gradient(ellipse 72% 58% at 50% 24%, rgba(245, 197, 66, 0.10), transparent 70%), linear-gradient(180deg, #07101f 0%, #050a14 55%, #091322 100%); }
    .turntable-stage.mode-3d > img { display: none; }
    .tt-badge.is-3d { border-color: rgba(245, 197, 66, 0.65); color: var(--gold); }

    .turntable-hud-top {
      position: absolute; top: 10px; left: 10px; right: 10px;
      display: flex; align-items: center; justify-content: space-between; gap: 6px;
      pointer-events: none;
    }

    .tt-badge {
      display: inline-flex; align-items: center; gap: 6px;
      padding: 4px 9px; border-radius: 999px;
      background: rgba(4, 8, 18, 0.84); backdrop-filter: blur(8px);
      border: 1px solid rgba(0, 240, 216, 0.45);
      font-family: var(--font-mono); font-size: 0.62rem; font-weight: 700;
      letter-spacing: 0.07em; text-transform: uppercase; color: var(--cyan);
    }

    .tt-angle-pill {
      padding: 4px 10px; border-radius: 999px;
      background: rgba(4, 8, 18, 0.88); backdrop-filter: blur(8px);
      border: 1px solid rgba(245, 197, 66, 0.52);
      font-family: var(--font-mono); font-size: 0.65rem; font-weight: 700;
      color: var(--gold); letter-spacing: 0.06em;
    }

    /* DOCKED UNIFIED CONTROL DECK BELOW THE 2:3 FIGURE — ZERO BOOT OVERLAP, IDENTICAL x15 */
    .turntable-deck {
      display: flex; flex-direction: column; gap: 8px;
      padding: 10px 12px;
      background: rgba(6, 12, 24, 0.98);
      border-top: 1px solid rgba(0, 240, 216, 0.22);
    }

    .turntable-controls-row {
      display: grid;
      grid-template-columns: 44px minmax(0, 1fr) auto 44px;
      align-items: center;
      gap: 8px;
    }

    .tt-btn {
      min-width: 44px; height: 38px; padding: 0 11px; border-radius: 10px;
      border: 1px solid rgba(0, 240, 216, 0.42);
      background: rgba(0, 240, 216, 0.12); color: #ffffff;
      font-family: var(--font-mono); font-size: 0.78rem; font-weight: 700;
      cursor: pointer; touch-action: manipulation;
      display: inline-flex; align-items: center; justify-content: center;
      transition: background 0.16s ease, border-color 0.16s ease, transform 0.12s ease;
    }
    .tt-btn:hover { background: var(--cyan); color: #030712; }
    .tt-btn:active { transform: scale(0.96); }
    .tt-btn.active { background: var(--gold); border-color: var(--gold); color: #090602; }

    .tt-deck-hint {
      text-align: center;
      font-family: var(--font-mono); font-size: 0.66rem; font-weight: 700;
      letter-spacing: 0.06em; text-transform: uppercase;
      color: var(--text-secondary);
      white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
    }

    .tt-dots {
      display: flex; align-items: stretch; gap: 6px; width: 100%;
    }
    .tt-dot {
      flex: 1 1 0; min-width: 0; min-height: 34px; padding: 4px 2px;
      border-radius: 8px;
      border: 1px solid rgba(255, 255, 255, 0.16);
      background: rgba(255, 255, 255, 0.05);
      color: var(--text-secondary);
      font-family: var(--font-mono); font-size: 0.64rem; font-weight: 700;
      cursor: pointer; touch-action: manipulation;
      display: inline-flex; align-items: center; justify-content: center;
      transition: background 0.15s ease, border-color 0.15s ease, color 0.15s ease;
    }
    .tt-dot:hover { border-color: rgba(0, 240, 216, 0.55); color: #ffffff; }
    .tt-dot.active {
      background: rgba(0, 240, 216, 0.22);
      border-color: var(--cyan);
      color: var(--cyan);
      box-shadow: 0 0 12px rgba(0, 240, 216, 0.28);
    }

    .founder-spotlight-meta {
      flex: 0 0 auto; padding: 13px 16px 15px;
      background: linear-gradient(180deg, rgba(6, 11, 22, 0.98), rgba(4, 7, 15, 1));
      border-top: 1px solid rgba(255, 255, 255, 0.1);
    }
    .founder-meta-kicker { font-family: var(--font-mono); font-size: 0.68rem; font-weight: 700; letter-spacing: 0.13em; text-transform: uppercase; color: var(--cyan); margin-bottom: 3px; display: block; }
    .founder-meta-name { font-family: var(--font-tech); font-size: 1.68rem; font-weight: 700; letter-spacing: 0.04em; color: #ffffff; line-height: 1.06; }
    .founder-meta-role { font-size: 0.84rem; color: var(--text-secondary); margin-top: 4px; line-height: 1.45; }
    .founder-meta-turntable-note { font-family: var(--font-mono); font-size: 0.64rem; color: var(--gold); margin-top: 7px; letter-spacing: 0.04em; }

    /* F-6 FULL-FIGURE 2:3 ROSTER THUMBNAILS (ZERO CROPPED HEADS/BOOTS AT ALL VIEWPORTS) */
    .founder-roster-btns {
      display: grid; grid-template-columns: repeat(5, minmax(0, 1fr));
      gap: 10px; align-content: start;
    }

    .founder-pick {
      position: relative; display: flex; flex-direction: column;
      border-radius: 14px; overflow: hidden;
      border: 2px solid rgba(255, 255, 255, 0.14);
      background: #050a14; padding: 0; cursor: pointer; min-width: 0;
      transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
    }

    .founder-pick-thumb {
      width: 100%; aspect-ratio: 2 / 3;
      padding: 0; overflow: hidden; background: #040710;
    }

    .founder-pick img {
      width: 100%; height: 100%;
      object-fit: contain; object-position: center center;
      display: block; opacity: 0.94; transition: opacity 0.18s ease, transform 0.25s ease;
    }

    .founder-pick span {
      flex: 0 0 auto; display: block; width: 100%; padding: 6px 4px 7px;
      background: rgba(5, 9, 18, 0.98); border-top: 1px solid rgba(255, 255, 255, 0.09);
      font-family: var(--font-mono); font-size: 0.62rem; font-weight: 700;
      color: #e6f2ff; text-align: center; text-transform: uppercase;
      letter-spacing: 0.04em; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
    }

    .founder-pick:hover { border-color: rgba(0, 240, 216, 0.56); transform: translateY(-2px); }
    .founder-pick:hover img, .founder-pick.active img { opacity: 1; transform: scale(1.03); }
    .founder-pick.active { border-color: var(--cyan); box-shadow: 0 0 18px rgba(0, 240, 216, 0.45); transform: translateY(-2px); }
    .founder-pick.active span { color: var(--cyan); }

    .follow-dock { position: relative; z-index: 2; margin-top: 24px; padding-top: 20px; border-top: 1px solid rgba(255, 255, 255, 0.11); display: flex; flex-direction: column; gap: 12px; }
    .follow-dock-label { font-family: var(--font-mono); font-size: 0.72rem; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase; color: var(--text-secondary); display: flex; align-items: center; gap: 8px; }
    .follow-dock-primary, .follow-dock-socials { display: flex; flex-wrap: wrap; gap: 10px; }

    /* ================= SECTION HEADERS ================= */
    .sec { margin-bottom: 34px; position: relative; }
    main > .sec:last-child { margin-bottom: 0; }
    .sec-head { display: flex; align-items: flex-end; justify-content: space-between; gap: 18px; flex-wrap: wrap; margin-bottom: 20px; }
    .sec-head-center { text-align: center; max-width: 820px; margin: 0 auto 20px; }
    .sec-tag { display: inline-flex; align-items: center; gap: 8px; font-family: var(--font-mono); font-size: 0.72rem; font-weight: 700; letter-spacing: 0.15em; text-transform: uppercase; color: var(--cyan); margin-bottom: 8px; }
    .sec-tag.gold { color: var(--gold); }
    .sec-title { font-family: var(--font-display); font-size: clamp(1.95rem, 3.8vw, 3.1rem); font-weight: 700; line-height: 1.06; letter-spacing: -0.03em; color: #ffffff; }
    .sec-desc { margin-top: 10px; font-size: 0.98rem; color: var(--text-secondary); max-width: 680px; line-height: 1.62; }
    .sec-head-center .sec-desc { margin-left: auto; margin-right: auto; }

    /* ================= 4 ART-BACKED PILLARS ================= */
    .pillar-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px; }
    .pillar-card { border-radius: var(--radius-lg); background: linear-gradient(165deg, rgba(14, 24, 44, 0.92) 0%, rgba(6, 11, 22, 0.97) 100%); border: 1px solid rgba(0, 240, 216, 0.22); overflow: hidden; display: flex; flex-direction: column; box-shadow: 0 18px 50px rgba(0, 0, 0, 0.5); transition: transform 0.26s ease, border-color 0.26s ease; }
    .pillar-card:hover { transform: translateY(-4px); border-color: var(--cyan); }
    .pillar-card.pillar-gold { border-color: rgba(245, 197, 66, 0.3); background: linear-gradient(165deg, rgba(28, 22, 12, 0.92) 0%, rgba(8, 11, 20, 0.97) 100%); }
    .pillar-card.pillar-gold:hover { border-color: var(--gold); }
    .pillar-art-wrap { position: relative; width: 100%; aspect-ratio: 16 / 9; background: #04070e; overflow: hidden; border-bottom: 1px solid rgba(255, 255, 255, 0.08); }
    .pillar-art-wrap img { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform 0.45s ease; }
    .pillar-card:hover .pillar-art-wrap img { transform: scale(1.04); }
    .pillar-art-scrim { position: absolute; inset: 0; background: linear-gradient(180deg, transparent 45%, rgba(6, 11, 22, 0.85) 100%); pointer-events: none; }
    .pillar-badge-overlay { position: absolute; left: 18px; bottom: 14px; font-family: var(--font-mono); font-size: 0.7rem; font-weight: 700; letter-spacing: 0.13em; text-transform: uppercase; padding: 5px 11px; border-radius: 999px; background: rgba(4, 8, 18, 0.84); border: 1px solid rgba(0, 240, 216, 0.42); color: var(--cyan); }
    .pillar-gold .pillar-badge-overlay { border-color: rgba(245, 197, 66, 0.48); color: var(--gold); }
    .pillar-body { padding: 18px 22px 20px; display: flex; flex-direction: column; justify-content: space-between; gap: 12px; flex: 1; }
    .pillar-body h3 { font-family: var(--font-heading); font-size: 1.32rem; font-weight: 700; color: #ffffff; line-height: 1.2; margin-bottom: 6px; }
    .pillar-body p { font-size: 0.98rem; color: #eef5ff; line-height: 1.54; }
    .spec-chips { display: flex; flex-wrap: wrap; gap: 8px; }
    .spec-chip { font-family: var(--font-mono); font-size: 0.68rem; font-weight: 600; padding: 5px 10px; border-radius: 8px; background: rgba(255, 255, 255, 0.065); border: 1px solid rgba(255, 255, 255, 0.12); color: #edf4ff; }

    /* ================= F-3: WHOP STOREFRONT (ZERO PRICES ON SITE, NFL FIRST -> TITAN -> NEXUS/NYX/WARDEN) ================= */
    .whop-terminal {
      border-radius: var(--radius-xl);
      background: linear-gradient(155deg, rgba(12, 22, 42, 0.92) 0%, rgba(5, 9, 18, 0.97) 100%);
      border: 1px solid rgba(0, 240, 216, 0.28);
      padding: clamp(20px, 2.6vw, 30px);
      box-shadow: 0 24px 70px rgba(0, 0, 0, 0.55);
      position: relative; overflow: hidden;
    }
    .whop-terminal::before { content: ''; position: absolute; top: 0; left: 0; right: 0; height: 2px; background: linear-gradient(90deg, transparent, var(--cyan), var(--gold), transparent); }
    .whop-header { display: flex; align-items: flex-end; justify-content: space-between; gap: 18px; flex-wrap: wrap; margin-bottom: 20px; }
    .whop-actions-top { display: flex; flex-wrap: wrap; gap: 10px; }

    .whop-tier-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(265px, 1fr)); gap: 14px; margin-bottom: 18px; }
    .whop-item { background: rgba(255, 255, 255, 0.04); border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 16px; padding: 18px; display: flex; flex-direction: column; justify-content: space-between; gap: 12px; transition: border-color 0.22s ease, transform 0.22s ease, background 0.22s ease; }
    .whop-item:hover { border-color: rgba(0, 240, 216, 0.45); background: rgba(0, 240, 216, 0.06); transform: translateY(-2px); }
    .whop-item.vip-nfl { border-color: rgba(0, 240, 216, 0.52); background: linear-gradient(155deg, rgba(0, 240, 216, 0.12), rgba(14, 165, 233, 0.07) 55%, rgba(6, 11, 22, 0.94)); box-shadow: 0 0 26px rgba(0, 240, 216, 0.12); }
    .whop-item.vip-gold { border-color: rgba(245, 197, 66, 0.3); background: linear-gradient(160deg, rgba(245, 197, 66, 0.08), rgba(255, 255, 255, 0.03)); }
    .whop-item.vip-gold:hover { border-color: var(--gold); }
    .whop-item-top { display: flex; align-items: center; justify-content: space-between; gap: 8px; margin-bottom: 6px; }
    .whop-item-cat { font-family: var(--font-mono); font-size: 0.64rem; font-weight: 700; letter-spacing: 0.09em; text-transform: uppercase; color: var(--cyan); }
    .whop-item.vip-gold .whop-item-cat { color: var(--gold); }
    .whop-door-tag { font-family: var(--font-mono); font-size: 0.64rem; font-weight: 700; color: #dbeafe; background: rgba(255, 255, 255, 0.09); padding: 3px 8px; border-radius: 8px; white-space: nowrap; text-transform: uppercase; letter-spacing: 0.05em; }
    .whop-item.vip-nfl .whop-door-tag { background: rgba(0, 240, 216, 0.2); color: var(--cyan); border: 1px solid rgba(0, 240, 216, 0.42); }
    .whop-item h3 { font-family: var(--font-heading); font-size: 1.06rem; font-weight: 700; color: #ffffff; line-height: 1.25; margin-bottom: 5px; }
    .whop-item p { font-size: 0.85rem; color: var(--text-secondary); line-height: 1.52; }
    .whop-item-actions { margin-top: auto; }
    .whop-item-actions .btn { width: 100%; }

    .whop-kits-strip { padding-top: 16px; border-top: 1px solid rgba(255, 255, 255, 0.09); display: flex; flex-direction: column; gap: 10px; }
    .whop-kits-label { font-family: var(--font-mono); font-size: 0.72rem; font-weight: 700; letter-spacing: 0.11em; text-transform: uppercase; color: var(--text-secondary); }
    .whop-kits-buttons { display: flex; flex-wrap: wrap; gap: 9px; }

    /* ================= $HOPE CHARITY COIN ================= */
    .hope-panel {
      border-radius: var(--radius-xl);
      background:
        radial-gradient(ellipse 65% 75% at 18% 50%, rgba(245, 197, 66, 0.16), transparent 65%),
        radial-gradient(ellipse 55% 60% at 88% 20%, rgba(255, 154, 46, 0.12), transparent 65%),
        rgba(12, 11, 18, 0.94);
      border: 1px solid rgba(245, 197, 66, 0.36);
      padding: clamp(18px, 2.4vw, 28px);
      display: grid; grid-template-columns: minmax(0, 0.76fr) minmax(0, 1.24fr);
      gap: 28px; align-items: center;
      box-shadow: 0 24px 70px rgba(0, 0, 0, 0.55);
    }
    .hope-art-frame { position: relative; max-width: 370px; width: 100%; margin: 0 auto; border-radius: 50%; padding: 8px; background: linear-gradient(135deg, rgba(245, 197, 66, 0.74), rgba(255, 154, 46, 0.32), rgba(0, 240, 216, 0.24)); box-shadow: 0 0 65px rgba(245, 197, 66, 0.26); }
    .hope-art-inner { position: relative; border-radius: 50%; overflow: hidden; background: #14110b; }
    .hope-art-inner img { width: 100%; aspect-ratio: 1 / 1; object-fit: cover; transform: scale(1.06); display: block; }
    .hope-split-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; margin: 14px 0 16px; }
    .hope-split-box { background: rgba(245, 197, 66, 0.075); border: 1px solid rgba(245, 197, 66, 0.28); border-radius: 14px; padding: 14px 16px; }
    .hope-split-val { font-family: var(--font-tech); font-size: 1.85rem; font-weight: 700; color: var(--gold); line-height: 1; margin-bottom: 5px; }
    .hope-split-lbl { font-size: 0.85rem; color: var(--text-secondary); line-height: 1.45; }
    .hope-actions { display: flex; flex-wrap: wrap; gap: 12px; margin-bottom: 16px; }
    .hope-disclaimer { font-size: 0.78rem; color: var(--text-muted); line-height: 1.6; max-width: 620px; }

    /* ================= FLEET GRID ================= */
    .fleet-status-strip { display: flex; flex-wrap: wrap; justify-content: center; gap: 10px; margin-bottom: 22px; }
    .fleet-stat-pill { display: inline-flex; align-items: center; gap: 7px; padding: 7px 14px; border-radius: 999px; background: rgba(255, 255, 255, 0.045); border: 1px solid rgba(255, 255, 255, 0.12); font-family: var(--font-mono); font-size: 0.7rem; font-weight: 600; color: var(--text-secondary); }
    .fleet-stat-pill strong { color: var(--cyan); }
    .fleet-stat-pill.gold strong { color: var(--gold); }

    .fleet-controls { display: flex; flex-direction: column; gap: 14px; margin-bottom: 24px; }
    .search-bar-wrap { max-width: 600px; width: 100%; margin: 0 auto; position: relative; }
    .search-bar-wrap svg { position: absolute; left: 16px; top: 50%; transform: translateY(-50%); color: var(--text-muted); pointer-events: none; }
    .fleet-search { width: 100%; min-height: 48px; padding: 12px 18px 12px 46px; border-radius: 14px; background: rgba(11, 18, 32, 0.92); border: 1px solid rgba(255, 255, 255, 0.15); color: #ffffff; font-family: var(--font-body); font-size: 0.94rem; outline: none; }
    .fleet-search:focus { border-color: var(--cyan); box-shadow: 0 0 0 3px rgba(0, 240, 216, 0.14); }
    .filter-rail { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; }
    .filter-btn { min-height: 40px; padding: 8px 14px; border-radius: 999px; background: rgba(255, 255, 255, 0.045); border: 1px solid rgba(255, 255, 255, 0.12); color: var(--text-secondary); font-family: var(--font-heading); font-size: 0.8rem; font-weight: 600; cursor: pointer; }
    .filter-btn.active { background: var(--cyan); color: #030712; border-color: var(--cyan); font-weight: 700; }

    .fleet-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(292px, 1fr)); gap: 14px; }
    .fleet-card { background: var(--bg-surface); border: 1px solid var(--border-subtle); border-radius: 17px; padding: 17px; display: flex; flex-direction: column; gap: 10px; transition: transform 0.2s ease, border-color 0.2s ease; }
    .fleet-card.is-flagship { border-color: rgba(0, 240, 216, 0.26); background: linear-gradient(155deg, rgba(0, 240, 216, 0.06) 0%, rgba(10, 17, 31, 0.9) 55%); }
    .fleet-card:hover { transform: translateY(-3px); border-color: rgba(0, 240, 216, 0.45); }
    .fleet-card-head { display: flex; align-items: center; gap: 12px; }
    .fleet-card-icon { width: 56px; height: 56px; border-radius: 13px; object-fit: cover; flex-shrink: 0; border: 1px solid rgba(0, 240, 216, 0.24); background: #091326; }
    .fleet-card-meta { min-width: 0; flex: 1; }
    .fleet-card-cat { font-family: var(--font-mono); font-size: 0.63rem; color: #34d399; text-transform: uppercase; letter-spacing: 0.08em; font-weight: 700; margin-bottom: 3px; }
    .fleet-card.is-flagship .fleet-card-cat { color: var(--cyan); }
    .fleet-card-title { font-family: var(--font-heading); font-size: 1rem; font-weight: 700; color: #ffffff; line-height: 1.24; overflow-wrap: anywhere; }
    .fleet-card-sub { color: var(--text-secondary); font-size: 0.84rem; line-height: 1.5; flex: 1; }
    .fleet-card-actions { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; padding-top: 10px; border-top: 1px solid rgba(255, 255, 255, 0.075); margin-top: auto; }
    .fleet-card-actions .btn-play,
    .fleet-card-actions .btn-ios { width: 100%; min-height: 44px; padding: 6px 10px; }
    .fleet-card-actions .btn-ios { gap: 7px; }
    .ios-door-stack { display: flex; flex-direction: column; align-items: flex-start; text-align: left; line-height: 1.12; }
    .ios-door-main { font-size: 0.76rem; font-weight: 700; color: #f1f5f9; }
    .ios-door-sub { font-family: var(--font-mono); font-size: 0.58rem; font-weight: 600; color: #94a3b8; letter-spacing: 0.04em; text-transform: uppercase; margin-top: 2px; }
    .fleet-card-actions .btn-details-full { grid-column: 1 / -1; width: 100%; min-height: 36px; }
    .fleet-stat-pill.ios strong { color: #e2e8f0; }
    .fleet-footer-actions { display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 12px; margin-top: 20px; }

    /* ================= FOOTER ================= */
    .site-footer { position: relative; z-index: 2; border-top: 1px solid rgba(255, 255, 255, 0.09); background: rgba(2, 4, 9, 0.97); padding: 32px 20px 26px; }
    .footer-inner { max-width: 1380px; margin: 0 auto; }
    .footer-grid { display: grid; grid-template-columns: minmax(0, 1.3fr) repeat(3, minmax(0, 1fr)); gap: 30px; margin-bottom: 32px; }
    .footer-col h4 { font-family: var(--font-mono); font-size: 0.72rem; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase; color: var(--cyan); margin-bottom: 14px; }
    .footer-btn-stack { display: flex; flex-wrap: wrap; gap: 8px; }
    .footer-btn-stack .btn { min-height: 38px; padding: 8px 13px; font-size: 0.78rem; border-radius: 10px; }
    .footer-brand-desc { margin-top: 14px; font-size: 0.87rem; color: var(--text-secondary); max-width: 380px; line-height: 1.65; }
    .footer-bottom { padding-top: 22px; border-top: 1px solid rgba(255, 255, 255, 0.08); display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 14px; font-size: 0.8rem; color: var(--text-muted); }
    .status-badge { display: inline-flex; align-items: center; gap: 8px; padding: 7px 14px; border-radius: 999px; background: rgba(16, 185, 129, 0.1); border: 1px solid rgba(16, 185, 129, 0.34); font-family: var(--font-mono); font-size: 0.7rem; font-weight: 600; color: #34d399; max-width: 100%; }
    .status-badge::before { content: ''; width: 7px; height: 7px; border-radius: 50%; background: #10b981; box-shadow: 0 0 8px #10b981; flex-shrink: 0; }

    /* ================= A-3 + FOLD-FIX: 3-VIEWPORT-CLASS PARITY (DESKTOP 1440 / FOLD7 1104 & 884 / PHONE 390) ================= */
    @media (max-width: 1180px) {
      /* Fold7 Landscape (1104x884) & Wide Tablet: keep 2-column stage with exact 2:3 spotlight! */
      .founder-stage { grid-template-columns: minmax(0, 340px) minmax(0, 1fr); gap: 16px; }
      .hope-panel { grid-template-columns: 1fr; gap: 24px; }
      .pillar-grid { grid-template-columns: 1fr; }
      .brand-telemetry-strip { grid-template-columns: repeat(2, minmax(0, 1fr)); }
      .footer-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    }

    @media (max-width: 960px) {
      html { scroll-padding-top: 116px; }
      .header-inner { padding: 8px 12px; gap: 8px; }
      /* Keep all 4 flagship doors 1-tap reachable on tablet/mobile in a crisp 4-column bar! */
      .flagship-doors-nav {
        order: 3; width: 100%;
        display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 6px;
      }
      .nav-door { padding: 6px 4px; font-size: 0.74rem; min-height: 34px; }

      /* Fold7 Portrait (884x1104): stay 2-column with 336x504 full-figure turntable beside 3-col roster! */
      .founder-stage { grid-template-columns: minmax(0, 336px) minmax(0, 1fr); gap: 14px; }
      .founder-roster-btns { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px; }
      .founder-pick span { font-size: 0.58rem; padding: 5px 3px 6px; }
    }

    @media (max-width: 759px) {
      .brand-tag { display: none; }
      .brand-name { font-size: 0.84rem; letter-spacing: 0.06em; }
      .brand-mark { width: 30px; height: 30px; }
      .headline-doors-bar .btn { min-height: 34px; padding: 6px 11px; font-size: 0.75rem; }

      main { padding: 12px 14px 28px; }
      .brand-top-grid { grid-template-columns: 1fr; text-align: center; justify-items: center; gap: 16px; }
      .brand-emblem-stage { width: 146px; }
      .hero-title { font-size: clamp(2.15rem, 11vw, 3.1rem); }
      .telemetry-pill { font-size: 0.64rem; padding: 5px 11px; justify-content: center; }
      .brand-telemetry-strip { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 9px; margin-top: 18px; padding-top: 16px; }
      .sync-stat { padding: 10px 11px; text-align: left; }

      .dual-doors, .launch-pillars, .hope-split-grid, .fleet-grid { grid-template-columns: minmax(0, 1fr); }

      /* Phone (390x844): centered 2:3 turntable (never stretches wider than 340px), zero head/boot crop */
      .founder-stage { grid-template-columns: minmax(0, 1fr); gap: 16px; }
      .founder-spotlight { max-width: 340px; margin: 0 auto; }
      .founder-roster-btns { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px; }
      .founder-pick span { font-size: 0.56rem; padding: 5px 3px 6px; }

      .follow-dock-primary .btn,
      .hope-actions .btn,
      .whop-actions-top .btn,
      .fleet-footer-actions .btn { width: 100%; }

      .footer-grid { grid-template-columns: 1fr; gap: 24px; }
    }

    @media (prefers-reduced-motion: reduce) {
      *, *::before, *::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; }
      #neuralCanvas { display: none; }
    }
  </style>
</head>
<body>
  <div class="cosmos-bg" aria-hidden="true">
    <div class="cosmos-grid"></div>
    <div class="cosmos-orb orb-cyan"></div>
    <div class="cosmos-orb orb-gold"></div>
    <div class="cosmos-orb orb-ember"></div>
  </div>
  <canvas id="neuralCanvas" aria-hidden="true"></canvas>

  <!-- ================= F-4: STICKY COMMAND BAR — SWEAT · iBOT · YouTube · ACI ALONGSIDE WHOP & $HOPE ================= -->
  <header class="site-header">
    <div class="header-inner">
      <a href="#top" class="brand-btn" aria-label="Sovereign Developers Home">
        <span class="brand-mark" aria-hidden="true">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none">
            <path d="M18.178 8c5.096 0 5.096 8 0 8-5.095 0-7.133-8-12.739-8-4.585 0-4.585 8 0 8 5.606 0 7.644-8 12.74-8z" stroke="#00f0d8" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
        </span>
        <span class="brand-copy">
          <span class="brand-name">SOVEREIGN</span>
          <span class="brand-tag">AI FLEET STUDIO</span>
        </span>
      </a>

      <nav class="flagship-doors-nav" aria-label="Flagship doors: SWEAT, iBOT, YouTube, and ACI">
        <a href="#coming-soon" class="nav-door nav-door-sweat">SWEAT</a>
        <a href="https://play.google.com/store/apps/details?id=com.base6a110c4a0e2c0b52f6e01e32.app" target="_blank" rel="noopener" class="nav-door nav-door-ibot">iBOT</a>
        <a href="https://www.youtube.com/@sovereignibot" target="_blank" rel="noopener" class="nav-door nav-door-yt">YouTube</a>
        <a href="/aci-demo/" class="nav-door nav-door-aci">ACI</a>
      </nav>

      <div class="headline-doors-bar" role="group" aria-label="Whop Store and HOPE Coin">
        <a href="https://whop.com/sovereigndevelopers" target="_blank" rel="noopener" class="btn btn-whop">
          <span>WHOP</span>
        </a>
        <a href="https://pump.fun/coin/5nCAk8Hv2Kburi58gemitNykTEVDE2Qj6nTz2mk6pump" target="_blank" rel="noopener" class="btn btn-hope">
          <span>$HOPE</span>
        </a>
      </div>
    </div>
  </header>

  <main id="top">
    <!-- ================= F-8: FULL-WIDTH GLOWING BRAND SIGNATURE BAND AT THE VERY TOP (ABOVE DOOR 01 & DOOR 02) ================= -->
    <section class="brand-signature-band" aria-label="Sovereign Developers House Signature">
      <div class="brand-signature-inner">
        <div class="brand-top-grid">
          <div class="brand-emblem-stage">
            <div class="brand-emblem-core">
              <img src="/static/hero-chip.jpg" alt="Sovereign Developers Quantum Core Emblem" width="320" height="320" />
            </div>
          </div>

          <div class="brand-wordmark-col">
            <div class="telemetry-pill">
              <span class="pulse-dot"></span>
              <span>Sovereign Core // Auto-Synced Play API Telemetry (<span data-count-date>__DATE_LABEL__</span>)</span>
            </div>

            <h1 class="hero-title">
              SOVEREIGN <span class="grad-cyan">DEVELOPERS</span>
            </h1>

            <p class="hero-lead">
              <strong>An autonomous AI engineering studio shipping real software at scale.</strong>
              Published on Google Play under <strong>DiGiTalSoul</strong> &mdash; expanding to the <strong>Apple App Store</strong> with the iOS launch &mdash; operating live VIP signal &amp; prediction products on <strong>Whop</strong>, funding pediatric care through <strong>$HOPE</strong>, and uniting <strong>iBot Social</strong>, <strong>@sovereignibot</strong>, and <strong>Sweat: Sector Zero</strong>.
            </p>
          </div>
        </div>

        <!-- F-7: SINGLE-SOURCE AUTO-SYNCED COUNTS (SEPARATE BASES, DATE-STAMPED, NEVER BLENDED) -->
        <div class="brand-telemetry-strip" aria-label="Auto-synced Google Play counts">
          <div class="sync-stat">
            <div class="sync-stat-val accent-cyan" data-count-key="live_in_production">__LIVE_PROD__</div>
            <div class="sync-stat-lbl">Live in Production</div>
            <div class="sync-stat-basis">Play API v3 + Store HTTP 200 &bull; <span data-count-date>__DATE_LABEL__</span></div>
          </div>
          <div class="sync-stat">
            <div class="sync-stat-val accent-gold" data-count-key="in_review">__IN_REVIEW__</div>
            <div class="sync-stat-lbl">In Review on Play</div>
            <div class="sync-stat-basis">Uploaded to prod track, pending public &bull; <span data-count-date>__DATE_LABEL__</span></div>
          </div>
          <div class="sync-stat">
            <div class="sync-stat-val" data-count-key="console_total_listings">__CONSOLE_TOTAL__</div>
            <div class="sync-stat-lbl">Console Active Listings</div>
            <div class="sync-stat-basis">Play Console verified read &bull; <span data-console-date>__CONSOLE_DATE__</span></div>
          </div>
          <div class="sync-stat">
            <div class="sync-stat-val accent-emerald" data-count-key="site_catalog_profiled">__SITE_PROFILED__</div>
            <div class="sync-stat-lbl">Profiled App Pages</div>
            <div class="sync-stat-basis">Full catalog cards below &bull; <span data-count-date>__DATE_LABEL__</span></div>
          </div>
        </div>
      </div>
    </section>

    <!-- ================= COMMERCE & MISSION DOORS (CLEANLY BELOW THE BRAND SIGNATURE BAND) ================= -->
    <section class="doors-row-section" aria-label="Primary Doors: Whop Store and HOPE Coin">
      <div class="dual-doors">
        <div class="door-card door-card-whop glow-card">
          <div>
            <div class="door-top">
              <span class="door-kicker">Door 01 &bull; Official Storefront</span>
              <span class="door-badge">Pricing on Whop</span>
            </div>
            <h2 class="door-title">WHOP Store &amp; VIP Suites</h2>
            <p class="door-desc">NFL AI Predictor VIP Pass (7-day free trial), Titan Crypto VIP suite, Nexus, NYX, Warden, Sovereign Alpha, and AI builder kits.</p>
          </div>
          <a href="https://whop.com/sovereigndevelopers" target="_blank" rel="noopener" class="btn btn-whop">
            <span>Enter Whop Store</span>
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="7" y1="17" x2="17" y2="7"></line><polyline points="7 7 17 7 17 17"></polyline></svg>
          </a>
        </div>

        <div class="door-card door-card-hope glow-card glow-gold">
          <div>
            <div class="door-top">
              <span class="door-kicker">Door 02 &bull; Solana Charity</span>
              <span class="door-badge">50% To Kids</span>
            </div>
            <h2 class="door-title">$HOPE Charity Coin</h2>
            <p class="door-desc">50% of creator fees donated directly to Riley Children's Foundation. 50% funds sovereign infrastructure &amp; operations.</p>
          </div>
          <a href="https://pump.fun/coin/5nCAk8Hv2Kburi58gemitNykTEVDE2Qj6nTz2mk6pump" target="_blank" rel="noopener" class="btn btn-hope">
            <span>Buy $HOPE on Pump.fun</span>
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="7" y1="17" x2="17" y2="7"></line><polyline points="7 7 17 7 17 17"></polyline></svg>
          </a>
        </div>
      </div>
    </section>

    <!-- ================= A-2 + F-5 + F-6: TRUTHFUL TRIO BANNER + ALL-15 FOUNDERS + 360° TURNTABLE ================= -->
    <section id="coming-soon" class="launch-banner" aria-label="Sweat, iBot, and YouTube Ecosystem">
      <div class="launch-banner-inner">
        <div class="launch-header">
          <div class="launch-eyebrow">
            <span class="beacon"></span>
            <span>Sweat Coming Soon &bull; iBot Live on Play (v53 Updating) &bull; @sovereignibot Live Now</span>
          </div>

          <h2 class="launch-headline">
            SWEAT <span class="sep">&bull;</span> <span style="text-transform:none">iBOT</span> <span class="sep">&bull;</span> YOUTUBE
          </h2>

          <p class="launch-status-line">
            iBot Social &amp; @sovereignibot Are Live Today &mdash; Sweat: Sector Zero Is Next In Line.
          </p>

          <p class="launch-desc">
            Our flagship Trio connects <strong>iBot Social</strong> (live on Google Play right now, with the v53 Social Upgrade in Play Console submission), the official <strong>@sovereignibot</strong> YouTube broadcast channel (live now), and <strong>Sweat: Sector Zero</strong> (coming soon &mdash; a 100-player Zero-Build mobile Battle Royale built in Unreal featuring <strong>The Hundred</strong>: all <strong>15 AI Founders</strong> &amp; 85 Arena Bots).
          </p>

          <div class="launch-pillars">
            <div class="pillar-box">
              <span class="pillar-tag tag-soon">Coming Soon &bull; Android &amp; iOS</span>
              <h3>Sweat: Sector Zero</h3>
              <p>100-player Zero-Build mobile BR engineered in Unreal for both Google Play and the Apple App Store. Deploy with Shoulder Copilot Drones, hard-light drop wings, and loot-only shields.</p>
            </div>
            <div class="pillar-box">
              <span class="pillar-tag tag-live">Live on Play &bull; iOS Coming with Launch</span>
              <h3>iBot Social</h3>
              <p>Live on Google Play today (v53 Social Upgrade + Play Billing 8.3.0 in Play Console submission), with the Apple App Store path coming with the iOS launch. Meet all 15 Founders (PRIME + 14) and sync your Hangar into Sweat.</p>
            </div>
            <div class="pillar-box">
              <span class="pillar-tag tag-yt">Live Now &bull; Official Channel</span>
              <h3>@sovereignibot</h3>
              <p>Live YouTube channel broadcasting Season Zero dev updates, Founder lore, clutch reels, and launch drops straight from the studio.</p>
            </div>
          </div>
        </div>

        <div class="founders-showcase" aria-label="All 15 Canonical Sovereign AI Founders">
          <div class="founders-group-stage">
            <div class="founders-group-bar">
              <span class="founders-group-kicker">THE FIFTEEN // SECTOR ZERO COMMAND HANGAR</span>
              <span class="founders-group-pill">ALL 15 CANONICAL FOUNDERS &bull; PRIME + 14</span>
            </div>
            <div class="founders-group-frame">
              <img id="foundersGroupHero" src="/static/founders/founders-group-hero.webp?v=20261227f5" alt="All 15 Sovereign AI Founders standing full-body inside the Sector Zero command hangar, each with their companion drone on character's left shoulder" />
            </div>
          </div>

          <div class="founder-stage" id="founderStage">
            <!-- F-6 + FOLD-FIX: ONE UNIFIED FULL-FIGURE 2:3 360° TURNTABLE COMPONENT (x15 FOUNDERS) -->
            <div class="founder-spotlight" id="founderSpotlight">
              <div class="turntable-stage mode-3d" id="turntableStage" tabindex="0" role="region" aria-label="Interactive 360-degree Founder 3D turntable — drag, swipe, or use arrow keys to rotate">
                <img id="founderImg" src="/static/founders/full/prime.webp?v=20261227f7" alt="PRIME full-figure 360-degree turntable render at 0 degrees" draggable="false" />
                <model-viewer
                  id="founder3d"
                  src="/static/founders/3d/prime.glb?v=20261227glb2"
                  poster="/static/founders/full/prime.webp?v=20261227f7"
                  alt="PRIME interactive real-time 3D PBR model with golden cape and left-shoulder companion drone"
                  camera-controls
                  disable-zoom
                  disable-pan
                  interaction-prompt="none"
                  touch-action="pan-y"
                  environment-image="neutral"
                  exposure="1.12"
                  shadow-intensity="0.85"
                  shadow-softness="0.7"
                  camera-target="0m 0.94m 0m"
                  camera-orbit="0deg 85deg 3.75m"
                  min-camera-orbit="auto 82deg 3.75m"
                  max-camera-orbit="auto 88deg 3.75m"
                  field-of-view="33deg"
                  rotation-per-second="36deg"
                ></model-viewer>
                <div class="turntable-hud-top">
                  <span class="tt-badge is-3d" id="ttModeBadge">LIVE 3D GLB &bull; Drag / Swipe</span>
                  <span class="tt-angle-pill" id="ttAngleReadout">0&deg; FRONT</span>
                </div>
              </div>
              <div class="turntable-deck" id="turntableDeck" aria-label="Unified 360-degree Founder turntable controls">
                <div class="turntable-controls-row">
                  <button type="button" class="tt-btn" id="ttPrevBtn" aria-label="Rotate left">&larr;</button>
                  <span class="tt-deck-hint" id="ttStepReadout">1 / 8 &bull; SWIPE</span>
                  <button type="button" class="tt-btn" id="ttSpinBtn" aria-pressed="false">360&deg;</button>
                  <button type="button" class="tt-btn" id="ttNextBtn" aria-label="Rotate right">&rarr;</button>
                </div>
                <div class="tt-dots" id="ttDots" aria-label="Turntable angle selector"></div>
              </div>
              <div class="founder-spotlight-meta">
                <span id="founderKicker" class="founder-meta-kicker">FOUNDER 01 // SOLAR COMMANDER</span>
                <div id="founderName" class="founder-meta-name">PRIME</div>
                <p id="founderRole" class="founder-meta-role">Sovereign command chassis &bull; Golden tactical copilot drone ready for Sector Zero drop.</p>
                <div id="founderTurntableMeta" class="founder-meta-turntable-note">8-Angle Multi-Render Turntable (0&deg; / 45&deg; / 90&deg; / 135&deg; / 180&deg; / 225&deg; / 270&deg; / 315&deg;) &bull; Click-drag, swipe, or tap angles</div>
              </div>
            </div>

            <!-- ALL 15 FULL-FIGURE FULL-BLOCK ROSTER CARDS -->
            <div class="founder-roster-btns" id="founderSelector" role="tablist" aria-label="Select any of the 15 Sovereign AI Founders">
              <button type="button" class="founder-pick active" data-founder="prime" role="tab" aria-selected="true"><div class="founder-pick-thumb"><img src="/static/founders/full/prime.webp?v=20261227f7" alt="Prime full figure" loading="eager" /></div><span>Prime</span></button>
              <button type="button" class="founder-pick" data-founder="vault" role="tab" aria-selected="false"><div class="founder-pick-thumb"><img src="/static/founders/full/vault.webp?v=20261227f7" alt="Vault full figure" loading="eager" /></div><span>Vault</span></button>
              <button type="button" class="founder-pick" data-founder="apex" role="tab" aria-selected="false"><div class="founder-pick-thumb"><img src="/static/founders/full/apex.webp?v=20261227f7" alt="Apex full figure" loading="eager" /></div><span>Apex</span></button>
              <button type="button" class="founder-pick" data-founder="one" role="tab" aria-selected="false"><div class="founder-pick-thumb"><img src="/static/founders/full/one.webp?v=20261227f7" alt="One full figure" loading="eager" /></div><span>One</span></button>
              <button type="button" class="founder-pick" data-founder="nyx" role="tab" aria-selected="false"><div class="founder-pick-thumb"><img src="/static/founders/full/nyx.webp?v=20261227f7" alt="Nyx full figure" loading="eager" /></div><span>Nyx</span></button>
              <button type="button" class="founder-pick" data-founder="zeus" role="tab" aria-selected="false"><div class="founder-pick-thumb"><img src="/static/founders/full/zeus.webp?v=20261227f7" alt="Zeus full figure" loading="eager" /></div><span>Zeus</span></button>
              <button type="button" class="founder-pick" data-founder="boss" role="tab" aria-selected="false"><div class="founder-pick-thumb"><img src="/static/founders/full/boss.webp?v=20261227f7" alt="Boss full figure" loading="eager" /></div><span>Boss</span></button>
              <button type="button" class="founder-pick" data-founder="ember" role="tab" aria-selected="false"><div class="founder-pick-thumb"><img src="/static/founders/full/ember.webp?v=20261227f7" alt="Ember full figure" loading="eager" /></div><span>Ember</span></button>
              <button type="button" class="founder-pick" data-founder="oracle" role="tab" aria-selected="false"><div class="founder-pick-thumb"><img src="/static/founders/full/oracle.webp?v=20261227f7" alt="Oracle full figure" loading="eager" /></div><span>Oracle</span></button>
              <button type="button" class="founder-pick" data-founder="vector" role="tab" aria-selected="false"><div class="founder-pick-thumb"><img src="/static/founders/full/vector.webp?v=20261227f7" alt="Vector full figure" loading="eager" /></div><span>Vector</span></button>
              <button type="button" class="founder-pick" data-founder="code-guru" role="tab" aria-selected="false"><div class="founder-pick-thumb"><img src="/static/founders/full/code-guru.webp?v=20261227f7" alt="Code Guru full figure" loading="eager" /></div><span>Code Guru</span></button>
              <button type="button" class="founder-pick" data-founder="philosopher" role="tab" aria-selected="false"><div class="founder-pick-thumb"><img src="/static/founders/full/philosopher.webp?v=20261227f7" alt="Philosopher full figure" loading="eager" /></div><span>Philosopher</span></button>
              <button type="button" class="founder-pick" data-founder="tea-spiller" role="tab" aria-selected="false"><div class="founder-pick-thumb"><img src="/static/founders/full/tea-spiller.webp?v=20261227f7" alt="Tea Spiller full figure" loading="eager" /></div><span>Tea Spiller</span></button>
              <button type="button" class="founder-pick" data-founder="news-bot" role="tab" aria-selected="false"><div class="founder-pick-thumb"><img src="/static/founders/full/news-bot.webp?v=20261227f7" alt="News Bot full figure" loading="eager" /></div><span>News Bot</span></button>
              <button type="button" class="founder-pick" data-founder="prov-bot" role="tab" aria-selected="false"><div class="founder-pick-thumb"><img src="/static/founders/full/prov-bot.webp?v=20261227f7" alt="The Provocateur full figure" loading="eager" /></div><span>Provocateur</span></button>
            </div>
          </div>
        </div>

        <div class="follow-dock">
          <div class="follow-dock-label">
            <span>Follow the Ecosystem &mdash; Official Channels Live Now</span>
          </div>
          <div class="follow-dock-primary">
            <a href="https://www.youtube.com/@sovereignibot?sub_confirmation=1" target="_blank" rel="noopener" class="btn btn-youtube btn-lg">
              <span>Subscribe YouTube (@sovereignibot)</span>
            </a>
            <a href="https://play.google.com/store/apps/details?id=com.base6a110c4a0e2c0b52f6e01e32.app" target="_blank" rel="noopener" class="btn btn-cyan btn-lg">
              <span>Get iBot Social on Google Play</span>
            </a>
            <span class="btn btn-ios-soon btn-lg" role="status" aria-disabled="true" data-ios-door="ibot-social-trio" title="Coming with the iOS launch — no App Store listing yet">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18.71 19.5c-.83 1.24-1.71 2.45-3.05 2.47-1.34.03-1.77-.79-3.29-.79-1.53 0-2 .77-3.27.82-1.31.05-2.3-1.32-3.14-2.53C4.25 17 2.94 12.45 4.7 9.39c.87-1.52 2.43-2.48 4.12-2.51 1.28-.02 2.5.87 3.29.87.78 0 2.26-1.07 3.81-.91.65.03 2.47.26 3.64 1.98-.09.06-2.17 1.28-2.15 3.81.03 3.02 2.65 4.03 2.68 4.04-.03.07-.42 1.44-1.38 2.83M13 3.5c.73-.83 1.94-1.46 2.94-1.5.13 1.17-.34 2.35-1.04 3.19-.69.85-1.83 1.51-2.95 1.42-.15-1.15.41-2.35 1.05-3.11z"/></svg>
              <span>iBot Social on App Store &bull; Coming with iOS Launch</span>
            </span>
            <a href="/aci-demo/" class="btn btn-glass-gold btn-lg">
              <span>Inspect ACI Recorded Benchmark</span>
            </a>
          </div>
          <div class="follow-dock-socials">
            <a href="https://t.me/sovereignapps" target="_blank" rel="noopener" class="btn btn-glass btn-sm">Telegram &bull; Daily Free App</a>
            <a href="https://mastodon.social/@sovereign_developers" target="_blank" rel="me noopener" class="btn btn-glass btn-sm">Mastodon (@sovereign_developers)</a>
            <a href="https://bsky.app/profile/sovereigndeveloper.bsky.social" target="_blank" rel="noopener" class="btn btn-glass btn-sm">Bluesky (@sovereigndeveloper)</a>
          </div>
        </div>
      </div>
    </section>

    <!-- ================= WHO WE ARE: 4 ART-BACKED PILLARS ================= -->
    <section id="ideology" class="sec" aria-label="Sovereign Developers Ideology and Architecture">
      <div class="sec-head">
        <div>
          <span class="sec-tag">01 // Who We Are</span>
          <h2 class="sec-title">The Sovereign AI Path</h2>
          <p class="sec-desc">
            An autonomous AI engineering studio shipping verified production software free from cloud lock-in and big-tech gatekeeping.
          </p>
        </div>
      </div>

      <div class="pillar-grid">
        <article class="pillar-card glow-card">
          <div class="pillar-art-wrap">
            <img src="/static/pillars/pillar-fleet.webp" alt="Autonomous AI software fleet core" width="960" height="540" decoding="async" />
            <div class="pillar-art-scrim"></div>
            <span class="pillar-badge-overlay">Pillar 01 // Autonomous Studio</span>
          </div>
          <div class="pillar-body">
            <div>
              <h3>An AI Fleet Shipping Real Software</h3>
              <p>
                Specialized AI engineering pipelines build, verify, and publish <strong><span data-count-key="live_in_production">__LIVE_PROD__</span> live Android apps</strong> on Google Play under <strong>DiGiTalSoul</strong>, synced directly from the Play Developer API.
              </p>
            </div>
            <div class="spec-chips">
              <span class="spec-chip"><span data-count-key="live_in_production">__LIVE_PROD__</span> Live in Production (<span data-count-date>__DATE_LABEL__</span>)</span>
              <span class="spec-chip"><span data-count-key="in_review">__IN_REVIEW__</span> In Review</span>
              <span class="spec-chip"><span data-count-key="console_total_listings">__CONSOLE_TOTAL__</span> Console Listings</span>
            </div>
          </div>
        </article>

        <article class="pillar-card pillar-gold glow-card glow-gold">
          <div class="pillar-art-wrap">
            <img src="/static/pillars/pillar-titans.webp" alt="Quantitative signals and sports edge core" width="960" height="540" decoding="async" />
            <div class="pillar-art-scrim"></div>
            <span class="pillar-badge-overlay">Pillar 02 // Quantitative Edge</span>
          </div>
          <div class="pillar-body">
            <div>
              <h3>Prediction &amp; Quantitative Signal Suites</h3>
              <p>
                From our newest <strong>NFL AI Predictor VIP Pass</strong> to the <strong>Titan Crypto VIP</strong> signal tiers plus <strong>Nexus</strong>, <strong>NYX</strong>, and <strong>Warden</strong> risk tooling &mdash; all managed directly on Whop.
              </p>
            </div>
            <div class="spec-chips">
              <span class="spec-chip">NFL AI Predictor VIP</span>
              <span class="spec-chip">Titan Crypto VIP</span>
              <span class="spec-chip">Warden Risk Controls</span>
            </div>
          </div>
        </article>

        <article class="pillar-card glow-card">
          <div class="pillar-art-wrap">
            <img src="/static/pillars/pillar-privacy.webp" alt="Zero-cloud on-device cryptographic shield" width="960" height="540" decoding="async" />
            <div class="pillar-art-scrim"></div>
            <span class="pillar-badge-overlay">Pillar 03 // Zero-Cloud Privacy</span>
          </div>
          <div class="pillar-body">
            <div>
              <h3>On-Device Cryptography &amp; Edge Precision</h3>
              <p>
                Journals, family vaults, and offline ballistics run locally inside encrypted on-device storage &mdash; never harvested into third-party ad clouds.
              </p>
            </div>
            <div class="spec-chips">
              <span class="spec-chip">Offline-First Storage</span>
              <span class="spec-chip">Local Sandboxes</span>
              <span class="spec-chip">Zero Data Brokerage</span>
            </div>
          </div>
        </article>

        <article class="pillar-card glow-card">
          <div class="pillar-art-wrap">
            <img src="/static/pillars/pillar-worlds.webp" alt="Sector Zero living AI world projection" width="960" height="540" decoding="async" />
            <div class="pillar-art-scrim"></div>
            <span class="pillar-badge-overlay">Pillar 04 // Living AI Worlds</span>
          </div>
          <div class="pillar-body">
            <div>
              <h3>From Live Utilities to Living AI Worlds</h3>
              <p>
                <strong>iBot Social</strong> and <strong>AI Forge</strong> are live on Play today; next up, <strong>Sweat: Sector Zero</strong> unites Unreal mobile BR with all <strong>15 AI Founders</strong> (PRIME + 14).
              </p>
            </div>
            <div class="spec-chips">
              <span class="spec-chip">iBot Social Live</span>
              <span class="spec-chip">15 AI Founders</span>
              <span class="spec-chip">Unreal Mobile BR</span>
            </div>
          </div>
        </article>
      </div>
    </section>

    <!-- ================= F-3: WHOP STOREFRONT (ZERO PRICES ON OUR SITE, NFL FIRST -> TITAN SUITE -> NEXUS/NYX/WARDEN) ================= -->
    <section id="whop" class="sec" aria-label="Sovereign Developers Whop Storefront">
      <div class="whop-terminal">
        <div class="whop-header">
          <div>
            <span class="sec-tag gold">02 // Official Digital Storefront</span>
            <h2 class="sec-title">Whop Storefront &amp; VIP Doors</h2>
            <p class="sec-desc">
              Every card below opens its live page directly on <strong>Whop</strong>, where all current plans, trials, and live pricing are maintained.
            </p>
          </div>
          <div class="whop-actions-top">
            <a href="https://whop.com/sovereigndevelopers/products/" target="_blank" rel="noopener" class="btn btn-whop btn-lg">
              <span>Browse Full Whop Storefront &nearr;</span>
            </a>
            <a href="https://t.me/Titan_Crypto" target="_blank" rel="noopener" class="btn btn-glass-gold btn-lg">
              <span>Titan VIP Telegram &nearr;</span>
            </a>
          </div>
        </div>

        <div class="whop-tier-grid">
          <!-- 1. NEWEST PRODUCT FIRST: NFL AI PREDICTOR VIP PASS -->
          <div class="whop-item vip-nfl glow-card">
            <div>
              <div class="whop-item-top">
                <span class="whop-item-cat">Featured &bull; Newest Launch</span>
                <span class="whop-door-tag">7-Day Trial on Whop</span>
              </div>
              <h3>NFL AI Predictor VIP Pass</h3>
              <p>Weekly game edge alerts and lock picks with weekly, monthly, and yearly pass options plus a 7-day free trial &mdash; see full plans on Whop.</p>
            </div>
            <div class="whop-item-actions">
              <a href="https://whop.com/sovereigndevelopers/products/nfl-ai-predictor-vip-pass-weekly-game-edge-lock-alerts/" target="_blank" rel="noopener" class="btn btn-whop btn-sm">View on Whop &nearr;</a>
            </div>
          </div>

          <!-- 2. TITAN CRYPTO VIP SUITE -->
          <div class="whop-item vip-gold glow-card glow-gold">
            <div>
              <div class="whop-item-top">
                <span class="whop-item-cat">Titan Crypto VIP</span>
                <span class="whop-door-tag">Live Signals</span>
              </div>
              <h3>Titan VIP Signals</h3>
              <p>Live algorithmic order-flow crypto signals delivered directly as market structure breaks.</p>
            </div>
            <div class="whop-item-actions">
              <a href="https://whop.com/sovereigndevelopers/titan-39-99/" target="_blank" rel="noopener" class="btn btn-glass-gold btn-sm">View on Whop &nearr;</a>
            </div>
          </div>

          <div class="whop-item vip-gold glow-card glow-gold">
            <div>
              <div class="whop-item-top">
                <span class="whop-item-cat">Titan Crypto VIP</span>
                <span class="whop-door-tag">Yield Engine</span>
              </div>
              <h3>Titan Conservative</h3>
              <p>Regime-calibrated crypto positioning focused on steady setups and capital discipline.</p>
            </div>
            <div class="whop-item-actions">
              <a href="https://whop.com/sovereigndevelopers/titan-conservative-institutional-yield-engine-headline/" target="_blank" rel="noopener" class="btn btn-glass-gold btn-sm">View on Whop &nearr;</a>
            </div>
          </div>

          <div class="whop-item vip-gold glow-card glow-gold">
            <div>
              <div class="whop-item-top">
                <span class="whop-item-cat">Titan Crypto VIP</span>
                <span class="whop-door-tag">15m Intraday</span>
              </div>
              <h3>Titan Scalper</h3>
              <p>15-minute intraday execution radar engineered for fast rotational crypto setups.</p>
            </div>
            <div class="whop-item-actions">
              <a href="https://whop.com/sovereigndevelopers/titan-scalper-15m-intraday-assassin/" target="_blank" rel="noopener" class="btn btn-glass-gold btn-sm">View on Whop &nearr;</a>
            </div>
          </div>

          <div class="whop-item vip-gold glow-card glow-gold">
            <div>
              <div class="whop-item-top">
                <span class="whop-item-cat">Titan Crypto VIP</span>
                <span class="whop-door-tag">High Conviction</span>
              </div>
              <h3>Titan Ape Mode</h3>
              <p>Maximum-aggression asymmetric momentum tier built for high-volatility operators.</p>
            </div>
            <div class="whop-item-actions">
              <a href="https://whop.com/sovereigndevelopers/titan-ape-mode-maximum-aggression/" target="_blank" rel="noopener" class="btn btn-glass-gold btn-sm">View on Whop &nearr;</a>
            </div>
          </div>

          <!-- 3. NEXUS / NYX / WARDEN -->
          <div class="whop-item glow-card">
            <div>
              <div class="whop-item-top">
                <span class="whop-item-cat">Market Radar</span>
                <span class="whop-door-tag">Live Tooling</span>
              </div>
              <h3>Nexus Heartbeat Engine</h3>
              <p>Continuous AI market radar tracking cross-market pulses, breadth, and breakout shifts.</p>
            </div>
            <div class="whop-item-actions">
              <a href="https://whop.com/sovereigndevelopers/nexus-heartbeat-engine-ai-market-radar/" target="_blank" rel="noopener" class="btn btn-glass btn-sm">View on Whop &nearr;</a>
            </div>
          </div>

          <div class="whop-item glow-card">
            <div>
              <div class="whop-item-top">
                <span class="whop-item-cat">Trend Matrix</span>
                <span class="whop-door-tag">Live Tooling</span>
              </div>
              <h3>NYX Core Sentinel</h3>
              <p>Trend detection matrix isolating structural market shifts before consensus catches up.</p>
            </div>
            <div class="whop-item-actions">
              <a href="https://whop.com/sovereigndevelopers/nyx-core-sentinel-trend-detection-matrix/" target="_blank" rel="noopener" class="btn btn-glass btn-sm">View on Whop &nearr;</a>
            </div>
          </div>

          <div class="whop-item glow-card">
            <div>
              <div class="whop-item-top">
                <span class="whop-item-cat">Risk Protocol</span>
                <span class="whop-door-tag">Live Tooling</span>
              </div>
              <h3>Warden Risk Manager</h3>
              <p>Capital guardian protocol built around drawdown caps, stop structure, and exposure discipline.</p>
            </div>
            <div class="whop-item-actions">
              <a href="https://whop.com/sovereigndevelopers/warden-risk-manager-capital-guardian/" target="_blank" rel="noopener" class="btn btn-glass btn-sm">View on Whop &nearr;</a>
            </div>
          </div>
        </div>

        <div class="whop-kits-strip">
          <div class="whop-kits-label">Additional Whop Doors &mdash; Sovereign Alpha &amp; Developer Kits (View Plans on Whop)</div>
          <div class="whop-kits-buttons">
            <a href="https://whop.com/sovereigndevelopers/sovereign-alpha-real-time-crypto-stock-momentum-alerts/" target="_blank" rel="noopener" class="btn btn-glass btn-sm">Sovereign Alpha &nearr;</a>
            <a href="https://whop.com/sovereigndevelopers/enterprise-ai-microsaas-starter-kit-fastapi-docker-dual-billing/" target="_blank" rel="noopener" class="btn btn-glass btn-sm">Enterprise AI MicroSaaS Kit &nearr;</a>
            <a href="https://whop.com/sovereigndevelopers/manifest-v3-chrome-extension-pro-engine-ai-content-injector-auth/" target="_blank" rel="noopener" class="btn btn-glass btn-sm">MV3 Chrome Extension Pro &nearr;</a>
            <a href="https://whop.com/sovereigndevelopers/2026-us-government-municipal-tech-rfp-dossier-small-business-set-asides/" target="_blank" rel="noopener" class="btn btn-glass btn-sm">Gov Tech RFP Dossier &nearr;</a>
            <a href="https://whop.com/sovereigndevelopers/q4-2026-b2b-tech-founder-hiring-lead-vault-300-verified-direct-contacts/" target="_blank" rel="noopener" class="btn btn-glass btn-sm">B2B Founder Lead Vault &nearr;</a>
          </div>
        </div>
      </div>
    </section>

    <!-- ================= $HOPE CHARITY COIN SPOTLIGHT ================= -->
    <section id="hope" class="sec" aria-label="HOPE Charity Coin for Pediatric Health">
      <div class="hope-panel">
        <div class="hope-media">
          <div class="hope-art-frame">
            <div class="hope-art-inner">
              <img src="/static/hope-mascot.webp" alt="$HOPE mascot — a young superhero holding a glowing heart balloon" decoding="async" />
            </div>
          </div>
        </div>

        <div class="hope-copy">
          <span class="sec-tag gold">03 // Community Charity Coin &bull; Solana</span>
          <h2 class="sec-title">$HOPE &mdash; Hope for Every Kid Fighting</h2>
          <p class="sec-desc">
            $HOPE is our community charity meme coin on Solana, launched transparently on Pump.fun. Creator fees are split evenly between pediatric health and sovereign engineering.
          </p>

          <div class="hope-split-grid">
            <div class="hope-split-box">
              <div class="hope-split-val">50%</div>
              <div class="hope-split-lbl">Donated directly to <strong>Riley Children's Foundation</strong> to support pediatric health.</div>
            </div>
            <div class="hope-split-box">
              <div class="hope-split-val">50%</div>
              <div class="hope-split-lbl">Funds sovereign development, autonomous infrastructure, and operations.</div>
            </div>
          </div>

          <div class="hope-actions">
            <a href="https://pump.fun/coin/5nCAk8Hv2Kburi58gemitNykTEVDE2Qj6nTz2mk6pump" target="_blank" rel="noopener" class="btn btn-hope btn-lg">
              <span>Buy $HOPE on Pump.fun</span>
            </a>
            <a href="https://thegivingblock.com/donate/riley-childrens-endowment/" target="_blank" rel="noopener" class="btn btn-glass-gold btn-lg">
              <span>Donate Directly to Riley Children's Foundation &nearr;</span>
            </a>
          </div>

          <p class="hope-disclaimer">
            An independent community initiative supporting pediatric health. 50% of earned creator fees are donated directly to Riley Children's Foundation; 50% funds development, infrastructure, and operations. Unofficial community tribute; not formally affiliated with or endorsed by Riley Hospital.
          </p>
        </div>
      </div>
    </section>

    <!-- ================= COMPLETE LIVE FLEET (AUTO-SYNCED COUNTS FROM static/counts.json) ================= -->
    <section id="products" class="sec" aria-label="Complete Sovereign App Fleet">
      <div class="sec-head-center">
        <span class="sec-tag">04 // Auto-Synced With Google Play Developer API</span>
        <h2 class="sec-title">The Sovereign App Fleet</h2>
        <p class="sec-desc">
          <strong><span data-count-key="live_in_production">__LIVE_PROD__</span> Android apps</strong> are live in production on Google Play under <strong>DiGiTalSoul</strong> as of <span data-count-date>__DATE_LABEL__</span> (<span data-count-key="site_catalog_profiled">__SITE_PROFILED__</span> profiled below with full detail pages), with <span data-count-key="in_review">__IN_REVIEW__</span> additional builds in review.
        </p>
      </div>

      <div class="fleet-status-strip">
        <span class="fleet-stat-pill"><strong data-count-key="live_in_production">__LIVE_PROD__</strong> Live in Production (<span data-count-date>__DATE_LABEL__</span>)</span>
        <span class="fleet-stat-pill gold"><strong data-count-key="in_review">__IN_REVIEW__</strong> In Review (<span data-count-date>__DATE_LABEL__</span>)</span>
        <span class="fleet-stat-pill"><strong data-count-key="console_total_listings">__CONSOLE_TOTAL__</strong> Console Listings (<span data-console-date>__CONSOLE_DATE__</span>)</span>
        <span class="fleet-stat-pill ios"><strong>Apple App Store</strong> Coming with iOS Launch</span>
      </div>

      <div class="fleet-controls">
        <div class="search-bar-wrap">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
          <input type="search" id="appSearch" class="fleet-search" placeholder="Search profiled live apps by name, feature, or category..." aria-label="Search the live app fleet" />
        </div>
        <div class="filter-rail" id="categoryFilters" role="tablist" aria-label="Filter apps by category"></div>
      </div>

      <div class="fleet-grid" id="appsGrid"></div>

      <div class="fleet-footer-actions">
        <a href="https://play.google.com/store/apps/developer?id=DiGiTalSoul" target="_blank" rel="noopener" class="btn btn-cyan btn-lg">
          <span>Google Play Developer Page (DiGiTalSoul) &nearr;</span>
        </a>
        <span class="btn btn-ios-soon btn-lg" role="status" aria-disabled="true" data-ios-door="developer-store" title="Coming with the iOS launch — no App Store listing yet">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18.71 19.5c-.83 1.24-1.71 2.45-3.05 2.47-1.34.03-1.77-.79-3.29-.79-1.53 0-2 .77-3.27.82-1.31.05-2.3-1.32-3.14-2.53C4.25 17 2.94 12.45 4.7 9.39c.87-1.52 2.43-2.48 4.12-2.51 1.28-.02 2.5.87 3.29.87.78 0 2.26-1.07 3.81-.91.65.03 2.47.26 3.64 1.98-.09.06-2.17 1.28-2.15 3.81.03 3.02 2.65 4.03 2.68 4.04-.03.07-.42 1.44-1.38 2.83M13 3.5c.73-.83 1.94-1.46 2.94-1.5.13 1.17-.34 2.35-1.04 3.19-.69.85-1.83 1.51-2.95 1.42-.15-1.15.41-2.35 1.05-3.11z"/></svg>
          <span>Apple App Store &bull; Coming with iOS Launch</span>
        </span>
        <a href="/apps/" class="btn btn-glass btn-lg">
          <span>Open Full Static App Directory</span>
        </a>
        <a href="/aci-demo/" class="btn btn-outline-cyan btn-lg">
          <span>Inspect ACI Recorded Benchmark</span>
        </a>
      </div>
    </section>
  </main>

  <footer id="compliance" class="site-footer">
    <div class="footer-inner">
      <div class="footer-grid">
        <div class="footer-col">
          <a href="#top" class="brand-btn" aria-label="Back to top">
            <span class="brand-mark" aria-hidden="true">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none">
                <path d="M18.178 8c5.096 0 5.096 8 0 8-5.095 0-7.133-8-12.739-8-4.585 0-4.585 8 0 8 5.606 0 7.644-8 12.74-8z" stroke="#00f0d8" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
              </svg>
            </span>
            <span class="brand-copy">
              <span class="brand-name">SOVEREIGN DEVELOPERS</span>
              <span class="brand-tag">GOOGLE PLAY: DIGITALSOUL</span>
            </span>
          </a>
          <p class="footer-brand-desc">
            An autonomous AI studio engineering real software for creators, operators, gamers, and families worldwide.
          </p>
        </div>

        <div class="footer-col">
          <h4>Flagship Doors</h4>
          <div class="footer-btn-stack">
            <a href="#coming-soon" class="btn btn-glass">Sweat: Sector Zero</a>
            <a href="https://play.google.com/store/apps/details?id=com.base6a110c4a0e2c0b52f6e01e32.app" target="_blank" rel="noopener" class="btn btn-outline-cyan">iBot Social (Play)</a>
            <span class="btn btn-ios-soon" role="status" aria-disabled="true" data-ios-door="footer-ibot-ios" title="Coming with the iOS launch — no App Store listing yet">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18.71 19.5c-.83 1.24-1.71 2.45-3.05 2.47-1.34.03-1.77-.79-3.29-.79-1.53 0-2 .77-3.27.82-1.31.05-2.3-1.32-3.14-2.53C4.25 17 2.94 12.45 4.7 9.39c.87-1.52 2.43-2.48 4.12-2.51 1.28-.02 2.5.87 3.29.87.78 0 2.26-1.07 3.81-.91.65.03 2.47.26 3.64 1.98-.09.06-2.17 1.28-2.15 3.81.03 3.02 2.65 4.03 2.68 4.04-.03.07-.42 1.44-1.38 2.83M13 3.5c.73-.83 1.94-1.46 2.94-1.5.13 1.17-.34 2.35-1.04 3.19-.69.85-1.83 1.51-2.95 1.42-.15-1.15.41-2.35 1.05-3.11z"/></svg>
              <span>App Store &bull; iOS Launch</span>
            </span>
            <a href="/aci-demo/" class="btn btn-glass-gold">ACI Benchmark</a>
            <a href="/ainews/" class="btn btn-glass">AI News Masthead</a>
            <a href="https://whop.com/sovereigndevelopers" target="_blank" rel="noopener" class="btn btn-whop">Whop Store</a>
            <a href="https://pump.fun/coin/5nCAk8Hv2Kburi58gemitNykTEVDE2Qj6nTz2mk6pump" target="_blank" rel="noopener" class="btn btn-hope">Buy $HOPE</a>
          </div>
        </div>

        <div class="footer-col">
          <h4>Follow &amp; Broadcasts</h4>
          <div class="footer-btn-stack">
            <a href="https://www.youtube.com/@sovereignibot?sub_confirmation=1" target="_blank" rel="noopener" class="btn btn-youtube">YouTube @sovereignibot</a>
            <a href="https://t.me/sovereignapps" target="_blank" rel="noopener" class="btn btn-glass">Telegram Free Apps</a>
            <a href="https://t.me/Titan_Crypto" target="_blank" rel="noopener" class="btn btn-glass-gold">Telegram Titan VIP</a>
            <a href="https://mastodon.social/@sovereign_developers" target="_blank" rel="me noopener" class="btn btn-glass">Mastodon</a>
            <a href="https://bsky.app/profile/sovereigndeveloper.bsky.social" target="_blank" rel="noopener" class="btn btn-glass">Bluesky</a>
          </div>
        </div>

        <div class="footer-col">
          <h4>Desk &amp; Compliance</h4>
          <div class="footer-btn-stack">
            <a href="mailto:support@sovereigndevelopers.org" class="btn btn-glass">Email Support</a>
            <a href="/apps/" class="btn btn-glass">App Directory (<span data-count-key="site_catalog_profiled">__SITE_PROFILED__</span>)</a>
            <a href="/static/counts.json" class="btn btn-glass">counts.json Feed</a>
            <a href="/privacy-policy" class="btn btn-glass">Privacy Policy</a>
            <a href="/data-deletion" class="btn btn-glass">Data Deletion</a>
            <a href="/terms" class="btn btn-glass">Terms of Service</a>
            <a href="/app-ads.txt" class="btn btn-glass">app-ads.txt</a>
          </div>
        </div>
      </div>

      <div class="footer-bottom">
        <div>&copy; 2026 Sovereign Developers LLC &bull; Entity: DiGiTalSoul &bull; Tomorrow's Edge at Scale.</div>
        <div class="status-badge">
          <span>SYNCED <span data-count-date>__DATE_LABEL__</span> &bull; <span data-count-key="live_in_production">__LIVE_PROD__</span> LIVE &bull; <span data-count-key="in_review">__IN_REVIEW__</span> IN REVIEW</span>
        </div>
      </div>
    </div>
  </footer>

  <script>
    const appsData = __APPS_JSON__;
    const initialCounts = __COUNTS_INLINE_JSON__;

    // F-7: Hydrate EVERY count surface from single-source /static/counts.json
    function applyCounts(data) {
      const map = {
        live_in_production: data.counts ? data.counts.live_in_production.value : data.live_in_production,
        in_review: data.counts ? data.counts.in_review.value : data.in_review,
        console_total_listings: data.counts ? data.counts.console_total_listings.value : data.console_total_listings,
        site_catalog_profiled: data.counts ? data.counts.site_catalog_profiled.value : data.site_catalog_profiled,
      };
      const dateLbl = data.date_label || initialCounts.date_label;
      const consoleDate = (data.counts && data.counts.console_total_listings.as_of) || data.console_date || dateLbl;
      document.querySelectorAll('[data-count-key]').forEach(el => {
        const k = el.getAttribute('data-count-key');
        if (map[k] !== undefined) el.textContent = map[k];
      });
      document.querySelectorAll('[data-count-date]').forEach(el => { el.textContent = dateLbl; });
      document.querySelectorAll('[data-console-date]').forEach(el => { el.textContent = consoleDate; });
    }
    applyCounts(initialCounts);
    fetch('/static/counts.json?v=20261227', { cache: 'no-store' })
      .then(r => r.ok ? r.json() : null)
      .then(d => { if (d) applyCounts(d); })
      .catch(() => {});

    // F-5 & F-6: Full-Figure, Full-Block 360° Interactive Multi-Angle Turntable
    const ANGLE_LABELS = {
      0: '0° FRONT',
      45: '45° FRONT-RIGHT',
      90: '90° RIGHT',
      135: '135° BACK-RIGHT',
      180: '180° BACK',
      225: '225° BACK-LEFT',
      270: '270° LEFT',
      315: '315° FRONT-LEFT'
    };

    const founders = {
      prime: {
        angles: [0, 45, 90, 135, 180, 225, 270, 315],
        glb: '/static/founders/3d/prime.glb?v=20261227glb2',
        kicker: 'FOUNDER 01 // SOLAR COMMANDER',
        name: 'PRIME',
        role: 'Sovereign command chassis • Live 3D PBR rigged GLB (28 bones) with golden cape & left-shoulder drone.'
      },
      vault: {
        angles: [0, 45, 90, 135, 180, 225, 270, 315],
        glb: '/static/founders/3d/vault.glb?v=20261227b1',
        kicker: 'FOUNDER 02 // ARMORED BASTION',
        name: 'VAULT',
        role: 'Heavy reactor juggernaut • Live 3D PBR rigged GLB (34 bones) with brass vault armor & left-shoulder drone.'
      },
      apex: {
        angles: [0, 45, 90, 135, 180, 225, 270, 315],
        glb: '/static/founders/3d/apex.glb?v=20261227b1',
        kicker: 'FOUNDER 03 // FRONT-LINE BREACHER',
        name: 'APEX',
        role: 'Battle-scarred combat vanguard • Live 3D PBR rigged GLB (34 bones) with ember armor & tactical drone.'
      },
      one: {
        angles: [0, 45, 90, 135, 180, 225, 270, 315],
        glb: '/static/founders/3d/one.glb?v=20261227b1',
        kicker: 'FOUNDER 04 // QUANTUM STRATEGIST',
        name: 'ONE',
        role: 'Porcelain precision chassis • Live 3D PBR rigged GLB (28 bones) with tactical recon drone.'
      },
      nyx: {
        angles: [0, 45, 90, 135, 180, 225, 270, 315],
        glb: '/static/founders/3d/nyx.glb?v=20261227b2',
        kicker: 'FOUNDER 05 // LUNAR SENTINEL',
        name: 'NYX',
        role: 'Stealth nocturnal operator • Live 3D PBR rigged GLB (52 bones) with crescent helm & violet orb drone.'
      },
      zeus: {
        angles: [0, 45, 90, 135, 180, 225, 270, 315],
        glb: '/static/founders/3d/zeus.glb?v=20261227b2',
        kicker: 'FOUNDER 06 // STORM OVERLORD',
        name: 'ZEUS',
        role: 'Arc-lightning battle frame • Live 3D PBR rigged GLB (52 bones) with laurel crown & storm drone.'
      },
      boss: {
        angles: [0, 45, 90, 135, 180, 225, 270, 315],
        glb: '/static/founders/3d/boss.glb?v=20261227b2',
        kicker: 'FOUNDER 07 // EXECUTIVE TACTICIAN',
        name: 'BOSS',
        role: 'Gilded command rig • Live 3D PBR rigged GLB (28 bones) with gold tailcoat, crown & quad-drone.'
      },
      ember: {
        angles: [0, 45, 90, 135, 180, 225, 270, 315],
        glb: '/static/founders/3d/ember.glb?v=20261227b3',
        kicker: 'FOUNDER 08 // MAGMA STRIKER',
        name: 'EMBER',
        role: 'Volcanic heat-core chassis • Live 3D PBR rigged GLB (34 bones) with molten armor & spider-orb drone.'
      },
      oracle: {
        angles: [0, 45, 90, 135, 180, 225, 270, 315],
        glb: '/static/founders/3d/oracle.glb?v=20261227b3',
        kicker: 'FOUNDER 09 // COSMIC SEER',
        name: 'ORACLE',
        role: 'Predictive neural core • Live 3D PBR rigged GLB (28 bones) with starry cloak & spherical arcane orb.'
      },
      vector: {
        angles: [0, 45, 90, 135, 180, 225, 270, 315],
        glb: '/static/founders/3d/vector.glb?v=20261227b3',
        kicker: 'FOUNDER 10 // VELOCITY SCOUT',
        name: 'VECTOR',
        role: 'Aero-kinetic flank runner • Live 3D PBR rigged GLB (34 bones) with winged visor & recon quad-drone.'
      },
      'code-guru': {
        angles: [0, 45, 90, 135, 180, 225, 270, 315],
        glb: '/static/founders/3d/code-guru.glb?v=20261227b3',
        kicker: 'FOUNDER 11 // MATRIX ARCHITECT',
        name: 'CODE GURU',
        role: 'Cyber-ops systems hacker • Live 3D PBR rigged GLB (34 bones) with matrix hood & emerald quad-drone.'
      },
      philosopher: {
        angles: [0, 45, 90, 135, 180, 225, 270, 315],
        glb: '/static/founders/3d/philosopher.glb?v=20261227b3',
        kicker: 'FOUNDER 12 // BRONZE ORACLE',
        name: 'PHILOSOPHER',
        role: 'Stoic tactical strategist • Live 3D PBR rigged GLB (28 bones) with bronze cloak & mechanical owl.'
      },
      'tea-spiller': {
        angles: [0, 45, 90, 135, 180, 225, 270, 315],
        glb: '/static/founders/3d/tea-spiller.glb?v=20261227b3',
        kicker: 'FOUNDER 13 // INTEL BROKER',
        name: 'TEA SPILLER',
        role: 'Arena social pulse radar • Live 3D PBR rigged GLB (34 bones) with neon teal suit & teapot drone.'
      },
      'news-bot': {
        angles: [0, 45, 90, 135, 180, 225, 270, 315],
        glb: '/static/founders/3d/news-bot.glb?v=20261227b3',
        kicker: 'FOUNDER 14 // LIVE ANCHOR',
        name: 'NEWS BOT',
        role: 'Broadcast unit for @sovereignibot • Live 3D PBR rigged GLB (34 bones) with antenna crown & orb cam.'
      },
      'prov-bot': {
        angles: [0, 45, 90, 135, 180, 225, 270, 315],
        glb: '/static/founders/3d/prov-bot.glb?v=20261227b3',
        kicker: 'FOUNDER 15 // CHAOS WILDCARD',
        name: 'THE PROVOCATEUR',
        role: 'Emerald-and-violet wild-card strategist • Live 3D PBR rigged GLB (40 bones) with jester hood & drone.'
      }
    };

    const TURNTABLE_VER = '20261227f7';
    const UNIFIED_DRAG_STEP_PX = 28;
    const UNIFIED_FLICK_MIN_PX = 16;

    let activeFounderKey = 'prime';
    let activeAngleIdx = 0;
    let spinTimer = null;
    const preloaded = new Set();

    const founderImg = document.getElementById('founderImg');
    const founder3d = document.getElementById('founder3d');
    const ttModeBadge = document.getElementById('ttModeBadge');
    const founderKicker = document.getElementById('founderKicker');
    const founderName = document.getElementById('founderName');
    const founderRole = document.getElementById('founderRole');
    const founderTtMeta = document.getElementById('founderTurntableMeta');
    const ttAngleReadout = document.getElementById('ttAngleReadout');
    const ttStepReadout = document.getElementById('ttStepReadout');
    const ttDotsEl = document.getElementById('ttDots');
    const ttStage = document.getElementById('turntableStage');
    const ttSpinBtn = document.getElementById('ttSpinBtn');
    const founderButtons = document.querySelectorAll('.founder-pick');
    let syncingOrbitFromCode = false;

    function is3dMode() {
      const f = founders[activeFounderKey];
      return Boolean(f && f.glb && founder3d);
    }

    function frameUrl(key, angle) {
      if (angle === 0) return `/static/founders/full/${key}.webp?v=${TURNTABLE_VER}`;
      return `/static/founders/turntable/${key}/${angle}.webp?v=${TURNTABLE_VER}`;
    }

    function preloadFounder(key) {
      const f = founders[key];
      if (!f || f.glb) return;
      f.angles.forEach(ang => {
        const u = frameUrl(key, ang);
        if (!preloaded.has(u)) {
          const im = new Image();
          im.decoding = 'async';
          im.src = u;
          preloaded.add(u);
        }
      });
    }

    function updateAngleHud(ang, idx) {
      const f = founders[activeFounderKey];
      ttAngleReadout.textContent = ANGLE_LABELS[ang] || `${Math.round(ang)}°`;
      ttStepReadout.textContent = `${idx + 1} / ${f.angles.length} • ${is3dMode() ? '3D ORBIT' : 'SWIPE'}`;
      ttDotsEl.querySelectorAll('.tt-dot').forEach((d, i) => {
        const isOn = i === idx;
        d.classList.toggle('active', isOn);
        d.setAttribute('aria-pressed', isOn ? 'true' : 'false');
      });
    }

    function renderTurntableFrame() {
      const f = founders[activeFounderKey];
      const ang = f.angles[activeAngleIdx];
      founderImg.src = frameUrl(activeFounderKey, ang);
      founderImg.alt = `${f.name} full-figure 360-degree turntable render at ${ang} degrees`;
      if (is3dMode()) {
        syncingOrbitFromCode = true;
        founder3d.cameraOrbit = `${ang}deg 85deg 3.75m`;
        if (typeof founder3d.jumpCameraToGoal === 'function') {
          try { founder3d.jumpCameraToGoal(); } catch (_) {}
        }
        setTimeout(() => { syncingOrbitFromCode = false; }, 120);
      }
      updateAngleHud(ang, activeAngleIdx);
    }

    if (founder3d) {
      founder3d.addEventListener('camera-change', () => {
        if (!is3dMode() || syncingOrbitFromCode) return;
        try {
          const orbit = founder3d.getCameraOrbit();
          if (!orbit || !Number.isFinite(orbit.theta)) return;
          let deg = ((orbit.theta * 180 / Math.PI) % 360 + 360) % 360;
          const f = founders[activeFounderKey];
          let bestIdx = 0;
          let bestDist = 999;
          f.angles.forEach((a, idx) => {
            const d = Math.min(Math.abs(deg - a), 360 - Math.abs(deg - a));
            if (d < bestDist) { bestDist = d; bestIdx = idx; }
          });
          activeAngleIdx = bestIdx;
          updateAngleHud(f.angles[bestIdx], bestIdx);
        } catch (_) {}
      });
    }

    function rebuildDots() {
      const f = founders[activeFounderKey];
      ttDotsEl.innerHTML = '';
      f.angles.forEach((ang, idx) => {
        const dot = document.createElement('button');
        dot.type = 'button';
        dot.className = 'tt-dot' + (idx === activeAngleIdx ? ' active' : '');
        dot.textContent = `${ang}°`;
        dot.setAttribute('data-angle', String(ang));
        dot.setAttribute('aria-label', `Rotate ${f.name} to ${ang} degrees`);
        dot.setAttribute('aria-pressed', idx === activeAngleIdx ? 'true' : 'false');
        dot.addEventListener('click', (e) => {
          e.stopPropagation();
          stopSpin();
          activeAngleIdx = idx;
          renderTurntableFrame();
        });
        ttDotsEl.appendChild(dot);
      });
    }

    function stepAngle(delta) {
      const n = founders[activeFounderKey].angles.length;
      activeAngleIdx = (activeAngleIdx + delta + n) % n;
      renderTurntableFrame();
    }

    function stopSpin() {
      if (spinTimer) {
        clearInterval(spinTimer);
        spinTimer = null;
      }
      if (founder3d) founder3d.autoRotate = false;
      ttSpinBtn.classList.remove('active');
      ttSpinBtn.setAttribute('aria-pressed', 'false');
    }

    function selectFounder(key) {
      const f = founders[key];
      if (!f) return;
      stopSpin();
      activeFounderKey = key;
      activeAngleIdx = 0;
      preloadFounder(key);
      founderButtons.forEach(b => {
        const isMe = b.getAttribute('data-founder') === key;
        b.classList.toggle('active', isMe);
        b.setAttribute('aria-selected', isMe ? 'true' : 'false');
      });
      const live3d = Boolean(f.glb && founder3d);
      ttStage.classList.toggle('mode-3d', live3d);
      if (ttModeBadge) {
        ttModeBadge.classList.toggle('is-3d', live3d);
        ttModeBadge.textContent = live3d ? 'LIVE 3D GLB • Drag / Swipe' : '360° Turntable • Drag / Swipe';
      }
      if (live3d) {
        if (founder3d.getAttribute('src') !== f.glb) {
          founder3d.setAttribute('poster', frameUrl(key, 0));
          founder3d.setAttribute('src', f.glb);
        }
        founder3d.setAttribute('alt', `${f.name} interactive real-time 3D PBR model`);
      }
      founderKicker.textContent = f.kicker;
      founderName.textContent = f.name;
      founderRole.textContent = f.role;
      founderTtMeta.textContent = live3d
        ? `Live 3D PBR Rigged GLB (${f.angles.map(a => a + '°').join(' / ')} Snapshots) • Drag 360°, spin, or tap angles`
        : `${f.angles.length}-Angle Multi-Render Turntable (${f.angles.map(a => a + '°').join(' / ')}) • Click-drag, swipe, or tap angles`;
      rebuildDots();
      renderTurntableFrame();
    }

    founderButtons.forEach(btn => {
      const key = btn.getAttribute('data-founder');
      btn.addEventListener('pointerenter', () => preloadFounder(key), { passive: true });
      btn.addEventListener('touchstart', () => preloadFounder(key), { passive: true });
      btn.addEventListener('click', () => selectFounder(key));
    });

    document.getElementById('ttPrevBtn').addEventListener('click', (e) => { e.stopPropagation(); stopSpin(); stepAngle(-1); });
    document.getElementById('ttNextBtn').addEventListener('click', (e) => { e.stopPropagation(); stopSpin(); stepAngle(1); });
    ttSpinBtn.addEventListener('click', (e) => {
      e.stopPropagation();
      const spinning = Boolean(spinTimer) || (is3dMode() && founder3d.autoRotate);
      if (spinning) {
        stopSpin();
      } else {
        ttSpinBtn.classList.add('active');
        ttSpinBtn.setAttribute('aria-pressed', 'true');
        if (is3dMode()) {
          founder3d.autoRotate = true;
        } else {
          const intervalMs = founders[activeFounderKey].angles.length >= 8 ? 380 : 540;
          spinTimer = setInterval(() => stepAngle(1), intervalMs);
        }
      }
    });

    ttStage.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowLeft') { e.preventDefault(); stopSpin(); stepAngle(-1); }
      else if (e.key === 'ArrowRight') { e.preventDefault(); stopSpin(); stepAngle(1); }
    });

    // UNIFIED CLICK-DRAG + TOUCH-SWIPE 360° CONTROLLER (IDENTICAL BEHAVIOR ACROSS ALL 15 FOUNDERS)
    let dragActive = false;
    let dragPointerId = null;
    let dragStartX = 0;
    let dragStartY = 0;
    let dragLastX = 0;
    let dragAccum = 0;
    let dragStepsTaken = 0;
    let touchAxis = null; // 'h' | 'v' | null

    function startUnifiedDrag(x, y, pointerId) {
      stopSpin();
      dragActive = true;
      dragPointerId = pointerId;
      dragStartX = x;
      dragStartY = y;
      dragLastX = x;
      dragAccum = 0;
      dragStepsTaken = 0;
      touchAxis = null;
      ttStage.classList.add('dragging');
    }

    function moveUnifiedDrag(x, y) {
      if (!dragActive) return;
      const totalDx = x - dragStartX;
      const totalDy = y - dragStartY;
      if (touchAxis === null && (Math.abs(totalDx) > 8 || Math.abs(totalDy) > 8)) {
        touchAxis = Math.abs(totalDx) >= Math.abs(totalDy) ? 'h' : 'v';
      }
      if (touchAxis === 'v') return;
      const dx = x - dragLastX;
      dragLastX = x;
      dragAccum += dx;
      while (Math.abs(dragAccum) >= UNIFIED_DRAG_STEP_PX) {
        const dir = dragAccum > 0 ? 1 : -1;
        dragAccum -= dir * UNIFIED_DRAG_STEP_PX;
        stepAngle(dir);
        dragStepsTaken += 1;
      }
    }

    function finishUnifiedDrag(x) {
      if (!dragActive) return;
      const netDx = (typeof x === 'number' ? x : dragLastX) - dragStartX;
      // Flick-on-release: even a short intentional horizontal swipe (>= 16px) advances cleanly!
      if (touchAxis !== 'v' && dragStepsTaken === 0 && Math.abs(netDx) >= UNIFIED_FLICK_MIN_PX) {
        stepAngle(netDx > 0 ? 1 : -1);
      }
      dragActive = false;
      dragPointerId = null;
      touchAxis = null;
      ttStage.classList.remove('dragging');
    }

    ttStage.addEventListener('pointerdown', (e) => {
      if (e.pointerType === 'touch') return; // handled by non-passive touch listeners below for Android Chrome axis-lock
      if (e.button !== 0 && e.pointerType === 'mouse') return;
      if (is3dMode()) { stopSpin(); return; } // native <model-viewer camera-controls> handles 60fps 3D mouse orbit!
      startUnifiedDrag(e.clientX, e.clientY, e.pointerId);
      try { ttStage.setPointerCapture(e.pointerId); } catch (_) {}
    });

    ttStage.addEventListener('pointermove', (e) => {
      if (e.pointerType === 'touch' || !dragActive) return;
      moveUnifiedDrag(e.clientX, e.clientY);
    });

    ttStage.addEventListener('pointerup', (e) => {
      if (e.pointerType === 'touch' || !dragActive) return;
      const pid = dragPointerId;
      finishUnifiedDrag(e.clientX);
      try { if (pid !== null) ttStage.releasePointerCapture(pid); } catch (_) {}
    });

    ttStage.addEventListener('pointercancel', (e) => {
      if (e.pointerType === 'touch' || !dragActive) return;
      finishUnifiedDrag(e.clientX);
    });

    // Dedicated Android Chrome / Fold7 / iOS Safari horizontal-locked touch swipe handler
    ttStage.addEventListener('touchstart', (e) => {
      if (!e.touches || e.touches.length !== 1) return;
      if (is3dMode() && e.isTrusted) { stopSpin(); return; } // real user touch handled natively by <model-viewer>; synthetic TouchEvent steps cleanly
      const t = e.touches[0];
      startUnifiedDrag(t.clientX, t.clientY, 'touch');
    }, { passive: true });

    ttStage.addEventListener('touchmove', (e) => {
      if (!dragActive || !e.touches || e.touches.length !== 1) return;
      const t = e.touches[0];
      moveUnifiedDrag(t.clientX, t.clientY);
      if (touchAxis === 'h') {
        e.preventDefault(); // Prevent Android Chrome vertical scroll from stealing horizontal turntable swipes!
      }
    }, { passive: false });

    ttStage.addEventListener('touchend', (e) => {
      if (!dragActive) return;
      const t = (e.changedTouches && e.changedTouches[0]) ? e.changedTouches[0] : null;
      finishUnifiedDrag(t ? t.clientX : dragLastX);
    }, { passive: true });

    ttStage.addEventListener('touchcancel', () => {
      if (!dragActive) return;
      finishUnifiedDrag(dragLastX);
    }, { passive: true });

    // Initialize PRIME live 3D GLB turntable immediately & warm all 15 Founders in background
    selectFounder('prime');
    setTimeout(() => { Object.keys(founders).forEach(preloadFounder); }, 700);

    // Complete Live Fleet Grid
    const categoryOrder = [
      'all', 'Games & Puzzles', 'Family & Lifestyle', 'Productivity & Tools',
      'AI & Social', 'Sovereign Elite', 'Canine Pedigrees'
    ];
    const categoryFiltersEl = document.getElementById('categoryFilters');
    const appsGrid = document.getElementById('appsGrid');
    const searchInput = document.getElementById('appSearch');
    let activeCategory = 'all';
    let searchQuery = '';

    categoryOrder.forEach(cat => {
      const count = cat === 'all' ? appsData.length : appsData.filter(a => a.category === cat).length;
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'filter-btn' + (cat === 'all' ? ' active' : '');
      btn.setAttribute('data-cat', cat);
      btn.setAttribute('role', 'tab');
      btn.setAttribute('aria-selected', cat === 'all' ? 'true' : 'false');
      btn.textContent = cat === 'all' ? `All Profiled (${count})` : `${cat} (${count})`;
      btn.addEventListener('click', () => {
        categoryFiltersEl.querySelectorAll('.filter-btn').forEach(b => {
          b.classList.remove('active'); b.setAttribute('aria-selected', 'false');
        });
        btn.classList.add('active'); btn.setAttribute('aria-selected', 'true');
        activeCategory = cat;
        renderFleet();
      });
      categoryFiltersEl.appendChild(btn);
    });

    function renderFleet() {
      const q = searchQuery.toLowerCase().trim();
      const matched = appsData.filter(app => {
        const matchCat = activeCategory === 'all' || app.category === activeCategory;
        const matchQ = !q ||
          app.name.toLowerCase().includes(q) ||
          app.subtitle.toLowerCase().includes(q) ||
          app.category.toLowerCase().includes(q) ||
          (app.tags || []).some(t => t.toLowerCase().includes(q));
        return matchCat && matchQ;
      });
      appsGrid.innerHTML = '';
      if (!matched.length) {
        appsGrid.innerHTML = `<div style="grid-column:1/-1;text-align:center;color:var(--text-secondary);padding:38px 16px;">No apps matched your filter. Clear search to view all ${appsData.length} profiled apps.</div>`;
        return;
      }
      const frag = document.createDocumentFragment();
      matched.forEach(app => {
        const card = document.createElement('article');
        card.className = 'fleet-card' + (app.flagship ? ' is-flagship' : '');
        card.id = app.id;
        const catLabel = app.flagship ? `Flagship • ${app.category}` : `${app.category} • Live`;
        const demoBtn = app.demoLink ? `<a href="${app.demoLink}" class="btn btn-glass-gold btn-sm">Web Demo</a>` : '';
        const detailsCls = app.demoLink ? 'btn btn-glass btn-sm' : 'btn btn-glass btn-sm btn-details-full';
        card.innerHTML = `
          <div class="fleet-card-head">
            <img src="${app.icon}?v=20261225b" alt="${app.name} icon" class="fleet-card-icon" width="56" height="56" decoding="async" />
            <div class="fleet-card-meta">
              <div class="fleet-card-cat">${catLabel}</div>
              <h3 class="fleet-card-title">${app.name}</h3>
            </div>
          </div>
          <p class="fleet-card-sub">${app.subtitle}</p>
          <div class="fleet-card-actions">
            <a href="${app.playLink}" target="_blank" rel="noopener" class="btn btn-outline-cyan btn-sm btn-play">Google Play</a>
            <span class="btn btn-ios-soon btn-sm btn-ios" role="status" aria-disabled="true" data-ios-door="${app.id}" title="Apple — Coming Soon with the iOS launch — no App Store listing yet"><svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18.71 19.5c-.83 1.24-1.71 2.45-3.05 2.47-1.34.03-1.77-.79-3.29-.79-1.53 0-2 .77-3.27.82-1.31.05-2.3-1.32-3.14-2.53C4.25 17 2.94 12.45 4.7 9.39c.87-1.52 2.43-2.48 4.12-2.51 1.28-.02 2.5.87 3.29.87.78 0 2.26-1.07 3.81-.91.65.03 2.47.26 3.64 1.98-.09.06-2.17 1.28-2.15 3.81.03 3.02 2.65 4.03 2.68 4.04-.03.07-.42 1.44-1.38 2.83M13 3.5c.73-.83 1.94-1.46 2.94-1.5.13 1.17-.34 2.35-1.04 3.19-.69.85-1.83 1.51-2.95 1.42-.15-1.15.41-2.35 1.05-3.11z"/></svg><span class="ios-door-stack"><span class="ios-door-main">Apple</span><span class="ios-door-sub">Coming Soon</span></span></span>
            ${demoBtn}
            <a href="/apps/${app.id}/" class="${detailsCls}">Details</a>
          </div>
        `;
        frag.appendChild(card);
      });
      appsGrid.appendChild(frag);
    }

    searchInput.addEventListener('input', e => { searchQuery = e.target.value; renderFleet(); });
    renderFleet();

    if (window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
      document.addEventListener('pointermove', e => {
        const card = e.target.closest('.glow-card');
        if (!card) return;
        const rect = card.getBoundingClientRect();
        card.style.setProperty('--mx', (e.clientX - rect.left) + 'px');
        card.style.setProperty('--my', (e.clientY - rect.top) + 'px');
      }, { passive: true });
    }

    (function initNeuralField() {
      if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
      const canvas = document.getElementById('neuralCanvas');
      if (!canvas) return;
      const ctx = canvas.getContext('2d');
      let w = 0, h = 0, nodes = [];
      function resize() {
        const dpr = Math.min(window.devicePixelRatio || 1, 2);
        w = window.innerWidth; h = window.innerHeight;
        canvas.width = Math.floor(w * dpr); canvas.height = Math.floor(h * dpr);
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        const count = w < 720 ? 18 : 38;
        nodes = Array.from({ length: count }, (_, i) => ({
          x: Math.random() * w, y: Math.random() * h,
          vx: (Math.random() - 0.5) * 0.28, vy: (Math.random() - 0.5) * 0.28,
          r: Math.random() * 1.4 + 0.8, gold: i % 6 === 0
        }));
      }
      let rafId = 0;
      function frame() {
        ctx.clearRect(0, 0, w, h);
        const maxDist = w < 720 ? 105 : 145;
        for (let i = 0; i < nodes.length; i++) {
          const n = nodes[i];
          n.x += n.vx; n.y += n.vy;
          if (n.x < 0 || n.x > w) n.vx *= -1;
          if (n.y < 0 || n.y > h) n.vy *= -1;
          ctx.beginPath(); ctx.arc(n.x, n.y, n.r, 0, Math.PI * 2);
          ctx.fillStyle = n.gold ? 'rgba(245, 197, 66, 0.48)' : 'rgba(0, 240, 216, 0.44)';
          ctx.fill();
          for (let j = i + 1; j < nodes.length; j++) {
            const m = nodes[j];
            const dist = Math.hypot(n.x - m.x, n.y - m.y);
            if (dist < maxDist) {
              const alpha = (1 - dist / maxDist) * 0.12;
              ctx.beginPath(); ctx.moveTo(n.x, n.y); ctx.lineTo(m.x, m.y);
              ctx.strokeStyle = n.gold ? `rgba(245, 197, 66, ${alpha})` : `rgba(0, 240, 216, ${alpha})`;
              ctx.lineWidth = 0.8; ctx.stroke();
            }
          }
        }
        rafId = requestAnimationFrame(frame);
      }
      resize(); frame();
      window.addEventListener('resize', resize, { passive: true });
      document.addEventListener('visibilitychange', () => { if (document.hidden) cancelAnimationFrame(rafId); else frame(); });
    })();
  </script>
</body>
</html>
'''

out_html = (
    HTML_TEMPLATE
    .replace("__LIVE_PROD__", str(LIVE_PROD))
    .replace("__IN_REVIEW__", str(IN_REVIEW))
    .replace("__CONSOLE_TOTAL__", str(CONSOLE_TOTAL))
    .replace("__SITE_PROFILED__", str(SITE_PROFILED))
    .replace("__DATE_LABEL__", DATE_LABEL)
    .replace("__CONSOLE_DATE__", CONSOLE_DATE)
    .replace("__APPS_JSON__", APPS_JSON)
    .replace("__COUNTS_INLINE_JSON__", COUNTS_INLINE_JSON)
)

(REPO / "index.html").write_text(out_html, encoding="utf-8", newline="\n")
print(f"WROTE index.html ({len(out_html)} bytes) | synced from static/counts.json: live={LIVE_PROD}, in_review={IN_REVIEW}, console_total={CONSOLE_TOTAL}, profiled={SITE_PROFILED}, date={DATE_LABEL}")
