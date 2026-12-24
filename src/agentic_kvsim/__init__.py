"""Agentic KV-Sim: trace, replay and offline KV-cache simulation for AIHT 2027 Track 3.2."""

from ._version import __version__
from .stats import TraceStats, compute_stats
from .trace import (
    SCHEMA_VERSION,
    SUPPORTED_SCHEMA_VERSIONS,
    Session,
    Trace,
    TraceValidationError,
    Turn,
    load_trace,
    parse_trace,
)

__all__ = [
    "SCHEMA_VERSION",
    "SUPPORTED_SCHEMA_VERSIONS",
    "Session",
    "Trace",
    "TraceStats",
    "TraceValidationError",
    "Turn",
    "__version__",
    "compute_stats",
    "load_trace",
    "parse_trace",
]
