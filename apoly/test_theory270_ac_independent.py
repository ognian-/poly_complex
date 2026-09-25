"""Independent rank-two quotient review: fresh kernel and unmerged path oracle.

Only comparison tests import the submitted receiver/search. The independent
word reducer, move action, symmetry, state enumerator and oracle do not.
"""

from hashlib import sha256
import itertools
import json
from pathlib import Path
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
GOAL = ((1,), (2,))
SWAP = {1: 2, -1: -2, 2: 1, -2: -1}
MOVE_CONJUGACY = (1, 0, 4, 5, 2, 3, 12, 13, 10, 11, 8, 9, 6, 7)


def independent_reduce(word):
    """Delete adjacent inverse pairs repeatedly, not the author's stack."""
    word = tuple(word)
    while True:
        for j in range(len(word)-1):
            if word[j] == -word[j+1]:
                word = word[:j]+word[j+2:]
                break
        else:
            return word


def inverse(word):
    return tuple(-letter for letter in word[::-1])


def independent_step(state, move):
    rows = list(state)
    if move in (0, 1):
        rows[move] = inverse(rows[move])
    elif move in (2, 3, 4, 5):
        row = 0 if move in (2, 3) else 1
        other = rows[1-row] if move % 2 == 0 else inverse(rows[1-row])
        rows[row] = independent_reduce(rows[row]+other)
    elif 6 <= move <= 13:
        row = 0 if move < 10 else 1
        letter = (1, -1, 2, -2)[(move-6) % 4]
        rows[row] = independent_reduce((letter,)+rows[row]+(-letter,))
    else:
        raise ValueError("ordinary rank-two move required")
    return tuple(rows)


def independent_rho(state):
    return tuple(tuple(SWAP[a] for a in word) for word in state[::-1])


def independent_states(cap):
    words = {n: tuple(w for w in itertools.product((1, -1, 2, -2), repeat=n)
                      if all(w[j] != -w[j+1] for j in range(n-1)))
             for n in range(cap+1)}
    return tuple((r, s) for total in range(cap+1) for n in range(total+1)
                 for r in words[n] for s in words[total-n])


def independent_trace(source, path):
    states = [source]
    for move in path:
        states.append(independent_step(states[-1], move))
    lengths = [len(s[0])+len(s[1]) for s in states]
    return {"states": states, "target": states[-1], "atomic_length": len(path),
            "work": sum(lengths), "peak_total_length": max(lengths)}


def independent_oracle(source, atoms, peak, work, goal=GOAL):
    """Every literal path prefix, with no merging, orbit keys or dominance."""
    initial = len(source[0])+len(source[1])
    if initial > peak or initial > work:
        raise ValueError("initial source outside query")
    calls = visits = 0
    minima = {}

    def walk(state, depth, consumed):
        nonlocal calls, visits
        visits += 1
        if state == goal:
            minima[depth] = min(minima.get(depth, consumed), consumed)
        if depth == atoms:
            return
        for move in range(14):
            calls += 1
            nxt = independent_step(state, move)
            total = len(nxt[0])+len(nxt[1])
            if total <= peak and consumed+total <= work:
                walk(nxt, depth+1, consumed+total)

    walk(source, 0, initial)
    return {"found": bool(minima), "minimum_work_by_exact_depth": minima,
            "native_calls": calls, "path_prefixes_visited": visits,
            "pruning": "only literal atom/peak/work caps; no merging"}


def independent_symmetry_audit(cap=4):
    vertices = independent_states(cap)
    fixed = 0
    for state in vertices:
        transformed = independent_rho(state)
        assert independent_rho(transformed) == state
        assert sum(map(len, transformed)) == sum(map(len, state))
        fixed += transformed == state
        for move, conjugate in enumerate(MOVE_CONJUGACY):
            assert independent_rho(independent_step(state, move)) == independent_step(transformed, conjugate)
    keys = {min(s, independent_rho(s)) for s in vertices}
    return {"cap": cap, "states": len(vertices), "fixed_states": fixed,
            "orbits": len(keys), "native_equivariance_checks": 14*len(vertices),
            "independent_native_calls": 28*len(vertices),
            "move_conjugacy": MOVE_CONJUGACY}


