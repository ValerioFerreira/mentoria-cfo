import json
from pathlib import Path

def analyze_theme1():
    slugs = [
        "direito-constitucional-conceito-objeto-sentidos-constituicao",
        "constituicao-conceito-estrutura-elementos-classificacoes",
        "classificacao-constituicoes-conteudo-extensao-funcao-ideologia",
        "aplicabilidade-normas-constitucionais-hierarquia-normas",
        "poder-constituinte-originario-derivado-difuso-mutacao",
        "direito-constitucional-intertemporal-historico-constituicoes",
        "principios-fundamentais-constituicao-arts-1o-4o"
    ]
    for s in slugs:
        md = Path(f"content/acervo/direito-constitucional/{s}.md").read_text(encoding="utf-8")
        fix = json.loads(Path(f"content/acervo/direito-constitucional/{s}.fixacao.json").read_text(encoding="utf-8"))
        print(f"=== {s} ===")
        print(f"Words: {len(md.split())}")
        print(f"Questions: {len(fix['questoes'])}")
        for q in fix['questoes']:
            print(f"  - Q: {q['id']} | Gab: {q['gabarito']} | Coment: {q['comentario'][:80]}...")

if __name__ == "__main__":
    analyze_theme1()
