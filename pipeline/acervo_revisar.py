"""Registro das decisões do revisor sobre as seções do acervo.

  python pipeline/acervo_revisar.py <disc>/<slug> APROVADO "o que conferi / corrigi"
  python pipeline/acervo_revisar.py <disc>/<slug> DEVOLVIDO "o que o autor precisa refazer" [--fixacao]

Troca o status no front matter (e no .fixacao.json, quando houver), acrescenta o parecer ao <slug>.revisao.md (sempre que
devolve; ao aprovar, só se o arquivo já existir) e registra a linha em content/acervo/_revisao/REGISTRO.md.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from acervo_taxonomia import ACERVO_DIR  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

LOG = ACERVO_DIR / "_revisao" / "REGISTRO.md"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("secao")
    ap.add_argument("decisao", choices=["APROVADO", "DEVOLVIDO"])
    ap.add_argument("nota")
    ap.add_argument("--fixacao", action="store_true", help="devolve só a Fixação (o texto fica aprovado)")
    a = ap.parse_args()
    p = ACERVO_DIR / f"{a.secao}.md"
    if not p.exists():
        raise SystemExit(f"{p} não existe")
    hoje = dt.date.today().isoformat()
    txt = p.read_text(encoding="utf-8")
    st_texto = "APROVADO" if a.fixacao else a.decisao
    txt = re.sub(r'(?m)^status: ".*"$', f'status: "{st_texto}"', txt, count=1)
    p.write_text(txt, encoding="utf-8")
    fx = p.with_name(p.stem + ".fixacao.json")
    if fx.exists():
        d = json.loads(fx.read_text(encoding="utf-8"))
        d["status"] = a.decisao
        fx.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    rev = p.with_name(p.stem + ".revisao.md")
    if a.decisao == "DEVOLVIDO" or rev.exists():
        head = "" if rev.exists() else f"# Revisão de {a.secao}\n"
        alvo = "Fixação" if a.fixacao else "seção"
        rev.write_text((rev.read_text(encoding="utf-8") if rev.exists() else head)
                       + f"\n## Parecer do revisor — {hoje} — {a.decisao} ({alvo})\n\n{a.nota}\n", encoding="utf-8")
    LOG.parent.mkdir(parents=True, exist_ok=True)
    if not LOG.exists():
        LOG.write_text("# Registro da revisão do acervo\n\n| Data | Seção | Decisão | Nota |\n|---|---|---|---|\n", encoding="utf-8")
    with LOG.open("a", encoding="utf-8") as f:
        f.write(f"| {hoje} | {a.secao} | {a.decisao}{' (Fixação)' if a.fixacao else ''} | {a.nota.replace('|', '/').replace(chr(10), ' ')} |\n")
    print(f"{a.secao}: {a.decisao}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
