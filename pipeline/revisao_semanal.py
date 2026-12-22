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
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from acervo_lib import importance, load_index, read_section  # noqa: E402
from acervo_taxonomia import ACERVO_DIR  # noqa: E402
from config import CONTENT_DIR  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

OUT_ROOT = CONTENT_DIR / "revisao-semanal"
SLUG = {"CBMPE_OFICIAL": "cbmpe-oficial", "CBMPE_CFOA": "cbmpe-cfoa", "PMPE_OFICIAL": "pmpe-oficial",
        "CBMPE_SOLDADO": "cbmpe-soldado", "PMPE_SOLDADO": "pmpe-soldado", "PCPE_AGENTE": "pcpe-agente"}
MIN_PER_PAGE = 3.3  # leitura de revisão: mapa + cartões densos
DEFAULT_PAGES = 200  # páginas lidas por aluno (uma língua estrangeira), sem capa/como usar/roteiro/sumário
# total por concurso; CBMPE_CFOA = PROPOSTA de 14/12/2026: o menor total em que toda matéria recebe o necessário na
# densidade do CFO BM, com os temas reaproveitados presos às páginas de origem;
# aprovada pelo dono em 14/12/2026 ("Aprovo as 112")
# CFHP (Soldados, 21/12/2026): o dono aprovou ~125 (BM) e ~105 (PM) com os temas prontos reaproveitados inteiros
PAGES_BY_CONTEST = {"CBMPE_OFICIAL": 200.0, "CBMPE_CFOA": 112.0, "PMPE_OFICIAL": 205.0, "CBMPE_SOLDADO": 128.0, "PMPE_SOLDADO": 96.0, "PCPE_AGENTE": 180.0}  # PCPE (22/12/2026): proposta, sem aprovação do dono (175,98 lidas depois dos cortes da auditoria); CFHP BM: dono aceitou 134 lidas (21/12/2026); 128 e 96 depois dos cortes da auditoria do CFHP (21/12)
CAPACITY = 50  # conceitos por página no padrão de suficiência (medido na amostra; ver CALIBRATION)
CALIBRATION = {"tema": "direito-administrativo/atos-administrativos", "conceitos": 200, "paginas": 4.03, "conceitosPorPagina": 49.6}
CONDENSE_MAX = 0.35  # teto: o PDF não passa de 35% das palavras das seções-fonte da disciplina
WORDS_PER_PAGE = 600  # palavras por página A4 no estilo da amostra
OPTIONAL_SHARE = 0.35  # fração dos conceitos das seções não obrigatórias que entra no peso
FRONT_PAGES = 6  # capa, como usar, roteiro dos 7 dias, sumário (aprox.)
W_QUESTIONS, W_CONCEPTS = 0.55, 0.45
W_THEME_INC, W_THEME_CONC = 0.6, 0.4
THEME_FIXED = 0.4  # mapa do tema
FLOOR_PAGES = 9.0  # piso no total de 200 páginas (CFO BM); escala com o total (FLOOR_SHARE)
FLOOR_SHARE = FLOOR_PAGES / DEFAULT_PAGES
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
    # CFOA (14/12/2026)
    "direito-processual-penal-militar": ("lei seca", 1.10, "procedimento em sequência, prazos, competências e exceções do CPPM em quadro"),
    "direitos-humanos": ("lei seca + doutrina", 1.05, "tratados com ano, estrutura e artigos-chave; gerações e características em quadro"),
    "administracao": ("teoria e autores", 0.95, "autor → ideia central em quadro; modelos comparados lado a lado"),
    "raciocinio-logico": ("exatas", 1.10, "regra ou tabela + quando usar + exemplo resolvido curto"),
    # CFO PM (19/12/2026)
    "direito-penal": ("lei seca + doutrina", 1.10, "institutos com a diferença entre si, tipos penais com núcleo, pena e exceção"),
    "direito-processual-penal": ("lei seca + doutrina", 1.10, "procedimentos em sequência, prazos, competências e recursos em quadro"),
    "direitos-garantias": ("lei seca", 1.10, "tratado ou lei com ano, o que define, direitos-chave, órgão e prazos em quadro"),
    # CFHP (21/12/2026)
    "historia-pe": ("descritiva", 0.95, "fatos com data, lugar, protagonistas, causa e consequência; linha do tempo e quadros comparativos"),
    "atualidades": ("descritiva", 0.95, "fato com data, atores, números e por que importa; quadros comparativos"),
    "dh-legislacao-extravagante": ("lei seca", 1.10, "lei com ano, o que define, condutas e penas, prazos e atuação policial em quadro"),
    # Agente PCPE (22/12/2026)
    "contabilidade-geral": ("exatas + normas", 1.10, "conceito + lançamento (débito/crédito) com exemplo numérico curto; estruturas e grupos em quadro; CPC com o que define"),
    "legislacao-pcpe": ("lei seca", 1.15, "prazos, competências, penas disciplinares e requisitos em quadro; artigo sempre com o de quê"),
    "legislacao-penal-especial": ("lei seca", 1.10, "lei com ano, condutas, penas, regras processuais e exceções em quadro"),
}
NAMES = {
    "legislacoes-pe": "Legislações PE", "direito-constitucional": "Direito Constitucional",
    "direito-administrativo": "Direito Administrativo", "direito-penal-militar": "Direito Penal Militar",
    "lingua-portuguesa": "Língua Portuguesa", "informatica": "Informática", "matematica": "Matemática",
    "estatistica": "Estatística", "fisica": "Física", "quimica": "Química", "biologia": "Biologia",
    "lingua-inglesa": "Língua Inglesa", "lingua-espanhola": "Língua Espanhola",
    "direito-processual-penal-militar": "Direito Processual Penal Militar", "direitos-humanos": "Direitos Humanos",
    "administracao": "Administração", "raciocinio-logico": "Raciocínio Lógico",
    "direito-penal": "Direito Penal", "direito-processual-penal": "Direito Processual Penal",
    "direitos-garantias": "Direitos e Garantias Fundamentais",
    "historia-pe": "História de Pernambuco", "atualidades": "Atualidades",
    "dh-legislacao-extravagante": "Direitos Humanos e Legislação Extravagante",
    "contabilidade-geral": "Contabilidade Geral", "legislacao-pcpe": "Legislação Estadual",
    "legislacao-penal-especial": "Legislação Penal Extravagante",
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

TEMAS_FILE = "_temas.json"
REVISAO_QUESTOES = Path(__file__).parent / ".cache" / "revisao" / "questoes"  # web/scripts/revisao-questoes.ts


def temas_spec(contest: str) -> dict | None:
    """_temas.json: lista própria de temas do concurso cujo edital não está (todo) no acervo de seções (CFO PM: o edital
    oficial cobra Direito Penal, Processo Penal e tratados que o acervo não tem). Cada tema é reaproveitado de outro
    concurso ("reuso": {"concurso", "tema"}) ou novo, com "secoes": id de seção do acervo, "resumo:<trecho>" (resumo
    analítico nosso) ou {"id": "lei:<nome>", "titulo", "itens": [...], "peso", "obrigatoria"} (texto legal do cache)."""
    f = contest_dir(contest) / TEMAS_FILE
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else None


@lru_cache(maxsize=None)
def summary_body(trecho: str) -> tuple[str, str]:
    """(título, texto) do resumo analítico de um trecho."""
    f = CONTENT_DIR / "summaries" / f"{trecho.rsplit('/', 1)[0]}.json"
    s = next((s for s in json.loads(f.read_text(encoding="utf-8"))["segments"] if s["id"] == trecho), None)
    if not s:
        raise SystemExit(f"resumo:{trecho}: trecho sem resumo em {f}")
    return s["fingerprint"]["startTopic"], s["analytic"]


def source_items(sec: dict) -> tuple[list[str], list[str], str]:
    """(linhas do mapa, itens para fixar, texto-fonte) de uma seção do tema, seja qual for a fonte."""
    sid = sec["id"]
    if sid.startswith("lei:"):
        return [], list(sec["itens"]), ""
    if sid.startswith("resumo:"):
        body = summary_body(sid[len("resumo:"):])[1]
        heads = [h.strip() for h in re.findall(r"(?m)^### (.+)$", body) if h.strip() != "Para fixar"]
        return heads, para_fixar(body), body
    rs = read_section(sid)
    body = rs[1] if rs else ""
    return mapa_linhas(body), para_fixar(body), body


def law_concepts(item: str) -> int:
    """Conceitos reunidos num item de `lei:`: ele descreve um ponto do edital inteiro, não uma proposição como o "Para
    fixar"; cada parte separada por ponto e vírgula, vírgula, dois-pontos ou × conta um conceito."""
    return len([p for p in re.split(r"[;,:×]", re.sub(r"\([^)]*\)", "", item)) if p.strip()])


def own_data(contest: str, spec: dict) -> dict:
    """contest_data a partir do _temas.json. Incidência das seções novas: questões da disciplina na prova × parcela do peso;
    peso = `expected` do trecho no concurso indicado em "pesoDe" (resumo) ou o declarado (lei). Obrigatória = nota ≥ 50
    (percentil do peso entre as seções novas da disciplina) ou declarada."""
    contests = json.loads((CONTENT_DIR / "contests.json").read_text(encoding="utf-8"))
    exam = {**contests[contest]["exam"], **spec.get("questoes", {})}
    imp, idx = importance(), load_index()
    themes = []
    for k, t in enumerate(spec["temas"]):
        disc, secs = t["id"].split("/")[0], []
        for raw in t.get("secoes", []):
            s = {"id": raw} if isinstance(raw, str) else dict(raw)
            sid = s["id"]
            mapa, fix, body = source_items(s)
            tre = [sid[len("resumo:"):]] if sid.startswith("resumo:") else idx.get(sid, {}).get("trechos", [])
            exp = lambda c: sum((imp.get(x, {}).get("contests", {}).get(c, {}).get("expected") or 0) for x in tre)  # noqa: E731
            base = exp(contest) or exp(spec.get("pesoDe", ""))
            s.update(titulo=s.get("titulo") or (summary_body(tre[0])[0] if sid.startswith("resumo:") else idx.get(sid, {}).get("titulo", sid)),
                     trechos=tre, fixar=sum(map(law_concepts, fix)) if sid.startswith("lei:") else len(fix), mapa=len(mapa),
                     palavras=len(body.split()), peso=float(s.get("peso") or base or 0))
            secs.append(s)
        themes.append({"id": t["id"], "disciplina": disc, "titulo": t.get("titulo", t["id"]), "ordem": k, "secoes": secs,
                       "reuso": t.get("reuso"), "questoesExtra": t.get("questoes", {})})
    by_disc: dict[str, list[dict]] = defaultdict(list)
    for th in themes:
        by_disc[th["disciplina"]] += th["secoes"]
    for disc, secs in by_disc.items():
        known = [s["peso"] for s in secs if s["peso"]]
        mean = sum(known) / len(known) if known else 1.0
        for s in secs:
            s["peso"] = s["peso"] or mean
        tot = sum(s["peso"] for s in secs) or 1.0
        rank = sorted(s["peso"] for s in secs)
        for s in secs:
            s["incidencia"] = round(exam.get(disc, 0) * s["peso"] / tot, 4)
            s["score"] = max(1, round(100 * sum(x <= s["peso"] for x in rank) / len(rank)))
            if "obrigatoria" in s:
                s["score"] = max(s["score"], MANDATORY_SCORE) if s["obrigatoria"] else min(s["score"], MANDATORY_SCORE - 1)
    return {"themes": themes, "exam": exam, "total": contests[contest]["totalQuestions"]}


def contest_data(contest: str) -> dict:
    spec = temas_spec(contest)
    if spec:
        return own_data(contest, spec)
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


# ---------------------------------------------------------------- reaproveitamento entre concursos

REUSE_FILE = "_reuso.json"
REUSE_CEIL = 1.8  # teto dos temas novos num concurso com reaproveitamento (× o necessário na densidade de referência)


def contest_dir(contest: str) -> Path:
    return OUT_ROOT / SLUG.get(contest, contest.lower())


def reuse(contest: str) -> dict[str, str]:
    """{tema: concurso de origem} dos temas reaproveitados de outro concurso (_reuso.json): o tema tem exatamente as
    mesmas seções lá, já passou pelo leitor-teste e é lido da pasta de origem (sem cópia: a correção vale para os dois)."""
    spec = temas_spec(contest)
    if spec:
        return {t["id"]: t["reuso"]["concurso"] for t in spec["temas"] if t.get("reuso")}
    f = contest_dir(contest) / REUSE_FILE
    if not f.exists():
        return {}
    r = json.loads(f.read_text(encoding="utf-8"))
    return {t: r["origem"] for t in r.get("temas", [])}


def theme_file(contest: str, tid: str, ext: str = ".md") -> Path:
    """Arquivo do tema no concurso; tema reaproveitado sem arquivo próprio vem da pasta do concurso de origem."""
    own = contest_dir(contest) / f"{tid}{ext}"
    origin = reuse(contest).get(tid)
    if own.exists() or not origin:
        return own
    spec = temas_spec(contest)  # no _temas.json o tema pode ter outro id na origem (ex.: ECA em Direitos e Garantias)
    src = next((t["reuso"].get("tema", tid) for t in spec["temas"] if t["id"] == tid), tid) if spec else tid
    return theme_file(origin, src, ext)


def write_reuse(contest: str, origin: str) -> dict:
    """Temas do concurso com o MESMO id (= mesmas seções no _pdfs.json) e texto pronto no concurso de origem."""
    mine = [t["id"] for t in contest_data(contest)["themes"]]
    theirs = {t["id"] for t in contest_data(origin)["themes"]}
    temas = [t for t in mine if t in theirs and (contest_dir(origin) / f"{t}.md").exists()]
    out = {"origem": origin, "geradoEm": date.today().isoformat(),
           "regra": "mesmo id de tema = mesmas seções do acervo; texto aprovado no leitor-teste do concurso de origem",
           "temas": temas}
    contest_dir(contest).mkdir(parents=True, exist_ok=True)
    (contest_dir(contest) / REUSE_FILE).write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return out


def reused_pages(contest: str) -> dict[str, float]:
    """Páginas fixas dos temas reaproveitados = o orçamento com que foram escritos (front matter `paginas`)."""
    from validate_material import parse_front_matter
    out = {}
    for tid in reuse(contest):
        f = theme_file(contest, tid)
        if not f.exists():  # tema ainda em escrita no concurso de origem: vale o orçamento gravado lá
            out[tid] = origin_budget(reuse(contest)[tid], f)
            continue
        meta, _, _ = parse_front_matter(f.read_text(encoding="utf-8").replace("\r\n", "\n"))
        out[tid] = float(meta.get("paginas") or 0)
    return out


def origin_budget(origin: str, f: Path) -> float:
    """Páginas do tema no _orcamento.json do concurso de origem (o arquivo do tema ainda não existe)."""
    tid = "/".join(f.with_suffix("").parts[-2:])
    orc = json.loads((contest_dir(origin) / "_orcamento.json").read_text(encoding="utf-8"))
    for d in orc["disciplinas"].values():
        for t in d.get("temas_orc", []):
            if t["id"] == tid:
                return float(t["paginas"])
    raise SystemExit(f"{tid}: sem arquivo e sem orçamento em {origin}")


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
        if not free_w:  # todos presos: a sobra vai, pelo peso, por cima do piso de quem ainda não está no teto
            free_w = {k: weights[k] for k in weights if k not in hi or out[k] < hi[k]}
            extra = left
            left += sum(out[k] for k in free_w)
            sw = sum(free_w.values()) or 1.0
            raw = {k: out[k] + extra * w / sw for k, w in free_w.items()}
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


def budget(contest: str = "CBMPE_OFICIAL", pages: float | None = None) -> dict:
    pages = pages or PAGES_BY_CONTEST.get(contest, DEFAULT_PAGES)
    floor_pages = round(FLOOR_SHARE * pages * 2) / 2
    fixed = reused_pages(contest)
    data = contest_data(contest)
    by_disc: dict[str, list[dict]] = defaultdict(list)
    for th in data["themes"]:
        by_disc[th["disciplina"]].append(th)
    own = temas_spec(contest) is not None
    # no _temas.json o reaproveitado vem sem seções: as páginas de origem dão os conceitos (capacidade de referência)
    whole = {d: round(sum(fixed[t["id"]] for t in ths), 2) for d, ths in by_disc.items() if own and all(t["id"] in fixed for t in ths)}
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
        if own:
            fx = sum(fixed.get(t["id"], 0) for t in ths)
            novos = [t for t in ths if t["id"] not in fixed]
            cfx = sum(max(fixed[t["id"]] - THEME_FIXED, 0) for t in ths if t["id"] in fixed) * CAPACITY / NATURE[d][1]
            disc[d].update(cobrir=round(cob + cfx), conceitos=disc[d]["conceitos"] + round(cfx), teto=999.0, paginasReaproveitadas=round(fx, 2),
                           necessarias=round(fx + cob * NATURE[d][1] / CAPACITY + THEME_FIXED * len(novos), 1))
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
    # Concurso com temas reaproveitados: a disciplina recebe ao menos as páginas reaproveitadas + o necessário dos temas
    # novos na densidade de referência (CAPACITY) e no máximo REUSE_CEIL × esse necessário; sem reaproveitamento, a regra
    # de sempre (piso geral e teto de condensação).
    def need(s: str) -> float:
        ds = langs if s == "lingua-estrangeira" else [s]
        return max(sum(fixed[t["id"]] if t["id"] in fixed else
                       sum(cover_weight(x) for x in t["secoes"]) * NATURE[d][1] / CAPACITY + THEME_FIXED for t in by_disc[d])
                   for d in ds)

    def floor_of(s: str) -> float:
        return max(floor_pages, math.ceil(need(s) * 2) / 2) if fixed else floor_pages

    def ceil_of(s: str) -> float:
        if not fixed:
            return val(s, "teto")
        ds = langs if s == "lingua-estrangeira" else [s]
        fx = max(sum(fixed.get(t["id"], 0) for t in by_disc[d]) for d in ds)
        return max(floor_of(s), min(val(s, "teto"), math.floor((fx + (need(s) - fx) * REUSE_CEIL) * 2) / 2))
    # disciplina toda reaproveitada (_temas.json) fica com as páginas de origem, fora do rateio; o resto divide o que sobra
    prontas = {s: max(whole[d] for d in (langs if s == "lingua-estrangeira" else [s])) for s in slots
               if all(d in whole for d in (langs if s == "lingua-estrangeira" else [s]))}
    livres = [s for s in slots if s not in prontas]
    if own:  # sem piso geral: a disciplina recebe ao menos o reaproveitado + o necessário dos temas novos
        floor_pages = 0.0
    resto = round((pages - sum(prontas.values())) * 2) / 2
    alloc = {**prontas, **allocate({s: weights[s] for s in livres}, resto, 0.5, {s: floor_of(s) for s in livres}, {s: ceil_of(s) for s in livres})}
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
                           "temas_orc": themes_for(by_disc[d], contest, d, calc[s], p, fixed)}
    lidas = sum(v["paginas"] for d, v in out_disc.items() if d != "lingua-espanhola")
    nec = sum(v["necessarias"] for d, v in out_disc.items() if d != "lingua-espanhola")
    arquivo = sum(v["paginas"] for v in out_disc.values()) + FRONT_PAGES
    return {"concurso": contest, "geradoEm": date.today().isoformat(), "paginasLidas": lidas, "paginasArquivo": arquivo,
            "horasLeitura": round(lidas * MIN_PER_PAGE / 60, 1), "minPorPagina": MIN_PER_PAGE, "necessariasEstimadas": round(nec),
            "calibracao": CALIBRATION, "reaproveitados": {t: {"origem": o, "paginas": fixed[t]} for t, o in reuse(contest).items()},
            "regras": {"pesoQuestoes": W_QUESTIONS, "pesoConceitos": W_CONCEPTS, "fracaoNaoObrigatoria": OPTIONAL_SHARE,
                       "capacidadeConceitosPorPagina": CAPACITY, "temaIncidencia": W_THEME_INC, "temaConceitos": W_THEME_CONC,
                       "mapaDoTema": THEME_FIXED, "pisoDisciplina": floor_pages, "tetoCondensacao": CONDENSE_MAX, "palavrasPorPagina": WORDS_PER_PAGE, "secaoObrigatoria": MANDATORY_SCORE},
            "disciplinas": dict(sorted(out_disc.items(), key=lambda kv: -kv[1]["paginas"]))}


