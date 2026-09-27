"""Preparation-aware exact AC search; standard-library-only bounded pilot."""
from dataclasses import asdict
from hashlib import sha256
from pathlib import Path
from collections import Counter
import heapq
import json
import time

import theory264_ac_receiver as ac
import theory279_ac as cyclic
from theory281_ac import historical_orbits
from test_theory270_ac_independent import independent_trace

ROOT = Path(__file__).resolve().parents[1]
BUDGETS = (2048, 8192, 32768)
ARMS = ("materialize", "length-gate")
LIMITS = ac.Limits(96, 96, 8192)
SALT = "theory290-preparation-aware-length-gate-v1:"


class BudgetStop(Exception):
    pass


class Meter:
    def __init__(self, budget):
        if type(budget) is not int or budget < 0:
            raise ValueError("literal nonnegative total budget required")
        self.budget = budget
        self.used = 0
        self.counts = Counter()
        self.events = Counter()
        self.digest = sha256()
        self.last_rejection = None

    def charge(self, phase, amount, address=()):
        if type(amount) is not int or amount < 0:
            raise ValueError("nonnegative exact event charge required")
        if self.used+amount > self.budget:
            self.last_rejection = {"phase": phase, "needed": amount, "remaining": self.budget-self.used}
            raise BudgetStop(phase)
        self.used += amount
        self.counts[phase] += amount
        self.events[phase] += 1
        self.digest.update(json.dumps((phase, amount, address), separators=(",", ":")).encode()+b"\n")


def size(state):
    return sum(map(len, state))


def determinant(state):
    counts = [[sum(1 if x == g else -1 if x == -g else 0 for x in w)
               for g in (1, 2)] for w in state]
    return counts[0][0]*counts[1][1]-counts[0][1]*counts[1][0]


def materialization_charge(state, move):
    d = ac.decode(move, ac.ORDINARY)
    old = state[d.i]
    if d.kind == "invert":
        raw, inverse = len(old), 0
    elif d.kind == "multiply":
        other = state[d.j]
        raw, inverse = len(old)+len(other), len(other) if d.sign < 0 else 0
    else:
        raw, inverse = len(old)+2, 0
    return 1+size(state)+raw+inverse


def materialize(state, move, meter, phase):
    meter.charge(phase, materialization_charge(state, move), (state, move))
    return ac.apply(state, move, ac.ORDINARY)


def predicted_length(state, move, meter):
    """Exact boundary-cancellation length without allocating the output word."""
    meter.charge("preparation_filter", 1, (state, move))
    d = ac.decode(move, ac.ORDINARY)
    old = state[d.i]
    rest = size(state)-len(old)
    if d.kind == "invert":
        return size(state)
    if d.kind == "multiply":
        other = state[d.j]
        k = 0
        while k < min(len(old), len(other)):
            meter.charge("preparation_filter", 1, (move, "boundary", k))
            b = other[k] if d.sign == 1 else -other[-1-k]
            if old[-1-k] != -b:
                break
            k += 1
        return rest+len(old)+len(other)-2*k
    if not old:
        return rest
    meter.charge("preparation_filter", 2, (move, "endpoints"))
    left, right = old[0] == -d.letter, old[-1] == d.letter
    return rest+len(old)+2-2*int(left)-2*int(right)


def paid_completion(source, path, expected_states, meter):
    meter.charge("preparation_reserve", 1+len(path))
    trace_work = 1+sum(size(state) for state in expected_states)
    certificate_work = trace_work+len(path)
    reserve = 2*sum(materialization_charge(state, move)
                    for state, move in zip(expected_states, path))+2*trace_work+certificate_work
    if reserve > meter.budget-meter.used:
        return None, {"needed": reserve, "remaining": meter.budget-meter.used}
    for phase in ("native_execution", "native_replay"):
        state = source
        got = [source]
        for move in path:
            state = materialize(state, move, meter, phase)
            got.append(state)
        meter.charge(phase+"_trace_validation", trace_work)
        if got != expected_states or state != ac.TARGET:
            raise AssertionError("original-source completion replay disagrees")
    lengths = [size(s) for s in expected_states]
    meter.charge("certificate_construction", certificate_work)
    if len(path) > LIMITS.max_path_length or max(lengths) > LIMITS.max_total_relator_length or sum(lengths) > LIMITS.max_work:
        raise AssertionError("native cap breach")
    certificate = {"spec": ac.ORDINARY, "source": source, "target": ac.TARGET,
                   "moves": path, "atomic_length": len(path), "peak_total_length": max(lengths),
                   "work": sum(lengths), "states_digest": ac.digest(expected_states)}
    return certificate, None


