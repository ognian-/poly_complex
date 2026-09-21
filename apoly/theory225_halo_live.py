#!/usr/bin/env python3
"""First recurrent four-client benchmark halo for Theory225.

The collaboration transport is intentionally not represented as a raw log.  This
file freezes the integrator-retained blind and conditioned reports, their ordering,
the exact frontier slice, and the subsequent bounded mathematical attacks.
"""
from __future__ import annotations

import argparse
import json

from theory225_common import ROOT, digest, finalize_panel, load, seal, write_json


RUN_DIR = ROOT / "halo-runs/theory225"
CLIENT_FILES = {
    "classical-hodge": "benchmark-clients/classical-hodge-v3.json",
    "categorical-kahler": "benchmark-clients/categorical-kahler-v3.json",
    "discrete-lie": "benchmark-clients/discrete-lie-v3.json",
    "condensed-perfectoid": "benchmark-clients/condensed-perfectoid-v3.json",
}
V2_FILES = {name: path.replace("-v3", "-v2") for name, path in CLIENT_FILES.items()}
BLIND_AGENTS = {
    "classical-hodge": "t225_hodge_sentinel",
    "categorical-kahler": "t225_kahler_sentinel",
    "discrete-lie": "t225_lie_sentinel",
    "condensed-perfectoid": "t225_condensed_sentinel",
}
CONDITIONED_AGENTS = {
    "classical-hodge": "t225_hodge_conditioned_clean",
    "categorical-kahler": "t225_kahler_conditioned_clean",
    "discrete-lie": "t225_lie_conditioned_clean",
    "condensed-perfectoid": "t225_condensed_conditioned_clean",
}
FRONTIER_FILES = (
    "metric", "harmonic", "coxeter", "planar-local", "literature", "search", "engine",
)


def hard_state(spec):
    residuals = {row["obligation_id"]: row["ast"] for row in spec["normalized_residuals"]}
    return [{
        "id": row["id"], "status": "open", "expected_type": row["expected_type"],
        "normalized_residual": residuals[row["id"]], "discharge_certificate": None,
    } for row in spec["hard_obligations"]]


def client_state(spec, observations=(), proposals=(), partial=()):
    hard = hard_state(spec)
    return seal({
        "schema": "BenchmarkClientState-v2", "client": spec["client_id"],
        "spec_digest": spec["digest"], "hard_obligations": hard,
        "hard_state_digest": digest(hard), "observer_ledger": list(observations),
        "proposal_ledger": list(proposals), "bounded_partial_witnesses": list(partial),
        "authority": "standing benchmark state; bounded evidence cannot self-promote",
    })


def role_chain(client, v2, blind, conditioned, frontier):
    assignment = seal({
        "schema": "FreshRoleAssignment-v2", "campaign": "Theory225", "client": client,
        "role": "sentinel pair", "blind_agent_instance": BLIND_AGENTS[client],
        "conditioned_agent_instance": CONDITIONED_AGENTS[client], "desired_conclusion": None,
        "frozen_client_spec": v2["digest"],
        "blind_allowed_slice": {
            "project_commit": v2["version_pins"]["project_commit"],
            "atlas_digest": v2["version_pins"]["atlas_semantic_digest"],
            "grammar_digest": v2["version_pins"]["grammar_digest"],
            "frontier_artifacts": [],
        },
        "conditioned_allowed_slice": frontier,
        "search_bounds": {"depth": 4, "latent_objects": 2, "deep_trigger_budget": 2},
        "mutation_authority": "none", "automatic_promotion_authority": "none",
    })
    blind_input = seal({
        "schema": "SentinelInput-v2", "stage": "blind", "assignment": assignment["digest"],
        "client_spec": v2["digest"], "allowed_frontier": [],
    })
    blind_output = seal({
        "schema": "SentinelOutput-v2", "stage": "blind", "input": blind_input["digest"],
        "agent_instance": BLIND_AGENTS[client], "report": blind,
        "raw_transport_log_retained": False,
        "provenance_grade": "integrator-retained abstraction of completed collaboration turn",
        "authority": "fresh-agent report; not mathematical authority",
    })
    conditioned_input = seal({
        "schema": "SentinelInput-v2", "stage": "conditioned",
        "assignment": assignment["digest"], "blind_output_parent": blind_output["digest"],
        "client_spec": v2["digest"], "allowed_frontier": frontier,
    })
    conditioned_output = seal({
        "schema": "SentinelOutput-v2", "stage": "conditioned",
        "input": conditioned_input["digest"],
        "agent_instance": CONDITIONED_AGENTS[client],
        "report": conditioned, "raw_transport_log_retained": False,
        "provenance_grade": "integrator-retained abstraction of completed collaboration turn",
        "authority": "fresh-agent report; requires main-integrator adjudication",
    })
    return assignment, blind_input, blind_output, conditioned_input, conditioned_output


