"""Gera design/divulgacao/revisao-semanal-cfopm-a.png a partir de revisao-semanal-cfopm.html."""
from pathlib import Path
from playwright.sync_api import sync_playwright

AQUI = Path(__file__).resolve().parent
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
    pg.goto((AQUI / "revisao-semanal-cfopm.html").as_uri())
    pg.wait_for_load_state("networkidle")
    pg.evaluate("document.fonts.ready")
    pg.locator("#a").screenshot(path=str(AQUI / "revisao-semanal-cfopm-a.png"))
    b.close()
print("ok")
