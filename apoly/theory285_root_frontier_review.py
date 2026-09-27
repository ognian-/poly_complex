"""Conditioned independent exact audit of root's three Theory285 frontiers."""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]


def reduce_adjacent(word):
    """Deliberately not the author's streaming stack reduction."""
    word = list(word)
    while True:
        for i in range(len(word) - 1):
            if word[i] == -word[i + 1]:
                del word[i:i + 2]
                break
        else:
            return tuple(word)


def invert(word):
    return tuple(-x for x in reversed(word))


def spectral():
    from theory285_spectral import response, decode
    layer, words = [()], [()]
    for _ in range(6):
        layer = [w + (x,) for w in layer for x in (1, -1, 2, -2)
                 if not w or w[-1] != -x]
        words.extend(layer)
    cases = 0
    for w in words:
        for c in (1, 2, 4):
            for phase in (-1, 1):
                expected = defaultdict(int)
                for v, coefficient in [((), 4), ((1,), -1), ((-1,), -1), ((2,), -1), ((-2,), -1)]:
                    expected[reduce_adjacent(v + w)] += coefficient * c * phase
                actual = response(w, c, phase)
                assert actual == dict(expected)
                assert decode(actual, c) == (w, phase)
                assert len(actual) == 5
                if len(w) >= 2:
                    assert actual.get((), 0) == 0
                cases += 1
    rejected = 0
    for w, c, phase in [(None, 1, 1), ([], True, 1), ([], 1, True),
                        ([True], 1, 1), ([1, -1], 1, 1), ([3], 1, 1),
                        ([1] * 33, 1, 1), ([], 5, 1), ([], 1, 0)]:
        try:
            response(w, c, phase)
        except ValueError:
            rejected += 1
        else:
            raise AssertionError("spectral hostile accepted")
    return {"word_cases": cases, "distinct_words": len(words), "guard_rejections": rejected}


def factor(shift, direction=1, exponent=1, identity="f"):
    return {"id": identity, "direction": direction, "exponent": exponent,
            "shift": [shift.numerator, shift.denominator]}


def mellin():
    from theory285_mellin import normalize
    queries = [Q(n, 8) for n in range(-64, 65)]
    cases = checks = occurrences = 0
    for direction, exponent, denominator in product((-1, 1), (-1, 1), (1, 2, 3, 4)):
        for n in range(-8 * denominator, 8 * denominator + 1):
            shift = Q(n, denominator)
            fs = [factor(shift, direction, exponent), factor(Q(0), -direction, -exponent, "opposite")]
            for offset in range(0, len(queries), 64):
                points = queries[offset:offset + 64]
                actual = normalize({"factors": fs, "points": [[p.numerator, p.denominator] for p in points], "coefficient": "Q"})
                for p, row in zip(points, actual["orders"]):
                    expected = 0
                    for f in fs:
                        z = f["direction"] * p + Q(*f["shift"])
                        expected += f["exponent"] if z <= 0 and z.denominator == 1 else 0
                    assert row["signed_pole_order"] == expected
                    assert row["kind"] == ("pole" if expected > 0 else "zero" if expected < 0 else "regular_nonzero")
                    checks += 1
                assert len(actual["occurrences"]) == 2
                assert [r["id"] for r in actual["occurrences"]] == [r["id"] for r in fs]
                assert actual["contour_certified"] is actual["source_record_binding"] is False
                occurrences += len(actual["occurrences"])
            # Separate exact evaluation of recurrence's rational multiplier
            # detects the leading sign, which local divisors cannot detect.
            sample = Q(19, 7)
            integer = shift.numerator // shift.denominator
            fraction = shift - integer
            expected_multiplier = Q(1)
            if integer >= 0:
                for j in range(integer):
                    expected_multiplier *= (direction * sample + fraction + j) ** exponent
            else:
                for j in range(integer, 0):
                    expected_multiplier /= (direction * sample + fraction + j) ** exponent
            got_multiplier = Q(actual["scalar_sign"])
            for term in actual["linear_factors"]:
                got_multiplier *= (sample - Q(*term["root"])) ** term["power"]
            assert got_multiplier == expected_multiplier
            cases += 1
    base = {"factors": [factor(Q(1, 2))], "points": [[0, 1]], "coefficient": "Q"}
    bad = []
    for key, value in [("coefficient", "R"), ("factors", []), ("factors", ()),
                       ("points", ()), ("points", [[0, 1]] * 65), ("extra", 0)]:
        z = deepcopy(base); z[key] = value; bad.append(z)
    for key, value in [("id", ""), ("id", 1), ("id", "x" * 81), ("direction", True),
                       ("direction", 2), ("exponent", True), ("exponent", 0),
                       ("shift", [True, 1]), ("shift", [0, 0]), ("shift", [1, 17]),
                       ("shift", [129, 16]), ("shift", [17, 2]), ("shift", (1, 2)), ("extra", 0)]:
        z = deepcopy(base); z["factors"][0][key] = value; bad.append(z)
    z = deepcopy(base); z["factors"] *= 2; bad.append(z)
    z = deepcopy(base); z["factors"] = [factor(Q(0), identity=str(i)) for i in range(17)]; bad.append(z)
    for point in [[True, 1], [0, -1], [129, 1], [1, 17], (1, 2), [1.0, 2]]:
        z = deepcopy(base); z["points"] = [point]; bad.append(z)
    bad.extend([None, [], True])
    for z in bad:
        try:
            normalize(z)
        except ValueError:
            pass
        else:
            raise AssertionError("Mellin hostile accepted")
    return {"packets": cases, "direct_original_factor_point_checks": checks,
            "exact_rational_multiplier_and_sign_checks": cases,
            "retained_occurrences_in_checked_outputs": occurrences, "guard_rejections": len(bad)}


