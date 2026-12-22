from pathlib import Path
import json
"""PDF de revisão semanal: orçamento (pipeline/revisao_semanal.py) e montagem do tema (pipeline/build_revisao.py)."""
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from acervo_lib import INDEX  # noqa: E402
from build_revisao import RevisaoError, Theme, render_mapa, render_theme  # noqa: E402
from revisao_semanal import (FLOOR_PAGES, MANDATORY_SCORE, allocate, budget, list_items, mapa_linhas,  # noqa: E402
                             para_fixar)

needs_index = pytest.mark.skipif(not INDEX.exists(), reason="índice do acervo ausente (acervo_fila.py --gerar)")


# ---------------------------------------------------------------- repartição

def test_allocate_soma_exata_em_meias_paginas():
    out = allocate({"a": 3.0, "b": 2.0, "c": 1.0}, 20, 0.5)
    assert sum(out.values()) == 20
    assert all((v * 2) == int(v * 2) for v in out.values())
    assert out["a"] > out["b"] > out["c"]


def test_allocate_respeita_piso_e_teto():
    out = allocate({"a": 10.0, "b": 1.0, "c": 1.0}, 30, 0.5, floor={"b": 8, "c": 8}, ceil={"a": 12})
    assert sum(out.values()) == 30
    assert out["a"] <= 12
    assert out["b"] >= 8 and out["c"] >= 8


# ---------------------------------------------------------------- leitura das seções

SEC = """Texto.

## Mapa da seção

| Critério | Resposta |
|---|---|
| Quem revoga? | Quem editou |
| Efeito? | Ex nunc |

### Para fixar
- Primeiro item que continua
  na linha seguinte.
- Segundo item.
"""


def test_para_fixar_junta_linhas_de_continuacao():
    assert para_fixar(SEC) == ["Primeiro item que continua na linha seguinte.", "Segundo item."]


def test_mapa_le_linhas_da_tabela_sem_cabecalho():
    assert mapa_linhas(SEC) == ["Quem revoga? — Quem editou", "Efeito? — Ex nunc"]


def test_list_items_ignora_tabela():
    assert list_items("- a\n| x | y |\n- b") == ["a", "b"]


# ---------------------------------------------------------------- orçamento real do CFO BM

@pytest.fixture(scope="module")
def orc():
    return budget("CBMPE_OFICIAL", 200)


@needs_index
def test_orcamento_soma_o_total_com_uma_lingua(orc):
    aj = Path(__file__).resolve().parents[2] / "content/revisao-semanal/cbmpe-oficial/_ajustes.json"
    extra = json.loads(aj.read_text(encoding="utf-8")).get("acrescimo", 0) if aj.exists() else 0
    assert orc["paginasLidas"] == pytest.approx(200 + extra)  # 200 do PC1 + margem aprovada pelo dono
    d = orc["disciplinas"]
    assert d["lingua-inglesa"]["paginas"] == d["lingua-espanhola"]["paginas"]  # mesma vaga
    assert len(d) == 13


@needs_index
def test_orcamento_piso_teto_e_temas(orc):
    for d, v in orc["disciplinas"].items():
        assert v["paginas"] >= FLOOR_PAGES, d
        # o cálculo respeita o teto; só o remanejamento manual (_ajustes.json, "paginasCalculadas") o ultrapassa
        assert v.get("paginasCalculadas", v["paginas"]) <= max(v["teto"], FLOOR_PAGES), d
        assert abs(sum(t["paginas"] for t in v["temas_orc"]) - v["paginas"]) < 0.01, d
        # mapa do tema garante 0,4 pág.; só o remanejamento manual (_ajustes.json) desce abaixo disso
        assert all(t["paginas"] >= (0.25 if "ajuste" in t else 0.4) for t in v["temas_orc"]), d


@needs_index
def test_orcamento_peso_segue_a_prova(orc):
    d = orc["disciplinas"]
    # 8 e 7 questões, com muito conteúdo obrigatório: as duas maiores fatias
    top = sorted(d, key=lambda k: -d[k]["paginas"])[:2]
    assert set(top) == {"direito-constitucional", "direito-administrativo"}
    # Legislações PE (10 questões) fica no teto de condensação, acima das disciplinas de 5 questões menos densas
    assert d["legislacoes-pe"].get("paginasCalculadas", d["legislacoes-pe"]["paginas"]) == d["legislacoes-pe"]["teto"]
    calc = lambda k: d[k].get("paginasCalculadas", d[k]["paginas"])  # noqa: E731  (antes dos ajustes do leitor-teste)
    assert calc("legislacoes-pe") > calc("biologia")


