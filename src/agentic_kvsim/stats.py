"""Basic trace statistics used to validate data and size experiments."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .trace import Trace


@dataclass(frozen=True, slots=True)
class TraceStats:
    """Aggregate, deterministic statistics for a trace."""

    sessions: int
    turns: int
    prompt_tokens: int
    output_tokens: int
    max_prompt_tokens: int
    mean_prompt_tokens: float
    mean_turns_per_session: float
    max_tool_call_gap_ms: float
    mean_tool_call_gap_ms: float

    def to_dict(self) -> dict[str, Any]:
        return {
            "sessions": self.sessions,
            "turns": self.turns,
            "prompt_tokens": self.prompt_tokens,
            "output_tokens": self.output_tokens,
            "max_prompt_tokens": self.max_prompt_tokens,
            "mean_prompt_tokens": round(self.mean_prompt_tokens, 2),
            "mean_turns_per_session": round(self.mean_turns_per_session, 2),
            "max_tool_call_gap_ms": round(self.max_tool_call_gap_ms, 3),
            "mean_tool_call_gap_ms": round(self.mean_tool_call_gap_ms, 3),
        }


def compute_stats(trace: Trace) -> TraceStats:
    """Compute summary statistics."""

    turns = [turn for session in trace.sessions for turn in session.turns]
    if not turns:
        raise ValueError("trace has no turns")
    prompt_lengths = [len(turn.prompt_token_ids) for turn in turns]
    gaps = [turn.tool_call_gap_ms for turn in turns]
    sessions = trace.num_sessions
    return TraceStats(
        sessions=sessions,
        turns=len(turns),
        prompt_tokens=sum(prompt_lengths),
        output_tokens=sum(len(turn.output_token_ids) for turn in turns),
        max_prompt_tokens=max(prompt_lengths),
        mean_prompt_tokens=sum(prompt_lengths) / len(turns),
        mean_turns_per_session=len(turns) / sessions,
        max_tool_call_gap_ms=max(gaps),
        mean_tool_call_gap_ms=sum(gaps) / len(gaps),
    )