def independent_selection():
    frozen = json.loads((ROOT/"theory270-ac-freeze.json").read_text())
    excluded = set()

    def collect(value):
        if isinstance(value, dict):
            source = value.get("source")
            if (isinstance(source, list) and len(source) == 2
                    and all(isinstance(w, list) for w in source)
                    and all(type(a) is int and a in SWAP for w in source for a in w)):
                state = tuple(tuple(w) for w in source)
                if all(independent_reduce(w) == w for w in state):
                    excluded.add(min(state, independent_rho(state)))
            for child in value.values():
                collect(child)
        elif isinstance(value, list):
            for child in value:
                collect(child)

    for version in range(265, 270):
        path = ROOT/f"theory{version}-ac-freeze.json"
        assert sha256(path.read_bytes()).hexdigest() == frozen["pins"][path.name]
        collect(json.loads(path.read_text()))
    hostile = ((-1,), (1, 2))
    excluded.add(min(hostile, independent_rho(hostile)))
    raw_count = 0
    candidates = []
    for state in independent_states(6):
        if sum(map(len, state)) != 6:
            continue
        exponents = tuple(tuple(sum((1 if a > 0 else -1) for a in word if abs(a) == g)
                                for g in (1, 2)) for word in state)
        if abs(exponents[0][0]*exponents[1][1]-exponents[0][1]*exponents[1][0]) != 1:
            continue
        raw_count += 1
        if min(state, independent_rho(state)) in excluded:
            continue
        hashed = sha256((frozen["salt"]+json.dumps(state, separators=(",", ":"))).encode()).hexdigest()
        candidates.append((hashed, state))
    chosen, represented = [], set()
    for hashed, state in sorted(candidates):
        key = min(state, independent_rho(state))
        if key in represented:
            continue
        chosen.append({"id": f"fresh-{len(chosen):02d}", "source": state, "selection_hash": hashed})
        represented.add(key)
        if len(chosen) == 16:
            break
    assert json.loads(json.dumps(chosen)) == frozen["cases"]
    assert json.loads(json.dumps(sorted(excluded))) == frozen["excluded_historical_rho_orbits"]
    orbit_count = len({min(s, independent_rho(s)) for _, s in candidates})
    assert (raw_count, len(candidates), orbit_count) == (frozen["raw_unimodular_count"],
        frozen["eligible_raw_count"], frozen["eligible_rho_orbits"])
    return {"raw_unimodular_count": raw_count, "eligible_literals": len(candidates),
            "eligible_orbits": orbit_count, "selected_distinct_orbits": len(chosen),
            "all_selection_hashes_and_historical_exclusions_equal": True}


def review_receipt():
    frozen = json.loads((ROOT/"theory270-ac-freeze.json").read_text())
    evidence = json.loads((ROOT/"theory270-ac.json").read_text())
    rows = []
    certificate_count = certificate_calls = 0
    for case in evidence["cases"]:
        source = tuple(tuple(w) for w in case["source"])
        limits = case["limits"]
        oracle = independent_oracle(source, limits["max_path_length"],
                                    limits["max_total_relator_length"], limits["max_work"])
        recorded = case["independent_path_tree_oracle"]
        assert oracle["found"] == recorded["found"]
        assert {str(k): v for k, v in oracle["minimum_work_by_exact_depth"].items()} == recorded["minimum_work_by_exact_depth"]
        assert oracle["native_calls"] == recorded["native_calls"]
        for name, outcome in case["arms"].items():
            if name.endswith("-exhaustive"):
                assert (outcome["status"] == "found") == oracle["found"]
            cert = outcome["certificate"]
            if cert:
                trace = independent_trace(source, cert["moves"])
                assert trace["target"] == GOAL
                for key in ("atomic_length", "work", "peak_total_length"):
                    assert trace[key] == cert[key]
                encoded = json.dumps(trace["states"], sort_keys=True, separators=(",", ":")).encode()
                assert sha256(encoded).hexdigest() == cert["states_digest"]
                certificate_count += 1
                certificate_calls += len(cert["moves"])
            for pruning in outcome["cross_orbit_pruning_samples"]:
                kept = tuple(tuple(w) for w in pruning["retained_state"])
                discarded = tuple(tuple(w) for w in pruning["discarded_state"])
                assert kept == independent_rho(discarded) and kept != discarded
                assert all(a <= b for a, b in zip(pruning["retained_atoms_work"],
                                                 pruning["discarded_atoms_work"]))
                for side in ("retained", "discarded"):
                    trace = independent_trace(source, pruning[side+"_path"])
                    assert trace["target"] == tuple(tuple(w) for w in pruning[side+"_state"])
                    assert [trace["atomic_length"], trace["work"]] == pruning[side+"_atoms_work"]
                    assert trace["peak_total_length"] == pruning[side+"_peak"]
        rows.append({"id": case["id"], **oracle})
    assert frozen["goal"] == [[1], [2]]
    return {"schema": "Theory270ACIndependentArithmetic-v1",
            "symmetry_audit": independent_symmetry_audit(),
            "frozen_raw_selection": independent_selection(), "oracle_cases": rows,
            "oracle_total_native_calls": sum(r["native_calls"] for r in rows),
            "independently_replayed_certificates": certificate_count,
            "independent_certificate_native_calls": certificate_calls,
            "author_kernel_imported_by_independent_functions": False,
            "oracle_uses_state_or_orbit_merging": False,
            "automatic_promotions": 0}


