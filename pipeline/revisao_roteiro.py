"""Roteiro dos 7 dias do PDF de revisão semanal: divide as disciplinas em partes (nos limites dos temas) e distribui as
partes pelos dias com páginas equilibradas, alternando famílias (jurídica × exatas × natureza × linguagens).

Regras (plano aprovado, fase 6 e verificação):
- cada dia fica a ± TOLERANCE páginas da média (páginas lidas por um aluno: conta UMA língua estrangeira);
- uma disciplina com mais de MAX_PART páginas vira partes equilibradas (nunca no meio de um tema); duas partes da mesma
  disciplina nunca caem no mesmo dia e saem em ordem (parte 1 antes da parte 2);
- evita duas partes da mesma família no mesmo dia (penalidade, não proibição: a jurídica tem mais partes que dias);
- as duas línguas estrangeiras são alternativas: ficam juntas no mesmo dia e só a maior conta no total do dia.

Puro (sem I/O): build_revisao.py monta a entrada com as medidas e grava o resultado em _roteiro.json.
"""
from __future__ import annotations

import math
import random
from dataclasses import dataclass, field

DAYS = 7
MAX_PART = 13.0  # páginas por disciplina num mesmo dia (acima disso, a disciplina é dividida)
TOLERANCE = 3.0
PART_SHARE = 0.6  # parte de disciplina de no máximo 60% da média do dia (o teto MAX_PART vale nos PDFs longos)
FAMILIES = {
    "direito-constitucional": "juridica", "direito-administrativo": "juridica", "legislacoes-pe": "juridica",
    "direito-penal-militar": "juridica", "lingua-portuguesa": "linguagens", "lingua-inglesa": "linguagens",
    "lingua-espanhola": "linguagens", "matematica": "exatas", "estatistica": "exatas", "informatica": "exatas",
    "fisica": "natureza", "quimica": "natureza", "biologia": "natureza",
    # CFOA
    "direito-processual-penal-militar": "juridica", "direitos-humanos": "juridica", "raciocinio-logico": "exatas",
    "administracao": "gestao",
    # CFO PM
    "direito-penal": "juridica", "direito-processual-penal": "juridica", "direitos-garantias": "juridica",
    # CFHP
    "historia-pe": "humanas", "atualidades": "humanas", "dh-legislacao-extravagante": "juridica",
    # Agente PCPE
    "contabilidade-geral": "gestao", "legislacao-pcpe": "juridica", "legislacao-penal-especial": "juridica",
}
FAMILY_ORDER = ["juridica", "exatas", "gestao", "linguagens", "natureza", "humanas"]
ALTERNATIVES = [("lingua-inglesa", "lingua-espanhola")]  # o aluno lê uma das duas


@dataclass
class Part:
    disc: str
    index: int  # 1-based
    of: int
    themes: list[tuple[str, float]]
    alt: list["Part"] = field(default_factory=list)  # parte alternativa (outra língua), impressa junto

    @property
    def pages(self) -> float:
        own = sum(p for _, p in self.themes)
        return max([own] + [a.pages for a in self.alt])

    @property
    def family(self) -> str:
        return FAMILIES.get(self.disc, self.disc)


def split_balanced(themes: list[tuple[str, float]], k: int) -> list[list[tuple[str, float]]]:
    """Corta a sequência de temas em k partes contíguas minimizando a maior parte (k pequeno: busca exaustiva)."""
    n = len(themes)
    k = max(1, min(k, n))
    if k == 1:
        return [themes]
    pre = [0.0]
    for _, p in themes:
        pre.append(pre[-1] + p)
    best: tuple[float, list[int]] | None = None

    def rec(start: int, left: int, cuts: list[int], worst: float) -> None:
        nonlocal best
        if best and worst >= best[0]:
            return
        if left == 1:
            w = max(worst, pre[n] - pre[start])
            if not best or w < best[0]:
                best = (w, cuts[:])
            return
        for end in range(start + 1, n - left + 2):
            cuts.append(end)
            rec(end, left - 1, cuts, max(worst, pre[end] - pre[start]))
            cuts.pop()

    rec(0, k, [], 0.0)
    assert best
    bounds = [0] + best[1] + [n]
    return [themes[bounds[i]:bounds[i + 1]] for i in range(k)]


def make_parts(discs: list[tuple[str, list[tuple[str, float]]]], max_part: float = MAX_PART) -> list[Part]:
    by = dict(discs)
    alt_second = {b for a, b in ALTERNATIVES if a in by and b in by}
    parts: list[Part] = []
    for disc, themes in discs:
        if disc in alt_second or not themes:
            continue
        alt_disc = next((b for a, b in ALTERNATIVES if a == disc and b in by), None)
        total = max(sum(p for _, p in themes), sum(p for _, p in by[alt_disc]) if alt_disc else 0)
        k = max(1, math.ceil(total / max_part - 1e-9))
        if alt_disc:
            k = 1  # línguas alternativas ficam inteiras no mesmo dia (cabem em um dia: ~12 páginas)
        chunks = split_balanced(themes, k)
        for i, ch in enumerate(chunks, 1):
            p = Part(disc, i, len(chunks), ch)
            if alt_disc:
                p.alt = [Part(alt_disc, 1, 1, by[alt_disc])]
            parts.append(p)
    return parts