def budget_themes(ths: list[dict], pages: float, fixed: dict[str, float] | None = None) -> list[dict]:
    """Reparte as páginas da disciplina entre os temas; os reaproveitados (`fixed`) mantêm as páginas de origem e os
    demais dividem o resto pela regra de sempre."""
    fixed = {t["id"]: fixed[t["id"]] for t in ths if fixed and t["id"] in fixed}
    pages_free = pages - sum(fixed.values())
    all_ths, ths = ths, [t for t in ths if t["id"] not in fixed]
    inc_t = sum(s["incidencia"] for th in ths for s in th["secoes"]) or 1.0
    cob_t = sum(cover_weight(s) for th in ths for s in th["secoes"]) or 1.0
    w = {}
    for th in ths:
        inc = sum(s["incidencia"] for s in th["secoes"])
        cob = sum(cover_weight(s) for s in th["secoes"])
        w[th["id"]] = W_THEME_INC * inc / inc_t + W_THEME_CONC * cob / cob_t
    free = max(pages_free - THEME_FIXED * len(ths), 0.5 * len(ths))
    al = allocate(w, free * 2, 0.5) if ths else {}  # meias páginas sobre o dobro = quartos de página
    out = []
    for th in sorted(all_ths, key=lambda t: t["ordem"]):
        inc = sum(s["incidencia"] for s in th["secoes"])
        cob = sum(cover_weight(s) for s in th["secoes"])
        con = sum(s["fixar"] + s["mapa"] for s in th["secoes"])
        p = fixed[th["id"]] if th["id"] in fixed else round(THEME_FIXED + al[th["id"]] / 2, 2)
        out.append({"id": th["id"], "titulo": th["titulo"], "paginas": p, "incidencia": round(inc, 3),
                    "parcelaIncidencia": round(inc / inc_t, 3), "conceitos": con, "cobrir": round(cob),
                    "parcelaCobrir": round(cob / cob_t, 3), "secoes": len(th["secoes"]),
                    "obrigatorias": [s["id"] for s in th["secoes"] if s["score"] >= MANDATORY_SCORE],
                    "cobrirPorPagina": round(cob / p, 1) if p else None, **({"reaproveitado": True} if th["id"] in fixed else {})})
    diff = round(pages - sum(t["paginas"] for t in out), 2)  # sobra do arredondamento em quartos
    novos = [t for t in out if not t.get("reaproveitado")]
    if diff and novos:
        big = max(novos, key=lambda t: t["paginas"])
        big["paginas"] = round(big["paginas"] + diff, 2)
    return out


