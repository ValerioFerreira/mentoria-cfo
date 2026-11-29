"""PDF de um grande tema do acervo de seções (content/acervo/_pdfs.json): monta um `Volume` com kind="acervo".

Cada seção vira um "capítulo" do motor (o template fala em seções quando kind="acervo"); a Fixação de cada seção vai para
o fim, agrupada por seção; a apresentação é gerada a partir do `objetivo` de cada seção. Os dados das questões do banco
vêm do cache pipeline/.cache/acervo/questoes/_pdf.json (em web/: npx tsx scripts/material-questoes.ts --acervo-pdf).
"""
from __future__ import annotations

import datetime as dt
import json
import re
from pathlib import Path

from acervo_lib import load_index
from acervo_taxonomia import ACERVO_DIR
from validate_material import ROOT, parse_front_matter

from .load import Chapter, ContentError, Question, Volume, _norm_answer, _origin, subject_names

PDFS_JSON = ACERVO_DIR / "_pdfs.json"
QCACHE = ROOT / "pipeline" / ".cache" / "acervo" / "questoes" / "_pdf.json"
OUT_DIR = ROOT / "material-pdf" / "acervo"
INDEX_JSON = ACERVO_DIR / "_pdfs-index.json"


def pdf_specs() -> dict:
    if not PDFS_JSON.exists():
        raise ContentError("falta content/acervo/_pdfs.json: rode pipeline/acervo_pdfs.py --gravar")
    return json.loads(PDFS_JSON.read_text(encoding="utf-8"))


def pdf_file(pid: str) -> Path:
    d, t = pid.split("/", 1)
    return OUT_DIR / d / f"{t}.pdf"


def _qcache() -> dict:
    if not QCACHE.exists():
        raise ContentError(f"falta o cache de questões {QCACHE}; rode (em web/) npx tsx scripts/material-questoes.ts --acervo-pdf")
    return {q["id"]: q for q in json.loads(QCACHE.read_text(encoding="utf-8"))["questoes"]}


def _apresentacao(subject: str, title: str, n: int, nq: int) -> str:
    q = f" e {nq} questões comentadas no fim, agrupadas por seção" if nq else ""
    return (f"Este material de {subject} reúne {n} {'seção' if n == 1 else 'seções'} sobre **{title}**{q}. "
            "Cada seção trata de um assunto e pode ser lida sozinha: abre com os objetivos, desenvolve a teoria com exemplos, "
            "quadros e esquemas e fecha com o mapa da seção e os pontos para fixar.")


def load_pdf(pid: str) -> Volume:
    spec = pdf_specs()["pdfs"].get(pid)
    if not spec:
        raise ContentError(f"{pid}: não está em content/acervo/_pdfs.json")
    idx = load_index()
    subject = spec["disciplina"]
    vol = Volume(id=pid, subject=subject, subject_name=subject_names().get(subject, subject), number=0, title=spec["titulo"],
                 subtitle="", wave=0, contests=spec.get("concursos", []), contest_labels=[], dir=ACERVO_DIR / subject,
                 intro={}, kind="acervo")
    qc = None
    dates: list[str] = []
    items: list[Question] = []
    aprender = []
    for n, sid in enumerate(spec["secoes"], start=1):
        disc, slug = sid.split("/", 1)
        p = ACERVO_DIR / disc / f"{slug}.md"
        if not p.exists():
            raise ContentError(f"{pid}: falta a seção {sid}")
        meta, body, err = parse_front_matter(p.read_text(encoding="utf-8").replace("\r\n", "\n"))
        if err:
            raise ContentError(f"{p}: {'; '.join(err)}")
        vol.statuses[sid] = meta.get("status", "")
        e = idx.get(sid, {})
        imp = e.get("importancia", {})
        vol.chapters.append(Chapter(trecho=sid, number=n, title=meta.get("titulo") or e.get("titulo", slug), path=p, meta=meta, body=body,
                                    importance=int(imp.get("score") or 0), tier=imp.get("tier", "")))
        obj = (meta.get("objetivo") or "").strip().rstrip(".")
        aprender.append(f"- **{meta.get('titulo') or slug}**" + (f": {obj[0].lower() + obj[1:]}." if obj else "."))
        rv = p.with_name(f"{slug}.revisao.md")
        if rv.exists():
            dates += re.findall(r"20\d\d-\d\d-\d\d", rv.read_text(encoding="utf-8"))
        fx = p.with_name(f"{slug}.fixacao.json")
        if not fx.exists():
            continue
        f = json.loads(fx.read_text(encoding="utf-8"))
        vol.statuses[f"{sid} · fixação"] = f.get("status", "")
        for q in f.get("questoes", []):
            qc = qc if qc is not None else _qcache()
            src = qc.get(q["id"])
            if not src:
                raise ContentError(f"{pid}: a questão {q['id']} ({sid}) não está no cache; rode material-questoes.ts --acervo-pdf")
            if src.get("status") and src["status"] != "APPROVED":
                raise ContentError(f"{pid}: a questão {q['id']} ({sid}) está {src['status']} no banco: tire-a da Fixação")
            kind = src.get("tipo", "MULTIPLA_ESCOLHA")
            if _norm_answer(src.get("gabarito", q["gabarito"]), kind) != _norm_answer(q["gabarito"], kind):
                raise ContentError(f"{pid}: gabarito de {q['id']} diverge entre a Fixação ({q['gabarito']}) e o banco ({src.get('gabarito')})")
            opts = [(a["letra"], a["texto"]) for a in (src.get("alternativas") or [])] if kind != "CERTO_ERRADO" else []
            items.append(Question(id=q["id"], number=0, chapter=sid, kind=kind, origin=_origin(src), base_text=src.get("textoBase"),
                                  statement=src.get("enunciado") or "", options=opts, answer=_norm_answer(q["gabarito"], kind),
                                  comment=q.get("comentario", ""), option_comments=q.get("alternativas") or {},
                                  has_figure=bool(src.get("temFigura"))))
        for q in f.get("ineditas", []):
            kind = q.get("tipo", "MULTIPLA_ESCOLHA")
            opts = sorted((q.get("alternativas_texto") or {}).items()) if kind != "CERTO_ERRADO" else []
            items.append(Question(id=q["id"], number=0, chapter=sid, kind=kind, origin="Inédita MentorIA", base_text=q.get("textoBase"),
                                  statement=q.get("enunciado", ""), options=opts, answer=_norm_answer(q["gabarito"], kind),
                                  comment=q.get("comentario", ""), option_comments=q.get("alternativas") or {}))
    for n, q in enumerate(items, start=1):
        q.number = n
    vol.questions = items
    vol.intro = {"Apresentação": _apresentacao(vol.subject_name, vol.title, len(vol.chapters), len(items)),
                 "O que você vai aprender": "\n".join(aprender)}
    vol.updated_iso = max(dates) if dates else dt.date.today().isoformat()
    return vol
