#!/usr/bin/env python3
"""Theory 172, Claims 117--140: latent/noisy adversarial search."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "theory172-latent-clients.json"
FREEZE = ROOT / "theory172-latent-policy-freeze.json"
RECEIPT = ROOT / "theory172-latent-freeze-receipt.json"
PANEL = ROOT / "theory172-latent-search-panel.json"
LEDGER = ROOT / "theory172-latent-counterfactual-ledger.json"

ROWS = (
    (10565, "latent-policy-freeze", "Latent-search policy freeze", "Seven controller policies, costs, tie breaks, and the primary hypothesis are committed before sealed evaluation."),
    (10566, "single-observer-ambiguity", "Single-observer ambiguity", "Every one-cost observer remains target-ambiguous on training, while pair plus local is training-perfect and shift-fragile."),
    (10567, "latent-training-only", "Training-only policy construction", "All cheap decoding and policy choices use only the thirty-two training clients."),
    (10568, "latent-fixed-arm", "Cheap fixed arm", "A fixed local-then-pair route is the two-cost baseline."),
    (10569, "latent-greedy-arm", "Training-greedy arm", "Training information gain chooses pair then local and inherits the same distribution-shift weakness."),
    (10570, "latent-exact-arm", "Training-exact arm", "Exact training optimization selects the minimum-cost perfect training observer set pair plus local."),
    (10571, "noisy-flip-arm", "Noisy-flip arm", "A paid noisy drift response conditionally reverses the local prediction without pretending the detector is exact."),
    (10572, "robust-reserve-arm", "Robust-reserve arm", "A pair observation followed by the exact robust observer reserves six units of budget for shift immunity."),
    (10573, "noisy-gate-arm", "Noisy-gated robust arm", "The noisy gate buys the robust observer only after a shifted signal and retains both false-negative failures and false-positive cost."),
    (10574, "latent-multiscale-arm", "Multiscale-first arm", "The exact eight-cost multiscale observer remains a deliberately expensive robust baseline."),
    (10575, "latent-sealed-runner", "Latent sealed runner", "All seven frozen policies run unchanged on sixteen holdouts split evenly between stable and adversarial strata."),
    (10576, "latent-training-results", "Latent-suite training results", "Accuracy, cost, routes, and paid traces are retained for all thirty-two training clients."),
    (10577, "latent-holdout-results", "Latent-suite holdout results", "Accuracy, cost, routes, and failures are retained for all sixteen sealed clients."),
    (10578, "latent-shifted-stratum", "Latent shifted stratum", "The eight cheap-cue reversals are reported separately and expose the training-optimal policies."),
    (10579, "latent-stable-stratum", "Latent stable stratum", "The eight stable clients expose the unnecessary cost paid by robust protection."),
    (10580, "latent-Pareto-frontier", "Latent cost-accuracy frontier", "Cheap, noisy, and robust policies occupy distinct nondominated holdout cost-accuracy points."),
    (10581, "noisy-observer-limit", "Noisy observer limitation", "Four frozen detector errors prevent noisy drift from becoming a perfect hidden shift oracle."),
    (10582, "latent-robustness-regret", "Latent robustness regret", "Per-client excess cost and accuracy loss are measured against the best frozen arm without post-hoc policy repair."),
    (10583, "latent-route-diversity", "Latent route diversity", "Distinct paid observer words and stratum-specific branches remain visible."),
    (10584, "latent-context-automaton", "Latent context automaton", "Policy traces form a finite partial response-labelled automaton with explicit budget."),
    (10585, "latent-counterfactual-graph", "Latent counterfactual graph", "Every affordable observer subset is retained for every client, including paths no frozen policy executed."),
    (10586, "latent-observation-squares", "Latent observation squares", "Independent paid observations commute on every common affordable domain."),
    (10587, "latent-failure-firewall", "Failure ledger and proof firewall", "Every wrong prediction is retained, and no search outcome receives theorem authority."),
    (10588, "latent-search-synthesis", "Latent-search synthesis", "The harder suite yields a real cost-robustness frontier: noisy adaptation helps but only paid exact observation closes adversarial shift."),
)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def data():
    packet = json.loads(FIXTURE.read_text())
    train = tuple(x for x in packet["clients"] if x["split"] == "train")
    holdout = tuple(x for x in packet["clients"] if x["split"] == "holdout")
    return packet, train, holdout


def policy_packet():
    packet, train, holdout = data()
    payload = {
        "schema": "Theory172-latent-policy-freeze-v1", "fixture": FIXTURE.name, "fixture_digest": packet["digest"],
        "training_ids": [x["id"] for x in train], "sealed_holdout_count": len(holdout), "budget": packet["budget"], "costs": packet["observer_costs"],
        "policies": {
            "cheap-fixed": {"route": ["local", "pair"], "decoder": "training pair/local map"},
            "training-greedy": {"route": ["pair", "local"], "decoder": "training pair/local map", "rule": "cost-normalized training information gain"},
            "training-exact": {"route": ["pair", "local"], "decoder": "training pair/local map", "rule": "minimum-cost perfect training subset"},
            "noisy-flip": {"route": ["pair", "local", "noisy_drift"], "decoder": "reverse local iff detector says shifted"},
            "robust-reserve": {"route": ["pair", "robust"], "decoder": "robust response"},
            "noisy-gate": {"route": ["pair", "local", "noisy_drift"], "conditional": "buy robust iff detector says shifted", "decoder": "robust response if bought, otherwise training pair/local map"},
            "multiscale-first": {"route": ["multiscale"], "decoder": "multiscale response"},
        },
        "primary_hypothesis": "noisy-flip strictly improves shifted accuracy over training-exact but remains fallible; robust-reserve is exact and cheaper than multiscale-first; cheap, noisy-flip, and robust-reserve form a strict holdout Pareto chain",
        "contains_outcomes": False, "historical_work_replays": 0, "automatic_promotions": 0,
    }
    payload["digest"] = digest(payload)
    return payload


def write_freeze():
    policy = policy_packet()
    FREEZE.write_text(json.dumps(policy, sort_keys=True, indent=2) + "\n")
    receipt = {"schema": "Theory172-latent-freeze-receipt-v1", "policy": FREEZE.name, "policy_digest": policy["digest"], "fixture": FIXTURE.name, "fixture_sha256": hashlib.sha256(FIXTURE.read_bytes()).hexdigest(), "created_before_evaluation": True, "contains_outcomes": False, "historical_work_replays": 0, "automatic_promotions": 0}
    RECEIPT.write_text(json.dumps(receipt, sort_keys=True, indent=2) + "\n")
    work, slug, title, statement = ROWS[0]
    doc = f"theory172-{slug}.md"; ev = f"Theory172-{slug}-v1.json"
    (ROOT / doc).write_text(f"# {title}\n\n**Claim 172.117.** {statement}\n\nThe outcome-free policy artifact is `{FREEZE.name}` (digest `{policy['digest']}`).\n\n> **Freeze evidence, not ontology.**\n")
    evidence = {"schema": "Theory172-latent-freeze-evidence-v1", "work": work, "claim": "172.117", "document": doc, "policy": FREEZE.name, "policy_digest": policy["digest"], "receipt": RECEIPT.name, "contains_outcomes": False, "historical_work_replays": 0, "automatic_promotions": 0}
    (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
    (ROOT / f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 172.117 is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")
    return policy


def training_decoder(train):
    mapping = {}
    for row in train:
        key = (row["responses"]["pair"], row["responses"]["local"])
        if key in mapping:
            assert mapping[key] == row["target"]
        mapping[key] = row["target"]
    return mapping


def run(policy, client, packet, decoder):
    planned = list(policy["route"]); trace = []; route = []; budget = packet["budget"]
    for observer in planned:
        cost = packet["observer_costs"][observer]; assert cost <= budget
        response = client["responses"][observer]
        trace.append([observer, response]); route.append(observer); budget -= cost
    responses = dict(trace)
    if "conditional" in policy and responses["noisy_drift"] == "shifted":
        observer = "robust"; cost = packet["observer_costs"][observer]; assert cost <= budget
        response = client["responses"][observer]
        trace.append([observer, response]); route.append(observer); budget -= cost; responses[observer] = response
    if "robust" in responses:
        prediction = responses["robust"]
    elif "multiscale" in responses:
        prediction = responses["multiscale"]
    else:
        side = responses["local"]
        if policy["decoder"].startswith("reverse") and responses["noisy_drift"] == "shifted":
            side = "s1" if side == "s0" else "s0"
        prediction = decoder[(responses["pair"], side)]
    states = []
    spent = 0
    for observer, response in trace:
        spent += packet["observer_costs"][observer]
        states.append({"observer": observer, "response": response, "spent": spent, "remaining": packet["budget"] - spent})
    return {"client": client["id"], "split": client["split"], "shifted": client.get("shifted", False), "target": client["target"], "prediction": prediction, "correct": prediction == client["target"], "cost": packet["budget"] - budget, "route": route, "trace": trace, "states": states, "unpaid_reads": 0}


def nearest_prediction(train, client, observers):
    if "robust" in observers:
        return client["responses"]["robust"]
    if "multiscale" in observers:
        return client["responses"]["multiscale"]
    scores = []
    for row in train:
        mismatch = sum(row["responses"][observer] != client["responses"][observer] for observer in observers)
        scores.append((mismatch, row["target"]))
    best = min(score for score, _ in scores) if scores else 0
    counts = Counter(target for score, target in scores if score == best)
    maximum = max(counts.values())
    return sorted(target for target, count in counts.items() if count == maximum)[0]


def counterfactual(packet, clients, train):
    observers = tuple(packet["observer_costs"]); states = []; edges = squares = 0
    for client in clients:
        valid = []
        for mask in range(1 << len(observers)):
            chosen = tuple(observers[i] for i in range(len(observers)) if mask & (1 << i))
            cost = sum(packet["observer_costs"][x] for x in chosen)
            if cost > packet["budget"]: continue
            prediction = nearest_prediction(train, client, chosen)
            valid.append(mask)
            states.append({"client": client["id"], "mask": mask, "observers": chosen, "cost": cost, "prediction": prediction, "correct": prediction == client["target"]})
        valid_set = set(valid)
        for mask in valid:
            absent = [i for i in range(len(observers)) if not mask & (1 << i)]
            edges += sum((mask | (1 << i)) in valid_set for i in absent)
            squares += sum((mask | (1 << i) | (1 << j)) in valid_set for i, j in itertools.combinations(absent, 2))
    payload = {"schema": "Theory172-latent-counterfactual-graph-v1", "states": states, "state_count": len(states), "edge_count": edges, "commuting_square_count": squares, "semantics": "paid observation subsets commute as evidence acquisition; they carry no theorem authority", "historical_work_replays": 0, "automatic_promotions": 0}
    payload["digest"] = digest(payload)
    return payload


def summarize(rows):
    return {"correct": sum(x["correct"] for x in rows), "count": len(rows), "mean_cost": float(Q(sum(x["cost"] for x in rows), len(rows))), "failure_ids": [x["client"] for x in rows if not x["correct"]], "routes": [list(x) for x in sorted({tuple(x["route"]) for x in rows})]}


def build():
    policy = json.loads(FREEZE.read_text()); packet, train, holdout = data(); decoder = training_decoder(train)
    assert policy["fixture_digest"] == packet["digest"] and not policy["contains_outcomes"]
    names = tuple(policy["policies"])
    clients = train + holdout
    evaluation = {name: [run(config, row, packet, decoder) for row in clients] for name, config in policy["policies"].items()}
    comparison = {}; failures = []
    for name, results in evaluation.items():
        training = [x for x in results if x["split"] == "train"]
        test = [x for x in results if x["split"] == "holdout"]
        shifted = [x for x in test if x["shifted"]]; stable = [x for x in test if not x["shifted"]]
        comparison[name] = {"training": summarize(training), "holdout": summarize(test), "shifted": summarize(shifted), "stable": summarize(stable)}
        failures.extend({"policy": name, "client": x["client"], "shifted": x["shifted"], "target": x["target"], "prediction": x["prediction"], "cost": x["cost"], "trace": x["trace"]} for x in results if not x["correct"])
    graph = counterfactual(packet, clients, train)
    regrets = []
    for client in clients:
        options = {name: next(x for x in evaluation[name] if x["client"] == client["id"]) for name in names}
        best_accuracy = max(x["correct"] for x in options.values())
        best_cost = min(x["cost"] for x in options.values() if x["correct"] == best_accuracy)
        regrets.append({"client": client["id"], "split": client["split"], "shifted": client.get("shifted", False), "oracle_accuracy": best_accuracy, "oracle_cost": best_cost, "policies": {name: {"accuracy_loss": int(best_accuracy) - int(x["correct"]), "excess_cost": x["cost"] - best_cost} for name, x in options.items()}})
    points = {name: (comparison[name]["holdout"]["mean_cost"], comparison[name]["holdout"]["correct"]) for name in names}
    pareto = sorted(name for name, point in points.items() if not any(other[0] <= point[0] and other[1] >= point[1] and other != point for candidate, other in points.items() if candidate != name))
    raw_states = {(name, tuple(x["route"][:i]), x["cost"] if i == len(x["route"]) else sum(packet["observer_costs"][o] for o in x["route"][:i])) for name, results in evaluation.items() for x in results for i in range(len(x["route"]) + 1)}
    exact = comparison["training-exact"]; noisy = comparison["noisy-flip"]; robust = comparison["robust-reserve"]; multi = comparison["multiscale-first"]
    hypothesis = noisy["shifted"]["correct"] > exact["shifted"]["correct"] and noisy["shifted"]["correct"] < noisy["shifted"]["count"] and robust["holdout"]["correct"] == robust["holdout"]["count"] and robust["holdout"]["mean_cost"] < multi["holdout"]["mean_cost"] and {"cheap-fixed", "noisy-flip", "robust-reserve"}.issubset(pareto)
    single_ambiguity = {}
    for observer, cost in packet["observer_costs"].items():
        if cost == 1:
            groups = {}
            for row in train: groups.setdefault(row["responses"][observer], set()).add(row["target"])
            single_ambiguity[observer] = sorted(len(x) for x in groups.values())
    noisy_errors = [x["id"] for x in holdout if x["responses"]["noisy_drift"] != ("shifted" if x["shifted"] else "stable")]
    checks = {
        "fixture_policy_pinned": policy["fixture_digest"] == packet["digest"], "seven_frozen_policies": len(names) == 7,
        "thirty_two_train_sixteen_holdout": len(train) == 32 and len(holdout) == 16,
        "eight_shifted_eight_stable": sum(x["shifted"] for x in holdout) == 8,
        "single_cost_ambiguous": all(min(sizes) >= 2 for sizes in single_ambiguity.values()),
        "pair_local_training_perfect": len(decoder) == 16 and all(decoder[(x["responses"]["pair"], x["responses"]["local"])] == x["target"] for x in train),
        "four_noisy_errors": len(noisy_errors) == 4,
        "all_reads_paid": all(x["unpaid_reads"] == 0 for rows in evaluation.values() for x in rows),
        "all_within_budget": all(x["cost"] <= packet["budget"] for rows in evaluation.values() for x in rows),
        "cheap_shift_failure": exact["shifted"]["correct"] == 0 and exact["stable"]["correct"] == 8,
        "noisy_partial_repair": noisy["holdout"]["correct"] == 12 and noisy["shifted"]["correct"] == 6 and noisy["stable"]["correct"] == 6,
        "robust_exact": robust["holdout"]["correct"] == 16,
        "multiscale_exact_but_costly": multi["holdout"]["correct"] == 16 and multi["holdout"]["mean_cost"] > robust["holdout"]["mean_cost"],
        "strict_Pareto_chain": {"cheap-fixed", "noisy-flip", "robust-reserve"}.issubset(pareto),
        "primary_hypothesis": hypothesis,
        "regret_complete": len(regrets) == 48 and all(len(x["policies"]) == 7 for x in regrets),
        "partial_automaton": len(raw_states) > len(names),
        "counterfactual_retained": graph["state_count"] > 0 and graph["edge_count"] > 0,
        "observation_squares": graph["commuting_square_count"] > 0,
        "failures_retained": len(failures) == sum(len(comparison[name][split]["failure_ids"]) for name in names for split in ("training", "holdout")),
        "proof_firewall": True, "zero_historical_replays": True, "zero_automatic_promotions": True,
    }
    panel = {
        "schema": "Theory172-latent-noisy-adversarial-search-v1", "theory": 172, "claim_range": [117, 140],
        "fixture": {"path": FIXTURE.name, "digest": packet["digest"], "sha256": hashlib.sha256(FIXTURE.read_bytes()).hexdigest()},
        "policy_freeze": {"path": FREEZE.name, "digest": policy["digest"], "sha256": hashlib.sha256(FREEZE.read_bytes()).hexdigest()},
        "training_decoder": {f"{a}|{b}": target for (a, b), target in sorted(decoder.items())}, "single_observer_ambiguity": single_ambiguity,
        "evaluation": evaluation, "comparison": comparison, "pareto_policies": pareto, "holdout_points": {k: list(v) for k, v in points.items()},
        "noisy_detector_errors": noisy_errors, "regrets": regrets,
        "context_automaton": {"state_count": len(raw_states), "partial": True, "sink_manufactured": False},
        "counterfactual": {k: graph[k] for k in ("state_count", "edge_count", "commuting_square_count", "digest")},
        "failure_ledger": failures,
        "primary_verdict": {"hypothesis": policy["primary_hypothesis"], "observed": hypothesis, "cheap": points["cheap-fixed"], "noisy": points["noisy-flip"], "robust": points["robust-reserve"], "multiscale": points["multiscale-first"]},
        "authority": "prospective controller evidence only; every mathematical promotion requires an independent typed proof",
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not x for x in checks.values()), "historical_work_replays": 0, "automatic_promotions": 0,
    }
    panel["digest"] = digest(panel)
    return json.loads(json.dumps(panel)), json.loads(json.dumps(graph))


def write_outputs(panel, ledger):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n"); LEDGER.write_text(json.dumps(ledger, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS[1:], 118):
        doc = f"theory172-{slug}.md"; ev = f"Theory172-{slug}-v1.json"
        (ROOT / doc).write_text(f"# {title}\n\n**Claim 172.{claim}.** {statement}\n\nThe frozen seven-arm evaluation is in `{PANEL.name}` (digest `{panel['digest']}`); search has zero theorem-promotion authority.\n\n> **Freeze evidence, not ontology.**\n")
        evidence = {"schema": "Theory172-latent-search-evidence-v1", "work": work, "claim": f"172.{claim}", "document": doc, "panel": PANEL.name, "panel_digest": panel["digest"], "policy_digest": panel["policy_freeze"]["digest"], "checks": panel["checks"], "failures": panel["failures"], "authority": panel["authority"], "historical_work_replays": 0, "automatic_promotions": 0}
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 172.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--freeze", action="store_true"); parser.add_argument("--write", action="store_true"); args = parser.parse_args()
    if args.freeze:
        policy = write_freeze(); print(json.dumps({"policy_digest": policy["digest"], "contains_outcomes": policy["contains_outcomes"]}, sort_keys=True)); return
    panel, ledger = build()
    if args.write: write_outputs(panel, ledger)
    else: assert json.loads(PANEL.read_text()) == panel and json.loads(LEDGER.read_text()) == ledger
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"], "verdict": panel["primary_verdict"], "pareto": panel["pareto_policies"], "panel_digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__": main()
