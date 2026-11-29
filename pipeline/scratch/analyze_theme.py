import json
from pathlib import Path

def analyze_theme(idx):
    with open("content/acervo/direito-constitucional/_temas.json", encoding="utf-8") as f:
        temas = json.load(f)["temas"]
    t = temas[idx]
    print(f"=== TEMA {idx+1}: {t['slug']} - {t['titulo']} ({len(t['secoes'])} secoes) ===")
    for s in t['secoes']:
        md_p = Path(f"content/acervo/direito-constitucional/{s}.md")
        fix_p = Path(f"content/acervo/direito-constitucional/{s}.fixacao.json")
        md = md_p.read_text(encoding="utf-8")
        fix = json.loads(fix_p.read_text(encoding="utf-8")) if fix_p.exists() else {}
        print(f"\n--- {s} ---")
        print(f"Words: {len(md.split())} | Questions: {len(fix.get('questoes', []))}")
        lines = md.splitlines()
        h2s = [l.strip() for l in lines if l.startswith("## ")]
        print(f"H2s: {h2s}")
        for q in fix.get('questoes', []):
            print(f"  - Q: {q['id']} | Gab: {q['gabarito']} | Coment: {q['comentario'][:70]}...")

if __name__ == "__main__":
    import sys
    idx = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    analyze_theme(idx)
