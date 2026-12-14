"""Banco de temas de redação (pipeline/redacoes/validate_temas.py)."""
import copy
import json
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "redacoes"))
from validate_temas import PASTA_PADRAO, contar_palavras, main, validar  # noqa: E402

COMANDOS = {
    "AOCP_DISSERTACAO": "Redija uma dissertação, com no mínimo 15 e no máximo 20 linhas, sobre o tema: “Tema de teste”.",
    "CEBRASPE_REDACAO": "Redija um texto dissertativo, com até 30 linhas, acerca do tema: “Tema de teste”.",
}


def tema(estilo="AOCP_DISSERTACAO", ident="aocp-tema-de-teste"):
    return {
        "id": ident,
        "titulo": "Tema de teste",
        "eixo": "Cidadania",
        "textosMotivadores": [{"texto": "Todo bairro tem uma história.", "fonte": "Texto autoral MentorIA"}],
        "comando": COMANDOS[estilo],
        "status": "DRAFT",
    }


def gravar(pasta, temas, estilo="AOCP_DISSERTACAO", nome="temas.json"):
    caminho = pasta / nome
    caminho.write_text(json.dumps({"estilo": estilo, "temas": temas}, ensure_ascii=False), encoding="utf-8")
    return caminho


def erros_de(tmp_path, alterar, estilo="AOCP_DISSERTACAO", ident="aocp-tema-de-teste"):
    t = tema(estilo, ident)
    alterar(t)
    return validar([gravar(tmp_path, [t], estilo)])[0]


@pytest.mark.parametrize(
    "estilo,ident",
    [("AOCP_DISSERTACAO", "aocp-tema-de-teste"), ("CEBRASPE_REDACAO", "cebraspe-tema-de-teste")],
)
def test_tema_valido(tmp_path, estilo, ident):
    erros, avisos, total = validar([gravar(tmp_path, [tema(estilo, ident)], estilo)])
    assert (erros, avisos, total) == ([], [], 1)


@pytest.mark.parametrize(
    "alterar,trecho",
    [
        (lambda t: t.update(id="cebraspe-outro"), "deve começar com 'aocp-'"),
        (lambda t: t.update(id="aocp-Água"), "minúsculas"),
        (lambda t: t.update(titulo=" "), "'titulo' ausente"),
        (lambda t: t.update(eixo="Economia"), "eixo desconhecido"),
        (lambda t: t.update(status="PUBLICADO"), "status deve ser"),
        (lambda t: t.update(textosMotivadores=[]), "de 1 a 3 textos"),
        (lambda t: t.update(textosMotivadores=t["textosMotivadores"] * 4), "de 1 a 3 textos"),
        (lambda t: t["textosMotivadores"][0].update(texto="palavra " * 121), "121 palavras"),
        (lambda t: t["textosMotivadores"][0].update(fonte=""), "'fonte' ausente"),
        (lambda t: t["textosMotivadores"][0].update(fonte="IBGE"), "referência com o ano"),
        (lambda t: t["textosMotivadores"][0].update(texto="TODO escrever"), "por preencher"),
        (lambda t: t["textosMotivadores"][0].update(texto="Dado [inserir] aqui."), "por preencher"),
        (lambda t: t.update(comando="Redija até 30 linhas sobre “Tema de teste”."), "de 15 a 20 linhas"),
        (lambda t: t.update(comando=t["comando"] + " Escreva como candidato da PMPE."), "menciona banca"),
        (lambda t: t.update(extra=1), "desconhecido(s): extra"),
    ],
)
def test_erros(tmp_path, alterar, trecho):
    erros = erros_de(tmp_path, alterar)
    assert any(trecho in e for e in erros), erros


def test_comando_cebraspe_exige_30_linhas(tmp_path):
    erros = erros_de(
        tmp_path,
        lambda t: t.update(comando=COMANDOS["AOCP_DISSERTACAO"]),
        "CEBRASPE_REDACAO",
        "cebraspe-tema-de-teste",
    )
    assert any("até 30 linhas" in e for e in erros)


def test_texto_com_120_palavras_passa(tmp_path):
    assert erros_de(tmp_path, lambda t: t["textosMotivadores"][0].update(texto="palavra " * 120)) == []


def test_pontuacao_solta_nao_conta_como_palavra():
    assert contar_palavras("Um — dois – três .") == 3


def test_dado_em_texto_autoral_gera_aviso(tmp_path):
    t = tema()
    t["textosMotivadores"][0]["texto"] = "Foram 40% dos casos."
    erros, avisos, _ = validar([gravar(tmp_path, [t])])
    assert erros == []
    assert any("dado numérico" in a for a in avisos)


def test_id_repetido_entre_arquivos(tmp_path):
    gravar(tmp_path, [tema()], nome="a.json")
    gravar(tmp_path, [copy.deepcopy(tema())], nome="b.json")
    erros = validar([tmp_path])[0]
    assert any("id repetido" in e for e in erros)


def test_codigo_de_saida(tmp_path, capsys):
    assert main([str(gravar(tmp_path, [tema()]))]) == 0
    ruim = tema()
    ruim["status"] = "?"
    assert main([str(gravar(tmp_path, [ruim], nome="ruim.json"))]) == 1
    capsys.readouterr()


def test_banco_versionado_sem_erros():
    erros, avisos, total = validar([PASTA_PADRAO])
    assert erros == []
    assert avisos == []
    assert total >= 25
