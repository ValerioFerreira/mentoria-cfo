"""Fila de escrita do acervo de seções (para o agente escritor).

  python pipeline/acervo_fila.py --gerar                       (revisor) recalcula content/acervo/_secoes.json e a fila
  python pipeline/acervo_fila.py --proximos [-n 5] [--tipo NOVA|CORRECAO|FIXACAO]
  python pipeline/acervo_fila.py --reservar <id> --autor AGENTE-ESCRITA-01
  python pipeline/acervo_fila.py --liberar <id>
  python pipeline/acervo_fila.py --status

Tipos: NOVA (seção sem texto), CORRECAO (seção devolvida, ou migrada de capítulo não aprovado), FIXACAO (seção aprovada
sem questões ou com a Fixação devolvida). A ordem segue as ondas (CFO BM antes do PCPE etc.), o peso da matéria na prova
e a ordem dos temas; o escritor trabalha um grande tema por vez. Seções prontas para revisão ou com costura pendente
são do revisor e não entram na fila.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from acervo_lib import CONTEST_LABEL, CONTESTS, FILA, INDEX, build_index  # noqa: E402
from config import CONTENT_DIR  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

LOCK = FILA.with_suffix(".lock")
# concursos já atendidos pelo material: a fila de escrita começa na onda seguinte
DONE_CONTESTS = {"CBMPE_CFOA"}


def tipo_de(e: dict) -> str | None:
    if e["status"] is None:
        return "NOVA"
    if e["status"] == "DEVOLVIDO" or (e["status"] == "RASCUNHO" and e["temOrigem"]):
        return "CORRECAO"
    if e["status"] == "APROVADO" and e["fixacao"] in (None, "DEVOLVIDO", "RASCUNHO"):
        return "FIXACAO"
    return None


def exam_weight() -> dict[tuple[str, str], int]:
    """(concurso, disciplina) -> nº de questões na prova (content/contests.json)."""
    out = {}
    f = CONTENT_DIR / "contests.json"
    if f.exists():
        for key, c in json.loads(f.read_text(encoding="utf-8")).items():
            if isinstance(c, dict):
                for d, n in (c.get("exam") or {}).items():
                    out[(key, d)] = n
    return out


def gerar() -> None:
    idx = build_index()
    INDEX.write_text(json.dumps({"geradoEm": dt.datetime.now().isoformat(timespec="seconds"), "secoes": idx}, ensure_ascii=False, indent=1) + "\n",
                     encoding="utf-8")
    old = json.loads(FILA.read_text(encoding="utf-8")) if FILA.exists() else {}
    reservas = old.get("reservas", {})
    w = exam_weight()
    itens = []
    for sid, e in idx.items():
        tp = tipo_de(e)
        pend = [c for c in e["concursos"] if c not in DONE_CONTESTS] or e["concursos"]
        if not tp or not pend:
            continue
        onda = CONTESTS.index(pend[0])
        itens.append({"id": sid, "tipo": tp, "titulo": e["titulo"], "tema": f"{e['disciplina']}/{e['tema']}", "temaTitulo": e["temaTitulo"],
                      "onda": onda + 1, "concurso": CONTEST_LABEL[pend[0]], "importancia": e["importancia"]["tier"],
                      "referencia": e["referencia"], "_peso": -w.get((pend[0], e["disciplina"]), 0), "_ordem": e["ordem"]})
    # um tema inteiro antes do próximo: o tema herda a onda mais cedo e o maior peso entre as suas seções
    tema_key: dict[str, tuple] = {}
    for it in itens:  # (onda, peso da matéria, matéria, ordem didática do tema)
        k = (it["onda"], it["_peso"], it["tema"].split("/")[0], it["_ordem"])
        tema_key[it["tema"]] = min(tema_key.get(it["tema"], k), k)
    itens.sort(key=lambda it: (tema_key[it["tema"]], it["tema"], it["_ordem"]))
    for n, it in enumerate(itens, 1):
        it["posicao"] = n
        it.pop("_peso"), it.pop("_ordem")
    ids = {it["id"] for it in itens}
    reservas = {k: v for k, v in reservas.items() if k in ids}
    FILA.write_text(json.dumps({"geradoEm": dt.datetime.now().isoformat(timespec="seconds"), "itens": itens, "reservas": reservas},
                               ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    c = Counter((it["concurso"], it["tipo"]) for it in itens)
    print(f"{len(idx)} seções no índice; {len(itens)} itens na fila")
    for (conc, tp), n in sorted(c.items()):
        print(f"  {conc:8s} {tp:9s} {n}")


def load() -> dict:
    if not FILA.exists():
        raise SystemExit("fila ausente: o revisor precisa rodar pipeline/acervo_fila.py --gerar")
    return json.loads(FILA.read_text(encoding="utf-8"))


def with_lock(fn):
    for _ in range(50):
        try:
            fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            break
        except FileExistsError:
            time.sleep(0.2)
    else:
        raise SystemExit(f"fila travada por outro processo ({LOCK}); se ninguém estiver usando, apague o arquivo")
    try:
        return fn()
    finally:
        os.close(fd)
        LOCK.unlink(missing_ok=True)


def proximos(n: int, tipo: str | None) -> None:
    f = load()
    res = f["reservas"]
    livres = [it for it in f["itens"] if it["id"] not in res and (not tipo or it["tipo"] == tipo)]
    if not livres:
        print("fila vazia (ou tudo reservado)")
        return
    tema = livres[0]["tema"]
    print(f"Próximo grande tema: {livres[0]['temaTitulo']} ({tema}) · {livres[0]['concurso']}")
    for it in [x for x in livres if x["tema"] == tema][:n]:
        print(f"  {it['posicao']:4d}  {it['tipo']:9s} {it['id']:60s} {it['importancia']:5s} ref. {it['referencia']} palavras")
    outros = defaultdict(int)
    for it in livres:
        if it["tema"] != tema:
            outros[(it["temaTitulo"], it["tema"])] += 1
    if outros:
        print("Depois:", "; ".join(f"{t} ({k}, {v})" for (t, k), v in list(outros.items())[:4]))


def reservar(sid: str, autor: str) -> None:
    def go():
        f = load()
        if not any(it["id"] == sid for it in f["itens"]):
            raise SystemExit(f"{sid} não está na fila")
        if sid in f["reservas"] and f["reservas"][sid]["autor"] != autor:
            raise SystemExit(f"{sid} já reservada por {f['reservas'][sid]['autor']}")
        f["reservas"][sid] = {"autor": autor, "em": dt.datetime.now().isoformat(timespec="seconds")}
        FILA.write_text(json.dumps(f, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"{sid} reservada para {autor}")
    with_lock(go)


def liberar(sid: str) -> None:
    def go():
        f = load()
        f["reservas"].pop(sid, None)
        FILA.write_text(json.dumps(f, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"{sid} liberada")
    with_lock(go)


def status() -> None:
    idx = json.loads(INDEX.read_text(encoding="utf-8"))["secoes"]
    c = Counter((e["disciplina"], e["status"] or "SEM_TEXTO") for e in idx.values())
    for disc in sorted({d for d, _ in c}):
        print(f"{disc:30s} " + "  ".join(f"{s}={n}" for (d, s), n in sorted(c.items()) if d == disc))
    f = load()
    print(f"fila: {len(f['itens'])} itens, {len(f['reservas'])} reservados")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--gerar", action="store_true")
    ap.add_argument("--proximos", action="store_true")
    ap.add_argument("-n", type=int, default=5)
    ap.add_argument("--tipo", choices=["NOVA", "CORRECAO", "FIXACAO"])
    ap.add_argument("--reservar")
    ap.add_argument("--liberar")
    ap.add_argument("--autor")
    ap.add_argument("--status", action="store_true")
    a = ap.parse_args()
    if a.gerar:
        gerar()
    elif a.reservar:
        if not a.autor:
            raise SystemExit("informe --autor")
        reservar(a.reservar, a.autor)
    elif a.liberar:
        liberar(a.liberar)
    elif a.status:
        status()
    else:
        proximos(a.n, a.tipo)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
