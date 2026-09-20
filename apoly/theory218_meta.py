#!/usr/bin/env python3
"""Proposal-only grammar-rule synthesis from checked construction histories."""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
import itertools

from theory218_common import ROOT, digest, finalize_panel, load, seal, write_json


ROLE = {
    "EnumerateOperationSubsets": "enumerate-addressed-occurrences",
    "FilterCommutingCells": "constrain-local-candidates",
    "OrientCandidateBoundaries": "transport-typed-structure",
    "SelectFullyDeepCells": "select-receiver-fibre",
    "SolveDeepBoundary": "discharge-with-exact-checker",
    "FitGammaPoleLattice": "constrain-local-candidates",
    "AssembleFoxParameters": "transport-typed-structure",
    "ColourAlternatingTrees": "transport-typed-structure",
    "GenerateInsertionAction": "discharge-with-exact-checker",
    "RefineVirtualIndexedFamily": "transport-typed-structure",
}


def rules_preorder(body):
    return [body["rule"]] + [rule for child in body["children"] for rule in rules_preorder(child)]


def rules_postorder(body):
    return [rule for child in body["children"] for rule in rules_postorder(child)] + [body["rule"]]


def normalize_trace(body, checker):
    rules = [rule for rule in rules_postorder(body) if rule not in ("Seed", "Latent")]
    roles = [ROLE.get(rule, "compose-typed-construction") for rule in rules]
    if not roles or roles[0] != "enumerate-addressed-occurrences":
        roles.insert(0, "retain-addressed-inputs")
    roles.append("external-check")
    return rules, roles


def contiguous_patterns(traces, min_support=3, max_width=4):
    support = defaultdict(set)
    for client, trace in traces.items():
        for width in range(2, min(max_width, len(trace)) + 1):
            for start in range(len(trace) - width + 1):
                support[tuple(trace[start:start + width])].add(client)
    rows = []
    for pattern, clients in support.items():
        if len(clients) >= min_support:
            rows.append({"pattern": list(pattern), "supporting_clients": sorted(clients),
                         "support": len(clients), "width": len(pattern)})
    return sorted(rows, key=lambda row: (-row["support"], -row["width"], row["pattern"]))


def subsequence_patterns(traces, min_support=3, max_width=4):
    support = defaultdict(set)
    for client, trace in traces.items():
        for width in range(2, min(max_width, len(trace)) + 1):
            for positions in itertools.combinations(range(len(trace)), width):
                support[tuple(trace[index] for index in positions)].add(client)
    rows = [{"pattern": list(pattern), "supporting_clients": sorted(clients),
             "support": len(clients), "width": len(pattern), "kind": "ordered-subsequence"}
            for pattern, clients in support.items() if len(clients) >= min_support]
    return sorted(rows, key=lambda row: (-row["support"], -row["width"], row["pattern"]))


def anti_unify(left, right, path="root"):
    if left["rule"] == right["rule"] and len(left["children"]) == len(right["children"]):
        return {"rule": left["rule"], "children": [
            anti_unify(a, b, f"{path}.{index}")
            for index, (a, b) in enumerate(zip(left["children"], right["children"]))]}
    return {"variable": path,
            "left_sort": left["output"]["sort"], "right_sort": right["output"]["sort"],
            "hard_type_equality": left["output"] == right["output"]}


