#!/usr/bin/env python3
"""Shared exact helpers for Theory 125 Works 3511--3574."""
from theory124_common import ASSIST, ROOT, Q, emit as _emit, flat, load, rank_mod, sha256


def emit(work: int, slug: str, body: dict, checks: dict, *, write: bool = False):
    return _emit(work, slug, body, checks, write=write)


__all__ = ["ASSIST", "ROOT", "Q", "emit", "flat", "load", "rank_mod", "sha256"]
