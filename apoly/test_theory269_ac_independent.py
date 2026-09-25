"""Independent native kernel, literal path-tree oracle, and frozen AC review.

The review kernel imports no author's AC receiver/search/graph code. Only
the last test calls the reviewed engine for bounded comparison.
"""
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
TARGET = ((1,), (2,))


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def reduce_word(word):
    result = []
    for x in word:
        if result and x == -result[-1]:
            result.pop()
        else:
            result.append(x)
    return tuple(result)


def step(state, atom):
    """Literal ordinary rank-two move IDs, implemented independently."""
    inv = lambda word: tuple(-x for x in word[::-1])
    out = list(state)
    if atom < 2:
        out[atom] = inv(out[atom])
    elif atom < 6:
        row, minus = divmod(atom-2, 2)
        right = inv(out[1-row]) if minus else out[1-row]
        out[row] = reduce_word(out[row] + right)
    else:
        row, letter_index = divmod(atom-6, 4)
        letter = (1, -1, 2, -2)[letter_index]
        out[row] = reduce_word((letter,) + out[row] + (-letter,))
    return tuple(out)


def states(cap):
    words = [()]
    frontier = [()]
    for _ in range(cap):
        frontier = [word+(x,) for word in frontier for x in (1, -1, 2, -2)
                    if not word or x != -word[-1]]
        words.extend(frontier)
    return tuple((r, s) for r in words for s in words if len(r)+len(s) <= cap)


def trace(source, path):
    result = [source]
    for move in path:
        result.append(step(result[-1], move))
    return result


def full_path_tree(source, limits, target=TARGET):
    """No state merging, dominance, heat, orbit, or cross-depth memoization."""
    A, B, W = (limits[k] for k in ("max_path_length", "max_total_relator_length", "max_work"))
    visits = calls = 0
    minima = {}
    def visit(state, path, work):
        nonlocal visits, calls
        visits += 1
        if state == target:
            minima[len(path)] = min(minima.get(len(path), work), work)
        if len(path) == A:
            return
        for atom in range(14):
            calls += 1
            nxt = step(state, atom)
            size = sum(map(len, nxt))
            if size <= B and work+size <= W:
                visit(nxt, path+(atom,), work+size)
    visit(source, (), sum(map(len, source)))
    return {"found": bool(minima), "minimum_work_by_exact_depth": minima,
            "native_calls": calls, "path_prefixes_visited": visits,
            "pruning": "only literal path/peak/work caps; no deduplication"}


def independent_guide():
    vertices = states(3)
    index = {s: i for i, s in enumerate(vertices)}
    adjacency = [set() for _ in vertices]
    for i, source in enumerate(vertices):
        for atom in range(14):
            nxt = step(source, atom)
            if nxt in index and nxt != source:
                adjacency[i].add(index[nxt])
    assert all(i in adjacency[j] for i, row in enumerate(adjacency) for j in row)
    reps = sorted({min(s, s[::-1]) for s in vertices})
    heat = [int(min(s, s[::-1]) == min(TARGET, TARGET[::-1])) for s in vertices]
    maximum = max(map(len, adjacency))
    denominator = 2*maximum
    for _ in range(8):
        heat = [(denominator-len(adjacency[i]))*heat[i] + sum(heat[j] for j in row)
                for i, row in enumerate(adjacency)]
    assert all(heat[index[s]] == heat[index[s[::-1]]] for s in vertices)
    return {"vertices": len(vertices), "edges": sum(map(len, adjacency))//2,
            "orbits": len(reps), "fixed_points": sum(s == s[::-1] for s in vertices),
            "maximum_degree": maximum, "native_calls": 14*len(vertices),
            "guide_digest": digest([(s, heat[index[s]]) for s in reps])}


