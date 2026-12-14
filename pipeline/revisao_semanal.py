"""PDF único de revisão semanal (mapas mentais + resumos) de um concurso: orçamento de páginas e ficha por tema.

O PDF cobre o edital inteiro do concurso em ~10 h de leitura (≈ 3,3 min por página A4). Este script decide QUANTAS
páginas cada disciplina e cada grande tema recebem, a partir de quatro sinais, e mostra a justificativa linha a linha:

  1. peso na prova    — questões da disciplina na prova (content/contests.json; Inglês OU Espanhol = uma vaga);
  2. incidência       — `expected` do concurso por trecho (content/importance/segments.json), repartido entre as seções
                        do PDF do concurso que cobrem o trecho e somado por seção e por tema;
  3. densidade        — conceitos a cobrir: itens "Para fixar" + linhas do "Mapa da seção"; todos os das seções
                        obrigatórias (nota ≥ 50) e 35% dos das demais;
  4. natureza         — lei seca pede prazos e quadros; exatas pedem fórmula + exemplo; línguas condensam em quadros.

Disciplina: peso = (0,55 × parcela das questões + 0,45 × parcela dos conceitos a cobrir) × fator da natureza, com piso;
as páginas são repartidas pelo método do maior resto em meias páginas, somando exatamente o total.
Tema: 0,4 pág. fixa (mapa do tema) + o resto por 0,6 × parcela da incidência + 0,4 × parcela dos conceitos a cobrir.
Capacidade: ~50 conceitos por página no padrão de suficiência (amostra Atos administrativos: 200 itens em 4,03 págs.).
Seção com nota ≥ 50 no concurso (`score`) é OBRIGATÓRIA: a ficha não pode omitir item dela.

Uso:
  python pipeline/revisao_semanal.py orcamento [--concurso CBMPE_OFICIAL] [--paginas 178]
  python pipeline/revisao_semanal.py ficha <disc>/<tema> [--concurso CBMPE_OFICIAL] [--md arquivo]
  python pipeline/revisao_semanal.py fichas <disc> [--concurso CBMPE_OFICIAL]
      grava a ficha de cada tema em pipeline/.cache/revisao/fichas/ e, se ainda não houver, o esqueleto das decisões
      em content/revisao-semanal/<concurso>/<disc>/<tema>.ficha.json (o redator preenche "decisao" e "onde")
  python pipeline/revisao_semanal.py leitor <disc>/<tema> [--max 40]
      pacote do leitor-teste: questões do banco das Fixações das seções do tema (sem figura, sem gabarito) em
      pipeline/.cache/revisao/leitor/<tema>.questoes.md; o agente leitor grava <tema>.respostas.json
  python pipeline/revisao_semanal.py leitor <disc>/<tema> --corrigir
      confere as respostas: respondível pela página E certa ≥ 85% e 0 dúvida de compreensão aberta
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from acervo_lib import importance, load_index, read_section  # noqa: E402
from acervo_taxonomia import ACERVO_DIR  # noqa: E402
from config import CONTENT_DIR  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

OUT_ROOT = CONTENT_DIR / "revisao-semanal"
SLUG = {"CBMPE_OFICIAL": "cbmpe-oficial"}
MIN_PER_PAGE = 3.3  # leitura de revisão: mapa + cartões densos
DEFAULT_PAGES = 200  # páginas lidas por aluno (uma língua estrangeira), sem capa/como usar/roteiro/sumário
CAPACITY = 50  # conceitos por página no padrão de suficiência (medido na amostra; ver CALIBRATION)
CALIBRATION = {"tema": "direito-administrativo/atos-administrativos", "conceitos": 200, "paginas": 4.03, "conceitosPorPagina": 49.6}
CONDENSE_MAX = 0.35  # teto: o PDF não passa de 35% das palavras das seções-fonte da disciplina
WORDS_PER_PAGE = 600  # palavras por página A4 no estilo da amostra
OPTIONAL_SHARE = 0.35  # fração dos conceitos das seções não obrigatórias que entra no peso
FRONT_PAGES = 6  # capa, como usar, roteiro dos 7 dias, sumário (aprox.)
W_QUESTIONS, W_CONCEPTS = 0.55, 0.45
W_THEME_INC, W_THEME_CONC = 0.6, 0.4
THEME_FIXED = 0.4  # mapa do tema
FLOOR_PAGES = 9.0
MANDATORY_SCORE = 50
LANG_SLOT = ("lingua-inglesa", "lingua-espanhola")

# natureza do conteúdo: (rótulo, fator, o que a página precisa trazer)
NATURE = {
    "legislacoes-pe": ("lei seca", 1.15, "prazos, competências e quadros de requisitos; artigo sempre com o de quê"),
    "direito-constitucional": ("lei seca + doutrina", 1.10, "quadros comparativos, prazos, legitimados e exceções"),
    "direito-administrativo": ("lei seca + doutrina", 1.10, "quadros comparativos, prazos e pares que a banca troca"),
    "direito-penal-militar": ("lei seca", 1.10, "tipos penais com o núcleo, penas e exceções do CPM"),
    "lingua-portuguesa": ("regras com exemplo", 1.00, "regra + exemplo certo/errado em cada cartão"),
    "informatica": ("procedimento e conceito", 0.95, "atalhos e comandos em quadro; conceitos com a diferença"),
    "matematica": ("exatas", 1.10, "fórmula + variáveis + quando usar + exemplo resolvido curto"),
    "estatistica": ("exatas", 1.10, "fórmula + variáveis + quando usar + exemplo resolvido curto"),
    "fisica": ("exatas", 1.10, "fórmula + unidades + quando usar + exemplo resolvido curto"),
    "quimica": ("exatas + descritiva", 1.05, "fórmula/reação com exemplo; propriedades em quadro"),
    "biologia": ("descritiva", 0.95, "estrutura → função em quadros; processos em sequência"),
    "lingua-inglesa": ("língua estrangeira", 0.85, "vocabulário e falsos cognatos em quadro, padrões com exemplo, roteiro de leitura"),
    "lingua-espanhola": ("língua estrangeira", 0.85, "vocabulário e falsos cognatos (heterosemánticos) em quadro, padrões com exemplo, roteiro de leitura"),
}
NAMES = {
    "legislacoes-pe": "Legislações PE", "direito-constitucional": "Direito Constitucional",
    "direito-administrativo": "Direito Administrativo", "direito-penal-militar": "Direito Penal Militar",
    "lingua-portuguesa": "Língua Portuguesa", "informatica": "Informática", "matematica": "Matemática",
    "estatistica": "Estatística", "fisica": "Física", "quimica": "Química", "biologia": "Biologia",
    "lingua-inglesa": "Língua Inglesa", "lingua-espanhola": "Língua Espanhola",
}


# ---------------------------------------------------------------- leitura das seções

def _block(body: str, title: str, level: str = "##") -> str:
    m = re.search(rf"(?ms)^{level} {re.escape(title)}\s*$\n(.*?)(?=^#{{1,{len(level)}}} |\Z)", body)
    return m.group(1) if m else ""


def list_items(blk: str) -> list[str]:
    """Itens de lista de primeiro nível, juntando as linhas de continuação."""
    out: list[str] = []
    for ln in blk.splitlines():
        if re.match(r"^[-*]\s+\S", ln):
            out.append(re.sub(r"^[-*]\s+", "", ln).strip())
        elif out and ln.strip() and not ln.lstrip().startswith(("|", "#", ">", "`")):
            out[-1] += " " + ln.strip()
        elif not ln.strip() and out:
            out.append("\0")
    return [x for x in out if x != "\0"]


def para_fixar(body: str) -> list[str]:
    return list_items(_block(body, "Para fixar", "###"))


def mapa_linhas(body: str) -> list[str]:
    """Linhas do "Mapa da seção": linhas de tabela (sem cabeçalho/separador), itens de lista ou nós de diagrama."""
    blk = _block(body, "Mapa da seção")
    blk = re.split(r"(?m)^### Para fixar", blk)[0]
    out: list[str] = []
    rows = [ln for ln in blk.splitlines() if ln.strip().startswith("|")]
    if rows:
        for i, ln in enumerate(rows):
            if i == 0 or re.match(r"^\|\s*:?-{2,}", ln.strip()):
                continue
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            out.append(" — ".join(c for c in cells if c))
    out += list_items(blk)
    if not out:  # diagrama (mermaid): rótulo entre aspas (pode conter parênteses) ou entre [] / () / {} sem aspas
        found = re.findall(r'[\[\(\{]+"([^"\n]{3,})"[\]\)\}]+|[\[\(\{]+([^\[\]\(\)\{\}"\n]{3,})[\]\)\}]+', blk)
        out = list(dict.fromkeys(x.strip() for pair in found for x in pair if x.strip()))
    return out


def banca(body: str) -> str:
    return _block(body, "Como a banca cobra este assunto").strip()


# ---------------------------------------------------------------- dados do concurso

def contest_data(contest: str) -> dict:
    pdfs = json.loads((ACERVO_DIR / "_pdfs.json").read_text(encoding="utf-8"))
    contests = json.loads((CONTENT_DIR / "contests.json").read_text(encoding="utf-8"))
    if contest not in pdfs["concursos"]:
        raise SystemExit(f"{contest}: sem PDFs do acervo em content/acervo/_pdfs.json")
    idx = load_index()
    imp = importance()
    themes = []
    sec_owner: dict[str, list[str]] = defaultdict(list)  # trecho -> seções do concurso que o cobrem
    for pid in pdfs["concursos"][contest]["pdfs"]:
        spec = pdfs["pdfs"][pid]
        secs = []
        for sid in spec["secoes"]:
            e = idx.get(sid, {})
            tre = [t for t in e.get("trechos", []) if imp.get(t, {}).get("contests", {}).get(contest, {}).get("appears")]
            rs = read_section(sid)
            body = rs[1] if rs else ""
            fix, mapa = para_fixar(body), mapa_linhas(body)
            score = max((imp[t]["contests"][contest].get("score") or 0 for t in tre), default=0)
            secs.append({"id": sid, "titulo": e.get("titulo", sid), "trechos": tre, "score": score,
                         "fixar": len(fix), "mapa": len(mapa), "palavras": len(body.split())})
            for t in tre:
                sec_owner[t].append(sid)
        themes.append({"id": pid, "disciplina": spec["disciplina"], "titulo": spec["titulo"], "ordem": spec.get("ordem", 0),
                       "secoes": secs})
    for th in themes:
        for s in th["secoes"]:
            s["incidencia"] = round(sum(imp[t]["contests"][contest]["expected"] / len(sec_owner[t]) for t in s["trechos"]), 4)
    return {"themes": themes, "exam": contests[contest]["exam"], "total": contests[contest]["totalQuestions"]}


# ---------------------------------------------------------------- orçamento

def allocate(weights: dict[str, float], total: float, step: float = 0.5, floor: dict[str, float] | None = None,
             ceil: dict[str, float] | None = None) -> dict[str, float]:
    """Reparte `total` em múltiplos de `step` proporcionalmente aos pesos (maior resto), respeitando pisos e tetos."""
    floor, ceil = floor or {}, ceil or {}
    units = int(round(total / step))
    lo = {k: int(math.ceil(floor.get(k, 0) / step)) for k in weights}
    hi = {k: int(math.floor(ceil[k] / step)) for k in weights if k in ceil}
    free_w = dict(weights)
    out = {k: 0 for k in weights}
    while True:  # fixa no teto (antes) ou no piso quem passaria dele; o resto vai pela proporção
        left = units - sum(out[k] for k in weights if k not in free_w)
        if not free_w:  # todos presos: a sobra volta a quem está no piso, pelo peso
            free_w = {k: weights[k] for k in weights if k not in hi or out[k] < hi[k]}
            for k in free_w:
                left += out[k]
                out[k] = 0
            sw = sum(free_w.values()) or 1.0
            raw = {k: left * w / sw for k, w in free_w.items()}
            break
        sw = sum(free_w.values()) or 1.0
        raw = {k: left * w / sw for k, w in free_w.items()}
        bound = {k: hi[k] for k, v in raw.items() if k in hi and v > hi[k]} or {k: lo[k] for k, v in raw.items() if v < lo[k]}
        if not bound:
            break
        for k, v in bound.items():
            out[k] = v
            del free_w[k]
    base = {k: int(math.floor(v)) for k, v in raw.items()}
    rest = left - sum(base.values())
    for k in sorted(raw, key=lambda k: raw[k] - base[k], reverse=True)[:rest]:
        base[k] += 1
    out.update(base)
    return {k: v * step for k, v in out.items()}


def cover_weight(s: dict) -> float:
    """Conceitos a cobrir de uma seção: todos os da obrigatória (nota ≥ 50), uma fração dos demais."""
    return (s["fixar"] + s["mapa"]) * (1.0 if s["score"] >= MANDATORY_SCORE else OPTIONAL_SHARE)


def budget(contest: str = "CBMPE_OFICIAL", pages: float = DEFAULT_PAGES) -> dict:
    data = contest_data(contest)
    by_disc: dict[str, list[dict]] = defaultdict(list)
    for th in data["themes"]:
        by_disc[th["disciplina"]].append(th)
    disc = {}
    for d, ths in by_disc.items():
        secs = [s for th in ths for s in th["secoes"]]
        obr = [s for s in secs if s["score"] >= MANDATORY_SCORE]
        cob = sum(cover_weight(s) for s in secs)
        disc[d] = {"temas": len(ths), "secoes": len(secs), "conceitos": sum(s["fixar"] + s["mapa"] for s in secs),
                   "conceitosObrigatorios": sum(s["fixar"] + s["mapa"] for s in obr), "cobrir": round(cob),
                   "incidencia": round(sum(s["incidencia"] for s in secs), 3), "questoes": data["exam"].get(d, 0),
                   "obrigatorias": len(obr), "palavrasFonte": sum(s["palavras"] for s in secs),
                   "teto": math.floor(sum(s["palavras"] for s in secs) * CONDENSE_MAX / WORDS_PER_PAGE * 2) / 2,
                   "necessarias": round(cob * NATURE[d][1] / CAPACITY + THEME_FIXED * len(ths), 1)}
    # a vaga da língua estrangeira: o aluno lê uma das duas; a vaga usa a mais exigente das duas
    slots = [d for d in disc if d not in LANG_SLOT]
    langs = [d for d in LANG_SLOT if d in disc]
    if langs:
        slots.append("lingua-estrangeira")

    def val(s: str, k: str) -> float:
        return max(disc[d][k] for d in langs) if s == "lingua-estrangeira" else disc[s][k]

    q_total = sum(val(s, "questoes") for s in slots)
    c_total = sum(val(s, "cobrir") for s in slots)
    weights, why = {}, {}
    for s in slots:
        nat = NATURE[langs[0] if s == "lingua-estrangeira" else s]
        qs, cs = val(s, "questoes") / q_total, val(s, "cobrir") / c_total
        weights[s] = (W_QUESTIONS * qs + W_CONCEPTS * cs) * nat[1]
        why[s] = {"parcelaQuestoes": round(qs, 4), "parcelaCobrir": round(cs, 4), "natureza": nat[0], "fator": nat[1],
                  "peso": round(weights[s], 4)}
    alloc = allocate(weights, pages, 0.5, {s: FLOOR_PAGES for s in slots}, {s: val(s, "teto") for s in slots})
    calc = dict(alloc)
    for s, dv in disc_adjustments(contest).items():  # remanejamento manual entre disciplinas (soma zero)
        if s not in alloc:
            raise SystemExit(f"_ajustes.json: disciplina {s} não existe")
        alloc[s] = round(alloc[s] + dv, 2)
    out_disc = {}
    for s, p in alloc.items():
        for d in (langs if s == "lingua-estrangeira" else [s]):
            out_disc[d] = {**disc[d], "nome": NAMES.get(d, d), "paginas": p, "minutos": round(p * MIN_PER_PAGE),
                           "vaga": s, **why[s], **({"paginasCalculadas": calc[s]} if calc[s] != p else {}), "natureza": NATURE[d][0], "fator": NATURE[d][1], "pagina": NATURE[d][2],
                           "temas_orc": themes_for(by_disc[d], contest, d, calc[s], p)}
    lidas = sum(v["paginas"] for d, v in out_disc.items() if d != "lingua-espanhola")
    nec = sum(v["necessarias"] for d, v in out_disc.items() if d != "lingua-espanhola")
    arquivo = sum(v["paginas"] for v in out_disc.values()) + FRONT_PAGES
    return {"concurso": contest, "geradoEm": date.today().isoformat(), "paginasLidas": lidas, "paginasArquivo": arquivo,
            "horasLeitura": round(lidas * MIN_PER_PAGE / 60, 1), "minPorPagina": MIN_PER_PAGE, "necessariasEstimadas": round(nec),
            "calibracao": CALIBRATION,
            "regras": {"pesoQuestoes": W_QUESTIONS, "pesoConceitos": W_CONCEPTS, "fracaoNaoObrigatoria": OPTIONAL_SHARE,
                       "capacidadeConceitosPorPagina": CAPACITY, "temaIncidencia": W_THEME_INC, "temaConceitos": W_THEME_CONC,
                       "mapaDoTema": THEME_FIXED, "pisoDisciplina": FLOOR_PAGES, "tetoCondensacao": CONDENSE_MAX, "palavrasPorPagina": WORDS_PER_PAGE, "secaoObrigatoria": MANDATORY_SCORE},
            "disciplinas": dict(sorted(out_disc.items(), key=lambda kv: -kv[1]["paginas"]))}


def budget_themes(ths: list[dict], pages: float) -> list[dict]:
    inc_t = sum(s["incidencia"] for th in ths for s in th["secoes"]) or 1.0
    cob_t = sum(cover_weight(s) for th in ths for s in th["secoes"]) or 1.0
    w = {}
    for th in ths:
        inc = sum(s["incidencia"] for s in th["secoes"])
        cob = sum(cover_weight(s) for s in th["secoes"])
        w[th["id"]] = W_THEME_INC * inc / inc_t + W_THEME_CONC * cob / cob_t
    free = max(pages - THEME_FIXED * len(ths), 0.5 * len(ths))
    al = allocate(w, free * 2, 0.5)  # meias páginas sobre o dobro = quartos de página
    out = []
    for th in sorted(ths, key=lambda t: t["ordem"]):
        inc = sum(s["incidencia"] for s in th["secoes"])
        cob = sum(cover_weight(s) for s in th["secoes"])
        con = sum(s["fixar"] + s["mapa"] for s in th["secoes"])
        p = round(THEME_FIXED + al[th["id"]] / 2, 2)
        out.append({"id": th["id"], "titulo": th["titulo"], "paginas": p, "incidencia": round(inc, 3),
                    "parcelaIncidencia": round(inc / inc_t, 3), "conceitos": con, "cobrir": round(cob),
                    "parcelaCobrir": round(cob / cob_t, 3), "secoes": len(th["secoes"]),
                    "obrigatorias": [s["id"] for s in th["secoes"] if s["score"] >= MANDATORY_SCORE],
                    "cobrirPorPagina": round(cob / p, 1) if p else None})
    diff = round(pages - sum(t["paginas"] for t in out), 2)  # sobra do arredondamento em quartos
    if diff and out:
        big = max(out, key=lambda t: t["paginas"])
        big["paginas"] = round(big["paginas"] + diff, 2)
    return out


def themes_for(ths: list[dict], contest: str, disc: str, calculated: float, final: float) -> list[dict]:
    """Disciplina remanejada SEM ajuste de tema: os temas são repartidos de novo sobre o total final (temas ainda não
    escritos). Com ajuste de tema: parte do cálculo original e os deltas dos temas somam o remanejamento."""
    f = OUT_ROOT / SLUG.get(contest, contest.lower()) / "_ajustes.json"
    has_theme = f.exists() and any(t.split("/")[0] == disc for t in json.loads(f.read_text(encoding="utf-8")).get("temas", {}))
    if final != calculated and not has_theme:
        return budget_themes(ths, final)
    return apply_adjustments(budget_themes(ths, calculated), contest, disc, round(final - calculated, 2))


MAX_EXTRA_PAGES = 30.0  # PC1: ~215 páginas; o dono liberou passar de 215 em 13/12/2026 (teto de trabalho ~230)


def disc_adjustments(contest: str) -> dict:
    """{"disciplinas": {"<vaga>": delta}} em _ajustes.json; a soma tem de ser igual a "acrescimo" (padrão 0: o total de
    páginas não muda). "acrescimo" > 0 usa a folga do teto flexível (MAX_EXTRA_PAGES; acima dele, só com OK do dono)."""
    f = OUT_ROOT / SLUG.get(contest, contest.lower()) / "_ajustes.json"
    if not f.exists():
        return {}
    aj = json.loads(f.read_text(encoding="utf-8"))
    d, extra = aj.get("disciplinas", {}), float(aj.get("acrescimo", 0))
    if extra < 0 or extra > MAX_EXTRA_PAGES + 1e-6:
        raise SystemExit(f"_ajustes.json: acrescimo {extra:g} fora de 0–{MAX_EXTRA_PAGES:g} (acima disso, só com OK do dono)")
    if abs(sum(d.values()) - extra) > 1e-6:
        raise SystemExit(f"_ajustes.json: os deltas das disciplinas somam {sum(d.values()):g} (devem somar o acrescimo, {extra:g})")
    return d


def apply_adjustments(themes: list[dict], contest: str, disc: str, disc_delta: float = 0.0) -> list[dict]:
    """Remanejamento manual entre temas da MESMA disciplina (content/revisao-semanal/<concurso>/_ajustes.json):
    {"temas": {"<tid>": delta}, "motivos": {"<tid>": "..."}}; a soma dos deltas dos temas de uma disciplina tem de ser igual
    ao remanejamento da própria disciplina ("disciplinas"), zero quando ela não mudou. Assim os outros temas não mudam."""
    f = OUT_ROOT / SLUG.get(contest, contest.lower()) / "_ajustes.json"
    if not f.exists():
        return themes
    aj = json.loads(f.read_text(encoding="utf-8"))
    deltas = {t: v for t, v in aj.get("temas", {}).items() if t.split("/")[0] == disc}
    if abs(sum(deltas.values()) - disc_delta) > 1e-6:
        raise SystemExit(f"_ajustes.json: os deltas dos temas de {disc} somam {sum(deltas.values()):g} (devem somar {disc_delta:g})")
    if not deltas:
        return themes
    ids = {t["id"] for t in themes}
    for tid, dv in deltas.items():
        if tid not in ids:
            raise SystemExit(f"_ajustes.json: tema {tid} não existe no PDF")
    for t in themes:
        if t["id"] in deltas:
            t["paginasCalculadas"] = t["paginas"]
            t["paginas"] = round(t["paginas"] + deltas[t["id"]], 2)
            t["ajuste"] = aj.get("motivos", {}).get(t["id"], "")
            t["cobrirPorPagina"] = round(t["cobrir"] / t["paginas"], 1) if t["paginas"] else None
    return themes


def budget_md(b: dict) -> str:
    R = b["regras"]
    cal = b["calibracao"]
    L = [f"# Orçamento do PDF de revisão semanal — {b['concurso']} ({b['geradoEm']})", "",
         f"**{b['paginasLidas']:g} páginas lidas por aluno** (uma língua estrangeira) ≈ **{b['horasLeitura']} h** na primeira leitura a "
         f"{b['minPorPagina']} min/página; arquivo com as duas línguas e as páginas iniciais ≈ {b['paginasArquivo']:g} páginas. "
         f"Estimativa de páginas necessárias para a suficiência: **{b['necessariasEstimadas']}**.", "",
         "## Calibração pela amostra", "",
         f"A amostra impressa ({cal['tema']}) cobre os {cal['conceitos']} itens da ficha do tema no padrão de suficiência "
         f"(proposição completa, comparações com os dois lados, números com contexto) em **{cal['paginas']:g} páginas**: "
         f"≈ {cal['conceitosPorPagina']} conceitos por página. O orçamento usa {R['capacidadeConceitosPorPagina']} conceitos/página "
         "como capacidade (fatores de natureza ajustam exatas e línguas).", "",
         "## Como o peso é calculado", "",
         f"- **Conceitos a cobrir** = itens \"Para fixar\" + linhas do \"Mapa da seção\": todos os das seções obrigatórias (nota ≥ "
         f"{R['secaoObrigatoria']} no concurso, que não admitem omissão) e {R['fracaoNaoObrigatoria']:.0%} dos das demais "
         "(nelas o redator pode fundir ou omitir o de baixa incidência).",
         f"- **Disciplina**: peso = ({R['pesoQuestoes']} × parcela das questões da prova + {R['pesoConceitos']} × parcela dos conceitos a "
         f"cobrir) × fator da natureza; piso de {R['pisoDisciplina']:g} páginas; páginas em múltiplos de meia página (maior resto).",
         f"- **Teto de condensação**: uma disciplina não passa de {R['tetoCondensacao']:.0%} das palavras das suas seções-fonte "
         f"(≈ {R['palavrasPorPagina']} palavras por página); acima disso deixa de ser revisão e vira cópia. O que sobra volta às demais.",
         "- **Natureza**: lei seca ×1,10–1,15 (prazos, quadros, exceções); exatas ×1,05–1,10 (fórmula + exemplo resolvido); "
         "descritivas e procedimentais ×0,95; línguas ×0,85 (vocabulário em quadro condensa).",
         f"- **Tema**: {R['mapaDoTema']} pág. fixa para o mapa do tema + o resto por {R['temaIncidencia']} × parcela da incidência "
         f"(questões esperadas no concurso, repartidas entre as seções que cobrem cada trecho) + {R['temaConceitos']} × parcela dos conceitos a cobrir.",
         f"- **Necessárias (est.)** = conceitos a cobrir × fator ÷ {R['capacidadeConceitosPorPagina']} + mapas dos temas. "
         "Onde o orçamento fica abaixo disso, a disciplina é mais enxuta que a amostra e o redator funde mais.", "",
         "## Por disciplina", "",
         "| Disciplina | Págs. | Min | Necess. (est.) | Questões | % questões | Conceitos (obrig.) | A cobrir | % cobrir | Natureza (fator) | Temas | Seções (obrig.) |",
         "|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|"]
    for d, v in b["disciplinas"].items():
        alt = " *(alternativa)*" if v["vaga"] == "lingua-estrangeira" else ""
        aj = f" (calc. {v['paginasCalculadas']:g}, ajustada)" if "paginasCalculadas" in v else ""
        L.append(f"| {v['nome']}{alt}{aj} | {v['paginas']:g} | {v['minutos']} | {v['necessarias']:g} | {v['questoes']} | "
                 f"{v['parcelaQuestoes']:.1%} | {v['conceitos']} ({v['conceitosObrigatorios']}) | {v['cobrir']} | {v['parcelaCobrir']:.1%} | "
                 f"{v['natureza']} (×{v['fator']:g}) | {v['temas']} | {v['secoes']} ({v['obrigatorias']}) |")
    L += ["", "*Língua Inglesa e Língua Espanhola dividem uma vaga (o aluno lê só a sua); a vaga usa a mais exigente das duas.*", ""]
    for d, v in b["disciplinas"].items():
        L += [f"## {v['nome']} — {v['paginas']:g} págs. (~{v['minutos']} min)", "",
              f"Justificativa: {v['questoes']} questões ({v['parcelaQuestoes']:.1%} da prova); {v['conceitos']} conceitos, "
              f"{v['conceitosObrigatorios']} em {v['obrigatorias']} seções obrigatórias, {v['cobrir']} a cobrir ({v['parcelaCobrir']:.1%} do total); "
              f"natureza {v['natureza']} (×{v['fator']:g}); necessárias ≈ {v['necessarias']:g}; teto de condensação {v['teto']:g} "
              f"({v['palavrasFonte']} palavras nas seções-fonte){' — **no teto**' if v['paginas'] >= v['teto'] else ''}. "
              f"A página precisa trazer: {v['pagina']}.", "",
              "| Tema | Págs. | Incidência (questões esperadas) | % incid. | Conceitos | A cobrir | % cobrir | Seções | Obrigatórias | A cobrir/pág. |",
              "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for t in v["temas_orc"]:
            aj = f" (calc. {t['paginasCalculadas']:g}; ajuste: {t['ajuste']})" if "ajuste" in t else ""
            L.append(f"| {t['titulo']}{aj} | {t['paginas']:g} | {t['incidencia']:.2f} | {t['parcelaIncidencia']:.0%} | {t['conceitos']} | "
                     f"{t['cobrir']} | {t['parcelaCobrir']:.0%} | {t['secoes']} | {len(t['obrigatorias'])} | {t['cobrirPorPagina']:g} |")
        L.append("")
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- ficha por tema

def ficha(pid: str, contest: str = "CBMPE_OFICIAL") -> str:
    data = contest_data(contest)
    th = next((t for t in data["themes"] if t["id"] == pid), None)
    if not th:
        raise SystemExit(f"{pid}: tema fora do PDF do concurso {contest}")
    orc_f = OUT_ROOT / SLUG.get(contest, contest.lower()) / "_orcamento.json"
    orc = None
    if orc_f.exists():
        b = json.loads(orc_f.read_text(encoding="utf-8"))
        orc = next((t for t in b["disciplinas"].get(th["disciplina"], {}).get("temas_orc", []) if t["id"] == pid), None)
    L = [f"# Ficha — {th['titulo']} ({pid})", "",
         f"Orçamento: **{orc['paginas']:g} páginas**" if orc else "Orçamento: (rode `revisao_semanal.py orcamento`)", "",
         "Decida cada item: `INCLUÍDO (cartão/quadro)`, `FUNDIDO (com Fn)` ou `OMITIDO (motivo)`. "
         f"Seções com nota ≥ {MANDATORY_SCORE} não admitem OMITIDO.", ""]
    n = 0
    for s in sorted(th["secoes"], key=lambda s: -s["incidencia"]):
        rs = read_section(s["id"])
        body = rs[1] if rs else ""
        tag = " · **OBRIGATÓRIA**" if s["score"] >= MANDATORY_SCORE else ""
        L += [f"## {s['titulo']} (`{s['id']}`)", "",
              f"Nota {s['score']} · incidência {s['incidencia']:.3f} questão · {s['palavras']} palavras{tag}", ""]
        bc = banca(body)
        if bc:
            L += ["**Como a banca cobra:** " + " ".join(bc.split()), ""]
        L.append("**Mapa da seção**")
        for m in mapa_linhas(body):
            n += 1
            L.append(f"- [F{n}] {m}")
        L.append("")
        L.append("**Para fixar**")
        for f in para_fixar(body):
            n += 1
            L.append(f"- [F{n}] {f}")
        L.append("")
    return "\n".join(L) + "\n"


def ficha_items(pid: str, contest: str = "CBMPE_OFICIAL") -> list[dict]:
    """Itens a decidir do tema: [{n, secao, tipo, texto, obrigatoria}] na mesma numeração de `ficha`."""
    data = contest_data(contest)
    th = next(t for t in data["themes"] if t["id"] == pid)
    out, n = [], 0
    for s in sorted(th["secoes"], key=lambda s: -s["incidencia"]):
        rs = read_section(s["id"])
        body = rs[1] if rs else ""
        for tipo, items in (("mapa", mapa_linhas(body)), ("fixar", para_fixar(body))):
            for t in items:
                n += 1
                out.append({"n": f"F{n}", "secao": s["id"], "tipo": tipo, "texto": t, "obrigatoria": s["score"] >= MANDATORY_SCORE})
    return out


FICHAS_CACHE = Path(__file__).parent / ".cache" / "revisao" / "fichas"
DECISOES = ("INCLUIDO", "FUNDIDO", "OMITIDO")


def theme_ids(disc: str, contest: str = "CBMPE_OFICIAL") -> list[str]:
    return [t["id"] for t in contest_data(contest)["themes"] if t["disciplina"] == disc]


def write_fichas(disc: str, contest: str = "CBMPE_OFICIAL") -> list[str]:
    FICHAS_CACHE.mkdir(parents=True, exist_ok=True)
    out = []
    for pid in theme_ids(disc, contest):
        (FICHAS_CACHE / (pid.replace("/", "__") + ".md")).write_text(ficha(pid, contest), encoding="utf-8")
        sk = OUT_ROOT / SLUG.get(contest, contest.lower()) / f"{pid}.ficha.json"
        if not sk.exists():
            sk.parent.mkdir(parents=True, exist_ok=True)
            items = [{"n": it["n"], "secao": it["secao"], "obrigatoria": it["obrigatoria"], "texto": it["texto"],
                      "decisao": "", "onde": ""} for it in ficha_items(pid, contest)]
            sk.write_text(json.dumps({"tema": pid, "itens": len(items), "decisoes": items}, ensure_ascii=False, indent=1) + "\n",
                          encoding="utf-8")
        out.append(pid)
    return out


LEITOR_CACHE = Path(__file__).parent / ".cache" / "revisao" / "leitor"
QUESTOES_PDF = Path(__file__).parent / ".cache" / "acervo" / "questoes" / "_pdf.json"
READER_MIN = 0.85


def leitor_pack(pid: str, cap: int = 40, contest: str = "CBMPE_OFICIAL") -> dict:
    bank = {q["id"]: q for q in json.loads(QUESTOES_PDF.read_text(encoding="utf-8"))["questoes"]}
    ids: list[str] = []
    for sec in dict.fromkeys(it["secao"] for it in ficha_items(pid, contest)):
        f = ACERVO_DIR / f"{sec}.fixacao.json"
        if f.exists():
            ids += [x["id"] for x in json.loads(f.read_text(encoding="utf-8")).get("questoes", [])]
    qs = [bank[i] for i in dict.fromkeys(ids) if i in bank and not bank[i].get("temFigura") and bank[i].get("status") == "APPROVED"]
    if len(qs) > cap:  # amostra determinística espalhada pelas seções
        step = len(qs) / cap
        qs = [qs[int(k * step)] for k in range(cap)]
    LEITOR_CACHE.mkdir(parents=True, exist_ok=True)
    stem = pid.replace("/", "__")
    L = [f"# Leitor-teste — {pid}", "", f"{len(qs)} questões. Responda usando SÓ a página do tema.", ""]
    for k, q in enumerate(qs, 1):
        L += [f"## Q{k} · {q['id']}", ""]
        if q.get("textoBase"):
            L += ["Texto-base: " + " ".join(str(q["textoBase"]).split()), ""]
        L += [" ".join(q["enunciado"].split()), ""]
        for a in q.get("alternativas") or []:
            L.append(f"- {a['letra']}) {' '.join(a['texto'].split())}")
        if q.get("tipo") == "CERTO_ERRADO" and not q.get("alternativas"):
            L.append("- C) Certo\n- E) Errado")
        L.append("")
    (LEITOR_CACHE / f"{stem}.questoes.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    (LEITOR_CACHE / f"{stem}.gabarito.json").write_text(
        json.dumps({q["id"]: q["gabarito"] for q in qs}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return {"tema": pid, "questoes": len(qs), "arquivo": str(LEITOR_CACHE / f"{stem}.questoes.md")}


def leitor_corrigir(pid: str) -> dict:
    stem = pid.replace("/", "__")
    gab = json.loads((LEITOR_CACHE / f"{stem}.gabarito.json").read_text(encoding="utf-8"))
    rf = LEITOR_CACHE / f"{stem}.respostas.json"
    if not rf.exists():
        raise SystemExit(f"falta {rf}")
    r = json.loads(rf.read_text(encoding="utf-8"))
    resp = {x["id"]: x for x in r.get("respostas", [])}
    ok, falhas = 0, []
    for qid, g in gab.items():
        x = resp.get(qid)
        if x and x.get("respondivel") and str(x.get("resposta", "")).strip().upper()[:1] == str(g).strip().upper()[:1]:
            ok += 1
        else:
            falhas.append({"id": qid, "gabarito": g, "resposta": x and x.get("resposta"),
                           "respondivel": bool(x and x.get("respondivel")), "falta": x and x.get("falta")})
    abertas = [c for c in r.get("compreensao", []) if not c.get("resolvida")]
    taxa = ok / len(gab) if gab else 0
    return {"tema": pid, "questoes": len(gab), "certasPelaPagina": ok, "taxa": round(taxa, 3),
            "aprovado": taxa >= READER_MIN and not abertas, "duvidasAbertas": abertas, "falhas": falhas}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    o = sub.add_parser("orcamento")
    o.add_argument("--concurso", default="CBMPE_OFICIAL")
    o.add_argument("--paginas", type=float, default=DEFAULT_PAGES)
    f = sub.add_parser("ficha")
    f.add_argument("tema")
    f.add_argument("--concurso", default="CBMPE_OFICIAL")
    f.add_argument("--md")
    fs = sub.add_parser("fichas")
    fs.add_argument("disciplina")
    fs.add_argument("--concurso", default="CBMPE_OFICIAL")
    lt = sub.add_parser("leitor")
    lt.add_argument("tema")
    lt.add_argument("--max", type=int, default=40)
    lt.add_argument("--corrigir", action="store_true")
    lt.add_argument("--concurso", default="CBMPE_OFICIAL")
    a = ap.parse_args()
    if a.cmd == "leitor":
        r = leitor_corrigir(a.tema) if a.corrigir else leitor_pack(a.tema, a.max, a.concurso)
        print(json.dumps(r, ensure_ascii=False, indent=1))
        return
    if a.cmd == "fichas":
        for pid in write_fichas(a.disciplina, a.concurso):
            print(f"{pid}: {len(ficha_items(pid, a.concurso))} itens")
        return
    if a.cmd == "orcamento":
        b = budget(a.concurso, a.paginas)
        out = OUT_ROOT / SLUG.get(a.concurso, a.concurso.lower())
        out.mkdir(parents=True, exist_ok=True)
        (out / "_orcamento.json").write_text(json.dumps(b, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        (out / "_orcamento.md").write_text(budget_md(b), encoding="utf-8")
        print(f"{b['paginasLidas']:g} páginas lidas (~{b['horasLeitura']} h); necessárias ≈ {b['necessariasEstimadas']}; arquivo ~{b['paginasArquivo']:g} págs.")
        for d, v in b["disciplinas"].items():
            print(f"  {v['nome']:<24} {v['paginas']:>5g}  necessárias≈{v['necessarias']:<5g} q={v['questoes']:<3} a cobrir={v['cobrir']:<5} ×{v['fator']:g}")
        print(f"gravado em {out}/_orcamento.json e _orcamento.md")
    else:
        md = ficha(a.tema, a.concurso)
        if a.md:
            Path(a.md).write_text(md, encoding="utf-8")
            print(f"gravado em {a.md}")
        else:
            print(md)


if __name__ == "__main__":
    main()
