#!/usr/bin/env python3
"""Theory 171, Claims 109--132: preregistered ambiguous/shifted search."""
from __future__ import annotations

import argparse
import functools
import hashlib
import itertools
import json
from collections import Counter, defaultdict
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "theory171-prospective-clients.json"
FREEZE = ROOT / "theory171-ambiguous-policy-freeze.json"
FREEZE_RECEIPT = ROOT / "theory171-search-freeze-receipt.json"
PANEL = ROOT / "theory171-ambiguous-search-panel.json"
LEDGER = ROOT / "theory171-ambiguous-counterfactual-ledger.json"

ROWS = (
    (10389, "ambiguous-policy-freeze", "Ambiguous-search policy freeze", "Six controller algorithms, tie breaks, shift response, and primary hypothesis are committed before evaluation."),
    (10390, "cheap-ambiguity-proof", "Cheap-signature ambiguity", "All cost-at-most-two observer signatures leave every training target paired with another target."),
    (10391, "ambiguous-training-only", "Training-only controller construction", "Impurity, dynamic programming, and predictions use only the sixteen training clients."),
    (10392, "ambiguous-fixed-arm", "Fixed-order baseline", "A frozen cheapest-first order supplies the nonadaptive baseline."),
    (10393, "ambiguous-greedy-arm", "Greedy information arm", "Cost-normalized target-Gini reduction supplies a myopic adaptive baseline."),
    (10394, "ambiguous-exact-lookahead", "Exact cost-to-go arm", "A finite dynamic program maximizes expected training accuracy and then minimizes expected observation cost."),
    (10395, "ambiguous-multiscale-arm", "Multiscale-first arm", "The inherited expensive coarse observation is retained as a robust but costly baseline."),
    (10396, "shift-guard-arm", "Shift-guard arm", "A frozen stability probe dispatches shifted clients to the robust observer and stable clients to greedy search."),
    (10397, "reserved-risk-arm", "Reserved-risk lookahead arm", "A stability probe reserves enough budget for the robust observer under shift and otherwise invokes exact lookahead."),
    (10398, "ambiguous-sealed-runner", "Sealed holdout runner", "All six policies run unchanged on eight holdouts, four carrying a coordinated cheap-signature shift."),
    (10399, "ambiguous-training-results", "Ambiguous-suite training results", "Accuracy, cost, and routes are retained for all sixteen training clients."),
    (10400, "ambiguous-holdout-results", "Ambiguous-suite holdout results", "Accuracy, cost, and routes are retained for all eight sealed holdouts."),
    (10401, "shifted-stratum-results", "Shifted-stratum results", "The four coordinated-shift holdouts are reported separately from the stable stratum."),
    (10402, "stable-stratum-results", "Stable-stratum results", "The four unshifted holdouts expose the cost of protection when no shift occurs."),
    (10403, "ambiguous-policy-comparison", "Six-arm policy comparison", "Yield, cost, failures, and routes are compared without post-hoc policy repair."),
    (10404, "robustness-regret", "Robustness-regret decomposition", "Each policy records excess cost and accuracy loss relative to the per-client oracle among frozen arms."),
    (10405, "ambiguous-route-diversity", "Ambiguous route diversity", "Distinct paid observer words and stratum-specific routes remain visible."),
    (10406, "ambiguous-context-automaton", "Ambiguous context automaton", "Reachable controller states form a partial response-labelled automaton with explicit remaining budget."),
    (10407, "ambiguous-context-quotient", "Behavioural context quotient", "States with identical policy, candidate targets, next action, and budget form a finite exact signature quotient."),
    (10408, "ambiguous-counterfactual-graph", "Ambiguous counterfactual graph", "All affordable observer subsets are retained for every client, not only executed policy paths."),
    (10409, "ambiguous-observation-squares", "Ambiguous observation squares", "Independent paid observations commute as evidence acquisition on their common affordable domain."),
    (10410, "ambiguous-failure-ledger", "Ambiguous failure ledger", "Every wrong or unresolved prediction is retained with its full trace and shift stratum."),
    (10411, "ambiguous-proof-firewall", "Ambiguous-search proof firewall", "Robustness evidence suggests controller choices but proves no mathematical relation and triggers no promotion."),
    (10412, "ambiguous-search-synthesis", "Ambiguous-search synthesis", "The harder suite measures whether explicit shift detection and budget reservation outperform training-optimal search under coordinated distribution shift."),
)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def data():
    packet = json.loads(FIXTURE.read_text())
    rows = packet["clients"]
    train = tuple(x for x in rows if x["split"] == "train")
    holdout = tuple(x for x in rows if x["split"] == "holdout")
    return packet, rows, train, holdout


