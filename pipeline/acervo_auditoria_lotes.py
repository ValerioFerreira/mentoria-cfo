"""Controle de progresso da auditoria didática do acervo (rodada 2).

Uso (pasta: content/acervo/_revisao/didatica/r2):
  python pipeline/acervo_auditoria_lotes.py --status
  python pipeline/acervo_auditoria_lotes.py --pendentes <disciplina> [-n 12]   # próximas seções sem bloco, na ordem dos temas
  python pipeline/acervo_auditoria_lotes.py --juntar <disciplina__NN> [...]    # junta o lote TERMINADO de _partes/ e refaz achados.csv
  python pipeline/acervo_auditoria_lotes.py --csv                              # só refaz achados.csv

Arquivos:
  <disciplina>.md                relatório da disciplina (só o --juntar acrescenta blocos)
  _achados/<disciplina>.csv      achados da disciplina; achados.csv é gerado a partir deles
  _partes/<disciplina>__NN.md    lote em escrita por um agente (+ .csv); depois de juntado vai para _partes/juntadas/
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import re
import shutil
import sys
from datetime import date

sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ACERVO = os.path.join(ROOT, "content", "acervo")
R2 = os.path.join(ACERVO, "_revisao", "didatica", "r2")
PARTES = os.path.join(R2, "_partes")
ACHADOS = os.path.join(R2, "_achados")
ORDEM = ["direito-administrativo", "direito-constitucional", "informatica", "quimica", "biologia", "estatistica",
         "lingua-portuguesa", "matematica", "fisica", "direito-penal-militar", "legislacoes-pe", "lingua-inglesa",
         "lingua-espanhola"]
CABECALHO = "disciplina;secao;tipo;prioridade;resumo;fonte;evidencia"
RX_BLOCO = re.compile(r"^### .*?`([a-z0-9-]+/[a-z0-9-]+)`\s*$", re.M)


def ler(p: str) -> str:
    return open(p, encoding="utf-8-sig").read() if os.path.exists(p) else ""


def gravar(p: str, t: str) -> None:
    os.makedirs(os.path.dirname(p), exist_ok=True)
    tmp = p + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(t)
    os.replace(tmp, p)


def temas(d: str) -> list[dict]:
    return json.loads(ler(os.path.join(ACERVO, d, "_temas.json")))["temas"]


def ordem_secoes(d: str) -> list[tuple[str, str]]:
    """(id da seção, título do tema), na ordem didática; seções de outra matéria ficam de fora; o resto vai ao fim."""
    existentes = set()
    for p in glob.glob(os.path.join(ACERVO, d, "*.md")):
        b = os.path.basename(p)
        if not b.startswith("_") and not b.endswith(".revisao.md"):
            existentes.add(f"{d}/{b[:-3]}")
    out, visto = [], set()
    for t in temas(d):
        for s in t["secoes"]:
            sid = s if "/" in s else f"{d}/{s}"
            if sid in existentes and sid not in visto:
                visto.add(sid)
                out.append((sid, t["titulo"]))
    out += [(s, "Outras seções") for s in sorted(existentes - visto)]
    return out


def feitas(texto: str) -> set[str]:
    return set(RX_BLOCO.findall(texto))


def em_partes(d: str) -> set[str]:
    s: set[str] = set()
    for p in glob.glob(os.path.join(PARTES, f"{d}__*.md")):
        s |= feitas(ler(p))
    return s


def blocos_completos(texto: str):
    """(id, bloco) para cada seção completa (tem 'Sugestão de ação')."""
    ms = list(RX_BLOCO.finditer(texto))
    for i, m in enumerate(ms):
        fim = ms[i + 1].start() if i + 1 < len(ms) else len(texto)
        corpo = re.split(r"^## ", texto[m.start():fim], flags=re.M)[0]
        corpo = re.sub(r"^---\s*$", "", corpo, flags=re.M).strip()
        if "**Sugestão de ação**" in corpo:
            yield m.group(1), corpo


def separar(texto: str) -> list[list[str]]:
    """Divide o relatório em [[título '## ', corpo], ...]; o primeiro item tem título vazio (cabeçalho)."""
    partes = re.split(r"^(## .*)$", texto, flags=re.M)
    out = [["", partes[0]]]
    for i in range(1, len(partes), 2):
        out.append([partes[i].strip(), partes[i + 1]])
    return out


def normalizar(d: str, ln: str) -> str:
    """Seção sempre com a disciplina; prioridade sem acento."""
    c = ln.split(";")
    while len(c) < 4:
        c.append("")
    if "/" not in c[1]:
        c[1] = f"{d}/{c[1]}"
    c[3] = c[3].replace("MÉDIA", "MEDIA")
    return ";".join(c)


def juntar(lote: str) -> None:
    """Junta um lote ("disciplina__NN"); nunca a disciplina inteira, para não pegar lote em escrita."""
    d = lote.split("__")[0]
    arquivos = glob.glob(os.path.join(PARTES, f"{lote}.md")) if "__" in lote else []
    if not arquivos:
        print(f"  lote não encontrado: {lote} (informe disciplina__NN, de um agente que já terminou)")
        return
    principal = os.path.join(R2, f"{d}.md")
    nomes = {"direito-administrativo": "Direito Administrativo"}
    texto = ler(principal) or (f"# {nomes.get(d, d)} — auditoria didática ({date.today().isoformat()})\n\n"
                               "## Visão geral\n- Em construção.\n")
    secs = separar(texto)
    ordem = ordem_secoes(d)
    tema_de = dict(ordem)
    seq_temas = list(dict.fromkeys(t for _, t in ordem))
    ja = feitas(texto)
    linhas = ler(os.path.join(ACHADOS, f"{d}.csv")).splitlines() or [CABECALHO]
    for arq in arquivos:
        incompleto = 0
        conteudo = ler(arq)
        aceitos = set()
        for sid, bloco in blocos_completos(conteudo):
            if sid not in tema_de:
                print(f"  AVISO {d}: bloco de seção desconhecida {sid} (ignorado)")
                continue
            if sid in ja:
                print(f"  AVISO {d}: {sid} já está no relatório (ignorado)")
                aceitos.add(sid)
                continue
            titulo = f"## {tema_de[sid]}"
            idx = next((i for i, s in enumerate(secs) if s[0].startswith(titulo)), None)
            if idx is None:
                pos = len(secs)
                for i, s in enumerate(secs[1:], 1):
                    nome = s[0][3:]
                    achado = next((t for t in seq_temas if nome.startswith(t)), None)
                    if achado is None and nome != "Visão geral":
                        pos = i
                        break
                    if achado and seq_temas.index(achado) > seq_temas.index(tema_de[sid]):
                        pos = i
                        break
                secs.insert(pos, [titulo, "\n"])
                idx = pos
            secs[idx][1] = secs[idx][1].rstrip() + "\n\n" + bloco + "\n\n"
            ja.add(sid)
            aceitos.add(sid)
        incompleto = len(feitas(conteudo) - aceitos)
        csv = arq[:-3] + ".csv"
        for ln in ler(csv).splitlines():
            if ln.strip() and not ln.startswith("disciplina;") and ln not in linhas:
                ln = normalizar(d, ln)
                if ln.split(";")[1] in aceitos and ln not in linhas:
                    linhas.append(ln)
                elif ln.split(";")[1] not in aceitos:
                    print(f"  AVISO {d}: achado sem seção reconhecida: {ln[:90]}")
        destino = os.path.join(PARTES, "juntadas")
        os.makedirs(destino, exist_ok=True)
        for f in (arq, csv):
            if os.path.exists(f):
                shutil.move(f, os.path.join(destino, os.path.basename(f)))
        print(f"  {d}: {os.path.basename(arq)} juntado ({len(aceitos)} seções, {incompleto} incompletas voltam à fila)")
    saida = ""
    for titulo, corpo in secs:
        saida += (titulo + "\n" if titulo else "") + corpo.strip("\n") + "\n\n"
    gravar(principal, saida.rstrip() + "\n")
    gravar(os.path.join(ACHADOS, f"{d}.csv"), "\n".join(linhas) + "\n")


def refazer_csv() -> int:
    linhas = [CABECALHO]
    for d in ORDEM:
        linhas += [ln for ln in ler(os.path.join(ACHADOS, f"{d}.csv")).splitlines()
                   if ln.strip() and not ln.startswith("disciplina;")]
    gravar(os.path.join(R2, "achados.csv"), "\n".join(linhas) + "\n")
    return len(linhas) - 1


def status() -> None:
    tf = tt = 0
    for d in ORDEM:
        ordem = ordem_secoes(d)
        ok = feitas(ler(os.path.join(R2, f"{d}.md")))
        par = em_partes(d) - ok
        tf += len(ok)
        tt += len(ordem)
        print(f"{d:26} {len(ok):3}/{len(ordem):3} no relatório" + (f" · {len(par)} em _partes" if par else ""))
    print(f"TOTAL {tf}/{tt} ({100 * tf / tt:.1f}%)")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--pendentes")
    ap.add_argument("-n", type=int, default=12)
    ap.add_argument("--juntar", nargs="+")
    ap.add_argument("--csv", action="store_true")
    a = ap.parse_args()
    for d in a.juntar or []:
        juntar(d)
    if a.juntar or a.csv:
        print(f"achados.csv: {refazer_csv()} linhas")
    if a.pendentes:
        d = a.pendentes
        ja = feitas(ler(os.path.join(R2, f"{d}.md"))) | em_partes(d)
        for sid, t in [x for x in ordem_secoes(d) if x[0] not in ja][: a.n]:
            print(f"{sid}\t{t}")
    if a.status:
        status()


if __name__ == "__main__":
    main()
