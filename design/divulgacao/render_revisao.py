"""Gera os PNG de design/divulgacao/revisao-semanal.html (uma imagem por <section class="art">)."""
from pathlib import Path
from playwright.sync_api import sync_playwright

AQUI = Path(__file__).resolve().parent
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
    pg.goto((AQUI / "revisao-semanal.html").as_uri())
    pg.wait_for_load_state("networkidle")
    pg.evaluate("document.fonts.ready")
    for sid in ("a", "b", "c", "d", "e"):
        pg.locator(f"#{sid}").screenshot(path=str(AQUI / f"revisao-semanal-{sid}.png"))
        print("ok", sid)
    b.close()
