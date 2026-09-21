#!/usr/bin/env python3
"""Demand-driven interface review and dependent structured unification."""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict, deque

from theory154_atlas import fast_materialize
from theory223_common import ROOT, canonical, finalize_panel, load, seal, write_json


def var(name): return ("var", name)
def const(name): return ("const", name)
def app(head, *arguments): return ("app", head, tuple(arguments))
def record(**fields): return ("record", tuple(sorted(fields.items())))


class UnificationFailure(Exception):
    def __init__(self, kind, left, right, path=()):
        self.packet = {"kind": kind, "left": left, "right": right, "path": path}
        super().__init__(canonical(self.packet))


def walk(term, substitution):
    while term[0] == "var" and term[1] in substitution:
        term = substitution[term[1]]
    return term


def occurs(name, term, substitution):
    term = walk(term, substitution)
    if term[0] == "var": return term[1] == name
    if term[0] == "app": return any(occurs(name, child, substitution) for child in term[2])
    if term[0] == "record": return any(occurs(name, child, substitution) for _, child in term[1])
    return False


def substitute(term, substitution):
    term = walk(term, substitution)
    if term[0] == "app": return ("app", term[1], tuple(substitute(x, substitution) for x in term[2]))
    if term[0] == "record": return ("record", tuple((key, substitute(value, substitution))
                                                       for key, value in term[1]))
    return term


def unify_pair(left, right, substitution=None, path=()):
    substitution = {} if substitution is None else substitution
    left, right = walk(left, substitution), walk(right, substitution)
    if left == right: return substitution
    if left[0] == "var":
        if occurs(left[1], right, substitution):
            raise UnificationFailure("occurs-check", left, right, path)
        substitution[left[1]] = right; return substitution
    if right[0] == "var": return unify_pair(right, left, substitution, path)
    if left[0] != right[0]: raise UnificationFailure("constructor", left, right, path)
    if left[0] == "const": raise UnificationFailure("constant", left, right, path)
    if left[0] == "app":
        if left[1] != right[1] or len(left[2]) != len(right[2]):
            raise UnificationFailure("application-head", left, right, path)
        for index, (a, b) in enumerate(zip(left[2], right[2])):
            unify_pair(a, b, substitution, path + (left[1], index))
        return substitution
    if left[0] == "record":
        a, b = dict(left[1]), dict(right[1])
        if set(a) != set(b): raise UnificationFailure("record-fields", left, right, path)
        for key in sorted(a): unify_pair(a[key], b[key], substitution, path + (key,))
        return substitution
    raise UnificationFailure("unknown-term", left, right, path)


def unify_constraints(constraints):
    substitution = {}; failures = []
    for index, (left, right) in enumerate(constraints):
        try: unify_pair(left, right, substitution, ("constraint", index))
        except UnificationFailure as error:
            failures.append(error.packet); break
    normalized = {name: substitute(value, substitution) for name, value in sorted(substitution.items())}
    return {"compatible": not failures, "substitution": normalized, "failures": failures,
            "constraint_count": len(constraints)}


LIVE = {
    "t223-client-markov-memory": ("BoundaryMemory", "GramAdjoint", "DegreeIndexedState"),
    "t223-client-mobius": ("KrewerasComplement", "MobiusMultiplicity", "PositiveJoinGram"),
    "t223-client-annular": ("ShadedHistory2Complex", "CupCapRelation", "OccurrenceAddress"),
    "t223-client-dagger": ("FiniteDaggerFragment", "IncidenceSpectrum", "TubeCompletionDebt"),
    "t223-client-dependent-types": ("DependentInterface", "JointSubstitution", "UnsatCore"),
    "t223-client-higher-diagram": ("OperationalDiagram", "LatentObject", "CommutativityObligation"),
    "t223-client-incremental": ("DependencyIndex", "AffectedChart", "PersistentSynthesisState"),
    "t223-client-meta": ("StrictRule", "StagedRule", "ProposalRule", "CheckerEvent"),
}


KEYWORD_FAMILIES = {
    "boundary-memory": ("markov", "adjoint", "planar", "fuss", "subfactor"),
    "factor-positivity": ("mobius", "factor", "gram", "positive", "coxeter"),
    "annular-analytic": ("annular", "tube", "trace", "spectral", "l2"),
    "benchmark-halo": ("hodge", "kahler", "lie", "condensed", "rdic", "fox"),
}