def literal_trace(source, moves):
    rows = tuple(tuple(w) for w in source)
    states = [rows]
    for move in moves:
        assert type(move) is int and 0 <= move < 14
        if move < 2:
            index, new = move, invert(rows[move])
        elif move < 6:
            index = (move - 2) // 2
            other = rows[1 - index] if move % 2 == 0 else invert(rows[1 - index])
            new = reduce_adjacent(rows[index] + other)
        else:
            index = (move - 6) // 4
            a = (1, -1, 2, -2)[(move - 6) % 4]
            new = reduce_adjacent((a,) + rows[index] + (-a,))
        rows = tuple(new if i == index else w for i, w in enumerate(rows))
        states.append(rows)
    lengths = [sum(map(len, x)) for x in states]
    return json.loads(json.dumps(states)), (len(moves), max(lengths), sum(lengths))


def orbit_key(source):
    answers = []
    for permutation, signs in product(((0, 1), (1, 0)), product((1, -1), repeat=2)):
        images = {permutation[i] + 1: signs[i] * (i + 1) for i in range(2)}
        transformed = []
        for i in range(2):
            word = tuple(images[abs(a)] * (1 if a > 0 else -1) for a in source[permutation[i]])
            transformed.append(word if signs[i] == 1 else invert(word))
        answers.append(tuple(transformed))
    return min(answers)


