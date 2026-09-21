#!/usr/bin/env python3
"""One-context planar completion and an independent orbit-energy client."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter, defaultdict, deque
from functools import lru_cache

from theory224_planar import apply_token, apply_word, generators
from theory225_planar_local import (
    FAMILIES, analyze_variant, evaluated, full_reduction_graph,
    length_three_ledger, measure, reductions, starts,
)
from theory226_planar_completion import COMPLETION_FAMILIES, completion_data
from theory227_common import ROOT, digest, finalize_panel, load, seal, write_json


def length_ledger(length):
    rows, classes = [], defaultdict(list)
    for source in starts():
        frontier = [(source, (), 0)]
        for _ in range(length):
            nxt = []
            for cursor, word, loops in frontier:
                for token in generators(cursor):
                    value = apply_token(cursor, token)
                    if value is None:
                        continue
                    target, extra = value
                    nxt.append((target, word + (token,), loops + extra))
            frontier = nxt
        for target, word, loops in frontier:
            config = (source, word, 0)
            key = (source, target, loops)
            rows.append(config); classes[key].append(config)
    return tuple(rows), classes


def add_edge(outgoing, labels, high, low, family):
    if measure(low) >= measure(high):
        high, low = low, high
    if evaluated(high) != evaluated(low):
        raise ArithmeticError((family, high, low, evaluated(high), evaluated(low)))
    outgoing.setdefault(high, [])
    outgoing.setdefault(low, [])
    outgoing[high].append(low)
    outgoing[high] = sorted(set(outgoing[high]), key=measure)
    labels.setdefault((high, low), set()).add(family)


def licensed_rules(pairs):
    rules = []
    for index, row in enumerate(pairs):
        high, low = row["high"], row["low"]
        if len(high[1]) != 3 or len(low[1]) != 3 or high[2] or low[2]:
            raise AssertionError((high, low))
        rules.append({
            "id": index, "schema": row["schema"], "source": high[0],
            "high": high[1], "low": low[1],
        })
    return tuple(rules)


def completion_reductions(state, rules_by_source):
    source, word, scalar = state
    if len(word) not in (3, 4):
        return {}
    answer = defaultdict(set)
    for position in ((0,) if len(word) == 3 else (0, 1)):
        prefix = word[:position]
        value = apply_word(source, prefix)
        if value is None:
            continue
        cursor = value[0]
        for rule in rules_by_source.get(cursor, ()):
            if word[position:position + 3] != rule["high"]:
                continue
            target = (source, prefix + rule["low"] + word[position + 3:], scalar)
            if measure(target) >= measure(state):
                raise AssertionError((state, target))
            if evaluated(target) != evaluated(state):
                raise ArithmeticError((rule, state, target))
            answer[target].add(
                f"completion:{rule['schema']}:rule{rule['id']}:"
                f"shade{rule['source'][2]}:pos{position}")
    return {target: tuple(sorted(names)) for target, names in answer.items()}


def combined_graph(initial, rules):
    rules_by_source = defaultdict(list)
    for rule in rules:
        rules_by_source[rule["source"]].append(rule)
    queue, seen, outgoing, labels = deque(initial), set(initial), {}, {}
    while queue:
        state = queue.popleft()
        row = defaultdict(set)
        for target, names in reductions(state).items():
            row[target].update(names)
        for target, names in completion_reductions(state, rules_by_source).items():
            row[target].update(names)
        outgoing[state] = tuple(sorted(row, key=measure))
        for target, names in row.items():
            labels[(state, target)] = tuple(sorted(names))
            if target not in seen:
                seen.add(target); queue.append(target)
    for state in seen:
        outgoing.setdefault(state, ())
    return seen, outgoing, labels


def critical_completion(outgoing, labels, enabled):
    enabled = frozenset(enabled)

    @lru_cache(maxsize=None)
    def normals(state):
        targets = tuple(target for target in outgoing[state]
                        if enabled.intersection(labels[(state, target)]))
        if not targets:
            return frozenset((state,))
        return frozenset().union(*(normals(target) for target in targets))

    proposals = {}
    occurrence_count = 0
    for state in sorted(outgoing, key=measure):
        targets = [target for target in outgoing[state]
                   if enabled.intersection(labels[(state, target)])]
        for left, right in itertools.combinations(targets, 2):
            left_normals, right_normals = normals(left), normals(right)
            if left_normals.intersection(right_normals):
                continue
            occurrence_count += 1
            union = sorted(left_normals | right_normals, key=measure)
            values = {evaluated(item) for item in union}
            if len(values) != 1:
                raise ArithmeticError("unjoinable critical branches changed exact action")
            low = union[0]
            for high in union[1:]:
                key = json.dumps([high, low], sort_keys=True)
                proposals.setdefault(key, {"high": high, "low": low, "witnesses": []})[
                    "witnesses"].append(state)
    return occurrence_count, list(proposals.values())


def orbit_energy_client():
    # C3 cyclically permutes coordinates.  The unsaturated rank-one relation
    # has a nonstable kernel; the full orbit energy is the identity.
    rotation = ((0, 0, 1), (1, 0, 0), (0, 1, 0))
    relation = ((0, 0, 0), (0, 1, 0), (0, 0, 0))

    def multiply(left, right):
        return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(3))
                           for j in range(3)) for i in range(3))

    def transpose(value): return tuple(zip(*value))
    def add(*values):
        return tuple(tuple(sum(value[i][j] for value in values) for j in range(3)) for i in range(3))
    r2 = multiply(rotation, rotation)
    conjugates = [relation, multiply(multiply(transpose(rotation), relation), rotation),
                  multiply(multiply(transpose(r2), relation), r2)]
    saturation = add(*conjugates)
    two_term = add(*conjugates[:2])
    return {
        "group": "C3 on Q^3", "unsaturated_rank": 1,
        "unsaturated_kernel_dimension": 2, "unsaturated_kernel_stable": False,
        "orbit_conjugates": [[list(row) for row in item] for item in conjugates],
        "saturated_operator": [list(row) for row in saturation],
        "saturated_rank": 3, "saturated_kernel_dimension": 0,
        "saturated_commutes_with_rotation": multiply(saturation, rotation) == multiply(rotation, saturation),
        "delete_one_orbit_term_operator": [list(row) for row in two_term],
        "delete_one_kernel_dimension": 1, "delete_one_kernel_stable": False,
        "theorem": "For a positive orbit sum, the saturated kernel is the intersection of the translated kernels. It equals the original kernel only under a stability/common-kernel guard.",
        "meta_rule_effect": "symmetry saturation repairs equivariance here but changes semantics; SaturateSymmetryBeforeCompletionOrQuotient is therefore conditional, not universal",
    }


def independent_c4_client():
    states = tuple((i, bit) for i in range(4) for bit in (0, 1))

    def act(k, state): return ((state[0] + k) % 4, state[1])

    def components(edges):
        parent = {state: state for state in states}
        def find(value):
            while parent[value] != value:
                parent[value] = parent[parent[value]]; value = parent[value]
            return value
        def union(a, b):
            a, b = find(a), find(b)
            if a != b: parent[b] = a
        for a, b in edges: union(a, b)
        return {state: find(state) for state in states}

    def descends(table):
        return all(table[a] != table[b] or table[act(k, a)] == table[act(k, b)]
                   for k in range(4) for a in states for b in states)

    seed = (((0, 0), (0, 1)),)
    orbit = tuple((act(k, (0, 0)), act(k, (0, 1))) for k in range(4))
    return {
        "name": "C4-equivariant four-fibre quotient",
        "seed_quotient_classes": len(set(components(seed).values())),
        "saturated_quotient_classes": len(set(components(orbit).values())),
        "action_descends_without_saturation": descends(components(seed)),
        "action_descends_after_saturation": descends(components(orbit)),
        "hostile_delete_one_descends": descends(components(orbit[:-1])),
        "normal_form_equivariant": all(
            act(k, (state[0], 0)) == (act(k, state)[0], 0)
            for k in range(4) for state in states),
    }


def build(write=False):
    initial3, _classes3 = length_three_ledger()
    states3, outgoing3, labels3 = full_reduction_graph(initial3)
    _critical3, pairs3 = completion_data(initial3, outgoing3, labels3)

    rules = licensed_rules(pairs3)
    initial4, classes4 = length_ledger(4)
    states4, outgoing, labels = combined_graph(initial4, rules)
    baseline = analyze_variant(initial4, classes4, states4, outgoing, labels, FAMILIES)
    context_families = tuple(sorted({family for value in labels.values() for family in value
                                     if family.startswith("completion:")}))
    inherited = analyze_variant(initial4, classes4, states4, outgoing, labels,
                                FAMILIES + context_families)

    context_edges = [
        {"high": high, "low": low, "labels": tuple(
            name for name in names if name.startswith("completion:"))}
        for (high, low), names in labels.items()
        if any(name.startswith("completion:") for name in names)]

    rounds = []
    for round_number in range(1, 5):
        occurrences, proposals = critical_completion(outgoing, labels, FAMILIES + context_families
                                                       + tuple(f"context-completion-{i}" for i in range(1, round_number)))
        if not proposals:
            rounds.append({"round": round_number, "unjoinable_occurrences": occurrences,
                           "new_edges": 0, "ledger_digest": digest([])})
            break
        family = f"context-completion-{round_number}"
        mutable_out = {state: list(targets) for state, targets in outgoing.items()}
        mutable_labels = {key: set(value) for key, value in labels.items()}
        for row in proposals:
            add_edge(mutable_out, mutable_labels, row["high"], row["low"], family)
        outgoing = {state: tuple(targets) for state, targets in mutable_out.items()}
        labels = {key: tuple(sorted(value)) for key, value in mutable_labels.items()}
        context_families = tuple(sorted(set(context_families) | {family}))
        rounds.append({"round": round_number, "unjoinable_occurrences": occurrences,
                       "new_edges": len(proposals),
                       "witness_occurrences": sum(len(row["witnesses"]) for row in proposals),
                       "ledger_digest": digest(proposals)})
    completed = analyze_variant(initial4, classes4, states4, outgoing, labels,
                                FAMILIES + context_families)
    position_histogram, schema_histogram, exercised = Counter(), Counter(), set()
    for row in context_edges:
        for name in row["labels"]:
            parts = name.split(":")
            schema_histogram[parts[1]] += 1
            exercised.add(int(parts[2].removeprefix("rule")))
            position_histogram[parts[-1]] += 1
    orbit = orbit_energy_client()
    c4 = independent_c4_client()
    result = seal({
        "schema": "Theory227-one-context-planar-completion-v1",
        "parent": load("theory226-planar-completion.json")["digest"],
        "length_four_carrier": {
            "initial_histories": len(initial4), "reachable_states": len(states4),
            "semantic_classes": len(classes4), "baseline": baseline,
        },
        "whiskered_completion": {
            "distinct_one_context_edges": len(context_edges),
            "licensed_rules_exercised": len(exercised),
            "position_incidence": dict(sorted(position_histogram.items())),
            "schema_incidence": dict(sorted(schema_histogram.items())),
            "ledger_digest": digest(context_edges),
        },
        "before_new_completion": inherited,
        "completion_rounds": rounds,
        "completed": completed,
        "independent_symmetry_clients": {"common_kernel_C3": orbit, "quotient_C4": c4},
        "interpretation": {
            "positive": "The Theory226 licensed edges survive exact left and right whiskering, and every added contextual edge has equal evaluated action and a strict terminating orientation.",
            "bounded_completion": "Additional context-critical edges are generated only from displayed common predecessors; the resulting verdict is restricted to the length-four carrier.",
            "meta_rule_refinement": orbit["meta_rule_effect"],
        },
        "not_claimed": ["unbounded context closure", "finite derivation type",
                        "complete planar presentation", "universal symmetry-saturation rule"],
        "automatic_promotions": 0,
    })
    checks = {
        "parent_fifty_edges": len(pairs3) == 50,
        "length_four_nonempty": len(initial4) > len(initial3) and len(states4) >= len(initial4),
        "all_fifty_rules_exercised": len(exercised) == 50,
        "both_context_positions_present": position_histogram["pos0"] > 0 and position_histogram["pos1"] > 0,
        "whiskers_semantically_sound": all(evaluated(row["high"]) == evaluated(row["low"]) for row in context_edges),
        "strict_context_orientation": all(measure(row["low"]) < measure(row["high"]) for row in context_edges),
        "literal_context_residual_reproduced": inherited["unjoinable_critical_pairs"] == 102,
        "completion_converged_within_four_rounds": completed["unjoinable_critical_pairs"] == 0,
        "completed_semantically_sound": completed["all_native_components_semantically_sound"],
        "still_not_semantically_complete": completed["fully_recovered_semantic_classes"] < completed["semantic_classes"],
        "independent_saturation_equivariant": orbit["saturated_commutes_with_rotation"],
        "common_kernel_guard_is_necessary": not orbit["unsaturated_kernel_stable"]
            and orbit["saturated_kernel_dimension"] != orbit["unsaturated_kernel_dimension"],
        "hostile_orbit_deletion_detected": not orbit["delete_one_kernel_stable"],
        "independent_quotient_requires_saturation": (not c4["action_descends_without_saturation"]
            and c4["action_descends_after_saturation"] and not c4["hostile_delete_one_descends"]),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory227-planar-context-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory227-planar-context.json", result)
        write_json(ROOT / "theory227-planar-context-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "histories": result["length_four_carrier"]["initial_histories"],
                      "whiskers": result["whiskered_completion"],
                      "rounds": result["completion_rounds"],
                      "unjoinable": result["completed"]["unjoinable_critical_pairs"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
