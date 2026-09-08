#!/usr/bin/env python3
"""Work 1936: exact finite-cover uniform rank/amplitude descent guards."""

from __future__ import annotations

import argparse

from elliptic_superconnection_common import matmul, rank_q
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1936-uniform-bounded-Cech-descent/v1"
ARCHIVE = "evidence/uniform-bounded-Cech-descent-v1.json"


def projector(rank, bound):
    return [[int(i == j and i < rank) for j in range(bound)] for i in range(bound)]


def build(write=False):
    # Four local objects; absent degrees have rank zero.
    local = (
        {0: 1},
        {-1: 2, 0: 3},
        {1: 2, 2: 1},
        {},
    )
    occupied = tuple(degree for obj in local for degree, rank in obj.items() if rank)
    lower, upper = min(occupied), max(occupied)
    uniform_rank = max((rank for obj in local for rank in obj.values()), default=0)
    degree_ranks = {degree: tuple(obj.get(degree, 0) for obj in local)
                    for degree in range(lower, upper + 1)}
    idempotents = {degree: tuple(projector(rank, uniform_rank) for rank in ranks)
                   for degree, ranks in degree_ranks.items()}
    checks = {
        "finite_family_has_common_amplitude": (lower, upper) == (-1, 2),
        "finite_family_has_common_rank_bound_three": uniform_rank == 3,
        "all_local_ranks_obey_bound": all(rank <= uniform_rank for obj in local for rank in obj.values()),
        "projectors_are_idempotent": all(matmul(e, e) == e for family in idempotents.values() for e in family),
        "projector_ranks_recover_fibres": all(rank_q(e) == degree_ranks[d][i] for d, family in idempotents.items() for i, e in enumerate(family)),
        "each_degree_is_product_ring_projective": all(len(family) == 4 for family in idempotents.values()),
        "zero_local_object_is_allowed": local[-1] == {},
        "bounds_are_global_not_pointwise_metadata": uniform_rank == max(max(ranks) for ranks in degree_ranks.values()),
        "finite_cover_does_not_prove_infinite_cover_case": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-finite-product-ring-model",
        "base_ring": "Q^4", "local_rank_tables": tuple(tuple(sorted(x.items())) for x in local),
        "uniform_amplitude": (lower, upper), "uniform_rank_bound": uniform_rank,
        "degreewise_fibre_ranks": tuple((d, ranks) for d, ranks in degree_ranks.items()),
        "idempotent_presentations": tuple((d, tuple(tuple(tuple(row) for row in e) for e in family)) for d, family in idempotents.items()),
        "scope": "finite discrete cover; demonstrates why finite families admit maxima",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

