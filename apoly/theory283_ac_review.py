"""Independent stdlib-only receipt review; imports no author receiver code."""
from __future__ import annotations

import hashlib
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARMS = ("depth2-first", "depth4-first", "depth4-all")
TARGET = ((1,), (2,))
CALLS = 0


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def sha(name):
    return hashlib.sha256((ROOT / name).read_bytes()).hexdigest()


def reduce_word(word):
    result = []
    for letter in word:
        assert type(letter) is int and abs(letter) in (1, 2)
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)


def inverse(word):
    return tuple(-letter for letter in reversed(word))


def state(value):
    return tuple(tuple(word) for word in value)


def step(source, move):
    global CALLS
    assert type(move) is int and 0 <= move < 14
    CALLS += 1
    rows = list(source)
    if move < 2:
        rows[move] = inverse(rows[move])
    elif move < 6:
        row = (move - 2) // 2
        other = rows[1-row]
        rows[row] = reduce_word(rows[row] + (other if move % 2 == 0 else inverse(other)))
    else:
        row, letter_index = divmod(move - 6, 4)
        letter = (1, -1, 2, -2)[letter_index]
        rows[row] = reduce_word((letter,) + rows[row] + (-letter,))
    return tuple(rows)


def trace(source, moves):
    values = [source]
    for move in moves:
        values.append(step(values[-1], move))
    totals = [sum(map(len, s)) for s in values]
    return values, (len(moves), max(totals), sum(totals))


def exp(word):
    return tuple(sum((1 if a > 0 else -1) for a in word if abs(a) == g) for g in (1, 2))


def determinant(source):
    a, b = map(exp, source)
    return a[0]*b[1]-a[1]*b[0]


def core(word):
    while len(word) > 1 and word[0] == -word[-1]:
        word = word[1:-1]
    return word


def bound(source, moves):
    rows = list(map(exp, source))
    lo = list(map(len, source)); hi = lo.copy()
    floor = [len(core(w)) for w in source]
    history = []
    def record():
        history.append(dict(matrix=rows.copy(), lower=lo.copy(), upper=hi.copy(),
                            cyclic_floor=floor.copy(), total_lower=sum(lo)))
    record()
    for move in moves:
        if move < 2:
            i = move
            rows[i] = tuple(-v for v in rows[i])
        elif move < 6:
            i = (move-2)//2; j = 1-i
            sign = 1 if move % 2 == 0 else -1
            rows[i] = tuple(a+sign*b for a, b in zip(rows[i], rows[j]))
            norm = sum(map(abs, rows[i]))
            lo[i] = max(norm, lo[i]-hi[j], lo[j]-hi[i])
            hi[i] += hi[j]; floor[i] = norm
        else:
            i = (move-6)//4
            lo[i] = max(floor[i], lo[i]-2); hi[i] += 2
        norm = sum(map(abs, rows[i]))
        lo[i] = max(lo[i], norm)
        lo[i] += (norm-lo[i]) % 2
        record()
    totals = [h["total_lower"] for h in history]
    return history, (len(moves), max(totals), sum(totals))


def substitute(word, images):
    expanded = []
    for a in word:
        image = images[abs(a)-1]
        expanded.extend(image if a > 0 else inverse(image))
    return reduce_word(expanded)


def orbit(source):
    outputs = []
    for perm in ((0, 1), (1, 0)):
        for signs in itertools.product((1, -1), repeat=2):
            images = {perm[i]+1: signs[i]*(i+1) for i in range(2)}
            transformed = []
            for i in range(2):
                word = tuple(images[abs(a)]*(1 if a > 0 else -1) for a in source[perm[i]])
                transformed.append(word if signs[i] > 0 else inverse(word))
            outputs.append(tuple(transformed))
    return min(outputs)


def source_nodes(value):
    if isinstance(value, dict):
        candidate = value.get("source")
        if isinstance(candidate, list) and len(candidate) == 2 and all(isinstance(w, list) for w in candidate):
            if all(type(a) is int and abs(a) in (1, 2) for w in candidate for a in w):
                candidate = state(candidate)
                if all(reduce_word(w) == w for w in candidate):
                    yield candidate
        for child in value.values():
            yield from source_nodes(child)
    elif isinstance(value, list):
        for child in value:
            yield from source_nodes(child)