def ac_review():
    data = json.loads((ROOT / "theory285-ac.json").read_text())
    design = json.loads((ROOT / "theory285-ac-design.json").read_text())
    historical = [f"theory{n}-ac-freeze.json" for n in range(265, 274)] + [
        f"theory{n}-ac-design.json" for n in (274, 279, 280, 281, 282, 283, 284)]
    excluded = set()
    def collect(value):
        if isinstance(value, dict):
            source = value.get("source")
            if isinstance(source, list) and len(source) == 2 and all(isinstance(w, list) for w in source):
                if all(type(a) is int and abs(a) in (1, 2) for w in source for a in w):
                    if all(reduce_adjacent(w) == tuple(w) for w in source):
                        excluded.add(orbit_key(source))
            for child in value.values(): collect(child)
        elif isinstance(value, list):
            for child in value: collect(child)
    for name in historical: collect(json.loads((ROOT / name).read_text()))
    seen, success = set(), {"inherited": set(), "overlap": set()}
    calls, attempts, reviewer_steps, rounds = {"inherited": 0, "overlap": 0}, 0, 0, 0
    for original, row in zip(design["cases"], data["cases"]):
        assert original["id"] == row["id"] and original["source"] == row["source"]
        source = row["source"]
        assert all(reduce_adjacent(w) == tuple(w) for w in source)
        ab = [[sum(1 if x == g else -1 if x == -g else 0 for x in w) for g in (1, 2)] for w in source]
        assert abs(ab[0][0] * ab[1][1] - ab[0][1] * ab[1][0]) == 1
        key = orbit_key(source)
        assert key not in seen and key not in excluded
        seen.add(key)
        for name, arm in row["arms"].items():
            billed = 0
            for attempted in arm["attempts"]:
                moves = attempted["attempted_native_moves"]
                states, vector = literal_trace(source, moves)
                assert states == attempted["literal_states"]
                assert vector == (len(moves), attempted["observed_peak"], attempted["observed_work"])
                assert attempted["native_execution_calls"] == attempted["native_replay_calls"] == len(moves)
                assert attempted["native_calls_total"] == 2 * len(moves)
                replay = attempted["prefix_replay"]
                assert replay["target"] == states[-1]
                assert (replay["atomic_length"], replay["peak_total_length"], replay["work"]) == vector
                digest = sha256(json.dumps(states, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
                assert replay["states_digest"] == digest
                billed += 2 * len(moves); attempts += 1; reviewer_steps += len(moves)
            assert billed == arm["calls"] <= 4096
            calls[name] += billed
            if arm["certificate"]:
                cert = arm["certificate"]
                states, vector = literal_trace(source, cert["moves"])
                assert states[-1] == [[1], [2]] and cert["target"] == states[-1]
                assert vector[0] <= 96 and vector[1] <= 96 and vector[2] <= 8192
                success[name].add(row["id"])
            if arm["descent"]:
                plan = arm["descent"]
                previous = source
                for step in plan["rounds"]:
                    assert step["source"] == previous
                    states, _ = literal_trace(previous, step["moves"])
                    assert states[-1] == step["target"]
                    assert sum(map(len, step["target"])) == step["new_length"] < sum(map(len, previous))
                    previous = step["target"]; rounds += 1
                assert previous == plan["target"]
                assert literal_trace(source, plan["path"])[0][-1] == plan["target"]
                assert len(plan["rounds"]) <= sum(map(len, source)) - 2
    assert len(seen) == len(design["cases"]) == len(data["cases"]) == 16
    summary = {name: {"successes": len(success[name]), "calls": calls[name]} for name in calls}
    assert summary == data["summary"]
    assert success["inherited"] <= success["overlap"]
    assert attempts == data["independent_observed_replays"]
    assert reviewer_steps == data["additional_review_steps"]
    return {"sources": len(seen), "summary": summary, "new_successes": sorted(success["overlap"] - success["inherited"]),
            "observed_attempts": attempts, "additional_independent_observed_steps": reviewer_steps,
            "checked_strict_descent_rounds": rounds, "fresh_under_pinned_eight_element_orbits": True,
            "no_new_native_search_calls": True}


def run():
    return {"schema": "Theory285-root-frontier-review-v1", "automatic_promotions": 0,
            "reviewer": "native author; conditioned, independent of root frontier author",
            "spectral": spectral(), "mellin": mellin(), "ac": ac_review(),
            "pins": {p: sha256((ROOT / p).read_bytes()).hexdigest() for p in [
                "theory285-root-frontier-review-design.json", "apoly/theory285_root_frontier_review.py",
                "theory285-spectral.md", "theory285-mellin.md", "theory285-ac.md", "theory285-ac.json",
                "apoly/theory285_spectral.py", "apoly/theory285_mellin.py", "apoly/theory285_ac.py"]},
            "passed": True}


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