def run(source, budget, arm):
    if arm not in ARMS:
        raise ValueError("unknown preparation arm")
    meter = Meter(budget)
    start = time.monotonic()
    certificate = None
    found_path = None
    found_states = None
    stops = Counter()
    rejected_for_reserve = []
    expanded = generated = admitted = 0
    search_peak = min(LIMITS.max_total_relator_length, size(source)+2)
    seen = set()
    queue = []
    status = "bounded_no_certificate"
    try:
        meter.charge("source_validation", 1+size(source))
        ac.validate_state(source, ac.ORDINARY)
        meter.charge("preparation_abelianization", 1+2*size(source))
        if abs(determinant(source)) != 1:
            raise ac.GuardError("unimodularity necessary; not a triviality claim")
        meter.charge("preparation_queue", 1+size(source))
        heapq.heappush(queue, (size(source), 0, (), source, [source], size(source), 0))
        seen.add(source)
        while queue:
            meter.charge("preparation_pop", 1)
            _, depth, path, state, states, work, path_charge = heapq.heappop(queue)
            if state == ac.TARGET:
                certificate, rejected = paid_completion(source, path, states, meter)
                found_path, found_states = path, states
                if certificate is not None:
                    status = "found"
                    break
                rejected_for_reserve.append(rejected)
                status = "target_without_paid_completion"
                break
            if depth >= LIMITS.max_path_length:
                stops["path_cap"] += 1
                continue
            expanded += 1
            for move in range(14):
                meter.charge("preparation_select", 1, (path, move))
                if arm == "length-gate" and predicted_length(state, move, meter) > search_peak:
                    stops["length_gate"] += 1
                    continue
                nxt = materialize(state, move, meter, "preparation_native")
                generated += 1
                length = size(nxt)
                if length > search_peak:
                    stops["materialized_window_rejection"] += 1
                    continue
                if work+length > LIMITS.max_work:
                    stops["work_cap"] += 1
                    continue
                newpath = path+(move,)
                meter.charge("preparation_queue", 1+length+len(newpath), (newpath, nxt))
                if nxt in seen:
                    stops["already_seen"] += 1
                    continue
                seen.add(nxt)
                admitted += 1
                heapq.heappush(queue, (length, depth+1, newpath, nxt, states+[nxt], work+length,
                                      path_charge+materialization_charge(state, move)))
        else:
            status = "visible_queue_exhausted"
    except BudgetStop:
        status = "total_budget_stop"
    assert meter.used == sum(meter.counts.values()) <= budget
    return {"status": status, "total_modeled_work": meter.used,
            "cost_by_phase": dict(meter.counts), "events_by_phase": dict(meter.events),
            "event_digest": meter.digest.hexdigest(), "budget_stop": meter.last_rejection,
            "search_peak": search_peak, "expanded_states": expanded, "materialized_successors": generated,
            "admitted_states": admitted, "stop_counts": dict(stops),
            "certificate": certificate, "target_proposal_path": found_path,
            "target_proposal_states": found_states, "completion_reserve_rejections": rejected_for_reserve,
            "seconds": time.monotonic()-start, "automatic_promotions": 0}


def hashed_word(length, label):
    word, block = [], 0
    while len(word) < length:
        raw = sha256((SALT+label+":"+str(block)).encode()).digest()
        block += 1
        for byte in raw:
            allowed = tuple(a for a in (1, -1, 2, -2) if not word or a != -word[-1])
            if byte >= 256-256 % len(allowed):
                continue
            word.append(allowed[byte % len(allowed)])
            if len(word) == length:
                break
    return tuple(word)


