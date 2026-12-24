"""Command-line interface for Agentic KV-Sim."""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from ._version import __version__
from .stats import compute_stats
from .trace import TraceValidationError, load_trace


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="kvsim",
        description="Trace validation and statistics for AIHT 2027 Track 3.2.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    subparsers = parser.add_subparsers(dest="command", required=True)

    validate = subparsers.add_parser("validate", help="validate a trace JSON file")
    validate.add_argument("path", type=Path)

    stats = subparsers.add_parser("stats", help="print aggregate trace statistics as JSON")
    stats.add_argument("path", type=Path)
    return parser


def _load_or_report(path: Path) -> bool:
    try:
        trace = load_trace(path)
    except (OSError, TraceValidationError) as exc:
        print(f"error: {path}: {exc}", file=sys.stderr)
        return False
    print(
        f"{path}: OK (schema {trace.metadata.get('schema_version')}, "
        f"{trace.num_sessions} sessions, {trace.num_turns} turns)"
    )
    return True


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    path: Path = args.path
    if args.command == "validate":
        return 0 if _load_or_report(path) else 1

    if args.command == "stats":
        try:
            trace = load_trace(path)
        except (OSError, TraceValidationError) as exc:
            print(f"error: {path}: {exc}", file=sys.stderr)
            return 1
        stats = compute_stats(trace)
        print(json.dumps(stats.to_dict(), indent=2, ensure_ascii=False))
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
