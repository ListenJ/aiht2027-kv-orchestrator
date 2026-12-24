from __future__ import annotations

from aiht2027_kv_orchestrator import __version__
from aiht2027_kv_orchestrator.cli import main


def test_version_is_set() -> None:
    assert __version__ == "0.2.0"


def test_status_reports_review_hold(capsys) -> None:
    assert main(["status"]) == 0
    out = capsys.readouterr().out
    assert "3.1" in out
    assert "under review" in out
    assert "on hold" in out


def test_no_command_shows_help(capsys) -> None:
    assert main([]) == 0
    assert "usage: kvorch" in capsys.readouterr().out
