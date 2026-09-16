#!/usr/bin/env python3
"""Theory 167 counterfactual action system and prospective controller test.

This is a designed interface benchmark on the native Theory 164 clients.  It
does not estimate atlas prevalence and it cannot promote a mathematical claim.
Unlike the Wave-25 replay, every primitive action is evaluated from every
reachable phase-index-free sufficient-statistic state for which it is defined.
"""
from __future__ import annotations

import argparse
from collections import defaultdict, deque
from dataclasses import asdict, dataclass, replace
import heapq
import json
from pathlib import Path

from adaptive_operator_chart import ContentAddressedObserverCache, TypedObserverRegistry, digest
from theory164_native_clients import (
    ChowBranchClient, ChowDegreeClient, OccurrenceMobiusClient, chow_registry,
)


ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "theory167-counterfactual-search-panel.json"
EVIDENCE = ROOT / "evidence/Theory167-counterfactual-search-v1.json"


CLIENTS = {
    "occurrence": OccurrenceMobiusClient(),
    "degree": ChowDegreeClient(),
    "branch-holdout": ChowBranchClient(),
}


def registry_for(episode: str):
    return chow_registry() if episode.startswith(("degree", "branch")) else TypedObserverRegistry()


def overlay(features):
    return tuple({"id": f"frozen-{feature}", "features": [feature]} for feature in sorted(features))


def charts_for(state):
    return CLIENTS[state.episode].charts({}, overlay(state.features))


def collision_partition(observations):
    if not observations:
        return ()
    charts = sorted({chart for _observer, rows in observations for chart, _signature in rows})
    buckets = defaultdict(list)
    by_observer = {observer: dict(rows) for observer, rows in observations}
    for chart in charts:
        fingerprint = tuple((observer, by_observer[observer].get(chart))
                            for observer in sorted(by_observer))
        buckets[fingerprint].append(chart)
    return tuple(sorted((tuple(sorted(group)) for group in buckets.values() if len(group) > 1),
                        key=lambda row: (len(row), row)))


@dataclass(frozen=True, order=True)
class SearchState:
    episode: str
    features: tuple[str, ...] = ()
    observations: tuple[tuple[str, tuple[tuple[str, str], ...]], ...] = ()
    spent: int = 0
    budget: int = 20
    guard_debt: int = 0
    submitted: bool = False
    outcome: str = "open"

    @property
    def collisions(self):
        return collision_partition(self.observations)

    @property
    def separated(self):
        chart_count = len(charts_for(self))
        return bool(self.observations) and chart_count > 1 and not self.collisions


OBSERVERS = tuple(f"observe:{name}" for name in
                  ("structural", "polynomial-rank", "hodge", "weighted",
                   "branch-address", "isotypic", "moment"))
REFINEMENTS = ("refine:hodge", "refine:weighted")
ACTIONS = OBSERVERS + REFINEMENTS + ("submit",)


def step(state: SearchState, action: str) -> SearchState | None:
    """Pure partial transition.  No global cache, atlas, or input is mutated."""
    if state.submitted or action not in ACTIONS:
        return None
    client = CLIENTS[state.episode]
    if action == "submit":
        if not state.observations:
            return replace(state, submitted=True, outcome="rejected", guard_debt=state.guard_debt + 1)
        outcome = "guarded useful" if state.separated else "open"
        return replace(state, submitted=True, outcome=outcome)

    if action.startswith("observe:"):
        observer = action.split(":", 1)[1]
        if observer in dict(state.observations):
            return None
        registry = registry_for(state.episode)
        specs = {spec.name: spec for spec in registry.specs}
        if observer not in specs or state.spent + specs[observer].cost > state.budget:
            return None
        cache = ContentAddressedObserverCache()
        rows = []
        for name, chart in sorted(charts_for(state).items()):
            item = registry.observe(chart, specs[observer], cache, hypothetical=False)
            if item is None:
                return None
            rows.append((name, digest(item.signature)))
        observations = tuple(sorted(state.observations + ((observer, tuple(rows)),)))
        return replace(state, observations=observations,
                       spent=state.spent + specs[observer].cost)

    observer = action.split(":", 1)[1]
    if observer not in dict(state.observations) or not state.collisions or state.spent + 1 > state.budget:
        return None
    proposals = client.refinement_overlay(observer, state.collisions, 0)
    # Only rows that alter a native chart are refinement actions.  Diagnostic
    # notices emitted after separation remain transducer output, not actions.
    revealed = tuple(sorted({feature for row in proposals for feature in row.get("features", ())
                             if feature.startswith("reveal-native-")}))
    new_features = tuple(sorted(set(state.features) | set(revealed)))
    if not revealed or new_features == state.features:
        return None
    return replace(state, features=new_features, spent=state.spent + 1)


