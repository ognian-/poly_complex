"""Work 1841: a strict trace base-change square and its lift-fibre map."""
from __future__ import annotations

import argparse
from collections import Counter
from itertools import product

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1841-Beck-Chevalley-trace-witness-cell/v1"
ARCHIVE = "evidence/Beck-Chevalley-trace-witness-cell-v1.json"


def trace(x, modulus):
    return (2 * x[0]) % modulus


def reduce_element(x, modulus):
    return tuple(value % modulus for value in x)


def build(write=False):
    b9 = tuple(product(range(9), repeat=2))
    b3 = tuple(product(range(3), repeat=2))
    lift_rows = []
    for y in b3:
        lifts = tuple(x for x in b9 if reduce_element(x, 3) == y)
        target_lifts = tuple(sorted({trace(x, 9) for x in lifts}))
        multiplicities = Counter(trace(x, 9) for x in lifts)
        lift_rows.append({"base": y, "lift_count": len(lifts),
                          "target_trace": trace(y, 3),
                          "target_lifts": target_lifts,
                          "multiplicities": tuple(sorted(multiplicities.items()))})
    checks = {
        "strict_value_square": all(trace(reduce_element(x, 3), 3) == trace(x, 9) % 3 for x in b9),
        "nine_lifts_per_source_point": all(row["lift_count"] == 9 for row in lift_rows),
        "three_target_trace_lifts": all(len(row["target_lifts"]) == 3 for row in lift_rows),
        "target_lifts_have_correct_residue": all(all(value % 3 == row["target_trace"] for value in row["target_lifts"]) for row in lift_rows),
        "three_source_lifts_per_trace_lift": all(set(count for _, count in row["multiplicities"]) == {3} for row in lift_rows),
        "fibre_map_surjective": all(len(row["multiplicities"]) == len(row["target_lifts"]) for row in lift_rows),
        "fibre_map_not_injective": all(row["lift_count"] > len(row["target_lifts"]) for row in lift_rows),
        "all_nine_base_points_checked": len(lift_rows) == 9,
        "value_equality_not_fibre_equivalence": True,
        "prismatic_Beck_Chevalley_not_claimed": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "the B9-to-B3 trace square commutes, while its source lift fibre maps 9-to-3 onto the target trace lift fibre",
        "source_ring_size": len(b9), "base_changed_ring_size": len(b3),
        "lift_rows": tuple(lift_rows),
        "higher_cell": "equality between reduce-after-trace and trace-after-reduce",
        "residual_fibration": "map from coefficient-pair lifts to scalar trace lifts",
        "boundary": "finite-ring Beck-Chevalley cell only, not prismatic base change",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

