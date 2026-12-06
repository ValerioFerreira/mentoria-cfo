#!/usr/bin/env python
# Uso: pipeline/.venv/Scripts/python pipeline/acervo_fixacao_notas.py   (lê pipeline/.cache/acervo/questoes/_pdf.json)
"""Confere, em todas as Fixações do acervo, se a nota "Correta" está só na letra do gabarito e se o gabarito do
arquivo bate com o do banco (_pdf.json exportado da produção)."""
import glob, json, re, collections
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
banco = {q["id"]: q for q in json.load(open(ROOT + r"\pipeline\.cache\acervo\questoes\_pdf.json", encoding="utf-8"))["questoes"]}
prob = collections.defaultdict(list)
for f in glob.glob(ROOT + r"\content\acervo\*\*.fixacao.json"):
    sec = f.split("\\")[-2] + "/" + f.split("\\")[-1].replace(".fixacao.json", "")
    for q in json.load(open(f, encoding="utf-8")).get("questoes", []):
        en = (banco.get(q["id"]) or {}).get("enunciado", "")
        if re.search(r"INCORRET|ERRAD|EXCETO|\bN[ÃA]O\b|N[ÃA]O (est|é|e) corret", en): continue  # "assinale a incorreta": "Correta" nas outras é intencional
        g, alt = q.get("gabarito"), q.get("alternativas") or {}
        b = banco.get(q["id"])
        if b and b.get("gabarito") and g != b["gabarito"]:
            prob[sec].append(f"{q['id']}: gabarito {g} × banco {b['gabarito']}")
        for L, t in alt.items():
            ok = bool(re.match(r"\s*(correta|certa)\b", t, re.I))
            if ok and L != g:
                prob[sec].append(f"{q['id']}: nota 'Correta' na {L}, gabarito {g}")
            if L == g and re.match(r"\s*(incorreta|errada)\b", t, re.I):
                prob[sec].append(f"{q['id']}: gabarito {g} com nota 'Incorreta/Errada'")
print(len(prob), "seções com problema;", sum(map(len, prob.values())), "ocorrências")
for s, l in sorted(prob.items()):
    print(s, "|", "; ".join(l[:3]))
