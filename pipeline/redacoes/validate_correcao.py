"""Confere a correção de redação escrita pelo corretor contra o pacote da redação.

    python pipeline/redacoes/validate_correcao.py <correcao.json> [...]
    python pipeline/redacoes/validate_correcao.py --todas

O pacote (pipeline/.cache/redacoes/pendentes/<id>.json) é a referência de critérios, linhas e hash. Sai com código 1
se houver erro. Quem grava no banco é web/scripts/simulados-corrigir.ts, que roda este validador antes.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CACHE = ROOT / "pipeline" / ".cache" / "redacoes"

KEYS = {
    "simuladoId", "textHash", "notaZero", "linhasConsideradas", "criterios", "erros", "nota",
    "anotacoes", "pontosFortes", "prioridades", "parecer", "reescritaExemplo",
}


def _is_text(value, minimum: int = 1) -> bool:
    return isinstance(value, str) and len(value.strip()) >= minimum


def _is_number(value) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def cebraspe_score(nc: float, errors: int, lines: int) -> float:
    """Edital PCPE, item 9.8.5: NPD = NC − 6 × NE ÷ TL, nunca negativa."""
    if lines <= 0:
        return 0.0
    return max(0.0, round(nc - 6 * errors / lines, 2))


def _quote_errors(label: str, items, lines: list[str]) -> list[str]:
    """Cada anotação/erro aponta uma linha que existe e cita um trecho que está nela (ou continua na seguinte)."""
    out = []
    for i, item in enumerate(items, 1):
        where = f"{label} {i}"
        if not isinstance(item, dict):
            out.append(f"{where}: deve ser um objeto")
            continue
        number, quote = item.get("linha"), item.get("trecho")
        if not isinstance(number, int) or not 1 <= number <= len(lines):
            out.append(f"{where}: linha {number!r} não existe (o texto considerado tem {len(lines)})")
            continue
        if not _is_text(quote):
            out.append(f"{where}: falta o trecho")
            continue
        window = " ".join(lines[number - 1 : number + 1])
        if quote not in lines[number - 1] and not (quote in window and window.find(quote) < len(lines[number - 1])):
            out.append(f"{where}: o trecho “{quote}” não está na linha {number}")
        if not _is_text(item.get("tipo")):
            out.append(f"{where}: falta o tipo")
    return out


def validate(correction: dict, package: dict) -> list[str]:
    if not isinstance(correction, dict):
        return ["o arquivo deve ser um objeto JSON"]
    errors = [f"campo desconhecido: {k}" for k in correction if k not in KEYS]
    for key in ("simuladoId", "textHash"):
        if correction.get(key) != package.get(key):
            errors.append(f"{key} não confere com o pacote")

    lines = [row["texto"] for row in package["linhas"]]
    considered = lines[: package["maxLinhas"]]
    if correction.get("linhasConsideradas") != len(considered):
        errors.append(f"linhasConsideradas deve ser {len(considered)}")

    zero = correction.get("notaZero")
    score = correction.get("nota")
    if not _is_number(score) or not 0 <= score <= package["notaMaxima"]:
        errors.append(f"nota deve ficar entre 0 e {package['notaMaxima']}")
        score = None

    if zero is not None:
        if not _is_text(zero, 20):
            errors.append("notaZero deve explicar o motivo (ou ficar de fora)")
        if score not in (0, None):
            errors.append("com notaZero a nota é 0")
    else:
        expected = {c["id"]: c["max"] for c in package["criterios"]}
        criteria = correction.get("criterios")
        total = 0.0
        if not isinstance(criteria, list) or sorted(str(c.get("id")) for c in criteria if isinstance(c, dict)) != sorted(expected):
            errors.append(f"criterios deve ter exatamente: {', '.join(expected)}")
        else:
            for c in criteria:
                maximum = expected[c["id"]]
                if c.get("max") != maximum:
                    errors.append(f"critério {c['id']}: max deve ser {maximum}")
                if not _is_number(c.get("nota")) or not 0 <= c["nota"] <= maximum:
                    errors.append(f"critério {c['id']}: nota entre 0 e {maximum}")
                else:
                    total += c["nota"]
                if not _is_text(c.get("justificativa"), 20):
                    errors.append(f"critério {c['id']}: falta a justificativa")
            if package["estilo"] == "CEBRASPE_REDACAO":
                counted = correction.get("erros")
                if not isinstance(counted, list):
                    errors.append("erros é obrigatório no Cebraspe (lista, mesmo vazia)")
                    counted = []
                want = cebraspe_score(total, len(counted), len(considered))
            else:
                want = round(total, 2)
            if score is not None and abs(score - want) > 0.005:
                errors.append(f"nota deve ser {want} (soma dos critérios e fórmula da banca), veio {score}")

    if package["estilo"] != "CEBRASPE_REDACAO" and correction.get("erros"):
        errors.append("erros só existe no Cebraspe; use anotacoes")
    errors += _quote_errors("erro", correction.get("erros") or [], considered)

    notes = correction.get("anotacoes", [])
    if not isinstance(notes, list):
        errors.append("anotacoes deve ser uma lista")
        notes = []
    errors += _quote_errors("anotação", notes, considered)
    errors += [f"anotação {i}: falta o comentário" for i, n in enumerate(notes, 1) if isinstance(n, dict) and not _is_text(n.get("comentario"), 10)]
    if zero is None and len(notes) < 3:
        errors.append("faça ao menos 3 anotações no texto")

    strengths = correction.get("pontosFortes")
    if not isinstance(strengths, list) or not (0 if zero else 1) <= len(strengths) <= 5 or not all(_is_text(s, 10) for s in strengths):
        errors.append("pontosFortes: de 1 a 5 frases")
    priorities = correction.get("prioridades")
    if not isinstance(priorities, list) or len(priorities) != 3 or not all(_is_text(p, 10) for p in priorities):
        errors.append("prioridades: exatamente 3 frases")

    words = len(str(correction.get("parecer") or "").split())
    low, high = (40, 250) if zero else (120, 250)
    if not low <= words <= high:
        errors.append(f"parecer: de {low} a {high} palavras (tem {words})")
    return errors


def main(argv: list[str]) -> int:
    files = sorted((CACHE / "corrigidas").glob("*.json")) if argv == ["--todas"] else [Path(a) for a in argv]
    if not files:
        print("Nenhuma correção para conferir.")
        return 0 if argv == ["--todas"] else 2
    failed = 0
    for file in files:
        package = CACHE / "pendentes" / file.name
        try:
            problems = validate(json.loads(file.read_text(encoding="utf-8")), json.loads(package.read_text(encoding="utf-8")))
        except (OSError, ValueError) as exc:
            problems = [f"não foi possível ler: {exc}"]
        if problems:
            failed += 1
            print(f"{file.name}: {len(problems)} erro(s)")
            for p in problems:
                print(f"  - {p}")
        else:
            print(f"{file.name}: ok")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
