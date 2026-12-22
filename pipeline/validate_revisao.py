"""Valida o conteúdo do PDF de revisão semanal (content/revisao-semanal/<concurso>/<disc>/<tema>.md + .ficha.json).

Confere, por tema:
  - front matter: tema, titulo, disciplina, paginas (= orçamento do tema em _orcamento.json) e secoes (= seções do tema);
  - estrutura: bloco ```mapa com nó central, cartões numerados, no máximo um FOCO, "Não confunda" presente,
    referências do mapa ("→ 3–6") apontando para cartões que existem e cobrindo todos os cartões;
  - neutralidade: nada de plano, atividade, "Meus resumos", aula/página do material-base, remissão ("ver cartão",
    "como vimos"), emoji;
  - completude: proposição sem sujeito ("Prazo: 5."), mnemônico (==SIGLA==) sem desdobramento no mesmo bloco,
    quadro com uma coluna só;
  - ficha (.ficha.json): mesmos itens da ficha atual (número e texto), decisão para 100% dos itens, OMITIDO proibido em
    seção obrigatória (nota ≥ 50), FUNDIDO aponta para outro item e INCLUIDO diz onde (cartão N, quadro, mapa, nc);
  - tamanho: medida do último lote (material-pdf/revisao/_medidas/*.json) contra o orçamento: ERRO acima de 110%,
    AVISO abaixo de 75% (folga sem uso) ou sem medida.

Uso:  python pipeline/validate_revisao.py <disc>[/<tema>] [...] [--concurso CBMPE_OFICIAL]
      python pipeline/validate_revisao.py --all
      Código de saída 1 quando há ERRO.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build_revisao import CONTENT, SLUG, RevisaoError, load_medidas, load_theme  # noqa: E402
from revisao_semanal import reuse, temas_spec, theme_file  # noqa: E402
from revisao_semanal import DECISOES, ficha_items, theme_ids  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

OVER, UNDER = 1.10, 0.75
FORBIDDEN = [
    (r"\bMeus resumos\b", "menciona 'Meus resumos'"),
    (r"\b(plano de estudos?|seu planejamento|planejamento de estudos|sua atividade|atividades? do plano|caderno de questões)\b", "menciona o plano/atividades"),
    (r"\bEstrat[ée]gia\b", "menciona o material-base"),
    (r"\b[Aa]ula \d+|\bp[áa]gs?\.\s*\d+|\bp[áa]ginas? \d+", "cita aula/página de material"),
    (r"\bmaterial[- ]base\b|\bcurso principal\b", "menciona o material-base"),
    (r"\b(ver|veja|vide) (o )?(cartão|quadro|tema|seção|item)\b|\bcomo (já )?vimos\b|\bvisto (acima|antes)\b",
     "remissão (o cartão deve se bastar)"),
    (r"\bfixação\b|\bresumo analítico\b|\bbizu\b", "menciona outro produto do site"),
]
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-⛿✀-➿\U0001F000-\U0001F2FF]")
WARN_PATTERNS = [
    (r"\b(Instituto )?AOCP\b|\bCBMPE\b|\bCFO\b|\bCebraspe\b|\bCESPE\b|\bPCPE\b|\bPMPE\b", "cita banca/concurso (o PDF deve servir sem contexto; confira)"),
]
ORPHAN = re.compile(r"(?m)^\s*[-*]?\s*\*?\*?[A-ZÁ-Úa-zá-ú ]{2,30}\*?\*?:\s*\**\d+[\w%]*\**\.?\s*$")


def strip_fm(text: str) -> str:
    return re.sub(r"(?s)^---\n.*?\n---\n", "", text.replace("\r\n", "\n"), count=1)


def ref_numbers(spec: str) -> set[int]:
    out: set[int] = set()
    for part in re.split(r"[,;]", spec):
        part = part.strip()
        m = re.match(r"^(\d+)\s*[–-]\s*(\d+)$", part)
        if m:
            out |= set(range(int(m.group(1)), int(m.group(2)) + 1))
        elif part.isdigit():
            out.add(int(part))
    return out


def budget_for(contest: str, tid: str) -> float | None:
    f = CONTENT / SLUG.get(contest, contest.lower()) / "_orcamento.json"
    if not f.exists():
        return None
    b = json.loads(f.read_text(encoding="utf-8"))
    disc = tid.split("/")[0]
    t = next((t for t in b["disciplinas"].get(disc, {}).get("temas_orc", []) if t["id"] == tid), None)
    return t["paginas"] if t else None


def variant_origin(contest: str, tid: str) -> tuple[str, str] | None:
    """Variante própria de um tema reaproveitado: o concurso tem arquivo com o mesmo id do tema do _temas.json/_reuso.json
    (corte ou troca de cartões só para ele, sem mexer na origem, que serve aos PDFs já publicados). Seções e ficha são as
    da origem; devolve (concurso, tema) de origem, já resolvido até o arquivo com seções."""
    origin = reuse(contest).get(tid)
    if not origin or not (CONTENT / SLUG.get(contest, contest.lower()) / f"{tid}.md").exists():
        return None
    spec = temas_spec(contest)
    otid = next((t["reuso"].get("tema", tid) for t in spec["temas"] if t["id"] == tid), tid) if spec else tid
    while otid in reuse(origin) and not (CONTENT / SLUG.get(origin, origin.lower()) / f"{otid}.md").exists():
        nxt = reuse(origin)[otid]
        sp = temas_spec(origin)
        otid = next((t["reuso"].get("tema", otid) for t in sp["temas"] if t["id"] == otid), otid) if sp else otid
        origin = nxt
    return origin, otid


def check_ficha(contest: str, tid: str, cards: int) -> tuple[list[str], list[str], dict]:
    errs, warns = [], []
    f = CONTENT / SLUG.get(contest, contest.lower()) / f"{tid}.ficha.json"
    if not f.exists():
        return [f"falta {f.name} (rode revisao_semanal.py fichas {tid.split('/')[0]}; variante: copie a ficha da origem e ajuste)"], [], {}
    data = json.loads(f.read_text(encoding="utf-8"))
    vo = variant_origin(contest, tid)
    current = ficha_items(vo[1], vo[0]) if vo else ficha_items(tid, contest)
    dec = data.get("decisoes", [])
    if len(dec) != len(current):
        errs.append(f"ficha com {len(dec)} itens; a ficha atual tem {len(current)} (refaça o esqueleto e as decisões)")
        return errs, warns, {}
    nums = {d["n"] for d in dec}
    count = {k: 0 for k in DECISOES}
    for d, c in zip(dec, current):
        n = c["n"]
        if d.get("n") != n or (d.get("texto") or "").strip() != c["texto"].strip():
            errs.append(f"{n}: texto/número diferente da ficha atual")
            continue
        k = (d.get("decisao") or "").strip().upper().replace("Í", "I")
        if k not in DECISOES:
            errs.append(f"{n}: sem decisão (INCLUIDO, FUNDIDO ou OMITIDO)")
            continue
        count[k] += 1
        onde = str(d.get("onde") or "").strip()
        if k == "OMITIDO":
            if c["obrigatoria"] and vo and "fora do edital" in onde.lower():
                # variante: a seção é obrigatória no concurso de origem, mas o cartão saiu por estar fora do edital deste
                warns.append(f"{n}: OMITIDO na variante, fora do edital ({c['secao']})")
            elif c["obrigatoria"]:
                errs.append(f"{n}: OMITIDO em seção obrigatória ({c['secao']})")
            if len(onde) < 8:
                errs.append(f"{n}: OMITIDO sem motivo em 'onde'")
        elif k == "FUNDIDO":
            alvo = re.findall(r"F\d+", onde)
            if not alvo or any(a not in nums or a == n for a in alvo):
                errs.append(f"{n}: FUNDIDO deve apontar outro item (ex.: 'F12'), veio {onde!r}")
        else:
            nn = [int(x) for x in re.findall(r"\b(?:cartão|cartao|c)\s*(\d+)", onde, re.I)]
            if not nn and not re.search(r"quadro|mapa|nc|não confunda|foco", onde, re.I):
                errs.append(f"{n}: INCLUIDO sem dizer onde (cartão N, quadro, mapa, nc), veio {onde!r}")
            for x in nn:
                if x < 1 or x > cards:
                    errs.append(f"{n}: aponta o cartão {x}, mas o tema tem {cards}")
    return errs, warns, count


def validate_theme(contest: str, tid: str) -> tuple[list[str], list[str], dict]:
    errs: list[str] = []
    warns: list[str] = []
    try:
        th = load_theme(contest, tid)
    except RevisaoError as e:
        return [str(e)], [], {}
    errs += th.errors
    meta, body = th.meta, strip_fm(theme_file(contest, tid).read_text(encoding="utf-8"))
    for k in ("tema", "titulo", "disciplina", "paginas", "secoes"):
        if k not in meta:
            errs.append(f"front matter sem '{k}'")
    vo = variant_origin(contest, tid)
    if meta.get("tema") and meta["tema"] not in (tid, vo and vo[1]):
        errs.append(f"tema no front matter ({meta['tema']}) difere do arquivo ({tid})")
    orc = budget_for(contest, tid)
    if orc is not None and meta.get("paginas") != orc:
        errs.append(f"paginas = {meta.get('paginas')} no front matter; o orçamento do tema é {orc}")
    want = {it["secao"] for it in (ficha_items(vo[1], vo[0]) if vo else ficha_items(tid, contest))}
    if meta.get("secoes") is not None and set(meta["secoes"]) != want:
        falta, sobra = sorted(want - set(meta["secoes"])), sorted(set(meta["secoes"]) - want)
        errs.append(f"secoes difere do tema (falta {falta}, sobra {sobra})")

    # mapa → cartões
    m = re.search(r"(?ms)^```mapa\n(.*?)^```\s*$", body)
    if m:
        refs: set[int] = set()
        for ln in m.group(1).splitlines():
            mm = re.match(r"^-\s+.*?→\s*(.+)$", ln)
            if mm:
                refs |= ref_numbers(re.sub(r"\s!\w+", "", mm.group(1)))
        bad = sorted(x for x in refs if x < 1 or x > th.cards)
        if bad:
            errs.append(f"mapa aponta cartões inexistentes: {bad} (o tema tem {th.cards})")
        sem = sorted(set(range(1, th.cards + 1)) - refs)
        if sem:
            warns.append(f"cartões fora do mapa: {sem}")
    for mm in re.finditer(r"(?m)^### (\d+)[.)]\s", body):  # a montagem já numera (auditoria do PCPE, 22/12/2026)
        errs.append(f"título de cartão com número próprio (sai \"{mm.group(1)} {mm.group(1)}.\" no PDF): “{mm.group(0).strip()}”")
    if not re.search(r"(?m)^### Não confunda\s*$", body):
        errs.append("falta '### Não confunda'")
    if th.cards < 3:
        errs.append(f"só {th.cards} cartões")

    # neutralidade e forma
    for rx, msg in FORBIDDEN:
        for mm in re.finditer(rx, body, re.I):
            errs.append(f"{msg}: “{body[max(0, mm.start() - 30):mm.end() + 30].strip()}”")
    for mm in EMOJI.finditer(body):
        errs.append(f"emoji {mm.group(0)!r}")
    for rx, msg in WARN_PATTERNS:
        for mm in re.finditer(rx, body):
            warns.append(f"{msg}: “{body[max(0, mm.start() - 30):mm.end() + 30].strip()}”")
    for mm in ORPHAN.finditer(body):
        warns.append(f"proposição incompleta? “{mm.group(0).strip()}”")
    for blk in re.split(r"\n\s*\n", body):
        for sig in re.findall(r"==([^=\n]+)==", blk):
            rest = blk.replace(f"=={sig}==", "")
            if len(re.sub(r"\W", "", rest)) < 20:
                errs.append(f"mnemônico =={sig}== sem desdobramento no mesmo bloco")
    for tbl in re.findall(r"(?m)(^\|.*\|\s*\n)+", body):
        pass
    for ln in body.splitlines():
        if ln.startswith("|") and ln.count("|") == 2 and not re.match(r"^\|\s*-+\s*\|$", ln):
            warns.append(f"tabela de uma coluna: {ln[:60]}")
            break

    # ficha
    fe, fw, count = check_ficha(contest, tid, th.cards)
    errs += fe
    warns += fw

    # tamanho
    med = load_medidas(contest).get(tid)
    info = {"cartoes": th.cards, "orcamento": orc, "medida": med and med["paginas"], **{k.lower(): v for k, v in count.items()}}
    if orc is not None:
        if not med:
            warns.append("sem medida: rode build_revisao.py --disciplinas ... para medir")
        elif med["paginas"] > orc * OVER:
            errs.append(f"ocupa {med['paginas']} págs.; orçamento {orc} (teto {orc * OVER:.2f})")
        elif med["paginas"] < orc * UNDER:
            warns.append(f"ocupa {med['paginas']} págs. de {orc} orçadas: sobra espaço (cabe mais detalhe útil?)")
    return errs, warns, info


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("alvos", nargs="*", help="<disc> ou <disc>/<tema>")
    ap.add_argument("--concurso", default="CBMPE_OFICIAL")
    ap.add_argument("--all", action="store_true")
    a = ap.parse_args()
    base = CONTENT / SLUG.get(a.concurso, a.concurso.lower())
    tids: list[str] = []
    if a.all:
        tids = sorted(str(p.relative_to(base).with_suffix("")).replace("\\", "/") for p in base.glob("*/*.md") if not p.parent.name.startswith("_"))
    for t in a.alvos:
        tids += [t] if "/" in t else theme_ids(t, a.concurso)
    if not tids:
        raise SystemExit("informe <disc>, <disc>/<tema> ou --all")
    n_err = 0
    reused = reuse(a.concurso)
    for tid in tids:
        if tid in reused and not (base / f"{tid}.md").exists():
            print(f"= {tid}: reaproveitado de {reused[tid]} (valide lá: --concurso {reused[tid]})")
            continue
        if not (base / f"{tid}.md").exists():
            print(f"✗ {tid}: falta o arquivo")
            n_err += 1
            continue
        errs, warns, info = validate_theme(a.concurso, tid)
        n_err += len(errs)
        mark = "✗" if errs else ("!" if warns else "✓")
        print(f"{mark} {tid}  {info}")
        for e in errs:
            print(f"    ERRO  {e}")
        for w in warns:
            print(f"    aviso {w}")
    print(f"\n{len(tids)} tema(s), {n_err} erro(s)")
    sys.exit(1 if n_err else 0)


if __name__ == "__main__":
    main()
