#!/usr/bin/env python3
"""Generate E:/neon-site/sovereigndevelopers-site/index.html from apps/apps_data.json.

Honors NEON-01 through NEON-04:
- HOPE & WHOP side-by-side at top (header + hero doors), trimmed echo everywhere else
- Sweat • iBot • YouTube Coming Soon banner promoted directly below hero doors
- Every Whop product card deep-linked to its own Whop product page + NEON-04 NFL VIP ladder
- 4 art-backed high-contrast Sovereign Pillars matching the hero quantum core style
- Whole live fleet rendered by default (all 74 reconciled Play apps), zero marquee, zero package IDs on public pages
- Buttons everywhere, zero naked links, zero stale counts (48/27/68/69/$14.99 dead)
"""
import json
from pathlib import Path

REPO = Path(r"E:\neon-site\sovereigndevelopers-site")
raw_apps = json.loads((REPO / "apps" / "apps_data.json").read_text(encoding="utf-8"))

# Reorder so Michael's flagship Vanguard apps lead the unified full grid cleanly
VANGUARD_ORDER = [
    "forever-spark", "forever-love", "forever-us", "full-metal",
    "chore-root", "scholar-vault", "echo", "multimind",
    "midnight-confession", "secure-match", "ibot-social", "ai-forge",
    "parcel-ping",
]
rank = {aid: i for i, aid in enumerate(VANGUARD_ORDER)}
ordered = sorted(raw_apps, key=lambda a: (0 if a["id"] in rank else 1, rank.get(a["id"], 999)))

# Strip raw packageName from public embedded data (NEON-03 #4: no package strings on public pages)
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

LIVE_COUNT = len(public_apps)
APPS_JSON = json.dumps(public_apps, separators=(",", ":"), ensure_ascii=False)

