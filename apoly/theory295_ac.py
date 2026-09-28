"""Paid cross-relator conjugate/multiply/restore macro; ordinary AC only."""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict
from hashlib import sha256
import heapq
import json
from pathlib import Path
import time

import theory290_ac as p
from theory292_ac import WordDAG


ROOT = Path(__file__).resolve().parents[1]
SALT = "theory295-fixed-DAG-cross-relator-overlap-v1:"
ARMS = ("atomic", "cross-overlap")
BUDGETS = (2048, 8192, 32768)


def hashed_word(length, label):
    word, block = [], 0
    while len(word) < length:
        raw = sha256((SALT + label + ":" + str(block)).encode()).digest()
        block += 1
        for byte in raw:
            allowed = tuple(a for a in (1, -1, 2, -2) if not word or a != -word[-1])
            if byte >= 256 - 256 % len(allowed):
                continue
            word.append(allowed[byte % len(allowed)])
            if len(word) == length:
                break
    return tuple(word)


def excluded_orbits():
    excluded, names = p.historical_orbits()
    for n in range(281, 295):
        path = ROOT / f"theory{n}-ac-design.json"
        if path.exists():
            names.append(path.name)
            for row in json.loads(path.read_text()).get("cases", []):
                excluded.add(p.cyclic.signed_key(tuple(tuple(w) for w in row["source"])))
    return excluded, names


def design():
    excluded, names = excluded_orbits()
    frozen = json.loads((ROOT / "theory294-ac-design.json").read_text())
    cases = [{**row, "stratum": "inherited-unresolved"} for row in frozen["cases"]
             if row["stratum"] == "inherited-unresolved"]
    assert len(cases) == 10
    original_count = len(excluded)
    draws = 0
    for lengths in ((3, 4), (5, 6), (7, 8), (9, 10)):
        draw = 0
        while True:
            label = str(lengths) + ":" + str(draw)
            source = tuple(hashed_word(n, label + ":" + str(i)) for i, n in enumerate(lengths))
            draw += 1
            draws += 1
            key = p.cyclic.signed_key(source)
            if abs(p.determinant(source)) != 1 or key in excluded:
                continue
            excluded.add(key)
            cases.append({"id": f"fresh-{lengths[0]}", "source": source,
                          "stratum": "fresh", "draw": draw - 1})
            break
    return {"schema": "Theory295ACPlan-v1", "salt": SALT,
            "baseline_commit": "c4996fefc4a6a92a3be6655652651d16dc997d08",
            "cases": cases, "arms": ARMS, "budgets": BUDGETS, "limits": asdict(p.LIMITS),
            "representation": "same canonical prefix DAG; fourteen ordinary native moves",
            "macro": "enumerate 16 one-letter conjugate-other/multiply-target/restore-other triples; choose minimum strictly decreasing final length then lexicographic atom path; admit final state only",
            "ordering": "cross-overlap arm pays all16 candidate triple predictions before atomic successors; same (length,depth,atomic_path) queue priority",
            "caps": "input+4 peak window; depth96 and path-work8192 count every expanded macro atom and intermediate state",
            "cost": "Meter tariffs include all48 uncached native planning transitions, candidate comparisons, guards, selected triple DAG execution, intermediate trace, queue/history and terminal uncached execution/replay",
            "seen": "same literal DAG state set; macro interior states are retained in history, not queued or marked seen merely by being interior",
            "historical_novelty_guard": "cross-relator conjugated multiplication, not cyclic stripping; all atoms are existing ordinary AC moves; not a claim of new group-theoretic move",
            "freshness": "four signed-orbit-disjoint from every listed frozen design; outcomes not consulted",
            "excluded_design_pins": [{"path": name, "sha256": sha256((ROOT/name).read_bytes()).hexdigest()}
                                      for name in names],
            "excluded_orbits": original_count, "panel_generation_draws": draws,
            "offline_generation": "shared frozen panel; generation cost outside online budget and disclosed",
            "not_assumed_trivial": True, "automatic_promotions": 0}


