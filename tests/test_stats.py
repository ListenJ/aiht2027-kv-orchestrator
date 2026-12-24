from __future__ import annotations

from pathlib import Path

from agentic_kvsim import compute_stats, load_trace

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "mini_trace.json"


def test_stats_are_deterministic() -> None:
    stats = compute_stats(load_trace(EXAMPLE))
    assert stats.to_dict() == {
        "sessions": 2,
        "turns": 5,
        "prompt_tokens": 4 + 6 + 8 + 3 + 5,
        "output_tokens": 1 + 2 + 1 + 1 + 3,
        "max_prompt_tokens": 8,
        "mean_prompt_tokens": 5.2,
        "mean_turns_per_session": 2.5,
        "max_tool_call_gap_ms": 1000.0,
        "mean_tool_call_gap_ms": 440.0,
    }
