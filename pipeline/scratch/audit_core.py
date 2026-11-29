import csv
from pathlib import Path

ACHADOS_PATH = Path("content/acervo/_revisao/didatica/achados.csv")
REPORT_PATH = Path("content/acervo/_revisao/didatica/direito-constitucional.md")

def append_achados(entries):
    with open(ACHADOS_PATH, "a", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter=";")
        for e in entries:
            # disciplina;secao;tipo;prioridade;resumo;fonte
            writer.writerow([e["disciplina"], e["secao"], e["tipo"], e["prioridade"], e["resumo"], e["fonte"]])

def append_report_block(text, mode="a"):
    with open(REPORT_PATH, mode, encoding="utf-8") as f:
        f.write(text)
