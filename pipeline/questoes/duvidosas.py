"""Lista das questões com dúvida de gabarito ou de enunciado (axioma de 26/11/2026).

Regra do dono: questão com dúvida sobre o gabarito ou o enunciado sai do sistema (status RETIRED,
classifiedBy MANUAL). Este script junta os motivos já registrados pelos autores e revisores e grava
`content/questoes/retiradas-duvida.json`, que `web/scripts/questoes-retirar-duvidosas.ts` aplica no banco.

Fontes lidas (não reanalisa questão nenhuma):
  - descartes dos comentários (content/questoes/comentarios/**.json, campo "descartes");
  - revisões da Fixação com veredito DESCARTE (campo "revisaoNotas");
  - descartes das Fixações do material próprio (content/material/**/fixacao.json) e do acervo
    (content/acervo/**.fixacao.json, campo "descartes"), SÓ quando o motivo é dúvida de conteúdo
    (excedente de cota, banca, equilíbrio, repetição e estilo não contam);
  - a lista manual MANUAL abaixo (dúvidas registradas em texto livre nas notas).

Questões cujo único motivo é figura entram com "categoria": "figura"; o aplicador só as retira se a
questão não tiver imagem no banco (figura de fato ausente).

Uso: pipeline/.venv/Scripts/python pipeline/questoes/duvidosas.py [--resumo]
"""
from __future__ import annotations

import datetime as dt
import glob
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "content" / "questoes" / "retiradas-duvida.json"

# Dúvidas registradas fora dos campos estruturados (notas das Fixações, relatórios de revisão).
MANUAL = {
    "tec_2919631": "Gabarito do banco (A) diverge da gramática (D) em 'pese a' (revisão do acervo, 25/11/2026).",
    "tec_4005350": "Enunciado grafa 'perdeis' sem acento (correto: perdéis) (revisão do acervo, 25/11/2026).",
    "tec_4005360": "Gabarito discutível (Fixação de substantivos: gênero, acervo, 24/11/2026).",
    "tec_1663461": "Gabarito B incorreto: arquivo do Google Drive não abre direto no Office 365 on-line (acervo, 24/11/2026).",
    "tec_2919637": "Gabarito divergente: banco D, Fixação comentada como B; enunciado 'INCORRETA' ambíguo (PDFs do acervo, 26/11/2026).",
    # EC 142/2026 (3/12/2026): art. 144 sem a polícia ferroviária federal e com as polícias municipais (09/12/2026).
    "tec_705792": "EC 142/2026: a assertiva III (polícia ferroviária federal) deixou de estar correta; o gabarito C não vale mais.",
    "tec_841572": "EC 142/2026: o enunciado apresenta como vigente o rol antigo do art. 144 (com a polícia ferroviária federal).",
    "tec_843242": "EC 142/2026: o rol do art. 144 passou a incluir as polícias municipais e perdeu a ferroviária federal; nenhuma alternativa traz o rol atual.",
    "tec_2288623": "EC 142/2026: a alternativa D (rol antigo, com a polícia ferroviária federal) deixou de ser correta; a questão pede a incorreta e ficou com duas.",
    "tec_2921189": "EC 142/2026: a alternativa E (polícia ferroviária federal no art. 144) deixou de ser correta; a questão EXCETO ficou com duas respostas.",
}

DOUBT = re.compile(
    r"gabarito|qualidade|duas (alternativas|respostas)|mais de uma (alternativa|resposta)|nenhuma alternativa|"
    r"sem resposta|truncad|incomplet|amb[ií]gu|confus|incorret|errad|revogad|lei (antiga|anterior|mudou)|"
    r"ileg[ií]vel|anulad|discut[ií]vel|controvers|duvidos|diverg|inconstitucional|suspens",
    re.I,
)
FIGURE = re.compile(r"figura|diagrama|imagem|gr[aá]fico|boxplot|tirinha|vinheta|charge|esquema", re.I)
NOT_DOUBT = re.compile(r"excedente|cota|prioriz|equil[ií]brio|duplicidad|repetid|redund|satura|sobreposi|foco|perfil|did[aá]tic|legibilidade|acessibilidade", re.I)


def motivo_de(x) -> tuple[str, str]:
    if isinstance(x, dict):
        return str(x.get("id", "")), str(x.get("motivo", ""))
    return str(x), ""