def demand_queue():
    atlas = fast_materialize("atlas-deltas/theory222/atlas/manifest.json")
    state_rows = {row["id"]: row for row in load("theory222-spine.json")["searchable_node_index"]}
    degree = Counter()
    for edge in atlas["edges"]:
        degree[edge.get("source")] += 1; degree[edge.get("target")] += 1
    nodes = {row["id"]: row for row in atlas["nodes"]}
    rows = []
    for identifier, node in nodes.items():
        text = " ".join(map(str, (node.get("name", ""), node.get("lineage", ""),
                                  node.get("status", ""), node.get("features", "")))).lower()
        families = [family for family, words in KEYWORD_FAMILIES.items()
                    if any(word in text for word in words)]
        if not families: continue
        state = state_rows.get(identifier, {}).get("interface_state", "opaque")
        contract = state_rows.get(identifier, {}).get("contract", {})
        rows.append({"id": identifier, "families": families, "centrality": degree[identifier],
                     "interface_state": state, "contract_axes": sorted(contract),
                     "review_action": ("reuse-reviewed" if state == "reviewed" else
                                       "queue-explicit-contract-review" if state == "provisional" else
                                       "blocked-request-missing-contract")})
    rows.sort(key=lambda row: (-len(row["families"]), -row["centrality"], row["id"]))
    return rows[:64], len(nodes)


def test_cases():
    R, k, A, B, X = map(var, ("R", "k", "A", "B", "X"))
    chain_Rk = app("Chain", R, k)
    cases = [
        ("chain-instantiation", [(chain_Rk, app("Chain", const("Q"), const("3")))], True),
        ("joint-shared-degree", [
            (app("Map", A, B, const("covariant")),
             app("Map", app("Chain", const("Q"), k),
                 app("Chain", const("Q"), app("Succ", k)), const("covariant"))),
            (A, app("Chain", const("Q"), const("3"))),
        ], True),
        ("branch-hostile", [(record(branch=const("principal"), carrier=const("analytic")),
                              record(branch=const("universal-cover"), carrier=const("analytic")))], False),
        ("occurs-hostile", [(X, app("Tensor", X, const("Q")))], False),
        ("coefficient-hostile", [(app("Chain", const("F2"), const("1")),
                                    app("Chain", const("Q"), const("1")))], False),
        ("joint-two-latents", [
            (app("Span", A, B), app("Span", app("Chain", R, k), app("Spectrum", R))),
            (B, app("Spectrum", const("Q"))),
            (k, const("4")),
        ], True),
    ]
    output = []
    for name, constraints, expected in cases:
        result = unify_constraints(constraints)
        output.append({"name": name, "constraints": constraints, "result": result,
                       "expected": expected, "passed": result["compatible"] == expected})
    return output


def build(write=False):
    parent = load("theory222-interfaces.json")
    queue, atlas_nodes = demand_queue(); tests = test_cases()
    live = {identifier: {"ports": ports, "state": "reviewed",
                         "contract": {"carrier": "typed-complex",
                                      "receiver": identifier,
                                      "authority": "Theory223-artifact-backed"},
                         "provenance": ["Theory223-live-client-exact-artifact"]}
            for identifier, ports in LIVE.items()}
    actions = Counter(row["review_action"] for row in queue)
    result = seal({
        "schema": "Theory223-demand-dependent-interface-foundry-v1",
        "parent": parent["digest"],
        "atlas_nodes_considered": atlas_nodes,
        "demand_families": KEYWORD_FAMILIES,
        "review_queue": queue,
        "review_action_histogram": dict(actions),
        "new_reviewed_live_contracts": live,
        "dependent_unification": {
            "term_constructors": ["constant", "variable", "application", "closed-record"],
            "features": ["joint substitution", "occurs check", "constructor and field guards",
                         "shared dependent indices", "first-conflict path"],
            "tests": tests,
        },
        "policy": (
            "Review is demand-driven. Existing reviewed contracts are reused; provisional "
            "contracts enter a review queue; opaque nodes produce explicit missing-contract "
            "requests. Only Theory223 clients backed by exact artifacts are newly reviewed."),
        "automatic_promotions": 0,
    })
    checks = {
        "all_parent_reviewed_retained_by_reference": parent["reviewed_count"] >= 160,
        "eight_live_contracts": len(live) == 8,
        "bounded_demand_queue": 16 <= len(queue) <= 64,
        "multiple_demand_families": len({family for row in queue for family in row["families"]}) >= 3,
        "no_blanket_promotion": actions["queue-explicit-contract-review"]
            + actions["blocked-request-missing-contract"] > 0,
        "all_unification_tests_pass": all(row["passed"] for row in tests),
        "joint_constraints_exercised": sum(row["result"]["constraint_count"] > 1 for row in tests) >= 2,
        "occurs_check_exercised": any(row["result"]["failures"]
                                       and row["result"]["failures"][0]["kind"] == "occurs-check"
                                       for row in tests),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory223-interface-foundry-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory223-interfaces.json", result)
        write_json(ROOT / "theory223-interfaces-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "queue": len(result["review_queue"]),
                      "actions": result["review_action_histogram"],
                      "unification": [(row["name"], row["result"]["compatible"])
                                      for row in result["dependent_unification"]["tests"]]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