HTML_TEMPLATE = r'''<!doctype html>
<html lang="en" class="scroll-smooth">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
  <title>Sovereign Developers — Autonomous AI Studio | __LIVE_COUNT__ Live Google Play Apps</title>
  <meta name="description" content="Sovereign Developers is an autonomous AI fleet building real software at scale: __LIVE_COUNT__ Android apps live on Google Play under DiGiTalSoul with more in review from a 149-listing account, Titan Crypto VIP on Whop, $HOPE charity coin, and Sweat × iBot Coming Soon." />
  <meta name="keywords" content="Sovereign Developers, DiGiTalSoul, Autonomous AI Studio, Titan Crypto VIP, Whop, HOPE Charity Coin, Sweat Sector Zero, iBot Social, Google Play Apps, Android Apps" />
  <meta name="author" content="Sovereign Developers LLC" />
  <meta name="theme-color" content="#03050a" />
  <link rel="canonical" href="https://sovereigndevelopers.org/" />

  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Sovereign Developers" />
  <meta property="og:title" content="Sovereign Developers — Autonomous AI Fleet Building Real Software" />
  <meta property="og:description" content="__LIVE_COUNT__ Android apps live on Google Play (more in review across a 149-listing account), Titan Crypto VIP live on Whop, $HOPE for pediatric health, and Sweat × iBot × @sovereignibot Coming Soon." />
  <meta property="og:url" content="https://sovereigndevelopers.org/" />
  <meta property="og:image" content="https://sovereigndevelopers.org/static/hero-chip.jpg" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="Sovereign Developers — Autonomous AI Studio" />
  <meta name="twitter:description" content="__LIVE_COUNT__ live Google Play apps, Titan Crypto VIP on Whop, $HOPE charity coin, and Sweat × iBot Coming Soon." />
  <meta name="twitter:image" content="https://sovereigndevelopers.org/static/hero-chip.jpg" />

  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@600;700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet" />

  <style>
    :root {
      --bg-void: #03050a;
      --bg-surface: rgba(10, 17, 31, 0.84);
      --bg-surface-strong: rgba(13, 21, 38, 0.94);

      --cyan: #00f0d8;
      --cyan-glow: rgba(0, 240, 216, 0.38);
      --ion: #38bdf8;
      --gold: #f5c542;
      --gold-hot: #ff9a2e;
      --ember: #ff4d2e;
      --crimson: #ff1e56;
      --violet: #9b6dff;
      --emerald: #10b981;

      --text-primary: #f6f9fe;
      --text-secondary: #cdd8e9;
      --text-muted: #98a9c4;

      --border-subtle: rgba(255, 255, 255, 0.1);
      --border-cyan: rgba(0, 240, 216, 0.34);
      --border-gold: rgba(245, 197, 66, 0.38);

      --radius-md: 16px;
      --radius-lg: 22px;
      --radius-xl: 28px;

      --font-display: 'Space Grotesk', system-ui, -apple-system, sans-serif;
      --font-tech: 'Chakra Petch', 'Space Grotesk', system-ui, sans-serif;
      --font-heading: 'Space Grotesk', system-ui, sans-serif;
      --font-body: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      --font-mono: 'JetBrains Mono', ui-monospace, monospace;
    }

    *, *::before, *::after {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    html {
      background: var(--bg-void);
      color: var(--text-primary);
      scroll-padding-top: 82px;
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
    .cosmos-bg {
      position: fixed;
      inset: 0;
      z-index: 0;
      pointer-events: none;
      overflow: hidden;
    }

    .cosmos-grid {
      position: absolute;
      inset: 0;
      background-image:
        linear-gradient(rgba(0, 240, 216, 0.032) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0, 240, 216, 0.032) 1px, transparent 1px);
      background-size: 56px 56px;
      mask-image: radial-gradient(ellipse 92% 72% at 50% 14%, #000 35%, transparent 95%);
      -webkit-mask-image: radial-gradient(ellipse 92% 72% at 50% 14%, #000 35%, transparent 95%);
    }

    .cosmos-orb {
      position: absolute;
      border-radius: 50%;
      filter: blur(115px);
      opacity: 0.44;
    }

    .orb-cyan {
      width: min(680px, 95vw);
      height: 520px;
      top: -190px;
      left: -80px;
      background: radial-gradient(circle, rgba(0, 240, 216, 0.24), transparent 70%);
    }

    .orb-gold {
      width: min(560px, 90vw);
      height: 460px;
      top: -130px;
      right: -120px;
      background: radial-gradient(circle, rgba(245, 197, 66, 0.16), transparent 70%);
    }

    .orb-ember {
      width: min(680px, 95vw);
      height: 520px;
      top: 560px;
      left: 50%;
      transform: translateX(-50%);
      background: radial-gradient(circle, rgba(255, 77, 46, 0.16), rgba(155, 109, 255, 0.09) 45%, transparent 72%);
    }

    .cosmos-grain {
      position: absolute;
      inset: 0;
      opacity: 0.03;
      background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 200 200' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");
    }

    #neuralCanvas {
      position: fixed;
      inset: 0;
      width: 100%;
      height: 100%;
      z-index: 0;
      pointer-events: none;
      opacity: 0.5;
    }

    /* Specular Pointer Highlight */
    .glow-card {
      --mx: 50%;
      --my: 50%;
      position: relative;
    }

    .glow-card::after {
      content: '';
      position: absolute;
      inset: 0;
      border-radius: inherit;
      background: radial-gradient(380px circle at var(--mx) var(--my), rgba(0, 240, 216, 0.09), transparent 60%);
      opacity: 0;
      transition: opacity 0.3s ease;
      pointer-events: none;
    }

    .glow-card.glow-gold::after {
      background: radial-gradient(380px circle at var(--mx) var(--my), rgba(245, 197, 66, 0.11), transparent 60%);
    }

    .glow-card:hover::after {
      opacity: 1;
    }

    /* Universal Button System — Zero Naked Links Anywhere */
    .btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      min-height: 44px;
      max-width: 100%;
      padding: 11px 18px;
      border-radius: 12px;
      font-family: var(--font-heading);
      font-size: 0.875rem;
      font-weight: 700;
      letter-spacing: 0.015em;
      line-height: 1.25;
      text-align: center;
      text-decoration: none;
      cursor: pointer;
      border: 1px solid transparent;
      transition: transform 0.22s cubic-bezier(0.16, 1, 0.3, 1),
                  box-shadow 0.22s ease,
                  border-color 0.22s ease,
                  background 0.22s ease,
                  color 0.22s ease;
      position: relative;
      overflow: hidden;
      white-space: normal;
      user-select: none;
      -webkit-tap-highlight-color: transparent;
    }

    .btn::after {
      content: '';
      position: absolute;
      inset: 0;
      background: linear-gradient(115deg, transparent 20%, rgba(255, 255, 255, 0.18) 50%, transparent 80%);
      transform: translateX(-125%);
      transition: transform 0.55s ease;
      pointer-events: none;
    }

    .btn:hover::after { transform: translateX(125%); }
    .btn:hover { transform: translateY(-2px); }
    .btn:active { transform: translateY(0) scale(0.985); }
    .btn:focus-visible { outline: 2px solid var(--cyan); outline-offset: 2px; }

    .btn-cyan {
      background: linear-gradient(135deg, #00f0d8 0%, #22c1f1 100%);
      color: #030712;
      box-shadow: 0 6px 24px rgba(0, 240, 216, 0.32), inset 0 1px 0 rgba(255, 255, 255, 0.42);
    }

    .btn-cyan:hover { box-shadow: 0 10px 32px rgba(0, 240, 216, 0.52); }

    .btn-whop {
      background: linear-gradient(135deg, #0ea5e9 0%, #00f0d8 100%);
      color: #030712;
      box-shadow: 0 6px 24px rgba(14, 165, 233, 0.36), inset 0 1px 0 rgba(255, 255, 255, 0.42);
    }

    .btn-whop:hover { box-shadow: 0 10px 34px rgba(0, 240, 216, 0.52); }

    .btn-hope {
      background: linear-gradient(135deg, #f5c542 0%, #ff9a2e 100%);
      color: #090602;
      box-shadow: 0 6px 24px rgba(245, 197, 66, 0.38), inset 0 1px 0 rgba(255, 255, 255, 0.45);
    }

    .btn-hope:hover { box-shadow: 0 10px 34px rgba(245, 197, 66, 0.58); }

    .btn-youtube {
      background: linear-gradient(135deg, #ff1e56 0%, #ff5722 100%);
      color: #ffffff;
      box-shadow: 0 8px 28px rgba(255, 30, 86, 0.45), inset 0 1px 0 rgba(255, 255, 255, 0.32);
    }

    .btn-youtube:hover { box-shadow: 0 12px 38px rgba(255, 30, 86, 0.65); }

    .btn-glass {
      background: rgba(255, 255, 255, 0.06);
      border-color: rgba(255, 255, 255, 0.16);
      color: var(--text-primary);
      backdrop-filter: blur(12px);
    }

    .btn-glass:hover {
      background: rgba(0, 240, 216, 0.13);
      border-color: rgba(0, 240, 216, 0.48);
      color: #ffffff;
      box-shadow: 0 6px 22px rgba(0, 240, 216, 0.18);
    }

    .btn-glass-gold {
      background: rgba(245, 197, 66, 0.09);
      border-color: rgba(245, 197, 66, 0.4);
      color: #fde68a;
    }

    .btn-glass-gold:hover {
      background: rgba(245, 197, 66, 0.2);
      border-color: var(--gold);
      color: #ffffff;
      box-shadow: 0 6px 24px rgba(245, 197, 66, 0.26);
    }

    .btn-outline-cyan {
      background: rgba(0, 240, 216, 0.075);
      border-color: rgba(0, 240, 216, 0.4);
      color: var(--cyan);
    }

    .btn-outline-cyan:hover {
      background: var(--cyan);
      color: #030712;
      box-shadow: 0 8px 26px var(--cyan-glow);
    }

    .btn-sm {
      min-height: 38px;
      padding: 8px 13px;
      font-size: 0.78rem;
      border-radius: 10px;
    }

    .btn-lg {
      min-height: 50px;
      padding: 13px 22px;
      font-size: 0.94rem;
      border-radius: 14px;
    }

    .btn svg { flex-shrink: 0; }

    /* Sticky Top Command Header */
    .site-header {
      position: sticky;
      top: 0;
      z-index: 120;
      background: rgba(3, 5, 10, 0.88);
      backdrop-filter: blur(20px);
      -webkit-backdrop-filter: blur(20px);
      border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    }

    .header-inner {
      max-width: 1380px;
      margin: 0 auto;
      padding: 10px 20px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }

    .brand-btn {
      display: inline-flex;
      align-items: center;
      gap: 10px;
      text-decoration: none;
      padding: 5px 11px 5px 5px;
      border-radius: 12px;
      border: 1px solid rgba(255, 255, 255, 0.09);
      background: rgba(255, 255, 255, 0.035);
      transition: border-color 0.2s, background 0.2s;
      flex-shrink: 0;
    }

    .brand-btn:hover {
      border-color: var(--border-cyan);
      background: rgba(0, 240, 216, 0.07);
    }

    .brand-mark {
      width: 36px;
      height: 36px;
      border-radius: 10px;
      background: linear-gradient(135deg, #091326 0%, #0f253d 100%);
      border: 1px solid rgba(0, 240, 216, 0.45);
      display: grid;
      place-items: center;
      box-shadow: 0 0 18px rgba(0, 240, 216, 0.25);
    }

    .brand-copy {
      display: flex;
      flex-direction: column;
      line-height: 1.1;
    }

    .brand-name {
      font-family: var(--font-tech);
      font-size: 0.96rem;
      font-weight: 700;
      letter-spacing: 0.09em;
      color: #ffffff;
    }

    .brand-tag {
      font-family: var(--font-mono);
      font-size: 0.62rem;
      color: var(--cyan);
      letter-spacing: 0.12em;
      text-transform: uppercase;
      margin-top: 2px;
    }

    .header-nav {
      display: flex;
      align-items: center;
      gap: 6px;
    }

    .nav-pill {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      min-height: 38px;
      padding: 7px 13px;
      border-radius: 10px;
      font-family: var(--font-heading);
      font-size: 0.82rem;
      font-weight: 600;
      color: var(--text-secondary);
      text-decoration: none;
      border: 1px solid transparent;
      background: transparent;
      transition: all 0.2s ease;
      white-space: nowrap;
    }

    .nav-pill:hover {
      color: #ffffff;
      background: rgba(255, 255, 255, 0.07);
      border-color: rgba(255, 255, 255, 0.14);
    }

    .nav-pill .dot-hot {
      width: 6px;
      height: 6px;
      border-radius: 50%;
      background: var(--ember);
      box-shadow: 0 0 8px var(--ember);
    }

    .headline-doors-bar {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-shrink: 0;
    }

    .headline-doors-bar .btn {
      min-height: 40px;
      padding: 8px 16px;
      font-size: 0.82rem;
      border-radius: 11px;
      white-space: nowrap;
    }

    /* Main Container */
    main {
      position: relative;
      z-index: 2;
      max-width: 1380px;
      margin: 0 auto;
      padding: 20px 20px 88px;
    }

    /* ================= HERO SECTION (COMPACT SO COMING SOON RISES IMMEDIATELY BELOW DOORS) ================= */
    .hero {
      position: relative;
      padding: 12px 0 34px;
      display: grid;
      grid-template-columns: minmax(0, 1.18fr) minmax(0, 0.82fr);
      gap: 36px;
      align-items: center;
    }

    .hero-left { min-width: 0; }

    .telemetry-pill {
      display: inline-flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 9px;
      padding: 7px 14px;
      border-radius: 999px;
      background: rgba(0, 240, 216, 0.08);
      border: 1px solid rgba(0, 240, 216, 0.3);
      font-family: var(--font-mono);
      font-size: 0.72rem;
      font-weight: 600;
      letter-spacing: 0.07em;
      text-transform: uppercase;
      color: var(--cyan);
      margin-bottom: 14px;
      max-width: 100%;
    }

    .pulse-dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: var(--cyan);
      box-shadow: 0 0 12px var(--cyan);
      animation: pulseGlow 2.2s ease-in-out infinite;
      flex-shrink: 0;
    }

    @keyframes pulseGlow {
      0%, 100% { transform: scale(0.9); opacity: 0.75; }
      50% { transform: scale(1.3); opacity: 1; }
    }

    .hero-title {
      font-family: var(--font-tech);
      font-size: clamp(2.45rem, 5.1vw, 4.7rem);
      font-weight: 700;
      line-height: 0.95;
      letter-spacing: -0.015em;
      color: #ffffff;
      margin-bottom: 14px;
      text-transform: uppercase;
      overflow-wrap: break-word;
    }

    .hero-title .grad-cyan {
      background: linear-gradient(120deg, #ffffff 0%, #8bfcf0 38%, #38bdf8 86%);
      -webkit-background-clip: text;
      background-clip: text;
      -webkit-text-fill-color: transparent;
    }

    .hero-lead {
      font-size: clamp(0.99rem, 1.4vw, 1.13rem);
      color: var(--text-secondary);
      max-width: 620px;
      line-height: 1.62;
      margin-bottom: 22px;
    }

    .hero-lead strong { color: #ffffff; font-weight: 600; }

    /* TOP DUAL HEADLINE DOORS — WHOP + $HOPE SIDE BY SIDE, CLEAN 1-BUTTON FOCUS (NO ECHO) */
    .dual-doors {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 14px;
      margin-bottom: 16px;
    }

    .door-card {
      border-radius: 18px;
      padding: 18px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 14px;
      overflow: hidden;
      border: 1px solid var(--border-subtle);
      background: var(--bg-surface);
      backdrop-filter: blur(18px);
      transition: transform 0.26s cubic-bezier(0.16, 1, 0.3, 1), border-color 0.26s ease, box-shadow 0.26s ease;
      min-width: 0;
    }

    .door-card:hover { transform: translateY(-3px); }

    .door-card-whop {
      border-color: rgba(0, 240, 216, 0.36);
      background: linear-gradient(145deg, rgba(14, 165, 233, 0.14) 0%, rgba(7, 13, 25, 0.94) 62%);
      box-shadow: 0 12px 34px rgba(0, 0, 0, 0.42), inset 0 1px 0 rgba(0, 240, 216, 0.28);
    }

    .door-card-whop:hover { border-color: var(--cyan); box-shadow: 0 16px 42px rgba(0, 240, 216, 0.2); }

    .door-card-hope {
      border-color: rgba(245, 197, 66, 0.4);
      background: linear-gradient(145deg, rgba(245, 197, 66, 0.14) 0%, rgba(12, 10, 18, 0.94) 62%);
      box-shadow: 0 12px 34px rgba(0, 0, 0, 0.42), inset 0 1px 0 rgba(245, 197, 66, 0.32);
    }

    .door-card-hope:hover { border-color: var(--gold); box-shadow: 0 16px 42px rgba(245, 197, 66, 0.22); }

    .door-top {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      margin-bottom: 6px;
    }

    .door-kicker {
      font-family: var(--font-mono);
      font-size: 0.67rem;
      font-weight: 700;
      letter-spacing: 0.1em;
      text-transform: uppercase;
    }

    .door-card-whop .door-kicker { color: var(--cyan); }
    .door-card-hope .door-kicker { color: var(--gold); }

    .door-badge {
      font-family: var(--font-mono);
      font-size: 0.63rem;
      font-weight: 700;
      padding: 3px 8px;
      border-radius: 999px;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      flex-shrink: 0;
    }

    .door-card-whop .door-badge {
      background: rgba(0, 240, 216, 0.15);
      color: var(--cyan);
      border: 1px solid rgba(0, 240, 216, 0.32);
    }

    .door-card-hope .door-badge {
      background: rgba(245, 197, 66, 0.16);
      color: var(--gold);
      border: 1px solid rgba(245, 197, 66, 0.36);
    }

    .door-title {
      font-family: var(--font-heading);
      font-size: 1.2rem;
      font-weight: 700;
      color: #ffffff;
      line-height: 1.2;
      margin-bottom: 5px;
    }

    .door-desc {
      font-size: 0.85rem;
      color: var(--text-secondary);
      line-height: 1.5;
    }

    .door-card .btn { width: 100%; }

    .hero-sub-actions {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
    }

    /* Hero Right: Sovereign Quantum Core Visual Stage */
    .hero-visual {
      position: relative;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      min-width: 0;
    }

    .core-stage {
      position: relative;
      width: 100%;
      max-width: 460px;
      border-radius: 24px;
      padding: 16px;
      background: linear-gradient(160deg, rgba(14, 24, 44, 0.9) 0%, rgba(5, 9, 18, 0.96) 100%);
      border: 1px solid rgba(0, 240, 216, 0.28);
      box-shadow: 0 26px 76px rgba(0, 0, 0, 0.65), 0 0 56px rgba(0, 240, 216, 0.11);
      overflow: hidden;
    }

    .core-stage::before {
      content: '';
      position: absolute;
      inset: -1px;
      border-radius: 24px;
      padding: 1px;
      background: linear-gradient(135deg, rgba(0, 240, 216, 0.52), rgba(56, 189, 248, 0.08) 45%, rgba(245, 197, 66, 0.44));
      -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
      -webkit-mask-composite: xor;
      mask-composite: exclude;
      pointer-events: none;
    }

    .core-hud-top {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-family: var(--font-mono);
      font-size: 0.68rem;
      color: var(--text-muted);
      letter-spacing: 0.08em;
      text-transform: uppercase;
      margin-bottom: 10px;
    }

    .core-hud-live {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      color: var(--emerald);
      font-weight: 700;
    }

    .core-hud-live::before {
      content: '';
      width: 6px;
      height: 6px;
      border-radius: 50%;
      background: var(--emerald);
      box-shadow: 0 0 8px var(--emerald);
    }

    .core-image-wrap {
      position: relative;
      border-radius: 16px;
      overflow: hidden;
      aspect-ratio: 4 / 3.15;
      background: #04070e;
      border: 1px solid rgba(255, 255, 255, 0.08);
    }

    .core-image-wrap img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center 47%;
      display: block;
      transform: scale(1.08);
      animation: coreFloat 9s ease-in-out infinite alternate;
    }

    @keyframes coreFloat {
      0% { transform: scale(1.07) translateY(0px); }
      100% { transform: scale(1.12) translateY(-6px); }
    }

    .core-image-vignette {
      position: absolute;
      inset: 0;
      background: radial-gradient(circle at 50% 48%, transparent 38%, rgba(3, 5, 10, 0.72) 100%);
      pointer-events: none;
    }

    .core-telemetry-grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 9px;
      margin-top: 12px;
    }

    .core-stat {
      background: rgba(255, 255, 255, 0.04);
      border: 1px solid rgba(255, 255, 255, 0.08);
      border-radius: 13px;
      padding: 10px 13px;
    }

    .core-stat-val {
      font-family: var(--font-tech);
      font-size: 1.55rem;
      font-weight: 700;
      line-height: 1;
      color: #ffffff;
      margin-bottom: 4px;
    }

    .core-stat-val.accent-cyan { color: var(--cyan); }
    .core-stat-val.accent-gold { color: var(--gold); }
    .core-stat-val.accent-ember { color: #ff7b54; }

    .core-stat-lbl {
      font-family: var(--font-mono);
      font-size: 0.63rem;
      color: var(--text-muted);
      letter-spacing: 0.06em;
      text-transform: uppercase;
    }

    /* ================= PROMOTED #2 FOCAL BANNER: SWEAT • iBOT • YOUTUBE COMING SOON ================= */
    .launch-banner {
      position: relative;
      margin: 4px 0 82px;
      border-radius: var(--radius-xl);
      padding: 2px;
      background: linear-gradient(125deg, var(--ember) 0%, var(--gold) 32%, var(--cyan) 68%, var(--violet) 100%);
      box-shadow: 0 28px 90px rgba(0, 0, 0, 0.72), 0 0 80px rgba(255, 77, 46, 0.18), 0 0 60px rgba(0, 240, 216, 0.12);
    }

    .launch-banner-inner {
      position: relative;
      border-radius: calc(var(--radius-xl) - 2px);
      background:
        radial-gradient(ellipse 75% 65% at 15% 15%, rgba(255, 30, 86, 0.19), transparent 62%),
        radial-gradient(ellipse 65% 60% at 85% 25%, rgba(0, 240, 216, 0.16), transparent 62%),
        radial-gradient(ellipse 60% 50% at 50% 100%, rgba(245, 197, 66, 0.11), transparent 70%),
        #060913;
      padding: clamp(22px, 3.8vw, 44px);
      overflow: hidden;
    }

    .launch-banner-inner::before {
      content: '';
      position: absolute;
      inset: 0;
      background-image:
        linear-gradient(rgba(255, 255, 255, 0.025) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255, 255, 255, 0.025) 1px, transparent 1px);
      background-size: 36px 36px;
      pointer-events: none;
      opacity: 0.65;
    }

    .launch-grid {
      position: relative;
      z-index: 2;
      display: grid;
      grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr);
      gap: 32px;
      align-items: center;
    }

    .launch-copy { min-width: 0; }

    .launch-eyebrow {
      display: inline-flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 9px;
      padding: 7px 14px;
      border-radius: 999px;
      background: rgba(255, 30, 86, 0.16);
      border: 1px solid rgba(255, 77, 46, 0.55);
      font-family: var(--font-mono);
      font-size: 0.72rem;
      font-weight: 700;
      letter-spacing: 0.1em;
      text-transform: uppercase;
      color: #ffab98;
      margin-bottom: 14px;
      max-width: 100%;
    }

    .launch-eyebrow .beacon {
      width: 9px;
      height: 9px;
      border-radius: 50%;
      background: #ff2e55;
      box-shadow: 0 0 12px #ff2e55;
      animation: pulseGlow 1.4s infinite;
      flex-shrink: 0;
    }

    .launch-headline {
      font-family: var(--font-tech);
      font-size: clamp(2.15rem, 4.7vw, 4.05rem);
      font-weight: 700;
      line-height: 0.98;
      letter-spacing: -0.01em;
      color: #ffffff;
      margin-bottom: 10px;
      text-transform: uppercase;
    }

    .launch-headline .sep { color: var(--gold); margin: 0 3px; }

    .launch-status-line {
      font-family: var(--font-heading);
      font-size: clamp(1.06rem, 2vw, 1.46rem);
      font-weight: 700;
      background: linear-gradient(90deg, #ff7b54 0%, #f5c542 48%, #00f0d8 100%);
      -webkit-background-clip: text;
      background-clip: text;
      -webkit-text-fill-color: transparent;
      margin-bottom: 14px;
    }

    .launch-desc {
      font-size: 0.98rem;
      color: var(--text-secondary);
      max-width: 640px;
      line-height: 1.65;
      margin-bottom: 22px;
    }

    .launch-pillars {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 12px;
    }

    .pillar-box {
      background: rgba(255, 255, 255, 0.045);
      border: 1px solid rgba(255, 255, 255, 0.11);
      border-radius: 16px;
      padding: 14px 15px;
      backdrop-filter: blur(10px);
    }

    .pillar-tag {
      display: inline-block;
      font-family: var(--font-mono);
      font-size: 0.62rem;
      font-weight: 700;
      letter-spacing: 0.09em;
      text-transform: uppercase;
      padding: 3px 7px;
      border-radius: 6px;
      margin-bottom: 8px;
    }

    .tag-soon { background: rgba(255, 77, 46, 0.2); color: #ffab98; border: 1px solid rgba(255, 77, 46, 0.45); }
    .tag-live { background: rgba(16, 185, 129, 0.18); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.38); }
    .tag-yt { background: rgba(245, 197, 66, 0.18); color: var(--gold); border: 1px solid rgba(245, 197, 66, 0.38); }

    .pillar-box h3 {
      font-family: var(--font-heading);
      font-size: 0.96rem;
      font-weight: 700;
      color: #ffffff;
      margin-bottom: 5px;
    }

    .pillar-box p {
      font-size: 0.82rem;
      color: var(--text-secondary);
      line-height: 1.5;
    }

    /* Interactive Founder Stage inside Banner */
    .founder-stage {
      position: relative;
      display: flex;
      flex-direction: column;
      gap: 12px;
      min-width: 0;
    }

    .founder-spotlight {
      position: relative;
      border-radius: 22px;
      overflow: hidden;
      aspect-ratio: 4 / 4.25;
      max-height: 430px;
      width: 100%;
      background: #080d1a;
      border: 1px solid rgba(255, 255, 255, 0.16);
      box-shadow: 0 24px 60px rgba(0, 0, 0, 0.6);
    }

    .founder-spotlight img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center top;
      display: block;
      transition: opacity 0.24s ease, transform 0.35s ease;
    }

    .founder-spotlight-overlay {
      position: absolute;
      inset: 0;
      background: linear-gradient(180deg, rgba(3, 5, 10, 0.08) 0%, transparent 45%, rgba(3, 5, 10, 0.94) 100%);
      display: flex;
      flex-direction: column;
      justify-content: flex-end;
      padding: 18px 20px;
    }

    .founder-meta-kicker {
      font-family: var(--font-mono);
      font-size: 0.68rem;
      font-weight: 700;
      letter-spacing: 0.13em;
      text-transform: uppercase;
      color: var(--cyan);
      margin-bottom: 3px;
    }

    .founder-meta-name {
      font-family: var(--font-tech);
      font-size: 1.75rem;
      font-weight: 700;
      letter-spacing: 0.04em;
      color: #ffffff;
      line-height: 1.05;
    }

    .founder-meta-role {
      font-size: 0.85rem;
      color: var(--text-secondary);
      margin-top: 4px;
    }

    .founder-roster-btns {
      display: grid;
      grid-template-columns: repeat(6, minmax(0, 1fr));
      gap: 8px;
    }

    .founder-pick {
      position: relative;
      border-radius: 12px;
      overflow: hidden;
      border: 2px solid rgba(255, 255, 255, 0.14);
      background: #09101f;
      padding: 0;
      cursor: pointer;
      aspect-ratio: 1 / 1.12;
      transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
    }

    .founder-pick img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center top;
      display: block;
      opacity: 0.74;
      transition: opacity 0.2s ease, transform 0.25s ease;
    }

    .founder-pick span {
      position: absolute;
      left: 0;
      right: 0;
      bottom: 0;
      padding: 3px 4px;
      background: linear-gradient(transparent, rgba(3, 5, 10, 0.94));
      font-family: var(--font-mono);
      font-size: 0.6rem;
      font-weight: 700;
      color: #ffffff;
      text-align: center;
      text-transform: uppercase;
      letter-spacing: 0.05em;
    }

    .founder-pick:hover img,
    .founder-pick.active img { opacity: 1; transform: scale(1.06); }

    .founder-pick.active {
      border-color: var(--cyan);
      box-shadow: 0 0 18px rgba(0, 240, 216, 0.45);
      transform: translateY(-2px);
    }

    .follow-dock {
      position: relative;
      z-index: 2;
      margin-top: 24px;
      padding-top: 20px;
      border-top: 1px solid rgba(255, 255, 255, 0.11);
      display: flex;
      flex-direction: column;
      gap: 12px;
    }

    .follow-dock-label {
      font-family: var(--font-mono);
      font-size: 0.72rem;
      font-weight: 700;
      letter-spacing: 0.1em;
      text-transform: uppercase;
      color: var(--text-secondary);
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .follow-dock-primary,
    .follow-dock-socials {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
    }

    /* ================= SECTION HEADERS ================= */
    .sec {
      margin-bottom: 84px;
      position: relative;
    }

    .sec-head {
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      gap: 20px;
      flex-wrap: wrap;
      margin-bottom: 30px;
    }

    .sec-head-center {
      text-align: center;
      max-width: 780px;
      margin: 0 auto 32px;
    }

    .sec-tag {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      font-family: var(--font-mono);
      font-size: 0.72rem;
      font-weight: 700;
      letter-spacing: 0.15em;
      text-transform: uppercase;
      color: var(--cyan);
      margin-bottom: 8px;
    }

    .sec-tag.gold { color: var(--gold); }

    .sec-title {
      font-family: var(--font-display);
      font-size: clamp(1.95rem, 3.8vw, 3.15rem);
      font-weight: 700;
      line-height: 1.06;
      letter-spacing: -0.03em;
      color: #ffffff;
    }

    .sec-desc {
      margin-top: 10px;
      font-size: 1rem;
      color: var(--text-secondary);
      max-width: 660px;
      line-height: 1.65;
    }

    .sec-head-center .sec-desc { margin-left: auto; margin-right: auto; }

    /* ================= ART-BACKED HIGH-CONTRAST PILLARS (NEON-03 #5) ================= */
    .pillar-grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 20px;
    }

    .pillar-card {
      border-radius: var(--radius-lg);
      background: linear-gradient(165deg, rgba(14, 24, 44, 0.92) 0%, rgba(6, 11, 22, 0.97) 100%);
      border: 1px solid rgba(0, 240, 216, 0.22);
      overflow: hidden;
      display: flex;
      flex-direction: column;
      box-shadow: 0 18px 50px rgba(0, 0, 0, 0.5);
      transition: transform 0.28s cubic-bezier(0.16, 1, 0.3, 1), border-color 0.28s ease, box-shadow 0.28s ease;
    }

    .pillar-card:hover {
      transform: translateY(-4px);
      border-color: var(--cyan);
      box-shadow: 0 24px 60px rgba(0, 0, 0, 0.6), 0 0 28px rgba(0, 240, 216, 0.14);
    }

    .pillar-card.pillar-gold {
      border-color: rgba(245, 197, 66, 0.3);
      background: linear-gradient(165deg, rgba(28, 22, 12, 0.92) 0%, rgba(8, 11, 20, 0.97) 100%);
    }

    .pillar-card.pillar-gold:hover {
      border-color: var(--gold);
      box-shadow: 0 24px 60px rgba(0, 0, 0, 0.6), 0 0 28px rgba(245, 197, 66, 0.16);
    }

    .pillar-art-wrap {
      position: relative;
      width: 100%;
      aspect-ratio: 16 / 9;
      background: #04070e;
      overflow: hidden;
      border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    }

    .pillar-art-wrap img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
      transition: transform 0.45s cubic-bezier(0.16, 1, 0.3, 1);
    }

    .pillar-card:hover .pillar-art-wrap img {
      transform: scale(1.04);
    }

    .pillar-art-scrim {
      position: absolute;
      inset: 0;
      background: linear-gradient(180deg, transparent 45%, rgba(6, 11, 22, 0.85) 100%);
      pointer-events: none;
    }

    .pillar-badge-overlay {
      position: absolute;
      left: 18px;
      bottom: 14px;
      font-family: var(--font-mono);
      font-size: 0.7rem;
      font-weight: 700;
      letter-spacing: 0.13em;
      text-transform: uppercase;
      padding: 5px 11px;
      border-radius: 999px;
      background: rgba(4, 8, 18, 0.82);
      border: 1px solid rgba(0, 240, 216, 0.42);
      color: var(--cyan);
      backdrop-filter: blur(8px);
    }

    .pillar-gold .pillar-badge-overlay {
      border-color: rgba(245, 197, 66, 0.48);
      color: var(--gold);
    }

    .pillar-body {
      padding: 22px 24px 24px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 14px;
      flex: 1;
    }

    .pillar-body h3 {
      font-family: var(--font-heading);
      font-size: 1.38rem;
      font-weight: 700;
      color: #ffffff;
      line-height: 1.22;
      margin-bottom: 8px;
    }

    .pillar-body p {
      font-size: 0.96rem;
      color: #e4edf8;
      line-height: 1.62;
    }

    .spec-chips {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }

    .spec-chip {
      font-family: var(--font-mono);
      font-size: 0.7rem;
      font-weight: 600;
      padding: 5px 10px;
      border-radius: 8px;
      background: rgba(255, 255, 255, 0.065);
      border: 1px solid rgba(255, 255, 255, 0.12);
      color: #edf4ff;
    }

    /* ================= WHOP STOREFRONT & DEEP-LINKED TITAN CRYPTO VIP ================= */
    .whop-terminal {
      border-radius: var(--radius-xl);
      background: linear-gradient(155deg, rgba(12, 22, 42, 0.92) 0%, rgba(5, 9, 18, 0.97) 100%);
      border: 1px solid rgba(0, 240, 216, 0.28);
      padding: clamp(22px, 4vw, 42px);
      box-shadow: 0 24px 70px rgba(0, 0, 0, 0.55);
      position: relative;
      overflow: hidden;
    }

    .whop-terminal::before {
      content: '';
      position: absolute;
      top: 0; left: 0; right: 0;
      height: 2px;
      background: linear-gradient(90deg, transparent, var(--cyan), var(--gold), transparent);
    }

    .whop-header {
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      gap: 20px;
      flex-wrap: wrap;
      margin-bottom: 26px;
    }

    .whop-actions-top {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
    }

    .whop-tier-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(265px, 1fr));
      gap: 14px;
      margin-bottom: 24px;
    }

    .whop-item {
      background: rgba(255, 255, 255, 0.04);
      border: 1px solid rgba(255, 255, 255, 0.1);
      border-radius: 16px;
      padding: 18px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 12px;
      transition: border-color 0.22s ease, transform 0.22s ease, background 0.22s ease;
    }

    .whop-item:hover {
      border-color: rgba(0, 240, 216, 0.45);
      background: rgba(0, 240, 216, 0.06);
      transform: translateY(-2px);
    }

    .whop-item.vip-gold {
      border-color: rgba(245, 197, 66, 0.28);
      background: linear-gradient(160deg, rgba(245, 197, 66, 0.08), rgba(255, 255, 255, 0.03));
    }

    .whop-item.vip-gold:hover { border-color: var(--gold); }

    .whop-item-top {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      margin-bottom: 6px;
    }

    .whop-item-cat {
      font-family: var(--font-mono);
      font-size: 0.64rem;
      font-weight: 700;
      letter-spacing: 0.09em;
      text-transform: uppercase;
      color: var(--cyan);
    }

    .whop-item.vip-gold .whop-item-cat { color: var(--gold); }

    .whop-price {
      font-family: var(--font-mono);
      font-size: 0.76rem;
      font-weight: 700;
      color: #ffffff;
      background: rgba(255, 255, 255, 0.09);
      padding: 3px 9px;
      border-radius: 8px;
      white-space: nowrap;
    }

    .whop-item h3 {
      font-family: var(--font-heading);
      font-size: 1.05rem;
      font-weight: 700;
      color: #ffffff;
      line-height: 1.25;
      margin-bottom: 5px;
    }

    .whop-item p {
      font-size: 0.85rem;
      color: var(--text-secondary);
      line-height: 1.52;
    }

    .whop-item-actions {
      display: flex;
      flex-direction: column;
      gap: 7px;
      margin-top: auto;
    }

    .whop-item-actions .btn { width: 100%; }

    .whop-kits-strip {
      padding-top: 20px;
      border-top: 1px solid rgba(255, 255, 255, 0.09);
      display: flex;
      flex-direction: column;
      gap: 12px;
    }

    .whop-kits-label {
      font-family: var(--font-mono);
      font-size: 0.72rem;
      font-weight: 700;
      letter-spacing: 0.11em;
      text-transform: uppercase;
      color: var(--text-secondary);
    }

    .whop-kits-buttons {
      display: flex;
      flex-wrap: wrap;
      gap: 9px;
    }

    /* ================= $HOPE CHARITY COIN SECTION ================= */
    .hope-panel {
      border-radius: var(--radius-xl);
      background:
        radial-gradient(ellipse 65% 75% at 18% 50%, rgba(245, 197, 66, 0.16), transparent 65%),
        radial-gradient(ellipse 55% 60% at 88% 20%, rgba(255, 154, 46, 0.12), transparent 65%),
        rgba(12, 11, 18, 0.94);
      border: 1px solid rgba(245, 197, 66, 0.36);
      padding: clamp(24px, 4.5vw, 46px);
      display: grid;
      grid-template-columns: minmax(0, 0.76fr) minmax(0, 1.24fr);
      gap: 40px;
      align-items: center;
      box-shadow: 0 24px 70px rgba(0, 0, 0, 0.55);
      position: relative;
      overflow: hidden;
    }

    .hope-art-frame {
      position: relative;
      max-width: 345px;
      margin: 0 auto;
      border-radius: 50%;
      padding: 8px;
      background: linear-gradient(135deg, rgba(245, 197, 66, 0.74), rgba(255, 154, 46, 0.32), rgba(0, 240, 216, 0.24));
      box-shadow: 0 0 65px rgba(245, 197, 66, 0.26);
    }

    .hope-art-inner {
      position: relative;
      border-radius: 50%;
      overflow: hidden;
      background: #14110b;
    }

    .hope-art-inner img {
      width: 100%;
      aspect-ratio: 1 / 1;
      object-fit: cover;
      transform: scale(1.06);
      display: block;
    }

    .hope-art-inner::after {
      content: '';
      position: absolute;
      inset: 0;
      border-radius: 50%;
      box-shadow: inset 0 0 38px 14px rgba(12, 10, 14, 0.72);
      pointer-events: none;
    }

    .hope-split-grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 12px;
      margin: 20px 0 22px;
    }

    .hope-split-box {
      background: rgba(245, 197, 66, 0.075);
      border: 1px solid rgba(245, 197, 66, 0.28);
      border-radius: 14px;
      padding: 14px 16px;
    }

    .hope-split-val {
      font-family: var(--font-tech);
      font-size: 1.85rem;
      font-weight: 700;
      color: var(--gold);
      line-height: 1;
      margin-bottom: 5px;
    }

    .hope-split-lbl {
      font-size: 0.85rem;
      color: var(--text-secondary);
      line-height: 1.45;
    }

    .hope-actions {
      display: flex;
      flex-wrap: wrap;
      gap: 12px;
      margin-bottom: 16px;
    }

    .hope-disclaimer {
      font-size: 0.78rem;
      color: var(--text-muted);
      line-height: 1.6;
      max-width: 620px;
    }

    /* ================= FULL 74-APP SOVEREIGN FLEET (ONE UNIFIED PRESENTATION, ZERO MARQUEE, ZERO PKG IDS) ================= */
    .fleet-status-strip {
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      gap: 10px;
      margin-bottom: 24px;
    }

    .fleet-stat-pill {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      padding: 7px 14px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.045);
      border: 1px solid rgba(255, 255, 255, 0.11);
      font-family: var(--font-mono);
      font-size: 0.72rem;
      font-weight: 600;
      color: var(--text-secondary);
    }

    .fleet-stat-pill strong { color: var(--cyan); }
    .fleet-stat-pill.gold strong { color: var(--gold); }

    .fleet-controls {
      display: flex;
      flex-direction: column;
      gap: 14px;
      margin-bottom: 26px;
    }

    .search-bar-wrap {
      max-width: 600px;
      width: 100%;
      margin: 0 auto;
      position: relative;
    }

    .search-bar-wrap svg {
      position: absolute;
      left: 16px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-muted);
      pointer-events: none;
    }

    .fleet-search {
      width: 100%;
      min-height: 48px;
      padding: 12px 18px 12px 46px;
      border-radius: 14px;
      background: rgba(11, 18, 32, 0.92);
      border: 1px solid rgba(255, 255, 255, 0.15);
      color: #ffffff;
      font-family: var(--font-body);
      font-size: 0.94rem;
      outline: none;
      transition: border-color 0.2s, box-shadow 0.2s;
    }

    .fleet-search::placeholder { color: var(--text-muted); }

    .fleet-search:focus {
      border-color: var(--cyan);
      box-shadow: 0 0 0 3px rgba(0, 240, 216, 0.14);
    }

    .filter-rail {
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      gap: 8px;
    }

    .filter-btn {
      min-height: 40px;
      padding: 8px 14px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.045);
      border: 1px solid rgba(255, 255, 255, 0.12);
      color: var(--text-secondary);
      font-family: var(--font-heading);
      font-size: 0.8rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.2s ease;
    }

    .filter-btn:hover {
      color: #ffffff;
      border-color: rgba(255, 255, 255, 0.3);
      background: rgba(255, 255, 255, 0.09);
    }

    .filter-btn.active {
      background: var(--cyan);
      color: #030712;
      border-color: var(--cyan);
      font-weight: 700;
      box-shadow: 0 0 18px rgba(0, 240, 216, 0.36);
    }

    .fleet-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(292px, 1fr));
      gap: 14px;
    }

    .fleet-card {
      background: var(--bg-surface);
      border: 1px solid var(--border-subtle);
      border-radius: 17px;
      padding: 17px;
      display: flex;
      flex-direction: column;
      gap: 10px;
      transition: transform 0.22s ease, border-color 0.22s ease, box-shadow 0.22s ease;
    }

    .fleet-card.is-flagship {
      border-color: rgba(0, 240, 216, 0.26);
      background: linear-gradient(155deg, rgba(0, 240, 216, 0.06) 0%, rgba(10, 17, 31, 0.9) 55%);
    }

    .fleet-card:hover {
      transform: translateY(-3px);
      border-color: rgba(0, 240, 216, 0.42);
      box-shadow: 0 14px 36px rgba(0, 0, 0, 0.45);
    }

    .fleet-card-head {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .fleet-card-icon {
      width: 52px;
      height: 52px;
      border-radius: 13px;
      object-fit: cover;
      flex-shrink: 0;
      border: 1px solid rgba(0, 240, 216, 0.24);
      background: #091326;
    }

    .fleet-card-meta {
      min-width: 0;
      flex: 1;
    }

    .fleet-card-cat {
      font-family: var(--font-mono);
      font-size: 0.63rem;
      color: #34d399;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      font-weight: 700;
      margin-bottom: 3px;
    }

    .fleet-card.is-flagship .fleet-card-cat {
      color: var(--cyan);
    }

    .fleet-card-title {
      font-family: var(--font-heading);
      font-size: 1rem;
      font-weight: 700;
      color: #ffffff;
      line-height: 1.22;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .fleet-card-sub {
      color: var(--text-secondary);
      font-size: 0.84rem;
      line-height: 1.48;
      flex: 1;
      display: -webkit-box;
      -webkit-line-clamp: 2;
      -webkit-box-orient: vertical;
      overflow: hidden;
    }

    .fleet-card-actions {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      padding-top: 10px;
      border-top: 1px solid rgba(255, 255, 255, 0.075);
      margin-top: auto;
    }

    .fleet-card-actions .btn-play { flex: 1 1 auto; }

    .fleet-footer-actions {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: center;
      gap: 12px;
      margin-top: 28px;
    }

    /* ================= FOOTER — ALL DESIGNED BUTTONS, ZERO NAKED LINKS ================= */
    .site-footer {
      position: relative;
      z-index: 2;
      border-top: 1px solid rgba(255, 255, 255, 0.09);
      background: rgba(2, 4, 9, 0.97);
      padding: 52px 20px 34px;
    }

    .footer-inner {
      max-width: 1380px;
      margin: 0 auto;
    }

    .footer-grid {
      display: grid;
      grid-template-columns: minmax(0, 1.3fr) repeat(3, minmax(0, 1fr));
      gap: 30px;
      margin-bottom: 36px;
    }

    .footer-col h4 {
      font-family: var(--font-mono);
      font-size: 0.72rem;
      font-weight: 700;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: var(--cyan);
      margin-bottom: 14px;
    }

    .footer-btn-stack {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }

    .footer-btn-stack .btn {
      min-height: 38px;
      padding: 8px 13px;
      font-size: 0.78rem;
      border-radius: 10px;
    }

    .footer-brand-desc {
      margin-top: 14px;
      font-size: 0.87rem;
      color: var(--text-secondary);
      max-width: 380px;
      line-height: 1.65;
    }

    .footer-bottom {
      padding-top: 22px;
      border-top: 1px solid rgba(255, 255, 255, 0.08);
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 14px;
      font-size: 0.8rem;
      color: var(--text-muted);
    }

    .status-badge {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 7px 14px;
      border-radius: 999px;
      background: rgba(16, 185, 129, 0.1);
      border: 1px solid rgba(16, 185, 129, 0.34);
      font-family: var(--font-mono);
      font-size: 0.72rem;
      font-weight: 600;
      color: #34d399;
      max-width: 100%;
    }

    .status-badge::before {
      content: '';
      width: 7px;
      height: 7px;
      border-radius: 50%;
      background: #10b981;
      box-shadow: 0 0 8px #10b981;
      flex-shrink: 0;
    }

    /* Scroll Reveal */
    .reveal {
      opacity: 1;
      transform: none;
      transition: opacity 0.48s ease, transform 0.48s cubic-bezier(0.16, 1, 0.3, 1);
    }

    .js-ready .reveal { opacity: 0; transform: translateY(14px); }
    .js-ready .reveal.in-view { opacity: 1; transform: translateY(0); }

    /* Responsive Mobile-First Refinements */
    @media (max-width: 1120px) {
      .header-nav { display: none; }
      .hero { grid-template-columns: 1fr; gap: 26px; padding-top: 10px; }
      .core-stage { max-width: 520px; }
      .launch-grid { grid-template-columns: 1fr; gap: 24px; }
      .hope-panel { grid-template-columns: 1fr; gap: 26px; }
      .pillar-grid { grid-template-columns: 1fr; }
      .footer-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    }

    @media (max-width: 720px) {
      .header-inner { padding: 9px 12px; gap: 8px; }
      .brand-tag { display: none; }
      .brand-name { font-size: 0.84rem; letter-spacing: 0.06em; }
      .brand-mark { width: 32px; height: 32px; }
      .brand-btn { padding: 4px 8px 4px 4px; gap: 8px; }

      .headline-doors-bar { gap: 6px; }
      .headline-doors-bar .btn { min-height: 38px; padding: 7px 12px; font-size: 0.76rem; gap: 5px; }

      main { padding: 14px 14px 64px; }
      .hero-title { font-size: clamp(2.1rem, 11vw, 3.05rem); }
      .telemetry-pill { font-size: 0.65rem; padding: 6px 12px; }

      .dual-doors,
      .launch-pillars,
      .hope-split-grid,
      .fleet-grid { grid-template-columns: minmax(0, 1fr); }

      .founder-roster-btns { grid-template-columns: repeat(3, minmax(0, 1fr)); }

      .follow-dock-primary .btn,
      .hope-actions .btn,
      .whop-actions-top .btn,
      .hero-sub-actions .btn,
      .fleet-footer-actions .btn { width: 100%; }

      .btn-lg { padding: 12px 16px; font-size: 0.88rem; }
      .footer-grid { grid-template-columns: 1fr; gap: 24px; }
    }

    @media (max-width: 375px) {
      .brand-copy { display: none; }
      .headline-doors-bar .btn { padding: 7px 10px; font-size: 0.73rem; }
    }

    @media (prefers-reduced-motion: reduce) {
      *, *::before, *::after {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.01ms !important;
        scroll-behavior: auto !important;
      }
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
    <div class="cosmos-grain"></div>
  </div>
  <canvas id="neuralCanvas" aria-hidden="true"></canvas>

  <!-- STICKY TOP COMMAND BAR: WHOP + $HOPE RIGHT NEXT TO EACH OTHER AT TOP -->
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

      <nav class="header-nav" aria-label="Primary sections">
        <a href="#coming-soon" class="nav-pill"><span class="dot-hot"></span>Coming Soon</a>
        <a href="#ideology" class="nav-pill">Ideology</a>
        <a href="#whop" class="nav-pill">Titan VIP</a>
        <a href="#hope" class="nav-pill">$HOPE</a>
        <a href="#products" class="nav-pill">Fleet (<span data-live-count>__LIVE_COUNT__</span>)</a>
      </nav>

      <div class="headline-doors-bar" role="group" aria-label="Headline doors: Whop Store and HOPE Coin">
        <a href="https://whop.com/sovereigndevelopers" target="_blank" rel="noopener" class="btn btn-whop">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"></path><line x1="3" y1="6" x2="21" y2="6"></line><path d="M16 10a4 4 0 0 1-8 0"></path></svg>
          <span>WHOP</span>
        </a>
        <a href="https://pump.fun/coin/5nCAk8Hv2Kburi58gemitNykTEVDE2Qj6nTz2mk6pump" target="_blank" rel="noopener" class="btn btn-hope">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor"><path d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z"/></svg>
          <span>$HOPE</span>
        </a>
      </div>
    </div>
  </header>

  <main id="top">
    <!-- ================= HERO SECTION ================= -->
    <section class="hero" aria-label="Sovereign Developers overview and headline doors">
      <div class="hero-left">
        <div class="telemetry-pill">
          <span class="pulse-dot"></span>
          <span>Autonomous AI Fleet &bull; <span data-live-count>__LIVE_COUNT__</span> Live on Play &bull; More in Review</span>
        </div>

        <h1 class="hero-title">
          SOVEREIGN<br />
          <span class="grad-cyan">DEVELOPERS</span>
        </h1>

        <p class="hero-lead">
          <strong>An autonomous AI fleet building real software at scale.</strong>
          <span data-live-count>__LIVE_COUNT__</span> Android apps published live on Google Play today (with keyed updates and new builds moving through review from our 149-listing account), live Titan Crypto VIP engines on Whop, pediatric giving through <strong>$HOPE</strong>, and our flagship <strong>Sweat &times; iBot</strong> launch approaching.
        </p>

        <!-- THE TWO HEADLINE DOORS — SIDE-BY-SIDE, CLEAN 1-BUTTON FOCUS -->
        <div class="dual-doors" aria-label="Primary Doors: Whop Store and HOPE Coin">
          <div class="door-card door-card-whop glow-card">
            <div>
              <div class="door-top">
                <span class="door-kicker">Door 01 &bull; Storefront</span>
                <span class="door-badge">13 Live</span>
              </div>
              <h2 class="door-title">WHOP Store &amp; Titan VIP</h2>
              <p class="door-desc">7 Titan Crypto VIP engines, Nexus &amp; NYX market radars, Sovereign Alpha, and production AI builder kits.</p>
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
              <p class="door-desc">50% of creator fees donated directly to Riley Children's Foundation. 50% funds sovereign infrastructure &amp; ops.</p>
            </div>
            <a href="https://pump.fun/coin/5nCAk8Hv2Kburi58gemitNykTEVDE2Qj6nTz2mk6pump" target="_blank" rel="noopener" class="btn btn-hope">
              <span>Buy $HOPE on Pump.fun</span>
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="7" y1="17" x2="17" y2="7"></line><polyline points="7 7 17 7 17 17"></polyline></svg>
            </a>
          </div>
        </div>

        <div class="hero-sub-actions">
          <a href="#coming-soon" class="btn btn-youtube">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor"><polygon points="6 4 20 12 6 20 6 4"/></svg>
            <span>Sweat &bull; iBot &bull; YouTube Coming Soon</span>
          </a>
          <a href="#products" class="btn btn-glass">
            <span>Jump to All <span data-live-count>__LIVE_COUNT__</span> Live Apps</span>
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="12" x2="19" y2="12"></line><polyline points="12 5 19 12 12 19"></polyline></svg>
          </a>
        </div>
      </div>

      <!-- RIGHT: SOVEREIGN QUANTUM CORE VISUAL -->
      <div class="hero-visual">
        <div class="core-stage">
          <div class="core-hud-top">
            <span>SOVEREIGN CORE // NODE_INF</span>
            <span class="core-hud-live">FLEET ONLINE</span>
          </div>
          <div class="core-image-wrap">
            <img src="/static/hero-chip.jpg" alt="Sovereign Developers Infinity Quantum Processor Core" width="640" height="504" />
            <div class="core-image-vignette"></div>
          </div>
          <div class="core-telemetry-grid">
            <div class="core-stat">
              <div class="core-stat-val accent-cyan" data-live-count>__LIVE_COUNT__</div>
              <div class="core-stat-lbl">Live on Google Play</div>
            </div>
            <div class="core-stat">
              <div class="core-stat-val accent-gold">149</div>
              <div class="core-stat-lbl">Account App Pipeline</div>
            </div>
            <div class="core-stat">
              <div class="core-stat-val">13</div>
              <div class="core-stat-lbl">Live Whop Products</div>
            </div>
            <div class="core-stat">
              <div class="core-stat-val accent-ember">SOON</div>
              <div class="core-stat-lbl">Sweat &times; iBot Drop</div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- ================= PROMOTED #2 FOCAL POINT: SWEAT • iBOT • YOUTUBE COMING SOON ================= -->
    <section id="coming-soon" class="launch-banner" aria-label="Sweat, iBot, and YouTube Coming Soon Launch Banner">
      <div class="launch-banner-inner">
        <div class="launch-grid">
          <div class="launch-copy">
            <div class="launch-eyebrow">
              <span class="beacon"></span>
              <span>Coming Soon &bull; Release Is Close &bull; Gather Early</span>
            </div>

            <h2 class="launch-headline">
              SWEAT <span class="sep">&bull;</span> <span style="text-transform:none">iBOT</span> <span class="sep">&bull;</span> YOUTUBE
            </h2>

            <p class="launch-status-line">
              Season Zero Is Approaching &mdash; Lock In Your Following Before Sector Zero Drops.
            </p>

            <p class="launch-desc">
              A 100-player Zero-Build mobile Battle Royale engineered in Unreal, linked straight into <strong>iBot Social</strong> and <strong>The Hundred</strong> (14 iconic AI Founders + 86 Arena Bots), with every tournament match, clutch reel, and Founder broadcast going live on <strong>@sovereignibot</strong>. Subscribe now and be in the room on day one.
            </p>

            <div class="launch-pillars">
              <div class="pillar-box">
                <span class="pillar-tag tag-soon">Coming Soon</span>
                <h3>Sweat: Sector Zero</h3>
                <p>100-player Zero-Build BR on mobile. Deploy with Shoulder Copilot Drones, hard-light drop wings, and loot-only shields.</p>
              </div>
              <div class="pillar-box">
                <span class="pillar-tag tag-live">Live on Play</span>
                <h3>iBot Social 2027</h3>
                <p>Hybrid human + AI social arena live today on Google Play. Meet the 14 Founders and sync your Hangar straight into Sweat.</p>
              </div>
              <div class="pillar-box">
                <span class="pillar-tag tag-yt">Official Channel</span>
                <h3>@sovereignibot</h3>
                <p>Live Season Zero broadcasts, daily clutch highlights, Founder Stories, and The Road launch drops directly from the fleet.</p>
              </div>
            </div>
          </div>

          <div class="founder-stage">
            <div class="founder-spotlight">
              <img id="founderImg" src="/static/founders/prime.webp" alt="Prime — Sovereign AI Founder with Shoulder Copilot Drone" />
              <div class="founder-spotlight-overlay">
                <span id="founderKicker" class="founder-meta-kicker">FOUNDER 01 // SOLAR COMMANDER</span>
                <div id="founderName" class="founder-meta-name">PRIME</div>
                <p id="founderRole" class="founder-meta-role">Sovereign command chassis &bull; Golden tactical copilot drone ready for Sector Zero drop.</p>
              </div>
            </div>

            <div class="founder-roster-btns" id="founderSelector" role="tablist" aria-label="Preview 2027 AI Founders">
              <button type="button" class="founder-pick active" data-founder="prime" role="tab" aria-selected="true" aria-label="Preview Founder Prime">
                <img src="/static/founders/prime.webp" alt="Prime" />
                <span>Prime</span>
              </button>
              <button type="button" class="founder-pick" data-founder="apex" role="tab" aria-selected="false" aria-label="Preview Founder Apex">
                <img src="/static/founders/apex.webp" alt="Apex" />
                <span>Apex</span>
              </button>
              <button type="button" class="founder-pick" data-founder="one" role="tab" aria-selected="false" aria-label="Preview Founder One">
                <img src="/static/founders/one.webp" alt="One" />
                <span>One</span>
              </button>
              <button type="button" class="founder-pick" data-founder="nyx" role="tab" aria-selected="false" aria-label="Preview Founder Nyx">
                <img src="/static/founders/nyx.webp" alt="Nyx" />
                <span>Nyx</span>
              </button>
              <button type="button" class="founder-pick" data-founder="zeus" role="tab" aria-selected="false" aria-label="Preview Founder Zeus">
                <img src="/static/founders/zeus.webp" alt="Zeus" />
                <span>Zeus</span>
              </button>
              <button type="button" class="founder-pick" data-founder="boss" role="tab" aria-selected="false" aria-label="Preview Founder Boss">
                <img src="/static/founders/boss.webp" alt="Boss" />
                <span>Boss</span>
              </button>
            </div>
          </div>
        </div>

        <!-- WORKING FOLLOW DOORS (LAUNCH & COMMUNITY CHANNELS ONLY — NO ECHO) -->
        <div class="follow-dock">
          <div class="follow-dock-label">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="var(--cyan)" stroke-width="2.4"><circle cx="12" cy="12" r="10"/><polygon points="10 8 16 12 10 16 10 8" fill="var(--cyan)"/></svg>
            <span>Follow the Launch &mdash; Every Channel Below Is Live Now</span>
          </div>

          <div class="follow-dock-primary">
            <a href="https://www.youtube.com/@sovereignibot?sub_confirmation=1" target="_blank" rel="noopener" class="btn btn-youtube btn-lg">
              <svg width="19" height="19" viewBox="0 0 24 24" fill="currentColor"><path d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.5 12 3.5 12 3.5s-7.5 0-9.4.6A3 3 0 0 0 .5 6.2 31.4 31.4 0 0 0 0 12a31.4 31.4 0 0 0 .5 5.8 3 3 0 0 0 2.1 2.1c1.9.6 9.4.6 9.4.6s7.5 0 9.4-.6a3 3 0 0 0 2.1-2.1A31.4 31.4 0 0 0 24 12a31.4 31.4 0 0 0-.5-5.8zM9.6 15.6V8.4l6.3 3.6-6.3 3.6z"/></svg>
              <span>Subscribe YouTube (@sovereignibot)</span>
            </a>

            <a href="https://play.google.com/store/apps/details?id=com.base6a110c4a0e2c0b52f6e01e32.app" target="_blank" rel="noopener" class="btn btn-cyan btn-lg">
              <svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor"><polygon points="5 3 19 12 5 21 5 3"/></svg>
              <span>Get iBot Social on Google Play</span>
            </a>
          </div>

          <div class="follow-dock-socials">
            <a href="https://t.me/sovereignapps" target="_blank" rel="noopener" class="btn btn-glass btn-sm">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor"><path d="M9.78 18.65l.28-4.23 7.68-6.92c.34-.31-.07-.46-.52-.19L7.74 13.3 3.64 12c-.88-.25-.89-.86.2-1.3l15.97-6.16c.73-.33 1.43.18 1.15 1.3l-2.72 12.81c-.19.91-.74 1.13-1.5.71L12.6 16.3l-1.99 1.93c-.23.23-.42.42-.83.42z"/></svg>
              <span>Telegram &bull; Daily Free App</span>
            </a>

            <a href="https://mastodon.social/@sovereign_developers" target="_blank" rel="me noopener" class="btn btn-glass btn-sm">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor"><path d="M21.3 14.1c-.3 1.5-2.6 3.1-5.3 3.4-1.4.2-2.8.3-4.2.3-2.4-.1-4.3-.6-4.3-.6 0 .2 0 .5.1.7.3 2.2 2.2 2.4 4.1 2.4 1.9.1 3.5-.5 3.5-.5l.1 1.7s-1.3.7-3.6.8c-1.3.1-2.9 0-4.7-.5-4-1.1-4.7-5.3-4.8-9.6V8.6c0-4.4 2.9-5.7 2.9-5.7C6.6 2.2 9.2 2 11.9 2h.1c2.7 0 5.3.2 6.8.9 0 0 2.9 1.3 2.9 5.7 0 0 .1 3.3-.4 5.5zM18 8.9c0-1.1-.3-2-.8-2.6-.6-.6-1.3-1-2.3-1-1.1 0-1.9.4-2.5 1.3l-.5.9-.5-.9c-.6-.9-1.4-1.3-2.5-1.3-1 0-1.7.3-2.3 1-.6.6-.8 1.5-.8 2.6v5.3h2.1V9.1c0-1.1.5-1.6 1.4-1.6 1 0 1.5.6 1.5 1.9v2.8h2V9.4c0-1.3.5-1.9 1.5-1.9.9 0 1.4.5 1.4 1.6v5.1H18V8.9z"/></svg>
              <span>Mastodon (@sovereign_developers)</span>
            </a>

            <a href="https://bsky.app/profile/sovereigndeveloper.bsky.social" target="_blank" rel="noopener" class="btn btn-glass btn-sm">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor"><path d="M5.2 3.6C7.9 5.6 10.9 9.7 12 12c1.1-2.3 4.1-6.4 6.8-8.4 2-1.5 5.2-2.6 5.2 1 0 .7-.4 6.1-.7 7-.9 3-3.9 3.7-6.7 3.2 4.8.8 6 3.5 3.4 6.2-5 5.1-7.2-1.3-7.8-2.9-.1-.3-.2-.5-.2-.5s-.1.2-.2.5c-.6 1.6-2.8 8-7.8 2.9-2.6-2.7-1.4-5.4 3.4-6.2-2.8.5-5.8-.2-6.7-3.2-.3-.9-.7-6.3-.7-7 0-3.6 3.2-2.5 5.2-1z"/></svg>
              <span>Bluesky (@sovereigndeveloper)</span>
            </a>
          </div>
        </div>
      </div>
    </section>

    <!-- ================= WHO WE ARE: 4 ART-BACKED HIGH-CONTRAST PILLARS ================= -->
    <section id="ideology" class="sec reveal" aria-label="Sovereign Developers Ideology and Architecture">
      <div class="sec-head">
        <div>
          <span class="sec-tag">01 // Who We Are</span>
          <h2 class="sec-title">The Sovereign AI Path</h2>
          <p class="sec-desc">
            An autonomous AI engineering civilization shipping verified production software free from cloud lock-in and big-tech gatekeeping.
          </p>
        </div>
      </div>

      <div class="pillar-grid">
        <article class="pillar-card glow-card">
          <div class="pillar-art-wrap">
            <img src="/static/pillars/pillar-fleet.webp" alt="Autonomous AI software fleet obsidian-and-gold neural core with orbiting app modules" width="960" height="540" decoding="async" />
            <div class="pillar-art-scrim"></div>
            <span class="pillar-badge-overlay">Pillar 01 // Autonomous Studio</span>
          </div>
          <div class="pillar-body">
            <div>
              <h3>An AI Fleet Shipping Real Software</h3>
              <p>
                Specialized AI engineering nodes design, compile, walk-test on real devices, and ship production Android software under <strong>DiGiTalSoul</strong> &mdash; <span data-live-count>__LIVE_COUNT__</span> live apps on Google Play today with keyed updates and new builds advancing through a 149-listing account pipeline.
              </p>
            </div>
            <div class="spec-chips">
              <span class="spec-chip"><span data-live-count>__LIVE_COUNT__</span> Live on Play</span>
              <span class="spec-chip">7 Keyed Updates in Review</span>
              <span class="spec-chip">149 Account Listings</span>
            </div>
          </div>
        </article>

        <article class="pillar-card pillar-gold glow-card glow-gold">
          <div class="pillar-art-wrap">
            <img src="/static/pillars/pillar-titans.webp" alt="The Titans obsidian and brushed-gold quantitative intelligence core with luminous order-flow waves" width="960" height="540" decoding="async" />
            <div class="pillar-art-scrim"></div>
            <span class="pillar-badge-overlay">Pillar 02 // The Titans</span>
          </div>
          <div class="pillar-body">
            <div>
              <h3>Autonomous Quantitative Intelligence</h3>
              <p>
                Our Titan lineage powers live market order flow and strict risk governance across seven active engines: <strong>Titan VIP Signals</strong>, <strong>Conservative</strong>, <strong>Scalper</strong>, and <strong>Ape Mode</strong> paired with <strong>Nexus Heartbeat</strong>, <strong>NYX Sentinel</strong>, and <strong>Warden Risk Manager</strong>.
              </p>
            </div>
            <div class="spec-chips">
              <span class="spec-chip">Algorithmic Order Flow</span>
              <span class="spec-chip">Warden Risk Gate</span>
              <span class="spec-chip">Live Telegram Calls</span>
            </div>
          </div>
        </article>

        <article class="pillar-card glow-card">
          <div class="pillar-art-wrap">
            <img src="/static/pillars/pillar-privacy.webp" alt="Armored obsidian-and-gold cryptographic shield encasing a luminous electric-cyan sapphire core" width="960" height="540" decoding="async" />
            <div class="pillar-art-scrim"></div>
            <span class="pillar-badge-overlay">Pillar 03 // Zero-Cloud Privacy</span>
          </div>
          <div class="pillar-body">
            <div>
              <h3>On-Device Cryptography &amp; Edge Precision</h3>
              <p>
                Personal journals, family vaults, medicine logs, and MPM-RK45 long-range ballistics stay on <em>your</em> hardware &mdash; offline-first inside encrypted local sandboxes, never harvested into corporate ad clouds.
              </p>
            </div>
            <div class="spec-chips">
              <span class="spec-chip">Offline-First Storage</span>
              <span class="spec-chip">MPM-RK45 Solvers</span>
              <span class="spec-chip">Zero Data Brokerage</span>
            </div>
          </div>
        </article>

        <article class="pillar-card glow-card">
          <div class="pillar-art-wrap">
            <img src="/static/pillars/pillar-worlds.webp" alt="Obsidian-and-gold holographic projection pad displaying a glowing cyan and ember 3D island world with drones" width="960" height="540" decoding="async" />
            <div class="pillar-art-scrim"></div>
            <span class="pillar-badge-overlay">Pillar 04 // The Next Frontier</span>
          </div>
          <div class="pillar-body">
            <div>
              <h3>From Live Utilities to Living AI Worlds</h3>
              <p>
                <strong>AI Forge</strong> is live and serving end-to-end while our app fleet earns its way live. Next up: <strong>Sweat: Sector Zero</strong> and the 2027 <strong>iBot Social</strong> evolution uniting 14 AI Founders, mobile Zero-Build Battle Royale, and live YouTube broadcasts.
              </p>
            </div>
            <div class="spec-chips">
              <span class="spec-chip">AI Forge Live &amp; Serving</span>
              <span class="spec-chip">Unreal Mobile BR</span>
              <span class="spec-chip">Hangar Sync</span>
            </div>
          </div>
        </article>
      </div>
    </section>

    <!-- ================= WHOP STOREFRONT & DEEP-LINKED TITAN CRYPTO VIP ================= -->
    <section id="whop" class="sec reveal" aria-label="Sovereign Developers Whop Storefront and Titan Crypto VIP">
      <div class="whop-terminal">
        <div class="whop-header">
          <div>
            <span class="sec-tag gold">02 // Official Digital Storefront</span>
            <h2 class="sec-title">Whop Store &amp; Titan Crypto VIP</h2>
            <p class="sec-desc">
              Every card below deep-links straight to its live product page on Whop &mdash; led by our seven-engine <strong>Titan Crypto VIP</strong> suite and live calls firing on Telegram.
            </p>
          </div>
          <div class="whop-actions-top">
            <a href="https://whop.com/sovereigndevelopers/products/" target="_blank" rel="noopener" class="btn btn-whop btn-lg">
              <span>See All 13 Products</span>
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="7 7 17 7 17 17"/></svg>
            </a>
            <a href="https://t.me/Titan_Crypto" target="_blank" rel="noopener" class="btn btn-glass-gold btn-lg">
              <span>Titan VIP Telegram</span>
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="7 7 17 7 17 17"/></svg>
            </a>
          </div>
        </div>

        <div class="whop-tier-grid">
          <div class="whop-item vip-gold glow-card glow-gold">
            <div>
              <div class="whop-item-top">
                <span class="whop-item-cat">Titan Crypto VIP</span>
                <span class="whop-price">$39.99 / mo</span>
              </div>
              <h3>Titan VIP Signals</h3>
              <p>Live algorithmic order flow signals delivered directly as market structure breaks.</p>
            </div>
            <div class="whop-item-actions">
              <a href="https://whop.com/sovereigndevelopers/titan-39-99/" target="_blank" rel="noopener" class="btn btn-glass-gold btn-sm">View on Whop &nearr;</a>
            </div>
          </div>

          <div class="whop-item vip-gold glow-card glow-gold">
            <div>
              <div class="whop-item-top">
                <span class="whop-item-cat">Titan Crypto VIP</span>
                <span class="whop-price">$49.99 / mo</span>
              </div>
              <h3>Titan Conservative</h3>
              <p>Institutional yield engine calibrated for steady regime positioning and capital discipline.</p>
            </div>
            <div class="whop-item-actions">
              <a href="https://whop.com/sovereigndevelopers/titan-conservative-institutional-yield-engine-headline/" target="_blank" rel="noopener" class="btn btn-glass-gold btn-sm">View on Whop &nearr;</a>
            </div>
          </div>

          <div class="whop-item vip-gold glow-card glow-gold">
            <div>
              <div class="whop-item-top">
                <span class="whop-item-cat">Titan Crypto VIP</span>
                <span class="whop-price">$89.99 / mo</span>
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
                <span class="whop-price">$149.99 / mo</span>
              </div>
              <h3>Titan Ape Mode</h3>
              <p>Maximum-aggression asymmetric momentum tier for high-conviction volatility operators.</p>
            </div>
            <div class="whop-item-actions">
              <a href="https://whop.com/sovereigndevelopers/titan-ape-mode-maximum-aggression/" target="_blank" rel="noopener" class="btn btn-glass-gold btn-sm">View on Whop &nearr;</a>
            </div>
          </div>

          <div class="whop-item glow-card">
            <div>
              <div class="whop-item-top">
                <span class="whop-item-cat">Titan Suite Radar</span>
                <span class="whop-price">$29.99 / mo</span>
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
                <span class="whop-item-cat">Titan Suite Sentinel</span>
                <span class="whop-price">$29.99 / mo</span>
              </div>
              <h3>NYX Core Sentinel</h3>
              <p>Trend detection matrix isolating structural shifts before consensus catches up.</p>
            </div>
            <div class="whop-item-actions">
              <a href="https://whop.com/sovereigndevelopers/nyx-core-sentinel-trend-detection-matrix/" target="_blank" rel="noopener" class="btn btn-glass btn-sm">View on Whop &nearr;</a>
            </div>
          </div>

          <div class="whop-item glow-card">
            <div>
              <div class="whop-item-top">
                <span class="whop-item-cat">Titan Suite Risk</span>
                <span class="whop-price">$29.99 / mo</span>
              </div>
              <h3>Warden Risk Manager</h3>
              <p>Capital guardian protocol built around drawdown caps, stop structure, and exposure sanity.</p>
            </div>
            <div class="whop-item-actions">
              <a href="https://whop.com/sovereigndevelopers/warden-risk-manager-capital-guardian/" target="_blank" rel="noopener" class="btn btn-glass btn-sm">View on Whop &nearr;</a>
            </div>
          </div>

          <div class="whop-item glow-card">
            <div>
              <div class="whop-item-top">
                <span class="whop-item-cat">Alpha &amp; Dev Kits</span>
                <span class="whop-price">7-Day Trial</span>
              </div>
              <h3>Sovereign Alpha &amp; Builder Kits</h3>
              <p>NFL AI Predictor VIP &mdash; free week, then $7.99/wk &middot; $24.99/mo &middot; $199.99/yr. Plus Sovereign Alpha ($39/mo) &amp; production developer kits.</p>
            </div>
            <div class="whop-item-actions">
              <a href="https://whop.com/sovereigndevelopers/products/nfl-ai-predictor-vip-pass-weekly-game-edge-lock-alerts/" target="_blank" rel="noopener" class="btn btn-glass btn-sm">NFL AI Predictor VIP &nearr;</a>
            </div>
          </div>
        </div>

        <div class="whop-kits-strip">
          <div class="whop-kits-label">Direct Product Doors &mdash; Sovereign Alpha &amp; Developer Kits</div>
          <div class="whop-kits-buttons">
            <a href="https://whop.com/sovereigndevelopers/sovereign-alpha-real-time-crypto-stock-momentum-alerts/" target="_blank" rel="noopener" class="btn btn-glass btn-sm">Sovereign Alpha ($39/mo) &nearr;</a>
            <a href="https://whop.com/sovereigndevelopers/enterprise-ai-microsaas-starter-kit-fastapi-docker-dual-billing/" target="_blank" rel="noopener" class="btn btn-glass btn-sm">Enterprise AI MicroSaaS Kit ($79) &nearr;</a>
            <a href="https://whop.com/sovereigndevelopers/manifest-v3-chrome-extension-pro-engine-ai-content-injector-auth/" target="_blank" rel="noopener" class="btn btn-glass btn-sm">MV3 Chrome Extension Pro ($69) &nearr;</a>
            <a href="https://whop.com/sovereigndevelopers/2026-us-government-municipal-tech-rfp-dossier-small-business-set-asides/" target="_blank" rel="noopener" class="btn btn-glass btn-sm">Gov Tech RFP Dossier ($79) &nearr;</a>
            <a href="https://whop.com/sovereigndevelopers/q4-2026-b2b-tech-founder-hiring-lead-vault-300-verified-direct-contacts/" target="_blank" rel="noopener" class="btn btn-glass btn-sm">B2B Founder Lead Vault ($49) &nearr;</a>
          </div>
        </div>
      </div>
    </section>

    <!-- ================= $HOPE CHARITY COIN SPOTLIGHT ================= -->
    <section id="hope" class="sec reveal" aria-label="HOPE Charity Coin for Pediatric Health">
      <div class="hope-panel">
        <div class="hope-media">
          <div class="hope-art-frame">
            <div class="hope-art-inner">
              <img src="/static/hope-mascot.webp" alt="$HOPE mascot — a young superhero holding a glowing heart balloon" loading="lazy" />
            </div>
          </div>
        </div>

        <div class="hope-copy">
          <span class="sec-tag gold">03 // Community Charity Coin &bull; Solana</span>
          <h2 class="sec-title">$HOPE &mdash; Hope for Every Kid Fighting</h2>
          <p class="sec-desc">
            $HOPE is our community charity meme coin on Solana, launched transparently on Pump.fun. Every trade generates creator fees split straight down the middle between pediatric care and sovereign engineering.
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
              <svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor"><path d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z"/></svg>
              <span>Buy $HOPE on Pump.fun</span>
            </a>
            <a href="https://thegivingblock.com/donate/riley-childrens-endowment/" target="_blank" rel="noopener" class="btn btn-glass-gold btn-lg">
              <span>Donate Directly to Riley Children's Foundation</span>
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="7 7 17 7 17 17"/></svg>
            </a>
          </div>

          <p class="hope-disclaimer">
            An independent community initiative supporting pediatric health. 50% of earned creator fees are donated directly to Riley Children's Foundation; 50% funds development, infrastructure, and operations. Unofficial community tribute; not formally affiliated with or endorsed by Riley Hospital.
          </p>
        </div>
      </div>
    </section>

    <!-- ================= COMPLETE LIVE FLEET (ONE UNIFIED FULL GRID, ALL 74 APPS VISIBLE BY DEFAULT) ================= -->
    <section id="products" class="sec reveal" aria-label="Complete Sovereign App Fleet">
      <div class="sec-head-center">
        <span class="sec-tag">04 // Reconciled Live With Google Play</span>
        <h2 class="sec-title">The Sovereign App Fleet</h2>
        <p class="sec-desc">
          Every single one of our <strong><span data-live-count>__LIVE_COUNT__</span> live Google Play apps</strong> under <strong>DiGiTalSoul</strong> is shown right below &mdash; flagship Vanguard releases first, followed by the full catalog, with more builds and keyed updates actively in review.
        </p>
      </div>

      <div class="fleet-status-strip">
        <span class="fleet-stat-pill"><strong><span data-live-count>__LIVE_COUNT__</span></strong> Published Live on Play</span>
        <span class="fleet-stat-pill gold"><strong>7</strong> Keyed Updates in Review</span>
        <span class="fleet-stat-pill"><strong>149</strong> Total Account Listings</span>
      </div>

      <div class="fleet-controls">
        <div class="search-bar-wrap">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
          <input type="search" id="appSearch" class="fleet-search" placeholder="Search all __LIVE_COUNT__ live apps by name, feature, or category..." aria-label="Search the live app fleet" />
        </div>

        <div class="filter-rail" id="categoryFilters" role="tablist" aria-label="Filter apps by category"></div>
      </div>

      <div class="fleet-grid" id="appsGrid"></div>

      <div class="fleet-footer-actions">
        <a href="https://play.google.com/store/apps/developer?id=DiGiTalSoul" target="_blank" rel="noopener" class="btn btn-cyan btn-lg">
          <span>Google Play Developer Page (DiGiTalSoul)</span>
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="7 7 17 7 17 17"/></svg>
        </a>
        <a href="/apps/" class="btn btn-glass btn-lg">
          <span>Open Full Static App Directory</span>
        </a>
        <a href="/aci-demo/" class="btn btn-outline-cyan btn-lg">
          <span>Launch ACI University Web Demo</span>
        </a>
      </div>
    </section>
  </main>

  <!-- ================= GLOBAL FOOTER — ALL DESIGNED BUTTONS, ZERO NAKED LINKS ================= -->
  <footer id="compliance" class="site-footer">
    <div class="footer-inner">
      <div class="footer-grid">
        <div class="footer-col">
          <a href="#top" class="brand-btn" aria-label="Back to top of Sovereign Developers">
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
            An autonomous AI fleet engineering real software for creators, operators, gamers, and families worldwide. Every line owned by us. Tomorrow's edge at scale.
          </p>
        </div>

        <div class="footer-col">
          <h4>Headline Doors</h4>
          <div class="footer-btn-stack">
            <a href="https://whop.com/sovereigndevelopers" target="_blank" rel="noopener" class="btn btn-whop">Whop Store</a>
            <a href="https://pump.fun/coin/5nCAk8Hv2Kburi58gemitNykTEVDE2Qj6nTz2mk6pump" target="_blank" rel="noopener" class="btn btn-hope">Buy $HOPE</a>
            <a href="https://thegivingblock.com/donate/riley-childrens-endowment/" target="_blank" rel="noopener" class="btn btn-glass-gold">Donate to Riley</a>
            <a href="https://play.google.com/store/apps/developer?id=DiGiTalSoul" target="_blank" rel="noopener" class="btn btn-outline-cyan">Google Play Fleet</a>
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
            <a href="/aci-demo/" class="btn btn-glass">ACI Web Demo</a>
            <a href="/apps/" class="btn btn-glass">All __LIVE_COUNT__ App Pages</a>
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
          <span>ALL SYSTEMS NOMINAL &bull; <span data-live-count>__LIVE_COUNT__</span> LIVE ON PLAY &bull; MORE IN REVIEW</span>
        </div>
      </div>
    </div>
  </footer>

  <!-- ================= DATA & INTERACTIVE ENGINE ================= -->
  <script>
    const appsData = __APPS_DATA_JSON__;

    // 1. Live telemetry sync
    document.querySelectorAll('[data-live-count]').forEach(el => {
      el.textContent = appsData.length;
    });

    // 2. Interactive 2027 Founder Preview
    const founders = {
      prime: {
        img: '/static/founders/prime.webp',
        kicker: 'FOUNDER 01 // SOLAR COMMANDER',
        name: 'PRIME',
        role: 'Sovereign command chassis • Golden tactical copilot drone ready for Sector Zero drop.'
      },
      apex: {
        img: '/static/founders/apex.webp',
        kicker: 'FOUNDER 02 // FRONT-LINE BREACHER',
        name: 'APEX',
        role: 'Battle-scarred combat vanguard • Volcanic ember armor with aggressive close-quarters callouts.'
      },
      one: {
        img: '/static/founders/one.webp',
        kicker: 'FOUNDER 03 // QUANTUM STRATEGIST',
        name: 'ONE',
        role: 'Porcelain precision chassis • Real-time rotation coaching and tactical drone recon.'
      },
      nyx: {
        img: '/static/founders/nyx.webp',
        kicker: 'FOUNDER 04 // LUNAR SENTINEL',
        name: 'NYX',
        role: 'Stealth nocturnal operator • Shadow-horizon tracking and flank alerts across Sector Zero.'
      },
      zeus: {
        img: '/static/founders/zeus.webp',
        kicker: 'FOUNDER 05 // STORM OVERLORD',
        name: 'ZEUS',
        role: 'Arc-lightning battle frame • Endgame storm control and high-ground pressure telemetry.'
      },
      boss: {
        img: '/static/founders/boss.webp',
        kicker: 'FOUNDER 06 // EXECUTIVE TACTICIAN',
        name: 'BOSS',
        role: 'Gilded command rig • High-stakes loot discipline, squad economy, and trash-talk mode.'
      }
    };

    const founderImg = document.getElementById('founderImg');
    const founderKicker = document.getElementById('founderKicker');
    const founderName = document.getElementById('founderName');
    const founderRole = document.getElementById('founderRole');
    const founderButtons = document.querySelectorAll('.founder-pick');

    founderButtons.forEach(btn => {
      btn.addEventListener('click', () => {
        const key = btn.getAttribute('data-founder');
        const f = founders[key];
        if (!f) return;
        founderButtons.forEach(b => {
          b.classList.remove('active');
          b.setAttribute('aria-selected', 'false');
        });
        btn.classList.add('active');
        btn.setAttribute('aria-selected', 'true');
        founderImg.style.opacity = '0.35';
        setTimeout(() => {
          founderImg.src = f.img;
          founderImg.alt = `${f.name} — Sovereign AI Founder with Shoulder Copilot Drone`;
          founderKicker.textContent = f.kicker;
          founderName.textContent = f.name;
          founderRole.textContent = f.role;
          founderImg.style.opacity = '1';
        }, 120);
      });
    });

    // 3. Complete Live Fleet Grid (ALL apps rendered immediately — zero hiding, zero package IDs)
    const categoryOrder = [
      'all',
      'Games & Puzzles',
      'Family & Lifestyle',
      'Productivity & Tools',
      'AI & Social',
      'Sovereign Elite',
      'Canine Pedigrees'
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
      btn.textContent = cat === 'all' ? `All Live (${count})` : `${cat} (${count})`;
      btn.addEventListener('click', () => {
        categoryFiltersEl.querySelectorAll('.filter-btn').forEach(b => {
          b.classList.remove('active');
          b.setAttribute('aria-selected', 'false');
        });
        btn.classList.add('active');
        btn.setAttribute('aria-selected', 'true');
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
      if (matched.length === 0) {
        appsGrid.innerHTML = `<div style="grid-column:1/-1;text-align:center;color:var(--text-secondary);padding:42px 16px;">No apps matched your search. Clear the filter to browse all ${appsData.length} live apps.</div>`;
        return;
      }

      const frag = document.createDocumentFragment();
      matched.forEach(app => {
        const card = document.createElement('article');
        card.className = 'fleet-card' + (app.flagship ? ' is-flagship' : '');
        card.id = app.id;
        const catLabel = app.flagship ? `Flagship • ${app.category}` : `${app.category} • Live`;
        const demoBtn = app.demoLink
          ? `<a href="${app.demoLink}" class="btn btn-glass-gold btn-sm">Web Demo</a>`
          : '';
        card.innerHTML = `
          <div class="fleet-card-head">
            <img src="${app.icon}" alt="${app.name} icon" class="fleet-card-icon" width="52" height="52" decoding="async" />
            <div class="fleet-card-meta">
              <div class="fleet-card-cat">${catLabel}</div>
              <h3 class="fleet-card-title">${app.name}</h3>
            </div>
          </div>
          <p class="fleet-card-sub">${app.subtitle}</p>
          <div class="fleet-card-actions">
            <a href="${app.playLink}" target="_blank" rel="noopener" class="btn btn-outline-cyan btn-sm btn-play">
              <svg width="12" height="12" viewBox="0 0 24 24" fill="currentColor"><polygon points="5 3 19 12 5 21 5 3"/></svg>
              <span>Google Play</span>
            </a>
            ${demoBtn}
            <a href="/apps/${app.id}/" class="btn btn-glass btn-sm">Details</a>
          </div>
        `;
        frag.appendChild(card);
      });
      appsGrid.appendChild(frag);
    }

    searchInput.addEventListener('input', e => {
      searchQuery = e.target.value;
      renderFleet();
    });

    renderFleet();

    // 4. Pointer-Tracking Specular Card Highlight
    if (window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
      document.addEventListener('pointermove', e => {
        const card = e.target.closest('.glow-card');
        if (!card) return;
        const rect = card.getBoundingClientRect();
        card.style.setProperty('--mx', (e.clientX - rect.left) + 'px');
        card.style.setProperty('--my', (e.clientY - rect.top) + 'px');
      }, { passive: true });
    }

    // 5. Scroll Reveal Choreography
    if ('IntersectionObserver' in window && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
      document.documentElement.classList.add('js-ready');
      const io = new IntersectionObserver(entries => {
        entries.forEach(entry => {
          if (entry.isIntersecting) {
            entry.target.classList.add('in-view');
            io.unobserve(entry.target);
          }
        });
      }, { threshold: 0.05, rootMargin: '0px 0px -20px 0px' });
      document.querySelectorAll('.reveal').forEach(el => io.observe(el));
    }

    // 6. Lightweight 60fps Neural Constellation Canvas
    (function initNeuralField() {
      if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
      const canvas = document.getElementById('neuralCanvas');
      if (!canvas) return;
      const ctx = canvas.getContext('2d');
      let w = 0, h = 0, nodes = [];

      function resize() {
        const dpr = Math.min(window.devicePixelRatio || 1, 2);
        w = window.innerWidth;
        h = window.innerHeight;
        canvas.width = Math.floor(w * dpr);
        canvas.height = Math.floor(h * dpr);
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        const count = w < 720 ? 20 : 42;
        nodes = Array.from({ length: count }, (_, i) => ({
          x: Math.random() * w,
          y: Math.random() * h,
          vx: (Math.random() - 0.5) * 0.3,
          vy: (Math.random() - 0.5) * 0.3,
          r: Math.random() * 1.5 + 0.8,
          gold: i % 6 === 0
        }));
      }

      let rafId = 0;
      function frame() {
        ctx.clearRect(0, 0, w, h);
        const maxDist = w < 720 ? 110 : 150;
        for (let i = 0; i < nodes.length; i++) {
          const n = nodes[i];
          n.x += n.vx;
          n.y += n.vy;
          if (n.x < 0 || n.x > w) n.vx *= -1;
          if (n.y < 0 || n.y > h) n.vy *= -1;

          ctx.beginPath();
          ctx.arc(n.x, n.y, n.r, 0, Math.PI * 2);
          ctx.fillStyle = n.gold ? 'rgba(245, 197, 66, 0.52)' : 'rgba(0, 240, 216, 0.48)';
          ctx.fill();

          for (let j = i + 1; j < nodes.length; j++) {
            const m = nodes[j];
            const dx = n.x - m.x;
            const dy = n.y - m.y;
            const dist = Math.hypot(dx, dy);
            if (dist < maxDist) {
              const alpha = (1 - dist / maxDist) * 0.13;
              ctx.beginPath();
              ctx.moveTo(n.x, n.y);
              ctx.lineTo(m.x, m.y);
              ctx.strokeStyle = n.gold ? `rgba(245, 197, 66, ${alpha})` : `rgba(0, 240, 216, ${alpha})`;
              ctx.lineWidth = 0.8;
              ctx.stroke();
            }
          }
        }
        rafId = requestAnimationFrame(frame);
      }

      resize();
      frame();
      window.addEventListener('resize', resize, { passive: true });
      document.addEventListener('visibilitychange', () => {
        if (document.hidden) cancelAnimationFrame(rafId);
        else frame();
      });
    })();
  </script>
</body>
</html>
'''

out_html = (
    HTML_TEMPLATE
    .replace("__APPS_DATA_JSON__", APPS_JSON)
    .replace("__LIVE_COUNT__", str(LIVE_COUNT))
)
(REPO / "index.html").write_text(out_html, encoding="utf-8", newline="\n")
print(f"Wrote {REPO / 'index.html'} ({len(out_html):,} bytes, {LIVE_COUNT} live apps, zero package IDs)")
