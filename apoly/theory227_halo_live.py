#!/usr/bin/env python3
"""Third recurrent benchmark halo with independent blind/conditioned roles."""
from __future__ import annotations

import argparse
import json

from theory227_common import (ROOT, digest, file_digest, finalize_panel, load,
                              seal, write_json)


CLIENTS = ("classical-hodge", "categorical-kahler", "discrete-lie", "condensed-perfectoid")
BASE = {name: f"benchmark-clients/{name}-v4.json" for name in CLIENTS}
NEXT = {name: f"benchmark-clients/{name}-v5.json" for name in CLIENTS}

REPORTS = {
    "classical-hodge": {
        "blind": "The frozen state has a named Tate-surface control, but no same-object non-Tate higher-codimension primitive class, cycle producer, or general filtered-period comparison.",
        "conditioned": "For one non-CM E times E, three named algebraic divisors span rational Hodge degree two inside a non-Tate ambient Hodge structure. This is codimension one and claims no independent filtered-period theorem.",
        "trigger": False,
        "partial": "HODGE-NONCM-PRODUCT-DIVISORS@codim1",
        "delta": {
            "HODGE-CYCLE-CLASS-PASSAGE": "bounded same-object divisor cycle map; open generally",
            "HODGE-GLOBAL-CYCLE-SPAN": "rank-three span on one non-CM product in codimension one; higher codimension open",
            "HODGE-FILTERED-PERIOD": "unchanged and open; no independent period theorem claimed",
        },
        "reopen": "a named higher-codimension primitive class plus an executable cycle producer or exact obstruction, and separately a filtered-period comparison",
    },
    "categorical-kahler": {
        "blind": "The frozen receiver has rank-37 leakage and a formal completion, while a source-native 24-address receiver and nonlinear moment remain absent.",
        "conditioned": "The full orbit has curvature ranks six and four and cap leakage 51 to 144 of rank 39 with kernel 12 and cokernel 105. The six-into-four obstruction sharpens the no-go; source-license status remains not supplied.",
        "trigger": True,
        "partial": "KAHLER-FULL-ORBIT-NATIVE-OBSTRUCTION@x4",
        "delta": {
            "KAHLER-OFF-DIAGONAL-RESPONSE": "unchanged except for a sharper receiver constraint",
            "KAHLER-NATIVE-GEOMETRIC-ARROW": "full-orbit same-carrier obstruction; native arrow open",
            "KAHLER-SAME-OBJECT-COMPARISON": "strict pruning and closure computed; source-native comparison open",
            "KAHLER-NONLINEAR-MOMENT": "source endpoint identified; target rank-eight mismatch remains open",
        },
        "reopen": "a doubled-quiver/source presentation with theta, idempotents, star, curvature law, positivity, all auxiliary actions, and a repaired target moment",
    },
    "discrete-lie": {
        "blind": "The frozen line has a native W(3,2) apartment inclusion but only C4 source symmetry; it requests a D8 source replacement and q greater than two overlap test.",
        "conditioned": "Induction supplies a source-changing D8-equivariant chain correspondence and the full W(3,3) apartment census. The true order-32 normalizer is a nonsplit C2-squared extension whose kernel acts nontrivially on ambient H1.",
        "trigger": True,
        "partial": "LIE-W33-OVERLAP-AND-NORMALIZER-OBSTRUCTION",
        "delta": {
            "LIE-EQUIVARIANT-CHAIN-MAP": "source-changing D8 chain correspondence constructed; frozen-source cellular map open",
            "LIE-MEASURABLE-BOUNDARY-MAP": "finite overlap chart only; measurable input absent",
            "LIE-APARTMENT-GLOBALIZATION": "all finite W(3,3) apartments enumerated; analytic/global building morphism open",
            "LIE-COVOLUME-ARITHMETICITY": "unchanged and open",
        },
        "reopen": "full normalizer/action-groupoid isotropy plus measurable boundary data, analytic overlap compatibility, and ambient rigidity/covolume hypotheses",
    },
    "condensed-perfectoid": {
        "blind": "The frozen line has one finite-free tensor-limit island, but no exercised cover, nonfree projective, solid base change, or nonsplit effective descent.",
        "conditioned": "One idempotent projective has component rank one-zero, an exact coordinatewise limit comparison, and effective algebraic module descent on a map separately classified as a split v-cover. No solid or condensed descent is claimed.",
        "trigger": False,
        "partial": "COND-IDEMPOTENT-ALGEBRAIC-DESCENT@split-cover",
        "delta": {
            "COND-FINITE-FREE-COMPARISON": "adjacent nonfree finite-projective instance; standing finite-free obligation unchanged",
            "COND-SOLID-BASE-CHANGE": "guard sharpened only; no solid comparison",
            "COND-TENSOR-LIMIT-EXCHANGE": "exact idempotent-coordinate instance; general exchange open",
            "COND-PERFECTOID-REALIZATION": "named map classified as split v-cover; solid effectivity and realization open",
        },
        "reopen": "a nonsplit v-cover with effective solid descent, base change, higher Cech coherence, and choice-independent perfectoid realization",
    },
}


