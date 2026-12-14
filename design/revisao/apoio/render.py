from pathlib import Path
from playwright.sync_api import sync_playwright
here=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":595,"height":842},device_scale_factor=2)
    pg.goto((here/"opcoes.html").as_uri()); pg.wait_for_timeout(600)
    for k in "abcde":
        el=pg.locator(f"#{k}"); el.screenshot(path=str(here/f"opcao-{k}.png"))
        h=pg.evaluate(f"document.querySelector('#{k} .box').getBoundingClientRect().height"); print(k,round(h))
    b.close()
