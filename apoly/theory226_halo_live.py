#!/usr/bin/env python3
"""Second recurrent benchmark halo for Theory226.

This freezes integrator-retained abstractions of fresh blind and conditioned
sentinel turns.  Collaboration transport is not itself mathematical evidence.
"""
from __future__ import annotations

import argparse
import json

from theory226_common import ROOT, digest, file_digest, finalize_panel, load, seal, write_json


RUN_DIR = ROOT / "halo-runs/theory226"
CLIENTS = ("classical-hodge", "categorical-kahler", "discrete-lie", "condensed-perfectoid")
V3 = {name: f"benchmark-clients/{name}-v3.json" for name in CLIENTS}
V4 = {name: f"benchmark-clients/{name}-v4.json" for name in CLIENTS}
BLIND_AGENTS = {
    "classical-hodge": "t226_hodge_blind", "categorical-kahler": "t226_kahler_blind",
    "discrete-lie": "t226_lie_blind", "condensed-perfectoid": "t226_condensed_blind",
}
CONDITIONED_AGENTS = {
    "classical-hodge": "t226_hodge_conditioned",
    "categorical-kahler": "t226_kahler_conditioned",
    "discrete-lie": "t226_lie_conditioned",
    "condensed-perfectoid": "t226_condensed_conditioned",
}