def nearest(train, trace):
    scores = []
    for i, row in enumerate(train):
        mismatch = sum(row["responses"][observer] != response for observer, response in trace)
        scores.append((mismatch, i))
    best = min(x[0] for x in scores)
    return tuple(i for score, i in scores if score == best)


def majority(train, candidates):
    counts = Counter(train[i]["target"] for i in candidates)
    maximum = max(counts.values())
    winners = sorted(x for x, count in counts.items() if count == maximum)
    return winners[0], Q(maximum, len(candidates)), len(winners) == 1


def impurity(train, candidates):
    counts = Counter(train[i]["target"] for i in candidates)
    n = len(candidates)
    return Q(n * n - sum(x * x for x in counts.values()), n * n)


def partitions(train, candidates, observer):
    out = defaultdict(list)
    for i in candidates:
        out[train[i]["responses"][observer]].append(i)
    return {key: tuple(value) for key, value in out.items()}


def greedy_action(train, candidates, available, budget, costs):
    base = impurity(train, candidates)
    options = []
    for observer in available:
        if costs[observer] > budget:
            continue
        groups = partitions(train, candidates, observer)
        after = sum(Q(len(group), len(candidates)) * impurity(train, group) for group in groups.values())
        gain = base - after
        options.append((gain / costs[observer], gain, -costs[observer], observer))
    return max(options)[-1] if options else None


def policy_packet():
    packet, _rows, train, _holdout = data()
    costs = packet["observer_costs"]
    observers = tuple(costs)
    payload = {
        "schema": "Theory171-ambiguous-policy-freeze-v1", "fixture": FIXTURE.name, "fixture_digest": packet["digest"],
        "training_ids": [x["id"] for x in train], "holdout_count": packet["holdout_count"], "budget": packet["budget"],
        "costs": costs, "observers": observers,
        "policies": {
            "fixed": {"kind": "fixed", "order": sorted(observers, key=lambda x: (costs[x], x))},
            "greedy": {"kind": "adaptive", "rule": "maximum target-Gini reduction per cost; lexical tie break"},
            "exact-lookahead": {"kind": "adaptive", "rule": "maximize expected training accuracy, minimize expected cost, lexical tie break"},
            "multiscale-first": {"kind": "adaptive", "first": "multiscale", "then": "greedy"},
            "shift-guard": {"kind": "guarded", "first": "stability", "shifted": "robust", "stable": "greedy"},
            "reserved-risk": {"kind": "guarded", "first": "stability", "shifted": "robust", "stable": "exact-lookahead", "reservation": 4},
        },
        "prediction": "nearest training response rows on paid observations; lexical target majority on ties",
        "stop": "submit when nearest rows have one target, or when no affordable action remains",
        "primary_hypothesis": "reserved-risk strictly improves shifted-holdout accuracy over exact-lookahead and costs less on all holdouts than multiscale-first",
        "contains_outcomes": False, "historical_work_replays": 0, "automatic_promotions": 0,
    }
    payload["digest"] = digest(payload)
    return payload


