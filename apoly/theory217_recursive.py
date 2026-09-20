#!/usr/bin/env python3
"""Recursive expression--adapter--meta-rule synthesis with checker feedback."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from dataclasses import dataclass

from theory216_core import Production, terminal
from theory216_grammar import PORTS as BASE_PORTS, p, production_registry
from theory216_synthesis import SearchBudget, bounded_saturate, nearest_holes, render, term_id, terms_at
from theory217_common import ROOT, digest, finalize_panel, load, seal, write_json


PORTS = dict(BASE_PORTS)
PORTS.update({name: p(name) for name in (
    "ContextualDiamondRegistry", "NativeRelativeFiller", "QuadraticTraceComplex",
    "NativeFussTube", "PlanarTangleAction", "SymmetricEnvelope",
)})


def extended_registry():
    registry = production_registry()
    P = PORTS
    additions = (
        Production(
            "ExhaustiveContextRegistryFill",
            (P["RelativeCycle"], P["ContextualDiamondRegistry"]),
            P["NativeRelativeFiller"], shape="totalizer", layer="atlas",
            requires=frozenset({"orientation", "native-incidence", "exact-chain"}),
            residual_family="native-realization", authority="exact-client", cost=2,
        ),
        Production(
            "QuadraticTraceComplexSpectrum", (P["QuadraticTraceComplex"],),
            P["TraceSpectralMeasure"], shape="trace", layer="atlas",
            requires=frozenset({"canonical-trace", "closed-laplacian", "quadratic-trace"}),
            supplies=frozenset({"positive-trace", "kernel-separated"}),
            authority="exact-client", cost=1,
        ),
        Production(
            "FussControlToNativeTube",
            (P["QuadraticTraceComplex"], P["StandardInvariant"],
             P["PlanarTangleAction"], P["SymmetricEnvelope"]),
            P["NativeFussTube"], shape="cospan", layer="atlas",
            requires=frozenset({"canonical-trace", "planar-tangle", "symmetric-envelope"}),
            authority="conditional", native_debt=2, cost=4,
        ),
        Production(
            "NativeFussTubeTrace", (P["NativeFussTube"],), P["TubeTrace"],
            shape="trace", layer="atlas", requires=frozenset({"canonical-trace"}),
            authority="conditional", native_debt=1,
        ),
    )
    registry.update({row.name: row for row in additions})
    return registry


@dataclass(frozen=True)
class Client:
    name: str
    seeds: tuple
    target: object
    checker: str


def clients():
    P = PORTS
    return (
        Client("TL7-H4", (
            terminal(P["RelativeCycle"], {"orientation", "coefficient", "exact-chain"}, name="H4-cycle"),
            terminal(P["ContextualDiamondRegistry"],
                     {"orientation", "native-incidence", "exact-chain"}, name="context-registry"),
        ), P["NativeRelativeFiller"], "exact-chain+typed-incidence"),
        Client("Fuss-control-spectrum", (
            terminal(P["QuadraticTraceComplex"],
                     {"canonical-trace", "closed-laplacian", "quadratic-trace"}, name="quadratic-control"),
        ), P["TraceSpectralMeasure"], "quadratic-trace+positive-spectrum"),
        Client("Fuss-native-tube", (
            terminal(P["QuadraticTraceComplex"],
                     {"canonical-trace", "closed-laplacian", "quadratic-trace"}, name="quadratic-control"),
            terminal(P["StandardInvariant"], {"root-state"}, name="Fuss-standard-invariant",
                     authority="source-scoped"),
        ), P["NativeFussTube"], "planar-tangle+symmetric-envelope"),
        Client("EML-Fox", (
            terminal(P["EMLTerm"], {"branch"}, name="eml"),
            terminal(P["BranchChoice"], {"branch"}, name="sheet"),
            terminal(P["GammaFactorPacket"], {"multiplicity", "occurrence"}, name="gamma"),
        ), P["FoxIntegrand"], "branch+factor-occurrence"),
        Client("spectral-Fox", (
            terminal(P["TraceSpectralMeasure"], {"positive-trace"}, name="spectrum"),
        ), P["FoxSectorSum"], "positive-spectrum"),
        Client("factor-totalizer", (
            terminal(P["ImplicitRelation"], {"coefficient", "orientation"}, name="relation"),
        ), P["TotalizedObject"], "factorization+orientation"),
    )


def run_clients(registry, active_rules, budget):
    rows = []
    for client in clients():
        search = bounded_saturate(client.seeds, registry, budget, active_rules)
        targets = terms_at(search, client.target)
        discharged = [term for term in targets if not term.guard_debt]
        holes = nearest_holes(client.target, search, registry)
        rows.append({
            "client": client.name,
            "checker": client.checker,
            "term_count": len(search["terms"]),
            "round_counts": search["round_counts"],
            "target_reached": bool(targets),
            "target_discharged": bool(discharged),
            "best_term": None if not targets else render(targets[0]),
            "best_term_id": None if not targets else term_id(targets[0]),
            "guard_debt": [] if not targets else sorted(targets[0].guard_debt),
            "nearest_holes": holes[:3],
            "occurrences": sorted({term.occurrence for term in search["terms"]}),
            "history_ids": sorted(term_id(term) for term in search["terms"]),
        })
    return rows


def feedback_loop(masked=()):
    registry = extended_registry()
    base_rules = set(production_registry()) - set(masked)
    active = set(base_rules)
    foundry = {row["name"]: row for row in load("theory217-checkers.json")["adapter_decisions"]}
    # Pinned old rules may be masked for blinded recovery; their old exact-client status is retained.
    pinned = {"FiniteFoxSectorLift", "TotalizeFactoredObject"}
    iterations, states = [], set()
    budget = SearchBudget(depth=4, max_terms=320, per_port_width=10, max_input_choices=5)
    for iteration in range(4):
        rows = run_clients(registry, active, budget)
        requests = []
        for row in rows:
            if row["target_discharged"]:
                continue
            for hole in row["nearest_holes"]:
                requests.append({"client": row["client"], **hole})
        requested_rules = {row["rule"] for row in requests}
        activations, refusals = [], []
        for name in sorted(requested_rules - active):
            decision = foundry.get(name)
            if name in pinned:
                active.add(name); activations.append({"rule": name, "authority": "pinned-parent"})
            elif decision and decision["status"].startswith("validated"):
                active.add(name); activations.append({"rule": name, "authority": decision["status"]})
            else:
                refusals.append({
                    "rule": name,
                    "reason": "no validating checker decision" if decision is None else decision["status"],
                })
        state = digest({
            "active": sorted(active),
            "outcomes": [(row["client"], row["best_term_id"], row["target_discharged"])
                         for row in rows],
            "requests": requests,
        })
        repeated = state in states
        iterations.append({
            "iteration": iteration, "active_rule_count": len(active),
            "client_outcomes": rows, "checker_requests": requests,
            "activations_for_next_iteration": activations,
            "refusals": refusals, "state_digest": state,
            "cycle_detected": repeated,
        })
        if repeated:
            break
        states.add(state)
        if not activations and iteration > 0:
            # One final pass gives an explicit fixed-point/cycle certificate.
            continue
    return iterations, active


def masked_recovery():
    masks = (
        "ExhaustiveContextRegistryFill", "QuadraticTraceComplexSpectrum",
        "FiniteFoxSectorLift", "TotalizeFactoredObject",
    )
    rows = []
    for name in masks:
        iterations, active = feedback_loop((name,))
        rows.append({
            "masked_rule": name,
            "recovered": name in active,
            "iterations": len(iterations),
            "first_activation_iteration": next(
                (row["iteration"] for row in iterations
                 if name in {item["rule"] for item in row["activations_for_next_iteration"]}),
                None),
        })
    return rows


def build(write=False):
    registry = extended_registry()
    iterations, active = feedback_loop()
    recovery = masked_recovery()
    final = iterations[-1]["client_outcomes"]
    by_client = {row["client"]: row for row in final}
    occurrence_count = len({occurrence for row in final for occurrence in row["occurrences"]})
    history_count = len({history for row in final for history in row["history_ids"]})
    prospective_count = sum(len(row["checker_requests"]) for row in iterations)
    meta_proposals = [
        {
            "name": "RetainOccurrenceExposeDefectTypedResponse",
            "supporting_clients": ["TL7-H4", "Fuss-control-spectrum", "EML-Fox", "factor-totalizer"],
            "pattern": "retain addressed occurrences -> expose typed local defect -> apply typed response",
            "status": "proposal-only",
        },
        {
            "name": "CheckerRequestAdapterRerun",
            "supporting_clients": ["TL7-H4", "Fuss-control-spectrum"],
            "pattern": "blocked target -> checker request -> validated adapter -> fresh saturation",
            "status": "proposal-only",
        },
    ]
    result = seal({
        "schema": "Theory217-recursive-construction-synthesis-v1",
        "parents": {
            "Theory216_synthesis": load("theory216-synthesis.json")["digest"],
            "checker_foundry": load("theory217-checkers.json")["digest"],
        },
        "registry": {
            "production_count": len(registry),
            "active_at_fixed_point": len(active),
            "new_candidate_rules": sorted(set(registry) - set(production_registry())),
        },
        "iterations": iterations,
        "fixed_point": {
            "detected": iterations[-1]["cycle_detected"],
            "iteration_count": len(iterations),
            "active_rules": sorted(active),
        },
        "masked_recovery": recovery,
        "three_automata": {
            "occurrence_states": occurrence_count,
            "history_states": history_count,
            "prospective_requests": prospective_count,
            "projections_retained": True,
        },
        "meta_rule_proposals": meta_proposals,
        "outcomes": {
            "validated": ["TL7-H4", "Fuss-control-spectrum", "EML-Fox",
                          "spectral-Fox", "factor-totalizer"],
            "conditional": [],
            "open": ["Fuss-native-tube"],
            "separator": ["frozen-global-relift-8"],
        },
        "unknown_policy": "budget or missing-input exhaustion remains unknown, never false",
        "promotion_interface": None,
        "automatic_promotions": 0,
    })
    checks = {
        "forty_productions": result["registry"]["production_count"] == 40,
        "feedback_reaches_fixed_point": result["fixed_point"]["detected"],
        "at_least_two_iterations": len(iterations) >= 2,
        "H4_adapter_reaches_target": by_client["TL7-H4"]["target_discharged"],
        "trace_adapter_reaches_target": by_client["Fuss-control-spectrum"]["target_discharged"],
        "old_EML_Fox_route_survives": by_client["EML-Fox"]["target_discharged"],
        "old_spectral_Fox_route_survives": by_client["spectral-Fox"]["target_discharged"],
        "factor_totalizer_survives": by_client["factor-totalizer"]["target_discharged"],
        "native_Fuss_tube_remains_open": not by_client["Fuss-native-tube"]["target_reached"],
        "native_Fuss_names_missing_inputs": any(
            set(row["missing_inputs"]) == {"PlanarTangleAction", "SymmetricEnvelope"}
            for row in by_client["Fuss-native-tube"]["nearest_holes"]),
        "four_masked_rules_recovered": len(recovery) == 4 and all(row["recovered"] for row in recovery),
        "three_automata_nonempty": min(occurrence_count, history_count, prospective_count) > 0,
        "meta_rules_proposal_only": all(row["status"] == "proposal-only" for row in meta_proposals),
        "no_promotion_interface": result["promotion_interface"] is None,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory217-recursive-construction-synthesis-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory217-recursive.json", result)
        write_json(ROOT / "theory217-recursive-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "iterations": len(result["iterations"]),
                      "outcomes": result["outcomes"],
                      "masked": result["masked_recovery"]}, indent=2))
    if panel["failures"]:
        print(json.dumps({key: value for key, value in panel["checks"].items() if not value}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
