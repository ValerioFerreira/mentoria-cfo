"""Roteiro dos 7 dias do PDF de revisão semanal (pipeline/revisao_roteiro.py)."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from revisao_roteiro import FAMILIES, TOLERANCE, day_load, make_parts, plan_days, split_balanced  # noqa: E402

ORC = Path(__file__).resolve().parents[2] / "content/revisao-semanal/cbmpe-oficial/_orcamento.json"


def test_split_balanced_corta_nos_temas_e_equilibra():
    th = [("a", 4), ("b", 4), ("c", 2), ("d", 6)]
    parts = split_balanced(th, 2)
    assert [t for p in parts for t in p] == th  # ordem mantida, nada perdido
    assert max(sum(x for _, x in p) for p in parts) == 8


def test_linguas_alternativas_ficam_juntas_e_contam_uma_vez():
    parts = make_parts([("lingua-inglesa", [("i1", 6), ("i2", 6)]), ("lingua-espanhola", [("e1", 5), ("e2", 5)])])
    assert len(parts) == 1 and parts[0].alt and parts[0].pages == 12


@pytest.mark.skipif(not ORC.exists(), reason="sem orçamento do CFO BM")
def test_roteiro_real_equilibrado_e_em_ordem():
    orc = json.loads(ORC.read_text(encoding="utf-8"))
    discs = [(d, [(t["id"], t["paginas"]) for t in v["temas_orc"]]) for d, v in orc["disciplinas"].items()]
    days = plan_days(discs)
    assert len(days) == 7
    loads = [day_load(d) for d in days]
    media = sum(loads) / 7
    assert all(abs(x - media) <= TOLERANCE for x in loads), loads
    temas = [t for d in days for p in d for q in [p] + p.alt for t, _ in q.themes]
    assert sorted(temas) == sorted(t for _, ths in discs for t, _ in ths)  # todo tema uma vez
    pos: dict[str, list[tuple[int, int]]] = {}
    for i, d in enumerate(days):
        assert len({p.disc for p in d}) == len(d)  # duas partes da mesma disciplina nunca no mesmo dia
        for p in d:
            pos.setdefault(p.disc, []).append((p.index, i))
        fams = [p.family for p in d]
        assert len(set(fams)) >= 2  # dia nunca de uma família só
    for lst in pos.values():
        lst.sort()
        assert all(a[1] < b[1] for a, b in zip(lst, lst[1:]))  # parte 1 antes da parte 2
    assert set(FAMILIES) >= {d for d, _ in discs}


def test_roteiro_gravado_e_mantido_enquanto_vale():
    from revisao_roteiro import keep_saved
    discs = [("direito-administrativo", [("da1", 10), ("da2", 10)]), ("matematica", [("m1", 8)])]
    saved = {"dias": [{"partes": [{"disciplina": "direito-administrativo", "parte": 1, "de": 1, "temas": ["da1", "da2"]}]}]
             + [{"partes": [{"disciplina": "matematica", "parte": 1, "de": 1, "temas": ["m1"]}]}] + [{"partes": []}] * 5}
    assert keep_saved(saved, discs) is None  # dias fora da tolerância: planeja de novo
    days = [[("direito-administrativo", 1, 2, ["da1"])], [("direito-administrativo", 2, 2, ["da2"])], [("matematica", 1, 1, ["m1"])]]
    discs7 = discs + [(f"x{i}", [(f"x{i}t", 9.4)]) for i in range(4)]
    saved = {"dias": [{"partes": [{"disciplina": d, "parte": i, "de": n, "temas": t} for d, i, n, t in dd]} for dd in days]
             + [{"partes": [{"disciplina": f"x{i}", "parte": 1, "de": 1, "temas": [f"x{i}t"]}]} for i in range(4)]}
    kept = keep_saved(saved, discs7)
    assert kept is not None and [p.disc for p in kept[0]] == ["direito-administrativo"]
    assert keep_saved(saved, discs7[:-1]) is None  # tema que saiu do PDF: planeja de novo
