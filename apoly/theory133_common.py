#!/usr/bin/env python3
"""Shared helpers for Theory 133 Works 4192--4311."""
from theory132_common import ASSIST, ROOT, Q, emit as _emit, flat, load, rank_mod, sha256


def emit(work: int, slug: str, body: dict, checks: dict, *, write: bool = False):
    return _emit(work, slug, body, checks, write=write)


__all__ = ["ASSIST", "ROOT", "Q", "emit", "flat", "load", "rank_mod", "sha256"]
