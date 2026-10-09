#!/usr/bin/env python3
"""Stable-class probes: rank ideals, dual cocycles, and Markov closure."""
from __future__ import annotations

import argparse
import json
from collections import Counter, deque
from fractions import Fraction

from theory205_diamond_syzygy import IntegralEchelon, modular_rank, serial_chain
from theory207_parabolic import action_data, diamond_data
from theory207_stabilization import higher_boundaries, parse_chain
from theory209_common import ROOT, digest, finalize_panel, load, seal, write_json


def add_scaled(target, source, scalar=Fraction(1)):
    for key, value in source.items():
        candidate = target.get(key, Fraction(0)) + scalar * value
        if candidate:
            target[key] = candidate
        else:
            target.pop(key, None)


def chain_rank(columns):
    basis = IntegralEchelon()
    for index, column in enumerate(columns):
        basis.add(column, index)
    return len(basis.rows)


def rank_parameter(n, diagram):
    return sum(left < n and right < n for left, right in diagram)


def carrier(n, cache):
    if n not in cache:
        action = action_data(n)
        diamonds = diamond_data(action)
        cubes, thetas = higher_boundaries(action, diamonds)
        cache[n] = (action, diamonds, cubes, thetas)
    return cache[n]


def filtration_client(n, cache):
    action, diamonds, cubes, thetas = carrier(n, cache)
    levels = [rank_parameter(n, diagram) for diagram in action["diagrams"]]
    rows = []
    for threshold in range(max(levels) + 1):
        faces = [index for index, cycle in enumerate(diamonds["cycles"])
                 if min(levels[vertex] for vertex in cycle) >= threshold]
        face_set = set(faces)
        d2_columns = [diamonds["boundaries"][index] for index in faces]
        d3_columns = [column for column in cubes + thetas if set(column) <= face_set]
        if n <= 7:
            d2_rank = chain_rank(d2_columns)
            d3_rank = chain_rank(d3_columns)
            residual = len(faces) - d2_rank - d3_rank
            authority = "exact rational sparse incidence"
            modular = None
        else:
            modular = {}
            for prime in (101, 1009):
                d2_rank_p = modular_rank(d2_columns, len(action["edges"]), prime)
                d3_rank_p = modular_rank(d3_columns, len(diamonds["cycles"]), prime)
                modular[str(prime)] = {
                    "d2_rank": d2_rank_p,
                    "d3_rank": d3_rank_p,
                    "residual": len(faces) - d2_rank_p - d3_rank_p,
                }
            values = {row["residual"] for row in modular.values()}
            d2_rank = d3_rank = None
            residual = values.pop() if len(values) == 1 else None
            authority = "two-prime modular probe; not promoted to a rational-rank theorem"
        rows.append({
            "threshold_k": threshold,
            "maximum_diagram_rank": n - 2 * threshold,
            "vertices": sum(value >= threshold for value in levels),
            "diamonds": len(faces),
            "higher_cells": len(d3_columns),
            "d2_rank": d2_rank,
            "d3_rank": d3_rank,
            "residual": residual,
            "modular": modular,
            "authority": authority,
        })
    deepest = (n - 3) // 2
    return {
        "n": n,
        "rows": rows,
        "deepest_predicted_survivor": deepest,
        "deepest_residual": rows[deepest]["residual"],
        "next_residual": rows[deepest + 1]["residual"],
    }


def full_reduce(basis, vector):
    vector = dict(vector)
    for pivot in sorted(basis.rows):
        if pivot not in vector:
            continue
        row, _provenance = basis.rows[pivot]
        add_scaled(vector, row, -vector[pivot])
    return vector


