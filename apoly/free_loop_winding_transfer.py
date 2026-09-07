"""Work 1829: finite incidence shadow of free-loop transfer."""
from __future__ import annotations

import argparse

from cyclotomic_transfer_common import loop_transfer
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1829-free-loop-winding-transfer/v1"
ARCHIVE = "evidence/free-loop-winding-transfer-v1.json"


def fibre(index: int, degree: int):
    return tuple(range(degree)) if index % degree == 0 else ()


def composite_fibre(index: int, first: int, second: int):
    if index % first:
        return ()
    reduced = index // first
    if reduced % second:
        return ()
    return tuple((j, k) for k in fibre(reduced, second) for j in fibre(index, first))


def flatten(pair, first):
    j, k = pair
    return j + first * k


def build(write=False):
    indices = tuple(range(-36, 37))
    degrees = (2, 3, 4, 5)
    composition_rows = []
    for first, second in ((2, 3), (3, 2), (3, 4), (2, 5)):
        for index in indices:
            composite = composite_fibre(index, first, second)
            direct = fibre(index, first * second)
            composition_rows.append((first, second, index, composite, direct))
    checks = {
        "nondivisible_components_vanish": all(not loop_transfer(a, 0, n) for n in degrees for a in indices if a % n),
        "divisible_components_have_degree_many_lifts": all(len(loop_transfer(a, 0, n)) == n for n in degrees for a in indices if not a % n),
        "lift_labels_are_distinct": all(len(set(loop_transfer(a, 0, n))) == n for n in degrees for a in indices if not a % n),
        "composite_nonempty_iff_product_divides": all(bool(row[3]) == (row[2] % (row[0] * row[1]) == 0) for row in composition_rows),
        "flatten_is_bijection_to_direct_fibre": all(tuple(sorted(flatten(pair, first) for pair in composite)) == direct for first, second, _, composite, direct in composition_rows),
        "composite_cardinality_multiplies": all(len(composite) == len(direct) for _, _, _, composite, direct in composition_rows),
        "zero_winding_survives_with_full_fibre": all(len(fibre(0, n)) == n for n in degrees),
        "ordinary_pushforward_control_fails": loop_transfer(1, 0, 3) == () and loop_transfer(3, 0, 3) != (),
        "witness_bijection_is_extra_data": flatten((1, 1), 3) == 4,
        "continuous_circle_not_claimed": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "the finite free-loop transfer schema kills nondivisible windings, gives n lift witnesses on divisible windings, and composes through an explicit fibre bijection",
        "indices": (min(indices), max(indices)), "degrees": degrees,
        "composition_cases": len(composition_rows),
        "composition_bijection": "(j,k) maps to j+n k",
        "relative_ranks": ("winding component", "divisibility incidence", "lift label", "composition comparison"),
        "Work2_bridge": "loop components and nested transfer witnesses form a topological fold cell",
        "boundary": "finite incidence schema of the sourced formula, not a proof of the spectral transfer theorem",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

