"""Acervo de seções (Fase 2): recorta os capítulos já escritos (content/material/<disc>/mNN/aNN-sNN.md) nas seções da
taxonomia (content/acervo/<disc>/_temas.json), sem reescrever nada.

Para cada seção com `origem`, grava content/acervo/<disc>/<slug>.md:
  - front matter da seção (id, titulo, objetivo vazio, base, edital, status herdado, autores, fontes unidas, origem e
    `blocos` = de que trecho veio cada subtítulo ##, usado pela diretriz para apontar a página);
  - corpo = os subtítulos ## escolhidos, na ordem da origem, com as subseções ###, quadros e figuras intactos.
    Quando a seção é um capítulo inteiro, a abertura, os objetivos e o "Mapa do capítulo" vêm juntos
    (o mapa vira "Mapa da seção"). Nos demais casos ficam as marcas [COSTURA: ...] para a costura.
O que sobra de cada capítulo (abertura, objetivos e mapa que não couberam numa seção só) vai para
content/acervo/<disc>/_costura/<slug>.md, como matéria-prima da costura; as partes descartadas vão para
content/acervo/<disc>/_descartes/<trecho>.md. A Fixação de cada volume é redistribuída por seção
(<slug>.fixacao.json) pelo trecho de origem de cada questão; o REVISAO.md do volume acompanha as seções não aprovadas
(<slug>.revisao.md). No fim, a conferência sem perdas verifica que toda linha de todo capítulo foi parar em algum arquivo.

Uso:  python pipeline/acervo_migrar.py <disc> [<disc> ...] [--force] [--simular]
      --force   regrava seções que já existem (por padrão, seção existente com costura feita é preservada)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from acervo_taxonomia import ACERVO_DIR, check, load_temas  # noqa: E402
from config import CONTENT_DIR  # noqa: E402
from validate_material import parse_front_matter  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

SEVERITY = ["APROVADO", "PRONTO_PARA_REVISAO", "EM_REVISAO", "RASCUNHO", "DEVOLVIDO"]
MAPA = re.compile(r"^mapa d[oa] cap[ií]tulo$", re.I)


def chapter_paths(disc: str) -> dict[str, Path]:
    vf = CONTENT_DIR / "material" / "volumes" / f"{disc}.json"
    out = {}
    for v in json.loads(vf.read_text(encoding="utf-8"))["volumes"]:
        for t in v["trechos"]:
            a, s = t.split("/")[1:3]
            p = CONTENT_DIR / "material" / v["id"] / f"{a}-{s}.md"
            if p.exists():
                out[t] = p
    return out


def split_chapter(text: str) -> tuple[dict, str, list[tuple[str, str]], str]:
    """(meta, abertura, [(subtítulo, bloco com o '## ' incluído)], mapa). O mapa é o bloco '## Mapa do capítulo'."""
    meta, body, _ = parse_front_matter(text)
    parts = re.split(r"(?m)^(?=## )", body)
    lead = parts[0]
    blocks, mapa = [], ""
    for p in parts[1:]:
        head = p.splitlines()[0][3:].strip()
        if MAPA.match(head):
            if mapa:
                # capítulo com mais de uma versão (vários mapas): o mapa anterior fica no corpo, marcado, para a
                # unificação pelo escritor; só o último vira "Mapa da seção"
                old = re.sub(r"^## .*", "## Mapa da versão anterior", mapa, count=1)
                blocks.append(("Mapa da versão anterior", old))
            mapa = p
        else:
            blocks.append((head, p))
    return meta, lead, blocks, mapa


def clean_lead(lead: str) -> str:
    """Abertura sem as linhas '---' soltas (separador visual que alguns autores deixaram antes do primeiro ##)."""
    lines = [ln for ln in lead.strip().splitlines() if ln.strip() != "---"]
    return "\n".join(lines).strip()


POSICIONAL = [
    (re.compile(r"\b([Nn])este cap[ií]tulo\b"), lambda m: f"{m.group(1)}esta seção"),
    (re.compile(r"\b([Dd])este cap[ií]tulo\b"), lambda m: f"{m.group(1)}esta seção"),
    (re.compile(r"\bAo concluir este cap[ií]tulo\b"), lambda m: "Ao concluir esta seção"),
    (re.compile(r"(?m)^(\s*(?:>\s*)?)Este cap[ií]tulo\b"), lambda m: f"{m.group(1)}Esta seção"),
    (re.compile(r"(?<=[.!?] )Este cap[ií]tulo\b"), lambda m: "Esta seção"),
    # legendas de figura e rótulos de esquema: "Síntese estrutural do Capítulo 5", "Mapa Conceitual do Capitulo"
    (re.compile(r"(?m)^(```mermaid .*?)\bdo [Cc]ap[ií]tulo(?: \d+)?\b"), lambda m: f"{m.group(1)}da seção"),
    (re.compile(r"(?m)^(```mermaid .*?)\bdo cap[ií]tulo\b"), lambda m: f"{m.group(1)}da seção"),
    (re.compile(r"Módulos Integrados do Capítulo"), lambda m: "Módulos Integrados da Seção"),
]


def neutralize(text: str) -> str:
    """Troca as referências do capítulo a si mesmo pela seção (a seção não sabe em que volume ou posição vai cair)."""
    for rx, fn in POSICIONAL:
        text = rx.sub(fn, text)
    return text


def fm_line(k: str, v) -> str:
    return f"{k}: {json.dumps(v, ensure_ascii=False)}"


def as_list(v) -> list:
    if v in (None, "", []):
        return []
    return v if isinstance(v, list) else [v]


def migrate(disc: str, force: bool, simular: bool) -> dict:
    errs, _, _ = check(disc)
    if errs:
        raise SystemExit(f"{disc}: a taxonomia tem {len(errs)} erro(s); rode acervo_taxonomia.py {disc} --check")
    tx = load_temas(disc)
    paths = chapter_paths(disc)
    chap: dict[str, dict] = {}
    for t, p in paths.items():
        meta, lead, blocks, mapa = split_chapter(p.read_text(encoding="utf-8"))
        bd: dict[str, str] = {}
        for h, b in blocks:  # subtítulo repetido (capítulo com duas versões): os blocos ficam juntos, nada se perde
            bd[h] = bd[h].rstrip() + "\n\n" + b if h in bd else b
        chap[t] = {"path": p, "meta": meta, "lead": lead, "blocks": bd, "order": list(bd), "mapa": mapa}
    out_dir = ACERVO_DIR / disc
    written: dict[Path, str] = {}
    leftover: dict[str, dict[str, bool]] = defaultdict(lambda: {"lead": True, "mapa": True})  # trecho -> o que ainda não foi usado
    owner_count: dict[str, Counter] = defaultdict(Counter)  # trecho -> seção -> nº de blocos
    stats = Counter()

    for slug, d in tx["secoes"].items():
        orig = d.get("origem", [])
        if not orig:
            continue
        target = out_dir / f"{slug}.md"
        if target.exists() and not force:
            old, _, _ = parse_front_matter(target.read_text(encoding="utf-8"))
            if old.get("costura") == "feita":
                stats["preservadas"] += 1
                for o in orig:
                    leftover[o["trecho"]]  # marca como tocado
                continue
        whole = [o for o in orig if o.get("partes", "todas") == "todas"]
        single_whole = len(orig) == 1 and len(whole) == 1
        first_whole = orig[0] if orig[0].get("partes", "todas") == "todas" else None
        body: list[str] = []
        blocos = []
        lead_from = first_whole["trecho"] if first_whole else None
        if lead_from:
            body.append(clean_lead(chap[lead_from]["lead"]))
            leftover[lead_from]["lead"] = False
        else:
            body.append("[COSTURA: abertura de 40 a 150 palavras e quadro de objetivos]")
        for o in orig:
            c = chap[o["trecho"]]
            heads = c["order"] if o.get("partes", "todas") == "todas" else o["partes"]
            for h in heads:
                body.append(c["blocks"][h].rstrip())
                blocos.append({"titulo": h, "trecho": o["trecho"]})
                owner_count[o["trecho"]][slug] += 1
        if lead_from and chap[lead_from]["mapa"]:
            body.append(re.sub(r"^## .*$", "## Mapa da seção", chap[lead_from]["mapa"].rstrip(), count=1, flags=re.M))
            leftover[lead_from]["mapa"] = False
        else:
            body.append("[COSTURA: ## Mapa da seção e ### Para fixar]")
        metas = [chap[o["trecho"]]["meta"] for o in orig]
        status = max((m.get("status", "RASCUNHO") for m in metas), key=lambda s: SEVERITY.index(s) if s in SEVERITY else 3)
        autores = list(dict.fromkeys(m.get("autor", "") for m in metas if m.get("autor")))
        fontes = list(dict.fromkeys(f for m in metas for f in as_list(m.get("fontes"))))
        notas = [f"{o['trecho']}: {n}" for o, m in zip(orig, metas) for n in as_list(m.get("notas"))]
        costura = "nenhuma" if single_whole else "pendente"
        objetivo = ""
        if lead_from:
            m_obj = re.search(r"(?m)^>\s*\[!objetivos\][^\n]*\n(?:>\s*[^-\n][^\n]*\n)*>\s*-\s+(.+)$", chap[lead_from]["lead"])
            objetivo = m_obj.group(1).strip() if m_obj else ""
        fm = ["---", fm_line("id", f"{disc}/{slug}"), fm_line("titulo", d["titulo"]), fm_line("objetivo", objetivo),
              fm_line("materias", d.get("materias", [disc])), fm_line("base", d["base"]), fm_line("edital", d.get("edital", [])),
              fm_line("prerequisitos", []), fm_line("status", status), fm_line("autor", ", ".join(autores)),
              fm_line("fontes", fontes), fm_line("notas", "; ".join(notas)), fm_line("costura", costura),
              fm_line("origem", orig), fm_line("blocos", blocos), "---", ""]
        written[target] = "\n".join(fm) + neutralize("\n\n".join(b for b in body if b)) + "\n"
        stats["secoes"] += 1
        stats[f"status:{status}"] += 1
        stats[f"costura:{costura}"] += 1

    # sobras: abertura/objetivos e mapa de capítulos que não entraram inteiros em uma seção
    by_owner: dict[str, list[str]] = defaultdict(list)
    for t, c in chap.items():
        if t not in owner_count and t not in leftover:
            continue
        lo = leftover[t]
        owner = owner_count[t].most_common(1)[0][0] if owner_count[t] else None
        pieces = []
        if lo["lead"] and clean_lead(c["lead"]):
            pieces.append(f"### Abertura e objetivos de {t}\n\n{clean_lead(c['lead'])}")
        if lo["mapa"] and c["mapa"]:
            pieces.append(f"### Mapa e Para fixar de {t}\n\n{c['mapa'].rstrip()}")
        if pieces and owner:
            by_owner[owner] += pieces
    for owner, pieces in by_owner.items():
        written[out_dir / "_costura" / f"{owner}.md"] = (
            f"# Matéria-prima da costura de {disc}/{owner}\n\nTrechos dos capítulos de origem que não couberam numa seção só. "
            "Use o que servir na abertura, nos objetivos, no Mapa da seção e no Para fixar; o resto pode ser descartado.\n\n"
            + "\n\n".join(pieces) + "\n")
    for dsc in tx.get("descartes", []):
        c = chap[dsc["trecho"]]
        heads = c["order"] if dsc.get("partes", "todas") == "todas" else dsc["partes"]
        a, s = dsc["trecho"].split("/")[1:3]
        written[out_dir / "_descartes" / f"{a}-{s}.md"] = (
            f"# Partes descartadas de {dsc['trecho']}\n\nMotivo: {dsc['motivo']}\n\n" + "\n\n".join(c["blocks"][h].rstrip() for h in heads) + "\n")

    # Fixação: cada questão vai para a seção que recebeu mais blocos do trecho dela
    fx_out: dict[str, dict] = {}
    for vdir in sorted({p.parent for p in paths.values()}):
        fxp = vdir / "fixacao.json"
        if not fxp.exists():
            continue
        fx = json.loads(fxp.read_text(encoding="utf-8"))
        for key, val in fx.items():
            if not (isinstance(val, list) and val and isinstance(val[0], dict) and "capitulo" in val[0]):
                continue
            for q in val:
                if "capitulo" not in q:  # ex.: descarte acrescentado depois (retirada por dúvida), sem capítulo
                    stats["questoes_sem_capitulo"] += 1
                    continue
                cnt = owner_count.get(q["capitulo"])
                if not cnt:
                    stats["questoes_sem_secao"] += 1
                    continue
                slug = cnt.most_common(1)[0][0]
                tgt = fx_out.setdefault(slug, {"secao": f"{disc}/{slug}", "status": fx.get("status", "RASCUNHO"),
                                              "autor": fx.get("autor", ""), "notas": "", "origemFixacao": []})
                if str(fxp.relative_to(CONTENT_DIR.parent)).replace("\\", "/") not in tgt["origemFixacao"]:
                    tgt["origemFixacao"].append(str(fxp.relative_to(CONTENT_DIR.parent)).replace("\\", "/"))
                if SEVERITY.index(fx.get("status", "RASCUNHO")) > SEVERITY.index(tgt["status"]) if tgt["status"] in SEVERITY and fx.get("status") in SEVERITY else False:
                    tgt["status"] = fx["status"]
                q2 = {k: v for k, v in q.items() if k != "capitulo"}
                q2["trecho"] = q["capitulo"]
                tgt.setdefault(key, []).append(q2)
                stats[f"fixacao:{key}"] += 1
    for slug, fx in fx_out.items():
        written[out_dir / f"{slug}.fixacao.json"] = json.dumps(fx, ensure_ascii=False, indent=2) + "\n"

    # parecer do revisor acompanha as seções não aprovadas
    for slug, d in tx["secoes"].items():
        orig = d.get("origem", [])
        if not orig or (out_dir / f"{slug}.md") not in written:
            continue
        sts = [chap[o["trecho"]]["meta"].get("status") for o in orig]
        if all(s == "APROVADO" for s in sts):
            continue
        revs = []
        for vdir in dict.fromkeys(chap[o["trecho"]]["path"].parent for o in orig):
            r = vdir / "REVISAO.md"
            if r.exists():
                revs.append(f"## Parecer do volume {vdir.parent.name}/{vdir.name} (origem)\n\n" + r.read_text(encoding="utf-8").strip())
        if revs:
            written[out_dir / f"{slug}.revisao.md"] = (
                f"# Revisão de {disc}/{slug}\n\nEsta seção veio de capítulos que não estavam aprovados ({', '.join(o['trecho'] for o in orig)}). "
                "O parecer abaixo foi escrito para o volume antigo: corrija nesta seção só o que se refere aos subtítulos dela "
                f"(lista em `blocos` no front matter).\n\n" + "\n\n".join(revs) + "\n")

    # conferência sem perdas: toda linha não vazia de todo capítulo tem de estar em algum arquivo gravado
    produced = Counter()
    for txt in written.values():
        produced.update(ln.strip() for ln in neutralize(txt).splitlines() if ln.strip())
    lost = []
    for t, c in chap.items():
        if t not in owner_count and not any(dd["trecho"] == t for dd in tx.get("descartes", [])):
            continue
        _, body, _ = parse_front_matter(c["path"].read_text(encoding="utf-8"))
        need = Counter(ln.strip() for ln in neutralize(body).splitlines() if ln.strip() and ln.strip() != "---")
        for ln, n in need.items():
            if ln.startswith("## ") and MAPA.match(ln[3:].strip()):
                continue  # o título "Mapa do capítulo" vira "Mapa da seção"
            if produced[ln] < 1:
                lost.append(f"{t}: {ln[:90]}")
    stats["linhas_perdidas"] = len(lost)

    if not simular:
        for p, txt in written.items():
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(txt, encoding="utf-8")
    stats["arquivos"] = len(written)
    return {"stats": dict(stats), "perdas": lost[:30]}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("discs", nargs="+")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--simular", action="store_true")
    a = ap.parse_args()
    bad = 0
    for disc in a.discs:
        r = migrate(disc, a.force, a.simular)
        print(f"{disc}: {r['stats']}")
        for ln in r["perdas"]:
            print("  PERDA:", ln)
        bad += r["stats"].get("linhas_perdidas", 0)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
