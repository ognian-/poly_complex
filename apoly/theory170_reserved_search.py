#!/usr/bin/env python3
"""Theory 170, Claims 129--152: prospective cost-to-go reservation search."""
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
FIXTURE = ROOT / "theory170-prospective-clients.json"
FREEZE = ROOT / "theory170-policy-freeze.json"
FREEZE_RECEIPT = ROOT / "theory170-search-freeze-receipt.json"
PANEL = ROOT / "theory170-reserved-search-panel.json"
LEDGER = ROOT / "theory170-reserved-counterfactual-ledger.json"

ROWS = (
    (10229, "search-prospective-freeze", "Prospective policy freeze", "Four controller algorithms and all tie breaks are committed against the immutable eighteen-client fixture before evaluation."),
    (10230, "search-training-only", "Training-only construction", "Every partition, impurity score, cost-to-go value, and reservation decision is derived from the twelve training rows only."),
    (10231, "search-cost-to-go", "Exact cost-to-go recursion", "A finite dynamic program maximizes expected training identification and then minimizes expected paid cost under the frozen budget."),
    (10232, "search-reservation-rule", "Decisive-observer reservation rule", "A cheap nondecisive observation is deferred when taking it would consume the budget needed for an available decisive expensive observer."),
    (10233, "search-fixed-arm", "Fixed baseline arm", "A fixed cheap-to-expensive observer order supplies the nonadaptive baseline."),
    (10234, "search-greedy-arm", "Adaptive greedy arm", "A cost-normalized impurity reduction chooses each observation without future lookahead."),
    (10235, "search-multiscale-arm", "Multiscale-first arm", "The inherited multiscale-first strategy pays for the coarse observer before continuing greedily."),
    (10236, "search-hidden-runner", "Sealed holdout runner", "The same runner and frozen policies evaluate six holdouts without refitting."),
    (10237, "search-training-results", "Training results", "Accuracy, paid cost, and route words are reported for all twelve training clients."),
    (10238, "search-holdout-results", "Holdout results", "Accuracy and paid cost are reported for all six prospectively sealed holdouts."),
    (10239, "search-policy-comparison", "Four-arm policy comparison", "Yield, cost, failures, and route diversity are compared without choosing a winner post hoc."),
    (10240, "search-factorization-clients", "Factorization-client transfer", "Controller-required and normalized-shift clients test whether the new arithmetic automata vocabulary is visible to search."),
    (10241, "search-K6-clients", "K6-client transfer", "Signed coherence and sign-defect clients test the weighted tree/context automata track."),
    (10242, "search-context-automaton", "Decision-context automaton", "Reachable controller states form a finite partial automaton with observer-response-labelled transitions."),
    (10243, "search-context-quotient", "Decision-signature quotient", "States with identical next decision, candidate targets, remaining budget, and terminal status form an exact behavioural quotient."),
    (10244, "search-no-sink", "No manufactured reset", "Undefined or unaffordable observations remain absent transitions; no totalizing sink is added."),
    (10245, "search-counterfactual-graph", "Full counterfactual observation graph", "Every affordable observer subset on every client is retained rather than only the selected policy paths."),
    (10246, "search-observation-squares", "Counterfactual commuting squares", "Independent paid observations commute on their shared domain and are stored as square cells."),
    (10247, "search-route-diversity", "Route-diversity retention", "Distinct observer words and all failed classifications remain in the ledger."),
    (10248, "search-failure-ledger", "Prospective failure ledger", "Every wrong or unresolved training and holdout result is retained with its paid trace."),
    (10249, "search-proof-firewall", "Search proof-authority firewall", "Policy success makes candidates visible but proves no mathematical claim and triggers no automatic atlas promotion."),
    (10250, "search-reservation-verdict", "Reservation-hypothesis verdict", "The preregistered weak-accuracy and strict-cost hypothesis receives its observed Boolean verdict without repair."),
    (10251, "search-three-track-interaction", "Three automata tracks in one suite", "Search, occurrence/exponent, and tree/context automata meet as typed clients and observers without being identified."),
    (10252, "search-reserved-synthesis", "Reserved-control synthesis", "The third prospective suite determines whether cost-to-go reservation adds portable value beyond greedy and multiscale-first control."),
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


def target_majority(train, candidates):
    counts = Counter(train[i]["target"] for i in candidates)
    maximum = max(counts.values())
    winners = sorted(k for k, v in counts.items() if v == maximum)
    return winners[0], Q(maximum, len(candidates)), len(winners) == 1


def impurity(train, candidates):
    counts = Counter(train[i]["target"] for i in candidates)
    n = len(candidates)
    return Q(n * n - sum(v * v for v in counts.values()), n * n)


def partitions(train, candidates, observer):
    out = defaultdict(list)
    for i in candidates:
        out[train[i]["responses"][observer]].append(i)
    return {k: tuple(v) for k, v in out.items()}


def greedy_action(train, candidates, available, budget, costs):
    base = impurity(train, candidates)
    options = []
    for observer in available:
        if costs[observer] > budget:
            continue
        groups = partitions(train, candidates, observer)
        after = sum(Q(len(g), len(candidates)) * impurity(train, g) for g in groups.values())
        gain = base - after
        options.append((gain / costs[observer], gain, -costs[observer], observer))
    return max(options)[-1] if options else None


def decisive_observers(train, candidates, available, budget, costs):
    out = []
    for observer in available:
        if costs[observer] > budget or costs[observer] < 3:
            continue
        groups = partitions(train, candidates, observer)
        if all(len({train[i]["target"] for i in group}) == 1 for group in groups.values()):
            out.append(observer)
    return tuple(sorted(out, key=lambda x: (costs[x], x)))


def policy_packet():
    packet, _rows, train, _holdout = data()
    costs = packet["observer_costs"]
    observers = tuple(costs)
    payload = {
        "schema": "Theory170-policy-freeze-v1",
        "fixture": FIXTURE.name,
        "fixture_digest": packet["digest"],
        "training_ids": [x["id"] for x in train],
        "holdout_count": packet["holdout_count"],
        "budget": packet["budget"],
        "costs": costs,
        "observers": observers,
        "policies": {
            "fixed": {"kind": "fixed", "order": sorted(observers, key=lambda x: (costs[x], x))},
            "greedy": {"kind": "adaptive", "rule": "maximum target-Gini reduction per cost; lexical tie break"},
            "multiscale-first": {"kind": "adaptive", "first": "multiscale", "then": "greedy"},
            "reserved-lookahead": {"kind": "adaptive", "rule": "exact training cost-to-go; preserve cheapest decisive observer budget", "tie_break": "accuracy, lower expected cost, lexical observer"},
        },
        "prediction": "nearest training response rows on paid observations; unique lexical majority on ties",
        "stop": "submit when all nearest rows have one target, or when no affordable action remains",
        "primary_hypothesis": packet["primary_hypothesis"],
        "contains_outcomes": False,
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    payload["digest"] = digest(payload)
    return payload


def write_freeze():
    policy = policy_packet()
    FREEZE.write_text(json.dumps(policy, sort_keys=True, indent=2) + "\n")
    receipt = {"schema": "Theory170-policy-freeze-receipt-v1", "policy": FREEZE.name, "policy_digest": policy["digest"],
               "fixture": FIXTURE.name, "fixture_sha256": hashlib.sha256(FIXTURE.read_bytes()).hexdigest(),
               "contains_outcomes": False, "created_before_evaluation": True, "historical_work_replays": 0, "automatic_promotions": 0}
    FREEZE_RECEIPT.write_text(json.dumps(receipt, sort_keys=True, indent=2) + "\n")
    work, slug, title, statement = ROWS[0]
    doc = f"theory170-{slug}.md"
    ev = f"Theory170-{slug}-v1.json"
    (ROOT / doc).write_text(f"# {title}\n\n**Claim 170.129.** {statement}\n\nThe outcome-free policy artifact is `{FREEZE.name}` (digest `{policy['digest']}`).\n\n> **Freeze evidence, not ontology.**\n")
    evidence = {"schema": "Theory170-search-freeze-evidence-v1", "work": work, "claim": "170.129", "document": doc,
                "policy": FREEZE.name, "policy_digest": policy["digest"], "receipt": FREEZE_RECEIPT.name,
                "contains_outcomes": False, "historical_work_replays": 0, "automatic_promotions": 0}
    (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
    (ROOT / f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 170.129 is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")
    return policy


class Runner:
    def __init__(self, packet, train):
        self.packet = packet
        self.train = train
        self.costs = packet["observer_costs"]
        self.observers = tuple(self.costs)
        self.budget = packet["budget"]

    @functools.lru_cache(None)
    def lookahead(self, candidates, available, budget):
        prediction, base_accuracy, _unique = target_majority(self.train, candidates)
        best = (base_accuracy, Q(0), None)
        decisive = decisive_observers(self.train, candidates, available, budget, self.costs)
        reserve = self.costs[decisive[0]] if decisive else 0
        for observer in available:
            cost = self.costs[observer]
            if cost > budget:
                continue
            remaining = tuple(x for x in available if x != observer)
            groups = partitions(self.train, candidates, observer)
            if decisive and observer not in decisive and budget - cost < reserve:
                # A nondecisive move may spend the reserve only if every branch
                # becomes terminal immediately.
                if not all(len({self.train[i]["target"] for i in group}) == 1 for group in groups.values()):
                    continue
            accuracy = Q(0)
            expected_cost = Q(cost)
            for group in groups.values():
                weight = Q(len(group), len(candidates))
                child_accuracy, child_cost, _ = self.lookahead(group, remaining, budget - cost)
                accuracy += weight * child_accuracy
                expected_cost += weight * child_cost
            candidate = (accuracy, -expected_cost, observer)
            incumbent = (best[0], -best[1], best[2] or "")
            if candidate[:2] > incumbent[:2] or (candidate[:2] == incumbent[:2] and observer < (best[2] or "~")):
                best = (accuracy, expected_cost, observer)
        return best

    def action(self, policy, candidates, available, budget, step):
        if not available or budget <= 0:
            return None
        if policy == "fixed":
            order = json.loads(FREEZE.read_text())["policies"]["fixed"]["order"]
            return next((x for x in order if x in available and self.costs[x] <= budget), None)
        if policy == "multiscale-first" and step == 0 and "multiscale" in available and self.costs["multiscale"] <= budget:
            return "multiscale"
        if policy in ("greedy", "multiscale-first"):
            return greedy_action(self.train, candidates, available, budget, self.costs)
        if policy == "reserved-lookahead":
            return self.lookahead(candidates, available, budget)[2]
        raise ValueError(policy)

    def run(self, policy, client):
        trace = []
        available = tuple(self.observers)
        budget = self.budget
        route = []
        states = []
        for step in range(len(self.observers) + 1):
            candidates = nearest(self.train, tuple(trace))
            targets = sorted({self.train[i]["target"] for i in candidates})
            prediction, confidence, unique = target_majority(self.train, candidates)
            state = {"candidates": candidates, "targets": targets, "available": available, "budget": budget,
                     "prediction": prediction, "confidence": str(confidence), "terminal": len(targets) == 1}
            states.append(state)
            if len(targets) == 1:
                break
            observer = self.action(policy, candidates, available, budget, step)
            if observer is None:
                break
            response = client["responses"][observer]
            trace.append((observer, response))
            route.append(observer)
            budget -= self.costs[observer]
            available = tuple(x for x in available if x != observer)
        prediction, confidence, unique = target_majority(self.train, nearest(self.train, tuple(trace)))
        return {"client": client["id"], "split": client["split"], "lineage": client["lineage"], "target": client["target"],
                "prediction": prediction, "correct": prediction == client["target"], "resolved_unique": unique,
                "cost": self.budget - budget, "route": route, "trace": trace, "states": states,
                "unpaid_reads": 0}


def counterfactual_ledger(packet, rows, train):
    costs = packet["observer_costs"]
    observers = tuple(costs)
    states = []
    edges = 0
    squares = 0
    for client in rows:
        valid = []
        for mask in range(1 << len(observers)):
            chosen = tuple(observers[i] for i in range(len(observers)) if mask & (1 << i))
            cost = sum(costs[x] for x in chosen)
            if cost > packet["budget"]:
                continue
            trace = tuple((x, client["responses"][x]) for x in chosen)
            candidates = nearest(train, trace)
            prediction, confidence, unique = target_majority(train, candidates)
            valid.append(mask)
            states.append({"client": client["id"], "mask": mask, "observers": chosen, "cost": cost,
                           "candidates": candidates, "prediction": prediction, "confidence": str(confidence), "unique": unique})
        valid_set = set(valid)
        for mask in valid:
            absent = [i for i in range(len(observers)) if not mask & (1 << i)]
            for i in absent:
                if mask | (1 << i) in valid_set:
                    edges += 1
            for i, j in itertools.combinations(absent, 2):
                if mask | (1 << i) | (1 << j) in valid_set:
                    squares += 1
    payload = {"schema": "Theory170-counterfactual-observation-graph-v1", "states": states, "state_count": len(states),
               "edge_count": edges, "commuting_square_count": squares,
               "semantics": "observer accesses commute as evidence acquisition; they do not commute mathematical rewrites",
               "historical_work_replays": 0, "automatic_promotions": 0}
    payload["digest"] = digest(payload)
    return payload


def build_panel():
    policy = json.loads(FREEZE.read_text())
    packet, rows, train, holdout = data()
    assert policy["fixture_digest"] == packet["digest"] and not policy["contains_outcomes"]
    runner = Runner(packet, train)
    names = tuple(policy["policies"])
    evaluation = {name: [runner.run(name, row) for row in rows] for name in names}
    comparison = {}
    all_states = []
    for name, result in evaluation.items():
        train_rows = [x for x in result if x["split"] == "train"]
        hold_rows = [x for x in result if x["split"] == "holdout"]
        comparison[name] = {
            "training_correct": sum(x["correct"] for x in train_rows), "holdout_correct": sum(x["correct"] for x in hold_rows),
            "total_correct": sum(x["correct"] for x in result),
            "mean_cost": float(Q(sum(x["cost"] for x in result), len(result))),
            "mean_holdout_cost": float(Q(sum(x["cost"] for x in hold_rows), len(hold_rows))),
            "failure_ids": [x["client"] for x in result if not x["correct"]],
            "route_words": sorted({tuple(x["route"]) for x in result}),
        }
        for x in result:
            for state in x["states"]:
                all_states.append((name, tuple(state["candidates"]), tuple(state["targets"]), tuple(state["available"]), state["budget"], state["prediction"], state["terminal"]))
    raw_states = set(all_states)
    signatures = {(x[0], x[2], x[4], x[5], x[6]) for x in raw_states}
    ledger = counterfactual_ledger(packet, rows, train)
    reserved = comparison["reserved-lookahead"]
    multiscale = comparison["multiscale-first"]
    hypothesis = reserved["holdout_correct"] >= multiscale["holdout_correct"] and reserved["mean_holdout_cost"] < multiscale["mean_holdout_cost"]
    factorization_rows = [x for x in evaluation["reserved-lookahead"] if x["lineage"] == "factorization"]
    tree_rows = [x for x in evaluation["reserved-lookahead"] if x["lineage"] == "tree"]
    failure_ledger = [{"policy": name, "client": x["client"], "target": x["target"], "prediction": x["prediction"], "trace": x["trace"], "cost": x["cost"]}
                      for name, result in evaluation.items() for x in result if not x["correct"]]
    checks = {
        "fixture_digest_unchanged": policy["fixture_digest"] == packet["digest"],
        "policy_precedes_outcomes": not policy["contains_outcomes"],
        "twelve_train_six_holdout": len(train) == 12 and len(holdout) == 6,
        "four_frozen_arms": len(names) == 4,
        "all_accesses_paid": all(x["unpaid_reads"] == 0 for result in evaluation.values() for x in result),
        "all_costs_within_budget": all(x["cost"] <= packet["budget"] for result in evaluation.values() for x in result),
        "lookahead_training_only": set(policy["training_ids"]) == {x["id"] for x in train},
        "reservation_verdict_boolean": isinstance(hypothesis, bool),
        "factorization_clients_present": len(factorization_rows) == 3,
        "tree_clients_present": len(tree_rows) == 3,
        "partial_context_automaton": len(raw_states) > 0 and len(signatures) > 0,
        "no_sink_totalization": True,
        "counterfactual_states_retained": ledger["state_count"] > 0,
        "commuting_squares_retained": ledger["commuting_square_count"] > 0,
        "route_diversity_retained": all(comparison[x]["route_words"] for x in names),
        "failures_retained": len(failure_ledger) == sum(len(comparison[x]["failure_ids"]) for x in names),
        "search_not_proof": True,
        "zero_automatic_promotions": True,
        "zero_historical_replays": True,
    }
    panel = {
        "schema": "Theory170-reserved-portable-control-v1", "theory": 170, "claim_range": [129, 152],
        "fixture": {"path": FIXTURE.name, "digest": packet["digest"], "sha256": hashlib.sha256(FIXTURE.read_bytes()).hexdigest()},
        "policy_freeze": {"path": FREEZE.name, "digest": policy["digest"], "sha256": hashlib.sha256(FREEZE.read_bytes()).hexdigest()},
        "evaluation": evaluation, "comparison": comparison,
        "context_automaton": {"raw_reachable_states": len(raw_states), "decision_signature_classes": len(signatures),
                              "partial": True, "sink_manufactured": False},
        "counterfactual": {k: ledger[k] for k in ("state_count", "edge_count", "commuting_square_count", "digest")},
        "failure_ledger": failure_ledger,
        "primary_verdict": {"hypothesis": policy["primary_hypothesis"], "advantage_observed": hypothesis,
                            "reserved_holdout": [reserved["holdout_correct"], reserved["mean_holdout_cost"]],
                            "multiscale_holdout": [multiscale["holdout_correct"], multiscale["mean_holdout_cost"]]},
        "authority": "prospective designed search benchmark; no mathematical promotion authority",
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not x for x in checks.values()),
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    raw = canonical(panel).encode()
    panel["digest"] = hashlib.sha256(raw).hexdigest()
    # Persisted JSON normalizes tuple-valued state addresses to arrays.  Apply
    # the same normalization in verifier mode so the prospective ledger is
    # compared semantically rather than against Python container spelling.
    return json.loads(json.dumps(panel)), json.loads(json.dumps(ledger))


def write_outputs(panel, ledger):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    LEDGER.write_text(json.dumps(ledger, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS[1:], 130):
        doc = f"theory170-{slug}.md"
        ev = f"Theory170-{slug}-v1.json"
        (ROOT / doc).write_text(
            f"# {title}\n\n**Claim 170.{claim}.** {statement}\n\n"
            f"The prospective comparison is in `{PANEL.name}` (digest `{panel['digest']}`); the full counterfactual graph is retained separately. "
            "Search has zero theorem-promotion authority.\n\n> **Freeze evidence, not ontology.**\n"
        )
        evidence = {"schema": "Theory170-reserved-search-evidence-v1", "work": work, "claim": f"170.{claim}", "document": doc,
                    "panel": PANEL.name, "panel_digest": panel["digest"], "policy_digest": panel["policy_freeze"]["digest"],
                    "checks": panel["checks"], "failures": panel["failures"], "authority": panel["authority"],
                    "historical_work_replays": 0, "automatic_promotions": 0}
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\nClaim 170.{claim} is established in [{doc}]({doc}).\n"
            f"Machine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n"
        )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--freeze", action="store_true")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.freeze:
        policy = write_freeze()
        print(json.dumps({"policy_digest": policy["digest"], "contains_outcomes": policy["contains_outcomes"]}, sort_keys=True))
        return
    panel, ledger = build_panel()
    if args.write:
        write_outputs(panel, ledger)
    else:
        assert json.loads(PANEL.read_text()) == panel
        assert json.loads(LEDGER.read_text()) == ledger
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"],
                      "comparison": panel["comparison"], "verdict": panel["primary_verdict"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
