"""Divisão da classificação de dificuldade entre dois agentes (A e B), acompanhamento e conferência da qualidade.

    pipeline/.venv/Scripts/python pipeline/questoes/dificuldade_divisao.py --gerar [--forcar]
    ... --status                          progresso de cada agente, por onda
    ... --proximos A [-n 10]              próximos lotes do agente (os com erro primeiro)
    ... --conferir [--md arquivo.md]      qualidade: distribuição A × B por disciplina, motivos, lotes uniformes
    ... --amostra A [-n 30] [--semente 1] amostra CEGA (questões sem a nota) para conferência independente
    ... --comparar A notas.json           concordância das notas do conferente com as do agente (kappa ponderado)

A divisão lê content/questoes/dificuldade/_fila.json e os pacotes de pipeline/.cache/questoes-dificuldade e grava
content/questoes/dificuldade/_divisao.json: cada lote pertence a UM agente (nenhuma questão em dois lotes). Dentro de cada
grupo (onda, disciplina, concurso, próprias/reforço) os lotes se alternam entre A e B, então os dois recebem amostras
parecidas de cada disciplina e as distribuições de notas podem ser comparadas. Ondas: 1 = até 5 lotes próprios por
disciplina + reforço das disciplinas com poucas questões próprias; 2 = resto das próprias do CBMPE Oficial (Português por
último); 3 = resto das próprias dos outros concursos; 4 = resto do reforço.
NÃO regere a fila (questoes-fila-dificuldade.ts) depois de gerar a divisão: os nomes dos lotes e os pacotes mudariam.
"""
from __future__ import annotations

import argparse
import json
import random
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline"))

from questoes.validate_dificuldade import validate_file  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

BASE = ROOT / "content" / "questoes" / "dificuldade"
FILA = BASE / "_fila.json"
DIV = BASE / "_divisao.json"
PKG = ROOT / "pipeline" / ".cache" / "questoes-dificuldade"
AUD = ROOT / "pipeline" / ".cache" / "questoes-dificuldade-auditoria"
AGENTES = {"A": "dificuldade-A", "B": "dificuldade-B"}
ONDA1_POR_DISCIPLINA = 5
ESCASSEZ = 10  # reforço vai para a onda 1 quando a banca do concurso tem menos de 10 provas de questões próprias
GENERICO = re.compile(
    r"^(quest[aã]o )?(f[aá]cil|m[eé]dia|dif[ií]cil)\.?$|n[ií]vel (f[aá]cil|m[eé]dio|dif[ií]cil)|exige conhecimento do conte[uú]do"
    r"|conte[uú]do b[aá]sico\.?$|quest[aã]o simples\.?$|quest[aã]o padr[aã]o",
    re.IGNORECASE,
)


def rel(p: Path) -> str:
    return p.relative_to(ROOT).as_posix()


# ---------------------------------------------------------------- divisão


def dividir(fila: dict, pkg_dir: Path) -> list[dict]:
    """Lotes da fila com onda, ordem e agente. Função pura sobre a fila e os pacotes (testada)."""
    info = {(c["contest"], d): v for c in fila["concursos"] for d, v in c["disciplinas"].items()}
    proprios = Counter()
    rows: list[dict] = []
    for i, l in enumerate(fila["lotes"]):
        disc = l["id"].split("/")[0]
        if not l["reforco"]:
            k = proprios[disc]
            proprios[disc] += 1
            onda = 1 if k < ONDA1_POR_DISCIPLINA else 2 if l["concurso"] == "CBMPE_OFICIAL" else 3
        else:
            d = info.get((l["concurso"], disc), {})
            onda = 1 if d.get("pool", 0) < ESCASSEZ * d.get("exigidas", 1) else 4
        pkg = pkg_dir / f"{l['id'].replace('/', '__')}.json"
        if not pkg.exists():
            raise SystemExit(f"pacote ausente: {pkg} (rode a fila antes de dividir)")
        p = json.loads(pkg.read_text(encoding="utf-8"))
        tardio = 1 if onda == 2 and disc == "lingua-portuguesa" else 0
        rows.append({
            "id": l["id"], "disciplina": disc, "concurso": l["concurso"], "reforco": l["reforco"], "onda": onda,
            "questoes": len(p["questoes"]), "figuras": l.get("figuras", 0), "pacote": pkg.name, "arquivo": p["arquivoDeSaida"],
            "ids": [q["id"] for q in p["questoes"]], "_k": (onda, tardio, i),
        })
    rows.sort(key=lambda r: r["_k"])
    carga = {"A": 0, "B": 0}
    vez: dict[tuple, str] = {}
    for n, r in enumerate(rows, 1):
        g = (r["onda"], r["disciplina"], r["concurso"], r["reforco"])
        if g not in vez:
            vez[g] = "A" if carga["A"] <= carga["B"] else "B"
        ag = vez[g]
        vez[g] = "B" if ag == "A" else "A"
        carga[ag] += r["questoes"]
        r["agente"] = ag
        r["ordem"] = n
        del r["_k"]
    todos = [q for r in rows for q in r["ids"]]
    if len(todos) != len(set(todos)):
        raise SystemExit("a fila tem questão repetida em dois lotes: regere a fila")
    return rows