def reachable(episode, budget=20):
    initial = SearchState(episode, budget=budget)
    todo, seen, edges = deque([initial]), {initial}, {}
    while todo:
        state = todo.popleft()
        for action in ACTIONS:
            target = step(state, action)
            if target is None:
                continue
            edges[(state, action)] = target
            if target not in seen:
                seen.add(target); todo.append(target)
    return initial, tuple(sorted(seen)), edges


def full_key(state):
    return (state.episode, state.features, state.observations, state.budget - state.spent,
            state.guard_debt, state.submitted, state.outcome)


def semantic_key(state):
    observed = tuple(observer for observer, _rows in state.observations)
    return (state.episode, state.features, observed, state.collisions,
            state.budget - state.spent, state.guard_debt, state.submitted, state.outcome)


def coarse_key(state):
    return (state.episode, tuple(observer for observer, _ in state.observations),
            state.budget - state.spent, state.submitted, state.outcome)


def portable_key(state):
    """Episode-erasing proposal used only to test portability."""
    normalized_features = tuple(sorted(
        "address" if "address" in feature else "weights" if "weight" in feature or "multiplicity" in feature
        else feature for feature in state.features))
    collision_shape = tuple(sorted(map(len, state.collisions)))
    return (normalized_features, tuple(observer for observer, _ in state.observations),
            collision_shape, state.budget - state.spent, state.submitted, state.outcome)


def quotient_test(states, edges, key):
    failures = []
    buckets = defaultdict(list)
    for state in states:
        buckets[key(state)].append(state)
    for qkey, members in buckets.items():
        for action in ACTIONS:
            images = set()
            for state in members:
                target = edges.get((state, action))
                images.add(None if target is None else key(target))
            if len(images) > 1:
                failures.append({"class": digest(qkey), "action": action,
                                 "member_count": len(members), "image_count": len(images)})
    return {"classes": len(buckets), "congruent": not failures,
            "failure_count": len(failures), "failures": failures[:12]}


def minimize_partial(states, edges):
    """Colored Myhill--Nerode refinement without manufacturing a sink."""
    partition = {}
    colors = {}
    for state in states:
        color = state.outcome if state.submitted else "continuing"
        colors.setdefault(color, len(colors))
        partition[state] = colors[color]
    while True:
        signatures, new = {}, {}
        for state in states:
            transitions = tuple((action, None if (state, action) not in edges
                                 else partition[edges[(state, action)]]) for action in ACTIONS)
            signature = (state.outcome if state.submitted else "continuing", transitions)
            signatures.setdefault(signature, len(signatures))
            new[state] = signatures[signature]
        if all(new[state] == partition[state] for state in states):
            break
        # Block numbers may permute. Compare equivalence relations, not labels.
        old_groups = {frozenset(s for s in states if partition[s] == block)
                      for block in set(partition.values())}
        new_groups = {frozenset(s for s in states if new[s] == block)
                      for block in set(new.values())}
        partition = new
        if old_groups == new_groups:
            break
    return partition


def state_id(state):
    return digest(asdict(state))[:20]


def commuting_squares(states, edges):
    squares = set()
    hostile = set()
    square_witnesses = {}
    hostile_witnesses = {}
    for state in states:
        for i, left in enumerate(ACTIONS):
            for right in ACTIONS[i + 1:]:
                a = edges.get((state, left)); b = edges.get((state, right))
                if a is None or b is None:
                    continue
                ar = edges.get((a, right)); bl = edges.get((b, left))
                if ar is not None and bl is not None:
                    pair = (left, right)
                    if ar == bl:
                        squares.add(pair)
                        square_witnesses.setdefault(pair, {
                            "state": state_id(state), "left_then_right": state_id(ar),
                            "right_then_left": state_id(bl)})
                    else:
                        hostile.add(pair)
                        hostile_witnesses.setdefault(pair, {
                            "state": state_id(state), "left_then_right": state_id(ar),
                            "right_then_left": state_id(bl)})
    return (tuple(sorted(squares)), tuple(sorted(hostile)),
            square_witnesses, hostile_witnesses)


def transition_ledger(states, edges):
    state_rows = [{"id": state_id(state), **asdict(state),
                   "collisions": [list(row) for row in state.collisions]}
                  for state in states]
    edge_rows = [{"source": state_id(source), "action": action, "target": state_id(target)}
                 for (source, action), target in sorted(edges.items(),
                                                        key=lambda row: (state_id(row[0][0]), row[0][1]))]
    return {"states": state_rows, "edges": edge_rows,
            "state_digest": digest(state_rows), "edge_digest": digest(edge_rows)}