def instrumented_author_replay():
    """Separate replay audit; not part of the independent kernel or oracle."""
    import theory264_ac_receiver as ac
    import theory269_ac_experiment as experiment
    sys.path.insert(0, str(ROOT.parent/"Andrews-Curtis/competition/tools"))
    from verifier import core
    counts = {"local_native": 0, "sibling_native": 0}
    original_local, original_sibling = ac.apply, core.apply_move
    def local(*args, **kwargs):
        counts["local_native"] += 1
        return original_local(*args, **kwargs)
    def sibling(*args, **kwargs):
        counts["sibling_native"] += 1
        return original_sibling(*args, **kwargs)
    try:
        ac.apply, core.apply_move = local, sibling
        actual = experiment.build()
    finally:
        ac.apply, core.apply_move = original_local, original_sibling
        sys.path.pop(0)
    stored = json.loads((ROOT/"theory269-ac.json").read_text())
    assert json.loads(json.dumps(actual)) == stored
    assert counts == {"local_native": 38791, "sibling_native": 97}
    return {"entire_stored_experiment_reproduced": True, "instrumented_calls": counts,
            "replay_is_additional_validation_cost_not_online_search": True}


def build_review(include_author_replay=False):
    frozen = json.loads((ROOT/"theory269-ac-freeze.json").read_text())
    stored = json.loads((ROOT/"theory269-ac.json").read_text())
    for path, expected in {**frozen["pins"], **frozen["read_only_sibling_pins"]}.items():
        file = Path(path) if path.startswith("/") else ROOT/path
        assert sha256(file.read_bytes()).hexdigest() == expected, path
    exponent = lambda w, g: sum((1 if x > 0 else -1) for x in w if abs(x) == g)
    excluded = {((-1,), (1, 2))}
    def source_fields(value):
        if isinstance(value, list):
            for child in value:
                source_fields(child)
        elif isinstance(value, dict):
            for key, child in value.items():
                if key == "source" and isinstance(child, list) and len(child) == 2:
                    if all(isinstance(w, list) for w in child):
                        excluded.add(tuple(tuple(w) for w in child))
                source_fields(child)
    for name in ("theory266-ac-freeze.json", "theory267-ac-freeze.json", "theory268-ac-freeze.json"):
        source_fields(json.loads((ROOT/name).read_text()))
    assert excluded == {tuple(tuple(w) for w in s) for s in frozen["excluded_literal_sources"]}
    reservoir = []
    before = 0
    for source in states(4):
        r, s = source
        det = exponent(r, 1)*exponent(s, 2)-exponent(r, 2)*exponent(s, 1)
        if len(r)+len(s) != 4 or abs(det) != 1:
            continue
        before += 1
        if source not in excluded:
            key = sha256((frozen["salt"]+json.dumps(source, separators=(",", ":"))).encode()).hexdigest()
            reservoir.append((key, source))
    reservoir.sort()
    assert before == frozen["unimodular_reservoir_before_exclusion"] == 128
    assert len(reservoir) == frozen["reservoir_size"] == 128
    for expected, actual in zip(frozen["cases"], reservoir[:16]):
        assert expected["selection_hash"] == actual[0]
        assert expected["source"] == [list(w) for w in actual[1]]
    guide = independent_guide()
    assert guide["guide_digest"] == stored["model"]["guide_values_digest"]
    certificates = atoms = 0
    oracle_rows = []
    for case in stored["cases"]:
        source = tuple(tuple(w) for w in case["source"])
        result = full_path_tree(source, case["limits"])
        oracle_rows.append({"id": case["id"], **result})
        expected = case["arms"]["literal-layer-oracle"]
        assert result["found"] == (expected["status"] == "found")
        assert result["minimum_work_by_exact_depth"] == {
            row["atoms"]: row["work"] for row in expected["target_labels"]}
        for arm in case["arms"].values():
            cert = arm["certificate"]
            if cert is None:
                continue
            native_trace = trace(source, cert["moves"])
            sizes = [sum(map(len, s)) for s in native_trace]
            assert [list(w) for w in native_trace[-1]] == cert["target"]
            assert max(sizes) == cert["peak_total_length"]
            assert sum(sizes) == cert["work"]
            assert len(cert["moves"]) == cert["atomic_length"]
            assert digest(native_trace) == cert["states_digest"]
            assert [[list(w) for w in s] for s in native_trace] == arm["independent_audit"]["state_trace"]
            certificates += 1
            atoms += len(cert["moves"])
    pins = {p: sha256((ROOT/p).read_bytes()).hexdigest() for p in (
        "theory269-ac.md", "theory269-ac.json", "theory269-ac-freeze.json",
        "apoly/theory269_ac.py", "apoly/theory269_ac_experiment.py",
        "apoly/test_theory269_ac.py", "apoly/test_theory269_ac_independent.py",
        "theory268-ac-independent-review.md")}
    result = {"schema": "Theory269ACIndependentReview-v1", "baseline_commit": frozen["baseline_commit"],
            "automatic_promotions": 0, "reviewed_pins": pins,
            "verdict": "fixed-cap continuation dominance and finite capped completeness survive independent review",
            "source_selector": {"raw_reservoir": before, "after_literal_exclusion": len(reservoir),
                                "selected_cases": 16, "all_salted_hashes_equal": True},
            "independent_guide": guide,
            "independent_certificate_count": certificates, "independent_certificate_native_calls": atoms,
            "independent_unpruned_path_tree_cases": oracle_rows,
            "independent_path_tree_total_calls": sum(r["native_calls"] for r in oracle_rows),
            "all_exact_depth_minimum_work_values_equal": True,
            "new_native_kernel_imports_author_receiver": False,
            "new_oracle_uses_state_or_orbit_deduplication": False,
            "mathematical_findings": [
                "equal-literal-endpoint atom/work dominance safe under same fixed peak cap",
                "orientation key bijective including normalized fixed stabilizers; no compression",
                "budget interruption correctly distinct from actual finite exhaustion",
                "oriented and literal policies identical by key bijection; no performance separation",
                "inherited wrong-orientation suppression and premature goal-orbit stopping are repaired",
            ],
            "limits": ["no global AC decision", "no general cost optimality", "no all-in speedup",
                       "fresh literal cases are one lineage, not independent or temporal holdout",
                       "finite path-tree test is evidence, not substitute for all-input proof"],
            "lean_verified": False, "hard_benchmark_discharged": False,
            "sibling_writes": 0, "independent_mathematical_lineages": 1}
    if include_author_replay:
        result["instrumented_author_replay"] = instrumented_author_replay()
    return result