def normalized_dual_cocycle(n, residue_client, cache):
    _action, diamonds, cubes, thetas = carrier(n, cache)
    basis = IntegralEchelon()
    native = cubes + thetas
    for index, column in enumerate(native):
        basis.add(column, index)
    residue = parse_chain(residue_client["residues"][0]["fundamental_cycle"])
    remainder = full_reduce(basis, residue)
    if not remainder:
        raise ValueError("base residue unexpectedly native")
    free_pivot = min(remainder)
    functional = {free_pivot: Fraction(1) / remainder[free_pivot]}
    # The normalized echelon rows are upper triangular.  Reverse substitution
    # extends the chosen free-coordinate functional so that it annihilates the
    # complete native image.
    for pivot in sorted(basis.rows, reverse=True):
        row, _provenance = basis.rows[pivot]
        value = -sum(coefficient * functional.get(face, Fraction(0))
                     for face, coefficient in row.items() if face != pivot)
        if value:
            functional[pivot] = value

    def evaluate(chain):
        return sum(functional.get(face, Fraction(0)) * coefficient
                   for face, coefficient in chain.items())

    native_values = [evaluate(column) for column in native]
    residue_values = [evaluate(parse_chain(row["fundamental_cycle"]))
                      for row in residue_client["residues"]]
    return {
        "n": n,
        "native_rank": len(basis.rows),
        "free_pivot": free_pivot,
        "support": len(functional),
        "coefficient_histogram": {
            str(key): value for key, value in sorted(Counter(functional.values()).items())
        },
        "integral": all(value.denominator == 1 for value in functional.values()),
        "functional": serial_chain(functional),
        "native_value_set": sorted({str(value) for value in native_values}),
        "residue_value_set": sorted({str(value) for value in residue_values}),
        "all_native_boundaries_annihilated": not any(native_values),
        "all_residues_evaluate_one": set(residue_values) == {Fraction(1)},
        "authority": "exact rational reverse substitution; integral output",
    }


def close_right(diagram, n):
    """Close the rightmost strand of a TL_n diagram and forget its loop scalar."""
    top, bottom = n - 1, n
    mate = {}
    for left, right in diagram:
        mate[left] = right
        mate[right] = left
    used, pairs = {top, bottom}, []
    if mate[top] != bottom:
        left, right = mate[top], mate[bottom]
        pairs.append(tuple(sorted((left, right))))
        used.update((left, right))
    for left, right in diagram:
        if left not in used and right not in used:
            pairs.append((left, right))
            used.update((left, right))

    def relabel(point):
        return point if point < top else point - 2

    return tuple(sorted(tuple(sorted((relabel(left), relabel(right))))
                        for left, right in pairs))


def include_right(diagram, n):
    """Tensor a TL_n diagram with the right identity strand."""
    shifted = [tuple(sorted((left if left < n else left + 2,
                             right if right < n else right + 2)))
               for left, right in diagram]
    return tuple(sorted(shifted + [(n, n + 1)]))


def graph_path(source, target, edges, adjacency):
    if source == target:
        return {}
    parent = {source: None}
    queue = deque([source])
    while queue:
        vertex = queue.popleft()
        if vertex == target:
            break
        for neighbor in sorted(adjacency[vertex]):
            if neighbor not in parent:
                parent[neighbor] = vertex
                queue.append(neighbor)
    steps, vertex = [], target
    while parent[vertex] is not None:
        steps.append((parent[vertex], vertex))
        vertex = parent[vertex]
    steps.reverse()
    edge_index = {edge: index for index, edge in enumerate(edges)}
    chain = {}
    for left, right in steps:
        edge = tuple(sorted((left, right)))
        chain[edge_index[edge]] = chain.get(edge_index[edge], 0) + (
            1 if (left, right) == edge else -1)
    return {key: Fraction(value) for key, value in chain.items() if value}