def themes_for(ths: list[dict], contest: str, disc: str, calculated: float, final: float,
               fixed: dict[str, float] | None = None) -> list[dict]:
    """Disciplina remanejada SEM ajuste de tema: os temas são repartidos de novo sobre o total final (temas ainda não
    escritos). Com ajuste de tema: parte do cálculo original e os deltas dos temas somam o remanejamento."""
    f = OUT_ROOT / SLUG.get(contest, contest.lower()) / "_ajustes.json"
    has_theme = f.exists() and any(t.split("/")[0] == disc for t in json.loads(f.read_text(encoding="utf-8")).get("temas", {}))
    if final != calculated and not has_theme:
        return budget_themes(ths, final, fixed)
    return apply_adjustments(budget_themes(ths, calculated, fixed), contest, disc, round(final - calculated, 2))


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
    if any(v["vaga"] == "lingua-estrangeira" for v in b["disciplinas"].values()):
        L += ["", "*Língua Inglesa e Língua Espanhola dividem uma vaga (o aluno lê só a sua); a vaga usa a mais exigente das duas.*"]
    L.append("")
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
        mapa, fix, body = source_items(s)
        tag = " · **OBRIGATÓRIA**" if s["score"] >= MANDATORY_SCORE else ""
        L += [f"## {s['titulo']} (`{s['id']}`)", "",
              f"Nota {s['score']} · incidência {s['incidencia']:.3f} questão · {s['palavras']} palavras{tag}", ""]
        bc = banca(body)
        if bc:
            L += ["**Como a banca cobra:** " + " ".join(bc.split()), ""]
        L.append("**Mapa da seção**")
        for m in mapa:
            n += 1
            L.append(f"- [F{n}] {m}")
        L.append("")
        L.append("**Para fixar**")
        for f in fix:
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
        mapa, fix, _ = source_items(s)
        for tipo, items in (("mapa", mapa), ("fixar", fix)):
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
    for pid in [t for t in theme_ids(disc, contest) if t not in reuse(contest)]:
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


