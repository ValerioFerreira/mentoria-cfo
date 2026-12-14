import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from questoes.validate_dificuldade import validate_file  # noqa: E402

H1, H2 = "a" * 64, "calc:" + "b" * 64


def item(qid="tec_1", key=H1, nivel=2, motivo="Exige aplicar a regra a um caso."):
    return {"id": qid, "contentHash": key, "nivel": nivel, "motivo": motivo}


def write(tmp_path: Path, items, name="disc/lote-001", **extra) -> Path:
    disc, lote = name.split("/")
    path = tmp_path / disc / f"{lote}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    doc = {"lote": name, "autor": "teste", "data": "2026-12-08", "itens": items, **extra}
    path.write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
    return path


def run(path: Path, tmp_path: Path, seen=None):
    return validate_file(path, {} if seen is None else seen, packages=tmp_path / "pacotes")


def test_arquivo_valido_com_hash_calculado(tmp_path):
    path = write(tmp_path, [item(), item("mentoria_x", H2, 1)], suspeitas=[{"id": "tec_1", "motivo": "duas respostas"}])
    errors, warnings, levels = run(path, tmp_path)
    assert errors == [] and warnings == []
    assert levels == {2: 1, 1: 1}


def test_nivel_hash_e_motivo_invalidos(tmp_path):
    bad = [
        item("tec_1", nivel=4),
        item("tec_2", nivel="2"),
        item("tec_3", nivel=True),
        item("tec_4", key=""),
        item("tec_5", motivo=" "),
        item("tec_6", motivo=" ".join(["palavra"] * 16)),
    ]
    errors, _, _ = run(write(tmp_path, bad), tmp_path)
    assert sum("nivel deve ser" in e for e in errors) == 3
    assert any("tec_4" in e and "contentHash" in e for e in errors)
    assert any("motivo ausente" in e for e in errors)
    assert any("16 palavras" in e for e in errors)


def test_ids_unicos_no_arquivo_e_entre_arquivos(tmp_path):
    seen: dict = {}
    errors, _, _ = run(write(tmp_path, [item(), item()]), tmp_path, seen)
    assert any("repetido" in e for e in errors)
    errors, _, _ = run(write(tmp_path, [item()], name="disc/lote-002"), tmp_path, seen)
    assert any("já classificada" in e for e in errors)
    errors, warnings, _ = run(write(tmp_path, [item(key="c" * 64)], name="disc/lote-003"), tmp_path, seen)
    assert errors == []
    assert any("outro contentHash" in w for w in warnings)


def test_lote_e_itens_obrigatorios(tmp_path):
    path = write(tmp_path, [])
    errors, _, _ = run(path, tmp_path)
    assert any("itens" in e for e in errors)
    doc = {"lote": "outro/nome", "data": "08/12/2026", "itens": [item()]}
    path.write_text(json.dumps(doc), encoding="utf-8")
    errors, _, _ = run(path, tmp_path)
    assert any("lote deve ser" in e for e in errors)
    assert any("autor" in e for e in errors)
    assert any("AAAA-MM-DD" in e for e in errors)
    path.write_text("{", encoding="utf-8")
    errors, _, _ = run(path, tmp_path)
    assert any("JSON" in e for e in errors)


def test_confere_com_o_pacote(tmp_path):
    packages = tmp_path / "pacotes"
    packages.mkdir()
    pkg = {"questoes": [{"id": "tec_1", "contentHash": H1}, {"id": "tec_2", "contentHash": H1}]}
    (packages / "disc__lote-001.json").write_text(json.dumps(pkg), encoding="utf-8")
    errors, warnings, _ = run(write(tmp_path, [item(key="d" * 64), item("tec_9")]), tmp_path)
    assert any("diferente do pacote" in e for e in errors)
    assert any("tec_9" in e and "não está no pacote" in e for e in errors)
    assert any("sem nota" in w and "tec_2" in w for w in warnings)