def successful_path_count(initial, edges):
    memo = {}
    def visit(state):
        if state in memo:
            return memo[state]
        if state.submitted:
            return int(state.outcome == "guarded useful")
        total = sum(visit(target) for (source, _action), target in edges.items() if source == state)
        memo[state] = total
        return total
    return visit(initial)


def run_word(episode, word, budget=20):
    state = SearchState(episode, budget=budget)
    used, skipped = [], []
    for action in word:
        target = step(state, action)
        if target is None:
            skipped.append(action)
        else:
            state = target; used.append(action)
    if not state.submitted:
        state = step(state, "submit")
        used.append("submit")
    return {"episode": episode, "word": used, "attempted_word": list(word),
            "undefined_attempts": skipped, "decision_count": len(word), "spent": state.spent,
            "outcome": state.outcome, "separated": state.separated,
            "guard_debt": state.guard_debt}


def shortest_successful_word(episode, budget=20):
    """Dijkstra extraction on the frozen partial action graph."""
    initial = SearchState(episode, budget=budget)
    queue = [(0, 0, (), initial)]
    best = {initial: (0, 0)}
    while queue:
        cost, length, word, state = heapq.heappop(queue)
        if best.get(state) != (cost, length):
            continue
        if state.submitted and state.outcome == "guarded useful":
            return word
        for action in ACTIONS:
            target = step(state, action)
            if target is None:
                continue
            key = (target.spent, length + 1)
            if key < best.get(target, (10 ** 9, 10 ** 9)):
                best[target] = key
                heapq.heappush(queue, (key[0], key[1], word + (action,), target))
    raise RuntimeError(f"no successful word for {episode}")


def common_prefix(words):
    prefix = []
    for columns in zip(*words):
        if len(set(columns)) != 1:
            break
        prefix.append(columns[0])
    return tuple(prefix)


BASELINE = ("submit",)
FIXED_TYPED = ("observe:structural", "observe:polynomial-rank", "observe:hodge",
            "refine:hodge", "observe:weighted", "refine:weighted",
            "observe:branch-address", "observe:moment", "submit")
def compute():
    episodes = {}
    all_squares, all_hostile = set(), set()
    for episode in CLIENTS:
        initial, states, edges = reachable(episode)
        partition = minimize_partial(states, edges)
        squares, hostile, square_witnesses, hostile_witnesses = commuting_squares(states, edges)
        all_squares.update(squares); all_hostile.update(hostile)
        ledger = transition_ledger(states, edges)
        episodes[episode] = {
            "state_count": len(states), "transition_count": len(edges),
            "terminal_colors": {color: sum(s.submitted and s.outcome == color for s in states)
                                for color in ("guarded useful", "open", "rejected")},
            "full": quotient_test(states, edges, full_key),
            "semantic": quotient_test(states, edges, semantic_key),
            "coarse_without_features": quotient_test(states, edges, coarse_key),
            "minimal_colored_classes": len(set(partition.values())),
            "minimal_partition_digest": digest(sorted((state_id(state), block)
                                                        for state, block in partition.items())),
            "commuting_squares": [list(pair) for pair in squares],
            "noncommuting_defined_pairs": [list(pair) for pair in hostile],
            "square_witnesses": {"|".join(pair): row for pair, row in square_witnesses.items()},
            "noncommuting_witnesses": {"|".join(pair): row for pair, row in hostile_witnesses.items()},
            "successful_path_count": successful_path_count(initial, edges),
            "transition_ledger": ledger,
            "has_explicit_round_index": "round" in SearchState.__dataclass_fields__,
        }
    all_states, all_edges = [], {}
    for episode in CLIENTS:
        _initial, states, edges = reachable(episode)
        all_states.extend(states); all_edges.update(edges)
    portable = quotient_test(tuple(all_states), all_edges, portable_key)
    training_words = {episode: shortest_successful_word(episode)
                      for episode in ("occurrence", "degree")}
    learned_prefix = common_prefix(tuple(training_words.values()))
    holdout_optimum = shortest_successful_word("branch-holdout")
    arms = {
        "baseline": [run_word(episode, BASELINE) for episode in CLIENTS],
        "fixed-typed-schedule": [run_word(episode, FIXED_TYPED) for episode in CLIENTS],
        "training-minimal-word": [run_word(episode, learned_prefix) for episode in CLIENTS],
        "per-episode-oracle": [run_word(episode, shortest_successful_word(episode)) for episode in CLIENTS],
    }
    summary = {}
    for name, rows in arms.items():
        summary[name] = {
            "recovered": sum(row["outcome"] == "guarded useful" for row in rows),
            "cost": sum(row["spent"] for row in rows),
            "guard_debt": sum(row["guard_debt"] for row in rows),
            "episodes": rows,
        }
    controller_training = [row for row in arms["training-minimal-word"]
                           if row["episode"] != "branch-holdout"]
    controller_holdout = next(row for row in arms["training-minimal-word"]
                              if row["episode"] == "branch-holdout")
    return {
        "system": "counterfactual-native-search-action/v1",
        "episodes": episodes, "actions": list(ACTIONS),
        "outcome_colors": ["externally reconstructed", "guarded useful", "open", "rejected"],
        "arms": summary,
        "training": {"episodes": [row["episode"] for row in controller_training],
                     "shortest_words": {name: list(word) for name, word in training_words.items()},
                     "learned_common_prefix": list(learned_prefix),
                     "training_only_policy_digest": digest({
                         "training_words": training_words, "learned_common_prefix": learned_prefix}),
                     "all_recover": all(row["outcome"] == "guarded useful" for row in controller_training)},
        "holdout": {"episode": "branch-holdout",
                    "recovered": controller_holdout["outcome"] == "guarded useful",
                    "cost": controller_holdout["spent"],
                    "shortest_word": list(holdout_optimum),
                    "shortest_cost": run_word("branch-holdout", holdout_optimum)["spent"],
                    "verdict": "the training-minimal word does not separate this declared leave-one-client-out fixture"},
        "cross_episode_portable_encoding": portable,
        "all_commuting_pairs": [list(pair) for pair in sorted(all_squares)],
        "all_noncommuting_defined_pairs": [list(pair) for pair in sorted(all_hostile)],
        "all_transitions_serialized": all(
            row["transition_count"] == len(row["transition_ledger"]["edges"])
            for row in episodes.values()),
        "ledger_ids_unique_and_resolved": all(
            len({state["id"] for state in row["transition_ledger"]["states"]}) == row["state_count"]
            and all(edge["source"] in {state["id"] for state in row["transition_ledger"]["states"]}
                    and edge["target"] in {state["id"] for state in row["transition_ledger"]["states"]}
                    for edge in row["transition_ledger"]["edges"])
            for row in episodes.values()),
        "automatic_promotions": 0,
        "authority": "designed native-client interface benchmark; candidate strategy only",
        "scope_stop": "one leave-one-client-out failure is not a generalization theorem or atlas-wide search result",
    }