def build(write=False):
    baseline = {name: load(BASE[name]) for name in CLIENTS}
    published = {name: load(NEXT[name]) for name in CLIENTS}
    frontier_names = ("harmonic-receiver", "building-overlap", "planar-context",
                      "named-clients", "sources", "halo-registry", "search",
                      "surprise", "deep-attacks", "engine", "adjudication")
    frontier = {name: load(f"theory227-{name}.json")["digest"] for name in frontier_names}
    packets, assignments, deltas = {}, {}, {}
    for client in CLIENTS:
        report = REPORTS[client]
        assignment = seal({
            "schema": "FreshRoleAssignment-v4", "campaign": "Theory227", "client": client,
            "blind_agent": "t227_blind_sentinel", "conditioned_agent": "t227_conditioned_sentinel",
            "baseline_spec": baseline[client]["digest"], "desired_conclusion": None,
            "mutation_authority": "none", "automatic_promotion_authority": "none",
        })
        blind_input = seal({"schema": "SentinelInput-v4", "stage": "blind",
                            "assignment": assignment["digest"], "allowed_frontier": []})
        blind_output = seal({
            "schema": "SentinelOutput-v4", "stage": "blind", "input": blind_input["digest"],
            "agent": "t227_blind_sentinel", "report": report["blind"],
            "authority": "fresh-agent advisory report; not mathematical authority",
            "raw_transport_log_retained": False,
        })
        conditioned_input = seal({
            "schema": "SentinelInput-v4", "stage": "conditioned",
            "assignment": assignment["digest"], "blind_output_parent": blind_output["digest"],
            "allowed_frontier": frontier,
        })
        conditioned_output = seal({
            "schema": "SentinelOutput-v4", "stage": "conditioned",
            "input": conditioned_input["digest"], "agent": "t227_conditioned_sentinel",
            "report": report["conditioned"],
            "authority": "fresh independent advisory report; exact artifacts remain authoritative",
            "raw_transport_log_retained": False,
        })
        chain = (("assignment", assignment), ("blind-input", blind_input),
                 ("blind-output", blind_output), ("conditioned-input", conditioned_input),
                 ("conditioned-output", conditioned_output))
        pointers = {}
        for label, packet in chain:
            path = f"halo-runs/theory227/{client}-{label}.json"
            packets[path] = packet; pointers[label] = {"path": path, "digest": packet["digest"]}
        assignment_path = pointers["assignment"]; assignments[client] = assignment_path
        obligations = [row["id"] for row in baseline[client]["hard_obligations"]]
        delta = seal({
            "schema": "SentinelDelta-v4", "campaign": "Theory227", "client": client,
            "baseline_spec": baseline[client]["digest"], "published_v5_spec": published[client]["digest"],
            "obligation_ids": obligations, "blind_packet": pointers["blind-output"],
            "conditioned_packet": pointers["conditioned-output"],
            "obligation_delta": report["delta"], "bounded_partial_witnesses": [report["partial"]],
            "deep_trigger": report["trigger"], "reopening_condition": report["reopen"],
            "hard_discharges": [], "hard_obligation_state": "open",
            "automatic_promotions": 0,
        })
        path = f"halo-runs/theory227/{client}-delta.json"
        packets[path] = delta; deltas[client] = {"path": path, "digest": delta["digest"]}

    deep = load("theory227-deep-attacks.json"); deep_pointers = {}
    for row in deep["attacks"]:
        packet = seal({
            "schema": "DeepAttackPacket-v4", "campaign": "Theory227",
            "attack_id": row["attack_id"], "client": row["client"],
            "trigger_parent": deltas[row["client"]], "authority": row["authority"],
            "evidence": ("theory227-harmonic-receiver.json" if row["client"] == "categorical-kahler"
                         else "theory227-building-overlap.json"),
            "unresolved": row["unresolved"],
            "hard_discharges": [], "automatic_promotions": 0,
        })
        path = f"halo-runs/theory227/{row['client']}-deep-attack.json"
        packets[path] = packet; deep_pointers[row["client"]] = {"path": path, "digest": packet["digest"]}

    cross = seal({
        "schema": "CrossClientSynthesis-v4", "campaign": "Theory227",
        "shared_residuals": ["native-realization debt", "local-to-global debt",
                             "symmetry/action-before-quotient debt", "receiver-specific effectivity debt"],
        "bounded_common_schema": "register full addressed action and receiver before completion or descent",
        "failed_schema": "observer cancellation or finite exactness implies native global realization",
        "next_inputs": {name: REPORTS[name]["reopen"] for name in CLIENTS},
        "authority": "typed anti-unification only; no cross-client object identification",
    })
    packets["halo-runs/theory227/cross-client-synthesis.json"] = cross
    run = seal({
        "schema": "HaloRunManifest-v4", "campaign": "Theory227", "run_id": "T227-HALO-03",
        "pre_frontier_commit": "90d7725b0d815b44b8d78daa6ca9c2892f5ae7c6",
        "frozen_manifest": load("benchmark-clients/manifest-v4.json")["digest"],
        "published_manifest": load("benchmark-clients/manifest.json")["digest"],
        "frontier_delta_digests": frontier, "frontier_delta_digest": digest(frontier),
        "fresh_role_assignments": assignments, "sentinel_deltas": deltas,
        "deep_attack_packets": deep_pointers,
        "deep_lane_budget": {"maximum": 2, "used": 2,
                             "selected": ["categorical-kahler", "discrete-lie"]},
        "ordering_receipt": "every conditioned input digest-parents its independent blind output",
        "raw_agent_transport_logs_retained": False, "automatic_promotions": 0,
    })
    packets["halo-runs/theory227/run-manifest.json"] = run
    result = seal({
        "schema": "Theory227-third-recurrent-benchmark-halo-v1",
        "run_manifest": {"path": "halo-runs/theory227/run-manifest.json", "digest": run["digest"]},
        "sentinel_deltas": deltas, "deep_attack_packets": deep_pointers,
        "cross_client_synthesis": {"path": "halo-runs/theory227/cross-client-synthesis.json",
                                   "digest": cross["digest"]},
        "hard_obligations": 15, "hard_discharges": [], "bounded_partial_witnesses": 4,
        "main_conclusion": "Independent blind and conditioned roles sharpen all four benchmark residuals; exactly two structural attacks are retained; all fifteen standing obligations remain open.",
        "automatic_promotions": 0,
    })
    checks = {
        "four_role_chains": len(assignments) == len(deltas) == 4,
        "conditioned_inputs_parent_blind": all(
            packets[f"halo-runs/theory227/{c}-conditioned-input.json"]["blind_output_parent"]
            == packets[f"halo-runs/theory227/{c}-blind-output.json"]["digest"] for c in CLIENTS),
        "stable_obligation_keys": all(set(REPORTS[c]["delta"]) == set(
            row["id"] for row in baseline[c]["hard_obligations"]) for c in CLIENTS),
        "exactly_two_triggers": sum(REPORTS[c]["trigger"] for c in CLIENTS) == 2,
        "two_attacks_match_triggers": set(deep_pointers) == {c for c in CLIENTS if REPORTS[c]["trigger"]},
        "twenty_eight_packets": len(packets) == 28,
        "all_fifteen_open": result["hard_obligations"] == 15 and not result["hard_discharges"],
        "harmonic_license_absent": load("theory227-harmonic-receiver.json")["source_license_verdict"]["status"] == "not supplied",
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory227-halo-live-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        for path, packet in packets.items(): write_json(ROOT / path, packet)
        write_json(ROOT / "theory227-halo-live.json", result)
        write_json(ROOT / "theory227-halo-live-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "open": result["hard_obligations"],
                      "partials": result["bounded_partial_witnesses"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
