"""PDF de revisão semanal (mapas mentais + resumos): monta o HTML do estilo Prontidão e imprime em A4.

Conteúdo: content/revisao-semanal/<concurso>/<disc>/<tema>.md, com front matter `chave: <JSON>` e corpo:
  ```mapa            nó central na 1ª linha; ramos em lista ("- Ramo → 2, 3"), folhas recuadas; marcadores !cai !pegadinha !decorar
  ### Título         cartão numerado (2 por linha); "!cai" no título põe o selo CAI MUITO, "!wide" ocupa a linha inteira
  ### Quadro: ...    quadro comparativo (tabela com cabeçalho ink)
  ### Não confunda   lista de pegadinhas
  > [!foco] Título   quadro do mascote FOCO (no máximo um por tema)
  ==SIGLA==          mnemônico em vermelho (desdobrado no mesmo tema)

Uso:  python pipeline/build_revisao.py --amostra <disc>/<tema> [--concurso CBMPE_OFICIAL] [--html]
      python pipeline/build_revisao.py --disciplinas d1,d2 [--temas d/t1,d/t2] [--saida _piloto]   (lote: grava a medida
            de cada tema em material-pdf/revisao/_medidas/<saida>.json, que o validate_revisao.py compara com o orçamento)
      python pipeline/build_revisao.py --concurso CBMPE_OFICIAL [--html]   (montagem: capa, como usar, roteiro dos 7 dias,
            sumário e as disciplinas na ordem dos dias; roteiro em content/revisao-semanal/<concurso>/_roteiro.json e PDF
            em material-pdf/revisao/<arquivo>.pdf; confere ±3 páginas por dia com as medidas da própria montagem)
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from jinja2 import Environment, FileSystemLoader  # noqa: E402
from material_pdf.assemble import SITE, tape_svg  # noqa: E402
from material_pdf.load import DESIGN_DIR as PRONTIDAO_DIR  # noqa: E402
from material_pdf.printpdf import print_pdf  # noqa: E402
from material_pdf.render_md import inline, md  # noqa: E402
from validate_material import ROOT, parse_front_matter  # noqa: E402
from revisao_roteiro import day_load  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

DESIGN = ROOT / "design" / "revisao"
CONTENT = ROOT / "content" / "revisao-semanal"
OUT = ROOT / "material-pdf" / "revisao"
SLUG = {"CBMPE_OFICIAL": "cbmpe-oficial"}
FILE = {"CBMPE_OFICIAL": "cfo-bm"}  # nome do PDF final (fora do git)
NAMES = {"direito-administrativo": "Direito Administrativo", "direito-constitucional": "Direito Constitucional",
         "legislacoes-pe": "Legislações PE", "direito-penal-militar": "Direito Penal Militar", "lingua-portuguesa": "Língua Portuguesa",
         "lingua-inglesa": "Língua Inglesa", "lingua-espanhola": "Língua Espanhola", "informatica": "Informática",
         "matematica": "Matemática", "estatistica": "Estatística", "fisica": "Física", "quimica": "Química", "biologia": "Biologia"}
TAGS = {"cai": ("cai", "cai"), "pegadinha": ("peg", "pegadinha"), "decorar": ("dec", "decorar")}
FOCO_IMG = PRONTIDAO_DIR / "mascote" / "foco" / "bizu.png"


class RevisaoError(Exception):
    pass


@dataclass
class Theme:
    id: str
    title: str
    meta: dict
    body: str
    html: str = ""
    cards: int = 0
    errors: list[str] = field(default_factory=list)


def mnemonic(s: str) -> str:
    return re.sub(r"==([^=\n]+)==", lambda m: f'<span class="mn">{html.escape(m.group(1))}</span>', s)


def _tags(text: str) -> tuple[str, list[str]]:
    found = re.findall(r"\s!(cai|pegadinha|decorar|wide)\b", " " + text)
    return re.sub(r"\s*!(cai|pegadinha|decorar|wide)\b", "", text).strip(), found


def render_mapa(src: str) -> str:
    lines = [ln.rstrip() for ln in src.strip("\n").splitlines() if ln.strip()]
    if not lines or lines[0].lstrip().startswith("-"):
        raise RevisaoError("mapa: a primeira linha é o nó central")
    root = lines[0].strip()
    branches: list[dict] = []
    for ln in lines[1:]:
        m = re.match(r"^(\s*)-\s+(.*)$", ln)
        if not m:
            raise RevisaoError(f"mapa: linha fora de lista: {ln!r}")
        depth = len(m.group(1).replace("\t", "  ")) // 2
        text, tags = _tags(m.group(2))
        tag_html = "".join(f'<span class="tag {TAGS[t][0]}">{TAGS[t][1]}</span>' for t in tags if t in TAGS)
        if depth == 0:
            title, _, to = text.partition("→")
            branches.append({"t": inline(mnemonic(title.strip())), "to": to.strip(), "tags": tag_html, "leaves": []})
        else:
            if not branches:
                raise RevisaoError("mapa: folha antes do primeiro ramo")
            branches[-1]["leaves"].append(mnemonic(inline(text)) + tag_html)
    out = [f'<div class="mapa"><div class="root">{html.escape(root)}</div><div class="br">']
    for b in branches:
        to = f'<span class="to">→ {"cartões" if "," in b["to"] or "–" in b["to"] else "cartão"} {html.escape(b["to"])}</span>' if b["to"] else ""
        leaves = "".join(f"<li>{x}</li>" for x in b["leaves"])
        out.append(f'<div class="b"><div class="bt">{b["t"]}{b["tags"]}{to}</div>{f"<ul>{leaves}</ul>" if leaves else ""}</div>')
    out.append("</div></div>")
    return "".join(out)


def render_theme(th: Theme) -> Theme:
    body = th.body.replace("\r\n", "\n")
    m = re.search(r"(?ms)^```mapa\n(.*?)^```\s*$", body)
    if not m:
        th.errors.append("falta o bloco ```mapa")
        return th
    parts = [render_mapa(m.group(1))]
    rest = body[m.end():]
    blocks = re.split(r"(?m)^### ", rest)
    if blocks[0].strip():
        th.errors.append("texto solto antes do primeiro cartão")
    pending: list[str] = []  # cartões estreitos esperando o par

    def flush() -> None:
        while pending:
            pair, pending[:] = pending[:2], pending[2:]
            if len(pair) == 1:  # cartão sem par ocupa a linha inteira (não deixa meia linha em branco)
                parts.append(pair[0].replace('class="card"', 'class="card wide"', 1))
            else:
                parts.append('<div class="cards">' + "".join(pair) + "</div>")

    n = 0
    focos = 0
    for blk in blocks[1:]:
        head, _, text = blk.partition("\n")
        title, tags = _tags(head)
        text = text.strip()
        foco_html = ""
        fm = re.search(r"(?ms)^> \[!foco\]\s*(.*?)\n((?:>.*\n?)+)", text)
        if fm:
            focos += 1
            ftxt = re.sub(r"(?m)^>\s?", "", fm.group(2)).strip()
            img = f'<img src="{FOCO_IMG.as_uri()}" alt="">' if FOCO_IMG.exists() else ""
            foco_html = (f'<div class="foco">{img}<div><div class="fk">{inline(fm.group(1).strip() or "Foco")}</div>'
                         f"<p>{mnemonic(inline(ftxt))}</p></div></div>")
            text = (text[:fm.start()] + text[fm.end():]).strip()
        if title.lower().startswith("quadro:"):
            flush()
            parts.append(f'<div class="quadro"><div class="qh">{inline(title.split(":", 1)[1].strip())}</div>{mnemonic(md(text))}</div>')
        elif title.lower() == "não confunda":
            flush()
            parts.append(f'<div class="nc"><div class="nh">Não confunda</div>{mnemonic(md(text))}</div>')
        else:
            n += 1
            seal = '<span class="seal">Cai muito</span>' if "cai" in tags else ""
            wide = "wide" in tags or "|" in text
            card = (f'<div class="card{" wide" if wide else ""}" id="{th.id.replace("/", "-")}-c{n}"><div class="ch"><span class="no">{n}</span>'
                    f"<h3>{inline(title)}</h3>{seal}</div>{mnemonic(md(text))}</div>")
            if wide:
                flush()
                parts.append(card)
            else:
                pending.append(card)
        if foco_html:
            flush()
            parts.append(foco_html)
    flush()
    if focos > 1:
        th.errors.append(f"FOCO aparece {focos} vezes (máximo 1 por tema)")
    th.cards = n
    # letra + acento combinante (x̄, p̂, r⃗): a Public Sans tem o acento mas não o ancora na letra; a Noto Sans ancora
    th.html = re.sub(r"([^\s<>&;])([\u0300-\u036f\u20d0-\u20ff]+)", r'<span class="cmb">\1\2</span>', "\n".join(parts))
    return th


def load_theme(contest: str, tid: str) -> Theme:
    p = CONTENT / SLUG.get(contest, contest.lower()) / f"{tid}.md"
    if not p.exists():
        raise RevisaoError(f"falta {p}")
    meta, body, err = parse_front_matter(p.read_text(encoding="utf-8").replace("\r\n", "\n"))
    if err:
        raise RevisaoError(f"{p}: {'; '.join(err)}")
    return render_theme(Theme(id=tid, title=meta.get("titulo", tid), meta=meta, body=body))


def build_html(contest: str, disciplines: list[dict], cover: dict | None, front: list[dict]) -> str:
    env = Environment(loader=FileSystemLoader(str(DESIGN)), autoescape=True)
    return env.get_template("template.html.j2").render(
        title="Revisão semanal", fonts=(PRONTIDAO_DIR / "fonts").as_uri(), vendor=(PRONTIDAO_DIR / "vendor").as_uri(),
        css=(DESIGN / "revisao.css").as_uri(), tape=tape_svg(60, 4, 2.2), site=SITE, cover=cover, front=front, disciplines=disciplines)


def build_sample(contest: str, tid: str, html_only: bool = False) -> dict:
    th = load_theme(contest, tid)
    if th.errors:
        raise RevisaoError("; ".join(th.errors))
    disc = tid.split("/")[0]
    d = {"anchor": disc, "name": NAMES.get(disc, disc), "label": f"{NAMES.get(disc, disc)} · Dia 1",
         "themes": [{"anchor": tid.replace("/", "-"), "title": th.title, "html": th.html}]}
    OUT.mkdir(parents=True, exist_ok=True)
    hp = OUT / "_amostra.html"
    hp.write_text(build_html(contest, [d], None, []), encoding="utf-8")
    if html_only:
        return {"html": str(hp)}
    pages = print_pdf(hp, OUT / "_amostra.pdf")
    return {"pdf": str(OUT / "_amostra.pdf"), "paginas": pages["total"], "temas": pages.get("temas", {}), "cartoes": th.cards,
            "orcamento": th.meta.get("paginas"), "avisos": pages.get("warns", [])}


MEDIDAS_DIR = OUT / "_medidas"  # um arquivo por lote (redatores em paralelo não disputam o mesmo arquivo)


def load_medidas() -> dict:
    """Medida mais recente de cada tema, juntando os lotes."""
    out: dict = {}
    for f in sorted(MEDIDAS_DIR.glob("*.json"), key=lambda f: f.stat().st_mtime) if MEDIDAS_DIR.exists() else []:
        out.update(json.loads(f.read_text(encoding="utf-8")))
    return out


def theme_order(contest: str, disc: str) -> list[str]:
    """Temas da disciplina no PDF do concurso, na ordem do acervo (_pdfs.json)."""
    pdfs = json.loads((ROOT / "content" / "acervo" / "_pdfs.json").read_text(encoding="utf-8"))
    ids = [p for p in pdfs["concursos"][contest]["pdfs"] if pdfs["pdfs"][p]["disciplina"] == disc]
    return sorted(ids, key=lambda p: (pdfs["pdfs"][p].get("ordem", 99), p))


def build_batch(contest: str, discs: list[str], only: list[str] | None = None, name: str = "_piloto",
                html_only: bool = False) -> dict:
    disciplines, errors, cards = [], [], {}
    if only:
        known = {tid for disc in discs for tid in theme_order(contest, disc)}
        missing = [t for t in only if t not in known]
        if missing:
            raise RevisaoError(f"temas desconhecidos (use <disc>/<tema>, das disciplinas pedidas): {missing}")
    for disc in discs:
        themes = []
        for tid in theme_order(contest, disc):
            if only and tid not in only:
                continue
            try:
                th = load_theme(contest, tid)
            except RevisaoError as e:
                errors.append(str(e))
                continue
            if th.errors:
                errors.append(f"{tid}: {'; '.join(th.errors)}")
                continue
            cards[tid] = th.cards
            themes.append({"anchor": tid.replace("/", "-").replace("~", "-"), "title": th.title, "html": th.html})
        if themes:
            disciplines.append({"anchor": disc, "name": NAMES.get(disc, disc), "label": NAMES.get(disc, disc), "themes": themes})
    if errors:
        raise RevisaoError("\n".join(errors))
    OUT.mkdir(parents=True, exist_ok=True)
    hp = OUT / f"{name}.html"
    hp.write_text(build_html(contest, disciplines, None, []), encoding="utf-8")
    if html_only:
        return {"html": str(hp)}
    pages = print_pdf(hp, OUT / f"{name}.pdf")
    by_anchor = {t["anchor"]: tid for tid in cards for t in [{"anchor": tid.replace("/", "-").replace("~", "-")}]}
    med = {}
    for anchor, h in (pages.get("temas") or {}).items():
        tid = by_anchor.get(anchor)
        if tid:
            med[tid] = {"paginas": round(h, 2), "cartoes": cards[tid], "pdf": f"{name}.pdf"}
    MEDIDAS_DIR.mkdir(parents=True, exist_ok=True)
    (MEDIDAS_DIR / f"{name}.json").write_text(json.dumps(dict(sorted(med.items())), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return {"pdf": str(OUT / f"{name}.pdf"), "paginas": pages["total"],
            "temas": {by_anchor.get(a, a): round(h, 2) for a, h in (pages.get("temas") or {}).items()},
            "avisos": pages.get("warns", [])}


# ---------------------------------------------------------------- montagem do concurso (fase 6)

def _min(pages: float) -> int:
    from revisao_semanal import MIN_PER_PAGE
    return round(pages * MIN_PER_PAGE)


def _hm(minutes: int) -> str:
    h, m = divmod(minutes, 60)
    return f"{h} h {m:02d} min" if h else f"{m} min"


def _front_pages(days: list, lidas: float, n_temas: int, n_discs: int) -> list[dict]:
    from revisao_roteiro import day_load  # noqa: F401
    per_day = lidas / len(days)
    como = f"""
