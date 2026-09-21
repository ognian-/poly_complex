#!/usr/bin/env python3
"""Guarded cup--cap history 2-complex and annular truncation.

This is deliberately a finite, addressed precursor to a tube category.  It
adds upward histories and explicit 2-cells, but does not identify the result
with a subfactor standard invariant or an analytic tube algebra.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict, deque

from theory221_fuss_partition import even_noncrossing_partitions
from theory221_planar import cap, cup, rotate
from theory223_common import ROOT, canonical, finalize_panel, load, seal, write_json


def state(n, partition, shade):
    return (n, partition, shade)


def carrier(max_n=3):
    states = [state(n, partition, shade) for n in range(max_n + 1)
              for partition in even_noncrossing_partitions(n) for shade in (0, 1)]
    edges = {}; outgoing = defaultdict(list)

    def add(kind, source, target, **data):
        identifier = f"e{len(edges)}"
        edges[identifier] = {"kind": kind, "source": source, "target": target, **data}
        outgoing[source].append(identifier)

    for source in states:
        n, partition, shade = source
        if n < max_n:
            for slot in range(2 * n + 1):
                add("cup", source, state(n + 1, cup(partition, slot), shade),
                    slot=slot, boundary_color=(shade + slot) % 2)
        if n:
            for slot in range(2 * n - 1):
                lowered, loops = cap(partition, slot)
                add("cap", source, state(n - 1, lowered, shade), slot=slot, loops=loops,
                    boundary_color=(shade + slot) % 2)
            add("rotation", source, state(n, rotate(partition, 1), 1 - shade), shift=1)
    return states, edges, outgoing


def cancellation_cells(states, edges, outgoing):
    cells = []
    for source in states:
        for first_id in outgoing[source]:
            first = edges[first_id]
            if first["kind"] != "cup": continue
            matches = []
            for second_id in outgoing[first["target"]]:
                second = edges[second_id]
                if (second["kind"] == "cap" and second["slot"] == first["slot"]
                        and second["target"] == source and second["loops"] == 1):
                    matches.append(second_id)
            if len(matches) != 1:
                raise ArithmeticError((source, first_id, matches))
            cells.append({"kind": "cup-cap-cancellation", "source": source, "target": source,
                          "boundary_path": [first_id, matches[0]], "comparison": "delta*identity",
                          "loop_power": 1, "slot": first["slot"],
                          "boundary_color": first["boundary_color"]})
    return cells


def rotation_cells(states, edges, outgoing):
    by_source = {source: next((edge for edge in outgoing[source]
                              if edges[edge]["kind"] == "rotation"), None)
                 for source in states}
    cells = []
    for source in states:
        n = source[0]
        if not n: continue
        path = []; cursor = source
        for _ in range(2 * n):
            edge = by_source[cursor]
            if edge is None: raise ArithmeticError(cursor)
            path.append(edge); cursor = edges[edge]["target"]
        if cursor != source: raise ArithmeticError((source, cursor))
        cells.append({"kind": "rotation-period", "source": source, "target": source,
                      "boundary_path": path, "comparison": "identity", "period": 2 * n})
    return cells


def strongly_connected(states, edges, kinds):
    adjacency = {item: [] for item in states}; reverse = {item: [] for item in states}
    for edge in edges.values():
        if edge["kind"] not in kinds: continue
        adjacency[edge["source"]].append(edge["target"])
        reverse[edge["target"]].append(edge["source"])
    visited = set(); order = []
    def visit(node):
        if node in visited: return
        visited.add(node)
        for target in adjacency[node]: visit(target)
        order.append(node)
    for node in states: visit(node)
    visited.clear(); components = []
    def collect(node, component):
        if node in visited: return
        visited.add(node); component.append(node)
        for target in reverse[node]: collect(target, component)
    for node in reversed(order):
        if node not in visited:
            component = []; collect(node, component); components.append(component)
    return components


def weakly_connected(states, edges, kinds):
    adjacency = {item: [] for item in states}
    for edge in edges.values():
        if edge["kind"] not in kinds: continue
        adjacency[edge["source"]].append(edge["target"])
        adjacency[edge["target"]].append(edge["source"])
    visited = set(); components = []
    for source in states:
        if source in visited: continue
        component = []; queue = deque([source]); visited.add(source)
        while queue:
            item = queue.popleft(); component.append(item)
            for target in adjacency[item]:
                if target not in visited: visited.add(target); queue.append(target)
        components.append(component)
    return components


def enumerate_histories(states, edges, outgoing, max_length=4):
    counts = Counter(); normal_forms = set(); cancellation_count = 0
    for source in states:
        queue = deque([(source, (), (), 0)])
        while queue:
            cursor, raw, reduced, loops = queue.popleft()
            if raw:
                counts[len(raw)] += 1
                normal_forms.add((canonical(source), canonical(cursor), reduced, loops))
            if len(raw) == max_length: continue
            for edge_id in outgoing[cursor]:
                edge = edges[edge_id]; next_reduced = list(reduced); next_loops = loops
                if next_reduced:
                    previous = edges[next_reduced[-1]]
                    if (previous["kind"] == "cup" and edge["kind"] == "cap"
                            and previous["slot"] == edge["slot"]
                            and edge["target"] == previous["source"] and edge["loops"] == 1):
                        next_reduced.pop(); next_loops += 1; cancellation_count += 1
                    else:
                        next_reduced.append(edge_id)
                else:
                    next_reduced.append(edge_id)
                queue.append((edge["target"], raw + (edge_id,), tuple(next_reduced), next_loops))
    return {"raw_by_length": dict(sorted(counts.items())),
            "normal_form_count": len(normal_forms),
            "rewrite_applications": cancellation_count,
            "max_length": max_length}


def build(write=False):
    parent = load("theory222-tube.json")
    states, edges, outgoing = carrier()
    cancellation = cancellation_cells(states, edges, outgoing)
    rotations = rotation_cells(states, edges, outgoing)
    cells = cancellation + rotations
    caps_only = strongly_connected(states, edges, {"cap"})
    bidirectional = strongly_connected(states, edges, {"cup", "cap", "rotation"})
    weak = weakly_connected(states, edges, {"cup", "cap", "rotation"})
    histories = enumerate_histories(states, edges, outgoing)
    erased = defaultdict(list)
    for identifier, edge in edges.items():
        erased[(canonical(edge["source"]), canonical(edge["target"]), edge["kind"])].append(identifier)
    collisions = [ids for ids in erased.values() if len(ids) > 1]
    result = seal({
        "schema": "Theory223-guarded-annular-history-2-complex-v1",
        "parent": parent["digest"],
        "bound": {"maximum_degree": 3, "maximum_enumerated_history_length": 4},
        "cells": {
            "zero_states": len(states),
            "one_occurrences": len(edges),
            "one_kind_histogram": dict(Counter(edge["kind"] for edge in edges.values())),
            "two_relations": len(cells),
            "two_kind_histogram": dict(Counter(cell["kind"] for cell in cells)),
        },
        "shading": (
            "Objects carry a root shade. Cups and caps preserve it while one-step rotation "
            "reverses it; every operation also records the addressed boundary color."),
        "two_cell_laws": {
            "cup_cap": "cap_s after cup_s equals one loop times identity",
            "rotation": "the 2n-fold one-step rotation equals identity in degree n",
            "source_target_checks": all(cell["source"] == cell["target"] for cell in cells),
        },
        "history_normalization": histories,
        "strong_components": {
            "cap_only_count": len(caps_only),
            "bidirectional_count": len(bidirectional),
            "bidirectional_size_histogram": {str(key): value for key, value in
                                                sorted(Counter(map(len, bidirectional)).items())},
            "underlying_weak_count": len(weak),
            "underlying_weak_size_histogram": {str(key): value for key, value in
                                                 sorted(Counter(map(len, weak)).items())},
        },
        "infinite_history_witness": (
            "At degree zero, (cup_0;cap_0)^k gives infinitely many addressed histories. "
            "The cancellation 2-cell evaluates it as delta^k identity, but a finite path set "
            "requires linearization/specialization or a length filtration."),
        "occurrence_erasure_hostile": {
            "colliding_erased_edge_classes": len(collisions),
            "maximum_multiplicity": max(map(len, collisions), default=0),
            "consequence": "slot and boundary-color occurrences cannot be erased before quotienting",
        },
        "constructed": "finite shaded, addressed history 2-complex with a terminating immediate-cancellation rewrite",
        "not_constructed": ["all planar isotopy relations", "standard invariant",
                            "positive Markov trace", "tube algebra", "analytic L2 completion"],
        "authority": "exact bounded construction and all-degree infinite-history witness",
        "automatic_promotions": 0,
    })
    checks = {
        "thirty_four_shaded_states": len(states) == 34,
        "all_occurrences_addressed": all(edge.get("slot") is not None
                                           or edge["kind"] == "rotation" for edge in edges.values()),
        "cancellation_cell_for_every_cup": len(cancellation)
            == sum(edge["kind"] == "cup" for edge in edges.values()),
        "rotation_cell_for_every_positive_state": len(rotations)
            == sum(source[0] > 0 for source in states),
        "all_two_cell_boundaries_parallel": result["two_cell_laws"]["source_target_checks"],
        "upward_histories_create_cycles": len(bidirectional) < len(caps_only),
        "normalizer_exercised": histories["rewrite_applications"] > 0,
        "occurrence_erasure_detected": result["occurrence_erasure_hostile"]["colliding_erased_edge_classes"] > 0,
        "tube_not_claimed": "tube algebra" in result["not_constructed"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory223-annular-history-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory223-annular.json", result)
        write_json(ROOT / "theory223-annular-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "cells": result["cells"],
                      "components": result["strong_components"],
                      "histories": result["history_normalization"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