def draw_word(length, salt, label):
    word = []
    for block in itertools.count():
        for byte in hashlib.sha256((salt+label+":"+str(block)).encode()).digest():
            alphabet = [a for a in (1, -1, 2, -2) if not word or a != -word[-1]]
            if byte >= 256-256 % len(alphabet):
                continue
            word.append(alphabet[byte % len(alphabet)])
            if len(word) == length:
                return tuple(word)


def freshness(design):
    histories = [n for n in design["pins"] if n.startswith("theory") and n.endswith(".json")]
    excluded = set()
    for name in histories:
        excluded.update(orbit(s) for s in source_nodes(json.loads((ROOT/name).read_text())))
    seen = set(); reproduced = []
    for lengths in ((5, 6), (7, 8), (9, 10), (11, 12)):
        accepted = 0
        for draw in itertools.count():
            label = str(lengths)+":"+str(draw)
            s = tuple(draw_word(n, design["salt"], label+":"+str(i)) for i, n in enumerate(lengths))
            if abs(determinant(s)) != 1 or orbit(s) in excluded or orbit(s) in seen:
                continue
            seen.add(orbit(s)); reproduced.append((s, draw)); accepted += 1
            if accepted == 12:
                break
    frozen = [(state(c["source"]), c["draw_index"]) for c in design["cases"] if c["stratum"] == "prospective-unimodular"]
    assert reproduced == frozen and len(seen) == 48
    return len(excluded)


def vector(c):
    return tuple(c[k] for k in ("atomic_length", "peak_total_length", "work"))


def dominates(a, b):
    return a != b and all(x <= y for x, y in zip(a, b))


def check_certificate(c, source, moves, states, resource):
    assert state(c["source"]) == source and state(c["target"]) == states[-1]
    assert c["moves"] == list(moves) and vector(c) == resource
    assert c["states_digest"] == digest(states) and c["spec"] == "ac-r2-v1"