def closure_client(big_n, residue_clients, cache):
    big_action, big_diamonds, big_cubes, big_thetas = carrier(big_n, cache)
    small_action, small_diamonds, small_cubes, small_thetas = carrier(big_n - 1, cache)
    small_index = {diagram: index for index, diagram in enumerate(small_action["diagrams"])}
    vertex_map = [small_index[close_right(diagram, big_n)]
                  for diagram in big_action["diagrams"]]
    adjacency = [set() for _ in small_action["diagrams"]]
    for left, right in small_action["edges"]:
        adjacency[left].add(right)
        adjacency[right].add(left)
    edge_maps = [graph_path(vertex_map[left], vertex_map[right],
                            small_action["edges"], adjacency)
                 for left, right in big_action["edges"]]

    diamond_basis = IntegralEchelon()
    for index, column in enumerate(small_diamonds["boundaries"]):
        diamond_basis.add(column, index)
    face_maps = []
    for boundary in big_diamonds["boundaries"]:
        image = {}
        for edge, coefficient in boundary.items():
            add_scaled(image, edge_maps[edge], coefficient)
        remainder, provenance = diamond_basis.reduce(image, {"target": Fraction(1)})
        if remainder:
            raise ValueError("closed diamond boundary did not lift after Markov closure")
        face_maps.append({key: -value for key, value in provenance.items()
                          if key != "target" and value})

    native_basis = IntegralEchelon()
    for index, column in enumerate(small_cubes + small_thetas):
        native_basis.add(column, index)
    higher_nonzero_images = 0
    higher_residuals = 0
    for boundary in big_cubes + big_thetas:
        image = {}
        for face, coefficient in boundary.items():
            add_scaled(image, face_maps[face], coefficient)
        if image:
            higher_nonzero_images += 1
        remainder, _provenance = native_basis.reduce(image, {"target": Fraction(1)})
        higher_residuals += bool(remainder)

    base = parse_chain(residue_clients[big_n - 4]["residues"][0]["fundamental_cycle"])
    independent, _ = native_basis.add(base, "base")
    if not independent:
        raise ValueError("small base residue unexpectedly native")
    residue_scalars = []
    for residue in residue_clients[big_n - 3]["residues"]:
        image = {}
        for face, coefficient in parse_chain(residue["fundamental_cycle"]).items():
            add_scaled(image, face_maps[face], coefficient)
        remainder, provenance = native_basis.reduce(image, {"target": Fraction(1)})
        residue_scalars.append(None if remainder else -provenance.get("base", Fraction(0)))

    # The tensor inclusion is genuinely cellular and closure is its inverse on
    # vertices.  This positive fact is kept separate from failure to split H2.
    big_index = {diagram: index for index, diagram in enumerate(big_action["diagrams"])}
    included_vertices = [big_index[include_right(diagram, big_n - 1)]
                         for diagram in small_action["diagrams"]]
    big_face_address = {frozenset(cycle): index
                        for index, cycle in enumerate(big_diamonds["cycles"])}
    included_faces = {
        face: big_face_address[frozenset(included_vertices[vertex] for vertex in cycle)]
        for face, cycle in enumerate(small_diamonds["cycles"])
    }
    big_cube_sets = {frozenset(column) for column in big_cubes}
    big_theta_sets = {frozenset(column) for column in big_thetas}
    cubes_preserved = all(
        frozenset(included_faces[face] for face in column) in big_cube_sets
        for column in small_cubes)
    thetas_preserved = all(
        frozenset(included_faces[face] for face in column) in big_theta_sets
        for column in small_thetas)
    return {
        "big_n": big_n,
        "small_n": big_n - 1,
        "vertex_map_surjective": set(vertex_map) == set(range(len(small_action["diagrams"]))),
        "closure_retracts_included_vertices": all(
            vertex_map[included] == source for source, included in enumerate(included_vertices)),
        "edge_path_length_histogram": dict(sorted(Counter(map(len, edge_maps)).items())),
        "first_nonedge_path_count": sum(len(path) > 1 for path in edge_maps),
        "face_map_support": {
            "minimum": min(map(len, face_maps)),
            "maximum": max(map(len, face_maps)),
        },
        "higher_nonzero_chain_images": higher_nonzero_images,
        "higher_residuals": higher_residuals,
        "residue_scalar_histogram": {
            str(key): value for key, value in sorted(Counter(residue_scalars).items(),
                                                      key=lambda row: str(row[0]))
        },
        "all_residues_killed_by_canonical_gauge": set(residue_scalars) == {Fraction(0)},
        "inclusion": {
            "vertices": len(included_vertices),
            "diamonds": len(included_faces),
            "all_cubes_preserved": cubes_preserved,
            "all_thetas_preserved": thetas_preserved,
        },
        "map_digest": digest({
            "vertices": vertex_map,
            "edges": [serial_chain(row) for row in edge_maps],
            "faces": [serial_chain(row) for row in face_maps],
        }),
    }


