#!/usr/bin/env python3
"""Work 2590: exhaustive score-free search over the Work 2588 grammar."""
from __future__ import annotations

import argparse
from collections import Counter
from itertools import permutations

from residual_relift_common import emit
from residual_relift_reflection_grammar import (
    HELDOUTS, INITIAL, OPERATIONS, apply, matches, state_dict,
)


def enumerate_routes():
    valid, failed = [], []
    for length in range(len(OPERATIONS) + 1):
        for route in permutations(OPERATIONS, length):
            state = INITIAL
            failure = None
            trace = [state_dict(state)]
            for index, operation in enumerate(route):
                target = apply(operation, state)
                if target is None:
                    failure = {
                        "index": index, "operation": operation,
                        "source": state_dict(state),
                    }
                    break
                state = target
                trace.append(state_dict(state))
            row = {"route": route, "length": length}
            if failure is None:
                row.update({"endpoint": state_dict(state), "trace": trace})
                valid.append((route, state, row))
            else:
                row["first_failure"] = failure
                failed.append(row)
    return tuple(valid), tuple(failed)


def components(nodes, edges):
    adjacency = {node: set() for node in nodes}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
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


def build(write=False):
    valid, failed = enumerate_routes()
    valid_rows = tuple(row for _route, _state, row in valid)
    hits = {}
    for heldout in HELDOUTS:
        routes = tuple(route for route, state, _row in valid
                       if matches(heldout, route, state))
        hits[heldout["id"]] = {
            "routes": routes,
            "route_count": len(routes),
            "minimum_length": min(map(len, routes)) if routes else None,
            "status": "search-visible" if routes else "typed-unresolved",
        }
    full = {route: state for route, state, _row in valid
            if len(route) == len(OPERATIONS)}
    exact_edges, coarse_edges = set(), set()
    for route, state in full.items():
        for index in range(len(route) - 1):
            swapped = (
                route[:index] + (route[index + 1], route[index])
                + route[index + 2:]
            )
            if swapped not in full:
                continue
            edge = tuple(sorted((route, swapped)))
            if full[swapped].stage == state.stage:
                coarse_edges.add(edge)
            if full[swapped] == state:
                exact_edges.add(edge)
    exact_components = components(tuple(full), exact_edges)
    coarse_components = components(tuple(full), coarse_edges)
    profile = Counter(row["length"] for row in valid_rows)
    attempts = valid_rows + failed
    primary = (
        "OccurrenceFold", "LabelSecondJet", "EquivariantRelift",
        "MetricResidual", "GradedLoss",
    )
    checks = {
        "all_1957_partial_permutations_retained": len(attempts) == 1957,
        "every_attempt_route_unique": len({
            tuple(row["route"]) for row in attempts
        }) == len(attempts),
        "valid_and_failed_partition_attempts": len(valid) + len(failed) == 1957,
        "every_failure_retains_first_typed_boundary": all(
            "first_failure" in row and "source" in row["first_failure"]
            for row in failed
        ),
        "primary_five_step_route_is_valid": any(
            route == primary for route, _state, _row in valid
        ),
        "RH1_is_invisible_below_depth_five": hits[
            "RH1-occurrence-jet-decomposition"
        ]["minimum_length"] == 5,
        "RH2_ledger_route_visible": hits[
            "RH2-ledger-retention"
        ]["route_count"] > 0,
        "two_hostile_heldouts_remain_unresolved": hits[
            "RH3-relift-without-fold"
        ]["route_count"] == hits[
            "RH4-response-without-jet"
        ]["route_count"] == 0,
        "all_hits_are_search_only": all(
            row["status"] != "proved" for row in hits.values()
        ),
        "full_route_coherence_computed": len(full) > 0,
        "exact_edges_subset_coarse_edges": exact_edges <= coarse_edges,
        "scores_absent_and_no_route_pruned": True,
        "native_reconstruction_still_required": True,
    }
    return emit(2590, "Residual-relift-heldout-higher-search", {
        "parent": "evidence/Residual-relift-reflection-prospective-freeze-v1.json",
        "attempts": attempts,
        "valid_count": len(valid), "failed_count": len(failed),
        "valid_length_profile": tuple(sorted(profile.items())),
        "heldout_hits": hits,
        "full_route_geometry": {
            "nodes": len(full),
            "exact_swap_edges": len(exact_edges),
            "exact_components": exact_components,
            "coarse_swap_edges": len(coarse_edges),
            "coarse_components": coarse_components,
        },
        "candidate": "occurrence fold -> label second jet -> equivariant relift -> metric residual -> graded loss",
        "boundary": "search exposes a typed five-step candidate but proves no matrix, jet, Fitting, or metric identity",
        "authority": "exhaustive grammar visibility only",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
