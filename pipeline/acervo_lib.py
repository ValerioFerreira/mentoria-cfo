"""Acervo de seções de conhecimento: funções comuns às ferramentas (índice, texto-fonte, régua de tamanho, concursos).

Uma seção é `<disc>/<slug>`; a taxonomia fica em content/acervo/<disc>/_temas.json e o texto em
content/acervo/<disc>/<slug>.md. O índice global (content/acervo/_secoes.json, gerado por `acervo_fila.py --gerar`)
traz, por seção: tema, ordem, trechos do planejador que ela cobre, concursos, importância, referência de tamanho e status.
"""
from __future__ import annotations

import json
import re
from collections import Counter
from functools import lru_cache
from pathlib import Path

from acervo_taxonomia import ACERVO_DIR, load_editais, load_temas, pages_of
from config import CONTENT_DIR
from validate_material import parse_front_matter, word_count

INDEX = ACERVO_DIR / "_secoes.json"
FILA = ACERVO_DIR / "_fila-escrita.json"
CONTESTS = ["CBMPE_CFOA", "CBMPE_OFICIAL", "PCPE_AGENTE", "PMPE_OFICIAL", "CBMPE_SOLDADO", "PMPE_SOLDADO"]  # ordem das ondas
CONTEST_LABEL = {"CBMPE_CFOA": "CFOA", "CBMPE_OFICIAL": "CFO BM", "PCPE_AGENTE": "PCPE", "PMPE_OFICIAL": "CFO PM",
                 "CBMPE_SOLDADO": "CFHP BM", "PMPE_SOLDADO": "CFHP PM"}
BAND = (0.50, 1.10)  # faixa usual em relação à referência (não é meta)
FLOOR = 0.35  # abaixo disso a seção virou resumo: ERRO
COMPLEMENT_DENSITY = 0.75  # o complemento já é texto enxuto: a referência equivale a ele / 0,75


def disciplines() -> list[str]:
    return sorted(p.parent.name for p in ACERVO_DIR.glob("*/_temas.json"))


@lru_cache(maxsize=None)
def segments(disc: str) -> list[dict]:
    return json.loads((CONTENT_DIR / "segments" / f"{disc}.json").read_text(encoding="utf-8"))["segments"]


@lru_cache(maxsize=None)
def importance() -> dict:
    return json.loads((CONTENT_DIR / "importance" / "segments.json").read_text(encoding="utf-8"))["segments"]


@lru_cache(maxsize=None)
def metrics(disc: str) -> dict[str, dict]:
    f = CONTENT_DIR / "material" / "metrics" / f"{disc}.json"
    return {r["id"]: r for r in json.loads(f.read_text(encoding="utf-8"))["trechos"]} if f.exists() else {}


@lru_cache(maxsize=None)
def complement_aulas() -> dict[str, str]:
    """arquivo do complemento (.md) -> aula cNN que o usa (catalog: materialPath complementos/<nome>.pdf)."""
    cat = json.loads((CONTENT_DIR / "catalog.json").read_text(encoding="utf-8"))
    out = {}
    for s in cat["subjects"]:
        for a in s.get("aulas", []):
            mp = a.get("materialPath") or ""
            m = re.search(r"complementos/([^/]+)\.pdf$", mp)
            if m:
                out[m.group(1) + ".md"] = a["id"]
    return out


def complement_part(file: str, parte: str) -> str:
    txt = (CONTENT_DIR / "complements" / file).read_text(encoding="utf-8")
    m = re.search(r"(?ms)^## " + re.escape(parte) + r"\s*$\n(.*?)(?=^## |\Z)", txt)
    return m.group(1).strip() if m else ""


def section_trechos(disc: str, sec: dict) -> list[str]:
    """Trechos do planejador que a seção cobre: sobreposição das páginas-base com o trecho, ou o trecho do complemento."""
    out = []
    for b in sec.get("base", []):
        if "aula" in b:
            a, z = pages_of(b["paginas"])
            for s in segments(b["aula"].split("/")[0]):
                if s["aula"] == b["aula"] and s.get("startPage", 0) <= z and s.get("endPage", 0) >= a:
                    out.append(s["id"])
        else:
            aula = complement_aulas().get(b.get("complemento", ""))
            if aula:
                out += [s["id"] for s in segments(aula.split("/")[0]) if s["aula"] == aula]
    return list(dict.fromkeys(out))


def reference_words(disc: str, sec: dict) -> int:
    """Régua de tamanho: palavras de teoria do material-base nas páginas-base (palavras por página do trecho × páginas)."""
    total = 0.0
    for b in sec.get("base", []):
        if "aula" in b:
            a, z = pages_of(b["paginas"])
            for s in segments(b["aula"].split("/")[0]):
                if s["aula"] != b["aula"]:
                    continue
                lo, hi = max(a, s.get("startPage", 0)), min(z, s.get("endPage", 0))
                if lo > hi:
                    continue
                mt = metrics(s["id"].split("/")[0]).get(s["id"])
                wpp = (mt or {}).get("source", {}).get("wordsPerPage") or 250
                total += wpp * (hi - lo + 1)
        else:
            total += word_count(complement_part(b["complemento"], b["parte"])) / COMPLEMENT_DENSITY
    return int(round(total, -1))