REPORTS = {
    "classical-hodge": {
        "blind": (
            "No exact pinned route reaches the three classical-Hodge outputs. The best bounded "
            "route reaches a selected Hodge-class observer but supplies neither a rational "
            "cycle-class producer nor a same-object filtered comparison. Reopen on an executable "
            "Q-linear CycleClassMap for a named smooth projective object."),
        "conditioned": (
            "Theory225 adds all-degree metric shape, a choice-dependent Hilbert direct system, "
            "and a bounded relation-Hodge decomposition, but none is a SelectedHodgeClass, "
            "ChowCarrier, CycleClassMap, AlgebraicCycleFamily, or FilteredPeriodComparison. "
            "The chart changes only at observer level; all three hard residual ASTs are unchanged."),
        "observations": [
            {"kind": "orthogonal-observer", "type": "PureNormalShapeTheorem"},
            {"kind": "orthogonal-observer", "type": "ReverseLeakageCone", "homology": [14, 5]},
        ],
        "proposals": ["NamedSmoothProjectiveCycleClassPacket"], "partial": [], "trigger": False,
        "conclusion": "observer delta only; classical-Hodge hard state unchanged",
        "reopen": "Q-linear CycleClassMap on a named smooth projective X with same-object filtration certificate",
    },
    "categorical-kahler": {
        "blind": (
            "No exact pinned route reaches OffDiagonalResponse, GeometricMorphism, "
            "SameObjectComparison, or NonlinearMomentCorrespondence. The best finite relative "
            "boundary route is diagonal and the Mbar08 route lacks the conjectural receiver."),
        "conditioned": (
            "The relation-Hodge receiver supplies an exact bounded HarmonicMomentComparison, "
            "slotwise native/dagger-coincident forward arrows, compressed adjoint caps, and a "
            "ReverseLeakageCone. It turns "
            "the old noncentral defect into relation energy and names rank-37 native reverse "
            "leakage, but constructs none of the four hard output sorts."),
        "observations": [
            {"kind": "bounded-exact", "type": "HarmonicMomentComparison"},
            {"kind": "bounded-separator", "type": "ReverseLeakageCone", "rank": 37,
             "homology": [14, 5]},
        ],
        "proposals": ["RelationDecoratedNativeKahlerReceiver"],
        "partial": ["KAH-R5-HARMONIC-RECEIVER@x=4"], "trigger": True,
        "conclusion": "bounded exact route and separator; categorical-Kahler hard state unchanged",
        "reopen": "NativeHarmonicProjection on the same categorical carrier, natural for seven cups, caps, and rotation, with acyclic ReverseLeakageCone",
    },
    "discrete-lie": {
        "blind": (
            "No exact pinned route reaches the four discrete-Lie outputs. The best old route is "
            "an integral B2 augmentation separator and has no thick-building globalization, "
            "measurable boundary map, or covolume arithmeticity certificate."),
        "conditioned": (
            "Theory225 normalizes the explicit B2/C4 transfer over Z[1/2], verifies chain and "
            "action identities, computes cone H0=Z/4 and H1=Z, and separates isotropy, "
            "orientation, and thickness. This is a coefficient-scoped thin-apartment partial "
            "witness, not the standing global equivariant-chain-map obligation."),
        "observations": [
            {"kind": "bounded-exact", "type": "StabilizerNormalizedChainComparison",
             "coefficient": "Z[1/2]"},
            {"kind": "native-separator", "type": "FixedPointObstruction"},
        ],
        "proposals": ["NormalizerEquivariantThickBuildingComparison"],
        "partial": ["LIE-EQUIVARIANT-CHAIN-MAP@B2/C4,Z[1/2]"], "trigger": True,
        "conclusion": "bounded partial witness and sharper separator; global hard state unchanged",
        "reopen": "normalizer-equivariant thick-building comparison with stabilizers, panels, and coefficients retained",
    },
    "condensed-perfectoid": {
        "blind": (
            "No exact pinned route reaches any of the four condensed-perfectoid outputs. The "
            "strongest chain still needs native finite-free and integral-perfectoid entry "
            "adapters plus a TensorLimitTheorem, continuity, uniformity, and effective descent."),
        "conditioned": (
            "The new positive Hilbert direct system is a choice-dependent algebraic/metric "
            "construction; it supplies no condensed object, completed tensor, solid topology, "
            "uniform tower, or effective descent. No Theory225 rule outputs any hard sort, so "
            "the conditioned pass is a hard-state no-op with one guarded analogy retained."),
        "observations": [], "proposals": ["MetricDirectSystemToSolidComparisonProposal"],
        "partial": [], "trigger": False,
        "conclusion": "proposal delta only; condensed-perfectoid hard state unchanged",
        "reopen": "ChoiceAwareSolidTensorLimitCertificate producing TensorLimitExchange for the named tower with completed-tensor, uniformity, choice-comparison, and descent guards",
    },
}


