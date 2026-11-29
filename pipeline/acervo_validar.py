"""Validador das seções do acervo (content/acervo/<disc>/<slug>.md e <slug>.fixacao.json).

As regras de conteúdo (originalidade, neutralidade, [!lei] literal, figuras, quadros, LaTeX, jargão, frases longas) são as
mesmas de pipeline/validate_material.py; muda a forma: a seção é autossuficiente (sem referência por posição), o tamanho é
uma faixa em torno da referência do material-base e a apresentação do volume não existe mais.

Uso:  python pipeline/acervo_validar.py content/acervo/<disc>/<slug>.md     (a seção e a Fixação dela)
      python pipeline/acervo_validar.py content/acervo/<disc>                (todas as seções da matéria)
      python pipeline/acervo_validar.py --all [--resumo]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from acervo_lib import BAND, FLOOR, load_index  # noqa: E402
from acervo_taxonomia import ACERVO_DIR, load_editais, pages_of  # noqa: E402
from validate_material import (  # noqa: E402
    ASCII_MATH, BIDI, CALLOUT_WORDS_MIN, CALLOUTS, COPY_RUN_ERROR, COPY_TOTAL_ERROR, COVERAGE_ERROR, COVERAGE_WARN, EMOJI, EXACT,
    FIGURE_LANGS, FORBIDDEN, H2, H3, ITEM, JARGON, JARGON_MAX, JARGON_WHOLE, LATEX, LEGAL, LEI_BLOCK_MAX_WORDS, LEI_LITERAL_MIN,
    LEI_SHARE_MAX, REMISSAO, REMISSAO_FONTE, SENTENCE_WORDS_WARN, callouts, check_comment, check_grafico, check_markdown,
    check_mermaid, check_molecula, check_svg, copied_runs, coverage_of, fences, has_terms, is_trivial_run, key_terms,
    lei_literal_score, load_source_shingles, neutrality, parse_front_matter, salient_terms, strip_lei, tables, tokens, word_count, words,
)
from acervo_ficha import WORDS_PER_CALLOUT, WORDS_PER_VISUAL  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

QDIR = ACERVO_DIR.parent.parent / "pipeline" / ".cache" / "acervo" / "questoes"
STATUS = {"RASCUNHO", "PRONTO_PARA_REVISAO", "EM_REVISAO", "DEVOLVIDO", "APROVADO"}
LEAD_MIN, LEAD_SOFT, LEAD_MAX = 40, 150, 200
FIXAR_MIN, FIXAR_MAX = 4, 10
OBJ_MIN, OBJ_MAX = 2, 5
POSICIONAL = re.compile(
    r"(?i)\bcap[ií]tulo\s+(?:anterior|seguinte|\d+)|\bse[cç][aã]o\s+(?:anterior|seguinte)|\bpr[oó]xim[oa]s?\s+(?:cap[ií]tulo|se[cç][aã]o|volume)"
    r"|\bvolume\s+(?:anterior|\d+)|\b(?:n|d)?es[st]e\s+cap[ií]tulo\b|\b(?:n|d)es[st]e\s+volume\s+(?:do|da|de)\s+(?:material|apostila)|\bcomo\s+(?:j[aá]\s+)?vimos\b|\bvimos\s+(?:no|na)\s+(?:cap|se)")
_SH: dict[str, set | None] = {}
EMOJI_SEC = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐⬆]")


def validate_section(path: Path) -> tuple[list[str], list[str], dict]:
    errors: list[str] = []
    warns: list[str] = []
    meta, body, fm = parse_front_matter(path.read_text(encoding="utf-8").replace("\r\n", "\n"))
    errors += fm
    disc, slug = path.parent.name, path.stem
    sid = f"{disc}/{slug}"
    stats: dict = {"id": sid}
    idx = load_index()
    e = idx.get(sid)
    if not e:
        return errors + [f"{sid}: seção fora da taxonomia (content/acervo/{disc}/_temas.json)"], warns, stats
    for k in ("id", "titulo", "objetivo", "materias", "base", "edital", "prerequisitos", "status", "autor", "fontes", "notas"):
        if k not in meta:
            errors.append(f"front matter sem '{k}'")
    if meta.get("id") != sid:
        errors.append(f"id deve ser {sid!r}")
    if meta.get("base") != e["base"]:
        errors.append("base diferente da taxonomia: copie de acervo_ficha.py --front-matter")
    if set(meta.get("edital") or []) != set(e["edital"]):
        errors.append(f"edital deve ser exatamente {e['edital']} (acervo_ficha.py --front-matter)")
    if meta.get("status") not in STATUS:
        errors.append(f"status {meta.get('status')!r} inválido")
    if not 4 <= len(str(meta.get("titulo", ""))) <= 90:
        errors.append("titulo com 4 a 90 caracteres")
    obj = str(meta.get("objetivo", ""))
    if not obj:
        errors.append("objetivo vazio: uma frase (até 160 caracteres) que começa com verbo no infinitivo")
    elif len(obj) > 160:
        warns.append(f"objetivo com {len(obj)} caracteres (até 160)")
    elif not re.match(r"^[A-ZÁÉÍÓÚÂÊÔ][a-záéíóúâêôãõç]+r\b", obj):
        warns.append("objetivo deve começar com verbo no infinitivo (Reconhecer, Calcular, Distinguir...)")
    for p in meta.get("prerequisitos") or []:
        if p not in idx:
            errors.append(f"prerequisito inexistente: {p}")
    fontes = meta.get("fontes")
    if not isinstance(fontes, list) or not fontes:
        errors.append("fontes deve ser uma lista não vazia ('Título — onde — consultado em AAAA-MM-DD')")
    elif disc in LEGAL and not any(re.search(r"planalto\.gov\.br|alepe|legis|stf\.jus|stj\.jus|in\.gov\.br|pe\.gov\.br", f, re.I) for f in fontes):
        errors.append("disciplina jurídica: cite o texto oficial da norma em 'fontes'")
    for f in fontes or []:
        if isinstance(f, str) and REMISSAO_FONTE.search(f):
            errors.append(f"fonte que remete ao material-base: “{f[:70]}”")
    if "[COSTURA" in body:
        (warns if meta.get("status") in ("DEVOLVIDO", "RASCUNHO") else errors).append(
            "marcas [COSTURA: ...] no texto: escreva a abertura, os objetivos, o Mapa da seção e o Para fixar")

    nofence, blocks = fences(body)
    stats["words"] = n = word_count(nofence)
    ref = e["referencia"] or 1
    stats["referencia"] = ref
    if n < ref * FLOOR:
        errors.append(f"{n} palavras: abaixo de {int(ref * FLOOR)} ({FLOOR:.0%} da referência {ref}): isto é um resumo, não uma seção")
    elif not ref * BAND[0] <= n <= ref * BAND[1]:
        warns.append(f"{n} palavras: fora da faixa usual ({int(ref * BAND[0])} a {int(ref * BAND[1])}); justifique em notas se for o caso")

    # estrutura
    if re.search(r"^#\s", body, re.M):
        errors.append("não use título '# '")
    if re.search(r"^####", body, re.M):
        errors.append("use só '##' e '###'")
    for h in H2.findall(body) + H3.findall(body):
        if re.match(r"^\d+(\.\d+)*[\s.)–-]", h):
            errors.append(f"título numerado à mão: '{h}'")
        if len(h) > 80:
            warns.append(f"título longo: '{h[:50]}…'")
    first = H2.search(nofence)
    lead_txt = nofence[: first.start()] if first else nofence
    lw = word_count("\n".join(ln for ln in lead_txt.splitlines() if not ln.startswith(">")))
    if not LEAD_MIN <= lw <= LEAD_MAX:
        errors.append(f"abertura com {lw} palavras (use {LEAD_MIN} a {LEAD_SOFT})")
    elif lw > LEAD_SOFT:
        warns.append(f"abertura com {lw} palavras (o alvo é até {LEAD_SOFT})")
    cos = callouts(nofence)
    objs = [c for c in cos if c["type"] == "objetivos"]
    if len(objs) != 1 or (first and nofence.find("[!objetivos]") > first.start()):
        errors.append("um único quadro > [!objetivos] logo após a abertura")
    elif not OBJ_MIN <= len(ITEM.findall(objs[0]["text"])) <= OBJ_MAX:
        errors.append(f"[!objetivos] com {OBJ_MIN} a {OBJ_MAX} itens")
    secs = H2.findall(nofence)
    if not secs or secs[-1].strip().lower() != "mapa da seção":
        errors.append("a última parte deve ser '## Mapa da seção'")
    content = [s for s in secs if s.strip().lower() != "mapa da seção"]
    if len(content) < 2:
        errors.append(f"{len(content)} partes de conteúdo (mínimo 2)")
    parts = re.split(r"^##\s+.+$", nofence, flags=re.M)[1:]
    for name, part in zip(secs, parts):
        if name.strip().lower() != "mapa da seção" and word_count(part) < 100:
            warns.append(f"parte '{name}' com menos de 100 palavras")
    mapa_full = body[body.rfind("## Mapa da seção"):] if "## Mapa da seção" in body else ""
    if mapa_full and not (tables(mapa_full) or re.search(r"^```(mermaid|svg)", mapa_full, re.M) or "[!esquema]" in mapa_full):
        errors.append("o Mapa da seção precisa de uma tabela ou de um esquema")
    mapa = parts[-1] if parts and secs and secs[-1].strip().lower() == "mapa da seção" else ""
    fx = re.search(r"^###\s*Para fixar\s*$", mapa, re.M)
    if mapa and not fx:
        errors.append("o Mapa da seção termina com '### Para fixar'")
    elif fx and not FIXAR_MIN <= len(ITEM.findall(mapa[fx.end():])) <= FIXAR_MAX:
        errors.append(f"'Para fixar' com {FIXAR_MIN} a {FIXAR_MAX} itens")
    for m in sorted({x.group(0) for x in POSICIONAL.finditer(nofence)}):
        errors.append(f"POSICIONAL: “{m}” — a seção não sabe o que vem antes ou depois; relembre o conceito ou cite a seção pelo título")

    # quadros
    for c in cos:
        if c["type"] not in CALLOUTS:
            errors.append(f"quadro [!{c['type']}] desconhecido (linha {c['line']})")
        if not c["text"].strip() and c["type"] != "esquema":
            errors.append(f"quadro [!{c['type']}] vazio (linha {c['line']})")
        if c["type"] == "lei":
            if not re.search(r"(art\.|arts\.|§|súmula|lei|decreto|cf|cpm|cppm|cp\b|cpp|constitui)", c["title"], re.I):
                errors.append(f"[!lei] sem a referência no título, linha {c['line']}")
            if word_count(c["text"]) > LEI_BLOCK_MAX_WORDS:
                errors.append(f"[!lei] com mais de {LEI_BLOCK_MAX_WORDS} palavras (linha {c['line']})")
            lit = lei_literal_score(c["title"], c["text"])
            if lit is not None and lit[1] < LEI_LITERAL_MIN:
                errors.append(f"[!lei] '{c['title']}' não confere com o texto oficial ({lit[1]:.0%} em '{lit[0]}')")
        if c["type"] == "jurisprudencia" and not re.search(r"\b(STF|STJ|STM|TST|TSE|TJ\w*|TCU)\b", c["title"]):
            errors.append(f"[!jurisprudencia] sem o tribunal no título, linha {c['line']}")
    real = [c for c in cos if c["type"] in CALLOUTS - {"objetivos"}]
    stats["callouts"] = len(real)
    min_q = max(2, int(n / WORDS_PER_CALLOUT))
    if len(real) < min_q:
        errors.append(f"{len(real)} quadros de destaque (mínimo {min_q}: 1 a cada {WORDS_PER_CALLOUT} palavras)")
    if len(real) > n // CALLOUT_WORDS_MIN + 1:
        warns.append(f"{len(real)} quadros: excesso fragmenta a leitura")
    kinds = {c["type"] for c in real}
    if e["importancia"]["tier"] == "ALTA" and "pegadinha" not in kinds:
        errors.append("seção de importância ALTA: inclua ao menos um [!pegadinha]")
    if disc in EXACT and "resolvido" not in kinds:
        errors.append("disciplina de cálculo: inclua ao menos um [!resolvido]")
    if disc in LEGAL and "lei" not in kinds:
        warns.append("disciplina jurídica sem nenhum [!lei]")
    lei_w = sum(word_count(c["text"]) for c in cos if c["type"] == "lei")
    if n and lei_w / n > LEI_SHARE_MAX:
        errors.append(f"[!lei] somam {lei_w / n:.0%} do texto (limite {LEI_SHARE_MAX:.0%})")

    # elementos visuais
    figs = [b for b in blocks if b["lang"] in FIGURE_LANGS]
    for b in blocks:
        where = f"bloco ```{b['lang']} (linha {b['line']})"
        if b["lang"] not in FIGURE_LANGS:
            errors.append(f"{where}: linguagem não permitida")
            continue
        if len(re.findall(r"\w+", b["caption"])) < 3:
            errors.append(f"{where}: falta a legenda na mesma linha")
        chk = {"svg": check_svg, "grafico": check_grafico, "mermaid": check_mermaid, "molecula": check_molecula}[b["lang"]]
        errors += [f"{where}: {x}" for x in chk(b["content"])]
    esq = [c for c in cos if c["type"] == "esquema" and (ITEM.search(c["text"]) or tables(c["text"]))]
    stats["visuals"] = vis = len([t for t in tables(nofence) if len(t) >= 4]) + len(figs) + len(esq)
    min_v = max(1, int(n / WORDS_PER_VISUAL))
    if vis < min_v:
        errors.append(f"{vis} elementos visuais (mínimo {min_v}: 1 a cada {WORDS_PER_VISUAL} palavras)")

    # linha colada logo depois de uma tabela (sem linha em branco) vira linha da tabela no PDF
    blines, in_code = body.split("\n"), False
    for i, ln in enumerate(blines):
        if ln.startswith("```"):
            in_code = not in_code
        if (not in_code and i and blines[i - 1].lstrip().startswith("|") and ln.strip() and not ln.lstrip().startswith(("|", ">"))):
            errors.append(f"linha colada na tabela (deixe uma linha em branco antes): “{ln.strip()[:60]}”")
            break

    # higiene
    low = body.lower().replace("políticas e estratégias", "").replace("cargos de professor", "").replace("cargo de professor", "")
    for bad in FORBIDDEN:
        if bad in low:
            errors.append(f"expressão proibida: “{bad}”")
    for m in sorted({x.group(0) for x in REMISSAO.finditer(body)}):
        errors.append(f"remissão ao material-base: “{m}”")
    ne, nw = neutrality(body)
    errors += ne
    warns += nw
    if "�" in body or BIDI.search(body):
        errors.append("caracteres inválidos (� ou marcas invisíveis)")
    # dinheiro (R$) e referências de planilha ($A$1, A$1, $A1, $B$2:$C$9) não são LaTeX
    sem_codigo = re.sub(r"`[^`\n]*`", " ", nofence)  # código em linha (sintaxe de programa) não é fórmula
    if LATEX.search(re.sub(r"\$?\b[A-Z]{1,3}\$?\d+\b", "X", re.sub(r"R\$", "R", sem_codigo))):
        errors.append("não use LaTeX: escreva a fórmula em texto (x², √x, a·b, ≤, ≥, Δ)")
    if disc in EXACT:
        am = sorted({m.group(0) for m in ASCII_MATH.finditer(nofence)})
        if am:
            errors.append(f"matemática em ASCII ({', '.join(am[:6])}): use Unicode")
    if EMOJI_SEC.search(nofence):  # setas (→, ⇒, ⇔) são notação, não emoji
        errors.append("não use emoji")
    check_markdown(sid, nofence, errors)
    prose = "\n".join(ln for ln in nofence.splitlines() if ln.strip() and not ln.lstrip().startswith(("|", ">", "#", "-", "1.", "2.", "3.")))
    sents = [x for x in re.split(r"(?<=[.!?])\s+", prose) if word_count(x) >= 3]
    if sents:
        avg = sum(word_count(x) for x in sents) / len(sents)
        stats["sentenceWords"] = round(avg, 1)
        if avg > SENTENCE_WORDS_WARN:
            warns.append(f"frases longas (média de {avg:.0f} palavras)")
    jar = sum(len(re.findall(r"(?<!\w)" + re.escape(j) + (r"(?!\w)" if j in JARGON_WHOLE else ""), low)) for j in JARGON)
    if jar > JARGON_MAX:
        warns.append(f"linguagem rebuscada ({jar} ocorrências)")

    # originalidade e cobertura contra as páginas-base
    toks = set(tokens(body))
    sal: dict[str, float] = {}
    copied = 0
    for b in e["base"]:
        if "aula" not in b:
            continue
        aula = b["aula"]
        if aula not in _SH:
            _SH[aula] = load_source_shingles(aula)
        src = _SH[aula]
        if src is None:
            warns.append(f"cache do texto-fonte de {aula} ausente: originalidade NÃO verificada")
        else:
            for r in [r for r in copied_runs(strip_lei(nofence), src) if not is_trivial_run(r)]:
                copied += len(r)
                snip = f"“{' '.join(r[:14])}{'…' if len(r) > 14 else ''}” ({len(r)} palavras)"
                (errors if len(r) >= COPY_RUN_ERROR else warns).append(("trecho copiado da fonte: " if len(r) >= COPY_RUN_ERROR else "coincidência com a fonte: ") + snip)
        a, z = pages_of(b["paginas"])
        for k, v in salient_terms(disc, aula, a, z).items():
            sal[k] = sal.get(k, 0) + v
    stats["copied"] = copied
    if copied >= COPY_TOTAL_ERROR:
        errors.append(f"coincidências com a fonte somam {copied} palavras (limite {COPY_TOTAL_ERROR})")
    if len(sal) >= 15:
        score, missing = coverage_of(body, sal)
        stats["coverage"] = round(score, 2)
        if score < COVERAGE_ERROR:
            # nas línguas a fonte traz textos de leitura (nomes, notícias): os termos "que faltam" vêm deles
            (warns if disc.startswith("lingua-") else errors).append(f"cobertura da fonte {score:.2f} (mínimo {COVERAGE_ERROR}); faltam: {', '.join(missing[:15])}")
        elif score < COVERAGE_WARN:
            warns.append(f"cobertura da fonte {score:.2f} (esperado ≥ {COVERAGE_WARN}); faltam: {', '.join(missing[:12])}")
    eds = {it["ref"]: it for it in load_editais(disc)}
    for r in e["edital"]:
        if r in eds and has_terms(toks, key_terms(eds[r]["item"])) < 0.5:
            warns.append(f"item do edital {r} pouco presente no texto: “{eds[r]['item'][:90]}”")
    return errors, warns, stats


def validate_fixacao(path: Path, sid: str, words_n: int) -> tuple[list[str], list[str], dict]:
    errors: list[str] = []
    warns: list[str] = []
    try:
        d = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as ex:
        return [f"{path.name} inválido: {ex}"], warns, {}
    migrada = bool(d.get("origemFixacao"))
    exp = QDIR / (sid.replace("/", "__") + ".json")
    bank = {q["id"]: q for q in json.loads(exp.read_text(encoding="utf-8"))["questoes"]} if exp.exists() else {}
    old = json.loads(exp.with_suffix(".ref.json").read_text(encoding="utf-8")) if exp.with_suffix(".ref.json").exists() else {}
    if not bank and not migrada:
        warns.append(f"exportação das questões ausente: cd web && npx tsx scripts/material-questoes.ts --secao {sid}")
    if d.get("secao") != sid:
        errors.append(f"{path.name}: secao deve ser {sid!r}")
    if d.get("status") not in STATUS:
        errors.append(f"{path.name}: status inválido")
    qs, ins = d.get("questoes") or [], d.get("ineditas") or []
    total = len(qs) + len(ins)
    lo, hi = max(3, min(10, round(words_n / 800))), 10
    lo = min(lo, hi)
    if bank:
        desc = {(x.get("id") if isinstance(x, dict) else x) for x in (d.get("descartes") or [])}
        lo = min(lo, len([i for i in bank if i not in desc]) + len(ins))
    if d.get("bancoEsgotado"):
        lo = min(lo, total)
    if not lo <= total <= hi:
        (warns if migrada else errors).append(f"{path.name}: {total} questões (use {lo} a {hi}: 1 a cada 800 palavras)")
    seen = set()
    for q in qs:
        qid = q.get("id", "?")
        if qid in seen:
            errors.append(f"{qid}: repetida")
        seen.add(qid)
        b = bank.get(qid)
        if bank and not b and not migrada:
            # questão real do banco fora das 12 candidatas exportadas (o autor usou outra exportação): o revisor confere
            warns.append(f"{qid}: não está entre as candidatas exportadas para a seção")
        if b:
            if str(q.get("gabarito")) != str(b["gabarito"]):
                errors.append(f"{qid}: gabarito {q.get('gabarito')!r} diferente do banco ({b['gabarito']!r})")
            if b["tipo"] == "MULTIPLA_ESCOLHA" and set(q.get("alternativas") or {}) != {a["letra"] for a in b["alternativas"]}:
                errors.append(f"{qid}: comente cada alternativa em 'alternativas'")
        # Fixação migrada: o comentário do MentorIA já foi gravado no banco, então "igual ao existente" é ele mesmo
        errors += check_comment(qid, q, "" if migrada else old.get(qid, ""))
    for q in ins:
        qid = q.get("id", "?")
        if not re.match(r"^mentoria_(?:acervo|mat)_[a-z0-9_]+$", qid):
            errors.append(f"{qid}: id de inédita deve ser mentoria_acervo_<slug>_<nn>")
        if q.get("tipo") == "MULTIPLA_ESCOLHA":
            txt = q.get("alternativas_texto") or {}
            if sorted(txt) not in (list("ABCD"), list("ABCDE")) or q.get("gabarito") not in txt:
                errors.append(f"{qid}: alternativas_texto A–E (ou A–D) e gabarito entre elas")
            if set(q.get("alternativas") or {}) != set(txt):
                errors.append(f"{qid}: comente cada alternativa")
        elif q.get("tipo") == "CERTO_ERRADO":
            if q.get("gabarito") not in ("C", "E"):
                errors.append(f"{qid}: gabarito C ou E")
        else:
            errors.append(f"{qid}: tipo MULTIPLA_ESCOLHA ou CERTO_ERRADO")
        errors += check_comment(qid, q, "")
    starts: dict[str, list[str]] = {}
    for q in qs + ins:
        com = re.sub(r"\s+", " ", str(q.get("comentario", ""))).strip()
        starts.setdefault(" ".join(words(com)[:20]), []).append(q.get("id", "?"))
    for ids in starts.values():
        if len(ids) > 1:
            errors.append(f"comentário igual em {len(ids)} questões ({', '.join(ids[:4])})")
    # candidatas descartadas (outro assunto, gabarito duvidoso, figura) não contam como "banco disponível"
    desc_ids = {(x.get("id") if isinstance(x, dict) else x) for x in (d.get("descartes") or [])}
    disponiveis = len([i for i in bank if i not in desc_ids])
    complemento = any("complemento" in b for b in (load_index().get(sid) or {}).get("base", []))
    if ins and disponiveis >= lo and len(ins) > 0.25 * total:
        # trecho de complemento reúne vários assuntos: as candidatas costumam ser de outro tema
        (warns if complemento or migrada else errors).append(f"{len(ins)} inéditas havendo {disponiveis} questões aproveitáveis no banco (inéditas ≤ 25%)")
    return errors, warns, {"questoes": total, "ineditas": len(ins)}


def section_paths(target: Path) -> list[Path]:
    if target.is_file():
        return [target]
    root = target if target != ACERVO_DIR else ACERVO_DIR
    return sorted(p for p in root.rglob("*.md") if not p.name.startswith("_") and not p.name.endswith(".revisao.md")
                  and not any(part.startswith("_") for part in p.relative_to(ACERVO_DIR).parts[:-1]))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("alvo", nargs="?")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--resumo", action="store_true", help="só a contagem por seção")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    target = ACERVO_DIR if a.all or not a.alvo else Path(a.alvo).resolve()
    total_err = 0
    rows = []
    for p in section_paths(target):
        er, wa, st = validate_section(p)
        fxp = p.with_name(p.stem + ".fixacao.json")
        if fxp.exists():
            fe, fw, fs = validate_fixacao(fxp, f"{p.parent.name}/{p.stem}", st.get("words", 0))
            er += [f"[fixação] {x}" for x in fe]
            wa += [f"[fixação] {x}" for x in fw]
            st["fixacao"] = fs
        total_err += len(er)
        rows.append({"secao": st["id"], "erros": er, "avisos": wa, "stats": st})
        if a.json:
            continue
        print(f"{st['id']}: {len(er)} erro(s), {len(wa)} aviso(s) · {st.get('words', 0)} palavras (ref. {st.get('referencia', '?')})")
        if not a.resumo:
            for x in er:
                print("  ERRO:", x)
            for x in wa:
                print("  AVISO:", x)
    if a.json:
        print(json.dumps(rows, ensure_ascii=False, indent=1))
    else:
        print(f"TOTAL: {len(rows)} seção(ões), {total_err} erro(s)")
    return 1 if total_err else 0


if __name__ == "__main__":
    raise SystemExit(main())
