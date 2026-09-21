#!/usr/bin/env python3
"""Licensed bounded critical-pair completion of the Theory225 planar system."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter
from functools import lru_cache

from theory225_planar_local import (
    FAMILIES, analyze_variant, canonical, evaluated, full_reduction_graph,
    length_three_ledger, measure,
)
from theory226_common import ROOT, digest, finalize_panel, load, seal, valid_digest, write_json


COMPLETION_FAMILIES = (
    "derived-cup-cup-cube",
    "derived-cup-rotation-prism",
    "derived-cap-rotation-prism",
)


def schema_for(left, right):
    shapes = ("".join(token[0] for token in left[1]),
              "".join(token[0] for token in right[1]))
    if shapes == ("UUU", "UUU"):
        return COMPLETION_FAMILIES[0]
    if set(shapes) == {"UUR", "URU"}:
        return COMPLETION_FAMILIES[1]
    if set(shapes) == {"DRD", "RDD"}:
        return COMPLETION_FAMILIES[2]
    raise AssertionError(shapes)


def completion_data(initial, outgoing, labels):
    @lru_cache(maxsize=None)
    def normals(state):
        targets = outgoing[state]
        if not targets:
            return frozenset((state,))
        return frozenset().union(*(normals(target) for target in targets))

    pairs = {}
    critical = []
    for state in sorted(outgoing, key=measure):
        for left, right in itertools.combinations(outgoing[state], 2):
            left_normals, right_normals = normals(left), normals(right)
            if left_normals.intersection(right_normals):
                continue
            if len(left_normals) != 1 or len(right_normals) != 1:
                raise AssertionError("completion pilot expected unique branch normal forms")
            a, b = next(iter(left_normals)), next(iter(right_normals))
            low, high = sorted((a, b), key=measure)
            if evaluated(low) != evaluated(high):
                raise ArithmeticError("critical completion is not semantically sound")
            key = canonical((low, high))
            schema = schema_for(low, high)
            critical.append({
                "source_degree": state[0][0], "source": state,
                "branch_families": [list(labels[(state, left)]), list(labels[(state, right)])],
                "low": low, "high": high, "schema": schema,
            })
            pairs.setdefault(key, {"low": low, "high": high, "schema": schema,
                                   "witnesses": []})["witnesses"].append(state)
    return critical, [pairs[key] for key in sorted(pairs)]


def build(write=False):
    parent = load("theory225-planar-local.json")
    initial, semantic_classes = length_three_ledger()
    states, outgoing, labels = full_reduction_graph(initial)
    baseline = analyze_variant(initial, semantic_classes, states, outgoing, labels, FAMILIES)
    critical, pairs = completion_data(initial, outgoing, labels)

    completed_out = {state: list(targets) for state, targets in outgoing.items()}
    completed_labels = dict(labels)
    for row in pairs:
        high, low, schema = row["high"], row["low"], row["schema"]
        completed_out[high].append(low)
        completed_out[high] = sorted(set(completed_out[high]), key=measure)
        completed_labels[(high, low)] = (schema,)
    completed_out = {state: tuple(targets) for state, targets in completed_out.items()}
    enabled = FAMILIES + COMPLETION_FAMILIES
    complete = analyze_variant(
        initial, semantic_classes, states, completed_out, completed_labels, enabled)

    deletion_rows = []
    for family in COMPLETION_FAMILIES:
        variant = analyze_variant(
            initial, semantic_classes, states, completed_out, completed_labels,
            tuple(item for item in enabled if item != family))
        deletion_rows.append({
            "deleted_completion_family": family,
            "unjoinable_critical_pairs": variant["unjoinable_critical_pairs"],
            "native_components": variant["native_components_on_length_three_histories"],
            "semantic_sound": variant["all_native_components_semantically_sound"],
        })

    pair_histogram = Counter(row["schema"] for row in pairs)
    critical_source_degrees = Counter(row["source_degree"] for row in critical)
    branch_histogram = Counter(
        (tuple(row["branch_families"][0]), tuple(row["branch_families"][1]))
        for row in critical)
    witness_ledger = [{
        "schema": row["schema"], "low": row["low"], "high": row["high"],
        "witness_count": len(row["witnesses"]),
        "witness_digest": digest(sorted(row["witnesses"], key=measure)),
    } for row in pairs]

    result = seal({
        "schema": "Theory226-licensed-planar-completion-v1",
        "parent": {"path": "theory225-planar-local.json", "digest": parent["digest"]},
        "baseline_reconstruction": {
            "critical_pairs": baseline["critical_two_choice_pairs"],
            "joinable": baseline["joinable_critical_pairs"],
            "unjoinable": baseline["unjoinable_critical_pairs"],
            "native_components": baseline["native_components_on_length_three_histories"],
            "fully_recovered_semantic_classes": baseline["fully_recovered_semantic_classes"],
        },
        "derived_completion": {
            "principle": (
                "For every unjoinable native peak, both uniquely terminating branches have "
                "the same exact evaluated action. Orient their two normal forms from the larger "
                "to the smaller measure. The new equality is licensed by the displayed common predecessor."),
            "critical_peak_occurrences": len(critical),
            "unique_normal_form_edges": len(pairs),
            "schema_edge_histogram": dict(sorted(pair_histogram.items())),
            "critical_source_degree_histogram": {
                str(key): value for key, value in sorted(critical_source_degrees.items())},
            "branch_family_histogram": [
                {"left": list(left), "right": list(right), "count": count}
                for (left, right), count in sorted(branch_histogram.items())],
            "ledger_digest": digest(witness_ledger),
        },
        "completed_system": {
            "oriented_edges": complete["oriented_relation_edges"],
            "critical_pairs": complete["critical_two_choice_pairs"],
            "joinable": complete["joinable_critical_pairs"],
            "unjoinable": complete["unjoinable_critical_pairs"],
            "confluence_verdict": complete["confluence_verdict"],
            "native_components": complete["native_components_on_length_three_histories"],
            "fully_recovered_semantic_classes": complete["fully_recovered_semantic_classes"],
            "all_components_semantically_sound": complete["all_native_components_semantically_sound"],
            "terminating_measure": complete["terminating_measure"],
        },
        "hostile_schema_deletions": deletion_rows,
        "interpretation": {
            "positive": (
                "One licensed Knuth-Bendix round makes the frozen orientation confluent; the "
                "50 edges collapse into three addressed higher-coherence shapes."),
            "separator": (
                "The undirected native component partition is unchanged, so confluence of the "
                "orientation does not make the local laws a presentation of the 302 semantic classes."),
            "higher_cell_reading": (
                "The three schemas are candidate 3-cell families filling cup-cup cubes and "
                "cup/cap-rotation prisms; only their frozen bounded instances are established."),
        },
        "scope_guard": (
            "Complete only on the Theory224/225 length-three, degree-at-most-two source ledger. "
            "No unbounded coherence theorem or full planar presentation is claimed."),
        "automatic_promotions": 0,
    })
    checks = {
        "parent_digest_valid": valid_digest(parent),
        "baseline_exactly_reproduced": (
            baseline["critical_two_choice_pairs"] == 1124
            and baseline["joinable_critical_pairs"] == 1066
            and baseline["unjoinable_critical_pairs"] == 58),
        "fifty_unique_licensed_edges": len(critical) == 58 and len(pairs) == 50,
        "three_shape_profile": dict(pair_histogram) == {
            "derived-cup-cup-cube": 16,
            "derived-cup-rotation-prism": 28,
            "derived-cap-rotation-prism": 6,
        },
        "all_completion_edges_strictly_decrease": all(
            measure(row["low"]) < measure(row["high"]) for row in pairs),
        "all_completion_edges_semantically_sound": all(
            evaluated(row["low"]) == evaluated(row["high"]) for row in pairs),
        "one_round_bounded_confluence": complete["unjoinable_critical_pairs"] == 0
            and complete["joinable_critical_pairs"] == complete["critical_two_choice_pairs"] == 1124,
        "exact_edge_increment": complete["oriented_relation_edges"] == baseline["oriented_relation_edges"] + 50,
        "component_partition_unchanged": (
            complete["native_components_on_length_three_histories"]
            == baseline["native_components_on_length_three_histories"] == 788),
        "semantic_kernel_not_presented": complete["fully_recovered_semantic_classes"] == 128 < 302,
        "all_hostile_deletions_detected": all(
            row["unjoinable_critical_pairs"] > 0 and row["semantic_sound"] for row in deletion_rows),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory226-licensed-planar-completion-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory226-planar-completion.json", result)
        write_json(ROOT / "theory226-planar-completion-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "completion": result["derived_completion"],
                      "completed": result["completed_system"],
                      "hostiles": result["hostile_schema_deletions"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