def section_contests(disc: str, sec: dict, trechos: list[str]) -> list[str]:
    imp = importance()
    got = {c for t in trechos for c, v in imp.get(t, {}).get("contests", {}).items() if v.get("appears")}
    eds = {it["ref"]: it for it in load_editais(disc)}
    for r in sec.get("edital", []):
        for w in eds.get(r, {}).get("where", []):
            for t in w.get("segments", []):
                got |= {c for c, v in imp.get(t, {}).get("contests", {}).items() if v.get("appears")}
    return [c for c in CONTESTS if c in got]


def section_importance(trechos: list[str]) -> tuple[int, str]:
    best = (0, "BASE")
    for t in trechos:
        mt = metrics(t.split("/")[0]).get(t)
        if mt and (mt["importance"].get("score") or 0) > best[0]:
            best = (mt["importance"]["score"], mt["importance"]["tier"])
    return best


def section_file(sid: str) -> Path:
    disc, slug = sid.split("/", 1)
    return ACERVO_DIR / disc / f"{slug}.md"


def read_section(sid: str) -> tuple[dict, str] | None:
    p = section_file(sid)
    if not p.exists():
        return None
    meta, body, _ = parse_front_matter(p.read_text(encoding="utf-8").replace("\r\n", "\n"))
    return meta, body


def build_index() -> dict:
    out = {}
    for disc in disciplines():
        tx = load_temas(disc)
        n = 0
        for t in tx["temas"]:
            for slug in t["secoes"]:
                if "/" in slug:
                    continue  # seção de outra matéria: indexada lá
                sec = tx["secoes"][slug]
                n += 1
                sid = f"{disc}/{slug}"
                trechos = section_trechos(disc, sec)
                score, tier = section_importance(trechos)
                rs = read_section(sid)
                fx = ACERVO_DIR / disc / f"{slug}.fixacao.json"
                out[sid] = {
                    "disciplina": disc, "slug": slug, "titulo": sec["titulo"], "tema": t["slug"], "temaTitulo": t["titulo"], "ordem": n,
                    "base": sec["base"], "edital": sec.get("edital", []), "trechos": trechos,
                    "concursos": section_contests(disc, sec, trechos), "importancia": {"score": score, "tier": tier},
                    "referencia": reference_words(disc, sec), "temOrigem": bool(sec.get("origem")),
                    "status": rs[0].get("status") if rs else None, "costura": rs[0].get("costura") if rs else None,
                    "fixacao": json.loads(fx.read_text(encoding="utf-8")).get("status") if fx.exists() else None,
                }
    return out


def load_index() -> dict:
    if not INDEX.exists():
        raise SystemExit("índice ausente: rode pipeline/acervo_fila.py --gerar")
    return json.loads(INDEX.read_text(encoding="utf-8"))["secoes"]


def source_pages(sec: dict, only: str | None = None) -> list[tuple[str, int, str]]:
    """Páginas de teoria (pageMap = T) das bases da seção, limpas de cabeçalho e rodapé: [(aula, página, texto)]."""
    from textutil import aula_key_map, load_pages  # noqa: PLC0415
    bidi = re.compile(r"[​-‏‪-‮⁦-⁩﻿]+")
    out = []
    for b in sec.get("base", []):
        if "aula" not in b:
            continue
        disc = b["aula"].split("/")[0]
        struct = {a["id"]: a for a in json.loads((CONTENT_DIR / "structure" / f"{disc}.json").read_text(encoding="utf-8"))["aulas"]}
        pm = struct.get(b["aula"], {}).get("pageMap", "")
        key = aula_key_map().get(b["aula"])
        if not key:
            continue
        pages = {p["n"]: bidi.sub(" ", p["text"]) for p in load_pages(key)["pages"]}
        freq = Counter(ln.strip() for t in pages.values() for ln in set(t.splitlines()) if ln.strip())
        noisy = {ln for ln, c in freq.items() if c > 0.5 * len(pages) and len(ln) < 120}
        a, z = pages_of(b["paginas"])
        nums = [n for n in range(a, z + 1) if n - 1 < len(pm) and pm[n - 1] == "T"] or list(range(a, z + 1))
        if only:
            x, _, y = only.partition("-")
            nums = [n for n in nums if int(x) <= n <= int(y or x)]
        for n in nums:
            lines = [re.sub(r"[ \t]+", " ", ln).strip() for ln in pages.get(n, "").splitlines()]
            out.append((b["aula"], n, "\n".join(ln for ln in lines if ln and ln not in noisy)))
    return out


def fine_headings(sec: dict) -> list[tuple[str, int, str]]:
    """Subtítulos do material-base dentro das páginas-base (cache de headings.py)."""
    from config import subject_by_prefix  # noqa: PLC0415
    pref = {v.id if hasattr(v, "id") else v: k for k, v in subject_by_prefix().items()}
    out = []
    for b in sec.get("base", []):
        if "aula" not in b:
            continue
        disc, aula = b["aula"].split("/")
        if not aula.startswith("a"):
            continue
        f = CONTENT_DIR.parent / "pipeline" / ".cache" / "headings" / f"{pref.get(disc)}_{int(aula[1:]) + 1:03d}.json"
        if not f.exists():
            continue
        a, z = pages_of(b["paginas"])
        for h in json.loads(f.read_text(encoding="utf-8"))["headings"]:
            if a <= h["page"] <= z and len(h["text"]) > 3 and re.search(r"[A-Za-zÀ-ú]{3}", h["text"]):
                out.append((b["aula"], h["page"], h["text"].strip()))
    return out
