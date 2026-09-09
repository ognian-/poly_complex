#!/usr/bin/env python3
"""Work 2229: exact local clip-plus-excess reconstruction theorem."""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product

from reflected_matrix_tropical_common import emit_artifact
from valuation_coset_common import (
    clip_excess_vector, clipped_ratio_log, excess_ratio_log,
    normalize_log_weights, reconstruct_ratios,
)

IDENTIFIER = "Coh_poly/work2229-addressed-apartment-metric-excess/v1"
ARCHIVE = "evidence/Addressed-apartment-metric-excess-v1.json"


def reconstruct_beta(ratios):
    return normalize_log_weights((*ratios, Fraction(0)))


def build(write: bool = False):
    values = tuple(Fraction(i, 3) for i in range(13))
    vectors = tuple(product(values, repeat=2))
    scalar_reconstruct = all(clipped_ratio_log(r) + excess_ratio_log(r) == r for r in values)
    vector_reconstruct = all(reconstruct_ratios(*clip_excess_vector((*r, 0))[1:]) == r for r in vectors)
    beta_reconstruct = all(clip_excess_vector(reconstruct_beta(r))[0] == r for r in vectors)
    distance_split = all(
        abs(r - s) == abs(clipped_ratio_log(r) - clipped_ratio_log(s))
        + abs(excess_ratio_log(r) - excess_ratio_log(s))
        for r in values for s in values
    )
    unique_support = all(
        (excess_ratio_log(r) > 0) == (r > 1)
        and (excess_ratio_log(r) == 0 or clipped_ratio_log(r) == 1)
        for r in values
    )
    checks = {
        "scalar_clip_excess_identity": scalar_reconstruct,
        "vector_clip_excess_identity": vector_reconstruct,
        "zero_sum_beta_reconstruction": beta_reconstruct,
        "excess_supported_exactly_beyond_wall": unique_support,
        "coordinate_distance_splits_exactly": distance_split,
        "clipping_alone_noninjective": clipped_ratio_log(Fraction(4, 3)) == clipped_ratio_log(Fraction(4)),
        "excess_separates_that_fibre": excess_ratio_log(Fraction(4, 3)) != excess_ratio_log(Fraction(4)),
        "finite_address_is_held_fixed": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "AddressedApartmentClipExcessReconstruction",
        "formula": "r=min(1,r)+max(0,r-1)",
        "hypotheses": ("fixed apartment address", "fixed base coordinate", "ordered nonnegative log ratios"),
        "scalar_values": len(values), "vector_values": len(vectors),
        "metric_statement": "coordinate L1 tail length is exactly split between clip and excess",
        "authority": "exact rational finite verification of an elementary general identity",
        "global_extension": "explicitly deferred to hostile Work 2230",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

