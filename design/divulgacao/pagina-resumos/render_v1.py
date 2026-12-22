"""Quadros das 3 variações do modelo 1 (thumbs/1x-<topo|rolado>[-celular].png): abre, rola até os cartões e fotografa a tela."""
from pathlib import Path
from playwright.sync_api import sync_playwright

AQUI = Path(__file__).resolve().parent
(AQUI / "thumbs").mkdir(exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    for f in sorted(AQUI.glob("modelo-1?-*.html")):
        k = f.stem.split("-")[1]  # 1a, 1b, 1c
        for w, h, suf, rolar in ((1280, 800, "", 520), (390, 844, "-celular", 640)):
            pg = b.new_page(viewport={"width": w, "height": h})
            pg.goto(f.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready")
            pg.add_style_tag(content=".modelo-tag{display:none}")
            pg.wait_for_timeout(400)
            pg.screenshot(path=str(AQUI / "thumbs" / f"{k}-topo{suf}.png"))
            pg.mouse.wheel(0, rolar); pg.wait_for_timeout(1800)
            pg.screenshot(path=str(AQUI / "thumbs" / f"{k}-rolado{suf}.png"))
            pg.close()
        print("ok", f.name)
    b.close()
