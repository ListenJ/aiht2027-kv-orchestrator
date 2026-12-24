from __future__ import annotations

import json
from pathlib import Path

from agentic_kvsim.cli import main

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "mini_trace.json"


def test_validate_ok(capsys) -> None:
    assert main(["validate", str(EXAMPLE)]) == 0
    output = capsys.readouterr().out
    assert "OK" in output
    assert "2 sessions, 5 turns" in output


def test_stats_command(capsys) -> None:
    assert main(["stats", str(EXAMPLE)]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["turns"] == 5
    assert payload["sessions"] == 2


def test_validate_missing_file(capsys) -> None:
    assert main(["validate", "does-not-exist.json"]) == 1
    assert "error:" in capsys.readouterr().err


def test_validate_bad_file(tmp_path: Path, capsys) -> None:
    bad = tmp_path / "bad.json"
    bad.write_text('{"metadata": {"schema_version": "0.1"}, "conversations": []}', encoding="utf-8")
    assert main(["validate", str(bad)]) == 1
    assert "non-empty list" in capsys.readouterr().err