<p class="lead">Este caderno reúne o edital inteiro em <b>mapas e resumos</b>: {n_discs} disciplinas, {n_temas} temas e cerca de
<b>{round(lidas)} páginas de leitura</b>. Leia tudo em <b>7 dias</b> e recomece na semana seguinte. A cada volta, a leitura
fica mais rápida e o conteúdo, mais firme.</p>
<div class="cu-grid">
<div class="cu"><div class="cu-h">Ritmo</div><p>Cerca de <b>{round(per_day)} páginas de leitura por dia</b> (o caderno vira
algumas páginas a mais por causa das aberturas e da outra língua), perto de <b>{_hm(_min(per_day))}</b> quando o conteúdo já é
conhecido. Na primeira semana, conte com cerca de metade a mais. O roteiro da próxima página diz o que ler em cada dia e onde.</p></div>
<div class="cu"><div class="cu-h">Língua estrangeira</div><p>O caderno traz Inglês e Espanhol no mesmo dia. <b>Leia só a língua
que você escolheu</b> na inscrição; a outra não entra na sua conta de páginas.</p></div>
</div>
<h3>Como ler cada tema</h3>
<ol class="cu-steps">
<li><b>Mapa do tema.</b> O quadro de abertura mostra o assunto inteiro de uma vez. Cada ramo aponta, à direita, o cartão em
que o assunto está explicado (“→ cartão 3”). Comece por ele e tente lembrar o que cada ramo quer dizer antes de seguir.</li>
<li><b>Cartões.</b> Cada cartão numerado traz um conceito completo: o que é, o critério que o distingue e a exceção, quando há.
O selo <span class="seal-demo">Cai muito</span> marca o que a banca cobra com mais frequência.</li>
<li><b>Quadros.</b> Comparam, lado a lado, os itens que costumam ser trocados nas questões.</li>
<li><b>Não confunda.</b> Fecha o tema com as pegadinhas: leia com atenção redobrada.</li>
</ol>
<h3>Marcas do mapa</h3>
<p><span class="tag cai">cai</span> assunto frequente nas provas · <span class="tag peg">pegadinha</span> detalhe que a banca
costuma trocar · <span class="tag dec">decorar</span> número, prazo ou lista que precisa estar na ponta da língua.
O quadro amarelo com o mascote destaca o ponto mais importante do tema (no máximo um por tema), e as siglas em vermelho são
lembretes que vêm sempre desdobrados no próprio tema.</p>
<h3>Da segunda semana em diante</h3>
<ul>
<li>Leia primeiro o mapa e o “Não confunda” de cada tema; volte aos cartões só onde a lembrança falhou.</li>
<li>Resolva questões do dia logo depois da leitura. Quando errar, anote o cartão e releia-o no dia seguinte.</li>
<li>Mantenha o roteiro: o ciclo de 7 dias garante que todo o edital passe pela sua frente toda semana.</li>
</ul>
"""
    rows = []
    for i, d in enumerate(days, 1):
        what = []
        for p in d:
            nm = NAMES.get(p.disc, p.disc)
            if p.alt:
                nm = " ou ".join([nm] + [NAMES.get(a.disc, a.disc) for a in p.alt])
            elif p.of > 1:
                nm += f" (parte {p.index} de {p.of})"
            if p.alt:
                where = ", ".join(f'{ {"lingua-inglesa": "Inglês", "lingua-espanhola": "Espanhol"}.get(q.disc, NAMES.get(q.disc, q.disc))} na pág. '
                                  f'<span data-pref="{_part_anchor(q)}">?</span>' for q in [p] + p.alt)
            else:
                where = f'pág. <span data-pref="{_part_anchor(p)}">?</span>'
            what.append(f'{html.escape(nm)} <span class="rw">({where})</span>')
        first = _part_anchor(d[0])
        nxt = _part_anchor(days[i][0]) if i < len(days) else ""
        rows.append(f'<tr><td class="dn">Dia {i}</td><td>{"<br>".join(what)}</td><td class="n">{day_load(d):.0f}</td>'
                    f'<td class="n">{_hm(_min(day_load(d)))}</td><td class="n"><span data-pref="{first}">?</span>'
                    f'–<span data-pref-end="{nxt}">?</span></td></tr>')
    roteiro = ('<p class="lead">Os dias têm o mesmo tamanho e misturam matérias de naturezas diferentes (jurídicas, exatas, '
               'linguagens e ciências da natureza), para a leitura não cansar. Se um dia atrasar, não pule nada: continue de '
               'onde parou e compense nos dias seguintes. As páginas de leitura contam só a sua língua estrangeira; as do caderno vão da '
               'primeira à última folha do dia.</p><table class="rot"><thead><tr><th>Dia</th><th>O que ler</th><th>Páginas</th>'
               '<th>Tempo</th><th>Págs. do caderno</th></tr></thead><tbody>' + "".join(rows) + "</tbody></table>")
    toc = ['<div class="toc">']
    for i, d in enumerate(days, 1):
        toc.append(f'<div class="toc-day">Dia {i}</div>')
        for p in d:
            for q in [p] + p.alt:
                nm = NAMES.get(q.disc, q.disc) + (f" · parte {q.index} de {q.of}" if q.of > 1 else "")
                toc.append(f'<div class="toc-d"><span>{html.escape(nm)}</span><span data-pref="{_part_anchor(q)}">?</span></div>')
                for tid, title in q.titles:
                    toc.append(f'<div class="toc-t"><span>{html.escape(title)}</span><span data-pref="{_anchor(tid)}">?</span></div>')
    toc.append("</div>")
    toc.append(apoio_html())
    return [{"label": "Como usar", "title": "Como usar este caderno", "html": como},
            {"label": "Roteiro", "title": "Roteiro dos 7 dias", "html": roteiro},
            {"label": "Sumário", "title": "Sumário", "html": "".join(toc)}]


APOIO_QR = DESIGN / "apoio" / "pix-qr.svg"


def apoio_html() -> str:
    """Quadro de apoio abaixo do sumário (opção D, escolhida pelo dono em 14/12/2026): material gratuito e de livre
    reprodução sem alteração + QR Code do Pix da plataforma (sem valor fixo). O QR é gerado da chave PIX_KEY do web/.env
    por web/scripts/revisao-pix-qr.ts e não vai para o git."""
    if not APOIO_QR.exists():
        raise RevisaoError(f"falta {APOIO_QR}: rode (em web/) npx tsx scripts/revisao-pix-qr.ts")
    svg = APOIO_QR.read_text(encoding="utf-8")
    svg = re.sub(r"<\?xml[^>]*>", "", svg)
    mascote = (PRONTIDAO_DIR / "mascote" / "chama" / "missao-cumprida.png").as_uri()
    return ('<div class="apoio"><div class="apoio-tape"></div><div class="apoio-in">'
            f'<img class="apoio-m" src="{mascote}" alt="">'
            '<div class="apoio-tx"><div class="apoio-ey">Material exclusivo MentorIA</div>'
            '<div class="apoio-h">De graça. <span>Para todo mundo.</span></div>'
            '<p>Este material é <b>gratuito e de livre reprodução</b>: compartilhe com a sua turma, contanto que ele siga '
            '<b>sem alterações</b>.</p>'
            '<p>Ah, e se você gostou, pode <b>contribuir com qualquer valor</b> à plataforma e nos ajudar a criar ainda mais '
            'conteúdos como este!</p>'
            '<div class="apoio-sig">Bons estudos, futuros e futuras tenentes!</div></div>'
            f'<div class="apoio-qrw"><div class="apoio-qr">{svg}</div><div class="apoio-cap">Contribua via Pix</div></div>'
            '</div></div>')


def _anchor(tid: str) -> str:
    return tid.replace("/", "-").replace("~", "-")


def _part_anchor(p) -> str:
    return f"{p.disc}-p{p.index}" if p.of > 1 else p.disc


def build_contest(contest: str, html_only: bool = False) -> dict:
    """Monta o PDF inteiro do concurso na ordem do roteiro dos 7 dias."""
    from revisao_roteiro import ALTERNATIVES, TOLERANCE, plan_days
    orc = json.loads((CONTENT / SLUG.get(contest, contest.lower()) / "_orcamento.json").read_text(encoding="utf-8"))
    medidas = load_medidas()
    discs, loaded = [], {}
    for disc in orc["disciplinas"]:
        ths = []
        for tid in theme_order(contest, disc):
            th = load_theme(contest, tid)
            if th.errors:
                raise RevisaoError(f"{tid}: {'; '.join(th.errors)}")
            loaded[tid] = th
            ths.append((tid, float((medidas.get(tid) or {}).get("paginas") or th.meta.get("paginas") or 0)))
        discs.append((disc, ths))
    days = plan_days(discs)
    for d in days:
        for p in d:
            for q in [p] + p.alt:
                q.titles = [(tid, loaded[tid].title) for tid, _ in q.themes]
    disciplines = []
    for i, d in enumerate(days, 1):
        for j, p in enumerate(d):
            for k, q in enumerate([p] + p.alt):
                name = NAMES.get(q.disc, q.disc)
                note = ""
                if p.alt:
                    other = NAMES.get(([x for x in [p] + p.alt if x is not q][0]).disc, "")
                    note = f"Leia esta língua só se for a sua língua estrangeira; a outra opção é {other}."
                disciplines.append({
                    "anchor": _part_anchor(q), "name": name, "label": f"{name} · Dia {i}",
                    "lab": f"Dia {i}" + (f" · parte {q.index} de {q.of}" if q.of > 1 else ""), "note": note,
                    "newday": j == 0 and k == 0,
                    "themes": [{"anchor": _anchor(tid), "title": loaded[tid].title, "html": loaded[tid].html} for tid, _ in q.themes]})
    lidas = sum(sum(x for _, x in ths) for disc, ths in discs if disc not in {b for _, b in ALTERNATIVES})
    n_temas = sum(len(ths) for _, ths in discs)
    front = _front_pages(days, lidas, n_temas, len(discs) - len(ALTERNATIVES) + 1)
    cover = {"kicker": "Revisão semanal", "title": "Mapas e resumos do edital",
             "sub": f"Todo o conteúdo em 7 dias de leitura, para reler a cada semana até a prova. "
                    f"{len(discs)} disciplinas · {n_temas} temas."}
    OUT.mkdir(parents=True, exist_ok=True)
    name = FILE.get(contest, SLUG.get(contest, contest.lower()))
    hp = OUT / f"{name}.html"
    hp.write_text(build_html(contest, disciplines, cover, front), encoding="utf-8")
    rot_path = CONTENT / SLUG.get(contest, contest.lower()) / "_roteiro.json"
    if html_only:
        return {"html": str(hp)}
    pages = print_pdf(hp, OUT / f"{name}.pdf")
    # faixa de abertura sozinha no pé da página: a parte passa a abrir página nova e a montagem é refeita (uma vez)
    orfas = set(pages.get("orfas") or [])
    # página quase vazia com o fim de um tema: esse tema sai um pouco mais compacto
    apertar = {a for v in (pages.get("vazias") or []) for a in v.get("temas", [])}
    if orfas or apertar:
        for d in disciplines:
            d["np"] = d["anchor"] in orfas
            for t in d["themes"]:
                t["aperta"] = t["anchor"] in apertar
        hp.write_text(build_html(contest, disciplines, cover, front), encoding="utf-8")
        pages = print_pdf(hp, OUT / f"{name}.pdf")
    measured = {}
    by_anchor = {_anchor(tid): tid for tid in loaded}
    for a, h in (pages.get("temas") or {}).items():
        if a in by_anchor:
            measured[by_anchor[a]] = {"paginas": round(h, 2), "cartoes": loaded[by_anchor[a]].cards, "pdf": f"{name}.pdf"}
    MEDIDAS_DIR.mkdir(parents=True, exist_ok=True)
    (MEDIDAS_DIR / f"_{name}.json").write_text(json.dumps(dict(sorted(measured.items())), ensure_ascii=False, indent=1) + "\n",
                                              encoding="utf-8")
    real = lambda tid: (measured.get(tid) or {}).get("paginas", 0.0)  # noqa: E731
    out_days, target = [], 0.0
    for i, d in enumerate(days, 1):
        load = sum(max([sum(real(t) for t, _ in q.themes) for q in [p] + p.alt]) for p in d)
        out_days.append({"dia": i, "paginas": round(load, 2), "minutos": _min(load), "partes": [
            {"disciplina": q.disc, "nome": NAMES.get(q.disc, q.disc), "parte": q.index, "de": q.of, "alternativa": bool(p.alt),
             "pagina": (pages.get("ids") or {}).get(_part_anchor(q)), "temas": [t for t, _ in q.themes]}
            for p in d for q in [p] + p.alt]})
    target = sum(x["paginas"] for x in out_days) / len(out_days)
    fora = [x["dia"] for x in out_days if abs(x["paginas"] - target) > TOLERANCE]
    rot = {"concurso": contest, "paginasLidas": round(sum(x["paginas"] for x in out_days), 2), "mediaDia": round(target, 2),
           "tolerancia": TOLERANCE, "paginasArquivo": pages["total"], "dias": out_days}
    rot_path.write_text(json.dumps(rot, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return {"pdf": str(OUT / f"{name}.pdf"), "paginasArquivo": pages["total"], "paginasLidas": rot["paginasLidas"],
            "dias": [x["paginas"] for x in out_days], "foraDaTolerancia": fora, "avisos": pages.get("warns", []),
            "faixasOrfas": pages.get("orfas", []), "paginasQuaseVazias": pages.get("vazias", []),
            "partesEmPaginaNova": sorted(orfas), "temasCompactados": sorted(apertar)}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--amostra", help="<disc>/<tema>: imprime só esse tema em material-pdf/revisao/_amostra.pdf")
    ap.add_argument("--disciplinas", help="lista separada por vírgula")
    ap.add_argument("--temas", help="restringe aos temas <disc>/<tema> (vírgula)")
    ap.add_argument("--saida", default="_piloto")
    ap.add_argument("--concurso", default="CBMPE_OFICIAL")
    ap.add_argument("--html", action="store_true", help="só grava o HTML")
    a = ap.parse_args()
    if a.disciplinas:
        try:
            r = build_batch(a.concurso, a.disciplinas.split(","), a.temas.split(",") if a.temas else None, a.saida, a.html)
        except RevisaoError as e:
            raise SystemExit(f"ERRO: {e}") from e
        for k, v in r.items():
            print(f"{k}: {v}")
        return
    if not a.amostra:
        try:
            r = build_contest(a.concurso, a.html)
        except RevisaoError as e:
            raise SystemExit(f"ERRO: {e}") from e
        for k, v in r.items():
            print(f"{k}: {v}")
        if r.get("foraDaTolerancia"):
            raise SystemExit(1)
        return
    try:
        r = build_sample(a.concurso, a.amostra, a.html)
    except RevisaoError as e:
        raise SystemExit(f"ERRO: {e}") from e
    for k, v in r.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