class IndependentOrientationReviewTest(unittest.TestCase):
    def test_all_frozen_certificates_selection_guide_and_unpruned_oracle(self):
        result = build_review()
        self.assertEqual(result["independent_certificate_count"], 34)
        self.assertEqual(result["independent_certificate_native_calls"], 97)
        self.assertEqual(result["independent_guide"]["vertices"], 217)
        self.assertEqual(result["independent_guide"]["edges"], 348)
        self.assertEqual(result["independent_guide"]["fixed_points"], 5)

    def test_exact_empty_word_shortcut_hostile_independently(self):
        source, target = ((), (1,)), ((1,), ())
        actual = trace(source, (2, 5))
        self.assertEqual(actual[-1], target)
        self.assertEqual(sum(sum(map(len, s)) for s in actual), 4)
        limits = {"max_path_length": 2, "max_total_relator_length": 2, "max_work": 4}
        result = full_path_tree(source, limits, target)
        self.assertEqual(result["minimum_work_by_exact_depth"], {2: 4})

    def test_new_engine_against_unpruned_oracle_with_hostile_guide(self):
        import theory264_ac_receiver as ac
        import theory269_ac as new
        # Values influence order but never prune; all forty-nine source states.
        guide = {min(s, s[::-1]): (-1 if i % 2 else 1)*i
                 for i, s in enumerate(states(2))}
        caps = {"max_path_length": 2, "max_total_relator_length": 4, "max_work": 12}
        for source in states(2):
            expected = full_path_tree(source, caps)["found"]
            result = new.search(source, heat=guide, budget=None, limits=ac.Limits(**caps))
            self.assertEqual(result["status"] == "found", expected)


if __name__ == "__main__":
    if "--receipt" in sys.argv:
        print(json.dumps(build_review(include_author_replay=True), indent=2, sort_keys=True))
    else:
        unittest.main()
