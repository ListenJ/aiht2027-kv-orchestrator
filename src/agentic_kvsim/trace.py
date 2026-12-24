"""Trace v0.1: load, validate and serialize agentic workload traces.

The schema is intentionally small and dependency-free. It is the bootstrap
format for Track 3.2; adapters to SGLang's ``agentic-trace`` loader will be
added in the replay milestone.
"""

from __future__ import annotations

import json
import math
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any, cast

SCHEMA_VERSION = "0.1"
SUPPORTED_SCHEMA_VERSIONS = frozenset({"0.1"})


class TraceValidationError(ValueError):
    """Raised when a trace payload violates the v0.1 schema."""

    def __init__(self, issues: Sequence[str]) -> None:
        self.issues = tuple(issues)
        message = "invalid trace:"
        if self.issues:
            message += "\n" + "\n".join(f"  - {issue}" for issue in self.issues)
        super().__init__(message)


@dataclass(frozen=True, slots=True)
class Turn:
    """One request in a conversation, including its replay timing and token ids."""

    index: int
    arrival_time_ms: float
    prompt_token_ids: tuple[int, ...]
    output_token_ids: tuple[int, ...] = ()
    tool_call_gap_ms: float = 0.0
    request_id: str | None = None
    messages: tuple[Mapping[str, Any], ...] | None = None


@dataclass(frozen=True, slots=True)
class Session:
    """A multi-turn agent session."""

    session_id: str
    turns: tuple[Turn, ...]