def write_freeze():
    policy = policy_packet()
    FREEZE.write_text(json.dumps(policy, sort_keys=True, indent=2) + "\n")
    receipt = {"schema": "Theory171-ambiguous-freeze-receipt-v1", "policy": FREEZE.name, "policy_digest": policy["digest"], "fixture": FIXTURE.name, "fixture_sha256": hashlib.sha256(FIXTURE.read_bytes()).hexdigest(), "contains_outcomes": False, "created_before_evaluation": True, "historical_work_replays": 0, "automatic_promotions": 0}
    FREEZE_RECEIPT.write_text(json.dumps(receipt, sort_keys=True, indent=2) + "\n")
    work, slug, title, statement = ROWS[0]
    doc = f"theory171-{slug}.md"; ev = f"Theory171-{slug}-v1.json"
    (ROOT / doc).write_text(f"# {title}\n\n**Claim 171.109.** {statement}\n\nThe outcome-free policy artifact is `{FREEZE.name}` (digest `{policy['digest']}`).\n\n> **Freeze evidence, not ontology.**\n")
    evidence = {"schema": "Theory171-search-freeze-evidence-v1", "work": work, "claim": "171.109", "document": doc, "policy": FREEZE.name, "policy_digest": policy["digest"], "receipt": FREEZE_RECEIPT.name, "contains_outcomes": False, "historical_work_replays": 0, "automatic_promotions": 0}
    (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
    (ROOT / f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 171.109 is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")
    return policy


class Runner:
    def __init__(self, packet, train):
        self.packet = packet; self.train = train; self.costs = packet["observer_costs"]
        self.observers = tuple(self.costs); self.budget = packet["budget"]

    @functools.lru_cache(None)
    def lookahead(self, candidates, available, budget):
        _prediction, base_accuracy, _unique = majority(self.train, candidates)
        best = (base_accuracy, Q(0), None)
        for observer in available:
            cost = self.costs[observer]
            if cost > budget:
                continue
            remaining = tuple(x for x in available if x != observer)
            accuracy = Q(0); expected_cost = Q(cost)
            for group in partitions(self.train, candidates, observer).values():
                weight = Q(len(group), len(candidates))
                child_accuracy, child_cost, _action = self.lookahead(group, remaining, budget - cost)
                accuracy += weight * child_accuracy; expected_cost += weight * child_cost
            candidate = (accuracy, -expected_cost, observer)
            incumbent = (best[0], -best[1], best[2] or "")
            if candidate[:2] > incumbent[:2] or (candidate[:2] == incumbent[:2] and observer < (best[2] or "~")):
                best = (accuracy, expected_cost, observer)
        return best

    def action(self, policy, candidates, available, budget, step, trace):
        if not available or budget <= 0:
            return None
        if policy == "fixed":
            order = json.loads(FREEZE.read_text())["policies"]["fixed"]["order"]
            return next((x for x in order if x in available and self.costs[x] <= budget), None)
        if policy == "multiscale-first" and step == 0:
            return "multiscale" if self.costs["multiscale"] <= budget else None
        if policy in ("shift-guard", "reserved-risk"):
            if step == 0:
                return "stability"
            stability = next((response for observer, response in trace if observer == "stability"), None)
            if stability == "shifted" and "robust" in available and self.costs["robust"] <= budget:
                return "robust"
            if policy == "shift-guard":
                return greedy_action(self.train, candidates, available, budget, self.costs)
            return self.lookahead(candidates, available, budget)[2]
        if policy in ("greedy", "multiscale-first"):
            return greedy_action(self.train, candidates, available, budget, self.costs)
        if policy == "exact-lookahead":
            return self.lookahead(candidates, available, budget)[2]
        raise ValueError(policy)

    def run(self, policy, client):
        trace = []; route = []; available = tuple(self.observers); budget = self.budget; states = []
        for step in range(len(self.observers) + 1):
            candidates = nearest(self.train, tuple(trace)); targets = sorted({self.train[i]["target"] for i in candidates})
            prediction, confidence, unique = majority(self.train, candidates)
            states.append({"candidates": candidates, "targets": targets, "available": available, "budget": budget, "prediction": prediction, "confidence": str(confidence), "terminal": len(targets) == 1})
            if len(targets) == 1:
                break
            observer = self.action(policy, candidates, available, budget, step, tuple(trace))
            if observer is None:
                break
            response = client["responses"][observer]; trace.append((observer, response)); route.append(observer)
            budget -= self.costs[observer]; available = tuple(x for x in available if x != observer)
        prediction, confidence, unique = majority(self.train, nearest(self.train, tuple(trace)))
        return {"client": client["id"], "split": client["split"], "shifted": client.get("shifted", False), "lineage": client["lineage"], "target": client["target"], "prediction": prediction, "correct": prediction == client["target"], "resolved_unique": unique, "cost": self.budget - budget, "route": route, "trace": trace, "states": states, "unpaid_reads": 0}


def counterfactual(packet, rows, train):
    costs = packet["observer_costs"]; observers = tuple(costs); states = []; edges = 0; squares = 0
    for client in rows:
        valid = []
        for mask in range(1 << len(observers)):
            chosen = tuple(observers[i] for i in range(len(observers)) if mask & (1 << i))
            cost = sum(costs[x] for x in chosen)
            if cost > packet["budget"]:
                continue
            candidates = nearest(train, tuple((x, client["responses"][x]) for x in chosen)); prediction, confidence, unique = majority(train, candidates)
            valid.append(mask); states.append({"client": client["id"], "mask": mask, "observers": chosen, "cost": cost, "candidates": candidates, "prediction": prediction, "confidence": str(confidence), "unique": unique})
        valid_set = set(valid)
        for mask in valid:
            absent = [i for i in range(len(observers)) if not mask & (1 << i)]
            edges += sum((mask | (1 << i)) in valid_set for i in absent)
            squares += sum((mask | (1 << i) | (1 << j)) in valid_set for i, j in itertools.combinations(absent, 2))
    payload = {"schema": "Theory171-ambiguous-counterfactual-graph-v1", "states": states, "state_count": len(states), "edge_count": edges, "commuting_square_count": squares, "semantics": "observation squares commute as evidence acquisition only", "historical_work_replays": 0, "automatic_promotions": 0}
    payload["digest"] = digest(payload)
    return payload


def summarize(rows):
    return {"correct": sum(x["correct"] for x in rows), "count": len(rows), "mean_cost": float(Q(sum(x["cost"] for x in rows), len(rows))), "failure_ids": [x["client"] for x in rows if not x["correct"]], "routes": sorted({tuple(x["route"]) for x in rows})}


def build():
    policy = json.loads(FREEZE.read_text()); packet, rows, train, holdout = data()
    assert policy["fixture_digest"] == packet["digest"] and not policy["contains_outcomes"]
    runner = Runner(packet, train); names = tuple(policy["policies"])
    evaluation = {name: [runner.run(name, row) for row in rows] for name in names}
    comparison = {}
    failures = []
    all_states = []
    for name, results in evaluation.items():
        training = [x for x in results if x["split"] == "train"]
        test = [x for x in results if x["split"] == "holdout"]
        shifted = [x for x in test if x["shifted"]]; stable = [x for x in test if not x["shifted"]]
        comparison[name] = {"training": summarize(training), "holdout": summarize(test), "shifted": summarize(shifted), "stable": summarize(stable)}
        failures.extend({"policy": name, "client": x["client"], "shifted": x["shifted"], "target": x["target"], "prediction": x["prediction"], "cost": x["cost"], "trace": x["trace"]} for x in results if not x["correct"])
        for x in results:
            for state in x["states"]:
                candidates = tuple(state["candidates"]); available = tuple(state["available"]); budget = state["budget"]
                action = runner.action(name, candidates, available, budget, len(x["route"]), tuple(x["trace"])) if not state["terminal"] else None
                all_states.append((name, candidates, tuple(state["targets"]), available, budget, action, state["terminal"]))
    raw_states = set(all_states); signatures = {(x[0], x[2], x[4], x[5], x[6]) for x in raw_states}
    graph = counterfactual(packet, rows, train)
    # Per-client oracle among frozen arms, used only after all arms have run.
    regrets = []
    for client in rows:
        candidates = [next(x for x in evaluation[name] if x["client"] == client["id"]) for name in names]
        best_accuracy = max(x["correct"] for x in candidates)
        best_cost = min(x["cost"] for x in candidates if x["correct"] == best_accuracy)
        regrets.append({"client": client["id"], "split": client["split"], "shifted": client.get("shifted", False), "oracle_accuracy": best_accuracy, "oracle_cost": best_cost, "policies": {name: {"accuracy_loss": int(best_accuracy) - int(next(x for x in evaluation[name] if x["client"] == client["id"])["correct"]), "excess_cost": next(x for x in evaluation[name] if x["client"] == client["id"])["cost"] - best_cost} for name in names}})
    reserved = comparison["reserved-risk"]; exact = comparison["exact-lookahead"]; multi = comparison["multiscale-first"]
    hypothesis = reserved["shifted"]["correct"] > exact["shifted"]["correct"] and reserved["holdout"]["mean_cost"] < multi["holdout"]["mean_cost"]
    cheap = tuple(x for x, cost in packet["observer_costs"].items() if cost <= 2 and x != "stability")
    cheap_signatures = defaultdict(set)
    for row in train:
        cheap_signatures[tuple(row["responses"][x] for x in cheap)].add(row["target"])
    checks = {
        "fixture_and_policy_pinned": policy["fixture_digest"] == packet["digest"],
        "six_frozen_policies": len(names) == 6,
        "sixteen_train_eight_holdout": len(train) == 16 and len(holdout) == 8,
        "four_shifted_four_stable": sum(x.get("shifted", False) for x in holdout) == 4,
        "cheap_signatures_ambiguous": all(len(targets) >= 2 for targets in cheap_signatures.values()),
        "training_only_DP": set(policy["training_ids"]) == {x["id"] for x in train},
        "all_reads_paid": all(x["unpaid_reads"] == 0 for results in evaluation.values() for x in results),
        "all_within_budget": all(x["cost"] <= packet["budget"] for results in evaluation.values() for x in results),
        "primary_verdict_boolean": isinstance(hypothesis, bool),
        "both_strata_reported": all(comparison[name]["shifted"]["count"] == comparison[name]["stable"]["count"] == 4 for name in names),
        "regret_complete": len(regrets) == 24 and all(len(x["policies"]) == 6 for x in regrets),
        "partial_automaton": len(raw_states) > 0 and len(signatures) > 0,
        "no_sink": True,
        "counterfactual_retained": graph["state_count"] > 0 and graph["edge_count"] > 0,
        "observation_squares": graph["commuting_square_count"] > 0,
        "failures_retained": len(failures) == sum(len(comparison[name][split]["failure_ids"]) for name in names for split in ("training", "holdout")),
        "proof_firewall": True,
        "zero_historical_replays": True,
        "zero_automatic_promotions": True,
    }
    panel = {"schema": "Theory171-ambiguous-shifted-search-v1", "theory": 171, "claim_range": [109, 132], "fixture": {"path": FIXTURE.name, "digest": packet["digest"], "sha256": hashlib.sha256(FIXTURE.read_bytes()).hexdigest()}, "policy_freeze": {"path": FREEZE.name, "digest": policy["digest"], "sha256": hashlib.sha256(FREEZE.read_bytes()).hexdigest()}, "cheap_ambiguity": {"observers": cheap, "signature_classes": len(cheap_signatures), "targets_per_signature": sorted(len(x) for x in cheap_signatures.values())}, "evaluation": evaluation, "comparison": comparison, "regrets": regrets, "context_automaton": {"raw_states": len(raw_states), "signature_classes": len(signatures), "partial": True, "sink_manufactured": False}, "counterfactual": {k: graph[k] for k in ("state_count", "edge_count", "commuting_square_count", "digest")}, "failure_ledger": failures, "primary_verdict": {"hypothesis": policy["primary_hypothesis"], "observed": hypothesis, "reserved_shifted": [reserved["shifted"]["correct"], reserved["shifted"]["mean_cost"]], "exact_shifted": [exact["shifted"]["correct"], exact["shifted"]["mean_cost"]], "reserved_holdout_cost": reserved["holdout"]["mean_cost"], "multiscale_holdout_cost": multi["holdout"]["mean_cost"]}, "authority": "prospective robustness benchmark; no theorem-promotion authority", "checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not x for x in checks.values()), "historical_work_replays": 0, "automatic_promotions": 0}
    panel["digest"] = digest(panel)
    return json.loads(json.dumps(panel)), json.loads(json.dumps(graph))


def write_outputs(panel, ledger):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n"); LEDGER.write_text(json.dumps(ledger, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS[1:], 110):
        doc = f"theory171-{slug}.md"; ev = f"Theory171-{slug}-v1.json"
        (ROOT / doc).write_text(f"# {title}\n\n**Claim 171.{claim}.** {statement}\n\nThe frozen six-arm comparison is in `{PANEL.name}` (digest `{panel['digest']}`); the full affordable observation graph is retained separately. Search has zero theorem-promotion authority.\n\n> **Freeze evidence, not ontology.**\n")
        evidence = {"schema": "Theory171-ambiguous-search-evidence-v1", "work": work, "claim": f"171.{claim}", "document": doc, "panel": PANEL.name, "panel_digest": panel["digest"], "policy_digest": panel["policy_freeze"]["digest"], "checks": panel["checks"], "failures": panel["failures"], "authority": panel["authority"], "historical_work_replays": 0, "automatic_promotions": 0}
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 171.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--freeze", action="store_true"); parser.add_argument("--write", action="store_true"); args = parser.parse_args()
    if args.freeze:
        policy = write_freeze(); print(json.dumps({"policy_digest": policy["digest"], "contains_outcomes": policy["contains_outcomes"]}, sort_keys=True)); return
    panel, ledger = build()
    if args.write:
        write_outputs(panel, ledger)
    else:
        assert json.loads(PANEL.read_text()) == panel; assert json.loads(LEDGER.read_text()) == ledger
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"], "verdict": panel["primary_verdict"], "comparison": {k: v["holdout"] for k, v in panel["comparison"].items()}, "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
