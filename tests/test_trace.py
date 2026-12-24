from __future__ import annotations

import json
from pathlib import Path

import pytest

from agentic_kvsim import TraceValidationError, load_trace, parse_trace

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "mini_trace.json"


def test_load_example() -> None:
    trace = load_trace(EXAMPLE)
    assert trace.num_sessions == 2
    assert trace.num_turns == 5
    assert trace.sessions[0].session_id == "demo-session-a"
    assert trace.sessions[0].turns[0].prompt_token_ids == (1, 2, 3, 4)
    assert trace.sessions[1].turns[1].tool_call_gap_ms == 1000.0


def test_round_trip_is_stable() -> None:
    trace = load_trace(EXAMPLE)
    assert parse_trace(trace.to_dict()) == trace


def test_duplicate_session_id_is_rejected() -> None:
    payload = json.loads(EXAMPLE.read_text(encoding="utf-8"))
    payload["conversations"][1]["session_id"] = payload["conversations"][0]["session_id"]
    with pytest.raises(TraceValidationError, match="duplicate session id"):
        parse_trace(payload)


def test_arrival_times_must_be_monotonic() -> None:
    payload = json.loads(EXAMPLE.read_text(encoding="utf-8"))
    payload["conversations"][0]["turns"][2]["arrival_time_ms"] = 10.0
    with pytest.raises(TraceValidationError, match="non-decreasing"):
        parse_trace(payload)


def test_turn_index_must_be_contiguous() -> None:
    payload = json.loads(EXAMPLE.read_text(encoding="utf-8"))
    payload["conversations"][0]["turns"][1]["index"] = 7
    with pytest.raises(TraceValidationError, match="index: expected 1"):
        parse_trace(payload)


def test_empty_prompt_tokens_is_rejected() -> None:
    payload = json.loads(EXAMPLE.read_text(encoding="utf-8"))
    payload["conversations"][0]["turns"][0]["prompt_token_ids"] = []
    with pytest.raises(TraceValidationError, match="prompt_token_ids"):
        parse_trace(payload)


def test_unknown_schema_version_is_rejected() -> None:
    payload = json.loads(EXAMPLE.read_text(encoding="utf-8"))
    payload["metadata"]["schema_version"] = "99.0"
    with pytest.raises(TraceValidationError, match="unsupported value"):
        parse_trace(payload)


def test_invalid_json_is_reported(tmp_path: Path) -> None:
    bad = tmp_path / "bad.json"
    bad.write_text("{not json", encoding="utf-8")
    with pytest.raises(TraceValidationError, match="invalid JSON"):
        load_trace(bad)
