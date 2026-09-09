#!/usr/bin/env python3
"""Work 2223: rank-skipping incidence factors through partial coordinates."""
from __future__ import annotations

import argparse
from collections import defaultdict

from reflected_matrix_tropical_common import emit_artifact
from valuation_coset_labs import finite_flag_complex_3

IDENTIFIER = "Coh_poly/work2223-object-per-rank-coset-incidence/v1"
ARCHIVE = "evidence/Object-per-rank-coset-incidence-v1.json"


def build(write: bool = False):
    k = finite_flag_complex_3()
    i12, i23, direct, witnesses = set(), set(), set(), defaultdict(set)
    for triangle in k["triangles"]:
        a, b, c = triangle
        i12.add((a, b)); i23.add((b, c)); direct.add((a, c)); witnesses[(a, c)].add(b)
    composite = {(a, c) for a, b in i12 for b2, c in i23 if b == b2}
    all_pairs = {((1, a), (3, c)) for a in k["vertices"][1] for c in k["vertices"][3]}
    hostile = all_pairs - direct
    checks = {
        "rank_skip_equals_incidence_composite": direct == composite,
        "twenty_seven_admitted_rank_skips": len(direct) == 27,
        "every_skip_has_exactly_two_middle_witnesses": {len(v) for v in witnesses.values()} == {2},
        "seventy_two_nonincidences_retained": len(hostile) == 72,
        "relative_dimension_alone_is_insufficient": len(hostile) > len(direct),
        "middle_attachment_is_not_unique": all(len(v) > 1 for v in witnesses.values()),
        "all_incidence_edges_are_adjacent_typed": all(a[0] + 1 == b[0] for a, b in i12 | i23),
    }
    sample = next(iter(sorted(direct)))
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FinitePartialCoordinateRankSkip",
        "carrier": "typed affine classes of extendable polynomial-coordinate prefixes",
        "equation": "I_13 = I_12 relational-compose I_23",
        "admitted_skips": len(direct), "rejected_pairs": len(hostile),
        "witness_multiplicity": sorted({len(v) for v in witnesses.values()}),
        "relative_dimension": 2,
        "authority": "exact in the bounded Work 2219 window",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