def classificar(motivo: str, estruturado_de_qualidade: bool) -> str | None:
    """'conteudo', 'figura' ou None (não é dúvida de conteúdo)."""
    if (FIGURE.search(motivo) and re.search(r"ausente|n[aã]o est[aá] no pacote|n[aã]o cont[eé]m|pacote n[aã]o", motivo, re.I)
            and not re.search(r"amb[ií]gu|gabarito|duas alternativas", motivo, re.I)):
        return "figura"
    if DOUBT.search(motivo) and (estruturado_de_qualidade or not NOT_DOUBT.search(motivo) or motivo.upper().startswith("QUALIDADE")):
        return "conteudo"
    if FIGURE.search(motivo) and re.search(r"ausente|n[aã]o transcrit|indispon|perd|inacess|depend|essencial|indispens", motivo, re.I):
        return "figura"
    if estruturado_de_qualidade:
        return "figura" if FIGURE.search(motivo) else "conteudo"
    return None


def main() -> None:
    itens: dict[str, dict] = {}

    def add(qid: str, cat: str, origem: str, motivo: str) -> None:
        if not qid:
            return
        it = itens.setdefault(qid, {"id": qid, "categoria": cat, "motivos": []})
        if cat == "conteudo":
            it["categoria"] = "conteudo"
        it["motivos"].append({"origem": origem, "motivo": motivo[:400]})

    # 1) descartes e revisões dos comentários: os autores descartam por problema da questão
    for f in sorted(glob.glob(str(ROOT / "content/questoes/comentarios/**/*.json"), recursive=True)):
        try:
            j = json.loads(Path(f).read_text(encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(j, dict):
            continue
        rel = Path(f).relative_to(ROOT).as_posix()
        for x in j.get("descartes", []) or []:
            qid, m = motivo_de(x)
            cat = classificar(m, True)
            add(qid, cat, rel, m)
        for c in j.get("comentarios", []) or []:
            rn = c.get("revisaoNotas")
            if rn and re.search(r"DESCART", json.dumps(rn, ensure_ascii=False)):
                m = json.dumps(rn, ensure_ascii=False)
                add(c["id"], classificar(m, True), rel + " (revisão)", m)

    # 2) descartes das Fixações (material próprio e acervo): só dúvida de conteúdo
    fix = glob.glob(str(ROOT / "content/material/**/fixacao.json"), recursive=True)
    fix += glob.glob(str(ROOT / "content/acervo/**/*.fixacao.json"), recursive=True)
    for f in sorted(fix):
        try:
            j = json.loads(Path(f).read_text(encoding="utf-8"))
        except Exception:
            continue
        rel = Path(f).relative_to(ROOT).as_posix()
        for k in ("descartes", "descartadas", "recusadas"):
            for x in j.get(k, []) or []:
                qid, m = motivo_de(x)
                cat = classificar(m, False)
                if cat:
                    add(qid, cat, rel, m)

    for qid, m in MANUAL.items():
        add(qid, "conteudo", "manual", m)

    anterior = {}
    if OUT.exists():
        anterior = {x["id"]: x for x in json.loads(OUT.read_text(encoding="utf-8")).get("questoes", [])}
    hoje = dt.date.today().isoformat()
    lista = []
    for qid in sorted(itens):
        it = itens[qid]
        it["desde"] = anterior.get(qid, {}).get("desde", hoje)
        lista.append(it)
    # o que já estava na lista continua (a retirada não se desfaz sozinha)
    for qid, x in anterior.items():
        if qid not in itens:
            lista.append(x)
    lista.sort(key=lambda x: x["id"])
    doc = {
        "regra": "Questão com dúvida de gabarito ou de enunciado sai do sistema (RETIRED, classifiedBy MANUAL). Decisão do dono, 26/11/2026.",
        "aplicar": "cd web && npx tsx scripts/questoes-retirar-duvidosas.ts [--remoto] [--aplicar] [--confirmo-producao]",
        "atualizado": hoje,
        "questoes": lista,
    }
    OUT.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    n_c = sum(1 for x in lista if x["categoria"] == "conteudo")
    print(f"{len(lista)} questões ({n_c} por conteúdo, {len(lista) - n_c} por figura) -> {OUT.relative_to(ROOT)}")
    if "--resumo" in sys.argv:
        for x in lista:
            print(x["id"], x["categoria"], "|", x["motivos"][0]["motivo"][:120])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