def checks(panel):
    episodes = panel["episodes"]
    return {
        "three_native_episodes": len(episodes) == 3,
        "no_explicit_round_index": all(not row["has_explicit_round_index"] for row in episodes.values()),
        "counterfactual_branching": all(row["transition_count"] > row["state_count"] for row in episodes.values()),
        "full_congruent": all(row["full"]["congruent"] for row in episodes.values()),
        "semantic_congruent_but_injective": all(row["semantic"]["congruent"] and
                                                  row["semantic"]["classes"] == row["state_count"]
                                                  for row in episodes.values()),
        "coarse_failure_visible": any(not row["coarse_without_features"]["congruent"] for row in episodes.values()),
        "portable_encoding_failure_visible": not panel["cross_episode_portable_encoding"]["congruent"],
        "partial_no_sink": "sink" not in panel,
        "fixed_colors": panel["outcome_colors"] == ["externally reconstructed", "guarded useful", "open", "rejected"],
        "baseline_not_recovered": panel["arms"]["baseline"]["recovered"] == 0,
        "fixed_typed_all_recovered": panel["arms"]["fixed-typed-schedule"]["recovered"] == 3,
        "controller_training_recovered": panel["training"]["all_recover"],
        "training_shortcut_extracted": panel["training"]["learned_common_prefix"] == ["observe:moment", "submit"],
        "leave_one_client_out_negative": not panel["holdout"]["recovered"],
        "holdout_oracle_cost_11": panel["holdout"]["shortest_cost"] == 11,
        "all_transitions_serialized": panel["all_transitions_serialized"],
        "ledger_ids_resolved": panel["ledger_ids_unique_and_resolved"],
        "zero_promotions": panel["automatic_promotions"] == 0,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = compute(); verdict = checks(panel)
    out = {"panel": panel, "checks": verdict, "failures": [k for k, v in verdict.items() if not v]}
    out["digest"] = digest(out)
    if args.write:
        raw = json.dumps(out, sort_keys=True, indent=2) + "\n"
        PANEL.write_text(raw); EVIDENCE.write_text(raw)
    print(json.dumps(out, sort_keys=True, indent=2))
    raise SystemExit(bool(out["failures"]))


if __name__ == "__main__":
    main()


__all__ = ["SearchState", "ACTIONS", "step", "reachable", "compute", "checks"]
