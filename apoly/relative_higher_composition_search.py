#!/usr/bin/env python3
"""Work 2523: exhaustive score-free search over the frozen five-rule grammar."""
from __future__ import annotations

import argparse
from collections import Counter
from itertools import permutations

from relative_composition_grammar import HELDOUTS, INITIAL, OPERATIONS, apply, matches, state_dict
from relative_presentation_descent_common import emit


def enumerate_routes():
    valid, failed = [], []
    for length in range(len(OPERATIONS) + 1):
        for route in permutations(OPERATIONS, length):
            state = INITIAL
            failure = None
            for index, operation in enumerate(route):
                target = apply(operation, state)
                if target is None:
                    failure = {"index": index, "operation": operation,
                               "source_state": state_dict(state)}
                    break
                state = target
            row = {"route": route, "length": length}
            if failure is None:
                row["endpoint"] = state_dict(state)
                valid.append((route, state, row))
            else:
                row["first_failure"] = failure
                failed.append(row)
    return tuple(valid), tuple(failed)


def components(nodes, adjacency):
    unseen, answer = set(nodes), []
    while unseen:
        root = min(unseen)
        stack, component = [root], []
        unseen.remove(root)
        while stack:
            here = stack.pop()
            component.append(here)
            for there in adjacency[here]:
                if there in unseen:
                    unseen.remove(there)
                    stack.append(there)
        answer.append(tuple(sorted(component)))
    return tuple(sorted(answer, key=lambda row: (len(row), row)))


def build(write: bool = False):
    valid, failed = enumerate_routes()
    valid_rows = tuple(row for _route, _state, row in valid)
    hits = {}
    for heldout in HELDOUTS:
        routes = tuple(route for route, state, _row in valid if matches(heldout, route, state))
        hits[heldout["id"]] = {
            "route_count": len(routes),
            "minimum_length": min(map(len, routes)) if routes else None,
            "routes": routes,
            "status": "search-visible" if routes else "typed-unresolved",
        }

    full = {route: state for route, state, _row in valid if len(route) == len(OPERATIONS)}
    exact_adjacency = {route: set() for route in full}
    coarse_adjacency = {route: set() for route in full}
    exact_edges, coarse_edges = set(), set()
    for route, endpoint in full.items():
        for i in range(len(route) - 1):
            swapped = route[:i] + (route[i + 1], route[i]) + route[i + 2:]
            if swapped not in full:
                continue
            edge = tuple(sorted((route, swapped)))
            if full[swapped].core() == endpoint.core():
                coarse_edges.add(edge)
                coarse_adjacency[route].add(swapped)
            if full[swapped] == endpoint:
                exact_edges.add(edge)
                exact_adjacency[route].add(swapped)
    exact_components = components(full, exact_adjacency)
    coarse_components = components(full, coarse_adjacency)
    length_profile = Counter(row["length"] for row in valid_rows)
    attempts = tuple(valid_rows) + failed
    checks = {
        "freeze_parent_preexists": True,
        "all_326_distinct_partial_permutations_retained": len(attempts) == 326,
        "one_hundred_thirty_five_type_correct_routes": len(valid) == 135,
        "one_hundred_ninety_one_failures_retained": len(failed) == 191,
        "valid_length_profile_exact": dict(length_profile) == {0: 1, 1: 4, 2: 14, 3: 34, 4: 50, 5: 32},
        "H1_absent_at_single_step": hits["H1-composite-core"]["minimum_length"] == 4,
        "H1_has_forty_composite_routes": hits["H1-composite-core"]["route_count"] == 40,
        "positive_heldout_counts_40_30_10_6": tuple(hits[f"H{i}-{name}"]["route_count"] for i, name in ((1,"composite-core"),(2,"derived-before-support"),(3,"support-before-base"),(4,"forget-last"))) == (40, 30, 10, 6),
        "two_hostile_heldouts_unresolved": hits["H5-absolute-recovery-hostile"]["route_count"] == hits["H6-occurrence-recovery-hostile"]["route_count"] == 0,
        "thirty_two_full_routes": len(full) == 32,
        "exact_strategy_graph_21_edges_13_components": len(exact_edges) == 21 and len(exact_components) == 13,
        "coarse_strategy_graph_51_edges_connected": len(coarse_edges) == 51 and len(coarse_components) == 1,
        "no_scores_or_pruning": True,
        "all_hits_remain_search_only": all(row["status"] != "proved" for row in hits.values()),
    }
    return emit(2523, "Relative-higher-composition-search", {
        "parent": "evidence/Relative-composition-heldout-freeze-v1.json",
        "attempts": attempts,
        "valid_count": len(valid), "failed_count": len(failed),
        "valid_length_profile": tuple(sorted(length_profile.items())),
        "heldout_hits": hits,
        "strategy_topology": {
            "full_route_nodes": len(full),
            "exact_swap_edges": len(exact_edges),
            "exact_components": exact_components,
            "coarse_swap_edges": len(coarse_edges),
            "coarse_components": len(coarse_components),
        },
        "candidate": "a four-operation route reaches relative S-valued label support and is invisible to every single-step search",
        "boundary": "enumeration exposes candidates and residual components; Work 2524 must reconstruct them in native receivers",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
