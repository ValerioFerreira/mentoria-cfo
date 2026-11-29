import json
import re
from pathlib import Path

def parse_simple_frontmatter(fm_txt):
    res = {}
    for line in fm_txt.splitlines():
        if ":" in line and not line.startswith(" ") and not line.startswith("\t"):
            k, v = line.split(":", 1)
            k = k.strip()
            v = v.strip().strip('"').strip("'")
            res[k] = v
    return res

def inspect_theme(theme_idx):
    with open("content/acervo/direito-constitucional/_temas.json", encoding="utf-8") as f:
        temas = json.load(f)["temas"]
    theme = temas[theme_idx]
    print(f"=== TEMA {theme_idx+1}: {theme['slug']} - {theme['titulo']} ({len(theme['secoes'])} secoes) ===")
    for slug in theme['secoes']:
        md_p = Path(f"content/acervo/direito-constitucional/{slug}.md")
        fix_p = Path(f"content/acervo/direito-constitucional/{slug}.fixacao.json")
        rev_p = Path(f"content/acervo/direito-constitucional/{slug}.revisao.md")
        
        txt = md_p.read_text(encoding="utf-8")
        lines = txt.splitlines()
        fm = {}
        body = txt
        if lines and lines[0].strip() == "---":
            end_idx = 1
            for i in range(1, len(lines)):
                if lines[i].strip() == "---":
                    end_idx = i
                    break
            fm_txt = "\n".join(lines[1:end_idx])
            fm = parse_simple_frontmatter(fm_txt)
            body = "\n".join(lines[end_idx+1:])

        fix_data = {}
        if fix_p.exists():
            fix_data = json.loads(fix_p.read_text(encoding="utf-8"))
        
        words = len(body.split())
        q_count = len(fix_data.get("questoes", []))
        print(f"\n--- SECAO: {slug} ---")
        print(f"Titulo: {fm.get('titulo', '')}")
        print(f"Objetivo: {fm.get('objetivo', '')}")
        print(f"Palavras: {words} | Questoes: {q_count} | Revisao: {rev_p.exists()}")
        h2s = [l.strip() for l in lines if l.startswith("## ")]
        print(f"H2s: {h2s}")

if __name__ == "__main__":
    import sys
    idx = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    inspect_theme(idx)