def cross_overlap(dag, state, meter, *, remaining_depth, remaining_work, peak):
    """Paid exact lookahead, followed by a literal three-atom expansion.

    The other relator is conjugated by one signed generator, used in a right
    multiplication of the target, then restored.  No cyclic equivalence or
    simultaneous relator conjugation is free.  Every candidate is paid.
    """
    source = dag.decode(state)
    candidates = []
    for row in (0, 1):
        other = 1-row
        for sign in (1, -1):
            for letter in (1, -1, 2, -2):
                conjugate = 6+4*other+(1, -1, 2, -2).index(letter)
                restore = 6+4*other+(1, -1, 2, -2).index(-letter)
                multiply = 2+2*row+(sign < 0)
                moves = (conjugate, multiply, restore)
                meter.charge("overlap_plan_candidate", 3, moves)
                current, lengths = source, []
                for move in moves:
                    current = p.materialize(current, move, meter, "overlap_prediction_native")
                    lengths.append(p.size(current))
                meter.charge("overlap_plan_guards", 4, (moves, lengths))
                if remaining_depth < 3 or max(lengths) > peak or sum(lengths) > remaining_work:
                    continue
                if lengths[-1] < p.size(source):
                    candidates.append((lengths[-1], moves, tuple(lengths)))
    if not candidates:
        return {"status": "empty", "moves": (), "states": [], "lengths": [],
                "predicted_candidates": 16}
    meter.charge("overlap_choose", len(candidates))
    _, moves, predicted = min(candidates)
    current, states, lengths = state, [], []
    for move in moves:
        meter.charge("overlap_cap_guard", 1, (move, remaining_depth))
        current = dag.move(current, move)
        length = dag.size(current)
        meter.charge("overlap_trace_append", 3, (move, length))
        states.append(current)
        lengths.append(length)
    assert tuple(lengths) == predicted
    return {"status": "expanded", "moves": moves, "states": states,
            "lengths": lengths, "predicted_candidates": 16}