def own_questions(pid: str, contest: str, cap: int, seen: set[str]) -> list[dict]:
    """Questões do banco de um tema do _temas.json: as dos trechos dos resumos e as de "questoes" ({"trechos": [...],
    "regex": "..."}); múltipla escolha real antes (AOCP primeiro), no máximo ceil(cap / fontes) + 1 por trecho."""
    th = next(t for t in contest_data(contest)["themes"] if t["id"] == pid)
    extra = th.get("questoesExtra") or {}
    tre = [s["id"][len("resumo:"):] for s in th["secoes"] if s["id"].startswith("resumo:")] + extra.get("trechos", [])
    rx = re.compile(extra["regex"], re.I) if extra.get("regex") else None
    fora = set(extra.get("fora", []))  # questões de outro assunto que o trecho ou a regex puxou
    pool = []
    for f in sorted(REVISAO_QUESTOES.glob("*.json")):
        pool += json.loads(f.read_text(encoding="utf-8"))
    def rank(q: dict) -> tuple:
        b = q["banca"].upper()
        return (2 if "MENTORIA" in b else 0 if "AOCP" in b else 1, q["tipo"] != "MULTIPLA_ESCOLHA", -(q["ano"] or 0), q["id"])
    groups: dict[str, list[dict]] = defaultdict(list)
    for q in pool:
        if q["temFigura"] or q["id"] in seen or q["id"] in fora:
            continue
        if q["trecho"] in tre:
            groups[q["trecho"]].append(q)
        elif rx and rx.search(" ".join([q["enunciado"], q["textoBase"] or "", q["assunto"] or ""])):
            groups["regex"].append(q)
    per = math.ceil(cap / max(len(groups), 1)) + 1
    return [q for g in sorted(groups) for q in sorted(groups[g], key=rank)[:per * (3 if g == "regex" else 1)]]


