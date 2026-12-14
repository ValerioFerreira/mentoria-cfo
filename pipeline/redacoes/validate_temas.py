"""Valida o banco de temas de redação (content/redacao/temas).

Uso:
    python pipeline/redacoes/validate_temas.py [arquivo|pasta ...]

Sem argumentos, confere a pasta content/redacao/temas. Ids duplicados são
procurados entre todos os arquivos conferidos. Sai com código 1 se houver erro;
avisos não reprovam. Regras de escrita: pipeline/briefs/redacao-temas.md.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PASTA_PADRAO = ROOT / "content" / "redacao" / "temas"

MAX_PALAVRAS_TEXTO = 120
MAX_TEXTOS = 3
STATUS = ("DRAFT", "APPROVED", "RETIRED")
FONTE_AUTORAL = "Texto autoral MentorIA"
EIXOS = (
    "Segurança pública",
    "Defesa civil e desastres",
    "Meio ambiente",
    "Saúde",
    "Cidadania",
    "Tecnologia",
    "Educação",
    "Mobilidade",
    "Violência contra a mulher",
    "Juventude",
)

ESTILOS = {
    "AOCP_DISSERTACAO": {
        "prefixo": "aocp-",
        # "de 15 a 20 linhas", "entre 15 e 20 linhas", "no mínimo 15 e no máximo 20 linhas"
        "linhas": re.compile(
            r"\b(?:de 15 a 20|entre 15 e 20|no mínimo 15 e no máximo 20) linhas\b", re.I
        ),
        "linhas_texto": "de 15 a 20 linhas",
    },
    "CEBRASPE_REDACAO": {
        "prefixo": "cebraspe-",
        "linhas": re.compile(r"\b(?:até|no máximo) 30 linhas\b", re.I),
        "linhas_texto": "até 30 linhas",
    },
}

SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)+$")
# "TODO" só em maiúsculas: "todo" é palavra comum em português.
PLACEHOLDER = re.compile(
    r"\bTODO\b|\bTBD\b|\bXX+\b|\bTÍTULO\b|(?i:lorem ipsum|\ba definir\b|\bpreencher\b)"
    r"|\[[^\]]*\]|\{[^}]*\}|<[^>]*>|\.\.\.|…|\?\?\?"
)
ANO = re.compile(r"\b(?:19|20)\d{2}\b")
BANCA_OU_CARREIRA = re.compile(
    r"\b(?:AOCP|Cebraspe|Cespe|CBMPE|PMPE|PCPE|concurso público para|candidato ao cargo)\b", re.I
)
DADO_NUMERICO = re.compile(r"\d+(?:[.,]\d+)?\s*%|\b\d+(?:[.,]\d+)?\s+(?:mil|milhão|milhões|bilhão|bilhões)\b|\b\d{1,3}(?:\.\d{3})+\b", re.I)


def contar_palavras(texto: str) -> int:
    return sum(1 for pedaco in texto.split() if re.search(r"\w", pedaco))


def _texto_obrigatorio(obj: dict, campo: str, onde: str, erros: list[str]) -> str:
    valor = obj.get(campo)
    if not isinstance(valor, str) or not valor.strip():
        erros.append(f"{onde}: campo '{campo}' ausente ou vazio")
        return ""
    achado = PLACEHOLDER.search(valor)
    if achado:
        erros.append(f"{onde}: '{campo}' tem trecho por preencher ({achado.group(0)!r})")
    return valor.strip()


def _chaves_extras(obj: dict, permitidas: set[str], onde: str, erros: list[str]) -> None:
    extras = sorted(set(obj) - permitidas)
    if extras:
        erros.append(f"{onde}: campo(s) desconhecido(s): {', '.join(extras)}")


def validar_tema(tema: object, estilo: str, onde: str) -> tuple[list[str], list[str]]:
    erros: list[str] = []
    avisos: list[str] = []
    if not isinstance(tema, dict):
        return [f"{onde}: tema não é um objeto"], avisos
    regra = ESTILOS[estilo]
    _chaves_extras(tema, {"id", "titulo", "eixo", "textosMotivadores", "comando", "status"}, onde, erros)

    ident = _texto_obrigatorio(tema, "id", onde, erros)
    if ident:
        onde = ident
        if not ident.startswith(regra["prefixo"]):
            erros.append(f"{onde}: id deve começar com '{regra['prefixo']}'")
        if not SLUG.match(ident):
            erros.append(f"{onde}: id deve ter só minúsculas sem acento, números e hífens")

    titulo = _texto_obrigatorio(tema, "titulo", onde, erros)
    eixo = _texto_obrigatorio(tema, "eixo", onde, erros)
    if eixo and eixo not in EIXOS:
        erros.append(f"{onde}: eixo desconhecido ({eixo!r}); use um de: {', '.join(EIXOS)}")

    comando = _texto_obrigatorio(tema, "comando", onde, erros)
    if comando:
        if not regra["linhas"].search(comando):
            erros.append(f"{onde}: o comando deve pedir {regra['linhas_texto']}")
        if titulo and titulo.casefold() not in comando.casefold():
            avisos.append(f"{onde}: o comando não repete o título do tema")

    if tema.get("status") not in STATUS:
        erros.append(f"{onde}: status deve ser um de {', '.join(STATUS)}")

    textos = tema.get("textosMotivadores")
    if not isinstance(textos, list) or not 1 <= len(textos) <= MAX_TEXTOS:
        erros.append(f"{onde}: são necessários de 1 a {MAX_TEXTOS} textos motivadores")
        textos = textos if isinstance(textos, list) else []

    publicos = [titulo, comando]
    for n, item in enumerate(textos, 1):
        onde_texto = f"{onde} texto {n}"
        if not isinstance(item, dict):
            erros.append(f"{onde_texto}: não é um objeto")
            continue
        _chaves_extras(item, {"texto", "fonte"}, onde_texto, erros)
        texto = _texto_obrigatorio(item, "texto", onde_texto, erros)
        fonte = _texto_obrigatorio(item, "fonte", onde_texto, erros)
        publicos.append(texto)
        palavras = contar_palavras(texto)
        if palavras > MAX_PALAVRAS_TEXTO:
            erros.append(f"{onde_texto}: {palavras} palavras (máximo {MAX_PALAVRAS_TEXTO})")
        if fonte and fonte != FONTE_AUTORAL and not ANO.search(fonte):
            erros.append(f"{onde_texto}: fonte deve ser '{FONTE_AUTORAL}' ou uma referência com o ano")
        if fonte == FONTE_AUTORAL and DADO_NUMERICO.search(texto):
            avisos.append(f"{onde_texto}: texto autoral com dado numérico; cite a fonte oficial")

    achado = BANCA_OU_CARREIRA.search(" ".join(publicos))
    if achado:
        erros.append(f"{onde}: menciona banca, órgão de concurso ou cargo ({achado.group(0)!r})")
    return erros, avisos


def validar_arquivo(caminho: Path, ids_vistos: dict[str, str]) -> tuple[list[str], list[str], int]:
    try:
        dados = json.loads(caminho.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        return [f"{caminho.name}: não foi possível ler o JSON ({exc})"], [], 0
    if not isinstance(dados, dict):
        return [f"{caminho.name}: a raiz deve ser um objeto"], [], 0

    erros: list[str] = []
    avisos: list[str] = []
    _chaves_extras(dados, {"estilo", "temas"}, caminho.name, erros)
    estilo = dados.get("estilo")
    if estilo not in ESTILOS:
        return erros + [f"{caminho.name}: estilo deve ser um de {', '.join(ESTILOS)}"], avisos, 0
    temas = dados.get("temas")
    if not isinstance(temas, list) or not temas:
        return erros + [f"{caminho.name}: 'temas' deve ser uma lista com pelo menos um tema"], avisos, 0

    for n, tema in enumerate(temas, 1):
        e, a = validar_tema(tema, estilo, f"{caminho.name} tema {n}")
        erros += e
        avisos += a
        ident = tema.get("id") if isinstance(tema, dict) else None
        if isinstance(ident, str) and ident:
            if ident in ids_vistos:
                erros.append(f"{ident}: id repetido (já usado em {ids_vistos[ident]})")
            else:
                ids_vistos[ident] = caminho.name
    return erros, avisos, len(temas)


def listar_arquivos(alvos: list[Path]) -> list[Path]:
    arquivos: list[Path] = []
    for alvo in alvos:
        arquivos += sorted(alvo.glob("*.json")) if alvo.is_dir() else [alvo]
    return arquivos


def validar(alvos: list[Path]) -> tuple[list[str], list[str], int]:
    arquivos = listar_arquivos(alvos)
    if not arquivos:
        return ["nenhum arquivo .json para conferir"], [], 0
    ids: dict[str, str] = {}
    erros: list[str] = []
    avisos: list[str] = []
    total = 0
    for arquivo in arquivos:
        e, a, n = validar_arquivo(arquivo, ids)
        erros += e
        avisos += a
        total += n
    return erros, avisos, total


def main(argv: list[str] | None = None) -> int:
    for fluxo in (sys.stdout, sys.stderr):
        if hasattr(fluxo, "reconfigure"):
            fluxo.reconfigure(encoding="utf-8")
    args = sys.argv[1:] if argv is None else argv
    erros, avisos, total = validar([Path(a) for a in args] or [PASTA_PADRAO])
    for aviso in avisos:
        print(f"AVISO  {aviso}")
    for erro in erros:
        print(f"ERRO   {erro}")
    print(f"{total} tema(s) conferido(s): {len(erros)} erro(s), {len(avisos)} aviso(s)")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