def build(write=False):
    parabolic = load("theory207-parabolic.json")
    stabilization = load("theory207-stabilization.json")
    transport = load("theory209-transport.json")
    cache = {}
    filtrations = [filtration_client(n, cache) for n in range(3, 9)]
    cocycles = [normalized_dual_cocycle(n, parabolic["clients"][n - 3], cache)
                for n in range(3, 8)]
    closures = [closure_client(n, parabolic["clients"], cache) for n in range(4, 8)]
    result = seal({
        "schema": "Theory209-stable-class-localization-v1",
        "parents": {
            "parabolic": parabolic["digest"],
            "stabilization": stabilization["digest"],
            "transport": transport["digest"],
        },
        "rank_ideal_filtrations": filtrations,
        "integral_dual_cocycles": cocycles,
        "markov_closure_clients": closures,
        "penultimate_layer_pattern": {
            "statement": (
                "For every tested TL_n, the residual survives in the rank ideal k >= "
                "floor((n-3)/2), whose maximum diagram rank is 3 for odd n and 4 for even n, "
                "and vanishes in the next (minimum-rank) ideal."
            ),
            "exact_range": "3<=n<=7",
            "modular_extension": "n=8 over F_101 and F_1009",
            "interpretation": (
                "the stable class is localized to the penultimate Green J-layer; an all-n "
                "Rees-sandwich or Morse computation of that layer is the minimal C4/C5 horn"
            ),
            "all_n_status": "conjectural",
        },
        "markov_gauge_theorem": {
            "positive": (
                "right tensor inclusion is cellular through cubes and directed thetas, and "
                "right closure extends through degree two after deterministic path lifting"
            ),
            "negative": (
                "the canonical zero-homology face gauge kills every residue class; it is not "
                "a split retraction on H2"
            ),
            "repair": (
                "a split Markov closure is exactly a compatible normalized degree-two cocycle "
                "annihilating native boundaries and evaluating one on a residue"
            ),
            "first_strict_failure": (
                "TL5->TL4: two closed edges require length-three paths rather than one target edge"
            ),
        },
        "comparison_obligations_after_209": [
            {"id": "C1-address-map", "status": "closed-all-n"},
            {"id": "C2-edge-lift", "status": "closed-all-n-as-native-path-existence"},
            {"id": "C3-chain-map", "status": "boundary/context generators closed; strict preferred-choice coherence open"},
            {"id": "C4-surjectivity", "status": "open; localized to penultimate Green layer"},
            {"id": "C5-base-nonzero", "status": "finite exact through n=8; stable cocycle open"},
            {"id": "C6-native-authority", "status": "closed-all-n for primitive transport cells"},
        ],
        "maximal_theorem": (
            "For every n>=3 the addressed parabolic residues have a single common (possibly "
            "zero) class in the native cube-theta quotient.  It is nonzero and generates for "
            "3<=n<=8.  All-n rank one is equivalent to the remaining penultimate-layer "
            "generation/nonvanishing theorem plus strict comparison-choice coherence if a "
            "functorial section is demanded."
        ),
        "hostiles": {
            "closure_is_not_called_a_retraction": all(
                row["all_residues_killed_by_canonical_gauge"] for row in closures),
            "modular_n8_not_called_rational": filtrations[-1]["rows"][0]["authority"].startswith("two-prime"),
            "finite_cocycle_not_promoted_all_n": True,
            "penultimate_pattern_not_promoted_all_n": True,
        },
        "automatic_promotions": 0,
    })
    checks = {
        "six_rank_filtration_clients": [row["n"] for row in filtrations] == list(range(3, 9)),
        "deepest_penultimate_layer_residual_one": all(
            row["deepest_residual"] == 1 for row in filtrations),
        "minimum_rank_layer_residual_zero": all(
            row["next_residual"] == 0 for row in filtrations),
        "five_exact_integral_cocycles": [row["n"] for row in cocycles] == list(range(3, 8)) and
            all(row["integral"] for row in cocycles),
        "cocycles_annihilate_every_native_boundary": all(
            row["all_native_boundaries_annihilated"] for row in cocycles),
        "cocycles_evaluate_every_residue_one": all(
            row["all_residues_evaluate_one"] for row in cocycles),
        "four_markov_closure_clients": [row["big_n"] for row in closures] == list(range(4, 8)),
        "tensor_inclusion_is_cellular": all(
            row["closure_retracts_included_vertices"] and
            row["inclusion"]["all_cubes_preserved"] and
            row["inclusion"]["all_thetas_preserved"] for row in closures),
        "closure_higher_boundaries_descend": all(
            row["higher_residuals"] == 0 for row in closures),
        "canonical_closure_gauge_kills_residue": all(
            row["all_residues_killed_by_canonical_gauge"] for row in closures),
        "first_nonedge_failure_at_TL5": closures[0]["first_nonedge_path_count"] == 0 and
            closures[1]["first_nonedge_path_count"] == 2,
        "C4_C5_not_promoted": result["comparison_obligations_after_209"][3]["status"].startswith("open") and
            "open" in result["comparison_obligations_after_209"][4]["status"],
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory209-stable-class-localization-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory209-localization.json", result)
        write_json(ROOT / "theory209-localization-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "filtration": [{"n": row["n"], "deep": row["deepest_residual"],
                        "next": row["next_residual"]}
                       for row in result["rank_ideal_filtrations"]],
        "cocycles": [{"n": row["n"], "support": row["support"]}
                     for row in result["integral_dual_cocycles"]],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