class IndependentTargetStabilizerTest(unittest.TestCase):
    def test_independent_action_law_and_orbit_counts(self):
        audit = independent_symmetry_audit()
        self.assertEqual((audit["states"], audit["fixed_states"], audit["orbits"]), (865, 17, 441))
        self.assertTrue(all(MOVE_CONJUGACY[MOVE_CONJUGACY[m]] == m for m in range(14)))

    def test_frozen_raw_selection_without_search_filter(self):
        selection = independent_selection()
        self.assertEqual((selection["raw_unimodular_count"], selection["eligible_literals"],
                          selection["eligible_orbits"], selection["selected_distinct_orbits"]),
                         (992, 992, 500, 16))

    def test_compare_native_actions_not_just_orbit_labels(self):
        import theory270_ac as author
        import theory264_ac_receiver as receiver
        for state in independent_states(3):
            self.assertEqual(independent_rho(state), author.rho(state))
            for move in range(14):
                self.assertEqual(independent_step(state, move), receiver.apply(state, move))
                self.assertEqual(MOVE_CONJUGACY[move], author.conjugate_move(move))

    def test_nonfixed_source_suffix_transport_and_all_costs(self):
        source, path = ((-1,), (1, 2)), (11, 0, 5)
        before = independent_trace(source, path)
        after = independent_trace(independent_rho(source), tuple(MOVE_CONJUGACY[m] for m in path))
        self.assertNotEqual(source, independent_rho(source))
        self.assertEqual(before["target"], GOAL)
        self.assertEqual(after["target"], GOAL)
        self.assertEqual(after["states"], [independent_rho(s) for s in before["states"]])
        for cost in ("atomic_length", "work", "peak_total_length"):
            self.assertEqual(before[cost], after[cost])

    def test_all_small_sources_against_fresh_literal_path_oracle(self):
        import theory270_ac as author
        import theory264_ac_receiver as receiver
        limits = receiver.Limits(3, 4, 13)
        for source in independent_states(2):
            expected = independent_oracle(source, 3, 4, 13)["found"]
            for arm in ("literal", "target-stabilizer-fold"):
                actual = author.search(source, arm=arm, budget=None, limits=limits)
                self.assertEqual(actual["status"] == "found", expected)
                self.assertIn(actual["status"], ("found", "capped_infeasible"))

    def test_cap_boundaries_and_false_goal_identification(self):
        import theory270_ac as author
        import theory264_ac_receiver as receiver
        self.assertEqual(independent_rho(GOAL), GOAL)
        swapped = GOAL[::-1]
        self.assertEqual(independent_rho(swapped), swapped)
        self.assertNotEqual(min(GOAL, independent_rho(GOAL)), min(swapped, independent_rho(swapped)))
        for atoms, peak, work in ((0, 2, 2), (1, 2, 4), (2, 3, 7), (3, 4, 12)):
            for source in (GOAL, swapped, ((-1,), (-2,))):
                expected = independent_oracle(source, atoms, peak, work)["found"]
                result = author.search(source, arm="target-stabilizer-fold", budget=None,
                                       limits=receiver.Limits(atoms, peak, work))
                self.assertEqual(result["status"] == "found", expected)

    def test_nonfixed_target_and_online_quota_abstention(self):
        import theory270_ac as author
        import theory264_ac_receiver as receiver
        nonfixed = ((1,), (1, 2))
        self.assertNotEqual(independent_rho(nonfixed), nonfixed)
        with self.assertRaises(receiver.GuardError):
            author.search(nonfixed, target=nonfixed, arm="target-stabilizer-fold")
        stopped = author.search(GOAL[::-1], budget=0, arm="target-stabilizer-fold")
        self.assertEqual(stopped["status"], "budget_stop")
        self.assertNotEqual(stopped["status"], "capped_infeasible")


if __name__ == "__main__":
    if sys.argv[1:] == ["--receipt"]:
        print(json.dumps(review_receipt(), sort_keys=True))
    else:
        unittest.main()