@dataclass(frozen=True, slots=True)
class Trace:
    """A validated trace: metadata plus sessions of ordered turns."""

    metadata: Mapping[str, Any]
    sessions: tuple[Session, ...]

    @property
    def num_sessions(self) -> int:
        return len(self.sessions)

    @property
    def num_turns(self) -> int:
        return sum(len(session.turns) for session in self.sessions)

    def iter_turns(self) -> list[tuple[str, Turn]]:
        """Return ``(session_id, turn)`` pairs in trace order."""

        return [(session.session_id, turn) for session in self.sessions for turn in session.turns]

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serializable representation of this trace."""

        conversations: list[dict[str, Any]] = []
        for session in self.sessions:
            turns: list[dict[str, Any]] = []
            for turn in session.turns:
                item: dict[str, Any] = {
                    "index": turn.index,
                    "arrival_time_ms": turn.arrival_time_ms,
                    "tool_call_gap_ms": turn.tool_call_gap_ms,
                    "prompt_token_ids": list(turn.prompt_token_ids),
                    "output_token_ids": list(turn.output_token_ids),
                }
                if turn.request_id is not None:
                    item["request_id"] = turn.request_id
                if turn.messages is not None:
                    item["messages"] = [dict(message) for message in turn.messages]
                turns.append(item)
            conversations.append({"session_id": session.session_id, "turns": turns})
        return {"metadata": dict(self.metadata), "conversations": conversations}


def _is_number(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _is_token_list(value: object) -> bool:
    return (
        isinstance(value, list)
        and len(value) > 0
        and all(
            isinstance(token, int) and not isinstance(token, bool) and token >= 0 for token in value
        )
    )


def _validate_metadata(metadata: object, issues: list[str]) -> None:
    if not isinstance(metadata, dict):
        issues.append("metadata: must be an object")
        return
    version = metadata.get("schema_version")
    if version not in SUPPORTED_SCHEMA_VERSIONS:
        issues.append(
            f"metadata.schema_version: unsupported value {version!r}; "
            f"expected one of {sorted(SUPPORTED_SCHEMA_VERSIONS)}"
        )


def validate_trace_payload(payload: object) -> list[str]:
    """Return human-readable validation issues; an empty list means valid."""

    issues: list[str] = []
    if not isinstance(payload, dict):
        return ["root: must be an object"]

    _validate_metadata(payload.get("metadata"), issues)

    conversations = payload.get("conversations")
    if not isinstance(conversations, list) or not conversations:
        issues.append("conversations: must be a non-empty list")
        return issues

    session_ids: set[str] = set()
    for session_position, conversation in enumerate(conversations):
        where = f"conversations[{session_position}]"
        if not isinstance(conversation, dict):
            issues.append(f"{where}: must be an object")
            continue
        session_id = conversation.get("session_id")
        if not isinstance(session_id, str) or not session_id.strip():
            issues.append(f"{where}.session_id: must be a non-empty string")
        elif session_id in session_ids:
            issues.append(f"{where}.session_id: duplicate session id {session_id!r}")
        else:
            session_ids.add(session_id)

        turns = conversation.get("turns")
        if not isinstance(turns, list) or not turns:
            issues.append(f"{where}.turns: must be a non-empty list")
            continue

        previous_arrival: float | None = None
        for turn_position, turn in enumerate(turns):
            turn_where = f"{where}.turns[{turn_position}]"
            if not isinstance(turn, dict):
                issues.append(f"{turn_where}: must be an object")
                continue

            if turn.get("index") != turn_position:
                issues.append(
                    f"{turn_where}.index: expected {turn_position}, got {turn.get('index')!r}"
                )

            arrival = turn.get("arrival_time_ms")
            if not _is_number(arrival):
                issues.append(f"{turn_where}.arrival_time_ms: must be a finite number >= 0")
            else:
                arrival_value = float(cast(int | float, arrival))
                if not math.isfinite(arrival_value) or arrival_value < 0:
                    issues.append(f"{turn_where}.arrival_time_ms: must be a finite number >= 0")
                elif previous_arrival is not None and arrival_value < previous_arrival:
                    issues.append(
                        f"{turn_where}.arrival_time_ms: must be non-decreasing within a session"
                    )
                previous_arrival = arrival_value

            gap = turn.get("tool_call_gap_ms", 0.0)
            if not _is_number(gap):
                issues.append(f"{turn_where}.tool_call_gap_ms: must be a finite number >= 0")
            else:
                gap_value = float(cast(int | float, gap))
                if not math.isfinite(gap_value) or gap_value < 0:
                    issues.append(f"{turn_where}.tool_call_gap_ms: must be a finite number >= 0")

            if not _is_token_list(turn.get("prompt_token_ids")):
                issues.append(
                    f"{turn_where}.prompt_token_ids: must be a non-empty list of non-negative ints"
                )
            if "output_token_ids" in turn and not isinstance(turn["output_token_ids"], list):
                issues.append(f"{turn_where}.output_token_ids: must be a list")
            elif isinstance(turn.get("output_token_ids"), list) and any(
                not isinstance(token, int) or isinstance(token, bool) or token < 0
                for token in turn["output_token_ids"]
            ):
                issues.append(f"{turn_where}.output_token_ids: entries must be non-negative ints")

            request_id = turn.get("request_id")
            if request_id is not None and (
                not isinstance(request_id, str) or not request_id.strip()
            ):
                issues.append(f"{turn_where}.request_id: must be a non-empty string when present")

            messages = turn.get("messages")
            if messages is not None and (
                not isinstance(messages, list)
                or any(not isinstance(message, dict) for message in messages)
            ):
                issues.append(f"{turn_where}.messages: must be a list of objects when present")

    return issues


def _as_token_tuple(value: object, where: str) -> tuple[int, ...]:
    if not _is_token_list(value):
        raise TraceValidationError([f"{where}: expected a non-empty list of token ids"])
    assert isinstance(value, list)
    return tuple(int(token) for token in value)


def _optional_token_tuple(value: object, where: str) -> tuple[int, ...]:
    if value is None:
        return ()
    if not isinstance(value, list) or any(
        not isinstance(token, int) or isinstance(token, bool) or token < 0 for token in value
    ):
        raise TraceValidationError([f"{where}: expected a list of non-negative token ids"])
    return tuple(int(token) for token in value)


def parse_trace(payload: object) -> Trace:
    """Validate and convert a decoded JSON payload into a :class:`Trace`."""

    issues = validate_trace_payload(payload)
    if issues:
        raise TraceValidationError(issues)
    assert isinstance(payload, dict)
    conversations = payload["conversations"]
    assert isinstance(conversations, list)

    sessions: list[Session] = []
    for session_position, conversation in enumerate(conversations):
        assert isinstance(conversation, dict)
        raw_turns = conversation["turns"]
        assert isinstance(raw_turns, list)
        turns: list[Turn] = []
        for turn_position, raw in enumerate(raw_turns):
            assert isinstance(raw, dict)
            where = f"conversations[{session_position}].turns[{turn_position}]"
            raw_messages = raw.get("messages")
            messages = (
                tuple(dict(message) for message in raw_messages)
                if isinstance(raw_messages, list)
                else None
            )
            turns.append(
                Turn(
                    index=int(raw["index"]),
                    arrival_time_ms=float(raw["arrival_time_ms"]),
                    prompt_token_ids=_as_token_tuple(
                        raw.get("prompt_token_ids"), f"{where}.prompt_token_ids"
                    ),
                    output_token_ids=_optional_token_tuple(
                        raw.get("output_token_ids"), f"{where}.output_token_ids"
                    ),
                    tool_call_gap_ms=float(raw.get("tool_call_gap_ms", 0.0)),
                    request_id=raw.get("request_id")
                    if isinstance(raw.get("request_id"), str)
                    else None,
                    messages=messages,
                )
            )
        session_id = conversation["session_id"]
        assert isinstance(session_id, str)
        sessions.append(Session(session_id=session_id, turns=tuple(turns)))

    metadata = payload.get("metadata")
    assert isinstance(metadata, dict)
    return Trace(metadata=dict(metadata), sessions=tuple(sessions))


def load_trace(path: str | Path) -> Trace:
    """Load a trace JSON file from disk."""

    trace_path = Path(path)
    text = trace_path.read_text(encoding="utf-8")
    try:
        payload = json.loads(text)
    except json.JSONDecodeError as exc:
        raise TraceValidationError([f"invalid JSON: {exc}"]) from exc
    return parse_trace(payload)