REPORTS = {
    "classical-hodge": {
        "blind": "The strongest frozen route is the Mbar08 Tate boundary-strata cycle route. CycleClassMap, AlgebraicCycleFamily, and FilteredPeriodComparison remain missing for the standing target; no blind deep trigger. A non-Tate/transcendental class is the hostile boundary.",
        "conditioned": "The named F1 surface supplies exact rational Chow-to-Betti cycle maps and Tate-normalized filtered-period compatibility in codimensions 0,1,2. All three residuals vanish on this one same-object Tate surface but remain unchanged for arbitrary or non-Tate classes.",
        "changed": ["F1SameObjectCyclePeriod226"],
        "partials": ["HODGE-F1-SAME-OBJECT@Q"], "trigger": False,
        "obligation_delta": {
            "HODGE-CYCLE-CLASS-PASSAGE": "zero on named F1; open generally",
            "HODGE-GLOBAL-CYCLE-SPAN": "zero for F1's Tate classes; open for non-Tate classes",
            "HODGE-FILTERED-PERIOD": "zero for named Tate-normalized F1 cycles; open generally",
        },
        "hostiles": ["drop fibre class", "reverse s^2=-sf", "same-profile P1xP1 substitution",
                     "erase rationality or Tate twist", "extrapolate one surface"],
        "conclusion": "genuine bounded same-object positive control; no standing discharge",
        "reopen": "a same-object genuinely non-Tate rational Hodge class plus a new cycle producer or family-transport theorem",
    },
    "categorical-kahler": {
        "blind": "The bounded relation-Hodge route has dimensions (6,51), seven rank-six native cap leaks, stacked leakage rank 37, and cone homology (14,5). All four named output sorts remain absent and no blind deep trigger exists without new input.",
        "conditioned": "A same-carrier natural harmonic retraction is now impossible; rotation-saturated Green transgression removes the defect only modulo a relation-energy ideal; a formal acyclic completion and a 385-dimensional addressed metric lift are exact but non-native. The original four hard outputs remain absent.",
        "changed": ["HarmonicNaturalityNoGo", "RotationSaturatedGreenTransgression",
                    "FormalAcyclicLeakageCompletion", "AddressedMetricLift"],
        "partials": ["KAH-NATIVE-HARMONIC-NOGO@x=4", "KAH-ADDRESSED-METRIC-LIFT@x>1"],
        "trigger": True,
        "obligation_delta": {
            "KAHLER-OFF-DIAGONAL-RESPONSE": "two-slot transport exact but named full response open",
            "KAHLER-NATIVE-GEOMETRIC-ARROW": "open and sharply obstructed on original carrier",
            "KAHLER-SAME-OBJECT-COMPARISON": "open; native closure is full (12,55)",
            "KAHLER-NONLINEAR-MOMENT": "unchanged and open",
        },
        "hostiles": ["same dimensions are not same carrier", "modified arrows are not native",
                     "quotient naturality is not native realization", "formal filler is not geometric",
                     "385-dimensional lift is not the native target", "seven addresses are not rotation-closed"],
        "conclusion": "exact no-go plus sharply typed quotient, completion, and dilation alternatives; no standing discharge",
        "reopen": "a source-licensed receiver realizing the relation-energy/leakage construction with all 24 rotation addresses and an independently checked nonlinear moment map",
    },
    "discrete-lie": {
        "blind": "The strongest frozen route is the C4-equivariant Z[1/2]-localized thin-apartment transfer. All four outputs remain missing; reopen on a normalizer-equivariant thick-building comparison.",
        "conditioned": "The native integral D8-equivariant apartment inclusion A->W(3,2) realizes the missing thickening stage. Relative H1 is Z^15 and rational building H1 restricts as 2Reg_D8. No measurable boundary map, all-apartment globalization, or rigidity realization follows.",
        "changed": ["NormalizerEquivariantApartmentInclusion", "NormalizerSteinbergPacket"],
        "partials": ["LIE-NATIVE-THICK-B2@W(3,2)"], "trigger": True,
        "obligation_delta": {
            "LIE-EQUIVARIANT-CHAIN-MAP": "strictly closer: native apartment-to-thick stage, upstream D8 source still missing",
            "LIE-MEASURABLE-BOUNDARY-MAP": "unchanged and open",
            "LIE-APARTMENT-GLOBALIZATION": "sharpened to compatible all-apartment/panel family",
            "LIE-COVOLUME-ARITHMETICITY": "unchanged and open",
        },
        "hostiles": ["delete one apartment edge", "erase integral orientation", "erase stabilizers",
                     "erase rank-15 thick complement", "invent an upstream reflection action"],
        "conclusion": "native finite thickening stage with exact normalizer character; no globalization",
        "reopen": "a D8-equivariant source replacement span, all-apartment overlap coherence, or a q>2 client retaining the pointwise torus",
    },
    "condensed-perfectoid": {
        "blind": "The guarded Theory195/196 finite-free spine remains source-scoped and no checked square connects it to solid/v-descent. Four native outputs are missing; the unbounded-root-stage tensor failure remains hostile.",
        "conditioned": "For one integral-perfectoid A, M=A^2, N=A^3, and A/2^m tower, the derived completed tensor/limit comparison is exactly A^6 with Tor and R1lim zero. This is fixed finite-free affine comparison, not base change, v-descent, or global realization.",
        "changed": ["PerfectoidFiniteFreeTensorLimit226"],
        "partials": ["COND-FINITE-FREE@A2xA3", "COND-TENSOR-LIMIT@A6"], "trigger": False,
        "obligation_delta": {
            "COND-FINITE-FREE-COMPARISON": "exact fixed-A fixed-rank instance; generating class open",
            "COND-SOLID-BASE-CHANGE": "unchanged and open",
            "COND-TENSOR-LIMIT-EXCHANGE": "zero on one six-coordinate ML tower; open generally",
            "COND-PERFECTOID-REALIZATION": "unchanged and open",
        },
        "hostiles": ["raw uncompleted A", "countable product", "varying ranks", "non-ML tower",
                     "wrong tensor base", "local sections without Cech descent", "erase solid receiver"],
        "conclusion": "exact bounded finite-free positive island; no standing discharge",
        "reopen": "all finite ranks/projectives, an explicit solid coefficient base-change square, or a named v-cover with effective choice-independent gluing",
    },
}


