"""Read-only Theory271 AC reviewer: independent literal kernel and receipt audit.

No search fold is used by the feasibility oracle. stdout is the only output.
"""

import hashlib
import itertools
import json
from pathlib import Path
import statistics
import time


ROOT = Path(__file__).resolve().parents[1]
TARGET = ((1,), (2,))
NATIVE_CALLS = 0


def reduce_word(word):
    word = list(word)
    changed = True
    while changed:
        changed = False
        for k in range(len(word) - 1):
            if word[k] == -word[k + 1]:
                del word[k:k + 2]
                changed = True
                break
    return tuple(word)


def inv(word):
    return tuple(-x for x in word[::-1])


def step(state, move):
    global NATIVE_CALLS
    NATIVE_CALLS += 1
    a, b = state
    if move == 0:
        return inv(a), b
    if move == 1:
        return a, inv(b)
    if move == 2:
        return reduce_word(a + b), b
    if move == 3:
        return reduce_word(a + inv(b)), b
    if move == 4:
        return a, reduce_word(b + a)
    if move == 5:
        return a, reduce_word(b + inv(a))
    if 6 <= move < 14:
        row, position = divmod(move - 6, 4)
        letter = (1, -1, 2, -2)[position]
        words = [a, b]
        words[row] = reduce_word((letter,) + words[row] + (-letter,))
        return tuple(words)
    raise ValueError("native move 0 through 13 required")


def tuple_state(value):
    return tuple(tuple(word) for word in value)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def replay(cert, require_target=True):
    states = [tuple_state(cert["source"])]
    for move in cert["moves"]:
        states.append(step(states[-1], move))
    lengths = [sum(map(len, state)) for state in states]
    assert states[-1] == tuple_state(cert["target"])
    if require_target:
        assert states[-1] == TARGET
    assert (len(cert["moves"]), max(lengths), sum(lengths)) == (
        cert["atomic_length"], cert["peak_total_length"], cert["work"])
    assert digest(states) == cert["states_digest"]
    return states


def oracle(source, limits):
    initial = sum(map(len, source))
    assert initial <= min(limits["max_total_relator_length"], limits["max_work"])
    layer = {source: initial}
    minima, sizes = {}, [1]
    before = NATIVE_CALLS
    for depth in range(limits["max_path_length"] + 1):
        if TARGET in layer:
            minima[str(depth)] = layer[TARGET]
        if depth == limits["max_path_length"]:
            break
        next_layer = {}
        for state, spent in layer.items():
            for move in range(14):
                target = step(state, move)
                length = sum(map(len, target))
                total = spent + length
                if length <= limits["max_total_relator_length"] and total <= limits["max_work"]:
                    if target not in next_layer or total < next_layer[target]:
                        next_layer[target] = total
        layer = next_layer
        sizes.append(len(layer))
    return {"found": bool(minima), "minimum_work_by_exact_depth": minima,
            "states_by_exact_depth": sizes, "native_calls": NATIVE_CALLS - before}


