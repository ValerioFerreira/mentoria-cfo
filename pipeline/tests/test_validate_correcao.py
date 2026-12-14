import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "redacoes"))

from validate_correcao import cebraspe_score, validate  # noqa: E402

LINES = [f"Esta é a linha de número {i} do texto, com palavras suficientes." for i in range(1, 23)]
PACKAGE = {
    "simuladoId": "s1",
    "textHash": "h",
    "estilo": "AOCP_DISSERTACAO",
    "criterios": [{"id": "tema", "max": 8}, {"id": "coesao", "max": 8}, {"id": "estrutura", "max": 7}, {"id": "gramatica", "max": 7}],
    "notaMaxima": 30,
    "maxLinhas": 20,
    "linhas": [{"n": i + 1, "texto": t} for i, t in enumerate(LINES)],
}
NOTE = {"linha": 2, "trecho": "linha de número 2", "tipo": "coesão", "comentario": "Retome a ideia anterior."}


def correction(**changes):
    base = {
        "simuladoId": "s1",
        "textHash": "h",
        "linhasConsideradas": 20,
        "criterios": [
            {"id": c["id"], "max": c["max"], "nota": 5, "justificativa": "Justificativa com tamanho suficiente."}
            for c in PACKAGE["criterios"]
        ],
        "nota": 20,
        "anotacoes": [NOTE, NOTE, NOTE],
        "pontosFortes": ["Tese clara na introdução."],
        "prioridades": ["Conectar os parágrafos.", "Revisar a pontuação.", "Concluir com proposta."],
        "parecer": " ".join(["palavra"] * 150),
    }
    base.update(changes)
    return base


def test_valid_correction():
    assert validate(correction(), PACKAGE) == []


def test_sum_and_hash_are_checked():
    problems = validate(correction(nota=25, textHash="outro"), PACKAGE)
    assert any("nota deve ser 20" in p for p in problems)
    assert any("textHash" in p for p in problems)


def test_quote_must_be_on_the_line_and_within_the_limit():
    wrong_line = dict(NOTE, linha=3)
    beyond = dict(NOTE, linha=21, trecho="linha de número 21")
    problems = validate(correction(anotacoes=[wrong_line, beyond, NOTE]), PACKAGE)
    assert any("não está na linha 3" in p for p in problems)
    assert any("linha 21 não existe" in p for p in problems)


def test_quote_may_continue_on_the_next_line():
    crossing = dict(NOTE, trecho="suficientes. Esta é a linha de número 3")
    assert validate(correction(anotacoes=[crossing, NOTE, NOTE]), PACKAGE) == []


def test_zero_needs_reason_and_zero_score():
    zero = correction(notaZero="O texto não trata do tema proposto.", nota=0, criterios=[], anotacoes=[], pontosFortes=[])
    assert validate(zero, PACKAGE) == []
    assert any("a nota é 0" in p for p in validate(dict(zero, nota=3), PACKAGE))


def test_cebraspe_formula():
    assert cebraspe_score(24, 5, 30) == 23.0
    assert cebraspe_score(1, 20, 10) == 0.0
    package = copy.deepcopy(PACKAGE)
    package.update(estilo="CEBRASPE_REDACAO", criterios=[{"id": "apresentacao", "max": 6}, {"id": "tema", "max": 24}], maxLinhas=30)
    criteria = [
        {"id": "apresentacao", "max": 6, "nota": 5, "justificativa": "Justificativa com tamanho suficiente."},
        {"id": "tema", "max": 24, "nota": 19, "justificativa": "Justificativa com tamanho suficiente."},
    ]
    error = {"linha": 1, "trecho": "palavras suficientes", "tipo": "grafia"}
    body = correction(criterios=criteria, linhasConsideradas=22, erros=[error, error], nota=cebraspe_score(24, 2, 22))
    assert validate(body, package) == []
    assert any("nota deve ser" in p for p in validate(dict(body, nota=24), package))
