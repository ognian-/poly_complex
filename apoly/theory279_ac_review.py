"""Fresh bounded skeptical review, with no inherited native kernel imports.

The reviewer first reconstructed the written all-word argument. This executable
independently replays saved certificates and a deterministic new stress panel;
it does not rerun the old searches or confer mathematical promotion authority.
Run with PYTHONDONTWRITEBYTECODE=1. Output is JSON on stdout, never an overwrite.
"""
from collections import Counter
import hashlib
import json
from pathlib import Path
import random
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
TARGET = ((1,), (2,))
CODE = {1: "x", -1: "X", 2: "y", -2: "Y"}
DECODE = {v: k for k, v in CODE.items()}


def reduced(word):
    text = "".join(CODE[a] for a in word)
    while True:
        following = text
        for pair in ("xX", "Xx", "yY", "Yy"):
            following = following.replace(pair, "")
        if following == text:
            return tuple(DECODE[a] for a in text)
        text = following


def inv(word):
    return tuple(-a for a in word[::-1])


def pw(b, k):
    return (b if k >= 0 else -b,) * abs(k)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def step(state, move):
    assert type(move) is int and 0 <= move < 14
    r, s = state
    if move == 0:
        return inv(r), s
    if move == 1:
        return r, inv(s)
    if move < 6:
        if move < 4:
            return reduced(r + (s if move == 2 else inv(s))), s
        return r, reduced(s + (r if move == 4 else inv(r)))
    letter = (1, -1, 2, -2)[(move - 6) % 4]
    if move < 10:
        return reduced((letter,) + r + (-letter,)), s
    return r, reduced((letter,) + s + (-letter,))


def trace(source, moves):
    states = [source]
    for move in moves:
        states.append(step(states[-1], move))
    lengths = [sum(map(len, state)) for state in states]
    return {"states": states, "target": states[-1], "atomic_length": len(moves),
            "peak_total_length": max(lengths), "work": sum(lengths),
            "states_digest": digest(states)}


def exp(word, a):
    return word.count(a) - word.count(-a)


def recognize(source):
    det = exp(source[0], 1) * exp(source[1], 2) - exp(source[0], 2) * exp(source[1], 1)
    if abs(det) != 1:
        return None
    for row, word in enumerate(source):
        left, right = 0, len(word)
        while right - left > 1 and word[left] + word[right - 1] == 0:
            left, right = left + 1, right - 1
        core = word[left:right]
        for a in (1, 2):
            occurrences = [i for i, x in enumerate(core) if abs(x) == a]
            if len(occurrences) != 1:
                continue
            offset = occurrences[0]
            b, eps = 3 - a, core[offset] // a
            p, q = exp(core[:offset], b), exp(core[offset + 1:], b)
            assert p * q >= 0 and len(core) == abs(p + q) + 1
            w, d = source[1 - row], p + q
            positions = [i for i, x in enumerate(w) if abs(x) == a]
            E = exp(w, b) - eps * d * exp(w, a)
            assert abs(E) == 1
            return {"row": row, "a": a, "b": b, "eps": eps, "d": d,
                    "q": q, "c": word[:left], "E": E, "w": w,
                    "K": len(w) - positions[0] if positions else 0,
                    "m": len(positions), "op": w.count(-eps * a),
                    "v": int(eps < 0) + int(E < 0), "swap": int(a != row + 1)}
    return None