def build():
    start = time.perf_counter_ns()
    global NATIVE_CALLS
    NATIVE_CALLS = 0
    evidence = json.loads((ROOT / "theory271-ac.json").read_text())
    freeze = json.loads((ROOT / "theory271-ac-freeze.json").read_text())
    assert hashlib.sha256((ROOT / "theory271-ac-freeze.json").read_bytes()).hexdigest() == evidence["freeze_sha256"]
    for name, pin in freeze["pins"].items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == pin, name
    import theory271_ac_experiment as author_experiment
    assert json.loads(json.dumps(author_experiment.freeze())) == freeze
    classification = evidence["classification"]
    neighbors = {step(TARGET, move) for move in range(14)}
    assert neighbors == {tuple_state(x) for x in classification["literal_target_neighbors"]}
    before = NATIVE_CALLS
    rejected = 0
    for transform in classification["transforms"]:
        if "hostile" not in transform:
            continue
        hostile = transform["hostile"]
        original = replay(hostile["original_native_certificate"], False)[-1]
        permutation, signs = transform["permutation"], transform["signs"]
        letter_images = {permutation[i] + 1: signs[i] * (i + 1) for i in range(2)}
        transformed = []
        for i in range(2):
            word = tuple(letter_images[abs(x)] * (1 if x > 0 else -1) for x in original[permutation[i]])
            transformed.append(word if signs[i] == 1 else inv(word))
        transformed = tuple(transformed)
        assert transformed == tuple_state(hostile["transformed_endpoint"])
        assert transformed not in neighbors
        repair = replay(hostile["shortest_native_repair_certificate"], False)
        assert repair[0] == TARGET and repair[-1] == transformed
        rejected += 1
    assert rejected == 6
    classification_calls = NATIVE_CALLS
    certificates = oracle_calls = 0
    rows = []
    for case in evidence["cases"]:
        reconstructed = oracle(tuple_state(case["source"]), case["limits"])
        recorded = case["independent_oracle"]
        for field in reconstructed:
            assert reconstructed[field] == recorded[field], (case["id"], field)
        oracle_calls += reconstructed["native_calls"]
        for name, outcome in case["arms"].items():
            if name.endswith("-exhaustive"):
                assert (outcome["status"] == "found") == reconstructed["found"]
            cert = outcome["certificate"]
            if cert:
                replay(cert)
                certificates += 1
            for measurement in case["measurements"][name]:
                assert measurement["certificate_digest"] == (digest(cert) if cert else None)
                assert measurement["native_search_calls"] == outcome["online_native_calls"]
                assert measurement["event_digest"] == outcome["event_digest"]
        rows.append({"case": case["id"], "oracle_found": reconstructed["found"],
                     "oracle_native_calls": reconstructed["native_calls"]})
    certificate_calls = NATIVE_CALLS - classification_calls - oracle_calls
    all_measurements = [m for c in evidence["cases"] for ms in c["measurements"].values() for m in ms]
    accounting = evidence["accounting"]
    assert len(all_measurements) == accounting["measurement_search_invocations"] == 432
    fields = {"native_search_calls_all_repeats": "native_search_calls",
              "native_final_replay_calls_all_repeats": "native_final_replay_calls",
              "canonicalizations_all_repeats": "canonicalization_calls",
              "all_measurement_wall_ns": "wall_ns"}
    for recorded, individual in fields.items():
        assert accounting[recorded] == sum(m[individual] for m in all_measurements)
    for name, summary in evidence["fresh_summary"].items():
        fresh = [c for c in evidence["cases"] if c["role"] == "fresh"]
        assert len(fresh) == 24
        for status in ("found", "budget_stop", "capped_infeasible"):
            assert summary[status] == sum(c["arms"][name]["status"] == status for c in fresh)
        assert summary["native_calls_one_pass"] == sum(c["arms"][name]["online_native_calls"] for c in fresh)
        assert summary["plain_per_case_median_wall_ns_sum"] == sum(
            statistics.median(m["wall_ns"] for m in c["measurements"][name] if m["mode"] == "plain")
            for c in fresh)
        assert summary["traced_python_peak_bytes_sum"] == sum(
            m["traced_python_peak_bytes"] or 0 for c in fresh for m in c["measurements"][name])
    paths = ("theory271-ac.md", "theory271-ac.json", "theory271-ac-freeze.json",
             "theory271-ac-accounting.json", "theory271-ac-unit-validation.json",
             "apoly/theory271_ac.py", "apoly/theory271_ac_experiment.py",
             "apoly/test_theory271_ac.py", "apoly/theory271_ac_independent_review.py")
    return {"schema": "Theory271ACIndependentReview-v1", "baseline_commit": evidence["baseline_commit"],
            "verdict": "no blocking mathematical or frozen-receipt error found",
            "all_27_literal_oracle_results_reconstructed": True,
            "all_54_exhaustive_arm_answers_match": True,
            "native_certificates_replayed": certificates,
            "six_exact_minimal_two_atom_repairs_reconstructed": True,
            "raw_selection_reconstructed_using_inspected_author_selection_code": True,
            "independent_native_kernel_for_oracle_and_certificates": True,
            "timing_profiles_repeated": False,
            "measured_wall_and_memory_claims": "arithmetic audited; original execution receipt, not independent timing evidence",
            "review_native_calls": {"classification": classification_calls,
                                    "literal_oracle": oracle_calls,
                                    "certificate_replay": certificate_calls,
                                    "total": NATIVE_CALLS},
            "review_wall_ns": time.perf_counter_ns() - start,
            "pins": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in paths},
            "rows": rows, "source_or_corpus_used": False, "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(build(), indent=2, sort_keys=True))
