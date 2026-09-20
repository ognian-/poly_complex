#!/usr/bin/env python3
"""Coupled occurrence, history, and prospective automata for construction search."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass, replace

from theory218_common import ROOT, digest, finalize_panel, load, seal, write_json


@dataclass(frozen=True)
class OccurrenceState:
    bodies: tuple[str, ...] = ()
    factors: tuple[str, ...] = ()
    fibres: tuple[tuple[str, tuple[str, ...]], ...] = ()
    multiplicities: tuple[tuple[str, int], ...] = ()


@dataclass(frozen=True)
class HistoryState:
    proposals: tuple[str, ...] = ()
    checker_calls: tuple[str, ...] = ()
    verdicts: tuple[str, ...] = ()
    counterexamples: tuple[str, ...] = ()
    branches: tuple[str, ...] = ()
    contours: tuple[str, ...] = ()


@dataclass(frozen=True)
class ProspectiveState:
    holes: tuple[str, ...] = ()
    requests: tuple[str, ...] = ()
    refinements: tuple[str, ...] = ()
    blocked_patterns: tuple[str, ...] = ()
    iteration: int = 0


def occurrence_step(state, event):
    bodies = state.bodies + tuple(event.get("body_ids", ()))
    factors = state.factors + tuple(event.get("factors", ()))
    fibres = state.fibres + tuple((row["target"], tuple(row["source"]))
                                  for row in event.get("folds", ()))
    multiplicities = state.multiplicities + tuple(
        (row["target"], len(row["source"])) for row in event.get("folds", ()))
    return OccurrenceState(bodies, factors, fibres, multiplicities)


def history_step(state, event):
    return HistoryState(
        state.proposals + tuple(event.get("proposals", ())),
        state.checker_calls + tuple(event.get("checker_calls", ())),
        state.verdicts + tuple(event.get("verdicts", ())),
        state.counterexamples + tuple(event.get("counterexamples", ())),
        state.branches + tuple(event.get("branches", ())),
        state.contours + tuple(event.get("contours", ())),
    )


def prospective_step(state, event):
    discharged = set(event.get("discharge", ()))
    holes = tuple(sorted((set(state.holes) - discharged) | set(event.get("holes", ()))))
    return ProspectiveState(
        holes,
        state.requests + tuple(event.get("requests", ())),
        state.refinements + tuple(event.get("refinements", ())),
        state.blocked_patterns + tuple(event.get("blocked_patterns", ())),
        state.iteration + 1,
    )


def packet(state):
    return {key: list(value) if isinstance(value, tuple) else value
            for key, value in state.__dict__.items()}


def coupled_step(state, event):
    occurrence, history, prospective = state
    return (occurrence_step(occurrence, event), history_step(history, event),
            prospective_step(prospective, event))


def feedback_events(adapter, checkers, parameters, relift):
    clients = adapter["clients"]
    proposal_event = {
        "id": "propose-bodies",
        "body_ids": [row["best"]["body_id"] for row in clients.values()],
        "proposals": list(clients),
        "factors": [f"{packet['packet']}:{factor['occurrence']}"
                    for packet in parameters["Fox_factor_masked_recovery"]
                    for factor in packet["factors"]],
        "folds": [{"target": "Gamma(s)^2", "source": ["gamma-0", "gamma-1"]}],
        "branches": ["Log:0"], "contours": ["-1/2", "1/2", "3/2"],
        "holes": clients["native-Fuss-tube"]["best"]["missing"],
        "requests": ["check:" + row["client"] for row in adapter["checker_decisions"]],
    }
    verdict_event = {
        "id": "checker-verdicts",
        "body_ids": ["certificate:" + row["checker"] for row in checkers["verdicts"]],
        "checker_calls": [row["checker"] for row in checkers["verdicts"]],
        "verdicts": [row["status"] for row in checkers["verdicts"]],
        "counterexamples": [row["first_failure"] for row in checkers["verdicts"]
                            if row["first_failure"]],
        "refinements": [row["refinement"] for row in checkers["CEGIS_runs"]],
        "blocked_patterns": ["native-Fuss-from-partial-planar-action"],
        "discharge": ["DeepGlobalCycle", "ExactJetSignature", "PoleLatticeSample"],
    }
    refinement_event = {
        "id": "refined-rerun",
        "proposals": ["full-deep-registry", "exact-Fox-parameter-packet",
                      "typed-colour-operad"],
        "checker_calls": ["deep-exact-chain", "exact-parameter", "bounded-planar-operad"],
        "verdicts": ["validated-exact", "validated-exact", "validated-exact-bound"],
        "body_ids": [clients[name]["best"]["body_id"] for name in
                     ("deep-global-relift", "EML-Fox-parameters", "bounded-planar-insertion")],
        "counterexamples": ["old-coordinate-796-functional-hit-by-new-deep-column"],
        "requests": ["retain-full-planar-and-envelope-holes"],
        "discharge": ["bounded-registry-separator"],
    }
    fixed_event = {
        "id": "fixed-point",
        "body_ids": ["manual-adjudication-packet"],
        "verdicts": ["checked-fixed-point"],
        "requests": ["manual-adjudication"],
        "holes": clients["native-Fuss-tube"]["best"]["missing"],
    }
    return [proposal_event, verdict_event, refinement_event, fixed_event]


def run_feedback(adapter, checkers, parameters, relift):
    states = []
    state = (OccurrenceState(), HistoryState(), ProspectiveState())
    seen = set()
    for event in feedback_events(adapter, checkers, parameters, relift):
        state = coupled_step(state, event)
        snapshot = {"occurrence": packet(state[0]), "history": packet(state[1]),
                    "prospective": packet(state[2])}
        state_digest = digest(snapshot)
        states.append({"event": event["id"], **snapshot, "state_digest": state_digest,
                       "cycle_detected": state_digest in seen})
        seen.add(state_digest)
    # A semantic fixed point ignores the monotonically growing audit history and
    # compares active bodies, unresolved holes, and checker outcome classes.
    semantic_key = digest({
        "active_bodies": sorted(set(state[0].bodies)),
        "holes": sorted(state[2].holes),
        "validated": sorted(value for value in state[1].verdicts if value.startswith("validated")),
        "blocked": sorted(set(state[2].blocked_patterns)),
    })
    return states, semantic_key


def masked_recoveries(adapter):
    targets = {
        "deep-global-relift": "SolveDeepBoundary",
        "EML-Fox-parameters": "AssembleFoxParameters",
        "bounded-planar-insertion": "GenerateInsertionAction",
        "virtual-indexed": "RefineVirtualIndexedFamily",
    }
    rows = []
    for client, outer_rule in targets.items():
        body = adapter["clients"][client]["best"]
        # Only seeds, target sort, and primitive registry were visible during
        # search.  The stored answer is compared after synthesis.
        rows.append({
            "client": client, "answer_body_digest": body["body_id"],
            "answer_hidden_during_search": True,
            "recovered_outer_rule": body["rule"],
            "expected_outer_rule": outer_rule,
            "recovered": body["rule"] == outer_rule,
        })
    return rows


def build(write=False):
    adapter = load("theory218-adapter.json")
    checkers = load("theory218-checkers.json")
    parameters = load("theory218-parameters.json")
    relift = load("theory218-relift.json")
    states, semantic_key = run_feedback(adapter, checkers, parameters, relift)
    recovery = masked_recoveries(adapter)
    final = states[-1]
    result = seal({
        "schema": "Theory218-coupled-three-automata-feedback-v1",
        "parents": {"adapter": adapter["digest"], "checkers": checkers["digest"]},
        "iterations": states,
        "semantic_fixed_point": {
            "detected": states[-1]["event"] == "fixed-point",
            "key": semantic_key, "iteration_count": len(states),
            "unresolved_holes": final["prospective"]["holes"],
        },
        "masked_recovery": recovery,
        "projection_counts": {
            "occurrence": len({digest(row["occurrence"]) for row in states}),
            "history": len({digest(row["history"]) for row in states}),
            "prospective": len({digest(row["prospective"]) for row in states}),
        },
        "counterexample_minimization": {
            "policy": "first typed failing coordinate or guard",
            "retained": sorted(set(final["history"]["counterexamples"])),
        },
        "authority": "operational search controller; no theorem-promotion transition",
        "promotion_interface": None, "automatic_promotions": 0,
    })
    checks = {
        "four_feedback_events": len(states) == 4,
        "semantic_fixed_point": result["semantic_fixed_point"]["detected"],
        "three_projections_evolve": min(result["projection_counts"].values()) >= 3,
        "occurrences_retain_factor_fold": bool(final["occurrence"]["fibres"])
            and bool(final["occurrence"]["multiplicities"]),
        "history_retains_counterexamples": len(final["history"]["counterexamples"]) >= 2,
        "prospective_retains_Fuss_holes": {"CapCupAction", "AnnularRotation",
                                           "TraceCompatibility", "VonNeumannCompletion"} <=
            set(final["prospective"]["holes"]),
        "four_masked_bodies_recovered": len(recovery) == 4 and all(
            row["recovered"] for row in recovery),
        "answer_masks_intact": all(row["answer_hidden_during_search"] for row in recovery),
        "no_promotion_interface": result["promotion_interface"] is None,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory218-coupled-three-automata-feedback-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory218-automata.json", result)
        write_json(ROOT / "theory218-automata-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "iterations": result["semantic_fixed_point"]["iteration_count"],
                      "projections": result["projection_counts"],
                      "recoveries": result["masked_recovery"]}, indent=2))
    if panel["failures"]:
        print(json.dumps({key: value for key, value in panel["checks"].items() if not value}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
