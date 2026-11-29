"""Confere os relatórios da auditoria didática do acervo (pipeline/briefs/acervo-auditoria-didatica*.md).

Uso:
  python pipeline/acervo_auditoria_check.py <pasta-dos-relatorios> [--disciplina d ...] [--detalhe] [--links]
  python pipeline/acervo_auditoria_check.py --arquivo <lote.md> [--links]     # lote parcial (_partes/)

Para cada disciplina, confere:
  - cobertura: toda seção do acervo tem um bloco "### Título — `disc/slug`", sem repetição;
  - campos obrigatórios em cada bloco (Nota, Erros, Lacunas, Didática, Como eu explicaria, Forma, Fixação, Sugestão);
  - pesquisa: links (http) por seção; seção de importância ALTA sem link é ERRO;
  - texto pronto: o mesmo texto de campo repetido em mais de 3 seções é ERRO;
  - "Como eu explicaria" com menos de 30 palavras (fora de "Manter") é AVISO;
  - com --links, cada endereço é aberto: 404/410/endereço inválido é ERRO; bloqueio do site (403 etc.) é AVISO;
  - página inicial ou índice genérico não conta como fonte de seção de importância ALTA.
Veredito por disciplina: ACEITO (0 erros) ou RECUSADO.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import glob
import json
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ACERVO = os.path.join(ROOT, "content", "acervo")
CAMPOS = ["Lido", "Erros de conteúdo", "Dúvidas", "Lacunas", "Didática", "Como eu explicaria", "Forma", "Fixação",
          "Fontes", "Sugestão de ação"]
RX_ASPAS = re.compile(r"[\"“]([^\"”]{8,200})[\"”]")
RX_BLOCO = re.compile(r"^### .*?`([a-z0-9-]+/[a-z0-9-]+)`\s*$", re.M)
RX_URL = re.compile(r"https?://[^\s<>\]\"`;]+")
CACHE_LINKS = os.path.join(ROOT, "pipeline", ".cache", "auditoria-links.json")
RX_GENERICO = re.compile(r"^https?://[^/]+/?$|/(SCON/sumstj|SCON/jt|repercussaogeral)/?$")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126 Safari/537.36"
RX_CAMPO = re.compile(r"^- \*\*([^*]+)\*\*:?\s*(.*)$")


def urls(texto: str) -> set[str]:
    out = set()
    for u in RX_URL.findall(texto):
        u = u.rstrip(".,:*!")
        while u.endswith(")") and u.count("(") < u.count(")"):
            u = u[:-1].rstrip(".,:*!")
        out.add(u)
    return out


RX_ERRO_TITULO = re.compile(rb"<title[^>]*>[^<]{0,80}?(p.{1,8}gina n.{1,8}o (foi )?encontrada|page not found|404 -|- 404|erro 404|error 404)", re.I)


def abrir(u: str) -> str:
    """Código HTTP; "404" também para página de erro entregue com 200."""
    fd, tmp = tempfile.mkstemp(suffix=".html")
    os.close(fd)
    try:
        r = subprocess.run(["curl", "-sS", "-L", "-k", "--max-time", "25", "-o", tmp, "-A", UA,
                            "-w", "%{http_code}", u], capture_output=True, text=True)
        st = r.stdout.strip()[-3:] or "000"
        if st == "200":
            with open(tmp, "rb") as f:
                if RX_ERRO_TITULO.search(f.read(200_000)):
                    return "404"
        return st
    finally:
        os.remove(tmp)


def conferir_links(todas: set[str]) -> dict[str, str]:
    cache = {}
    if os.path.exists(CACHE_LINKS):
        cache = json.load(open(CACHE_LINKS, encoding="utf-8"))
    novas = [u for u in todas if cache.get(u) not in ("200", "206")]
    with cf.ThreadPoolExecutor(8) as ex:
        cache.update(zip(novas, ex.map(abrir, novas)))
    os.makedirs(os.path.dirname(CACHE_LINKS), exist_ok=True)
    json.dump(cache, open(CACHE_LINKS, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    return cache


def secoes_da_disciplina(d: str) -> set[str]:
    out = set()
    for p in glob.glob(os.path.join(ACERVO, d, "*.md")):
        b = os.path.basename(p)
        if b.startswith("_") or b.endswith(".revisao.md"):
            continue
        out.add(f"{d}/{b[:-3]}")
    return out


def texto_secao(sid: str) -> str:
    p = os.path.join(ACERVO, sid + ".md")
    if not os.path.exists(p):
        return ""
    t = open(p, encoding="utf-8").read()
    t = re.sub(r"[*_`>|#]", " ", t)
    return re.sub(r"\s+", " ", t).lower()


def achou(trecho: str, base: str) -> bool:
    t = re.sub(r"[*_`>|#]", " ", trecho)
    t = re.sub(r"\s+", " ", t).strip().lower().rstrip(".…")
    return bool(t) and t in base


def norm(t: str) -> str:
    t = RX_URL.sub("", t.lower())
    t = re.sub(r"`[^`]*`", "", t)
    return re.sub(r"\W+", " ", t).strip()


def blocos(texto: str):
    ms = list(RX_BLOCO.finditer(texto))
    for i, m in enumerate(ms):
        fim = ms[i + 1].start() if i + 1 < len(ms) else len(texto)
        corpo = texto[m.end():fim]
        corpo = re.split(r"^## ", corpo, flags=re.M)[0]
        yield m.group(1), corpo


def campos(corpo: str) -> dict[str, str]:
    out: dict[str, str] = {}
    atual = None
    for linha in corpo.splitlines():
        m = RX_CAMPO.match(linha)
        if m and m.group(1).strip() in CAMPOS:
            atual = m.group(1).strip()
            out[atual] = m.group(2)
        elif atual and linha.strip() and not linha.startswith("- Nota"):
            out[atual] += " " + linha.strip()
    return out


def conferir(pasta: str, d: str, detalhe: bool, links: bool = False, arquivo: str | None = None) -> int:
    p = arquivo or os.path.join(pasta, f"{d}.md")
    if not os.path.exists(p):
        print(f"{d:26} RECUSADO · relatório ausente")
        return 1
    texto = open(p, encoding="utf-8").read()
    esperadas = secoes_da_disciplina(d)
    vistos = Counter()
    erros: list[str] = []
    avisos: list[str] = []
    repet = defaultdict(list)
    links_tot = 0
    notas5 = 0
    estado = conferir_links(urls(texto)) if links else {}
    for sid, corpo in blocos(texto):
        vistos[sid] += 1
        c = campos(corpo)
        nota_ok = re.search(r"Nota:\s*[1-5]", corpo)
        alta = re.search(r"Importância no edital:\s*ALTA", corpo, re.I)
        achados = urls(corpo)
        for u in sorted(achados):
            st = estado.get(u)
            if st in ("404", "410", "000"):
                erros.append(f"{sid}: link quebrado ({st}) {u}")
            elif st and st not in ("200", "206"):
                avisos.append(f"{sid}: link não conferido ({st}) {u}")
        n_links = len(achados)
        especificos = [u for u in achados if not RX_GENERICO.search(u) and estado.get(u) not in ("404", "410", "000")]
        links_tot += n_links
        sem_obs = re.search(r"sem observações", corpo, re.I)
        if not nota_ok:
            erros.append(f"{sid}: sem nota")
        faltam = [k for k in CAMPOS if k not in c]
        if faltam and not sem_obs:
            erros.append(f"{sid}: faltam campos {', '.join(faltam)}")
        if re.search(r"Nota:\s*5", corpo):
            notas5 += 1
        if alta and not especificos:
            erros.append(f"{sid}: importância ALTA sem link específico que abra")
        if "Lido" in c:
            base = texto_secao(sid)
            trechos = RX_ASPAS.findall(c["Lido"])
            if len(trechos) < 2:
                erros.append(f"{sid}: 'Lido' precisa de 2 trechos entre aspas")
            for t in trechos:
                if not achou(t, base):
                    erros.append(f"{sid}: trecho de 'Lido' não está na seção: \"{t[:60]}\"")
        ce = c.get("Como eu explicaria", "")
        if ce and len(ce.split()) < 30 and not re.match(r"\s*manter", ce, re.I):
            avisos.append(f"{sid}: 'Como eu explicaria' curto ({len(ce.split())} palavras)")
        for k, v in c.items():
            n = norm(v)
            if len(n.split()) >= 6:
                repet[(k, n)].append(sid)
    faltando = sorted(esperadas - set(vistos))
    sobrando = sorted(set(vistos) - esperadas)
    duplicadas = sorted(s for s, n in vistos.items() if n > 1)
    if faltando and not arquivo:
        erros.append(f"seções sem bloco ({len(faltando)}): {', '.join(faltando[:8])}{' ...' if len(faltando) > 8 else ''}")
    if sobrando:
        erros.append(f"blocos de seção inexistente: {', '.join(sobrando[:8])}")
    if duplicadas:
        erros.append(f"seções avaliadas mais de uma vez: {', '.join(duplicadas[:8])}")
    prontos = [(k, n, ids) for (k, n), ids in repet.items() if len(ids) > 3]
    for k, n, ids in sorted(prontos, key=lambda x: -len(x[2]))[:10]:
        erros.append(f"texto pronto em '{k}' repetido em {len(ids)} seções: \"{n[:70]}...\"")
    n_sec = sum(vistos.values())
    if n_sec and notas5 / n_sec > 0.6:
        avisos.append(f"{notas5}/{n_sec} seções com nota 5 (> 60%): a Visão geral deve justificar")
    veredito = "ACEITO" if not erros else "RECUSADO"
    print(f"{d:26} {veredito:8} · {n_sec}/{len(esperadas)} seções · {links_tot} links · {len(erros)} erro(s) · {len(avisos)} aviso(s)")
    if detalhe or erros:
        for e in erros[: (None if detalhe else 12)]:
            print(f"   ERRO  {e}")
    if detalhe:
        for a in avisos:
            print(f"   AVISO {a}")
    return 0 if not erros else 1


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("pasta", nargs="?")
    ap.add_argument("--arquivo")
    ap.add_argument("--links", action="store_true")
    ap.add_argument("--disciplina", nargs="*")
    ap.add_argument("--detalhe", action="store_true")
    a = ap.parse_args()
    if a.arquivo:
        d = os.path.basename(a.arquivo).split("__")[0].removesuffix(".md")
        sys.exit(conferir("", d, a.detalhe, a.links, a.arquivo))
    discs = a.disciplina or sorted(
        os.path.basename(p)[:-3] for p in glob.glob(os.path.join(a.pasta, "*.md")) if not os.path.basename(p).startswith(("RELATORIO", "_"))
    )
    falhas = sum(conferir(a.pasta, d, a.detalhe, a.links) for d in discs)
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