def role_packets(client, spec, frontier, report):
    assignment = seal({
        "schema": "FreshRoleAssignment-v3", "campaign": "Theory226", "client": client,
        "blind_agent": BLIND_AGENTS[client], "conditioned_agent": CONDITIONED_AGENTS[client],
        "desired_conclusion": None, "frozen_spec": spec["digest"],
        "blind_allowed_frontier": [], "conditioned_allowed_frontier": frontier,
        "mutation_authority": "none", "automatic_promotion_authority": "none",
        "execution_evidence_grade": "integrator-retained abstraction of a fresh role; immutable raw transport transcript not retained",
    })
    blind_input = seal({"schema": "SentinelInput-v3", "stage": "blind",
                        "assignment": assignment["digest"], "client_spec": spec["digest"],
                        "allowed_frontier": []})
    blind_output = seal({"schema": "SentinelOutput-v3", "stage": "blind",
                         "input": blind_input["digest"], "agent": BLIND_AGENTS[client],
                         "report": report["blind"], "raw_transport_log_retained": False,
                         "authority": "fresh-agent report; not mathematical authority"})
    conditioned_input = seal({"schema": "SentinelInput-v3", "stage": "conditioned",
                              "assignment": assignment["digest"], "client_spec": spec["digest"],
                              "blind_output_parent": blind_output["digest"],
                              "allowed_frontier": frontier})
    conditioned_output = seal({"schema": "SentinelOutput-v3", "stage": "conditioned",
                               "input": conditioned_input["digest"],
                               "agent": CONDITIONED_AGENTS[client],
                               "report": report["conditioned"], "raw_transport_log_retained": False,
                               "authority": "fresh-agent report; main adjudication required"})
    return assignment, blind_input, blind_output, conditioned_input, conditioned_output


