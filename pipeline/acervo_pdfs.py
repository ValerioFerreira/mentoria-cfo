"""Acervo de seções (Fase 3): edital → seções → PDFs de cada concurso.

Regra de inclusão: a seção entra no PDF do concurso K quando um trecho do planejador que ela cobre aparece no
edital de K (`appears` em content/importance/segments.json, o mesmo critério do planejador) ou quando um item de
edital que ela cita leva a um trecho de K (ver `acervo_lib.section_contests`). Um PDF = um grande tema da matéria
(content/acervo/<disc>/_temas.json), só com as seções do concurso, na ordem do tema; um tema pode usar seção de outra
matéria. Conjunto de seções igual = mesmo arquivo para todos os concursos (id `<disc>/<tema>` quando o tema vai
inteiro; senão `<disc>/<tema>~<hash>`). Combo = união dos membros.

Grava content/acervo/_pdfs.json (`--gravar`) e confere, por concurso:
  - TRECHO SEM DESTINO (erro): trecho do planejador do concurso que nenhuma seção de PDF do concurso cobre
    (a diretriz da atividade ficaria sem página);
  - SEÇÃO NÃO APROVADA (erro): seção que entra num PDF e não está APROVADA (texto) — Fixação não aprovada é aviso;
  - ITEM SEM SEÇÃO (aviso): item do edital do concurso que nenhuma seção cita (pode estar coberto pela página-base).

Uso:  python pipeline/acervo_pdfs.py [--concurso CBMPE_OFICIAL ...] [--gravar] [--md relatorio.md]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from acervo_lib import CONTEST_LABEL, importance, load_index  # noqa: E402
from acervo_taxonomia import ACERVO_DIR, load_editais, load_temas  # noqa: E402
from config import CONTENT_DIR  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

PDFS = ACERVO_DIR / "_pdfs.json"
COMBOS = {"CBMPE_COMBO": ["CBMPE_OFICIAL", "CBMPE_SOLDADO"], "PMPE_COMBO": ["PMPE_OFICIAL", "PMPE_SOLDADO"]}
LABEL = {**CONTEST_LABEL, "CBMPE_COMBO": "Combo CBMPE", "PMPE_COMBO": "Combo PMPE"}


def contests() -> dict:
    return json.loads((CONTENT_DIR / "contests.json").read_text(encoding="utf-8"))


def members(k: str) -> list[str]:
    return COMBOS.get(k, [k])


def contest_trechos(k: str) -> set[str]:
    imp = importance()
    ms = members(k)
    return {t for t, v in imp.items() if any(v.get("contests", {}).get(m, {}).get("appears") for m in ms)}


def plan(k: str, idx: dict) -> tuple[list[dict], dict]:
    subjects = contests()[members(k)[0]]["subjects"] if k not in COMBOS else contests()[k]["subjects"]
    ms = set(members(k))
    pdfs, rep = [], {"trechoSemDestino": [], "naoAprovada": [], "fixacaoPendente": [], "itemSemSecao": [], "semAcervo": []}
    covered: set[str] = set()
    for disc in subjects:
        tx = load_temas(disc)
        if tx is None:
            rep["semAcervo"].append(disc)
            continue
        for ti, tema in enumerate(tx["temas"]):
            secs = []
            for slug in tema["secoes"]:
                sid = slug if "/" in slug else f"{disc}/{slug}"
                e = idx.get(sid)
                if e and ms & set(e["concursos"]):
                    secs.append(sid)
            if not secs:
                continue
            full = len(secs) == len(tema["secoes"])
            pid = f"{disc}/{tema['slug']}" if full else f"{disc}/{tema['slug']}~{hashlib.sha1('|'.join(secs).encode()).hexdigest()[:6]}"
            pdfs.append({"id": pid, "disciplina": disc, "tema": tema["slug"], "titulo": tema["titulo"], "ordem": ti + 1,
                         "inteiro": full, "secoes": secs})
            for sid in secs:
                e = idx[sid]
                covered |= set(e["trechos"])
                if e["status"] != "APROVADO":
                    rep["naoAprovada"].append(f"{sid} ({e['status']})")
                elif e["fixacao"] not in ("APROVADO", None):
                    rep["fixacaoPendente"].append(f"{sid} ({e['fixacao']})")
    subj = set(subjects)
    rep["trechoSemDestino"] = sorted(t for t in contest_trechos(k) if t.split("/")[0] in subj and t not in covered)
    # itens do edital do concurso sem seção que os cite
    cited = {r for e in idx.values() for r in e["edital"]}
    for disc in subjects:
        tx = load_temas(disc) or {}
        ext = set((tx.get("externos") or {}).keys())
        ktr = contest_trechos(k)
        for it in load_editais(disc):
            segs = {t for w in it["where"] for t in w.get("segments", [])}
            if segs and not (segs & ktr):
                continue  # item de outro concurso
            tag = it["ref"].split(":")[0]
            if tag == "cfoa" and "CBMPE_CFOA" not in ms or tag == "pcpe" and "PCPE_AGENTE" not in ms:
                continue
            if tag == "geral" and ms <= {"CBMPE_CFOA", "PCPE_AGENTE"}:
                continue
            if it["ref"] not in cited and it["ref"] not in ext:
                rep["itemSemSecao"].append(f"{disc} {it['ref']} {it['item'][:70]}")
    return pdfs, rep


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--concurso", nargs="*")
    ap.add_argument("--gravar", action="store_true")
    ap.add_argument("--md")
    a = ap.parse_args()
    idx = load_index()
    ks = a.concurso or list(contests().keys())
    out = {"geradoEm": date.today().isoformat(), "pdfs": {}, "concursos": {}}
    if PDFS.exists() and a.concurso:
        old = json.loads(PDFS.read_text(encoding="utf-8"))
        out["pdfs"], out["concursos"] = old.get("pdfs", {}), old.get("concursos", {})
    md = [f"# Conferência edital → seções → PDFs ({out['geradoEm']})", ""]
    errs = 0
    for k in ks:
        pdfs, rep = plan(k, idx)
        out["concursos"][k] = {"rotulo": LABEL.get(k, k), "pdfs": [p["id"] for p in pdfs], "conferencia": {x: len(v) for x, v in rep.items()}}
        for p in pdfs:
            prev = out["pdfs"].get(p["id"])
            conc = sorted(set((prev or {}).get("concursos", [])) | {k})
            out["pdfs"][p["id"]] = {**{x: p[x] for x in ("disciplina", "tema", "titulo", "ordem", "inteiro", "secoes")}, "concursos": conc}
        e = len(rep["trechoSemDestino"]) + len(rep["naoAprovada"])
        errs += e
        n_sec = sum(len(p["secoes"]) for p in pdfs)
        line = (f"{LABEL.get(k, k):12s} {len(pdfs):3d} PDFs · {n_sec:4d} seções · trecho sem destino {len(rep['trechoSemDestino'])} · "
                f"não aprovada {len(rep['naoAprovada'])} · Fixação pendente {len(rep['fixacaoPendente'])} · "
                f"item sem seção {len(rep['itemSemSecao'])} · matéria sem acervo {len(rep['semAcervo'])}")
        print(line)
        md += [f"## {LABEL.get(k, k)}", "", line, ""]
        for x, v in rep.items():
            if v:
                md += [f"### {x} ({len(v)})", ""] + [f"- {y}" for y in v[:200]] + [""]
    if a.gravar:
        PDFS.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"gravado {PDFS} ({len(out['pdfs'])} PDFs)")
    if a.md:
        Path(a.md).write_text("\n".join(md) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