def design():
    inherited = json.loads((ROOT/"theory289-ac-design.json").read_text())
    cases = [{"id": "carry-"+r["id"], "source": r["source"], "stratum": "inherited-unresolved"}
             for r in inherited["cases"] if r["stratum"] == "inherited-unresolved"]
    assert len(cases) == 10
    excluded, names = historical_orbits()
    for n in range(281, 290):
        p = ROOT/f"theory{n}-ac-design.json"
        if p.exists():
            names.append(p.name)
            for r in json.loads(p.read_text()).get("cases", []):
                excluded.add(cyclic.signed_key(tuple(tuple(w) for w in r["source"])))
    seen = set()
    draws = 0
    for lengths in ((3, 4), (5, 6), (7, 8), (9, 10)):
        accepted = draw = 0
        while accepted < 2:
            label = str(lengths)+":"+str(draw)
            source = tuple(hashed_word(n, label+":"+str(i)) for i, n in enumerate(lengths))
            draw += 1
            draws += 1
            key = cyclic.signed_key(source)
            if abs(determinant(source)) != 1 or key in excluded or key in seen:
                continue
            seen.add(key)
            cases.append({"id": f"fresh-{lengths[0]}-{accepted}", "source": source,
                          "stratum": "fresh", "draw": draw-1})
            accepted += 1
    return {"schema": "Theory290ACDesign-v1", "baseline": "f54ddfebdbcc52645b670939c9494a1799220f86",
            "salt": SALT, "cases": cases, "budgets": BUDGETS, "arms": ARMS,
            "limits": asdict(LIMITS), "excluded_orbits": len(excluded),
            "panel_generation_draws": draws, "not_assumed_trivial": True,
            "automatic_promotions": 0}


def independent_replay(certificate):
    source = tuple(tuple(w) for w in certificate["source"])
    exact = ac.replay(source, certificate["moves"], target=ac.TARGET, limits=LIMITS)
    assert ac.digest(asdict(exact)) == ac.digest(certificate)
    separate = independent_trace(source, certificate["moves"])
    assert separate["target"] == ac.TARGET
    assert separate["atomic_length"] == certificate["atomic_length"]
    assert separate["peak_total_length"] == certificate["peak_total_length"]
    assert separate["work"] == certificate["work"]
    assert ac.digest(separate["states"]) == certificate["states_digest"]
    return exact.atomic_length


def build():
    if not __debug__:
        raise RuntimeError("audit assertions must be enabled")
    frozen = json.loads((ROOT/"theory290-ac-design.json").read_text())
    rows = []
    independently_checked = review_steps = 0
    for case in frozen["cases"]:
        source = tuple(tuple(w) for w in case["source"])
        for budget in BUDGETS:
            arms = {}
            for arm in ARMS:
                result = run(source, budget, arm)
                if result["certificate"]:
                    review_steps += independent_replay(result["certificate"])
                    independently_checked += 1
                arms[arm] = result
            rows.append({**case, "budget": budget, "arms": arms})
    summary = {str(b): {stratum: {arm: {
        "successes": sum(r["arms"][arm]["status"] == "found" for r in rows if r["budget"] == b and r["stratum"] == stratum),
        "total_modeled_work": sum(r["arms"][arm]["total_modeled_work"] for r in rows if r["budget"] == b and r["stratum"] == stratum),
        "materialized_successors": sum(r["arms"][arm]["materialized_successors"] for r in rows if r["budget"] == b and r["stratum"] == stratum),
        "solved": [r["id"] for r in rows if r["budget"] == b and r["stratum"] == stratum and r["arms"][arm]["status"] == "found"]}
        for arm in ARMS} for stratum in ("fresh", "inherited-unresolved")} for b in BUDGETS}
    pins = {p: sha256((ROOT/p).read_bytes()).hexdigest() for p in (
        "theory290-ac-design.md", "theory290-ac-design.json", "apoly/theory290_ac.py",
        "apoly/theory264_ac_receiver.py", "theory289-ac.md")}
    return {"schema": "Theory290PreparationAwareAC-v1", "cases": rows, "summary": summary,
            "independent_certificate_replays": independently_checked,
            "additional_review_native_calls": 2*review_steps,
            "independent_distinct_kernel_steps": review_steps, "pins": pins,
            "preparation_cost_is_in_total_budget": True,
            "cost_scope": "declared deterministic validation/word/queue work model, not CPU time",
            "source": {"paper": "Andrews-Curtis, Free groups and handlebodies (1965), pp192-193",
                       "doi": "10.1090/S0002-9939-1965-0173241-8",
                       "primary_scan": "https://scispace.com/pdf/free-groups-and-handlebodies-1ftppv9dqq.pdf",
                       "guard": "ordinary literal14 expands allowed moves; no stable or arbitrary free basis move is free"},
            "automatic_promotions": 0}


if __name__ == "__main__":
    import sys
    print(json.dumps(design() if "--design" in sys.argv else build(), indent=2, sort_keys=True))