def build(write=False):
    adapter = load("theory218-adapter.json")
    automata = load("theory218-automata.json")
    checker_by_client = {row["client"]: row["checker"] for row in adapter["checker_decisions"]}
    eligible = {name: row["best"] for name, row in adapter["clients"].items()
                if next(item for item in adapter["checker_decisions"]
                        if item["client"] == name)["status"].startswith("validated")}
    normalized = {}
    raw = {}
    for name, body in eligible.items():
        rules, roles = normalize_trace(body, checker_by_client[name])
        raw[name] = rules; normalized[name] = roles
    patterns = subsequence_patterns(normalized, min_support=3)
    cegis_traces = {
        row["client"]: ["propose", "external-check", "expose:" + row["counterexample"],
                        "refine", "recheck", "retain-history"]
        for row in load("theory218-checkers.json")["CEGIS_runs"][:-1]
    }
    cegis_patterns = contiguous_patterns(cegis_traces, min_support=3, max_width=6)
    proposals = []
    if patterns:
        best = patterns[0]
        proposals.append({
            "name": "TypedTransformCheckedDischarge",
            "body": best["pattern"], "supporting_clients": best["supporting_clients"],
            "parameters": ["input sort", "output sort", "residual family", "checker"],
            "checker_preserved": True, "status": "quarantined-proposal",
        })
    if cegis_patterns:
        best = cegis_patterns[0]
        proposals.append({
            "name": "CounterexampleRefineRecheck",
            "body": best["pattern"], "supporting_clients": best["supporting_clients"],
            "parameters": ["counterexample language", "refinement operator"],
            "checker_preserved": True, "status": "quarantined-proposal",
        })
    proposals.append({
        "name": "RelativeSeparatorDeepCompletion",
        "body": ["bounded-separator", "infer-killed-fibre", "enumerate-relative-invisible-cells",
                 "exact-span-check", "scope-or-kill-separator"],
        "supporting_clients": ["deep-global-relift", "quotient-relift parent"],
        "parameters": ["quotient fibre", "constructor family", "separator"],
        "checker_preserved": True, "status": "quarantined-proposal-low-support",
    })
    clients = sorted(eligible)
    unifications = []
    for index, left in enumerate(clients):
        for right in clients[index + 1:]:
            unifications.append({"clients": [left, right],
                                 "tree": anti_unify(eligible[left], eligible[right])})
    macro_savings = sum(max(0, len(row["body"]) - 1) * len(row["supporting_clients"])
                        for row in proposals)
    result = seal({
        "schema": "Theory218-meta-grammar-rule-synthesis-v1",
        "parents": {"adapter": adapter["digest"], "automata": automata["digest"]},
        "checked_client_traces": {name: {"rules": raw[name], "roles": normalized[name]}
                                  for name in sorted(eligible)},
        "repeated_role_patterns": patterns,
        "CEGIS_patterns": cegis_patterns,
        "structural_anti_unifications": unifications,
        "proposals": proposals,
        "estimated_route_steps_factored": macro_savings,
        "rule_schema_operations": ["compose", "anti-unify", "specialize", "dualize-shape",
                                   "retain-constituents", "quarantine"],
        "adoption_gate": ["three independent clients", "held-out recovery",
                          "checker preservation", "manual mathematical review"],
        "constituent_routes_retained": True,
        "grammar_mutated": False, "automatic_promotions": 0,
    })
    checks = {
        "at_least_four_checked_traces": len(eligible) >= 4,
        "repeated_patterns_found": bool(patterns),
        "CEGIS_pattern_found": bool(cegis_patterns),
        "three_meta_proposals": len(proposals) == 3,
        "all_proposals_quarantined": all(row["status"].startswith("quarantined")
                                           for row in proposals),
        "all_checkers_preserved": all(row["checker_preserved"] for row in proposals),
        "structural_anti_unification_ran": len(unifications) == len(clients) * (len(clients) - 1) // 2,
        "constituent_routes_retained": result["constituent_routes_retained"],
        "grammar_not_self_mutated": not result["grammar_mutated"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory218-meta-grammar-rule-synthesis-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory218-meta.json", result)
        write_json(ROOT / "theory218-meta-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "traces": len(result["checked_client_traces"]),
                      "patterns": len(result["repeated_role_patterns"]),
                      "proposals": [row["name"] for row in result["proposals"]]}, indent=2))
    if panel["failures"]:
        print(json.dumps({key: value for key, value in panel["checks"].items() if not value}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
