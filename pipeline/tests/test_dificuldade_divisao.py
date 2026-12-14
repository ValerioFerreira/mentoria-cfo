import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from questoes.dificuldade_divisao import dividir, kappa_ponderado  # noqa: E402


def fila_e_pacotes(tmp_path: Path):
    lotes = []
    nid = 0
    pkg = tmp_path / "pacotes"
    pkg.mkdir()

    def lote(disc, nome, concurso="CBMPE_OFICIAL", reforco=False, n=10):
        nonlocal nid
        qs = []
        for _ in range(n):
            nid += 1
            qs.append({"id": f"tec_{nid}"})
        lid = f"{disc}/{nome}"
        (pkg / f"{disc}__{nome}.json").write_text(json.dumps({"arquivoDeSaida": f"content/x/{lid}.json", "questoes": qs}), encoding="utf-8")
        lotes.append({"id": lid, "concurso": concurso, "reforco": reforco, "questoes": n, "figuras": 0})

    for k in range(1, 8):
        lote("matematica", f"cbmpe-oficial-{k:03}")
    for k in range(1, 4):
        lote("lingua-portuguesa", f"cbmpe-oficial-{k:03}", n=9)
    lote("legislacoes-pe", "cbmpe-oficial-ref-001", reforco=True)
    lote("matematica", "cbmpe-oficial-ref-001", reforco=True)
    fila = {"concursos": [{"contest": "CBMPE_OFICIAL", "disciplinas": {
        "matematica": {"pool": 1000, "exigidas": 5}, "lingua-portuguesa": {"pool": 5000, "exigidas": 5}, "legislacoes-pe": {"pool": 2, "exigidas": 10}}}],
        "lotes": lotes}
    return fila, pkg


def test_divisao_disjunta_alternada_e_por_onda(tmp_path):
    fila, pkg = fila_e_pacotes(tmp_path)
    rows = dividir(fila, pkg)
    ids = [q for r in rows for q in r["ids"]]
    assert len(ids) == len(set(ids)) == 117
    ondas = {r["id"]: r["onda"] for r in rows}
    assert ondas["matematica/cbmpe-oficial-005"] == 1 and ondas["matematica/cbmpe-oficial-006"] == 2
    assert ondas["legislacoes-pe/cbmpe-oficial-ref-001"] == 1  # reforço de disciplina escassa
    assert ondas["matematica/cbmpe-oficial-ref-001"] == 4
    assert [r["ordem"] for r in rows] == list(range(1, len(rows) + 1))
    assert [r["onda"] for r in rows] == sorted(r["onda"] for r in rows)
    mat1 = [r["agente"] for r in rows if r["disciplina"] == "matematica" and r["onda"] == 1]
    assert mat1 == ["A", "B", "A", "B", "A"] or mat1 == ["B", "A", "B", "A", "B"]
    carga = {ag: sum(r["questoes"] for r in rows if r["agente"] == ag) for ag in "AB"}
    assert abs(carga["A"] - carga["B"]) <= 20


def test_pacote_ausente_interrompe(tmp_path):
    fila, pkg = fila_e_pacotes(tmp_path)
    (pkg / "matematica__cbmpe-oficial-001.json").unlink()
    with pytest.raises(SystemExit):
        dividir(fila, pkg)


def test_kappa_ponderado():
    assert kappa_ponderado([(1, 1), (2, 2), (3, 3)]) == pytest.approx(1.0)
    assert kappa_ponderado([(1, 3), (3, 1), (2, 2), (1, 1)]) < 0.2
    assert 0 < kappa_ponderado([(1, 1), (2, 2), (3, 3), (2, 3), (1, 2), (3, 3)]) < 1
