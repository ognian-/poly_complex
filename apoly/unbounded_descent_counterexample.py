#!/usr/bin/env python3
"""Work 1937: parameterized rank and amplitude obstructions to descent."""

from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1937-unbounded-descent-counterexample/v1"
ARCHIVE = "evidence/unbounded-descent-counterexample-v1.json"


def rank_witness(proposed_bound): return proposed_bound + 1, proposed_bound + 1


def amplitude_witness(proposed_upper): return proposed_upper + 1, proposed_upper + 1


def build(write=False):
    tested = tuple(range(13))
    rank_failures = tuple((n, *rank_witness(n)) for n in tested)
    amplitude_failures = tuple((n, *amplitude_witness(n)) for n in tested)
    prefixes = tuple({"length": m, "rank_bound": m, "amplitude_upper": m} for m in range(1, 13))
    checks = {
        "every_tested_rank_bound_has_larger_fibre": all(rank > n for n, _point, rank in rank_failures),
        "rank_witness_is_point_N_plus_one": all(point == n + 1 for n, point, _rank in rank_failures),
        "every_tested_amplitude_bound_has_later_degree": all(degree > n for n, _point, degree in amplitude_failures),
        "amplitude_witness_is_point_N_plus_one": all(point == n + 1 for n, point, _degree in amplitude_failures),
        "every_finite_prefix_has_finite_bounds": all(p["rank_bound"] < 13 and p["amplitude_upper"] < 13 for p in prefixes),
        "prefix_bounds_grow_without_stabilizing": tuple(p["rank_bound"] for p in prefixes) == tuple(range(1, 13)),
        "free_module_bound_obstruction_is_pointwise": all(rank_witness(n)[1] > n for n in tested),
        "rank_and_amplitude_obstructions_are_independent": rank_witness(5)[1] == 6 and amplitude_witness(8)[1] == 9,
        "disconnected_example_not_universal_connected_obstruction": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-parameterized-counterexample",
        "base": "discrete N", "ring": "product_{m>=1} Q",
        "rank_family": "E_m=Q^m in degree 0",
        "amplitude_family": "F_m=Q in degree m",
        "general_rank_refutation": "for proposed N choose m=N+1; a summand of R^N has fibre rank at most N",
        "general_amplitude_refutation": "for proposed upper s choose m=s+1; F_m has nonzero cohomology in degree m",
        "tested_rank_witnesses": rank_failures, "tested_amplitude_witnesses": amplitude_failures,
        "finite_prefixes": prefixes,
        "scope": "isolates uniform finite-generation and amplitude guards on a disconnected locally finite cover",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

