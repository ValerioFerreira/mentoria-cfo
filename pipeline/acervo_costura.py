"""Aplica costuras às seções recortadas do acervo (revisor).

  python pipeline/acervo_costura.py <arquivo.json>

O JSON é {"<disc>/<slug>": {"objetivo": "...", "abertura": "texto + quadro de objetivos", "mapa": "## Mapa da seção ... ### Para fixar ..."}}.
Troca a marca "[COSTURA: abertura ...]" pela abertura, a marca "[COSTURA: ## Mapa ...]" pelo mapa, preenche o objetivo
(se vazio) e grava costura: "feita". Recusa a seção se a marca correspondente não existir.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from acervo_taxonomia import ACERVO_DIR  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ABERTURA = re.compile(r"^\[COSTURA: abertura[^\]]*\]\s*$", re.M)
MAPA = re.compile(r"^\[COSTURA: ## Mapa[^\]]*\]\s*$", re.M)


def main() -> int:
    spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    bad = 0
    for sid, d in spec.items():
        p = ACERVO_DIR / f"{sid}.md"
        t = p.read_text(encoding="utf-8")
        if "abertura" in d:
            if not ABERTURA.search(t):
                print(f"{sid}: marca de abertura ausente"); bad += 1; continue
            t = ABERTURA.sub(lambda _: d["abertura"].strip(), t, count=1)
        if "mapa" in d:
            if not MAPA.search(t):
                print(f"{sid}: marca de mapa ausente"); bad += 1; continue
            t = MAPA.sub(lambda _: d["mapa"].strip(), t, count=1)
        if d.get("objetivo"):
            t = re.sub(r'(?m)^objetivo: ".*"$', "objetivo: " + json.dumps(d["objetivo"], ensure_ascii=False), t, count=1)
        if "[COSTURA" not in t:
            t = re.sub(r'(?m)^costura: ".*"$', 'costura: "feita"', t, count=1)
        p.write_text(t, encoding="utf-8")
        print(f"{sid}: costura aplicada")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
