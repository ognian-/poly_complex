#!/usr/bin/env python3
"""Shared exact helpers for Theory 124 Works 3447--3510."""
from theory123_common import ASSIST, ROOT, Q, emit as _emit, flat, load, rank_mod, sha256


def emit(work: int, slug: str, body: dict, checks: dict, *, write: bool = False):
    """Emit a Theory 124 receipt while preserving the no-replay invariant."""
    return _emit(work, slug.replace("Theory124-", "Theory124-"), body, checks, write=write)


__all__ = ["ASSIST", "ROOT", "Q", "emit", "flat", "load", "rank_mod", "sha256"]