@needs_index
def test_secoes_obrigatorias_tem_nota_minima(orc):
    from revisao_semanal import contest_data
    secs = {s["id"]: s for th in contest_data("CBMPE_OFICIAL")["themes"] for s in th["secoes"]}
    for v in orc["disciplinas"].values():
        for t in v["temas_orc"]:
            assert all(secs[s]["score"] >= MANDATORY_SCORE for s in t["obrigatorias"])


# ---------------------------------------------------------------- montagem do tema

BODY = """```mapa
Atos
- Elementos → 1 !cai
  - ==COM-FI-FOR-M-OB== !decorar
- Extinção → 2
```

### Elementos do ato !cai
Competência é a atribuição fixada por norma.

### Anulação
Retira ato ilegal, com efeito retroativo.

### Revogação
Retira ato válido inconveniente, com efeito prospectivo.

### Quadro: anulação × revogação
| Critério | Anulação | Revogação |
|---|---|---|
| Efeito | ex tunc | ex nunc |

### Não confunda
- **A × B**: diferença.
"""


def test_render_theme_cartoes_quadro_e_mapa():
    th = render_theme(Theme(id="d/t", title="T", meta={}, body=BODY))
    assert not th.errors
    assert th.cards == 3
    assert 'class="root">Atos<' in th.html
    assert "→ cartão 1" in th.html
    assert 'class="mn">COM-FI-FOR-M-OB<' in th.html
    assert th.html.count('class="seal"') == 1
    assert 'class="quadro"' in th.html and 'class="nc"' in th.html
    # 2 cartões estreitos formam um par; o 3º, sem par, ocupa a linha inteira
    assert th.html.count('class="cards"') == 1
    assert 'class="card wide" id="d-t-c3"' in th.html


def test_foco_no_maximo_uma_vez():
    body = BODY + "\n### X\nTexto.\n\n> [!foco] Um\n> a\n\n### Y\nTexto.\n\n> [!foco] Dois\n> b\n"
    th = render_theme(Theme(id="d/t", title="T", meta={}, body=body))
    assert any("FOCO" in e for e in th.errors)


def test_mapa_exige_no_central():
    with pytest.raises(RevisaoError):
        render_mapa("- ramo sem nó central")


# ---------------------------------------------------------------- validador, ajustes e leitor-teste

def test_ref_numbers_intervalos_e_listas():
    from validate_revisao import ref_numbers
    assert ref_numbers("3–6") == {3, 4, 5, 6}
    assert ref_numbers("1, 2") == {1, 2}
    assert ref_numbers("7; 9-10") == {7, 9, 10}


def test_validador_proibe_remissao_e_plano():
    import re as _re
    from validate_revisao import FORBIDDEN
    hits = lambda t: [m for rx, m in FORBIDDEN if _re.search(rx, t, _re.I)]  # noqa: E731
    assert hits("Como vimos no cartão anterior")
    assert hits("Revise em Meus resumos")
    assert hits("Aula 05, págs. 10 a 12")
    assert not hits("A anulação retira ato ilegal com efeito retroativo.")


def test_ajustes_somam_zero_por_disciplina(tmp_path, monkeypatch):
    import json as _json
    import revisao_semanal as rs
    monkeypatch.setattr(rs, "OUT_ROOT", tmp_path)
    (tmp_path / "x").mkdir()
    themes = [{"id": "d/a", "paginas": 2.0, "cobrir": 10}, {"id": "d/b", "paginas": 1.0, "cobrir": 5}]
    monkeypatch.setitem(rs.SLUG, "X", "x")
    (tmp_path / "x" / "_ajustes.json").write_text(_json.dumps({"temas": {"d/a": 0.5, "d/b": -0.5}}), encoding="utf-8")
    out = rs.apply_adjustments([dict(t) for t in themes], "X", "d")
    assert [t["paginas"] for t in out] == [2.5, 0.5] and out[0]["paginasCalculadas"] == 2.0
    (tmp_path / "x" / "_ajustes.json").write_text(_json.dumps({"temas": {"d/a": 0.5}}), encoding="utf-8")
    with pytest.raises(SystemExit):
        rs.apply_adjustments([dict(t) for t in themes], "X", "d")