def leitor_pack(pid: str, cap: int = 40, contest: str = "CBMPE_OFICIAL") -> dict:
    bank = {q["id"]: q for q in json.loads(QUESTOES_PDF.read_text(encoding="utf-8"))["questoes"]}
    ids: list[str] = []
    for sec in dict.fromkeys(it["secao"] for it in ficha_items(pid, contest)):
        f = ACERVO_DIR / f"{sec}.fixacao.json"
        if f.exists():
            ids += [x["id"] for x in json.loads(f.read_text(encoding="utf-8")).get("questoes", [])]
    qs = [bank[i] for i in dict.fromkeys(ids) if i in bank and not bank[i].get("temFigura") and bank[i].get("status") == "APPROVED"]
    if temas_spec(contest):
        qs += own_questions(pid, contest, cap, {q["id"] for q in qs})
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
    # questão de outro assunto que o trecho ou a regex puxou (o leitor marca "foraDoTema"): sai da nota (anexo do CFHP)
    fora = [q for q in gab if (resp.get(q) or {}).get("foraDoTema")]
    gab = {q: g for q, g in gab.items() if q not in fora}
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
    return {"tema": pid, "questoes": len(gab), "foraDoTema": fora, "certasPelaPagina": ok, "taxa": round(taxa, 3),
            "aprovado": taxa >= READER_MIN and not abertas, "duvidasAbertas": abertas, "falhas": falhas}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    o = sub.add_parser("orcamento")
    o.add_argument("--concurso", default="CBMPE_OFICIAL")
    o.add_argument("--paginas", type=float, default=None, help="total de páginas lidas (padrão: PAGES_BY_CONTEST)")
    ru = sub.add_parser("reuso", help="grava _reuso.json: temas com as mesmas seções e texto pronto em outro concurso")
    ru.add_argument("--concurso", required=True)
    ru.add_argument("--de", default="CBMPE_OFICIAL")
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
    if a.cmd == "reuso":
        r = write_reuse(a.concurso, a.de)
        print(f"{len(r['temas'])} temas reaproveitados de {a.de}:")
        for t in r["temas"]:
            print("  " + t)
        return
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