def _cost(days: list[list[Part]], target: float) -> float:
    c = 0.0
    for d in days:
        load = sum(p.pages for p in d)
        c += (load - target) ** 2
        if abs(load - target) > TOLERANCE:
            c += 50 * (abs(load - target) - TOLERANCE)
        fams: dict[str, int] = {}
        discs: set[str] = set()
        for p in d:
            fams[p.family] = fams.get(p.family, 0) + 1
            if p.disc in discs:
                c += 1000  # duas partes da mesma disciplina no mesmo dia
            discs.add(p.disc)
        c += 6 * sum(n - 1 for n in fams.values() if n > 1)
    seen: dict[str, list[tuple[int, int]]] = {}
    for di, d in enumerate(days):
        for p in d:
            seen.setdefault(p.disc, []).append((p.index, di))
    for lst in seen.values():  # parte 1 num dia anterior ao da parte 2
        lst.sort()
        c += 500 * sum(1 for (_, x), (_, y) in zip(lst, lst[1:]) if y <= x)
    return c


def plan_days(discs: list[tuple[str, list[tuple[str, float]]]], days: int = DAYS, seed: int = 7,
              iters: int = 40000) -> list[list[Part]]:
    """discs: [(disc, [(tema, páginas), ...]), ...] na ordem do PDF. Devolve os dias, cada um com as partes já
    ordenadas (famílias alternadas) e as partes de cada disciplina em ordem crescente de dia."""
    total = sum(p for _, ts in discs for _, p in ts)
    # PDF curto (dia de ~14 págs., CFHP 21/12/2026): partes menores, senão uma parte sozinha já desequilibra o dia
    parts = make_parts(discs, min(MAX_PART, max(6.0, PART_SHARE * total / days)))
    target = sum(p.pages for p in parts) / days
    rng = random.Random(seed)
    # início: maior primeiro, no dia mais leve que não tenha a disciplina nem (se possível) a família
    best_days: list[list[Part]] = [[] for _ in range(days)]
    for p in sorted(parts, key=lambda p: -p.pages):
        def key(i: int) -> tuple:
            d = best_days[i]
            return (any(q.disc == p.disc for q in d), any(q.family == p.family for q in d), sum(q.pages for q in d))
        best_days[min(range(days), key=key)].append(p)
    cur = [d[:] for d in best_days]
    cur_c = best_c = _cost(cur, target)
    temp = 20.0
    for it in range(iters):
        a, b = rng.sample(range(days), 2)
        if not cur[a]:
            continue
        ia = rng.randrange(len(cur[a]))
        swap = cur[b] and rng.random() < 0.6
        ib = rng.randrange(len(cur[b])) if swap else None
        if swap:
            cur[a][ia], cur[b][ib] = cur[b][ib], cur[a][ia]
        else:
            cur[b].append(cur[a].pop(ia))
        c = _cost(cur, target)
        if c <= cur_c or rng.random() < math.exp((cur_c - c) / max(temp, 1e-3)):
            cur_c = c
            if c < best_c:
                best_c, best_days = c, [d[:] for d in cur]
        else:  # desfaz
            if swap:
                cur[a][ia], cur[b][ib] = cur[b][ib], cur[a][ia]
            else:
                cur[a].insert(ia, cur[b].pop())
        temp = 20.0 * (1 - it / iters)
    order = {d: i for i, (d, _) in enumerate(discs)}
    for d in best_days:  # ordem dentro do dia: alterna famílias, a mais pesada primeiro
        d.sort(key=lambda p: (FAMILY_ORDER.index(p.family) if p.family in FAMILY_ORDER else 9, order.get(p.disc, 99)))
        alt: list[Part] = []
        while d:
            last = alt[-1].family if alt else None
            nxt = next((p for p in d if p.family != last), d[0])
            d.remove(nxt)
            alt.append(nxt)
        d.extend(alt)
    return best_days


def day_load(day: list[Part]) -> float:
    return round(sum(p.pages for p in day), 2)


def keep_saved(saved: dict | None, discs: list[tuple[str, list[tuple[str, float]]]]) -> list[list[Part]] | None:
    """Roteiro gravado (_roteiro.json) refeito com as páginas atuais, se ainda vale: as partes de cada disciplina cobrem
    exatamente os temas dela, na ordem, e todo dia fica a ± TOLERANCE da média. Sem isso, None (planeje de novo).
    Evita que o roteiro mude a cada montagem só porque as medidas da montagem anterior variaram uma fração de página."""
    if not saved or not saved.get("dias"):
        return None
    pages = {t: p for _, ths in discs for t, p in ths}
    order = {d: [t for t, _ in ths] for d, ths in discs}
    got: dict[str, list[str]] = {}
    days: list[list[Part]] = []
    for dia in saved["dias"]:
        d: list[Part] = []
        for x in dia["partes"]:
            if any(t not in pages for t in x["temas"]):
                return None
            part = Part(x["disciplina"], x["parte"], x["de"], [(t, pages[t]) for t in x["temas"]])
            got.setdefault(x["disciplina"], []).extend(x["temas"])
            if x.get("alternativa") and d and d[-1].alt == [] and d[-1].disc != part.disc and \
                    any(part.disc in pair and d[-1].disc in pair for pair in ALTERNATIVES):
                d[-1].alt = [part]
            else:
                d.append(part)
        days.append(d)
    if got != {k: v for k, v in order.items() if v} or len(days) != DAYS:
        return None
    target = sum(day_load(d) for d in days) / len(days)
    if any(abs(day_load(d) - target) > TOLERANCE for d in days):
        return None
    return days