def run(source, budget, arm):
    if arm not in ARMS:
        raise ValueError("unknown frozen Theory295 arm")
    meter = p.Meter(budget)
    start = time.monotonic()
    dag, certificate = None, None
    expanded = generated = admitted = 0
    macro_attempts = macro_branches = macro_atoms = 0
    macro_samples, reserve = [], []
    stops = Counter()
    path_found = states_found = None
    status = "bounded_no_certificate"
    peak = min(p.LIMITS.max_total_relator_length, p.size(source) + 4)
    try:
        meter.charge("source_validation", 1 + p.size(source))
        p.ac.validate_state(source, p.ac.ORDINARY)
        if p.size(source) > p.LIMITS.max_total_relator_length or p.size(source) > p.LIMITS.max_work:
            raise p.ac.GuardError("initial native resource cap")
        meter.charge("preparation_abelianization", 1 + 2 * p.size(source))
        if abs(p.determinant(source)) != 1:
            raise p.ac.GuardError("unimodularity necessary, not a triviality claim")
        dag = WordDAG(meter)
        src = tuple(dag.encode(w) for w in source)
        target = tuple(dag.encode(w) for w in p.ac.TARGET)
        meter.charge("dag_queue", 5)
        queue = [(dag.size(src), 0, (), src, 0, dag.size(src))]
        history, seen = [(src, None, None)], {src}
        while queue:
            meter.charge("dag_pop", 1)
            _, depth, path, state, rec, work = heapq.heappop(queue)
            meter.charge("dag_state_compare", 2)
            if state == target:
                ids, at = [], rec
                while at is not None:
                    meter.charge("dag_history_read", 3)
                    ss, at, mv = history[at]
                    ids.append(ss)
                ids.reverse()
                meter.charge("dag_history_reverse", len(ids))
                states = [dag.decode(ss) for ss in ids]
                path_found, states_found = path, states
                certificate, rejected = p.paid_completion(source, path, states, meter)
                if certificate is not None:
                    status = "found"
                else:
                    status = "target_without_paid_completion"
                    reserve.append(rejected)
                break
            if depth >= p.LIMITS.max_path_length:
                stops["path_cap"] += 1
                continue
            expanded += 1

            def admit(segment, moves):
                nonlocal admitted
                final = segment[-1]
                lengths = [dag.size(ss) for ss in segment]
                if max(lengths) > peak:
                    stops["window"] += 1
                    return False
                if depth + len(moves) > p.LIMITS.max_path_length:
                    stops["path_cap"] += 1
                    return False
                if work + sum(lengths) > p.LIMITS.max_work:
                    stops["work_cap"] += 1
                    return False
                meter.charge("dag_seen_lookup", 2)
                if final in seen:
                    stops["already_seen"] += 1
                    return False
                newpath = path + tuple(moves)
                meter.charge("dag_queue", 5 + len(newpath), (newpath, final))
                seen.add(final)
                predecessor = rec
                for ss, move in zip(segment, moves):
                    history.append((ss, predecessor, move))
                    predecessor = len(history) - 1
                admitted += 1
                heapq.heappush(queue, (lengths[-1], depth + len(moves), newpath,
                                      final, predecessor, work + sum(lengths)))
                return True

            if arm == "cross-overlap":
                macro_attempts += 1
                result = cross_overlap(dag, state, meter,
                          remaining_depth=p.LIMITS.max_path_length - depth,
                          remaining_work=p.LIMITS.max_work - work, peak=peak)
                macro_atoms += len(result["moves"])
                generated += len(result["moves"])
                if result["moves"] and len(macro_samples) < 8:
                    macro_samples.append({"start_path": path, "moves": result["moves"],
                                          "intermediate_lengths": result["lengths"], "status": result["status"]})
                if result["status"] == "expanded":
                    macro_branches += int(admit(result["states"], result["moves"]))
                elif result["status"] != "empty":
                    stops["macro_" + result["status"]] += 1
            for move in range(14):
                meter.charge("preparation_select", 1, (path, move))
                nxt = dag.move(state, move)
                generated += 1
                admit([nxt], (move,))
        else:
            status = "visible_queue_exhausted"
    except p.BudgetStop:
        status = "total_budget_stop"
    assert meter.used == sum(meter.counts.values()) <= budget
    return {"status": status, "total_modeled_work": meter.used,
            "cost_by_phase": dict(meter.counts), "events_by_phase": dict(meter.events),
            "event_digest": meter.digest.hexdigest(), "budget_stop": meter.last_rejection,
            "expanded_states": expanded, "materialized_successors": generated,
            "admitted_states": admitted, "dag_nodes": len(dag.nodes) if dag else 0,
            "intern_hits": dag.hits if dag else 0, "search_peak": peak, "stop_counts": dict(stops),
            "macro_attempts": macro_attempts, "macro_admitted_branches": macro_branches,
            "macro_completed_attempt_atoms": macro_atoms, "macro_samples": macro_samples,
            "interrupted_macro_atoms_note": "completed DAG native steps during a budget-interrupted macro remain paid in phase totals; not included in completed-attempt count",
            "certificate": certificate, "target_proposal_path": path_found,
            "target_proposal_states": states_found, "completion_reserve_rejections": reserve,
            "seconds": time.monotonic() - start, "automatic_promotions": 0}


