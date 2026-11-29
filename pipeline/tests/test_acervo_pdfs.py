"""Acervo → PDFs por concurso (pipeline/acervo_pdfs.py)."""
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from acervo_lib import INDEX  # noqa: E402
from acervo_pdfs import plan  # noqa: E402
from acervo_taxonomia import load_temas  # noqa: E402

pytestmark = pytest.mark.skipif(not INDEX.exists(), reason="índice do acervo ausente (acervo_fila.py --gerar)")


@pytest.fixture(scope="module")
def idx():
    from acervo_lib import load_index
    return load_index()


def test_cfo_bm_todo_trecho_tem_destino(idx):
    pdfs, rep = plan("CBMPE_OFICIAL", idx)
    assert pdfs
    assert rep["trechoSemDestino"] == []
    assert rep["semAcervo"] == []


def test_combo_e_a_uniao_dos_membros(idx):
    combo = {s for p in plan("CBMPE_COMBO", idx)[0] for s in p["secoes"]}
    for k in ("CBMPE_OFICIAL", "CBMPE_SOLDADO"):
        assert {s for p in plan(k, idx)[0] for s in p["secoes"]} <= combo


def test_mesmo_conjunto_mesmo_arquivo(idx):
    a = {p["id"]: p["secoes"] for p in plan("CBMPE_OFICIAL", idx)[0]}
    b = {p["id"]: p["secoes"] for p in plan("PMPE_OFICIAL", idx)[0]}
    for pid in set(a) & set(b):
        assert a[pid] == b[pid]  # id igual => seções iguais (arquivo compartilhado)
    for pid, secs in a.items():
        disc, tema = pid.split("/")[0], pid.split("/")[1].split("~")[0]
        total = len(next(t for t in load_temas(disc)["temas"] if t["slug"] == tema)["secoes"])
        assert ("~" in pid) == (len(secs) < total)  # recortado <=> leva o hash no id