def build(write=False):
    specs = {name: load(path) for name, path in CLIENT_FILES.items()}
    old_specs = {name: load(path) for name, path in V2_FILES.items()}
    artifacts = {name: load(f"theory225-{name}.json") for name in FRONTIER_FILES}
    registry = load("theory225-halo-registry.json")
    frontier = {name: row["digest"] for name, row in artifacts.items()}
    packet_files, assignments, deltas = {}, {}, {}
    for client, report in REPORTS.items():
        spec, old = specs[client], old_specs[client]
        before = client_state(spec)
        after = client_state(spec, report["observations"], report["proposals"], report["partial"])
        chain = role_chain(client, old, report["blind"], report["conditioned"], frontier)
        labels = ("assignment", "blind-input", "blind-output", "conditioned-input", "conditioned-output")
        pointers = {}
        for label, packet in zip(labels, chain):
            path = f"halo-runs/theory225/{client}-{label}.json"
            packet_files[path] = packet
            pointers[label] = {"path": path, "digest": packet["digest"]}
        assignments[client] = pointers["assignment"]
        delta = seal({
            "schema": "SentinelDelta-v2", "campaign": "Theory225", "client": client,
            "obligation_ids": [row["id"] for row in spec["hard_obligations"]],
            "baseline_state_digest": before["digest"], "conditioned_state_digest": after["digest"],
            "hard_state_before": before["hard_state_digest"],
            "hard_state_after": after["hard_state_digest"],
            "blind_packet": pointers["blind-output"],
            "conditioned_packet": pointers["conditioned-output"],
            "changed_typed_inputs": frontier, "observer_delta": report["observations"],
            "candidate_references": report["proposals"],
            "bounded_partial_witnesses": report["partial"], "trigger": report["trigger"],
            "bounded_conclusion": report["conclusion"],
            "reopening_condition": report["reopen"], "hard_discharges": [],
            "full_state_no_op": before["digest"] == after["digest"],
            "hard_obligation_no_op": before["hard_state_digest"] == after["hard_state_digest"],
            "authority": "fresh sentinel delta; no automatic promotion",
        })
        path = f"halo-runs/theory225/{client}-delta.json"
        packet_files[path] = delta
        deltas[client] = {"path": path, "digest": delta["digest"]}

    harmonic = artifacts["harmonic"]
    coxeter = artifacts["coxeter"]
    deep = {
        "categorical-kahler": seal({
            "schema": "DeepAttackPacket-v2", "campaign": "Theory225",
            "client": "categorical-kahler", "trigger_parent": deltas["categorical-kahler"],
            "scope": "x=4 addressed V3/V4 relation-Hodge receiver; all seven slots",
            "exact_result": {
                "harmonic_dimensions": [6, 51], "leakage_rank": 37,
                "leakage_cone_homology": [14, 5],
                "strict_common_terminal_without_rotation": [0, 4],
                "strict_common_terminal_with_rotation": [0, 3],
                "source_residual": "-D_s E_s",
                "target_residual": "-(U_s D_s+E_s N_s)",
            },
            "evidence": harmonic["digest"],
            "conclusion": "bounded relation-energy advance and native reverse-map separator",
            "unresolved_obligations": [row["id"] for row in specs["categorical-kahler"]["hard_obligations"]],
            "automatic_promotions": 0,
        }),
        "discrete-lie": seal({
            "schema": "DeepAttackPacket-v2", "campaign": "Theory225", "client": "discrete-lie",
            "trigger_parent": deltas["discrete-lie"],
            "scope": "B2/C4 integral transfer and Z[1/2] Reynolds normalization; thin apartment",
            "exact_result": {
                "integral_cone_homology": ["Z/4", "Z", "0", "0"],
                "localized_chain_action_equivariant": True,
                "augmentation": 1, "coefficient_ring": "Z[1/2]",
                "native_point_map": False, "thick_q2_relative_rank": 15,
            },
            "evidence": coxeter["digest"],
            "conclusion": "coefficient-scoped partial witness; native and thick-building debts survive",
            "unresolved_obligations": [row["id"] for row in specs["discrete-lie"]["hard_obligations"]],
            "automatic_promotions": 0,
        }),
    }
    deep_pointers = {}
    for client, packet in deep.items():
        path = f"halo-runs/theory225/{client}-deep-attack.json"
        packet_files[path] = packet
        deep_pointers[client] = {"path": path, "digest": packet["digest"]}

    cross = seal({
        "schema": "CrossClientSynthesis-v2", "campaign": "Theory225",
        "shared_residual_signatures": [
            {"name": "NativeRealizationDebt", "clients": list(CLIENT_FILES)},
            {"name": "SameCarrierComparisonDebt",
             "clients": ["classical-hodge", "categorical-kahler", "condensed-perfectoid"]},
            {"name": "LocalToGlobalDebt",
             "clients": ["classical-hodge", "categorical-kahler", "discrete-lie", "condensed-perfectoid"]},
            {"name": "CoefficientTopologyDebt",
             "clients": ["classical-hodge", "discrete-lie", "condensed-perfectoid"]},
        ],
        "failed_shared_schemas": ["one untyped harmonic object discharges Hodge and Kahler",
                                  "one localization discharges Lie and condensed comparison"],
        "new_grammar_requests": ["receiver-indexed NativeRealizationDebt",
                                 "same-carrier native comparison",
                                 "coefficient-and-topology guarded globalization"],
        "next_exact_inputs": [REPORTS[name]["reopen"] for name in CLIENT_FILES],
        "authority": "anti-unified residual shapes only; no client-object identification",
    })
    cross_path = "halo-runs/theory225/cross-client-synthesis.json"
    packet_files[cross_path] = cross

    manifest = seal({
        "schema": "HaloRunManifest-v2", "campaign": "Theory225", "run_id": "T225-HALO-01",
        "pre_frontier_commit": specs["classical-hodge"]["version_pins"]["project_commit"],
        "atlas_digest": specs["classical-hodge"]["version_pins"]["atlas_semantic_digest"],
        "grammar_digest": specs["classical-hodge"]["version_pins"]["grammar_digest"],
        "client_specifications": {name: {"version": spec["spec_version"], "digest": spec["digest"]}
                                  for name, spec in specs.items()},
        "client_specification_scope": "v3 packets contain campaign-state publication metadata and were not exposed to clean conditioned roles",
        "frozen_run_specifications": {name: {"version": old_specs[name]["spec_version"],
                                              "digest": old_specs[name]["digest"]}
                                      for name in old_specs},
        "frontier_delta_digests": frontier, "frontier_delta_digest": digest(frontier),
        "fresh_role_assignments": assignments, "sentinel_deltas": deltas,
        "deep_attack_packets": deep_pointers,
        "deep_lane_budget": {"maximum": 2, "used": 2,
                             "selected": ["categorical-kahler", "discrete-lie"]},
        "ordering_receipt": "artifact dependency only: every conditioned input carries its blind-output digest; this is not a raw execution chronology",
        "raw_agent_transport_logs_retained": False,
        "provenance_limit": "packets preserve integrator-retained reports, not transport transcripts",
        "automatic_promotions": 0,
    })
    manifest_path = "halo-runs/theory225/run-manifest.json"
    packet_files[manifest_path] = manifest

    result = seal({
        "schema": "Theory225-first-recurrent-benchmark-halo-v1",
        "parents": {"registry": registry["digest"], **frontier},
        "protocol": "benchmark-halo-protocol.md",
        "run_manifest": {"path": manifest_path, "digest": manifest["digest"]},
        "sentinel_deltas": deltas, "deep_attack_packets": deep_pointers,
        "cross_client_synthesis": {"path": cross_path, "digest": cross["digest"]},
        "hard_obligations": 15, "hard_discharges": [],
        "observer_or_proposal_deltas": 4, "bounded_partial_witnesses": 2,
        "soft_advances": ["relation-Hodge compression and leakage cone",
                          "stabilizer-normalized B2/C4 transfer over Z[1/2]",
                          "receiver-indexed residual anti-unification"],
        "main_conclusion": (
            "The first recurrent halo produced two mathematically useful bounded advances and "
            "two informative no-op/proposal deltas, while leaving all fifteen hard obligations "
            "open. Raw collaboration transport is not claimed; authority remains with exact "
            "artifacts and main-integrator adjudication."),
        "automatic_promotions": 0,
    })
    delta_packets = [packet_files[p["path"]] for p in deltas.values()]
    checks = {
        "four_fresh_role_chains": len(assignments) == len(deltas) == 4,
        "one_frozen_v2_spec_across_both_stages": all(
            old_specs[n]["spec_version"] == 2
            and packet_files[packet_files[deltas[n]["path"]]["blind_packet"]["path"].replace(
                "blind-output", "blind-input")]["client_spec"] == old_specs[n]["digest"]
            and packet_files[packet_files[deltas[n]["path"]]["conditioned_packet"]["path"].replace(
                "conditioned-output", "conditioned-input")]["client_spec"] == old_specs[n]["digest"]
            for n in specs),
        "blind_conditioned_parent_chain": all(
            packet_files[row["conditioned_packet"]["path"]]["input"]
            == packet_files[row["conditioned_packet"]["path"].replace("conditioned-output", "conditioned-input")]["digest"]
            and packet_files[row["conditioned_packet"]["path"].replace("conditioned-output", "conditioned-input")]["blind_output_parent"]
            == row["blind_packet"]["digest"] for row in delta_packets),
        "fifteen_hard_states_unchanged": sum(len(row["obligation_ids"]) for row in delta_packets) == 15
            and all(row["hard_obligation_no_op"] for row in delta_packets),
        "exactly_two_bounded_deep_attacks": len(deep_pointers) == 2,
        "Kahler_attack_has_exact_leakage": deep["categorical-kahler"]["exact_result"]["leakage_rank"] == 37,
        "Lie_attack_retains_coefficient_scope": deep["discrete-lie"]["exact_result"]["coefficient_ring"] == "Z[1/2]"
            and not deep["discrete-lie"]["exact_result"]["native_point_map"],
        "no_classical_or_condensed_trigger": not REPORTS["classical-hodge"]["trigger"]
            and not REPORTS["condensed-perfectoid"]["trigger"],
        "four_cross_client_residual_shapes": len(cross["shared_residual_signatures"]) == 4,
        "raw_transport_not_claimed": not manifest["raw_agent_transport_logs_retained"],
        "no_hard_discharges": not result["hard_discharges"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory225-live-halo-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        for path, packet in packet_files.items():
            write_json(ROOT / path, packet)
        write_json(ROOT / "theory225-halo-live.json", result)
        write_json(ROOT / "theory225-halo-live-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "hard_discharges": result["hard_discharges"],
                      "soft_advances": result["soft_advances"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
