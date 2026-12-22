"""Gera resumos-gratis-5pdfs-{a,b,c}.png a partir de resumos-gratis-5pdfs.html (1080 x 1350)
e resumos-gratis-5pdfs-a.pdf, a peça A com os links clicáveis (capas, etiquetas e botão)."""
from pathlib import Path
from playwright.sync_api import sync_playwright

AQUI = Path(__file__).resolve().parent
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
    pg.goto((AQUI / "resumos-gratis-5pdfs.html").as_uri())
    pg.wait_for_load_state("networkidle")
    pg.evaluate("document.fonts.ready")
    for k in "abc":
        pg.locator(f"#{k}").screenshot(path=str(AQUI / f"resumos-gratis-5pdfs-{k}.png"))
    # PDF só da peça A: a própria imagem, com os links por cima (capas, etiquetas e botão).
    # Montar pela impressão do Chromium muda as rotações e o degradê do "IA"; assim fica idêntico ao PNG.
    links = pg.evaluate("""() => {
      const box = document.querySelector('#a').getBoundingClientRect();
      return [...document.querySelectorAll('#a a[href]')].map(a => {
        const r = a.getBoundingClientRect();
        return {href: a.href, z: Number(getComputedStyle(a).zIndex) || 0,
                r: [r.left - box.left, r.top - box.top, r.right - box.left, r.bottom - box.top]};
      });
    }""")
    b.close()
import pymupdf  # noqa: E402

K = 0.75  # 1 px = 0,75 pt: a página fica com 810 x 1012,5 pt
doc = pymupdf.open()
page = doc.new_page(width=1080 * K, height=1350 * K)
page.insert_image(page.rect, filename=str(AQUI / "resumos-gratis-5pdfs-a.png"))
for l in sorted(links, key=lambda l: l["z"]):  # o de cima por último: é o que o leitor de PDF abre na sobreposição
    page.insert_link({"kind": pymupdf.LINK_URI, "from": pymupdf.Rect([v * K for v in l["r"]]), "uri": l["href"]})
doc.set_metadata({"title": "MentorIA · 5 PDFs grátis de revisão semanal"})
doc.save(str(AQUI / "resumos-gratis-5pdfs-a.pdf"), deflate=True)
print("ok", len(links), "links")
