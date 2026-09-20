#!/usr/bin/env python3
"""Occurrence, history, and prospective automata over construction AST events."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass, replace

from theory216_common import ROOT, finalize_panel, load, seal, write_json


@dataclass(frozen=True)
class OccurrenceState:
    live: tuple[str, ...]
    fibres: tuple[tuple[str, tuple[str, ...]], ...] = ()
    multiplicities: tuple[tuple[str, int], ...] = ()


@dataclass(frozen=True)
class HistoryState:
    rules: tuple[str, ...] = ()
    branches: tuple[str, ...] = ()
    contours: tuple[str, ...] = ()
    corrections: tuple[str, ...] = ()


@dataclass(frozen=True)
class ProspectiveState:
    holes: tuple[str, ...] = ()
    counterexamples: tuple[str, ...] = ()
    requests: tuple[str, ...] = ()
    iteration: int = 0


def occurrence_step(state, event):
    kind = event["kind"]
    if kind == "refine":
        return replace(state, live=tuple(sorted(set(state.live) | set(event["children"]))))
    if kind == "fold":
        source = tuple(event["source"]); target = event["target"]
        live = tuple(sorted((set(state.live) - set(source)) | {target}))
        fibres = state.fibres + ((target, source),)
        multiplicities = state.multiplicities + ((target, len(source)),)
        return OccurrenceState(live, fibres, multiplicities)
    return state


def history_step(state, event):
    rules = state.rules + ((event["rule"],) if event.get("rule") else ())
    branches = state.branches + ((event["branch"],) if event.get("branch") else ())
    contours = state.contours + ((event["contour"],) if event.get("contour") else ())
    corrections = state.corrections + ((event["correction"],) if event.get("correction") else ())
    return HistoryState(rules, branches, contours, corrections)


def prospective_step(state, event):
    holes = tuple(sorted((set(state.holes) - set(event.get("discharge", ()))) |
                         set(event.get("holes", ()))))
    counterexamples = state.counterexamples + tuple(event.get("counterexamples", ()))
    requests = state.requests + tuple(event.get("requests", ()))
    return ProspectiveState(holes, counterexamples, requests, state.iteration + 1)


def guarded_product(events):
    occurrence = OccurrenceState(("source",))
    history = HistoryState(); prospective = ProspectiveState()
    states = []
    for event in events:
        occurrence = occurrence_step(occurrence, event)
        history = history_step(history, event)
        prospective = prospective_step(prospective, event)
        states.append({
            "event": event["id"], "occurrence": occurrence.__dict__,
            "history": history.__dict__, "prospective": prospective.__dict__,
        })
    return states


CLIENT_TRACES = {
    "Fox-contour": {
        "operators": ["retain-pole-occurrence", "expose-crossed-pole-defect", "apply-residue-response"],
        "guards": ["occurrence", "multiplicity", "orientation", "contour"],
        "residual": "fox",
    },
    "folded-EML": {
        "operators": ["retain-term-occurrence", "expose-collision-defect", "apply-jet-response"],
        "guards": ["occurrence", "multiplicity", "branch"],
        "residual": "fold",
    },
    "contextual-H4": {
        "operators": ["retain-facet-occurrence", "expose-boundary-defect", "apply-filler-response"],
        "guards": ["occurrence", "orientation", "native-incidence"],
        "residual": "native-realization",
    },
    "factorization": {
        "operators": ["retain-factor-occurrence", "expose-syzygy-defect", "apply-correction-response"],
        "guards": ["occurrence", "coefficient", "multiplicity"],
        "residual": "factorization",
    },
}


def role(operator):
    if operator.startswith("retain-"):
        return "retain-addressed-occurrence"
    if operator.startswith("expose-"):
        return "expose-local-defect"
    if operator.startswith("apply-"):
        return "apply-typed-response"
    return "operator-hole"


def anti_unify(clients):
    normalized = {name: [role(operator) for operator in row["operators"]]
                  for name, row in clients.items()}
    patterns = {tuple(value) for value in normalized.values()}
    common_guards = sorted(set.intersection(*(set(row["guards"]) for row in clients.values())))
    if len(patterns) == 1 and len(clients) >= 3:
        return {
            "name": "OccurrenceDefectResponse",
            "schema": list(next(iter(patterns))),
            "clients": sorted(clients), "client_count": len(clients),
            "common_guards": common_guards,
            "residual_parameter": sorted({row["residual"] for row in clients.values()}),
            "authority": "proposal",
            "constituent_routes_retained": True,
        }
    return None


def build(write=False):
    events = [
        {"id": "e0", "kind": "refine", "children": ["factor:0", "factor:1"],
         "rule": "GammaFactorsToRatio", "holes": ["contour"]},
        {"id": "e1", "kind": "fold", "source": ["factor:0", "factor:1"],
         "target": "pole:double", "rule": "GammaRatioToPoles", "branch": "Log:0",
         "holes": ["orientation"]},
        {"id": "e2", "kind": "observe", "rule": "EnumerateCrossedPoles",
         "contour": "L->L-prime", "counterexamples": ["orientation-erasure"],
         "requests": ["restore-oriented-contour"]},
        {"id": "e3", "kind": "observe", "rule": "EvaluateCrossedResidues",
         "correction": "sum-residues", "discharge": ["contour", "orientation"]},
    ]
    product = guarded_product(events)
    macro = anti_unify(CLIENT_TRACES)
    negative = anti_unify({key: value for key, value in CLIENT_TRACES.items() if key in ("Fox-contour", "folded-EML")})
    result = seal({
        "schema": "Theory216-three-automata-meta-grammar-v1",
        "parents": {"disconnected": load("theory216-disconnected.json")["digest"]},
        "events": events, "reachable_product_states": product,
        "projection_counts": {
            "occurrence": len({json.dumps(row["occurrence"], sort_keys=True) for row in product}),
            "history": len({json.dumps(row["history"], sort_keys=True) for row in product}),
            "prospective": len({json.dumps(row["prospective"], sort_keys=True) for row in product}),
        },
        "client_traces": CLIENT_TRACES,
        "anti_unified_macro": macro,
        "two_client_negative": negative,
        "gates": {"minimum_independent_clients": 3,
                  "same_role_shape": True, "residual_is_parameter_not_erased": True},
        "weight_semantics": "visibility priority only; never probability of truth",
        "automatic_promotions": 0,
    })
    checks = {
        "four_reachable_states": len(product) == 4,
        "occurrence_fibre_retained": product[-1]["occurrence"]["fibres"] == (
            ("pole:double", ("factor:0", "factor:1")),),
        "multiplicity_retained": product[-1]["occurrence"]["multiplicities"] == (
            ("pole:double", 2),),
        "history_retains_four_rules": len(product[-1]["history"]["rules"]) == 4,
        "prospective_no_error_sink": product[-1]["prospective"]["counterexamples"] == (
            "orientation-erasure",),
        "projections_remain_distinct": all(value >= 2 for value in result["projection_counts"].values()),
        "macro_has_four_clients": macro is not None and macro["client_count"] == 4,
        "macro_retains_routes": macro is not None and macro["constituent_routes_retained"],
        "two_clients_fail_gate": negative is None,
        "macro_is_proposal": macro is not None and macro["authority"] == "proposal",
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory216-three-automata-meta-grammar-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory216-automata.json", result)
        write_json(ROOT / "theory216-automata-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "states": len(result["reachable_product_states"]),
                      "macro": result["anti_unified_macro"]["name"]}, indent=2))
    if panel["failures"]:
        print(json.dumps({key: val for key, val in panel["checks"].items() if not val}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