def run():
    review = json.loads((ROOT/"theory283-ac-review-design.json").read_text())
    for name, pin in review["pins"].items():
        assert sha(name) == pin, name
    design = json.loads((ROOT/"theory283-ac-design.json").read_text())
    receipt = json.loads((ROOT/"theory283-ac.json").read_text())
    for name, pin in design["pins"].items():
        assert sha(name) == pin, name
    historical_count = freshness(design)
    unique_paths = candidates = attempts = decisions = bound_states = comparisons = 0
    helper_family_checks = 0
    author_calls = 0; success = {box: {arm: 0 for arm in ARMS} for box in ("wide", "tight")}
    paid_calls = {box: {arm: 0 for arm in ARMS} for box in ("wide", "tight")}
    inverse_id = (0, 1, 3, 2, 5, 4, 7, 6, 9, 8, 11, 10, 13, 12)
    witnesses = [()]
    for length in range(1, 5):
        witnesses += [word for word in itertools.product((2, 3, 4, 5), repeat=length)
                      if all(b != inverse_id[a] for a, b in zip(word, word[1:]))]
    assert len(witnesses) == 161
    for frozen, row in zip(design["cases"], receipt["cases"]):
        assert frozen["id"] == row["id"] and frozen["source"] == row["source"]
        source = state(row["source"]); registry = row["candidate_registry"]
        expected = {arm: set() for arm in ARMS}
        if abs(determinant(source)) == 1:
            for witness in witnesses:
                beta = trace(TARGET, witness)[0][-1]
                gamma = trace(TARGET, [inverse_id[m] for m in reversed(witness)])[0][-1]
                assert tuple(substitute(w, beta) for w in gamma) == TARGET
                moved = tuple(substitute(w, gamma) for w in source)
                helpers = [(i, g) for i in (0, 1) for g in (1, 2)
                           if sum(abs(a) == g for a in core(moved[i])) == 1]
                for helper in helpers:
                    expected["depth4-all"].add(digest((witness, helper)))
                if helpers:
                    key = digest((witness, helpers[0]))
                    expected["depth4-first"].add(key)
                    if len(witness) <= 2:
                        expected["depth2-first"].add(key)
        assert set(registry) == expected["depth4-all"]
        cached = {}
        for candidate in registry.values():
            candidates += 1
            beta, gamma = state(candidate["beta"]), state(candidate["inverse_beta"])
            assert tuple(substitute(w, beta) for w in gamma) == TARGET
            assert tuple(substitute(w, gamma) for w in beta) == TARGET
            moved = tuple(substitute(w, gamma) for w in source)
            assert moved == state(candidate["transformed_source"])
            helper, generator = candidate["helper_choice"]
            assert sum(abs(a) == generator for a in core(moved[helper])) == 1
            coordinate = candidate["coordinate_path"]
            assert trace(moved, coordinate)[0][-1] == TARGET
            lifted = []
            for move in coordinate:
                if move < 6:
                    lifted.append(move)
                else:
                    i, letter_index = divmod(move-6, 4)
                    letter = (1, -1, 2, -2)[letter_index]
                    image = beta[abs(letter)-1]
                    if letter < 0:
                        image = inverse(image)
                    lifted.extend(6+4*i+(1, -1, 2, -2).index(a) for a in reversed(image))
            lifted.extend(inverse_id[m] for m in reversed(candidate["basis_path"]))
            assert lifted == candidate["native_path"]
            moves = tuple(lifted)
            assert len(moves) == candidate["predicted_exact_atoms"] == len(candidate["phases"])
            if moves in cached:
                continue
            unique_paths += 1
            states, resources = trace(source, moves)
            abstract, bounds = bound(source, moves)
            assert states[-1] == TARGET
            for s, b in zip(states, abstract):
                bound_states += 1
                assert list(map(exp, s)) == b["matrix"]
                for i in (0, 1):
                    assert b["lower"][i] <= len(s[i]) <= b["upper"][i]
                    assert b["cyclic_floor"][i] <= len(core(s[i]))
            audit = row["proposal_audits"][digest(moves)]
            assert tuple(audit["exact_vector"]) == resources and tuple(audit["bound_vector"]) == bounds
            assert audit["states_digest"] == digest(states)
            assert audit["bound_trace_sha256"] == digest(abstract)
            cached[moves] = (states, resources, abstract, bounds)
        for comparison in row["comparisons"]:
            comparisons += 1
            limits = comparison["limits"]
            caps = tuple(limits[k] for k in ("max_path_length", "max_total_relator_length", "max_work"))
            families = [set(comparison["arms"][a]["proposal"]["candidate_ids"]) for a in ARMS]
            assert families[0] <= families[1] <= families[2]
            for arm, actual in zip(ARMS, families):
                assert actual == expected[arm]
                helper_family_checks += 1
            if row["stratum"] == "prospective-unimodular":
                assert len({bool(comparison["arms"][a]["certificate"]) for a in ARMS}) == 1
            for arm in ARMS:
                outcome = comparison["arms"][arm]
                used = 0; complete = {}; abstract_steps = 0
                assert len(outcome["decisions"]) == len(outcome["proposal"]["candidate_ids"])
                for decision in outcome["decisions"]:
                    decisions += 1
                    candidate = registry[decision["candidate_id"]]
                    moves = tuple(candidate["native_path"])
                    states, resources, abstract, lower = cached[moves]
                    reason = decision["reason"]
                    if len(moves) > caps[0]:
                        assert reason == "exact_atom_cap"
                        continue
                    abstract_steps += len(moves)
                    assert tuple(decision["bound_vector"]) == lower
                    assert decision["bound_trace_sha256"] == digest(abstract)
                    if reason == "certified_peak_lower_bound":
                        assert lower[1] > caps[1]
                    elif reason == "certified_work_lower_bound":
                        assert lower[2] > caps[2]
                    elif reason == "certified_strict_dominance":
                        dominator = tuple(decision["dominator_moves"])
                        assert dominator in complete
                        assert dominates(complete[dominator], lower)
                    elif reason == "paid_attempt":
                        assert 2*len(moves) <= design["allowance"]-used
                        attempt = outcome["attempts"][decision["attempt_index"]]
                        assert attempt["candidate_id"] == decision["candidate_id"]
                        observed = attempt["outcome"]
                        prefix = tuple(observed["attempted_native_moves"])
                        assert moves[:len(prefix)] == prefix
                        actual_states, actual_vector = trace(source, prefix)
                        assert list(map(state, observed["literal_states"])) == actual_states
                        assert observed["observed_peak"] == actual_vector[1]
                        assert observed["observed_work"] == actual_vector[2]
                        assert observed["native_execution_calls"] == observed["native_replay_calls"] == len(prefix)
                        assert observed["native_calls_total"] == 2*len(prefix)
                        assert decision["calls_before"] == used
                        used += 2*len(prefix); attempts += 1
                        assert decision["calls_after"] == used
                        if observed["certificate"]:
                            assert len(prefix) == len(moves) and actual_states[-1] == TARGET
                            assert all(a <= b for a, b in zip(actual_vector, caps))
                            check_certificate(observed["certificate"], source, prefix, actual_states, actual_vector)
                            complete[prefix] = actual_vector
                        else:
                            assert any(a > b for a, b in zip(actual_vector, caps))
                            previous = [sum(map(len, s)) for s in actual_states[:-1]]
                            assert len(prefix)-1 <= caps[0] and max(previous) <= caps[1] and sum(previous) <= caps[2]
                            check_certificate(observed["prefix_replay"], source, prefix, actual_states, actual_vector)
                    else:
                        raise AssertionError("unexpected reserve skip or reason: "+reason)
                assert used == outcome["native_calls_total"] <= 4096
                assert abstract_steps == outcome["abstract_steps"]
                assert outcome["enumeration_complete_under_box"]
                frontier = {m: v for m, v in complete.items() if not any(dominates(w, v) for w in complete.values())}
                actual_frontier = {tuple(c["moves"]): vector(c) for c in outcome["pareto_certificates"]}
                assert actual_frontier == frontier
                chosen = min(frontier, key=lambda m: (frontier[m][0], frontier[m][2], frontier[m][1], m)) if frontier else None
                assert (tuple(outcome["certificate"]["moves"]) if outcome["certificate"] else None) == chosen
                author_calls += used
                if comparison["box"] in success:
                    success[comparison["box"]][arm] += int(bool(outcome["certificate"]))
                    paid_calls[comparison["box"]][arm] += used
    before_family = CALLS
    family = json.loads((ROOT/"theory283-ac-family.json").read_text())
    for row in family["cases"]:
        n = row["n"]
        source = ((2, 1, 2, -1, -2), (2,)*(n+1)+(1,)+(-2,)*n)
        moves = [13]*n+[2, 8, 3, 0, 2, 5]
        states, resources = trace(source, moves)
        assert row["moves"] == moves and list(map(state, row["states"])) == states
        assert states[-1] == TARGET and resources == (n+6, 2*n+7, n*n+8*n+28)
        assert [sum(map(len, s)) for s in states] == [2*n-2*j+7 for j in range(n+1)]+[5, 5, 3, 3, 3, 2]
    return dict(schema="Theory283ACIndependentReview-v1", automatic_promotions=0,
                passed=True, authority="independent exact finite reconstruction plus written proof review",
                review_design_sha256=sha("theory283-ac-review-design.json"),
                reviewer_code_sha256=sha("apoly/theory283_ac_review.py"),
                excluded_historical_orbits=historical_count, prospective_orbits_reproduced=48,
                registry_candidates=candidates, unique_full_native_paths=unique_paths,
                complete_candidate_families_reconstructed=helper_family_checks,
                coordinate_witnesses_independently_enumerated=len(witnesses),
                native_bound_state_enclosures=bound_states, paid_attempts=attempts,
                chronological_decisions=decisions, comparisons=comparisons,
                author_native_calls_verified=author_calls,
                success_by_box=success, paid_calls_by_box=paid_calls,
                family_cases=len(family["cases"]), family_independent_calls=CALLS-before_family,
                reviewer_native_calls=CALLS, author_imports=False,
                all_prospective_sourcewise_outcomes_equal=True,
                all_full_native_paths_replayed=True, automatic_atlas_mutations=0,
                general_AC_claim=False, generic_success_gain=False,
                family_is_post_panel_outcome_informed=True)


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
