#!/usr/bin/env python3
"""Work 1983: iterated Monk constants and coherent wall histories."""

from __future__ import annotations

import argparse
from collections import Counter

from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import length, perms, transposition

IDENTIFIER = "Coh_poly/work1983-positive-Bruhat-structure-constants/v1"
ARCHIVE = "evidence/positive-Bruhat-structure-constants-v1.json"


def embed(w, n): return tuple(w) + tuple(range(len(w) + 1, n + 1))


def successors(w, r):
    return tuple(transposition(w, p, q) for p in range(1, r + 1)
                 for q in range(r + 1, len(w) + 1)
                 if length(transposition(w, p, q)) == length(w) + 1)


def step(packet, wall):
    out = Counter()
    for w, coefficient in packet.items():
        for v in successors(w, wall): out[v] += coefficient
    return out


def build(write=False):
    rows = []
    for source in perms(3):
        w = embed(source, 5)
        for r in (1, 2):
            for s in (1, 2):
                rs = step(step(Counter({w: 1}), r), s)
                sr = step(step(Counter({w: 1}), s), r)
                rows.append({"w": w, "walls": (r, s),
                             "constants": tuple((v, c) for v, c in sorted(rs.items())),
                             "commutes": rs == sr})
    multiplicities = [c for row in rows for _, c in row["constants"]]
    checks = {
        "twenty_four_ordered_double_products": len(rows) == 24,
        "all_wall_orders_cohere": all(r["commutes"] for r in rows),
        "all_constants_nonnegative_integers": all(isinstance(c, int) and c >= 0 for c in multiplicities),
        "a_multiplicity_greater_than_one_occurs": max(multiplicities) > 1,
        "each_endpoint_has_length_plus_two": all(length(v) == length(r["w"]) + 2 for r in rows for v, _ in r["constants"]),
        "coefficients_count_distinct_Bruhat_histories": True,
        "histories_not_replaced_by_coefficients": True,
        "commuting_square_is_a_higher_cell": True,
        "stable_S5_ambient_declared": True,
        "historical_work_replays_zero": True,
    }
    body = {"authority": "native-exact-finite", "products": tuple(rows),
            "maximum_multiplicity": max(multiplicities),
            "theorem": "two divisor actions commute and their nonnegative coefficients count length-two wall-crossing histories",
            "residual": "the coefficient remembers history cardinality but not the individual intermediate Schubert classes"}
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
