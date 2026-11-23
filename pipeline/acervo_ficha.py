"""Ficha de uma seção do acervo, para o agente escritor.

  python pipeline/acervo_ficha.py <disc>/<slug>                     ficha completa (régua, edital, tópicos, atenção, apoio)
  python pipeline/acervo_ficha.py <disc>/<slug> --front-matter      front matter pronto para copiar
  python pipeline/acervo_ficha.py <disc>/<slug> --fonte [--paginas 7-8]   texto-fonte protegido (só ler; nunca copiar)
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from acervo_lib import BAND, CONTEST_LABEL, FLOOR, complement_part, fine_headings, load_index, metrics, source_pages  # noqa: E402
from acervo_taxonomia import load_editais, load_temas, pages_of  # noqa: E402
from config import CONTENT_DIR  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

WORDS_PER_VISUAL = 700
WORDS_PER_CALLOUT = 600


def metas(ref: int) -> dict:
    alvo = ref * (BAND[0] + BAND[1]) / 2
    return {"min": int(ref * FLOOR), "faixa": (int(ref * BAND[0]), int(ref * BAND[1])),
            "visuais": max(1, round(alvo / WORDS_PER_VISUAL)), "quadros": max(2, round(alvo / WORDS_PER_CALLOUT))}


def front_matter(sid: str) -> str:
    idx = load_index()
    e = idx.get(sid) or sys.exit(f"{sid}: seção inexistente no índice")
    sec = load_temas(e["disciplina"])["secoes"][e["slug"]]
    j = lambda v: json.dumps(v, ensure_ascii=False)  # noqa: E731
    return "\n".join(["---", f"id: {j(sid)}", f"titulo: {j(e['titulo'])}", 'objetivo: ""', f"materias: {j(sec.get('materias', [e['disciplina']]))}",
                      f"base: {j(e['base'])}", f"edital: {j(e['edital'])}", "prerequisitos: []", 'status: "RASCUNHO"', 'autor: "AGENTE-ESCRITA-NN"',
                      "fontes: []", 'notas: ""', "---", ""])


def ficha(sid: str) -> None:
    idx = load_index()
    e = idx.get(sid) or sys.exit(f"{sid}: seção inexistente no índice (rode acervo_fila.py --gerar)")
    disc = e["disciplina"]
    sec = load_temas(disc)["secoes"][e["slug"]]
    m = metas(e["referencia"])
    print(f"# FICHA DA SEÇÃO {sid}\n")
    print(f"Título: {e['titulo']}")
    print(f"Grande tema: {e['temaTitulo']} ({disc}/{e['tema']})")
    vizinhas = [x for x in idx.values() if x["disciplina"] == disc and x["tema"] == e["tema"]]
    vizinhas.sort(key=lambda x: x["ordem"])
    print("Seções do tema (na ordem): " + " · ".join(("[ESTA] " if x["slug"] == e["slug"] else "") + x["titulo"] for x in vizinhas))
    print(f"Concursos que a usam hoje: {', '.join(CONTEST_LABEL.get(c, c) for c in e['concursos']) or '—'} "
          "(não cite concurso no texto: a seção serve a todos)")
    print(f"Importância: {e['importancia']['tier']} (nota {e['importancia']['score']})")
    print("\n## Régua de tamanho (referência, não meta)")
    print(f"Referência: {e['referencia']} palavras de teoria no material-base para este assunto.")
    print(f"Faixa usual: {m['faixa'][0]} a {m['faixa'][1]} palavras; abaixo de {m['min']} é ERRO (virou resumo). Fora da faixa, justifique em notas.")
    print(f"Elementos visuais: pelo menos {m['visuais']} (1 a cada {WORDS_PER_VISUAL} palavras). Quadros de destaque: pelo menos {m['quadros']} "
          f"(1 a cada {WORDS_PER_CALLOUT} palavras; AVISO acima de 1 a cada 250).")
    print("\n## Base no material-base (régua e pontos de atenção)")
    for b in e["base"]:
        if "aula" in b:
            print(f"- {b['aula']}, págs. {b['paginas']}  (texto: --fonte)")
        else:
            print(f"- complemento autoral content/complements/{b['complemento']}, parte \"{b['parte']}\" (texto nosso: pode reaproveitar, adaptando)")
    print("\n## Itens de edital (de todos os concursos) que esta seção TEM de cobrir")
    eds = {it["ref"]: it for it in load_editais(disc)}
    for r in e["edital"]:
        it = eds.get(r, {})
        print(f"- {r}: {it.get('item', '?')}" + (f"  [nota do mapa: {it['notes'][:140]}]" if it.get("notes") else ""))
    if not e["edital"]:
        print("- (nenhum item explícito: cubra os tópicos do material-base abaixo)")
    print("\n## Tópicos do material-base nas páginas-base (todos têm de estar na seção)")
    hs = fine_headings(sec)
    for aula, p, t in hs:
        print(f"- pág. {p}: {t}")
    if not hs:
        print("- (sem subtítulos em cache: leia o texto-fonte)")
    print("\n## Pontos de atenção da fonte (abra a página com --fonte --paginas N e cubra o ponto com suas palavras)")
    found = False
    for t in e["trechos"]:
        mt = metrics(t.split("/")[0]).get(t) or {}
        for b in e["base"]:
            if "aula" not in b or not t.startswith(b["aula"] + "/"):
                continue
            a, z = pages_of(b["paginas"])
            for at in mt.get("attention", []):
                if a <= at["page"] <= z:
                    print(f"- pág. {at['page']}: {at['label']} — {at.get('topic', '')}")
                    found = True
    if not found:
        print("- (nenhum registrado)")
    print("\n## Apoio autoral do MentorIA (pode reaproveitar: é nosso)")
    for t in e["trechos"]:
        aula = "/".join(t.split("/")[:2])
        for kind, path in (("resumo analítico", CONTENT_DIR / "summaries" / disc / f"{aula.split('/')[1]}.json"),
                           ("bizus", CONTENT_DIR / "items" / disc / f"{aula.split('/')[1]}.json")):
            if path.exists():
                print(f"- {kind} do trecho {t}: {path.relative_to(CONTENT_DIR.parent).as_posix()}")
    if sec.get("origem"):
        print("\n## Texto já existente (seção migrada)")
        print(f"- content/acervo/{disc}/{e['slug']}.md (status {e['status']}); parecer em {e['slug']}.revisao.md, se houver")
    print("\n## Questões da Fixação")
    print(f"- candidatas: cd web && npx tsx scripts/material-questoes.ts --secao {sid}")
    print(f"- trechos do planejador ligados à seção (as questões do banco estão classificadas neles): {', '.join(e['trechos'])}")


def fonte(sid: str, only: str | None) -> None:
    idx = load_index()
    e = idx.get(sid) or sys.exit(f"{sid}: seção inexistente")
    sec = load_temas(e["disciplina"])["secoes"][e["slug"]]
    for b in sec["base"]:
        if "complemento" in b:
            print(f"# COMPLEMENTO AUTORAL content/complements/{b['complemento']} — {b['parte']} (texto do MentorIA; pode reaproveitar)\n")
            print(complement_part(b["complemento"], b["parte"]) + "\n")
    pages = source_pages(sec, only)
    if pages:
        print(f"# TEXTO-FONTE PROTEGIDO de {sid}. Só para ler: NUNCA copie frases, exemplos, tabelas ou esquemas.\n")
    for aula, n, txt in pages:
        print(f"=== {aula} · pág. {n} ===\n{txt}\n")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("secao")
    ap.add_argument("--front-matter", action="store_true")
    ap.add_argument("--fonte", action="store_true")
    ap.add_argument("--paginas")
    a = ap.parse_args()
    if a.front_matter:
        print(front_matter(a.secao))
    elif a.fonte:
        fonte(a.secao, a.paginas)
    else:
        ficha(a.secao)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
