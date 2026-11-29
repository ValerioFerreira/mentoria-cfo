import json
import os
import sys
from pathlib import Path

sys.path.insert(0, "pipeline")
import acervo_lib

ACERVO_DIR = Path("content/acervo/biologia")
with open(ACERVO_DIR / "_temas.json", encoding="utf-8") as f:
    temas_data = json.load(f)

idx = acervo_lib.load_index()

def inspect_section(slug):
    sid = f"biologia/{slug}"
    info = idx.get(sid, {})
    md_path = ACERVO_DIR / f"{slug}.md"
    fix_path = ACERVO_DIR / f"{slug}.fixacao.json"
    rev_path = ACERVO_DIR / f"{slug}.revisao.md"
    
    md_text = md_path.read_text(encoding="utf-8") if md_path.exists() else ""
    fix_data = json.loads(fix_path.read_text(encoding="utf-8")) if fix_path.exists() else {}
    rev_text = rev_path.read_text(encoding="utf-8") if rev_path.exists() else ""
    
    words = len(md_text.split())
    questoes = fix_data.get("questoes", [])
    
    return {
        "slug": slug,
        "sid": sid,
        "titulo": info.get("titulo", ""),
        "tema": info.get("temaTitulo", ""),
        "importancia_score": info.get("importancia", {}).get("score", 0),
        "importancia_tier": info.get("importancia", {}).get("tier", ""),
        "referencia": info.get("referencia", 0),
        "palavras": words,
        "num_questoes": len(questoes),
        "questoes": questoes,
        "md_text": md_text,
        "rev_text": rev_text,
        "edital": info.get("edital", [])
    }

if __name__ == "__main__":
    s = inspect_section("introducao-citologia-organizacao-celular")
    print("Titulo:", s["titulo"])
    print(f"Tier: {s['importancia_tier']} (nota {s['importancia_score']})")
    print(f"Palavras: {s['palavras']} (ref {s['referencia']})")
    print("Questoes:", s["num_questoes"])
