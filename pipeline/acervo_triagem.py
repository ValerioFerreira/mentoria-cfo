"""Triagem automática do acervo para o revisor: junta o validador a sinais de risco que ele não mede e ordena a leitura.

Sinais por seção: erros e avisos do validador; tamanho / referência; cobertura; frases (12+ palavras) repetidas dentro da
seção ou iguais às de OUTRA seção (enchimento colado); expressões de enchimento por mil palavras; frases longas; e a
importância. Grava content/acervo/_revisao/TRIAGEM.md (tabela ordenada) e triagem.json.

Uso:  python pipeline/acervo_triagem.py [--status PRONTO_PARA_REVISAO]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from acervo_lib import load_index, read_section  # noqa: E402
from acervo_taxonomia import ACERVO_DIR  # noqa: E402
from acervo_validar import section_paths, validate_fixacao, validate_section  # noqa: E402
from validate_material import fences, word_count  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

OUT = ACERVO_DIR / "_revisao"
FILLER = ["é fundamental", "é importante destacar", "é importante ressaltar", "vale ressaltar", "vale destacar", "cumpre destacar",
          "nesse sentido", "nesse contexto", "de suma importância", "torna-se essencial", "torna-se fundamental", "é essencial",
          "desempenha um papel", "papel fundamental", "papel crucial", "de forma eficiente", "de maneira eficaz", "no âmbito",
          "em suma", "dessa forma", "desse modo", "ou seja", "assim sendo", "convém lembrar", "não é demais lembrar",
          "o candidato", "o concurseiro", "a banca adora", "cai muito", "muito cobrado", "frequentemente cobrado"]
SENT = re.compile(r"(?<=[.!?])\s+")


def sentences(text: str) -> list[str]:
    nf, _ = fences(text)
    prose = "\n".join(ln for ln in nf.splitlines() if ln.strip() and not ln.lstrip().startswith(("|", "#", "```")))
    prose = re.sub(r"^>\s?", "", prose, flags=re.M)
    return [re.sub(r"\s+", " ", s).strip() for s in SENT.split(prose) if word_count(s) >= 12]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--status", default="PRONTO_PARA_REVISAO")
    a = ap.parse_args()
    idx = load_index()
    rows = []
    owner: dict[str, set[str]] = defaultdict(set)
    texts = {}
    for p in section_paths(ACERVO_DIR):
        sid = f"{p.parent.name}/{p.stem}"
        rs = read_section(sid)
        if not rs or rs[0].get("status") != a.status:
            continue
        texts[sid] = rs[1]
        for s in set(sentences(rs[1])):
            owner[s.lower()].add(sid)
    for sid, body in texts.items():
        p = ACERVO_DIR / f"{sid}.md"
        er, wa, st = validate_section(p)
        fxp = p.with_name(p.stem + ".fixacao.json")
        fx = validate_fixacao(fxp, sid, st.get("words", 0)) if fxp.exists() else (["sem Fixação"], [], {})
        sents = sentences(body)
        low = body.lower()
        dup_in = len(sents) - len({s.lower() for s in sents})
        dup_out = sorted({o for s in sents for o in owner[s.lower()] if o != sid})
        n = max(st.get("words", 1), 1)
        filler = sum(low.count(f) for f in FILLER)
        e = idx[sid]
        ratio = round(n / max(e["referencia"], 1), 2)
        cov = st.get("coverage")
        risco = (3 * len(er) + len(wa) + 2 * dup_in + 3 * len(dup_out) + max(0, filler * 1000 / n - 4)
                 + (3 if ratio < 0.5 else 0) + (2 if cov is not None and cov < 0.6 else 0)
                 + {"ALTA": 3, "MEDIA": 1}.get(e["importancia"]["tier"], 0) + len(fx[0]) * 2)
        rows.append({"secao": sid, "importancia": e["importancia"]["tier"], "palavras": n, "referencia": e["referencia"], "razao": ratio,
                     "cobertura": cov, "frasesLongas": st.get("sentenceWords"), "enchimentoPorMil": round(filler * 1000 / n, 1),
                     "repetidasDentro": dup_in, "iguaisEmOutras": dup_out, "erros": er, "avisos": wa,
                     "fixacao": {"erros": fx[0], "avisos": fx[1], **fx[2]}, "risco": round(risco, 1)})
    rows.sort(key=lambda r: -r["risco"])
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "triagem.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    md = ["# Triagem automática do acervo", "", f"{len(rows)} seções com status {a.status}, da maior para a menor nota de risco.",
          "Colunas: importância · palavras/referência · cobertura · enchimento por mil palavras · frases repetidas na seção · "
          "seções com frases iguais · erros/avisos (seção + Fixação).", "",
          "| Risco | Seção | Imp. | Palavras (razão) | Cob. | Ench. | Rep. | Iguais em | Erros/avisos |", "|---:|---|---|---|---:|---:|---:|---|---|"]
    for r in rows:
        md.append(f"| {r['risco']} | {r['secao']} | {r['importancia']} | {r['palavras']} ({r['razao']}) | {r['cobertura'] or '—'} | "
                  f"{r['enchimentoPorMil']} | {r['repetidasDentro']} | {', '.join(x.split('/')[1] for x in r['iguaisEmOutras'][:3])} | "
                  f"{len(r['erros']) + len(r['fixacao']['erros'])}/{len(r['avisos']) + len(r['fixacao']['avisos'])} |")
    (OUT / "TRIAGEM.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"{len(rows)} seções triadas -> {OUT / 'TRIAGEM.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
