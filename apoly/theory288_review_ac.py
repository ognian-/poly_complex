"""Independent, replay-only Theory288 AC audit. No search/producer imports."""
from collections import Counter
from copy import deepcopy
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((ROOT / path).read_text())


def digest(x):
    return sha256(json.dumps(x, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def inverse(w):
    return [-x for x in w[::-1]]


def reduce(w):
    out = []
    for a in w:
        assert type(a) is int and abs(a) in (1, 2)
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return out


def replay(source, moves):
    state = deepcopy(source)
    assert len(state) == 2 and all(reduce(w) == w for w in state)
    states = [deepcopy(state)]
    for m in moves:
        assert type(m) is int and 0 <= m < 14
        if m in (0, 1):
            state[m] = inverse(state[m])
        elif m in (2, 3, 4, 5):
            row = 0 if m < 4 else 1
            other = state[1 - row]
            state[row] = reduce(state[row] + (other if m % 2 == 0 else inverse(other)))
        else:
            row, position = divmod(m - 6, 4)
            letter = (1, -1, 2, -2)[position]
            state[row] = reduce([letter] + state[row] + [-letter])
        states.append(deepcopy(state))
    lengths = [sum(map(len, s)) for s in states]
    return states, (len(moves), max(lengths), sum(lengths))


def check_certificate(cert, source=None):
    assert cert["spec"] == "ac-r2-v1"
    if source is not None:
        assert cert["source"] == source
    states, costs = replay(cert["source"], cert["moves"])
    assert cert["target"] == states[-1]
    assert costs == (cert["atomic_length"], cert["peak_total_length"], cert["work"])
    assert digest(states) == cert["states_digest"]
    return costs[0]


def orbit_key(source):
    variants = []
    for permutation in ((0, 1), (1, 0)):
        for signs in product((1, -1), repeat=2):
            image = {permutation[i] + 1: signs[i] * (i + 1) for i in (0, 1)}
            rows = []
            for i in (0, 1):
                w = [image[abs(a)] * (1 if a > 0 else -1) for a in source[permutation[i]]]
                rows.append(tuple(w if signs[i] == 1 else inverse(w)))
            variants.append(tuple(rows))
    return min(variants)


def collect_sources(value, out):
    if isinstance(value, dict):
        s = value.get("source")
        if (type(s) is list and len(s) == 2 and all(type(w) is list for w in s)
                and all(type(a) is int and abs(a) in (1, 2) for w in s for a in w)
                and all(reduce(w) == w for w in s)):
            out.add(orbit_key(s))
        for child in value.values():
            collect_sources(child, out)
    elif isinstance(value, list):
        for child in value:
            collect_sources(child, out)


def hashed_word(length, label, salt):
    word, block = [], 0
    while len(word) < length:
        block_bytes = sha256((salt + label + ":" + str(block)).encode()).digest()
        block += 1
        for byte in block_bytes:
            allowed = [a for a in (1, -1, 2, -2) if not word or word[-1] != -a]
            if byte < 256 - 256 % len(allowed):
                word.append(allowed[byte % len(allowed)])
                if len(word) == length:
                    break
    return word


def audit():
    data, design = load("theory288-ac.json"), load("theory288-ac-design.json")
    for pin in data["pins"]:
        assert sha256((ROOT / pin["path"]).read_bytes()).hexdigest() == pin["sha256"]
    cases = {c["id"]: c for c in design["cases"]}
    assert len(cases) == 26 and len(data["cases"]) == 78
    old = load("theory287-ac.json")
    inherited = {"carry-" + row["id"]: row["source"] for row in old["cases"]
                 if row["budget"] == 256 and row["arms"]["row-escape"]["status"] != "found"}
    assert len(inherited) == 10
    assert {c["id"]: c["source"] for c in cases.values() if c["stratum"] == "inherited-unresolved"} == inherited
    excluded = set()
    historical = [f"theory{n}-ac-freeze.json" for n in range(265, 274)] + [
        "theory274-ac-design.json", "theory279-ac-design.json", "theory280-ac-design.json"]
    for name in historical:
        collect_sources(load(name), excluded)
    for n in range(281, 288):
        for row in load(f"theory{n}-ac-design.json")["cases"]:
            excluded.add(orbit_key(row["source"]))
    assert len(excluded) == design["excluded_orbits"] == 412
    fresh = [c for c in cases.values() if c["stratum"] == "fresh"]
    keys = [orbit_key(c["source"]) for c in fresh]
    assert len(keys) == len(set(keys)) == 16 and not (set(keys) & excluded)
    assert Counter(tuple(map(len, c["source"])) for c in fresh) == {(5, 6): 4, (7, 8): 4, (9, 10): 4, (11, 12): 4}
    for c in fresh:
        lengths = tuple(map(len, c["source"]))
        label = str(lengths) + ":" + str(c["draw"])
        assert c["source"] == [hashed_word(n, label + ":" + str(i), design["salt"])
                               for i, n in enumerate(lengths)]
    for c in cases.values():
        exponents = [[sum((1 if a > 0 else -1) for a in w if abs(a) == g)
                      for g in (1, 2)] for w in c["source"]]
        assert abs(exponents[0][0] * exponents[1][1] - exponents[0][1] * exponents[1][0]) == 1
    attempts = trace_steps = cert_occurrences = cert_steps = acquisitions = accepted = new_completions = 0
    symbolic_replay_steps = 0
    seen_rows = set()
    for row in data["cases"]:
        case, source = cases[row["id"]], row["source"]
        assert source == case["source"] and row["stratum"] == case["stratum"]
        assert row["budget"] in (64, 256, 512)
        assert (row["id"], row["budget"]) not in seen_rows
        seen_rows.add((row["id"], row["budget"]))
        one, two = row["arms"]["one-row"], row["arms"]["two-row"]
        assert one["base"] == two["base"]
        assert one["attempts"] == one["base"]["attempts"]
        assert one["calls"] == one["base"]["calls"]
        assert one["certificate"] == one["base"]["certificate"]
        if row["stratum"] == "inherited-unresolved" and row["budget"] == 256:
            old_row = next(r for r in old["cases"] if r["budget"] == 256 and "carry-" + r["id"] == row["id"])
            assert one["base"] == old_row["arms"]["row-escape"]
        assert two["attempts"][:len(one["attempts"])] == one["attempts"]
        accepted_pairs = {tuple(s["moves"]): s for s in two["symbolic_escape"]}
        assert len(accepted_pairs) == len(two["symbolic_escape"])
        for arm in (one, two):
            assert arm["calls"] == sum(a["native_calls_total"] for a in arm["attempts"]) <= row["budget"]
            assert (arm["status"] == "found") == (arm["certificate"] is not None)
            for a in arm["attempts"]:
                states, costs = replay(source, a["attempted_native_moves"])
                assert states == a["literal_states"]
                assert costs == (len(a["attempted_native_moves"]), a["observed_peak"], a["observed_work"])
                assert a["native_execution_calls"] == a["native_replay_calls"] == costs[0]
                assert a["native_calls_total"] == 2 * costs[0]
                assert a["requested_moves"][:costs[0]] == a["attempted_native_moves"]
                if a["status"] == "completed":
                    assert a["requested_moves"] == a["attempted_native_moves"]
                    assert costs[0] <= 96 and costs[1] <= 96 and costs[2] <= 8192
                for cert in (a["prefix_replay"], a["certificate"]):
                    if cert is not None:
                        cert_steps += check_certificate(cert, source)
                        cert_occurrences += 1
                attempts += 1
                trace_steps += costs[0]
            if arm["certificate"] is not None:
                cert_steps += check_certificate(arm["certificate"], source)
                cert_occurrences += 1
                assert arm["certificate"]["target"] == [[1], [2]]
                assert any(a["certificate"] == arm["certificate"] for a in arm["attempts"])
        for a in two["attempts"][len(one["attempts"]):]:
            path = a["attempted_native_moves"]
            if set(a["phases"]) == {"two-row-acquisition"}:
                acquisitions += 1
                assert len(path) == 2 and all(m in (2, 3, 4, 5) for m in path)
                states, _ = replay(source, path)
                nonshortening = all(sum(map(len, y)) >= sum(map(len, x)) for x, y in zip(states, states[1:]))
                if tuple(path) in accepted_pairs:
                    accepted += 1
                    assert a["status"] == "completed" and nonshortening
                    desc = accepted_pairs[tuple(path)]["descent"]
                    end, _ = replay(states[-1], desc["path"])
                    symbolic_replay_steps += len(desc["path"])
                    assert end[-1] == desc["target"]
                    flattened, current = [], states[-1]
                    for turn in desc["rounds"]:
                        assert turn["source"] == current
                        sequence, _ = replay(current, turn["moves"])
                        assert sequence[-1] == turn["target"]
                        assert sum(map(len, turn["target"])) == turn["new_length"] < sum(map(len, current))
                        current = turn["target"]
                        flattened.extend(turn["moves"])
                    assert flattened == desc["path"] and current == desc["target"]
                else:
                    assert not nonshortening or a["status"] != "completed"
            else:
                new_completions += 1
                assert tuple(path[:2]) in accepted_pairs
                prefix = path[:2] + accepted_pairs[tuple(path[:2])]["descent"]["path"]
                assert path[:len(prefix)] == prefix
        assert len(accepted_pairs) == sum(tuple(a["attempted_native_moves"]) in accepted_pairs
                                          for a in two["attempts"][len(one["attempts"]):]
                                          if set(a["phases"]) == {"two-row-acquisition"})
    assert attempts == data["independently_traced_attempts"]
    assert trace_steps == data["additional_review_steps"]
    for budget in (64, 256, 512):
        for stratum in ("fresh", "inherited-unresolved"):
            rows = [r for r in data["cases"] if r["budget"] == budget and r["stratum"] == stratum]
            for name in ("one-row", "two-row"):
                solved = [r["id"] for r in rows if r["arms"][name]["status"] == "found"]
                assert data["summary"][str(budget)][stratum][name] == {
                    "solved": solved, "successes": len(solved), "calls": sum(r["arms"][name]["calls"] for r in rows)}
    # Review-kernel hostile: genuine certificate mutation must fail.
    genuine = next(r["arms"]["one-row"]["certificate"] for r in data["cases"] if r["arms"]["one-row"]["certificate"])
    for field in ("work", "peak_total_length", "atomic_length", "states_digest", "target"):
        bad = deepcopy(genuine)
        bad[field] = bad[field] + 1 if type(bad[field]) is int else ("forged" if field == "states_digest" else [[], []])
        try:
            check_certificate(bad)
        except AssertionError:
            pass
        else:
            raise AssertionError("certificate mutation accepted: " + field)
    return {"schema": "Theory288IndependentACReview-v1", "automatic_promotions": 0,
            "source_cases": 26, "case_budget_rows": 78, "fresh_orbits": 16,
            "inherited_unresolved_sources": 10, "excluded_orbits": len(excluded),
            "attempts_independently_replayed": attempts, "review_trace_steps": trace_steps,
            "certificate_occurrences_checked": cert_occurrences, "certificate_replay_steps": cert_steps,
            "two_row_acquisitions": acquisitions, "accepted_nonshortening_prefixes": accepted,
            "new_two_row_completion_executions": new_completions,
            "additional_symbolic_descent_replay_steps": symbolic_replay_steps,
            "certificate_mutations_rejected": 5, "search_rerun": False,
            "native_producer_imports": False, "all_assertions_passed": True,
            "summary": data["summary"],
            "pins": [{"path": p, "sha256": sha256((ROOT / p).read_bytes()).hexdigest()}
                     for p in ("theory288-ac-design.md", "theory288-ac-design.json", "apoly/theory288_ac.py", "theory288-ac.json")]}


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
