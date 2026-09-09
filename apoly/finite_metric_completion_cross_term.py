#!/usr/bin/env python3
"""Work 2269: finite completeness and exact Euclidean cross-term receipt."""
from __future__ import annotations

import argparse
from fractions import Fraction

from reflected_matrix_tropical_common import emit_artifact
from valued_apartment_common import clip_excess, l1, zero_sum_panel

IDENTIFIER = "Coh_poly/work2269-finite-metric-completion-cross-term/v1"
ARCHIVE = "evidence/Finite-metric-completion-cross-term-v1.json"


def build(write: bool = False):
    points = zero_sum_panel(2)
    delta = min(l1(a,b) for a in points for b in points if a != b)
    pairs = tuple((r,s) for r in range(6) for s in range(6))
    rows = []
    for r,s in pairs:
        cr,er = clip_excess(r); cs,es = clip_excess(s)
        dc,de = cr-cs, er-es
        rows.append((r,s,(r-s)**2,dc*dc+de*de,2*dc*de))
    witness = next(row for row in rows if row[2] != row[3])
    checks = {
        "finite_quotient_uniformly_discrete": delta == 2,
        "finite_Cauchy_sequences_eventually_constant": len(points) < 100 and delta > 0,
        "split_L1_identity_all_pairs": all(abs(r-s) == abs(clip_excess(r)[0]-clip_excess(s)[0]) + abs(clip_excess(r)[1]-clip_excess(s)[1]) for r,s in pairs),
        "Euclidean_reconstruction_formula_all_pairs": all(original == split + cross for _,_,original,split,cross in rows),
        "naive_product_L2_not_isometric": witness[2] != witness[3],
        "cross_term_exactly_recovers_loss": witness[2] == witness[3] + witness[4],
        "canonical_witness_0_to_2": next(row for row in rows if row[:2] == (0,2))[2:] == (4,2,2),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteCompletionAndEuclideanCrossTermReceipt",
        "finite_points": len(points), "minimum_separation": str(delta),
        "identity": "(Delta c+Delta e)^2=(Delta c)^2+(Delta e)^2+2 Delta c Delta e",
        "hostile_witness": witness,
        "boundary": "finite completeness does not prove completeness of an infinite glued atlas",
        "historical_work_replays": 0,
        "authority": "exact finite metric algebra",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