def build():
    if not __debug__:
        raise RuntimeError("exact audit assertions must be enabled")
    frozen_path = ROOT / "theory295-ac-plan.json"
    frozen = json.loads(frozen_path.read_text())
    if frozen != json.loads(json.dumps(design())):
        raise ValueError("frozen design differs from current deterministic design")
    rows, replays, sample_replays, certificate_review_atoms, sample_review_atoms = [], 0, 0, 0, 0
    for case in frozen["cases"]:
        source = tuple(tuple(w) for w in case["source"])
        for budget in frozen["budgets"]:
            arms = {arm: run(source, budget, arm) for arm in frozen["arms"]}
            for result in arms.values():
                if result["certificate"]:
                    certificate_review_atoms += p.independent_replay(result["certificate"])
                    replays += 1
                for sample in result["macro_samples"]:
                    path = tuple(sample["start_path"]) + tuple(sample["moves"])
                    trace = p.independent_trace(source, path)
                    tail = trace["states"][len(sample["start_path"]) + 1:]
                    assert [p.size(state) for state in tail] == sample["intermediate_lengths"]
                    sample_replays += 1
                    sample_review_atoms += len(path)
            rows.append({**case, "budget": budget, "arms": arms})
    summary = {str(budget): {stratum: {arm: {
        "solves": sum(r["arms"][arm]["status"] == "found" for r in rows
                      if r["budget"] == budget and r["stratum"] == stratum),
        "solved_ids": [r["id"] for r in rows if r["budget"] == budget and r["stratum"] == stratum
                       and r["arms"][arm]["status"] == "found"],
        "total_modeled_work": sum(r["arms"][arm]["total_modeled_work"] for r in rows
                                  if r["budget"] == budget and r["stratum"] == stratum),
        "macro_admitted_branches": sum(r["arms"][arm]["macro_admitted_branches"] for r in rows
                                       if r["budget"] == budget and r["stratum"] == stratum)}
        for arm in frozen["arms"]} for stratum in ("fresh", "inherited-unresolved")}
        for budget in frozen["budgets"]}
    return {"schema": "Theory295AC-v1", "rows": rows, "summary": summary,
            "design_sha256": sha256(frozen_path.read_bytes()).hexdigest(),
            "pins": [{"path": name, "sha256": sha256((ROOT/name).read_bytes()).hexdigest()}
                     for name in ("apoly/theory295_ac.py", "apoly/theory292_ac.py", "apoly/theory290_ac.py",
                                  "apoly/theory264_ac_receiver.py", "tests/test_theory295_ac.py")],
            "hostile_replay": hostile_replay_audit(),
            "independent_certificate_replays": replays, "independent_macro_sample_replays": sample_replays,
            "additional_review_atomic_steps": 2 * certificate_review_atoms + sample_review_atoms,
            "certificate_review_distinct_trace_steps": certificate_review_atoms,
            "macro_sample_review_trace_steps": sample_review_atoms,
            "review_cost_scope": "outside online budget; certificate native+independent replays and sampled independent macro traces",
            "online_cost_scope": "declared event tariffs; not primitive CPU/RAM measurements",
            "automatic_promotions": 0}


def hostile_replay_audit():
    source = ((-2, 1), (2,))
    certificate = asdict(p.ac.replay(source, (11, 2, 10), target=p.ac.TARGET,
                                   limits=p.LIMITS))
    p.independent_replay(certificate)
    mutants = {
        "wrong_work": {**certificate, "work": certificate["work"]+1},
        "altered_restore_atom": {**certificate, "moves": (11, 2, 11)},
        "wrong_trace_digest": {**certificate, "states_digest": "0"*64},
    }
    rejected = []
    for name, mutant in mutants.items():
        try:
            p.independent_replay(mutant)
        except (AssertionError, p.ac.GuardError):
            rejected.append(name)
        else:
            raise AssertionError("altered replay was accepted: "+name)
    return {"source": source, "positive_certificate": certificate,
            "alterations_rejected": rejected,
            "missing_restore_is_not_target": p.independent_trace(source, (11, 2))["target"] != p.ac.TARGET,
            "cost_scope": "separate synthetic hostile review; outside online benchmark budget"}


if __name__ == "__main__":
    import sys
    print(json.dumps(design() if "--design" in sys.argv else build(), indent=2, sort_keys=True))
