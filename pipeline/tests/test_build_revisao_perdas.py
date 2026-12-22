"""Conferência de conteúdo perdido na paginação do PDF de revisão (avaliação do CFOA, 16/12/2026)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_revisao as b  # noqa: E402

PAR = ('<div class="cards"><div class="card" id="x-c3"><div class="ch"><span class="no">3</span><h3>Disputa</h3></div>'
       '<p>t</p></div><div class="card" id="x-c4"><div class="ch"><span class="no">4</span><h3>Recursos</h3></div><p>u</p></div></div>')
OUTRO = PAR.replace("x-c3", "x-c5").replace("x-c4", "x-c6")


def test_unpair_desfaz_so_o_par_perdido():
    out = b.unpair("<p>a</p>\n" + PAR + "\n" + OUTRO, {"x-c4"})
    assert '<div class="card wide" id="x-c3">' in out and '<div class="card wide" id="x-c4">' in out
    assert out.count('<div class="cards">') == 1 and '<div class="card" id="x-c5">' in out


def test_norm_ignora_acentos_tags_e_entidades():
    assert b._norm("<b>Impugnação</b> &amp; recursos") == "IMPUGNACAORECURSOS"


def test_card_title_le_o_titulo():
    assert b.CARD_TITLE.findall(PAR) == [("x-c3", "Disputa"), ("x-c4", "Recursos")]


def test_keep_whole_marca_so_o_bloco_com_o_texto_perdido():
    h = '<div class="quadro"><div class="qh">A</div><table><tr><td>Dormir em serviço como sentinela</td></tr></table></div>\n<div class="nc"><ul><li>outro</li></ul></div>'
    out = b.keep_whole(h, ["Dormir em serviço como sentinela"])
    assert 'class="quadro inteiro"' in out and 'class="nc"' in out
