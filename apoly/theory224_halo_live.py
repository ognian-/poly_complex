#!/usr/bin/env python3
"""Digest-chained fresh sentinel and triggered deep-lane records for Theory224."""
from __future__ import annotations

import argparse
import json

from theory224_common import ROOT, digest, finalize_panel, load, seal, write_json


RUN_DIR = ROOT / "halo-runs/theory224"
CLIENT_FILES = {
    "classical-hodge": "benchmark-clients/classical-hodge-v2.json",
    "categorical-kahler": "benchmark-clients/categorical-kahler-v2.json",
    "discrete-lie": "benchmark-clients/discrete-lie-v2.json",
    "condensed-perfectoid": "benchmark-clients/condensed-perfectoid-v2.json",
}
AGENTS = {
    "classical-hodge": "t224_hodge_halo",
    "categorical-kahler": "t224_kahler_halo",
    "discrete-lie": "t224_lie_halo",
    "condensed-perfectoid": "t224_condensed_halo",
}


def hard_state(spec):
    by_id = {row["obligation_id"]: row["ast"] for row in spec["normalized_residuals"]}
    return [{
        "id": row["id"], "status": "open", "expected_type": row["expected_type"],
        "normalized_residual": by_id[row["id"]], "discharge_certificate": None,
    } for row in spec["hard_obligations"]]


def client_state(spec, observations=(), proposals=()):
    hard = hard_state(spec)
    return seal({
        "schema": "BenchmarkClientState-v1", "client": spec["client_id"],
        "spec_digest": spec["digest"], "hard_obligations": hard,
        "hard_state_digest": digest(hard),
        "observer_ledger": list(observations), "proposal_ledger": list(proposals),
        "authority": "standing benchmark state",
    })


def role_chain(client, spec, blind_text, conditioned_text, frontier_digests):
    assignment = seal({
        "schema": "FreshRoleAssignment-v1", "run": "Theory224", "client": client,
        "role": "sentinel", "agent_instance": AGENTS[client],
        "desired_conclusion": None, "client_spec": spec["digest"],
        "blind_allowed_slice": {
            "project_commit": spec["version_pins"]["project_commit"],
            "client_spec": spec["digest"],
            "frontier_artifacts": [],
        },
        "conditioned_allowed_slice": frontier_digests,
        "search_bounds": {"depth": 4, "latent_objects": 2, "deep_trigger_budget": 2},
        "mutation_authority": "none",
    })
    blind_input = seal({
        "schema": "SentinelInput-v1", "stage": 0, "assignment": assignment["digest"],
        "client_spec": spec["digest"], "allowed_frontier": [],
    })
    blind_output = seal({
        "schema": "SentinelOutput-v1", "stage": 1, "input": blind_input["digest"],
        "agent_instance": AGENTS[client], "report": blind_text,
        "raw_transport_log_retained": False,
        "provenance_grade": "integrator-retained abstraction of completed collaboration turn",
        "authority": "fresh-agent report; not mathematical authority",
    })
    conditioned_input = seal({
        "schema": "SentinelInput-v1", "stage": 2, "assignment": assignment["digest"],
        "blind_output_parent": blind_output["digest"],
        "allowed_frontier": frontier_digests,
    })
    conditioned_output = seal({
        "schema": "SentinelOutput-v1", "stage": 3, "input": conditioned_input["digest"],
        "agent_instance": AGENTS[client], "report": conditioned_text,
        "raw_transport_log_retained": False,
        "provenance_grade": "integrator-retained abstraction of completed collaboration turn",
        "authority": "fresh-agent report; requires main adjudication",
    })
    return assignment, blind_input, blind_output, conditioned_input, conditioned_output


