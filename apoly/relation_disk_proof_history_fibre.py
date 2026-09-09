#!/usr/bin/env python3
"""Work 2275: keep all fillings as a proof-history fibre."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2275-relation-disk-proof-history-fibre/v1"
ARCHIVE = "evidence/Relation-disk-proof-history-fibre-v1.json"


def boundary2(coefficients):
    a,b,sphere = coefficients
    # The third 2-cell is a closed sphere generator.
    return (a, -a, a-b, b, -b)


def build(write: bool = False):
    target=boundary2((1,1,0))
    histories=tuple((1,1,k) for k in range(-3,4))
    higher_edges=tuple((histories[i],histories[i+1]) for i in range(len(histories)-1))
    costs=tuple((h,2+abs(h[2])) for h in histories)
    checks = {
        "seven_distinct_fillings_retained": len(set(histories)) == 7,
        "all_fillings_have_same_boundary": all(boundary2(h) == target for h in histories),
        "differences_lie_in_boundary_kernel": all(boundary2(tuple(y-x for x,y in zip(a,b))) == (0,0,0,0,0) for a,b in higher_edges),
        "higher_edges_connect_the_fibre": len(higher_edges) == len(histories)-1,
        "cost_has_unique_minimum_but_paths_survive": sum(cost==2 for _,cost in costs) == 1 and len(costs) == 7,
        "endpoint_quotient_would_collapse_histories": len({boundary2(h) for h in histories}) == 1,
        "closed_generator_is_nontrivial_in_C2": boundary2((0,0,1)) == (0,0,0,0,0) and (0,0,1) != (0,0,0),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteRelationDiskProofHistoryFibre",
        "boundary": target,
        "fillings": histories,
        "higher_cells": higher_edges,
        "costs": costs,
        "policy": "cost ranks representatives but does not delete proof histories",
        "scope": "finite free 2-chain model with one closed generator",
        "historical_work_replays": 0,
        "authority": "exact integral chain calculation",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

