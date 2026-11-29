"""Acervo de seções de conhecimento: panorama de uma disciplina para desenhar a taxonomia (Fase 1).

A seção de conhecimento é o menor assunto da matéria que um edital cobra sozinho. Este script cruza, por aula do
material-base e na ordem das páginas:
  - os itens de TODOS os editais mapeados (content/edital/<disc>.json, cfoa/, pcpe/), com páginas e trechos;
  - os trechos do planejador (content/segments) e os concursos que os cobram (content/importance);
  - os capítulos já escritos do material próprio (título e subtítulos ##, com o status).
Com isso o curador escreve content/acervo/<disc>/_temas.json (grandes temas → seções → páginas-base e origem).

Uso:  python pipeline/acervo_taxonomia.py <disciplina> [--md arquivo.md]
      python pipeline/acervo_taxonomia.py --resumo        (contagem por disciplina)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from config import CONTENT_DIR  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

SHORT = {"CBMPE_CFOA": "cfoa", "CBMPE_OFICIAL": "cfo-bm", "PCPE_AGENTE": "pcpe", "PMPE_OFICIAL": "cfo-pm",
         "CBMPE_SOLDADO": "cfhp-bm", "PMPE_SOLDADO": "cfhp-pm"}
EDITAL_TAGS = (("geral", ""), ("cfoa", "cfoa"), ("pcpe", "pcpe"))


def pages_of(spec: str) -> tuple[int, int]:
    nums = [int(n) for n in re.findall(r"\d+", str(spec))]
    return (min(nums), max(nums)) if nums else (0, 0)


def load_editais(disc: str) -> list[dict]:
    out = []
    for tag, sub in EDITAL_TAGS:
        p = CONTENT_DIR / "edital" / sub / f"{disc}.json" if sub else CONTENT_DIR / "edital" / f"{disc}.json"
        if not p.exists():
            continue
        for it in json.loads(p.read_text(encoding="utf-8"))["items"]:
            out.append({"ref": f"{tag}:{it['id']}", "item": it.get("item") or it.get("title") or "", "status": it.get("status", ""),
                        "where": it.get("where", []), "notes": it.get("notes", "")})
    return out


def load_chapters(disc: str) -> dict[str, dict]:
    vf = CONTENT_DIR / "material" / "volumes" / f"{disc}.json"
    if not vf.exists():
        return {}
    out = {}
    for v in json.loads(vf.read_text(encoding="utf-8"))["volumes"]:
        for t in v["trechos"]:
            a, s = t.split("/")[1:3]
            p = CONTENT_DIR / "material" / v["id"] / f"{a}-{s}.md"
            if not p.exists():
                continue
            txt = p.read_text(encoding="utf-8")
            tit = re.search(r'^titulo:\s*"(.*)"', txt, re.M)
            st = re.search(r'^status:\s*"?([A-Z_]+)', txt, re.M)
            heads = [h for h in re.findall(r"^## (.+?)\s*$", txt, re.M) if not h.lower().startswith("mapa d")]
            out[t] = {"path": str(p.relative_to(CONTENT_DIR.parent)).replace("\\", "/"), "titulo": tit.group(1) if tit else "",
                      "status": st.group(1) if st else "?", "heads": heads, "palavras": len(txt.split())}
    return out


def panorama(disc: str) -> str:
    segs = json.loads((CONTENT_DIR / "segments" / f"{disc}.json").read_text(encoding="utf-8"))["segments"]
    imp = json.loads((CONTENT_DIR / "importance" / "segments.json").read_text(encoding="utf-8"))["segments"]
    eds = load_editais(disc)
    chaps = load_chapters(disc)
    by_aula: dict[str, list[dict]] = defaultdict(list)
    for s in segs:
        by_aula[s["aula"]].append(s)
    items_by_aula: dict[str, list[tuple[int, int, dict, dict]]] = defaultdict(list)
    for it in eds:
        for w in it["where"]:
            a, b = pages_of(w.get("pages", ""))
            items_by_aula[w["aula"]].append((a, b, it, w))
    lines = [f"# Panorama de {disc}", ""]
    for aula in sorted(set(by_aula) | set(items_by_aula)):
        lines.append(f"## {aula}")
        for s in by_aula.get(aula, []):
            ap = [SHORT[k] for k, v in imp.get(s["id"], {}).get("contests", {}).items() if v.get("appears") and k in SHORT]
            lines.append(f"- TRECHO {s['id']} págs. {s.get('startPage')}-{s.get('endPage')} · {', '.join(ap) or 'fora dos editais'}"
                         f" · {s.get('title', '')}")
            c = chaps.get(s["id"])
            if c:
                lines.append(f"  - CAPÍTULO [{c['status']}] {c['titulo']} ({c['palavras']} palavras)")
                for h in c["heads"]:
                    lines.append(f"    - {h}")
        for a, b, it, w in sorted(items_by_aula.get(aula, []), key=lambda t: (t[0], t[1])):
            lines.append(f"- EDITAL {it['ref']} págs. {a}-{b} [{it['status']}] {it['item']} — {w.get('topic', '')}")
        lines.append("")
    sem = [it for it in eds if not it["where"]]
    if sem:
        lines.append("## Itens de edital sem lugar no material-base (lacunas)")
        lines += [f"- {it['ref']} [{it['status']}] {it['item']}" for it in sem]
    return "\n".join(lines) + "\n"


ACERVO_DIR = CONTENT_DIR / "acervo"
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def load_temas(disc: str) -> dict | None:
    p = ACERVO_DIR / disc / "_temas.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def check(disc: str) -> tuple[list[str], list[str], dict]:
    """Confere a taxonomia curada. Devolve (erros, avisos, números)."""
    errs: list[str] = []
    warns: list[str] = []
    tx = load_temas(disc)
    if tx is None:
        return [f"{disc}: falta content/acervo/{disc}/_temas.json"], [], {}
    secoes: dict = tx.get("secoes", {})
    # 1. temas × seções
    seen: dict[str, str] = {}
    for t in tx.get("temas", []):
        if not SLUG.match(t.get("slug", "")):
            errs.append(f"tema com slug inválido: {t.get('slug')!r}")
        for s in t.get("secoes", []):
            ref = s if "/" in s else s  # seção de outra matéria vem como "<disc>/<slug>"
            if "/" not in ref and ref not in secoes:
                errs.append(f"tema {t['slug']}: seção {ref} não está em 'secoes'")
            if ref in seen:
                errs.append(f"seção {ref} em dois temas ({seen[ref]} e {t['slug']})")
            seen[ref] = t["slug"]
    for s, d in secoes.items():
        if not SLUG.match(s):
            errs.append(f"slug inválido: {s!r}")
        if s not in seen:
            errs.append(f"seção {s} fora de qualquer tema")
        if not d.get("titulo"):
            errs.append(f"{s}: sem título")
        if not d.get("base"):
            errs.append(f"{s}: sem base")
    # 2. edital: refs válidos e todo item coberto
    eds = {it["ref"]: it for it in load_editais(disc)}
    covered = set()
    for s, d in secoes.items():
        for r in d.get("edital", []):
            if r not in eds:
                errs.append(f"{s}: item de edital inexistente {r}")
            covered.add(r)
    for r, outra in tx.get("externos", {}).items():
        if r not in eds:
            errs.append(f"externos: item de edital inexistente {r}")
        if not (CONTENT_DIR / "segments" / f"{outra}.json").exists():
            errs.append(f"externos: disciplina inexistente {outra}")
        covered.add(r)
    for r, it in eds.items():
        if r not in covered:
            errs.append(f"item de edital sem seção: {r} {it['item'][:70]}")
    # 3. origem: todo subtítulo dos capítulos escritos aproveitado (uma vez) ou descartado com motivo
    chaps = load_chapters(disc)
    used: dict[tuple[str, str], str] = {}
    whole: dict[str, str] = {}

    def take(trecho: str, partes, owner: str) -> None:
        c = chaps.get(trecho)
        if c is None:
            errs.append(f"{owner}: origem {trecho} sem capítulo escrito")
            return
        if partes == "todas":
            partes = list(dict.fromkeys(c["heads"]))  # capítulo com versões repetidas: subtítulo igual conta uma vez
        for h in partes:
            if h not in c["heads"]:
                errs.append(f"{owner}: '{h}' não é subtítulo de {trecho}")
                continue
            if (trecho, h) in used:
                errs.append(f"{trecho} · '{h}' usado em {used[(trecho, h)]} e {owner}")
            used[(trecho, h)] = owner

    for s, d in secoes.items():
        for o in d.get("origem", []):
            take(o["trecho"], o.get("partes", "todas"), s)
    for dsc in tx.get("descartes", []):
        if not dsc.get("motivo"):
            errs.append(f"descarte em {dsc.get('trecho')} sem motivo")
        take(dsc["trecho"], dsc.get("partes", "todas"), "descarte")
    for trecho, c in chaps.items():
        for h in c["heads"]:
            if (trecho, h) not in used:
                errs.append(f"subtítulo sem destino: {trecho} · '{h}'")
    # 4. todo trecho do planejador (que algum concurso cobra) cai em alguma seção pelas páginas-base
    segs = json.loads((CONTENT_DIR / "segments" / f"{disc}.json").read_text(encoding="utf-8"))["segments"]
    imp = json.loads((CONTENT_DIR / "importance" / "segments.json").read_text(encoding="utf-8"))["segments"]
    ranges: dict[str, list[tuple[int, int, str]]] = defaultdict(list)
    for s, d in secoes.items():
        for b in d.get("base", []):
            if "aula" in b:
                a, z = pages_of(b.get("paginas", ""))
                ranges[b["aula"]].append((a, z, s))
            else:
                cp = CONTENT_DIR / "complements" / b.get("complemento", "")
                if not b.get("complemento") or not cp.exists():
                    errs.append(f"{s}: complemento inexistente {b.get('complemento')}")
                elif b.get("parte") not in re.findall(r"^## (.+?)\s*$", cp.read_text(encoding="utf-8"), re.M):
                    errs.append(f"{s}: parte inexistente em {b['complemento']}: {b.get('parte')!r}")
    orphan = []
    for sg in segs:
        if not any(v.get("appears") for v in imp.get(sg["id"], {}).get("contests", {}).values()):
            continue
        lo, hi = sg.get("startPage", 0), sg.get("endPage", 0)
        if sg["aula"].split("/")[1].startswith("c"):
            continue  # complementos: ligados pela parte do complemento, não por página
        if not any(a <= hi and z >= lo for a, z, _ in ranges.get(sg["aula"], [])):
            orphan.append(sg["id"])
    for o in orphan:
        errs.append(f"trecho do planejador sem seção de destino: {o}")
    nova = sum(1 for d in secoes.values() if not d.get("origem"))
    nums = {"temas": len(tx.get("temas", [])), "secoes": len(secoes), "novas": nova, "migradas": len(secoes) - nova,
            "itens": len(eds), "subtitulos": sum(len(c["heads"]) for c in chaps.values())}
    return errs, warns, nums


def taxonomia_md() -> str:
    """Resumo legível de todas as taxonomias curadas (para o dono conferir a granularidade)."""
    out = ["# Acervo de seções de conhecimento — taxonomias curadas", "",
           "Gerado por `pipeline/acervo_taxonomia.py --taxonomia-md`. Legenda: **[nova]** = a escrever; "
           "**[aproveitada]** = recortada de capítulos já escritos (entre parênteses, quantos estão aprovados).", ""]
    for p in sorted(ACERVO_DIR.glob("*/_temas.json")):
        disc = p.parent.name
        tx = json.loads(p.read_text(encoding="utf-8"))
        chaps = load_chapters(disc)
        sec = tx["secoes"]
        nova = sum(1 for d in sec.values() if not d.get("origem"))
        out += [f"## {disc} — {len(tx['temas'])} temas, {len(sec)} seções ({nova} novas)", ""]
        for t in tx["temas"]:
            out.append(f"### {t['titulo']}")
            for s in t["secoes"]:
                d = sec.get(s, {})
                orig = d.get("origem", [])
                if orig:
                    st = [chaps.get(o["trecho"], {}).get("status", "?") for o in orig]
                    tag = f"[aproveitada: {sum(1 for x in st if x == 'APROVADO')}/{len(st)} aprovadas]"
                else:
                    tag = "[nova]"
                out.append(f"- {d.get('titulo', s)} {tag}")
            out.append("")
    return "\n".join(out) + "\n"


def resumo() -> None:
    for f in sorted((CONTENT_DIR / "segments").glob("*.json")):
        disc = f.stem
        segs = json.loads(f.read_text(encoding="utf-8"))["segments"]
        eds = load_editais(disc)
        chaps = load_chapters(disc)
        aprov = sum(1 for c in chaps.values() if c["status"] == "APROVADO")
        print(f"{disc:34s} trechos {len(segs):4d}  capítulos {len(chaps):4d} (aprovados {aprov:4d})  itens de edital {len(eds):4d}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("disc", nargs="?")
    ap.add_argument("--md")
    ap.add_argument("--resumo", action="store_true")
    ap.add_argument("--check", action="store_true", help="confere content/acervo/<disc>/_temas.json")
    ap.add_argument("--taxonomia-md", action="store_true", help="grava content/acervo/_taxonomia.md")
    a = ap.parse_args()
    if a.taxonomia_md:
        f = ACERVO_DIR / "_taxonomia.md"
        f.write_text(taxonomia_md(), encoding="utf-8")
        print(f"gravado em {f}")
        return 0
    if a.check and a.disc:
        errs, warns, nums = check(a.disc)
        print(f"{a.disc}: {nums}")
        for e in errs:
            print("ERRO:", e)
        for w in warns:
            print("AVISO:", w)
        print(f"{len(errs)} erro(s), {len(warns)} aviso(s)")
        return 1 if errs else 0
    if a.resumo or not a.disc:
        resumo()
        return 0
    txt = panorama(a.disc)
    if a.md:
        Path(a.md).write_text(txt, encoding="utf-8")
        print(f"gravado em {a.md}")
    else:
        print(txt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
