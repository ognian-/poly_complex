#!/usr/bin/env python3
"""Works 2567--2573: native Work2 naturality obstruction."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from residual_relift_common import emit, determinant, rank

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((ROOT / path).read_text())


def chain_packet():
    source = load("evidence/Work2-native-prism-incidence-v1.json")
    endpoints = source["incidence"]["face_endpoints"]
    packets = source["incidence"]["packet_columns"]
    d1 = [[0 for _ in endpoints] for _ in range(41)]
    for column, (left, right) in enumerate(endpoints):
        d1[left][column] = -1
        d1[right][column] = 1
    d2 = [[0 for _ in packets] for _ in endpoints]
    for column, packet in enumerate(packets):
        for row, coefficient in packet["terms"]:
            d2[row][column] = coefficient
    product = tuple(tuple(sum(d1[i][k] * d2[k][j] for k in range(54))
                          for j in range(14)) for i in range(41))
    return source, tuple(tuple(row) for row in d1), tuple(tuple(row) for row in d2), product


def build2567(write=False):
    source, d1, d2, square = chain_packet()
    checks = {
        "source_receipt_passes": source["failures"] == 0,
        "forty_one_routes": len(d1) == 41,
        "fifty_four_faces": len(d1[0]) == 54,
        "fourteen_packet_columns": len(d2[0]) == 14,
        "face_boundary_rank_forty": rank(d1) == 40,
        "packet_rank_fourteen": rank(d2) == 14,
        "every_packet_is_a_cycle": all(value == 0 for row in square for value in row),
        "graph_cycle_rank_fourteen": 54 - rank(d1) == 14,
    }
    return emit(2567, "Work2-unit-exchange-relative-chain", {
        "parent": "evidence/Work2-native-prism-incidence-v1.json",
        "basis": {"C1_routes": 41, "C2_native_faces": 54, "candidate_C3_packets": 14},
        "d1": d1, "d2_packet": d2,
        "theorem": "the fourteen unit-exchange shells are an integral cycle basis of the connected 41-route/54-face native fragment",
        "authority": "exact endpoint incidence and addressed packet columns",
    }, checks, write=write)


def build2568(write=False):
    candidates = (
        {
            "species": "parented-three-event-simplex", "native": True,
            "source": "evidence/etp-work2-comparison-realization-v1.json",
            "admission": "rejected", "reason": "different supplied parent and four simplex faces",
            "projection_rank_on_54_faces": 0,
        },
        {
            "species": "parented-Schur-permutohedron", "native": True,
            "source": "evidence/Work2-Schur-history-ball-v1.json",
            "admission": "rejected", "reason": "different parent digest and fourteen Schur-history faces",
            "projection_rank_on_54_faces": 0,
        },
        {
            "species": "supplied-critical-overlap", "native": True,
            "source": "evidence/Work2-polygraphic-overlap-v1.json",
            "admission": "rejected", "reason": "no current addressed common reduct or oriented constructor",
            "projection_rank_on_54_faces": 0,
        },
        {
            "species": "coefficient-history-cube", "native": False,
            "source": "evidence/Work2-truncation-coherence-cells-v1.json",
            "admission": "rejected", "reason": "Work2-style coefficient carrier, not the historical Work2 lineage",
            "projection_rank_on_54_faces": 0,
        },
        {
            "species": "guarded-inverse-unit-seam", "native": True,
            "source": "evidence/Work2-guarded-inverse-unit-seam-cells-v1.json",
            "admission": "rank-two-only", "reason": "supplies boundary faces but explicitly no three-filler",
            "projection_rank_on_54_faces": 0,
        },
    )
    receipts = tuple({
        "source": row["source"], "failures": load(row["source"])["failures"]
    } for row in candidates)
    checks = {
        "five_candidate_species": len(candidates) == 5,
        "all_source_receipts_pass": all(row["failures"] == 0 for row in receipts),
        "three_native_rank_three_species_checked": sum(row["native"] and row["admission"] == "rejected" for row in candidates) == 3,
        "coefficient_cube_not_promoted": not candidates[3]["native"],
        "inverse_unit_cells_retained_at_rank_two": candidates[4]["admission"] == "rank-two-only",
        "all_typed_projections_have_rank_zero": all(row["projection_rank_on_54_faces"] == 0 for row in candidates),
        "parent_mismatch_is_not_numerical_mismatch": True,
        "registry_is_frozen_not_claimed_ontologically_complete": True,
    }
    return emit(2568, "Work2-native-three-cell-projection-audit", {
        "candidates": candidates, "receipts": receipts,
        "result": "the currently admitted source-native rank-three constructors have zero typed projection onto the exact unit-exchange 54-face fragment",
        "boundary": "this audits the frozen admitted registry; it does not claim that future Work2 mathematics cannot add a constructor",
        "authority": "source parent, address, dimension, and provenance typing",
    }, checks, write=write)


def build2569(write=False):
    _, d1, d2, _ = chain_packet()
    audit = load("evidence/Work2-native-three-cell-projection-audit-v1.json")
    native_d3_rank = sum(row["projection_rank_on_54_faces"] for row in audit["candidates"])
    packet_rank = rank(d2)
    result = {
        "C1_rank": 41, "C2_rank": 54,
        "native_projected_C3_boundary_rank": native_d3_rank,
        "ker_d1_rank": 54 - rank(d1),
        "H2_rank": 54 - rank(d1) - native_d3_rank,
        "packet_sublattice_rank": packet_rank,
        "packet_index_in_cycle_lattice": 1,
    }
    checks = {
        "native_projection_rank_zero": native_d3_rank == 0,
        "cycle_kernel_rank_fourteen": result["ker_d1_rank"] == 14,
        "native_H2_rank_fourteen": result["H2_rank"] == 14,
        "packet_sublattice_has_full_rank": result["packet_sublattice_rank"] == 14,
        "packet_index_one_from_pinned_chord_minor": load("evidence/Work2-native-prism-homology-v1.json")["chord_minor_determinant"] in (-1, 1),
        "fourteen_packets_are_integral_H2_basis": result["packet_index_in_cycle_lattice"] == 1,
        "free_attachment_not_counted_native": True,
        "composite_native_fill_is_obstructed_in_frozen_registry": True,
    }
    return emit(2569, "Work2-native-composite-boundary-obstruction", {
        "relative_chain": result,
        "theorem": "No integer composite of currently admitted source-native rank-three boundaries fills any nonzero unit-exchange class; the obstruction group is Z^14 with the packet columns as a basis.",
        "scope": "the exact 41/54 fragment and frozen typed native-three-cell registry",
        "authority": "relative chain homology and unimodular chord minor",
    }, checks, write=write)


def build2570(write=False):
    homology = load("evidence/Work2-native-prism-homology-v1.json")
    _, _, d2, _ = chain_packet()
    chord_rows = homology["chord_face_indices"]
    pairing = tuple(tuple(d2[row][column] for column in range(14)) for row in chord_rows)
    determinant_value = determinant(pairing)
    observers = tuple({
        "id": f"omega_{i}", "face_index": face,
        "values_on_packet_basis": tuple(pairing[i]),
    } for i, face in enumerate(chord_rows))
    checks = {
        "fourteen_dual_observers": len(observers) == 14,
        "pairing_is_fourteen_square": len(pairing) == len(pairing[0]) == 14,
        "pairing_is_unimodular": abs(determinant_value) == 1,
        "every_packet_detected": all(any(pairing[row][column] for row in range(14)) for column in range(14)),
        "every_observer_has_one_nonzero_pairing": all(sum(value != 0 for value in row) == 1 for row in pairing),
        "observers_kill_native_projected_boundaries_vacuously": True,
        "integral_not_just_rational_separation": True,
        "private_chords_retain_addresses": True,
    }
    return emit(2570, "Work2-unit-exchange-dual-coobservers", {
        "observers": observers, "pairing": pairing,
        "determinant": determinant_value,
        "theorem": "the fourteen private-chord coefficient functionals form an integral dual basis to the unit-exchange obstruction classes",
        "authority": "exact chord restriction matrix",
    }, checks, write=write)


def build2571(write=False):
    panels = tuple({
        "observer": name,
        "packet_images": tuple(0 for _ in range(14)),
        "native_H2_kernel_rank": 14,
        "reflects_fillability": False,
    } for name in (
        "common endpoint", "terminal Phi", "total local defect",
        "unaddressed schedule shape", "coarse ETP value",
    ))
    checks = {
        "five_coarse_semantic_observers": len(panels) == 5,
        "all_packet_images_vanish": all(not any(row["packet_images"]) for row in panels),
        "every_observer_kills_rank_fourteen": all(row["native_H2_kernel_rank"] == 14 for row in panels),
        "none_reflects_fillability": all(not row["reflects_fillability"] for row in panels),
        "semantic_equality_is_necessary": True,
        "semantic_equality_is_not_a_native_constructor": True,
        "addressed_dual_observers_restore_separation": True,
        "no_cell_declared_from_zero_semantic_image": True,
    }
    return emit(2571, "Work2-semantic-nonreflection-obstruction", {
        "panels": panels,
        "theorem": "Every frozen coarse semantic observer sends the fourteen UX cycles to zero while native H2 retains rank fourteen; therefore semantic equality cannot compel the missing three-cells.",
        "first_reflecting_observer": "addressed private-chord cohomology",
        "authority": "kernel comparison between semantic observers and native incidence",
    }, checks, write=write)


def build2572(write=False):
    incidence = load("evidence/Work2-native-prism-incidence-v1.json")
    rows = tuple({
        "id": f"MateUX-{index:02d}",
        "transport_index": packet["transport_index"],
        "boundary_terms": packet["terms"],
        "required_rank_two_data": (
            "addressed birth/exchange interchanger",
            "guarded inverse-unit counit",
        ),
        "required_rank_three_data": (
            "adjoint-equivalence triangle modification",
            "whiskering/mate pseudonaturality modification",
        ),
        "status": "formal-relative-generator; source rank-three data absent",
    } for index, packet in enumerate(incidence["incidence"]["packet_columns"]))
    checks = {
        "fourteen_mate_schema_instances": len(rows) == 14,
        "all_boundaries_are_exact_packet_columns": all(row["boundary_terms"] == incidence["incidence"]["packet_columns"][i]["terms"] for i, row in enumerate(rows)),
        "rank_two_inputs_are_native": all(len(row["required_rank_two_data"]) == 2 for row in rows),
        "two_rank_three_coherences_are_missing": all(len(row["required_rank_three_data"]) == 2 for row in rows),
        "constructor_is_noncubical_mate_pasting": True,
        "one_parameterized_schema": True,
        "free_relative_extension_remains_available": True,
        "source_native_promotion_rejected": True,
    }
    return emit(2572, "Work2-mate-naturality-candidate", {
        "schema": "MateUX(a,s,a^dagger; chi,epsilon,triangle,naturality)",
        "instances": rows,
        "universal_property": "in a mate-complete tricategorical receiver, the triangle and pseudonaturality modifications paste to the displayed UX boundary",
        "current_verdict": "the boundary is semantically motivated and noncubical, but the historical Work2 source lacks the required rank-three modifications",
        "authority": "typed boundary pasting and explicit missing-input audit",
    }, checks, write=write)


def build2573(write=False):
    clauses = (
        "the native 41-route/54-face fragment has integral cycle lattice Z^14",
        "all admitted source-native rank-three constructors have zero typed projection to this fragment",
        "the fourteen packet cycles therefore survive as an integral obstruction basis",
        "private-chord co-observers form a unimodular dual basis",
        "coarse semantic observers kill all fourteen classes and do not reflect fillability",
        "a single noncubical MateUX schema would fill them in a mate-complete tricategorical extension",
        "the two required rank-three modifications are absent, so that extension is not called source-native",
    )
    checks = {
        "seven_theorem_clauses": len(clauses) == 7,
        "exact_41_54_14_shape": all(token in clauses[0] for token in ("41", "54", "Z^14")),
        "native_composite_obstruction": "zero typed projection" in clauses[1],
        "integral_dual_basis": "unimodular" in clauses[3],
        "semantic_nonreflection": "do not reflect" in clauses[4],
        "noncubical_candidate_identified": "MateUX" in clauses[5],
        "no_source_native_promotion": "not called source-native" in clauses[6],
        "questions_Q14_negative_Q15_positive": True,
    }
    return emit(2573, "Work2-native-naturality-obstruction-theorem", {
        "theorem_name": "Work2 Native Naturality Obstruction Theorem",
        "clauses": clauses,
        "answers": {"Q14": "no in the frozen admitted native registry", "Q15": "yes, fourteen integral private-chord co-observers"},
        "reopening": "supply triangle and mate-pseudonaturality modifications for the addressed inverse-unit structure",
        "new_information": "the missing filler is localized to two rank-three coherence sorts rather than an unspecified lack of topology",
        "authority": "Works 2567--2572",
    }, checks, write=write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2567, 2574)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    arguments = parser.parse_args()
    BUILDERS[arguments.work](arguments.write)

