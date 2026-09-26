"""Fresh literal AC audit; imports no author/native/search implementation."""
from __future__ import annotations
import hashlib
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGET = ((1,), (2,))
CALLS = 0

def normalize(word):
    value = list(word)
    while True:
        for i in range(len(value)-1):
            if value[i] == -value[i+1]:
                del value[i:i+2]
                break
        else:
            return tuple(value)

def inv(word):
    return tuple(-a for a in word[::-1])

def act(source, move):
    global CALLS
    CALLS += 1
    rows = list(source)
    if move < 2:
        rows[move] = inv(rows[move])
    elif move < 6:
        row = (move-2)//2
        other = rows[1-row] if move % 2 == 0 else inv(rows[1-row])
        rows[row] = normalize(rows[row]+other)
    else:
        row, offset = divmod(move-6, 4)
        a = (1, -1, 2, -2)[offset]
        rows[row] = normalize((a,)+rows[row]+(-a,))
    return tuple(rows)

def inverse_move(move):
    return move if move < 2 else ((move ^ 1) if move >= 6 else 2+((move-2)^1))

def subst(word, images):
    return normalize(a for letter in word for a in
                     (images[letter-1] if letter > 0 else inv(images[-letter-1])))

def trace(source, moves):
    state = tuple(tuple(w) for w in source)
    states = [state]
    for move in moves:
        assert type(move) is int and 0 <= move < 14
        state = act(state, move); states.append(state)
    lengths = [sum(map(len, s)) for s in states]
    return {"target": state, "atomic_length": len(moves),
            "peak_total_length": max(lengths), "work": sum(lengths),
            "states": states, "states_digest": digest(states)}

def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()

def file_digest(name):
    return hashlib.sha256((ROOT/name).read_bytes()).hexdigest()

def transport_checks():
    count = 0
    paths = [p for n in range(4) for p in itertools.product(range(2, 6), repeat=n)
             if all(b != inverse_move(a) for a,b in zip(p,p[1:]))]
    samples = (TARGET, ((1,2,-1),(-2,1,2)), ((-2,1,-2),(1,1,2)))
    for path in paths:
        beta = trace(TARGET, path)["target"]
        # Derive inverse homomorphism by composing inverse elementary substitutions.
        gamma = TARGET
        for move in path:
            elementary = trace(TARGET, (inverse_move(move),))["target"]
            gamma = tuple(subst(w, elementary) for w in gamma)
        assert tuple(subst(w, gamma) for w in beta) == TARGET
        assert tuple(subst(w, beta) for w in gamma) == TARGET
        assert trace(beta, tuple(inverse_move(m) for m in reversed(path)))["target"] == TARGET
        for source in samples:
            start = tuple(subst(w, beta) for w in source)
            for move in range(14):
                if move < 6:
                    lifted = (move,)
                else:
                    row, offset = divmod(move-6, 4)
                    letter = (1,-1,2,-2)[offset]
                    image = subst((letter,), beta)
                    lifted = tuple(6+4*row+(1,-1,2,-2).index(a) for a in reversed(image))
                expected = tuple(subst(w, beta) for w in act(source, move))
                assert trace(start, lifted)["target"] == expected
                count += 1
    return {"witnesses": len(paths), "transport_cases": count}

def scan_certificates(obj, counters):
    if isinstance(obj, dict):
        if {"source", "moves", "states_digest", "atomic_length", "peak_total_length", "work"} <= obj.keys():
            fresh = trace(obj["source"], obj["moves"])
            for key in ("atomic_length", "peak_total_length", "work", "states_digest"):
                assert fresh[key] == obj[key], key
            assert fresh["target"] == tuple(tuple(w) for w in obj["target"]) == TARGET
            counters["certificate_occurrences"] += 1
            counters["unique_certificates"].add(digest(obj))
        if "literal_states" in obj and "attempted_native_moves" in obj:
            states = obj["literal_states"]
            fresh = trace(states[0], obj["attempted_native_moves"])
            assert fresh["states"] == [tuple(tuple(w) for w in s) for s in states]
            counters["prefix_occurrences"] += 1
        for value in obj.values(): scan_certificates(value, counters)
    elif isinstance(obj, list):
        for value in obj: scan_certificates(value, counters)

