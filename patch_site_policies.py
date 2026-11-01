from pathlib import Path

site_dir = Path(r"C:\Users\micha\Desktop\Michael's Apps\Workspace\sovereigndevelopers-site")

return_btn_nav = """  <nav style="display:flex; align-items:center; justify-content:space-between; padding:14px 24px; background:rgba(7,13,20,0.95); border-bottom:1px solid rgba(255,255,255,0.08); position:sticky; top:0; z-index:9999;">
    <a href="https://sovereigndevelopers.org/" class="nav-logo" style="text-decoration:none;">Sovereign Developers</a>
    <button onclick="returnToApp()" style="background:linear-gradient(135deg, #00e5c0, #00b496); color:#070d14; border:none; font-weight:700; font-size:0.85rem; padding:8px 14px; border-radius:6px; cursor:pointer; display:flex; align-items:center; gap:6px; box-shadow:0 2px 8px rgba(0,229,192,0.3);">&larr; Return to App</button>
  </nav>"""

return_btn_bottom = """
    <div style="margin: 36px 0; text-align: center;">
      <button onclick="returnToApp()" style="background: linear-gradient(135deg, #00e5c0, #00b496); color: #070d14; border: none; font-weight: 700; font-size: 0.95rem; padding: 12px 24px; border-radius: 8px; cursor: pointer; display: inline-flex; align-items: center; gap: 8px; box-shadow: 0 4px 12px rgba(0,229,192,0.35);">&larr; Return to App / Settings Menu</button>
    </div>
"""

return_script = """
<script>
function returnToApp() {
  if (window.history.length > 1) {
    window.history.back();
  } else {
    window.close();
    setTimeout(function() {
      window.location.href = 'intent://#Intent;action=android.intent.action.MAIN;category=android.intent.category.LAUNCHER;end';
    }, 250);
  }
}
</script>
</body>
"""

files_to_update = [
    site_dir / "privacy.html",
    site_dir / "privacy-policy.html",
    site_dir / "privacy" / "index.html",
    site_dir / "data-deletion.html",
    site_dir / "data-deletion" / "index.html",
]

for f in files_to_update:
    if f.exists():
        content = f.read_text(encoding="utf-8")
        
        # Replace nav
        import re
        content = re.sub(r'<nav>.*?</nav>', return_btn_nav, content, flags=re.DOTALL)
        
        # Add bottom button before back-link or footer
        if 'Return to App / Settings Menu' not in content:
            if '<a href="https://sovereigndevelopers.org/" class="back-link">' in content:
                content = content.replace('<a href="https://sovereigndevelopers.org/" class="back-link">', return_btn_bottom + '\n    <a href="https://sovereigndevelopers.org/" class="back-link">')
            elif '</footer>' in content:
                content = content.replace('</footer>', return_btn_bottom + '\n  </footer>')

        # Add script before </body>
        if 'function returnToApp()' not in content:
            content = content.replace('</body>', return_script)
            
        f.write_text(content, encoding="utf-8")
        print(f"Updated: {f.name}")

print("All site policy files patched successfully!")
