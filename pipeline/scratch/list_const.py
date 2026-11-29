import json
from pathlib import Path

temas_path = Path("content/acervo/direito-constitucional/_temas.json")
with open(temas_path, encoding="utf-8") as f:
    data = json.load(f)

print(f"Total de temas: {len(data['temas'])}")
total_sec = 0
for i, t in enumerate(data['temas']):
    sec_count = len(t['secoes'])
    total_sec += sec_count
    print(f"[{i+1}] {t['slug']} - {t['titulo']} ({sec_count} seções)")
    for s in t['secoes']:
        p_md = Path(f"content/acervo/direito-constitucional/{s}.md")
        p_fix = Path(f"content/acervo/direito-constitucional/{s}.fixacao.json")
        p_rev = Path(f"content/acervo/direito-constitucional/{s}.revisao.md")
        exists_md = "OK" if p_md.exists() else "FALTA_MD"
        exists_fix = "OK" if p_fix.exists() else "FALTA_FIX"
        has_rev = "REV" if p_rev.exists() else "---"
        # read first line of md to get title
        title = ""
        if p_md.exists():
            with open(p_md, encoding="utf-8") as fmd:
                for line in fmd:
                    line = line.strip()
                    if line.startswith("# "):
                        title = line[2:].strip()
                        break
        print(f"    - {s} | {title} | {exists_md} | {exists_fix} | {has_rev}")

print(f"\nTotal geral de seções: {total_sec}")