def gerar(forcar: bool) -> None:
    if DIV.exists() and not forcar:
        raise SystemExit(f"{rel(DIV)} já existe: a divisão é fixa enquanto os agentes trabalham (use --forcar só antes de começar)")
    fila = json.loads(FILA.read_text(encoding="utf-8"))
    rows = dividir(fila, PKG)
    doc = {
        "geradoEm": datetime.now().isoformat(timespec="seconds"),
        "filaGeradaEm": fila["geradoEm"],
        "agentes": AGENTES,
        "lotes": rows,
    }
    DIV.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for ag in AGENTES:
        mine = [r for r in rows if r["agente"] == ag]
        por_onda = Counter(r["onda"] for r in mine)
        print(f"{ag}: {len(mine)} lotes, {sum(r['questoes'] for r in mine)} questões · por onda {dict(sorted(por_onda.items()))}")
    print(f"gravado {rel(DIV)}")


def carregar() -> dict:
    if not DIV.exists():
        raise SystemExit(f"{rel(DIV)} não existe: rode --gerar")
    return json.loads(DIV.read_text(encoding="utf-8"))


# ---------------------------------------------------------------- situação dos lotes


def situacao(r: dict, autor: str) -> tuple[str, list[str], dict | None]:
    """('feito' | 'pendente' | 'erro', problemas, documento)."""
    out = ROOT / r["arquivo"]
    if not out.exists():
        return "pendente", [], None
    errors, _, _ = validate_file(out, {}, packages=PKG)
    try:
        doc = json.loads(out.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "erro", errors or ["JSON ilegível"], None
    probs = list(errors)
    ids = [it.get("id") for it in doc.get("itens") or [] if isinstance(it, dict)]
    if set(ids) != set(r["ids"]):
        falta = len(set(r["ids"]) - set(ids))
        sobra = len(set(ids) - set(r["ids"]))
        probs.append(f"{r['id']}: {falta} questão(ões) do lote sem nota, {sobra} fora do lote")
    if doc.get("autor") != autor:
        probs.append(f"{r['id']}: autor deve ser \"{autor}\" (está \"{doc.get('autor')}\")")
    return ("erro" if probs else "feito"), probs, doc


def status() -> None:
    div = carregar()
    for ag, autor in div["agentes"].items():
        mine = [r for r in div["lotes"] if r["agente"] == ag]
        by = defaultdict(Counter)
        for r in mine:
            s, _, _ = situacao(r, autor)
            by[r["onda"]][s] += 1
            by[r["onda"]]["questoes_" + s] += r["questoes"]
        print(f"Agente {ag} ({autor})")
        for onda in sorted(by):
            c = by[onda]
            tot = c["feito"] + c["pendente"] + c["erro"]
            print(f"  onda {onda}: {c['feito']}/{tot} lotes feitos ({c['questoes_feito']} questões) · {c['erro']} com erro · {c['pendente']} pendentes")


def proximos(ag: str, n: int) -> None:
    div = carregar()
    autor = div["agentes"][ag]
    erros, pend = [], []
    for r in div["lotes"]:
        if r["agente"] != ag:
            continue
        s, probs, _ = situacao(r, autor)
        if s == "erro":
            erros.append((r, probs))
        elif s == "pendente":
            pend.append((r, []))
    lista = (erros + pend)[:n]
    if not lista:
        print(f"Agente {ag}: nenhum lote pendente.")
        return
    for r, probs in lista:
        tag = "CORRIGIR" if probs else "fazer"
        print(f"[{tag}] ordem {r['ordem']} · onda {r['onda']} · {r['id']} · {r['questoes']} questões · {r['figuras']} com figura")
        print(f"         pacote: pipeline/.cache/questoes-dificuldade/{r['pacote']}")
        print(f"         saída:  {r['arquivo']}")
        for p in probs[:5]:
            print(f"         - {p}")
    restantes = len(erros) + len(pend)
    print(f"({restantes} lote(s) por fazer ou corrigir; onda do próximo: {lista[0][0]['onda']})")


# ---------------------------------------------------------------- qualidade


def itens_do_agente(div: dict, ag: str) -> list[dict]:
    autor = div["agentes"][ag]
    out = []
    for r in div["lotes"]:
        if r["agente"] != ag:
            continue
        s, _, doc = situacao(r, autor)
        if doc is None:
            continue
        for it in doc.get("itens") or []:
            if isinstance(it, dict) and it.get("nivel") in (1, 2, 3):
                out.append({**it, "lote": r["id"], "disciplina": r["disciplina"], "situacao": s, "suspeitas": len(doc.get("suspeitas") or [])})
    return out


def perfil(itens: list[dict]) -> dict:
    n = len(itens)
    c = Counter(i["nivel"] for i in itens)
    return {"n": n, **{k: (100 * c[k] / n if n else 0.0) for k in (1, 2, 3)}}


def conferir(md: Path | None) -> None:
    div = carregar()
    linhas: list[str] = ["# Conferência da classificação de dificuldade", "", f"Gerado em {datetime.now():%d/%m/%Y %H:%M}.", ""]
    dados = {ag: itens_do_agente(div, ag) for ag in div["agentes"]}
    linhas += ["## Visão geral", "", "| agente | questões | lotes com erro | % 1 | % 2 | % 3 | motivo (palavras, média) | motivos repetidos | motivos genéricos | lotes uniformes | suspeitas |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for ag, its in dados.items():
        p = perfil(its)
        mot = [str(i.get("motivo", "")).strip().lower() for i in its]
        rep = sum(v for v in Counter(mot).values() if v > 1)
        gen = sum(1 for m in mot if GENERICO.search(m))
        por_lote = defaultdict(list)
        for i in its:
            por_lote[i["lote"]].append(i["nivel"])
        uniformes = sum(1 for v in por_lote.values() if len(v) >= 20 and len(set(v)) == 1)
        erros = sum(1 for r in div["lotes"] if r["agente"] == ag and situacao(r, div["agentes"][ag])[0] == "erro")
        susp = sum({i["lote"]: i["suspeitas"] for i in its}.values())
        media = sum(len(m.split()) for m in mot) / len(mot) if mot else 0
        linhas.append(
            f"| {ag} | {p['n']} | {erros} | {p[1]:.0f} | {p[2]:.0f} | {p[3]:.0f} | {media:.1f} | {rep} ({100 * rep / max(1, len(mot)):.0f}%) | {gen} | {uniformes} | {susp} |"
        )
    linhas += ["", "## Por disciplina (os dois recebem lotes alternados: diferença grande = critério diferente)", "",
               "| disciplina | A n | A 1/2/3 % | B n | B 1/2/3 % | maior diferença (p.p.) |", "|---|---|---|---|---|---|"]
    discs = sorted({i["disciplina"] for its in dados.values() for i in its})
    alertas = []
    for d in discs:
        pa = perfil([i for i in dados.get("A", []) if i["disciplina"] == d])
        pb = perfil([i for i in dados.get("B", []) if i["disciplina"] == d])
        dif = max(abs(pa[k] - pb[k]) for k in (1, 2, 3)) if pa["n"] and pb["n"] else 0.0
        flag = " ⚠" if pa["n"] >= 40 and pb["n"] >= 40 and dif > 15 else ""
        if flag:
            alertas.append(d)
        linhas.append(f"| {d} | {pa['n']} | {pa[1]:.0f}/{pa[2]:.0f}/{pa[3]:.0f} | {pb['n']} | {pb[1]:.0f}/{pb[2]:.0f}/{pb[3]:.0f} | {dif:.0f}{flag} |")
    linhas += ["", f"Disciplinas com diferença acima de 15 p.p. (40+ questões de cada lado): {', '.join(alertas) or 'nenhuma'}.",
               "Próximo passo: `--amostra A` e `--amostra B`, notas às cegas e `--comparar`."]
    texto = "\n".join(linhas) + "\n"
    print(texto)
    if md:
        md.parent.mkdir(parents=True, exist_ok=True)
        md.write_text(texto, encoding="utf-8")
        print(f"gravado {md}")


def amostra(ag: str, n: int, semente: int) -> None:
    div = carregar()
    its = [i for i in itens_do_agente(div, ag) if i["situacao"] == "feito"]
    if not its:
        raise SystemExit(f"agente {ag}: nenhum lote feito ainda")
    pacotes: dict[str, dict] = {}
    for r in div["lotes"]:
        p = PKG / r["pacote"]
        if r["agente"] == ag and p.exists():
            for q in json.loads(p.read_text(encoding="utf-8"))["questoes"]:
                pacotes[q["id"]] = q
    its = [i for i in its if i["id"] in pacotes]
    escolhidas = random.Random(semente).sample(its, min(n, len(its)))
    AUD.mkdir(parents=True, exist_ok=True)
    stamp = f"{ag}-{datetime.now():%Y%m%d-%H%M}-s{semente}"
    md = [f"# Amostra cega do agente {ag} ({len(escolhidas)} questões, semente {semente})", "",
          "Dê a nota (1, 2 ou 3) pela rubrica de pipeline/briefs/questoes-dificuldade.md SEM abrir a chave. "
          f"Grave as notas em um JSON {{\"tec_...\": 2, ...}} e rode `--comparar {ag} <arquivo>`.", ""]
    for k, it in enumerate(escolhidas, 1):
        q = pacotes[it["id"]]
        md += [f"## {k}. {it['id']} · {it['disciplina']}", ""]
        if q.get("textoBase"):
            md += ["**Texto-base:**", "", q["textoBase"], ""]
        md += [q["enunciado"], ""]
        md += [f"- {a['letra']}) {a['texto']}" for a in q["alternativas"]]
        md += ["", f"Gabarito: {q['gabarito']}" + (f" · figuras: {', '.join(q['figuras'])}" if q.get("figuras") else ""), "", "Nota: ___", ""]
    (AUD / f"amostra-{stamp}.md").write_text("\n".join(md), encoding="utf-8")
    chave = {it["id"]: {"nivel": it["nivel"], "motivo": it.get("motivo", ""), "lote": it["lote"]} for it in escolhidas}
    (AUD / f"chave-{stamp}.json").write_text(json.dumps(chave, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"amostra: {rel(AUD / f'amostra-{stamp}.md')}\nchave (não abra antes de dar as notas): {rel(AUD / f'chave-{stamp}.json')}")


def kappa_ponderado(pares: list[tuple[int, int]]) -> float:
    """Kappa de Cohen com pesos quadráticos para as notas 1, 2 e 3."""
    if not pares:
        return 0.0
    n = len(pares)
    obs = Counter(pares)
    ma = Counter(a for a, _ in pares)
    mb = Counter(b for _, b in pares)
    w = lambda a, b: ((a - b) ** 2) / 4  # noqa: E731
    do = sum(w(a, b) * c for (a, b), c in obs.items()) / n
    de = sum(w(a, b) * ma[a] * mb[b] for a in (1, 2, 3) for b in (1, 2, 3)) / (n * n)
    return 1.0 if de == 0 else 1 - do / de


def comparar(ag: str, arquivo: Path) -> None:
    div = carregar()
    agente = {i["id"]: i for i in itens_do_agente(div, ag)}
    bruto = json.loads(arquivo.read_text(encoding="utf-8"))
    notas = {x["id"]: x["nivel"] for x in bruto["itens"]} if isinstance(bruto, dict) and "itens" in bruto else bruto
    pares, difs = [], []
    for qid, nv in notas.items():
        if qid not in agente or nv not in (1, 2, 3):
            continue
        a = agente[qid]["nivel"]
        pares.append((nv, a))
        if nv != a:
            difs.append((qid, nv, a, agente[qid].get("motivo", "")))
    if not pares:
        raise SystemExit("nenhuma questão em comum com o agente")
    iguais = sum(1 for a, b in pares if a == b)
    perto = sum(1 for a, b in pares if abs(a - b) <= 1)
    print(f"Agente {ag}: {len(pares)} questões · iguais {100 * iguais / len(pares):.0f}% · até 1 nível {100 * perto / len(pares):.0f}% · kappa ponderado {kappa_ponderado(pares):.2f}")
    m = Counter(pares)
    print("conferente \\ agente   1    2    3")
    for a in (1, 2, 3):
        print(f"        {a}            {m[(a, 1)]:>3}  {m[(a, 2)]:>3}  {m[(a, 3)]:>3}")
    for qid, nv, a, mot in difs:
        print(f"  {qid}: conferente {nv} × agente {a} — {mot}")
    print("Referência: kappa ≥ 0,60 e 85%+ até 1 nível = aceitável; abaixo de 0,40 ou distância 2 frequente = refazer os lotes.")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--gerar", action="store_true")
    g.add_argument("--status", action="store_true")
    g.add_argument("--proximos", choices=sorted(AGENTES))
    g.add_argument("--conferir", action="store_true")
    g.add_argument("--amostra", choices=sorted(AGENTES))
    g.add_argument("--comparar", nargs=2, metavar=("AGENTE", "NOTAS"))
    ap.add_argument("--forcar", action="store_true")
    ap.add_argument("-n", type=int, default=None)
    ap.add_argument("--semente", type=int, default=1)
    ap.add_argument("--md")
    a = ap.parse_args(argv)
    if a.gerar:
        gerar(a.forcar)
    elif a.status:
        status()
    elif a.proximos:
        proximos(a.proximos, a.n or 10)
    elif a.conferir:
        conferir(Path(a.md) if a.md else None)
    elif a.amostra:
        amostra(a.amostra, a.n or 30, a.semente)
    else:
        ag, f = a.comparar
        if ag not in AGENTES:
            raise SystemExit("agente deve ser A ou B")
        comparar(ag, Path(f))
    return 0


if __name__ == "__main__":
    sys.exit(main())