def formulas(source, data):
    d, b, eps, w = (data[k] for k in ("d", "b", "eps", "w"))
    D, c, N = abs(d), len(data["c"]), sum(map(len, source))
    A = c + abs(data["q"]) + data["K"] + data["v"] + 5 * data["swap"]
    if D:
        A += data["m"] * D + 2 * data["op"] + D + 1
    sharper_B = max(N, D + 1 + len(w) + data["m"] * max(D - 1, 0), 4 * data["swap"])
    work = sum(N - 2 * i for i in range(c + 1)) + abs(data["q"]) * (D + 1 + len(w))
    carry, hidden = 0, 0
    for i in range(len(w) - 1, len(w) - data["K"] - 1, -1):
        letter, u = w[i], w[:i]
        hidden += len(reduced(pw(b, carry) + w[:i + 1])) < abs(carry) + i + 1
        if abs(letter) == b:
            carry += letter // b
            work += D + 1 + len(reduced(pw(b, carry) + u))
        elif D == 0:
            work += 1 + len(reduced(pw(b, carry) + u))
        else:
            r = -(letter // data["a"]) * eps * d
            delta = r // abs(r)
            opposite = letter != eps * data["a"]
            if opposite:
                work += D + 1 + len(reduced(pw(b, carry) + u + (letter,)))
            for j in range(D + 1):
                work += D + 1 + len(reduced(pw(b, carry + j * delta) + u + pw(b, r - j * delta)))
            carry += r
            if opposite:
                work += D + 1 + len(reduced(pw(b, carry) + u))
    if D:
        work += sum(range(2, D + 3))
    work += 2 * data["v"] + 14 * data["swap"]
    return A, sharper_B, work, hidden


def check(source, outcome):
    certificate = outcome["certificate"]
    assert certificate and certificate["spec"] == "ac-r2-v1"
    reconstructed = trace(source, certificate["moves"])
    assert reconstructed["target"] == TARGET
    assert json.loads(json.dumps(source)) == json.loads(json.dumps(certificate["source"]))
    for key in ("atomic_length", "peak_total_length", "work", "states_digest"):
        assert reconstructed[key] == certificate[key], key
    if "literal_states" in outcome:
        assert digest(reconstructed["states"]) == digest(outcome["literal_states"])
    if outcome.get("arm") == "cyclic-stream":
        data = recognize(source)
        A, B, W, hidden = formulas(source, data)
        assert (A, W) == (reconstructed["atomic_length"], reconstructed["work"])
        assert reconstructed["peak_total_length"] <= B
        submitted = outcome["recognition"]
        for ours, theirs in (("row", "helper_row"), ("a", "generator"), ("d", "d"), ("E", "E"), ("K", "scanned_letters")):
            assert data[ours] == submitted[theirs]
        for identity in outcome["streaming_identities"]:
            i = identity["processed_original_offset"]
            assert tuple(identity["prefix"]) == source[1 - data["row"]][:i]
            assert reduced(pw(data["b"], identity["carry"]) + tuple(identity["prefix"])) == tuple(identity["literal_active"])
        reconstructed["hidden_cancellation_stages"] = hidden
    return reconstructed


def fresh_sources(count=256):
    """Arithmetic-only fixed-seed panel, all selected before any compilation."""
    rng, selected = random.Random(279041), set()
    def word(length):
        result = ()
        while len(result) < length:
            a = rng.choice((1, -1, 2, -2))
            if not result or result[-1] != -a:
                result += (a,)
        return result
    while len(selected) < count:
        a, eps, d = rng.choice((1, 2)), rng.choice((-1, 1)), rng.randint(-4, 4)
        q = rng.randint(0, abs(d)) * (1 if d >= 0 else -1)
        conjugator = word(rng.randint(0, 4))
        helper = reduced(conjugator + pw(3-a, d-q) + (eps*a,) + pw(3-a, q) + inv(conjugator))
        active = word(rng.randint(0, 16))
        source = (helper, active) if rng.randrange(2) else (active, helper)
        if recognize(source) is not None:
            selected.add(source)
    return sorted(selected)


def review():
    frozen = json.loads((ROOT / "theory279-ac-design.json").read_text())
    panel = json.loads((ROOT / "theory279-ac.json").read_text())
    supplement = json.loads((ROOT / "theory279-ac-supplement.json").read_text())
    for name, expected in frozen["pins"].items():
        assert sha(name) == expected, name
    assert panel["status"] == "completed" and panel["design_sha256"] == sha("theory279-ac-design.json")
    assert sha("theory279-ac.json") == sha("theory279-ac-attempt-001.json")
    assert len(panel["cases"]) == len(frozen["cases"]) == 12
    totals, saved_calls, summaries = {}, 0, []
    for case, design in zip(panel["cases"], frozen["cases"]):
        assert all(case[key] == design[key] for key in design)
        source = tuple(map(tuple, case["source"]))
        costs = {}
        for arm, outcome in case["arms"].items():
            rebuilt = check(source, outcome)
            saved_calls += rebuilt["atomic_length"]
            costs[arm] = {key: rebuilt[key] for key in ("atomic_length", "peak_total_length", "work")}
            assert outcome["native_calls_total"] == outcome["instrumented_author_native_calls"] <= 4096
            aggregate = totals.setdefault(arm, Counter())
            aggregate.update(found=1, author_native_calls=outcome["native_calls_total"],
                             atoms=rebuilt["atomic_length"], work=rebuilt["work"])
        summaries.append({"id": case["id"], "costs": costs})
    for row in supplement["family"]:
        m, source = row["m"], tuple(map(tuple, row["source"]))
        assert source == ((1,), reduced((1, 2, -1, -2) * m + (2,)))
        for arm, outcome in row["arms"].items():
            rebuilt = check(source, outcome)
            saved_calls += rebuilt["atomic_length"]
            if arm == "cyclic-stream":
                assert (rebuilt["atomic_length"], rebuilt["peak_total_length"], rebuilt["work"]) == (4*m-1, 4*m, 8*m*m+4*m)
            else:
                assert rebuilt["atomic_length"] == 8*m*m-2*m
    swap = trace(((2,), (1,)), (2, 5, 2, 9, 1))
    assert swap["target"] == TARGET
    assert [sum(map(len, x)) for x in swap["states"]] == [2, 3, 3, 4, 2, 2]
    # Import the author only after independent saved replay and fresh selection.
    sources = fresh_sources()
    import theory279_ac as author
    import theory264_ac_receiver as receiver
    cases, coverage, fresh_calls = [], Counter(), 0
    with patch.object(receiver, "apply", wraps=receiver.apply) as metered:
        for source in sources:
            result = author.compile_source(source, limits=receiver.Limits(1024, 1024, 1000000))
            rebuilt = check(source, result)
            fresh_calls += rebuilt["atomic_length"]
            data = recognize(source)
            coverage.update({"d_negative": data["d"] < 0, "d_zero": data["d"] == 0,
                             "d_positive": data["d"] > 0, "helper_negative": data["eps"] < 0,
                             "helper_row_one": data["row"] == 1, "paid_exposure": bool(data["c"]),
                             "paid_normalization": data["q"] != 0, "paid_swap": data["swap"] == 1,
                             "opposite_sign_occurrences": data["op"] > 0,
                             "hidden_cancellation": rebuilt["hidden_cancellation_stages"] > 0,
                             "zero_scan": data["K"] == 0})
            cases.append({"source": source, "certificate": result["certificate"],
                          "hidden_cancellation_stages": rebuilt["hidden_cancellation_stages"]})
        author_calls = metered.call_count
    assert author_calls == 2 * fresh_calls
    assert all(coverage.values())
    return {"schema": "Theory279ACSkepticalReview-v1", "automatic_promotions": 0,
            "authority": "independent written reconstruction and bounded fresh-kernel native replay; root admission only",
            "all_checks_pass": True, "proof_defects_found": [],
            "frozen_dependency_pins_checked": len(frozen["pins"]),
            "prospective_timing_boundary": "Static review checks freeze consistency, not independent wall-clock attestation.",
            "old_searches_rerun": False, "saved_certificates_replayed": 64,
            "saved_independent_native_calls": saved_calls, "swap_independent_native_calls": 5,
            "panel_totals": totals, "panel_cases": summaries,
            "fresh_domain": {"seed": 279041, "selected_before_native_calls": True,
                             "cases": len(sources), "input_active_length_cap": 16,
                             "input_abs_core_power_cap": 4, "input_conjugator_length_cap": 4,
                             "selection": "random generated inputs filtered by exact recognizer, no solver outcome filtering",
                             "source_digest": digest(sources), "coverage": coverage},
            "fresh_author_native_calls": author_calls,
            "fresh_independent_native_calls": fresh_calls, "fresh_cases": cases,
            "total_new_native_calls": saved_calls + 5 + author_calls + fresh_calls,
            "pins": {name: sha(name) for name in ("theory279-ac-proof.md", "theory279-ac-design.json",
                       "theory279-ac.json", "theory279-ac-supplement.json", "apoly/theory279_ac_review.py")}}


if __name__ == "__main__":
    print(json.dumps(review(), indent=2, sort_keys=True))
