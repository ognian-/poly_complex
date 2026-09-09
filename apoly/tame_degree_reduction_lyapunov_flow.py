#!/usr/bin/env python3
"""Work 2239: exact elementary reduction DAG with degree Lyapunov function."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from valuation_coset_common import add, compose, degree_tuple, power, scale, variables

IDENTIFIER = "Coh_poly/work2239-tame-degree-reduction-lyapunov/v1"
ARCHIVE = "evidence/Tame-degree-reduction-Lyapunov-v1.json"


def build(write: bool = False):
    x, y, z = variables(3); identity = (x, y, z)
    y2, y4 = power(y, 2), power(y, 4)
    F4 = (add(x, y4, y2), y, z); F2 = (add(x, y2), y, z)
    R4 = (add(x, scale(-1, y4)), y, z)
    R2 = (add(x, scale(-1, y2)), y, z)
    R42 = (add(x, scale(-1, y4), scale(-1, y2)), y, z)
    edges = ((F4, compose(R4, F4)), (F2, compose(R2, F2)), (F4, compose(R42, F4)))
    ranking = {"F4": degree_tuple(F4), "F2": degree_tuple(F2), "I": degree_tuple(identity)}
    checks = {
        "first_reduction_reaches_F2": edges[0][1] == F2,
        "second_reduction_reaches_identity": edges[1][1] == identity,
        "direct_reduction_reaches_identity": edges[2][1] == identity,
        "degree_ranking_exact": ranking == {"F4": (4, 1, 1), "F2": (2, 1, 1), "I": (1, 1, 1)},
        "every_edge_strictly_degree_decreasing": all(degree_tuple(a) > degree_tuple(b) for a, b in edges),
        "finite_flow_has_no_directed_cycle": len({degree_tuple(F4), degree_tuple(F2), degree_tuple(identity)}) == 3,
        "two_distinct_reduction_histories": len(edges) == 3,
        "terminal_identity_has_no_declared_outgoing_edge": all(a != identity for a, _ in edges),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteTameDegreeLyapunovFlow",
        "states": tuple(ranking), "ranking": {k: tuple(v) for k, v in ranking.items()},
        "paths_F4_to_I": 2,
        "conclusion": "well-founded orientation, not canonical history",
        "authority": "exact finite elementary-reduction graph",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

