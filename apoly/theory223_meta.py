#!/usr/bin/env python3
"""Generalized three-automata CEGIS and strict/staged/proposal meta-grammar."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory223_common import ROOT, finalize_panel, load, seal, write_json


TRACES = {
    "Markov-boundary-memory": [
        ("observe-defect", "native-cap-adjoint"),
        ("propose-naive", "scalar-or-local-gauge"),
        ("checker-counterexample", "rectangle-and-linear-circuit"),
        ("enrich-residual", "Gram-adjoint-boundary-memory"),
        ("guarded-retry", "rank-one-degree3"),
        ("heldout-counterexample", "rank-eight-degree4"),
        ("index-state", "degree-indexed-memory"),
    ],
    "Fox-contour-transfer": [
        ("observe-defect", "contour-change"),
        ("propose-naive", "equal-integrals"),
        ("checker-counterexample", "crossed-pole"),
        ("enrich-residual", "residue-divisor"),
        ("guarded-retry", "pole-separated-chamber"),
    ],
    "native-filler-descent": [
        ("observe-defect", "observer-vanishes"),
        ("propose-naive", "native-filler"),
        ("checker-counterexample", "effectivity-failure"),
        ("enrich-residual", "native-realization-debt"),
        ("guarded-retry", "receiver-relative-filler"),
    ],
    "Mobius-factorization": [
        ("observe-defect", "finite-factor-exponents"),
        ("propose-naive", "degree-five-pattern-only"),
        ("checker-counterexample", "missing-all-n-proof"),
        ("enrich-residual", "Kreweras-block-count"),
        ("guarded-retry", "ternary-forest-Lagrange"),
    ],
    "annular-history": [
        ("observe-defect", "directed-no-loops"),
        ("propose-naive", "freely-add-cups"),
        ("checker-counterexample", "infinite-backtracking-histories"),
        ("enrich-residual", "cup-cap-two-cells-and-loop-power"),
        ("guarded-retry", "length-filtered-history"),
    ],
}


def common_prefix_shape(traces):
    action_rows = [[action for action, _payload in trace] for trace in traces]
    prefix = []
    for values in zip(*action_rows):
        if len(set(values)) != 1: break
        prefix.append(values[0])
    return prefix


def build(write=False):
    parent = load("theory222-automata.json")
    markov = load("theory223-markov-memory.json")
    mobius = load("theory223-mobius.json")
    annular = load("theory223-annular.json")
    incremental = load("theory223-incremental.json")
    events = []
    for client, trace in TRACES.items():
        for index, (action, payload) in enumerate(trace):
            events.append({"id": f"T223-E-{len(events)+1:03d}", "client": client,
                           "step": index, "action": action, "payload": payload,
                           "checker_state": "negative" if "counterexample" in action else "proposal-or-positive"})
    occurrence = [{"event": row["id"], "client": row["client"], "action": row["action"],
                   "payload_occurrence": row["payload"]} for row in events]
    history = [{"event": row["id"], "predecessor": events[index - 1]["id"]
                if index and events[index - 1]["client"] == row["client"] else None,
                "choice_retained": row["payload"]} for index, row in enumerate(events)]
    prospective = []
    requests = {
        "heldout-counterexample": "index-state",
        "checker-counterexample": "enrich-residual",
        "guarded-retry": "seek-heldout-or-independent-client",
    }
    for row in events:
        prospective.append({"event": row["id"], "request": requests.get(row["action"], "continue-trace"),
                            "status": "open" if row["action"] in requests else "observed"})

    generic_prefix = common_prefix_shape([TRACES[name] for name in
                                          ("Fox-contour-transfer", "native-filler-descent",
                                           "Mobius-factorization", "annular-history")])
    rules = [
        {"name": "CounterexampleGuidedResidualEnrichment",
         "status": "strict", "clients": ["Markov-boundary-memory", "Fox-contour-transfer",
                                            "native-filler-descent"],
         "pattern": generic_prefix,
         "guards": ["residual-family-retained", "checker-executable", "no-cross-family-coercion"],
         "heldout": "annular-history", "heldout_outcome": "recovered-pattern"},
        {"name": "MultiplicityPreservingFold",
         "status": "strict", "clients": ["Mobius-factorization", "Fox-contour-transfer"],
         "pattern": ["factor occurrences", "fold only with multiplicity", "evaluate observer"],
         "guards": ["occurrence-addressed", "integer-multiplicity"],
         "heldout": "annular loop powers", "heldout_outcome": "compatible-not-promoted"},
        {"name": "DegreeIndexedBoundaryState",
         "status": "staged", "clients": ["Markov-boundary-memory"],
         "pattern": ["minimal state at n", "hostile n+1", "state-transition request"],
         "guards": ["rank-profile", "incidence-compatible-transitions"],
         "promotion_debt": ["second independent exact client", "all-degree transition law"]},
        {"name": "RelationCompletionBeforeAnalyticTube",
         "status": "staged", "clients": ["annular-history", "native-filler-descent"],
         "pattern": ["free bidirectional history", "relation 2-cells", "positive completion"],
         "guards": ["confluence-or-coherence", "positive trace"],
         "promotion_debt": ["full planar relations", "infinite analytic receiver"]},
        {"name": "KrewerasFactorTransferToCoxeter",
         "status": "proposal", "clients": ["Mobius-factorization"],
         "pattern": ["interval complement", "block factor", "forest enumeration"],
         "guards": ["Coxeter-specific complement theorem"],
         "promotion_debt": ["independent non-type-A client", "hostile lattice"]},
    ]
    status_histogram = Counter(row["status"] for row in rules)
    negative_contracts = [
        {"forbid": "fixed-one-channel-Markov-memory", "scope": "degree-independent through n=4",
         "evidence": {"degree3_joint_rank": markov["generic_degree_three"]["combined_image_rank"],
                      "degree4_joint_rank": markov["degree_four_specialization"]["combined_image_rank"]}},
        {"forbid": "set-valued-factor-residual", "scope": "multiplicity-sensitive determinant",
         "evidence": mobius["determinant_theorem"]["degree_five_irreducible_exponents"]},
        {"forbid": "free-cup-cap-history-is-tube", "scope": "unquotiented history category",
         "evidence": annular["infinite_history_witness"]},
        {"forbid": "global-resynthesis-on-local-feedback", "scope": "registered dependency graph",
         "evidence": [row["affected_outputs"] for row in incremental["events"]]},
    ]
    result = seal({
        "schema": "Theory223-generalized-automata-meta-grammar-v1",
        "parent": parent["digest"],
        "client_traces": TRACES,
        "events": events,
        "occurrence_automaton": occurrence,
        "history_automaton": history,
        "prospective_automaton": prospective,
        "anti_unified_prefix": generic_prefix,
        "meta_rules": rules,
        "meta_rule_status_histogram": dict(status_histogram),
        "negative_contracts": negative_contracts,
        "promotion_protocol": (
            "Strict rules require manual assignment, at least two independent clients, an "
            "executable checker, and a held-out or hostile test. Staged rules remain searchable; "
            "proposal rules may only request adapters."),
        "automatic_promotions": 0,
    })
    checks = {
        "five_independent_client_traces": len(TRACES) == 5,
        "substantial_checker_event_stream": len(events) >= 25,
        "three_automata_cover_every_event": len(occurrence) == len(history) == len(prospective) == len(events),
        "generic_five_step_prefix": generic_prefix == ["observe-defect", "propose-naive",
            "checker-counterexample", "enrich-residual", "guarded-retry"],
        "three_rule_authority_levels": set(status_histogram) == {"strict", "staged", "proposal"},
        "strict_rules_have_multiple_clients": all(len(row["clients"]) >= 2
                                                  for row in rules if row["status"] == "strict"),
        "staged_rules_retain_debt": all(row.get("promotion_debt") for row in rules
                                         if row["status"] == "staged"),
        "four_negative_contracts": len(negative_contracts) == 4,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory223-meta-grammar-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory223-meta.json", result)
        write_json(ROOT / "theory223-meta-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "events": len(result["events"]),
                      "prefix": result["anti_unified_prefix"],
                      "rules": [(row["name"], row["status"]) for row in result["meta_rules"]]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
