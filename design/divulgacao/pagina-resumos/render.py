"""Miniaturas dos 5 modelos (thumbs/modelo-N.png) para o index.html."""
from pathlib import Path
from playwright.sync_api import sync_playwright
AQUI = Path(__file__).resolve().parent
(AQUI / "thumbs").mkdir(exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    for f in sorted(AQUI.glob("modelo-*.html")):
        for w, suf in ((1280, ""), (390, "-celular")):
            pg = b.new_page(viewport={"width": w, "height": 900})
            pg.goto(f.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready")
            pg.add_style_tag(content=".modelo-tag{display:none}")
            pg.screenshot(path=str(AQUI / "thumbs" / f"{f.stem}{suf}.png"), full_page=True)
            pg.close()
        print("ok", f.name)
    b.close()