def main():
    design = json.loads((ROOT/"theory280-ac-design.json").read_text())
    evidence = json.loads((ROOT/"theory280-ac.json").read_text())
    supplement = json.loads((ROOT/"theory280-ac-supplement.json").read_text())
    for name, expected in design["pins"].items():
        assert file_digest(name) == expected, name
    assert evidence["design_sha256"] == file_digest("theory280-ac-design.json")
    transports = transport_checks()
    counters = {"certificate_occurrences": 0, "prefix_occurrences": 0, "unique_certificates": set()}
    scan_certificates(evidence, counters); scan_certificates(supplement, counters)
    counters["unique_certificates"] = len(counters["unique_certificates"])
    totals = {}
    for arm, claimed in evidence["totals"].items():
        rows = [case["arms"][arm] for case in evidence["cases"]]
        computed = {"found": sum(row["certificate"] is not None for row in rows),
            "author_native_calls": sum(row["native_calls_total"] for row in rows),
            "independent_native_calls": sum(case["audits"][arm]["native_calls"] for case in evidence["cases"]),
            "atoms": sum(row["certificate"]["atomic_length"] for row in rows if row["certificate"]),
            "work": sum(row["certificate"]["work"] for row in rows if row["certificate"])}
        assert computed == claimed
        assert all(row["native_calls_total"] <= 4096 for row in rows)
        totals[arm] = computed
    rescued = []
    for case in evidence["cases"]:
        plain, hybrid = (case["arms"][a] for a in ("C2-single", "cost-aware"))
        if plain["certificate"]:
            assert plain["certificate"] == hybrid["certificate"]
            assert hybrid["policy_decision"] == "incumbent-atoms-no-worse-skip-constructor"
        elif hybrid["certificate"]:
            assert plain["native_calls_total"] == 4000
            rescued.append(case["id"])
        if case["stratum"] == "hostile-nontrivial":
            assert all(row["certificate"] is None for row in case["arms"].values())
    for row in supplement["family"]:
        m = row["m"]; cert = row["result"]["certificate"]
        assert [cert[k] for k in ("atomic_length", "peak_total_length", "work")] == [3*m+8,4*m+4,5*m*m+16*m+30]
    author_calls = evidence["tests"]["author_native_calls"] + sum(r["author_native_calls"] for r in totals.values()) + supplement["author_native_calls"]
    inherited_audit_calls = evidence["tests"]["independent_native_calls"] + sum(r["independent_native_calls"] for r in totals.values()) + supplement["independent_native_calls"]
    assert (author_calls, inherited_audit_calls) == (44027,10443)
    result = {"schema": "Theory280ACIndependentReview-v1", "verdict": "accept scoped claims",
        "automatic_promotions": 0, "fresh_literal_operations": CALLS,
        "author_imports": 0, "historical_search_replays": 0,
        "transports": transports, "receipt_reconstruction": counters,
        "totals": totals, "bounded_rescues": rescued,
        "author_calls": author_calls, "inherited_audit_calls": inherited_audit_calls,
        "pins": {p: file_digest(p) for p in ("theory280-ac.md", "theory280-ac-proof.md", "theory280-ac-design.json", "theory280-ac.json", "theory280-ac-supplement.json", "apoly/theory280_ac.py", "apoly/theory280_ac_review.py")},
        "scope": "fresh finite literal replay plus separately written proof review; no generic success claim"}
    with (ROOT/"theory280-ac-review.json").open("x") as stream:
        json.dump(result, stream, indent=2, sort_keys=True); stream.write("\n")
    print(json.dumps({k:result[k] for k in ("verdict","fresh_literal_operations","receipt_reconstruction","bounded_rescues")}, indent=2))

if __name__ == "__main__": main()
