"""Fila e progresso da correção do acervo a partir da auditoria didática r2.

Uso:
  python pipeline/acervo_correcoes.py --status
  python pipeline/acervo_correcoes.py --pendentes <disciplina> [-n 12]   # seções com ERRO ainda sem registro, ALTA primeiro
  python pipeline/acervo_correcoes.py --achados <disciplina>/<slug>     # os achados ERRO e DUVIDA da seção, para o corretor

Registro (feito pelo corretor): content/acervo/_revisao/didatica/r2/_correcoes/<disciplina>.md, um bloco por seção:
  ## `<disciplina>/<slug>`
  (uma linha por achado: CORRIGIDO | PARCIAL | FALSO | DUVIDA, com a prova e o que mudou)
Seção com bloco nesse arquivo conta como tratada. Os vereditos da fase A (_verificacao/) também contam como
fonte: as seções verificadas ali entram na fila com a marca "fase A" (correção já pronta, só aplicar).
"""
from __future__ import annotations

import argparse
import csv
import glob
import os
import re
import sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R2 = os.path.join(ROOT, "content", "acervo", "_revisao", "didatica", "r2")
COR = os.path.join(R2, "_correcoes")
PESO = {"ALTA": 3, "MEDIA": 2, "MÉDIA": 2, "BAIXA": 1}
ORDEM = ["biologia", "direito-administrativo", "direito-constitucional", "estatistica", "lingua-portuguesa", "quimica",
         "informatica", "direito-penal-militar", "lingua-espanhola", "legislacoes-pe", "fisica", "matematica",
         "lingua-inglesa"]


def achados():
    with open(os.path.join(R2, "achados.csv"), encoding="utf-8") as f:
        rows = list(csv.reader(f, delimiter=";"))[1:]
    out = defaultdict(list)
    for r in rows:
        if len(r) >= 5 and r[2] in ("ERRO", "DUVIDA"):
            out[r[1]].append(r)
    return out


def fase_a() -> set[str]:
    s = set()
    for p in glob.glob(os.path.join(R2, "_verificacao", "*.md")):
        s |= set(re.findall(r"^## `([a-z0-9-]+/[a-z0-9-]+)`", open(p, encoding="utf-8").read(), re.M))
    return s


def tratadas() -> set[str]:
    s = set()
    for p in glob.glob(os.path.join(COR, "*.md")):
        s |= set(re.findall(r"^## `([a-z0-9-]+/[a-z0-9-]+)`", open(p, encoding="utf-8").read(), re.M))
    return s


def fila(d: str):
    a, feitas, va = achados(), tratadas(), fase_a()
    itens = []
    for sid, rows in a.items():
        if not sid.startswith(d + "/") or sid in feitas:
            continue
        erros = [r for r in rows if r[2] == "ERRO"]
        if not erros and sid not in va:
            continue
        alta = sum(1 for r in erros if r[3].upper() in ("ALTA",))
        itens.append((-(sid in va), -alta, -sum(PESO.get(r[3].upper(), 1) for r in erros), sid, len(erros), alta))
    return sorted(itens)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--pendentes")
    ap.add_argument("-n", type=int, default=12)
    ap.add_argument("--achados")
    a = ap.parse_args()
    if a.pendentes:
        for fa, _, _, sid, n, alta in fila(a.pendentes)[: a.n]:
            print(f"{sid}\t{n} ERRO ({alta} ALTA){' · fase A' if fa else ''}")
    if a.achados:
        for r in achados().get(a.achados, []):
            print(f"- [{r[2]} {r[3]}] {r[4]} | fonte: {r[5]} | evidência: {r[6] if len(r) > 6 else ''}")
        if a.achados in fase_a():
            print("- Esta seção tem vereditos da fase A em _verificacao/ (pares de correção prontos).")
    if a.status:
        tot = Counter()
        for d in ORDEM:
            f = fila(d)
            t = len([s for s in tratadas() if s.startswith(d + "/")])
            print(f"{d:24} tratadas {t:3} · pendentes {len(f):3} (com ALTA: {sum(1 for x in f if x[5])})")
            tot["t"] += t
            tot["p"] += len(f)
        print(f"TOTAL tratadas {tot['t']} · pendentes {tot['p']}")


if __name__ == "__main__":
    main()
