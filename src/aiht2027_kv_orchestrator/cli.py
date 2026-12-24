"""Minimal status CLI for the pre-approval bootstrap."""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from ._version import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="kvorch",
        description="AIHT 2027 Track 3.1 - session-aware KV Cache orchestration (pre-approval bootstrap).",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    subparsers = parser.add_subparsers(dest="command")
    subparsers.add_parser("status", help="show the registration and implementation status")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "status":
        print("AIHT 2027 Track 3.1 - session-aware KV Cache orchestration")
        print("Registration: individual; primary 3.1 under review; backup 5.2 not submitted.")
        print("Implementation: on hold until the registration review completes.")
        print("No orchestration policy is implemented in this repository yet.")
        return 0
    build_parser().print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