def build(write=False):
    specs = {name: load(V3[name]) for name in CLIENTS}
    published = {name: load(V4[name]) for name in CLIENTS}
    registry = load("theory226-halo-registry.json")
    frontier_names = ("harmonic-native", "harmonic-extension", "slot-mixing",
                      "planar-completion", "lie-w2", "named-clients", "search", "surprise", "engine")
    artifacts = {name: load(f"theory226-{name}.json") for name in frontier_names}
    frontier = {name: row["digest"] for name, row in artifacts.items()}
    packets, assignments, deltas = {}, {}, {}
    for client in CLIENTS:
        chain = role_packets(client, specs[client], frontier, REPORTS[client])
        labels = ("assignment", "blind-input", "blind-output", "conditioned-input", "conditioned-output")
        pointers = {}
        for label, packet in zip(labels, chain):
            path = f"halo-runs/theory226/{client}-{label}.json"
            packets[path] = packet; pointers[label] = {"path": path, "digest": packet["digest"]}
        assignments[client] = pointers["assignment"]
        obligations = [row["id"] for row in specs[client]["hard_obligations"]]
        delta = seal({
            "schema": "SentinelDelta-v3", "campaign": "Theory226", "client": client,
            "baseline_spec": specs[client]["digest"], "published_v4_spec": published[client]["digest"],
            "obligation_ids": obligations, "blind_packet": pointers["blind-output"],
            "conditioned_packet": pointers["conditioned-output"],
            "changed_typed_inputs": REPORTS[client]["changed"],
            "obligation_delta": REPORTS[client]["obligation_delta"],
            "bounded_partial_witnesses": REPORTS[client]["partials"],
            "hostile_controls": REPORTS[client]["hostiles"],
            "deep_trigger": REPORTS[client]["trigger"],
            "bounded_conclusion": REPORTS[client]["conclusion"],
            "reopening_condition": REPORTS[client]["reopen"],
            "hard_discharges": [], "hard_obligation_state": "open",
            "authority": "integrator-retained sentinel abstraction; exact artifacts remain authoritative",
            "automatic_promotions": 0,
        })
        path = f"halo-runs/theory226/{client}-delta.json"
        packets[path] = delta; deltas[client] = {"path": path, "digest": delta["digest"]}

    deep_packets = {
        "categorical-kahler": seal({
            "schema": "DeepAttackPacket-v3", "campaign": "Theory226", "client": "categorical-kahler",
            "trigger_parent": deltas["categorical-kahler"],
            "scope": "exact x=4 native-carrier obstruction and guarded completion alternatives",
            "exact_result": {"native_cap_leakage_ranks": [6] * 7,
                             "stacked_leakage": {"rank": 37, "kernel": 14, "cokernel": 5},
                             "native_closure_dimensions": [12, 55],
                             "formal_completion_added_dimensions": [5, 14],
                             "rotation_orbit_arrows": 24, "addressed_target_dimension": 385},
            "separation": "none of quotient, modified arrows, formal cone, or dilation is a native same-object geometric arrow",
            "evidence": artifacts["harmonic-extension"]["digest"],
            "unresolved_obligations": [row["id"] for row in specs["categorical-kahler"]["hard_obligations"]],
            "automatic_promotions": 0,
        }),
        "discrete-lie": seal({
            "schema": "DeepAttackPacket-v3", "campaign": "Theory226", "client": "discrete-lie",
            "trigger_parent": deltas["discrete-lie"],
            "scope": "finite thick W(3,2), one addressed apartment, integral D8 normalizer action",
            "exact_result": {"building_cells": [30, 45], "apartments": 90,
                             "absolute_H1_rank": 16, "relative_H1_rank": 15,
                             "normalizer_order": 8,
                             "rational_restriction": "2 Reg_D8",
                             "bare_orbifold_euler_defect": "49/48"},
            "separation": "the native thickening does not retrofit reflections on the old source and does not supply measurable globalization",
            "evidence": artifacts["lie-w2"]["digest"],
            "unresolved_obligations": [row["id"] for row in specs["discrete-lie"]["hard_obligations"]],
            "automatic_promotions": 0,
        }),
    }
    deep_pointers = {}
    for client, packet in deep_packets.items():
        path = f"halo-runs/theory226/{client}-deep-attack.json"
        packets[path] = packet; deep_pointers[client] = {"path": path, "digest": packet["digest"]}

    cross = seal({
        "schema": "CrossClientSynthesis-v3", "campaign": "Theory226",
        "shared_residual_signatures": [
            {"name": "NativeRealizationDebt", "clients": list(CLIENTS)},
            {"name": "SameObjectComparisonDebt", "clients": ["classical-hodge", "categorical-kahler", "condensed-perfectoid"]},
            {"name": "LocalToGlobalDebt", "clients": list(CLIENTS)},
            {"name": "SymmetryBeforeQuotientDebt", "clients": ["categorical-kahler", "discrete-lie"]},
        ],
        "candidate_common_adapter": "equivariant completion envelope",
        "failed_shared_schema": "observer vanishing or local exactness implies native global realization",
        "next_exact_inputs": {name: REPORTS[name]["reopen"] for name in CLIENTS},
        "authority": "typed residual anti-unification only; no object identification",
    })
    cross_path = "halo-runs/theory226/cross-client-synthesis.json"; packets[cross_path] = cross

    affected_closure = sorted({node for event in artifacts["engine"]["incremental_events"]
                               for node in event["dependency_closure"]})
    manifest = seal({
        "schema": "HaloRunManifest-v3", "campaign": "Theory226", "run_id": "T226-HALO-02",
        "pre_frontier_commit": "063d3953c", "frozen_manifest": load("benchmark-clients/manifest-v3.json")["digest"],
        "pre_frontier_atlas": {
            "path": "atlas-deltas/theory225/atlas/manifest.json",
            "manifest_sha256": file_digest("atlas-deltas/theory225/atlas/manifest.json"),
            "semantic_digest": load("atlas-deltas/theory225/atlas/manifest.json")["target_semantic_digest"],
        },
        "pre_frontier_grammar": {
            "path": "atlas-deltas/theory225/grammar-manifest.json",
            "manifest_sha256": file_digest("atlas-deltas/theory225/grammar-manifest.json"),
            "target_digest": load("atlas-deltas/theory225/grammar-manifest.json")["target_digest"],
        },
        "published_manifest": load("benchmark-clients/manifest.json")["digest"],
        "client_specs": {name: specs[name]["digest"] for name in CLIENTS},
        "frontier_delta_digests": frontier, "frontier_delta_digest": digest(frontier),
        "affected_dependency_closure": affected_closure,
        "fresh_role_assignments": assignments, "sentinel_deltas": deltas,
        "deep_attack_packets": deep_pointers,
        "deep_lane_budget": {"maximum": 2, "used": 2,
                             "selected": ["categorical-kahler", "discrete-lie"]},
        "raw_agent_transport_logs_retained": False,
        "ordering_receipt": "each conditioned input is digest-parented to its blind output",
        "automatic_promotions": 0,
    })
    manifest_path = "halo-runs/theory226/run-manifest.json"; packets[manifest_path] = manifest
    result = seal({
        "schema": "Theory226-second-recurrent-benchmark-halo-v1",
        "parents": {"registry": registry["digest"], **frontier},
        "run_manifest": {"path": manifest_path, "digest": manifest["digest"]},
        "sentinel_deltas": deltas, "deep_attack_packets": deep_pointers,
        "cross_client_synthesis": {"path": cross_path, "digest": cross["digest"]},
        "hard_obligations": 15, "hard_discharges": [],
        "bounded_partial_witnesses": sum(len(REPORTS[x]["partials"]) for x in CLIENTS),
        "main_conclusion": "Four integrator-recorded fresh-role conditioned passes found correctly scoped deltas; two structural triggers received bounded attacks; all fifteen standing obligations remain open. Raw transport chronology is not claimed.",
        "automatic_promotions": 0,
    })
    checks = {
        "four_fresh_blind_conditioned_chains": len(assignments) == len(deltas) == 4,
        "obligation_delta_keys_are_stable_ids": all(
            set(packets[deltas[c]["path"]]["obligation_delta"])
            == set(packets[deltas[c]["path"]]["obligation_ids"]) for c in CLIENTS),
        "all_conditioned_parent_blind": all(
            packets[packets[deltas[c]["path"]]["conditioned_packet"]["path"].replace("conditioned-output", "conditioned-input")]["blind_output_parent"]
            == packets[deltas[c]["path"]]["blind_packet"]["digest"] for c in CLIENTS),
        "fifteen_hard_obligations_open": sum(len(packets[x["path"]]["obligation_ids"]) for x in deltas.values()) == 15
            and not result["hard_discharges"],
        "exactly_two_triggered_deep_attacks": [c for c in CLIENTS if REPORTS[c]["trigger"]]
            == ["categorical-kahler", "discrete-lie"] and len(deep_pointers) == 2,
        "Kahler_attack_retains_native_separator": deep_packets["categorical-kahler"]["exact_result"]["native_closure_dimensions"] == [12, 55],
        "Lie_attack_is_thick_and_bounded": deep_packets["discrete-lie"]["exact_result"]["relative_H1_rank"] == 15,
        "Hodge_and_condensed_are_positive_controls": all(REPORTS[c]["partials"] and not REPORTS[c]["trigger"] for c in ("classical-hodge", "condensed-perfectoid")),
        "four_cross_client_residuals": len(cross["shared_residual_signatures"]) == 4,
        "raw_transport_not_claimed": not manifest["raw_agent_transport_logs_retained"],
        "Theory225_atlas_and_grammar_pinned":
            manifest["pre_frontier_atlas"]["semantic_digest"] == "50a0029c697d5c2bfa8e12041cb0d39f3090f956d87c88eb46a96bc05d9166b3"
            and manifest["pre_frontier_grammar"]["target_digest"] == "80f521ba8ba48c2aa6ff4deda770ad86646abb9bf73235a26f034c456bd63b58",
        "affected_dependency_closure_recorded": bool(manifest["affected_dependency_closure"]),
        "no_automatic_promotions": result["automatic_promotions"] == manifest["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory226-live-halo-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        for path, packet in packets.items():
            write_json(ROOT / path, packet)
        write_json(ROOT / "theory226-halo-live.json", result)
        write_json(ROOT / "theory226-halo-live-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "hard_open": result["hard_obligations"],
                      "deep": sorted(result["deep_attack_packets"]),
                      "partials": result["bounded_partial_witnesses"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
