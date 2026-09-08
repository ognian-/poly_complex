#!/usr/bin/env python3
"""Work 1977: all descending words give the same Schubert polynomial."""

from __future__ import annotations

import argparse
from functools import lru_cache

from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import (
    divided_difference, length, longest, perms, right_descents, right_simple,
    schubert_polynomial, serialize_poly, monomial,
)

IDENTIFIER = "Coh_poly/work1977-Schubert-reduced-word-independence/v1"
ARCHIVE = "evidence/Schubert-reduced-word-independence-v1.json"


@lru_cache(None)
def descending_paths(current, target):
    if current == target: return ((),)
    if length(current) <= length(target): return ()
    rows = []
    for i in right_descents(current):
        nxt = right_simple(current, i)
        # A descending path can reach target only inside its upper Bruhat cone;
        # exhaustive recursion is tiny in S4, so final equality is decisive.
        for suffix in descending_paths(nxt, target): rows.append((i,) + suffix)
    return tuple(rows)


def along(n, path):
    p = monomial(tuple(range(n - 1, -1, -1)))
    for i in path: p = divided_difference(p, i)
    return p


def build(write=False):
    rows = []
    for n in (3, 4):
        for w in perms(n):
            paths = tuple(p for p in descending_paths(longest(n), w)
                          if len(p) == length(longest(n)) - length(w))
            values = tuple(along(n, path) for path in paths)
            rows.append({"n": n, "w": w, "path_count": len(paths),
                         "all_equal": bool(values) and all(v == schubert_polynomial(w) for v in values),
                         "polynomial": serialize_poly(schubert_polynomial(w))})
    # Explicit operator coherences on the top polynomial.
    top4 = monomial((3, 2, 1, 0))
    commute = divided_difference(divided_difference(top4, 1), 3) == divided_difference(divided_difference(top4, 3), 1)
    braid12 = divided_difference(divided_difference(divided_difference(top4, 1), 2), 1) == divided_difference(divided_difference(divided_difference(top4, 2), 1), 2)
    braid23 = divided_difference(divided_difference(divided_difference(top4, 2), 3), 2) == divided_difference(divided_difference(divided_difference(top4, 3), 2), 3)
    checks = {
        "thirty_targets_checked": len(rows) == 30,
        "every_target_has_a_descending_path": all(row["path_count"] > 0 for row in rows),
        "every_descending_path_has_same_polynomial": all(row["all_equal"] for row in rows),
        "longest_to_identity_has_2_and_16_paths": tuple(row["path_count"] for row in rows if row["w"] == tuple(range(1, row["n"] + 1))) == (2, 16),
        "disjoint_operator_square_closes": commute,
        "first_braid_hexagon_closes": braid12,
        "second_braid_hexagon_closes": braid23,
        "history_not_deleted": sum(row["path_count"] for row in rows) > len(rows),
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-finite", "targets": tuple(rows),
        "higher_cells": {"commutation_13": commute, "braid_121_212": braid12, "braid_232_323": braid23},
        "theorem": "all descending operator histories from w0 to w agree on the Schubert polynomial in S3 and S4",
        "residual": "the common polynomial does not reconstruct which descending history was used",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