def test_leitor_corrigir_conta_so_respondivel_e_certa(tmp_path, monkeypatch):
    import json as _json
    import revisao_semanal as rs
    monkeypatch.setattr(rs, "LEITOR_CACHE", tmp_path)
    (tmp_path / "d__t.gabarito.json").write_text(_json.dumps({"q1": "A", "q2": "B", "q3": "C", "q4": "D"}), encoding="utf-8")
    (tmp_path / "d__t.respostas.json").write_text(_json.dumps({"respostas": [
        {"id": "q1", "respondivel": True, "resposta": "A"},
        {"id": "q2", "respondivel": True, "resposta": "C"},     # errada
        {"id": "q3", "respondivel": False, "resposta": "C"},    # palpite certo não conta
        {"id": "q4", "respondivel": True, "resposta": "d"}],
        "compreensao": [{"cartao": "2", "problema": "sigla", "resolvida": True}]}), encoding="utf-8")
    r = rs.leitor_corrigir("d/t")
    assert r["certasPelaPagina"] == 2 and r["taxa"] == 0.5 and not r["aprovado"]
    assert [f["id"] for f in r["falhas"]] == ["q2", "q3"] and r["duvidasAbertas"] == []


def test_allocate_piso_vale_mesmo_quando_todos_ficam_presos():
    # caso do CFOA: quase todos presos ao piso; a sobra vai por cima do piso, sem zerar ninguém
    out = allocate({"a": 5.0, "b": 1.0, "c": 1.0}, 20, 0.5, floor={"a": 6, "b": 6, "c": 6}, ceil={"a": 7, "b": 7, "c": 7})
    assert sum(out.values()) == 20
    assert all(6 <= v <= 7 for v in out.values())


@needs_index
def test_cfoa_reaproveita_temas_do_cfo_bm_com_as_paginas_de_origem():
    from revisao_semanal import reuse, reused_pages
    if not reuse("CBMPE_CFOA"):
        pytest.skip("sem _reuso.json do CFOA")
    b = budget("CBMPE_CFOA")
    fixed = reused_pages("CBMPE_CFOA")
    for d, v in b["disciplinas"].items():
        assert v["paginas"] >= b["regras"]["pisoDisciplina"]
        for t in v["temas_orc"]:
            assert t["paginas"] > 0, t["id"]
            if t["id"] in fixed:
                assert t.get("reaproveitado") and t["paginas"] == fixed[t["id"]]
        assert abs(sum(t["paginas"] for t in v["temas_orc"]) - v["paginas"]) < 1e-6


# ---------------------------------------------------------------- lista própria de temas (_temas.json, CFO PM)

@needs_index
def test_cfo_pm_usa_a_lista_de_temas_do_edital_oficial():
    from revisao_semanal import contest_data, reuse, reused_pages, temas_spec
    spec = temas_spec("PMPE_OFICIAL")
    b = budget("PMPE_OFICIAL")
    temas = {t["id"]: t for v in b["disciplinas"].values() for t in v["temas_orc"]}
    assert set(temas) == {t["id"] for t in spec["temas"]}
    # 205 págs. aprovadas pelo dono em 19/12/2026; até 210 desde 20/12/2026 (acréscimo só para temas reprovados no leitor-teste)
    assert 204.5 < b["paginasLidas"] <= 210
    # o edital da PMPE cobra Penal, Processo Penal, Processo Penal Militar e tratados; não cobra o Código Disciplinar
    assert {"direito-penal", "direito-processual-penal", "direito-processual-penal-militar", "direitos-garantias"} <= set(b["disciplinas"])
    assert "legislacoes-pe" not in b["disciplinas"]
    for tid, pages in reused_pages("PMPE_OFICIAL").items():
        assert temas[tid]["paginas"] == pages
    novos = [t for t in contest_data("PMPE_OFICIAL")["themes"] if t["id"] not in reuse("PMPE_OFICIAL")]
    assert len(novos) == 22 and all(t["secoes"] for t in novos)


def test_conceitos_de_um_item_de_lei_contam_as_partes():
    from revisao_semanal import law_concepts
    assert law_concepts("Reabilitação: prazo de 2 anos, requisitos e efeitos") == 3
    assert law_concepts("Regras (art. 27, 28 e 29); exceções") == 2  # vírgula dentro de parênteses não conta
