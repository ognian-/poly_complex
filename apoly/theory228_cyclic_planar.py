#!/usr/bin/env python3
"""Cyclic-cut completion and literal covariance audit for the bounded planar carrier."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory224_planar import apply_word
from theory225_planar_local import evaluated, full_reduction_graph, length_three_ledger
from theory226_planar_completion import completion_data
from theory227_planar_context import (combined_graph, length_ledger,
                                      licensed_rules)
from theory228_common import ROOT, digest, finalize_panel, load, seal, write_json


def cut(state, position):
    source, word, scalar = state
    cursor = apply_word(source, word[:position])[0]
    rotated = word[position:] + word[:position]
    value = apply_word(cursor, rotated)
    if value is None or value[0] != cursor:
        raise ArithmeticError((state, position, value))
    return cursor, rotated, scalar


def necklace(word):
    return min(tuple(word[k:] + word[:k]) for k in range(len(word)))


def build(write=False):
    initial3, _classes3 = length_three_ledger()
    states3, outgoing3, labels3 = full_reduction_graph(initial3)
    _critical3, pairs3 = completion_data(initial3, outgoing3, labels3)
    rules = licensed_rules(pairs3)
    initial4, _classes4 = length_ledger(4)
    closed = tuple(state for state in initial4 if evaluated(state)[0] == evaluated(state)[1])
    cyclic_states = frozenset(cut(state, k) for state in closed for k in range(4))
    states, outgoing, labels = combined_graph(tuple(cyclic_states), rules)

    seen = set(); orbit_sizes = Counter(); basepoints = Counter(); loops = Counter(); shades = Counter()
    examples = []
    for state in sorted(cyclic_states, key=repr):
        if state in seen: continue
        orbit = frozenset(cut(state, k) for k in range(4)); seen.update(orbit)
        orbit_sizes[len(orbit)] += 1
        basepoints[len({row[0] for row in orbit})] += 1
        loops[evaluated(state)[2]] += 1
        shades[len({row[0][2] for row in orbit})] += 1
        if len(examples) < 4:
            examples.append({"orbit_size": len(orbit), "addresses": sorted(map(repr, orbit))})

    # A deliberately literal test: transport the two endpoints of each oriented
    # rule by the same word-position cut.  Failure means cyclic cutting is not
    # already an action on the registered rewrite graph; it is not a failed
    # trace theorem because no trace/cotrace receiver has been installed.
    edges = {(left, right) for left, rights in outgoing.items() for right in rights}
    undirected = edges | {(right, left) for left, right in edges}
    direct = semantic_only = mismatch = 0
    for left, right in edges:
        for k in range(4):
            cleft, cright = cut(left, k), cut(right, k)
            if (cleft, cright) in undirected:
                direct += 1
            elif evaluated(cleft) == evaluated(cright):
                semantic_only += 1
            else:
                mismatch += 1
    token_only = {necklace(word) for _source, word, _scalar in closed}
    token_shade = {(necklace(word), source[2]) for source, word, _scalar in closed}
    token_degree_shade = {(necklace(word), source[0], source[2])
                          for source, word, _scalar in closed}
    result = seal({
        "schema": "Theory228-cyclic-cut-address-completion-v1",
        "parent": load("theory227-planar-context.json")["digest"],
        "length_four": {
            "frozen_initial_histories": len(initial4),
            "closed_frozen_histories": len(closed),
            "cyclic_address_completion": len(cyclic_states),
            "new_cut_addresses": len(cyclic_states) - len(set(closed)),
            "completed_reduction_states": len(states),
            "completed_reduction_edges": len(edges),
            "cyclic_state_digest": digest(sorted(map(repr, cyclic_states))),
        },
        "cyclic_orbits": {
            "count": sum(orbit_sizes.values()),
            "orbit_size_histogram": dict(sorted(orbit_sizes.items())),
            "stabilizer_order_histogram": {str(4 // key): value for key, value in sorted(orbit_sizes.items())},
            "basepoint_count_histogram": dict(sorted(basepoints.items())),
            "loop_histogram": dict(sorted(loops.items())),
            "shade_count_histogram": dict(sorted(shades.items())),
            "examples": examples,
        },
        "literal_cut_transport_audit": {
            "tests": 4 * len(edges), "direct_rule_matches": direct,
            "equal_evaluation_without_direct_rule": semantic_only,
            "basepoint_or_incidence_mismatches": mismatch,
            "interpretation": "The same-index cut is not a registered action on rewrite edges. A cyclic trace/cotrace or conjugation transport cell is additional structure, not a quotient convention.",
        },
        "hostile_forgetful_quotients": {
            "true_addressed_orbits": sum(orbit_sizes.values()),
            "token_necklaces": len(token_only),
            "token_necklaces_with_shade": len(token_shade),
            "token_necklaces_with_degree_and_shade": len(token_degree_shade),
            "loss_from_token_only": sum(orbit_sizes.values()) - len(token_only),
            "warning": "Token necklaces erase partition-valued basepoints and collapse distinct addressed cycles.",
        },
        "theorem": "The frozen length-four carrier is not closed under cyclic cuts: 8,770 registered closed histories generate 24,508 addressed cut states in 6,190 C4-orbits. Literal rewriting is not cut-equivariant without extra transport data.",
        "not_claimed": ["a planar trace", "a Markov trace", "cyclic invariance of evaluation",
                        "unbounded cyclic presentation", "finite derivation type"],
        "automatic_promotions": 0,
    })
    audit = result["literal_cut_transport_audit"]
    checks = {
        "parent_fifty_rules": len(rules) == 50,
        "closed_history_count": len(closed) == 8770,
        "cyclic_completion_count": len(cyclic_states) == 24508,
        "orbit_partition_complete": len(seen) == len(cyclic_states)
            and result["cyclic_orbits"]["count"] == 6190,
        "orbit_sizes_divide_four": set(orbit_sizes) == {2, 4},
        "cyclic_closure_adds_addresses": result["length_four"]["new_cut_addresses"] == 15738,
        "audit_partition": audit["tests"] == audit["direct_rule_matches"]
            + audit["equal_evaluation_without_direct_rule"] + audit["basepoint_or_incidence_mismatches"],
        "literal_cut_not_action": audit["basepoint_or_incidence_mismatches"] > 0,
        "forgetting_basepoint_is_lossy": result["hostile_forgetful_quotients"]["loss_from_token_only"] > 0,
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory228-cyclic-planar-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory228-cyclic-planar.json", result)
        write_json(ROOT / "theory228-cyclic-planar-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "orbits": result["cyclic_orbits"]["count"],
                      "audit": result["literal_cut_transport_audit"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__": main()