def build(write=False):
    specs = {name: load(path) for name, path in CLIENT_FILES.items()}
    boundary = load("theory224-boundary.json"); planar = load("theory224-planar.json")
    coxeter = load("theory224-coxeter.json"); search = load("theory224-search.json")
    backtest = load("theory224-halo-backtest.json"); deep_checks = load("theory224-deep-checks.json")
    registry = load("theory224-halo-registry.json")
    frontier = {"boundary": boundary["digest"], "planar": planar["digest"],
                "coxeter": coxeter["digest"], "search": search["digest"]}
    reports = {
        "classical-hodge": {
            "blind": "The pinned state exposes Hodge observers but no target-typed cycle construction.",
            "conditioned": "The finite Coxeter factor packet sharpens a wall observer but constructs no cycle-class map.",
            "observations": [{"kind": "observer-delta", "evidence": coxeter["digest"],
                              "scope": "finite Coxeter positivity/factor chart"}],
            "proposals": [], "trigger": False,
            "conclusion": "observer-level analogy; hard-obligation state unchanged",
            "reopen": "an executable coefficient-correct CycleClassMap or cycle family",
        },
        "categorical-kahler": {
            "blind": "The pinned state has response-jet shapes but no off-diagonal native comparison.",
            "conditioned": "Relative boundary data exposes a bounded x=4 identity-carrier/native-cap/Gram-adjoint attack.",
            "observations": [{"kind": "exact-separator-request", "evidence": boundary["digest"],
                              "scope": "x=4 V3-to-V4 model"}],
            "proposals": ["RelativeBoundaryHarmonicRealization"], "trigger": True,
            "conclusion": "triggered bounded attack; hard-obligation state unchanged",
            "reopen": "construct an enlarged relation-decorated receiver or exact same-object arrow",
        },
        "discrete-lie": {
            "blind": "The pinned state lacks an action-compatible chain comparison and globalization.",
            "conditioned": "The independent B2 Coxeter client exposes an integral C4 augmentation test.",
            "observations": [{"kind": "exact-separator-request", "evidence": coxeter["digest"],
                              "scope": "explicit B2/C4 integral permutation modules"}],
            "proposals": ["AugmentedEquivariantNCBuildingComparison"], "trigger": True,
            "conclusion": "triggered bounded attack; hard-obligation state unchanged",
            "reopen": "a normalized equivariant comparison retaining stabilizers and coefficients",
        },
        "condensed-perfectoid": {
            "blind": "Finite-free stages are prerequisites, not stable condensed comparison certificates.",
            "conditioned": "The finite rational corner has no solid topology, completed tensor, limit exchange, or descent datum.",
            "observations": [], "proposals": ["FiniteCornerToSolidProposal"], "trigger": False,
            "conclusion": "proposal delta only; hard-obligation state unchanged",
            "reopen": "a solid base-change theorem with tensor-limit and descent hypotheses",
        },
    }

    packet_files = {}; sentinel_deltas = {}; role_assignments = {}
    for client, report in reports.items():
        spec = specs[client]
        before = client_state(spec)
        after = client_state(spec, report["observations"], report["proposals"])
        chain = role_chain(client, spec, report["blind"], report["conditioned"], frontier)
        labels = ("assignment", "blind-input", "blind-output", "conditioned-input", "conditioned-output")
        paths = {}
        for label, packet in zip(labels, chain):
            path = f"halo-runs/theory224/{client}-{label}.json"
            paths[label] = {"path": path, "digest": packet["digest"]}
            packet_files[path] = packet
        role_assignments[client] = paths["assignment"]
        delta = seal({
            "schema": "SentinelDelta-v1", "campaign": "Theory224", "client": client,
            "obligation_ids": [row["id"] for row in spec["hard_obligations"]],
            "baseline_state_digest": before["digest"], "conditioned_state_digest": after["digest"],
            "hard_state_before": before["hard_state_digest"],
            "hard_state_after": after["hard_state_digest"],
            "reason_affected": report["conditioned"], "changed_typed_inputs": frontier,
            "blind_packet": paths["blind-output"], "conditioned_packet": paths["conditioned-output"],
            "residual_before": [row["normalized_residual"] for row in before["hard_obligations"]],
            "residual_after": [row["normalized_residual"] for row in after["hard_obligations"]],
            "observer_delta": report["observations"], "candidate_references": report["proposals"],
            "trigger": report["trigger"], "bounded_conclusion": report["conclusion"],
            "reopening_condition": report["reopen"], "hard_discharges": [],
            "full_state_no_op": before["digest"] == after["digest"],
            "hard_obligation_no_op": before["hard_state_digest"] == after["hard_state_digest"],
            "authority": "sentinel delta; no automatic promotion",
        })
        path = f"halo-runs/theory224/{client}-delta.json"
        packet_files[path] = delta
        sentinel_deltas[client] = {"path": path, "digest": delta["digest"]}

    kahler_deep = seal({
        "schema": "DeepAttackPacket-v1", "campaign": "Theory224", "client": "categorical-kahler",
        "trigger_parent": sentinel_deltas["categorical-kahler"],
        "attacker_role": "t224_kahler_deep", "attempt": "identity-carrier moment comparison",
        "scope": "x=4, V3<->V4, native caps and Gram adjoints; one slot and all seven slots",
        "manual_result": {
            "relative_rank_one_witness": "b=e1-(1/5)e5-e9+(1/5)e10; Ub=e17-(1/5)e22-e27+(1/5)e28",
            "one_slot_block_ranks": [1, 2], "one_slot_block_traces": [-2, 2],
            "seven_slot_block_ranks": [6, 8], "seven_slot_block_traces": [-14, 14],
            "residual_noncentral": True, "scalar_shift_repairs": False,
        },
        "checker": {"path": "theory224-deep-checks.json", "digest": deep_checks["digest"]},
        "conclusion": "obstruction or separator for this stated bounded model only",
        "proposed_atlas_delta": "bounded separator plus RelativeBoundaryHarmonicRealization request",
        "unresolved_obligations": [row["id"] for row in specs["categorical-kahler"]["hard_obligations"]],
        "automatic_promotions": 0,
    })
    lie_deep = seal({
        "schema": "DeepAttackPacket-v1", "campaign": "Theory224", "client": "discrete-lie",
        "trigger_parent": sentinel_deltas["discrete-lie"],
        "attacker_role": "t224_lie_deep", "attempt": "B2/C4 augmented equivariant comparison",
        "scope": "explicit C4 actions on integral degree-zero permutation modules",
        "manual_result": {
            "source_vertex_orbits": [1, 1, 2, 2], "target_vertex_orbits": [4, 4],
            "augmentation_one_equivariant_Z_map": False,
            "multiplicity_four_chain_action_equivariant_transfer": True,
            "transfer_column_augmentation": 4,
        },
        "checker": {"path": "theory224-deep-checks.json", "digest": deep_checks["digest"]},
        "conclusion": "integral augmented permutation-module obstruction, not arbitrary chain-map nonexistence",
        "proposed_atlas_delta": "bounded separator plus AugmentedEquivariantNCBuildingComparison request",
        "unresolved_obligations": [row["id"] for row in specs["discrete-lie"]["hard_obligations"]],
        "automatic_promotions": 0,
    })
    deep_packets = {}
    for client, packet in (("categorical-kahler", kahler_deep), ("discrete-lie", lie_deep)):
        path = f"halo-runs/theory224/{client}-deep-attack.json"
        packet_files[path] = packet; deep_packets[client] = {"path": path, "digest": packet["digest"]}

    cross = seal({
        "schema": "CrossClientSynthesis-v1", "campaign": "Theory224",
        "shared_residual_signatures": [
            {"name": "NativeRealizationDebt", "clients": list(CLIENT_FILES)},
            {"name": "LocalToGlobalDebt", "clients": list(CLIENT_FILES)},
            {"name": "ComparisonCompatibilityDebt", "clients": list(CLIENT_FILES)},
        ],
        "candidate_common_adapters": ["typed native-realization request", "relative globalization square"],
        "failed_shared_schemas": ["one object-level adapter across all four receivers"],
        "new_grammar_requests": ["receiver-indexed NativeRealizationDebt"],
        "next_exact_obligations": ["cycle-class map", "same-object response", "equivariant augmentation", "solid limit exchange"],
        "authority": "cross-client search schema; no object identification",
    })
    cross_path = "halo-runs/theory224/cross-client-synthesis.json"
    packet_files[cross_path] = cross

    manifest = seal({
        "schema": "HaloRunManifest-v1", "campaign": "Theory224", "run_id": "T224-HALO-01",
        "pre_frontier_commit": "f70f5005f1fb327b637f2aeb6c7bff7b2aed29b3",
        "atlas_digest": specs["classical-hodge"]["version_pins"]["atlas_semantic_digest"],
        "grammar_digest": specs["classical-hodge"]["version_pins"]["grammar_digest"],
        "client_specifications": {name: {"version": spec["spec_version"], "digest": spec["digest"]}
                                  for name, spec in specs.items()},
        "engine_version": "Theory223 Engine-v2 plus Theory224 bounded exercise",
        "search_version": search["digest"], "frontier_delta_digests": frontier,
        "frontier_delta_digest": digest(frontier),
        "affected_dependency_closure": ["relative-boundary", "planar-corner", "Coxeter-factor",
                                         "four benchmark charts", "benchmark portfolio"],
        "fresh_role_assignments": role_assignments,
        "sentinel_deltas": sentinel_deltas, "deep_attack_packets": deep_packets,
        "deep_lane_budget": {"maximum": 2, "used": 2,
                             "selected": ["categorical-kahler", "discrete-lie"]},
        "search_bounds": {"sentinel_depth": 4, "latent_objects": 2,
                          "hard_promotion": "manual certificate only"},
        "ordering_receipt": "each conditioned input has the corresponding blind-output digest as parent",
        "raw_agent_transport_logs_retained": False,
        "provenance_limit": "packet chain records the integrator-retained reports, not raw collaboration transport logs",
        "automatic_promotions": 0,
    })
    manifest_path = "halo-runs/theory224/run-manifest.json"
    packet_files[manifest_path] = manifest

    result = seal({
        "schema": "Theory224-incremental-live-benchmark-halo-v2",
        "parents": {"registry": registry["digest"], "backtest": backtest["digest"],
                    "deep_checks": deep_checks["digest"], **frontier},
        "protocol": "benchmark-halo-protocol.md",
        "run_manifest": {"path": manifest_path, "digest": manifest["digest"]},
        "sentinel_deltas": sentinel_deltas, "deep_attack_packets": deep_packets,
        "cross_client_synthesis": {"path": cross_path, "digest": cross["digest"]},
        "hard_obligations": 15, "hard_discharges": [],
        "observer_or_proposal_deltas": 4,
        "soft_advances": ["relative moment separator", "B2 augmentation separator",
                          "receiver-indexed residual schema"],
        "main_conclusion": (
            "All four stable hard-obligation states are unchanged. Four observer/proposal "
            "deltas were recorded and exactly two triggered attacks produced bounded exact "
            "separators. Freshness/order evidence is a digest-chained integrator record, not a "
            "raw transport transcript."),
        "automatic_promotions": 0,
    })
    checks = {
        "four_sentinel_delta_packets": len(sentinel_deltas) == 4,
        "exactly_two_deep_attack_packets": len(deep_packets) == 2,
        "blind_conditioned_parent_chain": all(
            packet_files[row["conditioned_packet"]["path"]]["input"]
            == packet_files[row["conditioned_packet"]["path"].replace("conditioned-output", "conditioned-input")]["digest"]
            and packet_files[row["conditioned_packet"]["path"].replace("conditioned-output", "conditioned-input")]["blind_output_parent"]
            == row["blind_packet"]["digest"]
            for row in (packet_files[item["path"]] for item in sentinel_deltas.values())),
        "fifteen_hard_states_unchanged": sum(
            len(packet_files[item["path"]]["obligation_ids"]) for item in sentinel_deltas.values()) == 15
            and all(packet_files[item["path"]]["hard_obligation_no_op"] for item in sentinel_deltas.values()),
        "full_states_record_non_noop_deltas": all(
            not packet_files[item["path"]]["full_state_no_op"] for item in sentinel_deltas.values()),
        "deep_checks_linked": all(packet["checker"]["digest"] == deep_checks["digest"]
                                  for packet in (kahler_deep, lie_deep)),
        "Kahler_scope_narrow": "x=4" in kahler_deep["scope"] and "V3<->V4" in kahler_deep["scope"],
        "Lie_transfer_not_erased": lie_deep["manual_result"]["multiplicity_four_chain_action_equivariant_transfer"],
        "three_cross_client_residuals": len(cross["shared_residual_signatures"]) == 3,
        "manifest_has_required_versions": bool(manifest["atlas_digest"] and manifest["grammar_digest"]
                                                and manifest["client_specifications"]),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory224-live-halo-panel-v2",
                            "result_digest": result["digest"]}, checks)
    if write:
        for path, packet in packet_files.items(): write_json(ROOT / path, packet)
        write_json(ROOT / "theory224-halo-live.json", result)
        write_json(ROOT / "theory224-halo-live-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "manifest": result["run_manifest"],
                      "hard_discharges": result["hard_discharges"],
                      "soft_advances": result["soft_advances"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
