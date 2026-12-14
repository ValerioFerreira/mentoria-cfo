"""Validador das notas de dificuldade (content/questoes/dificuldade/<disciplina>/<lote>.json).

    pipeline/.venv/Scripts/python pipeline/questoes/validate_dificuldade.py [arquivo.json | pasta ...]   (sem args: tudo)

ERRO (bloqueia a aplicação):
  - esquema: lote (igual ao caminho do arquivo), autor, data AAAA-MM-DD, itens[] não vazio; suspeitas[] opcional;
  - cada item: id, contentHash (do pacote), nivel inteiro 1, 2 ou 3 e motivo de 1 a 15 palavras;
  - o mesmo id duas vezes no arquivo, ou em dois arquivos com o mesmo contentHash;
  - com o pacote do lote em pipeline/.cache/questoes-dificuldade: id fora do pacote ou contentHash diferente.
AVISO: questão do pacote sem nota; mesmo id em dois arquivos com contentHash diferente (reclassificação: vale o último);
motivo repetido em 3 ou mais questões do arquivo; campo desconhecido.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "content" / "questoes" / "dificuldade"
PACKAGES = ROOT / "pipeline" / ".cache" / "questoes-dificuldade"

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

HASH = re.compile(r"^(calc:)?[0-9a-f]{64}$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
MAX_WORDS = 15
TOP_KEYS = {"lote", "autor", "data", "itens", "suspeitas"}
ITEM_KEYS = {"id", "contentHash", "nivel", "motivo"}


def load_package(lote: str, packages: Path) -> dict[str, str] | None:
    """{id: contentHash} do pacote do lote, se ele ainda estiver no cache."""
    p = packages / f"{lote.replace('/', '__')}.json"
    if not p.exists():
        return None
    return {q["id"]: q["contentHash"] for q in json.loads(p.read_text(encoding="utf-8"))["questoes"]}


def validate_file(path: Path, seen: dict[str, tuple[str, str]], packages: Path = PACKAGES) -> tuple[list[str], list[str], Counter]:
    """Devolve (erros, avisos, contagem por nível). `seen` acumula {id: (contentHash, arquivo)} entre os arquivos."""
    name = f"{path.parent.name}/{path.name}"
    errors: list[str] = []
    warnings: list[str] = []
    levels: Counter = Counter()
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as e:
        return [f"{name}: não deu para ler o JSON ({e})"], warnings, levels
    if not isinstance(doc, dict):
        return [f"{name}: o arquivo deve ser um objeto JSON"], warnings, levels

    lote = f"{path.parent.name}/{path.stem}"
    if doc.get("lote") != lote:
        errors.append(f"{name}: lote deve ser \"{lote}\"")
    if not isinstance(doc.get("autor"), str) or not doc["autor"].strip():
        errors.append(f"{name}: autor ausente")
    if not isinstance(doc.get("data"), str) or not DATE.match(doc["data"]):
        errors.append(f"{name}: data deve ser AAAA-MM-DD")
    for k in sorted(set(doc) - TOP_KEYS):
        warnings.append(f"{name}: campo desconhecido \"{k}\"")
    for s in doc.get("suspeitas") or []:
        if not isinstance(s, dict) or not s.get("id") or not s.get("motivo"):
            errors.append(f"{name}: suspeita sem id ou sem motivo")

    items = doc.get("itens")
    if not isinstance(items, list) or not items:
        errors.append(f"{name}: itens deve ser uma lista não vazia")
        return errors, warnings, levels

    package = load_package(lote, packages)
    here: set[str] = set()
    reasons: Counter = Counter()
    for i, it in enumerate(items):
        if not isinstance(it, dict) or not isinstance(it.get("id"), str) or not it["id"]:
            errors.append(f"{name}: item {i + 1} sem id")
            continue
        qid = it["id"]
        where = f"{name} {qid}"
        for k in sorted(set(it) - ITEM_KEYS):
            warnings.append(f"{where}: campo desconhecido \"{k}\"")

        key = it.get("contentHash")
        if not isinstance(key, str) or not HASH.match(key):
            errors.append(f"{where}: contentHash ausente ou inválido (copie do pacote)")
            key = ""
        level = it.get("nivel")
        if type(level) is not int or level not in (1, 2, 3):
            errors.append(f"{where}: nivel deve ser 1, 2 ou 3")
        else:
            levels[level] += 1
        reason = it.get("motivo")
        if not isinstance(reason, str) or not reason.strip():
            errors.append(f"{where}: motivo ausente")
        else:
            n = len(reason.split())
            if n > MAX_WORDS:
                errors.append(f"{where}: motivo com {n} palavras (máximo {MAX_WORDS})")
            reasons[reason.strip().lower()] += 1

        if qid in here:
            errors.append(f"{where}: id repetido no arquivo")
        elif qid in seen:
            other_key, other = seen[qid]
            if other_key == key:
                errors.append(f"{where}: já classificada em {other}")
            else:
                warnings.append(f"{where}: também em {other} com outro contentHash (vale o último)")
        here.add(qid)
        seen[qid] = (key, name)

        if package is not None:
            if qid not in package:
                errors.append(f"{where}: não está no pacote do lote")
            elif key and package[qid] != key:
                errors.append(f"{where}: contentHash diferente do pacote")

    if package is not None:
        missing = [q for q in package if q not in here]
        if missing:
            warnings.append(f"{name}: {len(missing)} questão(ões) do pacote sem nota ({', '.join(missing[:5])}…)")
    for reason, n in reasons.items():
        if n >= 3:
            warnings.append(f"{name}: motivo repetido em {n} questões: \"{reason}\"")
    return errors, warnings, levels


def targets_of(paths: list[str]) -> list[Path]:
    out: list[Path] = []
    for p in [Path(x) for x in paths] or [BASE]:
        p = p if p.is_absolute() else (Path.cwd() / p)
        if p.is_dir():
            out += sorted(x for x in p.rglob("*.json") if not x.name.startswith("_"))
        else:
            out.append(p)
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="*")
    ap.add_argument("-q", "--quieto", action="store_true", help="não lista os avisos")
    a = ap.parse_args(argv)
    seen: dict[str, tuple[str, str]] = {}
    total: Counter = Counter()
    n_err = n_warn = 0
    targets = targets_of(a.paths)
    for t in targets:
        errors, warnings, levels = validate_file(t, seen)
        total += levels
        n_err += len(errors)
        n_warn += len(warnings)
        for x in errors:
            print("ERRO ", x)
        if not a.quieto:
            for x in warnings:
                print("AVISO", x)
    print(
        f"{len(targets)} arquivo(s), {sum(total.values())} nota(s) (1: {total[1]} · 2: {total[2]} · 3: {total[3]}): "
        f"{n_err} erro(s), {n_warn} aviso(s)"
    )
    return 1 if n_err else 0


if __name__ == "__main__":
    sys.exit(main())
