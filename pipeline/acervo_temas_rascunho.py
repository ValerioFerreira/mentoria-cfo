"""Rascunho de taxonomia do acervo para uma disciplina já escrita (Fase 1, disciplinas restantes).

Para cada aula do material-base: um grande tema. Para cada trecho do planejador com capítulo escrito: uma seção
(origem = o capítulo inteiro, base = as páginas do trecho, edital = os itens cujas páginas cruzam o trecho).
Trecho cobrado por algum concurso e sem capítulo: seção NOVA (sem origem). Complementos: base = as partes do .md.

O resultado é um PONTO DE PARTIDA para a curadoria (juntar seções do mesmo assunto, unir assuntos repetidos entre
matérias, renomear). Não sobrescreve um _temas.json existente sem --forcar.

Uso: pipeline/.venv/Scripts/python pipeline/acervo_temas_rascunho.py <disc> [--gravar] [--forcar]
Depois: pipeline/.venv/Scripts/python pipeline/acervo_taxonomia.py <disc> --check
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from acervo_taxonomia import load_chapters, load_editais, pages_of  # noqa: E402
from config import CONTENT_DIR  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

STOP = {"a", "o", "e", "de", "da", "do", "das", "dos", "em", "na", "no", "nas", "nos", "para", "por", "com", "um", "uma",
        "as", "os", "ao", "aos", "sua", "suas", "seu", "seus", "à", "às"}
SKIP_PART = re.compile(r"^(o que este material cobre|fontes|refer[êe]ncias|como usar)", re.I)


def slugify(s: str, maxw: int = 6) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    ws = [w for w in re.findall(r"[a-z0-9]+", s) if w not in STOP]
    return "-".join(ws[:maxw]) or "secao"


def clean_title(t: str) -> str:
    t = re.sub(r"^\s*(cap[ií]tulo|aula)\s*\d+\s*[:.\-–—]\s*", "", t, flags=re.I).strip()
    return t[:90]


def build(disc: str) -> dict:
    segs = json.loads((CONTENT_DIR / "segments" / f"{disc}.json").read_text(encoding="utf-8"))["segments"]
    imp = json.loads((CONTENT_DIR / "importance" / "segments.json").read_text(encoding="utf-8"))["segments"]
    cat = json.loads((CONTENT_DIR / "catalog.json").read_text(encoding="utf-8"))
    aulas = {a["id"]: a for s in cat["subjects"] if s["id"] == disc for a in s["aulas"]}
    chaps = load_chapters(disc)
    eds = load_editais(disc)
    temas, secoes, used = [], {}, set()
    by_aula: dict[str, list] = {}
    for s in segs:
        by_aula.setdefault(s["aula"], []).append(s)
    for aid in sorted(by_aula, key=lambda x: (x.split("/")[1][0] == "c", x)):
        a = aulas.get(aid, {})
        tema = {"slug": slugify(a.get("shortTitle") or a.get("title") or aid, 5), "titulo": (a.get("shortTitle") or a.get("title") or aid)[:80], "secoes": []}
        comp = None
        if a.get("source") == "authored" and a.get("materialPath"):
            md = CONTENT_DIR / "complements" / (Path(a["materialPath"]).stem + ".md")
            if md.exists():
                comp = (md.name, [p for p in re.findall(r"^## (.+?)\s*$", md.read_text(encoding="utf-8"), re.M) if not SKIP_PART.match(p)])
        for sg in sorted(by_aula[aid], key=lambda x: x["order"]):
            ch = chaps.get(sg["id"])
            appears = any(v.get("appears") for v in imp.get(sg["id"], {}).get("contests", {}).values())
            if not ch and not appears:
                continue
            titulo = clean_title(ch["titulo"] if ch and ch["titulo"] else (sg.get("startTopic") or sg["id"]))
            slug = base = slugify(titulo)
            n = 2
            while slug in secoes:
                slug, n = f"{base}-{n}", n + 1
            lo, hi = sg.get("startPage", 0), sg.get("endPage", 0)
            if comp:
                parts = [p for p in comp[1] if any(p.lower().startswith(t.lower()[:25]) or t.lower().startswith(p.lower()[:25]) for t in sg.get("topicsCovered", []))] or comp[1]
                b = [{"complemento": comp[0], "parte": p} for p in parts]
            else:
                b = [{"aula": aid, "paginas": f"{lo}-{hi}"}]
            refs = []
            for it in eds:
                for w in it["where"]:
                    if w.get("aula") != aid:
                        continue
                    x, y = pages_of(w.get("pages", ""))
                    if (x <= hi and y >= lo) or (comp and not w.get("pages")):
                        refs.append(it["ref"])
            refs = sorted(set(refs) - used) if False else sorted(set(refs))
            d = {"titulo": titulo, "base": b, "edital": refs}
            if ch:
                d["origem"] = [{"trecho": sg["id"], "partes": "todas"}]
            d["notas"] = "" if ch else "NOVA: trecho cobrado sem capítulo escrito."
            secoes[slug] = d
            tema["secoes"].append(slug)
        if tema["secoes"]:
            k, n = tema["slug"], 2
            while any(t["slug"] == tema["slug"] for t in temas):
                tema["slug"], n = f"{k}-{n}", n + 1
            temas.append(tema)
    # item de edital sem página ligada a nenhuma seção: vai para a primeira seção da aula indicada, se houver
    covered = {r for d in secoes.values() for r in d["edital"]}
    for it in eds:
        if it["ref"] in covered:
            continue
        for w in it["where"]:
            alvo = next((s for t in temas for s in t["secoes"] if any(bb.get("aula") == w.get("aula") for bb in secoes[s]["base"])), None)
            if alvo:
                secoes[alvo]["edital"].append(it["ref"])
                covered.add(it["ref"])
                break
    return {
        "disciplina": disc,
        "versao": 1,
        "_comment": "Taxonomia do acervo. Rascunho gerado por acervo_temas_rascunho.py (uma seção por capítulo) e curado à mão.",
        "descartes": [],
        "temas": temas,
        "secoes": secoes,
        "externos": {},
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("disc")
    ap.add_argument("--gravar", action="store_true")
    ap.add_argument("--forcar", action="store_true")
    a = ap.parse_args()
    tx = build(a.disc)
    out = CONTENT_DIR / "acervo" / a.disc / "_temas.json"
    for t in tx["temas"]:
        print(f"## {t['slug']} — {t['titulo']}")
        for s in t["secoes"]:
            d = tx["secoes"][s]
            print(f"   {s:50s} {'NOVA ' if 'origem' not in d else ''}{len(d['edital'])} itens · {d['titulo']}")
    if a.gravar:
        if out.exists() and not a.forcar:
            print(f"{out} já existe (use --forcar)")
            return 1
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(tx, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"gravado {out.relative_to(CONTENT_DIR.parent)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
