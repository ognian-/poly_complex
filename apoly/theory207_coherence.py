#!/usr/bin/env python3
"""Local polygraphic saturation and the parabolic action-coherence obstruction."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter, deque
from fractions import Fraction

import theory206_planar as planar
from theory205_diamond_syzygy import IntegralEchelon
from theory205_threecell_receiver import parse_chain
from theory207_common import ROOT, digest, finalize_panel, load, seal, serial_chain, write_json


LOCAL_OPERATIONS = (("L", 3), ("L", 4), ("R", 3), ("R", 4))


def add_scaled(target, source, scalar=Fraction(1)):
    for key, value in source.items():
        candidate = target.get(key, Fraction(0)) + scalar * value
        if candidate:
            target[key] = candidate
        else:
            target.pop(key, None)


def rank(columns):
    basis = IntegralEchelon()
    for index, column in enumerate(columns):
        basis.add(column, index)
    return len(basis.rows)


def local_states(table):
    states, queue = {131}, deque([131])
    while queue:
        source = queue.popleft()
        for operation in LOCAL_OPERATIONS:
            target = table[source, operation][0]
            if target not in states:
                states.add(target)
                queue.append(target)
    return sorted(states)


def contexts(table, lookup, max_length=8):
    states = local_states(table)
    unique = {}
    basis = IntegralEchelon()
    profiles = []
    all_joinable = True
    for length in range(2, max_length + 1):
        branchings = joinable = unjoinable = new_cells = 0
        for word in itertools.product(LOCAL_OPERATIONS, repeat=length):
            steps = planar.rewrite_steps(word)
            for left, right in itertools.combinations(steps, 2):
                left_support = set(range(left[1], left[1] + left[2]))
                right_support = set(range(right[1], right[1] + right[2]))
                if not left_support & right_support:
                    continue
                branchings += 1
                left_normal, left_delta, left_history = planar.branch(word, left)
                right_normal, right_delta, right_history = planar.branch(word, right)
                if (left_normal, left_delta) != (right_normal, right_delta):
                    unjoinable += 1
                    all_joinable = False
                    continue
                joinable += 1
                for source in states:
                    chain = planar.relation_chain(source, left_history, table, lookup)
                    add_scaled(chain, planar.relation_chain(source, right_history, table, lookup), -1)
                    if not chain:
                        continue
                    key = tuple(sorted(chain.items()))
                    if key in unique:
                        continue
                    unique[key] = {"length": length, "source": source}
                    new_cells += 1
                    basis.add(chain, f"critical:{len(unique) - 1}")
        profiles.append({
            "word_length": length, "overlapping_branchings": branchings,
            "joinable": joinable, "unjoinable": unjoinable,
            "new_evaluated_cells": new_cells, "cumulative_cells": len(unique),
            "cumulative_boundary_rank": len(basis.rows),
        })
    return [dict(key) for key in unique], profiles, states, all_joinable


def full_orientation_profile():
    operations = tuple((side, index) for side in ("L", "R") for index in range(5))
    rows = []
    for length in range(3, 6):
        branchings = joinable = unjoinable = 0
        first_failure = None
        for word in itertools.product(operations, repeat=length):
            steps = planar.rewrite_steps(word)
            for left, right in itertools.combinations(steps, 2):
                if not (set(range(left[1], left[1] + left[2])) &
                        set(range(right[1], right[1] + right[2]))):
                    continue
                branchings += 1
                left_normal, left_delta, _ = planar.branch(word, left)
                right_normal, right_delta, _ = planar.branch(word, right)
                if (left_normal, left_delta) == (right_normal, right_delta):
                    joinable += 1
                else:
                    unjoinable += 1
                    if first_failure is None:
                        first_failure = {
                            "word": planar.word_json(word),
                            "left_normal": planar.word_json(left_normal),
                            "left_delta": left_delta,
                            "right_normal": planar.word_json(right_normal),
                            "right_delta": right_delta,
                        }
        rows.append({
            "word_length": length, "branchings": branchings,
            "joinable": joinable, "unjoinable": unjoinable,
            "first_failure": first_failure,
        })
    return rows


def obstruction_functional(columns, sphere):
    basis = IntegralEchelon()
    for index, column in enumerate(columns):
        basis.add(column, f"critical:{index}")
    remainder, _ = basis.reduce(sphere)
    if not remainder:
        raise ValueError("sphere unexpectedly entered the critical span")
    pivot, value = min(remainder.items())
    universe = sorted(set(sphere).union(*(set(column) for column in columns)))
    functional = {}
    for face in universe:
        normal, _ = basis.reduce({face: Fraction(1)})
        coefficient = normal.get(pivot, Fraction(0)) / value
        if coefficient:
            functional[face] = coefficient

    def evaluate(chain):
        return sum(functional.get(face, Fraction(0)) * coefficient
                   for face, coefficient in chain.items())

    return {
        "critical_rank": len(basis.rows),
        "normal_form_remainder": serial_chain(remainder),
        "pivot_face": pivot,
        "functional": serial_chain(functional),
        "functional_support": len(functional),
        "sphere_value": str(evaluate(sphere)),
        "critical_values_zero": all(evaluate(column) == 0 for column in columns),
    }, evaluate


def cellular_profile(planar_packet, sphere):
    relation_columns = [parse_chain(row["boundary"]) for row in planar_packet["relation_cells"]]
    selected = [relation_columns[face] for face in sphere]
    arrow_support = sorted({arrow for column in selected for arrow in column})
    vertices = sorted({vertex for arrow in arrow_support
                       for vertex in (planar_packet["occurrence_arrows"][arrow]["source"],
                                      planar_packet["occurrence_arrows"][arrow]["target"])})
    vertex_index = {vertex: index for index, vertex in enumerate(vertices)}
    arrow_boundaries = []
    for arrow in arrow_support:
        record = planar_packet["occurrence_arrows"][arrow]
        column = {}
        if record["source"] != record["target"]:
            column[vertex_index[record["source"]]] = Fraction(-1)
            column[vertex_index[record["target"]]] = Fraction(1)
        arrow_boundaries.append(column)
    d1_rank, d2_rank = rank(arrow_boundaries), rank(selected)
    total_boundary = {}
    unsigned_boundary = {}
    for face, coefficient in sphere.items():
        add_scaled(total_boundary, relation_columns[face], coefficient)
        add_scaled(unsigned_boundary, relation_columns[face], abs(coefficient))
    deleted = dict(sphere)
    deleted.pop(min(deleted))
    deleted_boundary = {}
    for face, coefficient in deleted.items():
        add_scaled(deleted_boundary, relation_columns[face], coefficient)
    degenerate_faces = [face for face in sphere
                        if len(relation_columns[face]) <
                        len(planar_packet["relation_cells"][face]["lhs"]) +
                        len(planar_packet["relation_cells"][face]["rhs"])]
    return {
        "vertices": len(vertices), "arrows": len(arrow_support), "relation_faces": len(sphere),
        "boundary_ranks": [d1_rank, d2_rank],
        "homology_ranks": [len(vertices) - d1_rank,
                           len(arrow_support) - d1_rank - d2_rank,
                           len(sphere) - d2_rank],
        "signed_boundary_zero": not total_boundary,
        "unsigned_boundary": serial_chain(unsigned_boundary),
        "deleted_face_boundary": serial_chain(deleted_boundary),
        "degenerate_face_count": len(degenerate_faces),
        "regular_CW_sphere": False,
        "regularity_guard": "quadratic/self-loop faces make this a nonregular occurrence CW sphere",
    }


def build(write=False):
    _packet, operations, table, arrows = planar.action_client()
    relations, relation_columns, lookup = planar.relation_registry(operations, table)
    old = load("theory206-planar.json")
    parabolic = load("theory207-parabolic.json")
    stabilization = load("theory207-stabilization.json")
    sphere = parse_chain(old["exceptional_planar_closure"]["closed_planar_sphere"])
    critical_columns, context_profiles, states, local_joinable = contexts(table, lookup, 8)
    obstruction, evaluate = obstruction_functional(critical_columns, sphere)
    cellular = cellular_profile(old, sphere)
    relation_types = Counter(relations[face]["kind"] for face in sphere)
    full_profile = full_orientation_profile()
    result = seal({
        "schema": "Theory207-parabolic-action-coherence-v1",
        "parents": {
            "planar": old["digest"], "parabolic": parabolic["digest"],
            "stabilization": stabilization["digest"],
        },
        "local_A2_orientation": {
            "operations": [list(operation) for operation in LOCAL_OPERATIONS],
            "states": states,
            "termination_measure": (
                "lexicographic (word length, mixed-side inversions, same-side distant inversions); "
                "quadratic/neighbor rules lower length and commuting rules lower inversions"
            ),
            "context_profiles": context_profiles,
            "all_tested_overlapping_branchings_joinable": local_joinable,
            "minimal_overlap_bound": 5,
            "convergent_local_presentation": local_joinable,
        },
        "global_orientation_control": {
            "profiles": full_profile,
            "convergent": not any(row["unjoinable"] for row in full_profile),
            "interpretation": "the naive full-index orientation requires completion rules",
        },
        "exceptional_occurrence_sphere": {
            "chain": serial_chain(sphere),
            "relation_type_profile": dict(sorted(relation_types.items())),
            "cellular_profile": cellular,
            "critical_span_obstruction": obstruction,
        },
        "action_coherence_schema": {
            "name": "TL-A2-parabolic-action-sphere",
            "parameters": ["n", "adjacent slot", "left outside TL factor", "right outside TL factor"],
            "specializations_constructed": parabolic["total_addressed_residues"],
            "diamond_boundary": "the three-face integral fundamental cycle of each 5-state residue",
            "occurrence_template": {
                "faces": 12, "quadratic": 4, "neighbor": 2, "mixed": 6,
                "source": "Theory206 exact TL6 occurrence lift plus tensor-local specialization",
            },
            "completion_effect": [
                {"n": row["n"], "before": row["cube_theta_residual"],
                 "after": row["completed_residual"]}
                for row in stabilization["clients"]
            ],
            "authority": "freely adjoined parameterized action-coherence generator",
        },
        "filler_verdict": {
            "cellular_observer_zero": cellular["signed_boundary_zero"],
            "in_local_critical_confluence_span": obstruction["sphere_value"] == "0",
            "free_action_coherence_cell_can_be_adjoined": True,
            "native_in_base_occurrence_receiver": False,
            "native_in_declared_action_coherent_receiver": True,
            "globular_filler_in_complete_global_TL_presentation": "open",
            "verdict": (
                "the sphere is an exact local action-coherence obstruction and not a missed "
                "bounded-context critical confluence; one typed parabolic generator fills it "
                "only in the explicitly extended receiver"
            ),
        },
        "receiver_lattice": [
            {"receiver": "cube-only", "authority": "native finite incidence", "residual": "size-dependent"},
            {"receiver": "cube-plus-directed-theta", "authority": "native finite incidence", "residual": 1},
            {"receiver": "local-critical-confluence", "authority": "local convergent presentation image", "residual": 1},
            {"receiver": "parabolic-action-coherent", "authority": "declared free schema", "residual": 0},
            {"receiver": "graph-erased-theta", "authority": "hostile direction erasure", "residual": 0},
        ],
        "scope_stop": (
            "No complete global coherent TL presentation is claimed; the full naive orientation "
            "has explicitly recorded unjoinable branchings and needs polygraphic completion."
        ),
    })
    checks = {
        "local_state_orbit_five": states == [126, 128, 129, 130, 131],
        "local_minimal_branchings_join": local_joinable and
            not any(row["unjoinable"] for row in context_profiles),
        "critical_rank_stabilizes_at_43": [row["cumulative_boundary_rank"]
                                             for row in context_profiles] == [0, 24, 43, 43, 43, 43, 43],
        "long_contexts_do_not_fill": obstruction["sphere_value"] == "1",
        "dual_functional_annihilates_critical_span": obstruction["critical_values_zero"],
        "twelve_face_sphere_profile": len(sphere) == 12 and relation_types ==
            {"quadratic": 4, "neighbor": 2, "mixed": 6},
        "cellular_homology_sphere": cellular["homology_ranks"] == [1, 0, 1],
        "sign_and_deletion_hostiles_fire": bool(cellular["unsigned_boundary"]) and
            bool(cellular["deleted_face_boundary"]),
        "global_naive_orientation_not_confluent": any(row["unjoinable"] for row in full_profile),
        "all_196_specializations_addressed":
            result["action_coherence_schema"]["specializations_constructed"] == 196,
        "one_schema_completes_six_clients": all(
            row["before"] == 1 and row["after"] == 0
            for row in result["action_coherence_schema"]["completion_effect"]),
        "base_native_authority_withheld": not result["filler_verdict"]["native_in_base_occurrence_receiver"],
    }
    panel = finalize_panel({
        "schema": "Theory207-parabolic-action-coherence-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory207-coherence.json", result)
        write_json(ROOT / "theory207-coherence-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"], "checks": panel["checks"],
        "context_profiles": result["local_A2_orientation"]["context_profiles"],
        "obstruction": result["exceptional_occurrence_sphere"]["critical_span_obstruction"],
        "verdict": result["filler_verdict"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
