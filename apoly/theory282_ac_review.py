"""Independent Theory282 AC evidence reconstruction, with no author imports.

Does not run the recognizer, search, author implementation, or old experiments.
Reads the newly frozen proposal/prefix evidence and replays its literal moves.
"""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGET = ((1,), (2,))
PINS = ("theory282-ac-proof.md", "theory282-ac.md", "theory282-ac-design.json",
        "theory282-ac.json", "apoly/theory282_ac.py", "apoly/theory281_ac.py",
        "apoly/theory280_ac.py", "apoly/theory264_ac_receiver.py",
        "apoly/theory282_ac_review.py")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def canonical(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True,
        separators=(",", ":")).encode()).hexdigest()


def reduce(word):
    # Deliberately separate from the author's stack kernel.
    word = list(word)
    offset = 0
    while offset+1 < len(word):
        if word[offset] == -word[offset+1]:
            del word[offset:offset+2]
            offset = max(0, offset-1)
        else:
            offset += 1
    return tuple(word)


def inverse(word):
    return tuple(-a for a in word[::-1])


def decode(move):
    assert type(move) is int and 0 <= move < 14
    if move < 2:
        return "i", move, 0
    if move < 6:
        return "m", (move-2)//2, 1 if move % 2 == 0 else -1
    return "c", (move-6)//4, (1, -1, 2, -2)[(move-6) % 4]


def step(state, move):
    operation, address, parameter = decode(move)
    rows = list(state)
    if operation == "i":
        rows[address] = inverse(rows[address])
    elif operation == "m":
        other = rows[1-address]
        rows[address] = reduce(rows[address] + (other if parameter == 1 else inverse(other)))
    else:
        rows[address] = reduce((parameter,)+rows[address]+(-parameter,))
    return tuple(rows)


def exponent(word):
    return tuple(sum((a > 0)-(a < 0) for a in word if abs(a) == g) for g in (1, 2))


def cyclic(word):
    while len(word) >= 2 and word[0] == -word[-1]:
        word = word[1:-1]
    return len(word)


def substitute(word, basis):
    out = ()
    for a in word:
        out += basis[abs(a)-1] if a > 0 else inverse(basis[abs(a)-1])
    return reduce(out)


def abstract(source, moves):
    rows = [(exponent(w), len(w), len(w), cyclic(w)) for w in source]
    trace = [rows[:]]
    for move in moves:
        kind, i, p = decode(move)
        ex, lo, hi, core = rows[i]
        if kind == "i":
            ex = tuple(-a for a in ex)
        elif kind == "c":
            lo, hi = max(core, lo-2), hi+2
        else:
            ey, lj, uj, _ = rows[1-i]
            ex = tuple(a+p*b for a, b in zip(ex, ey))
            core = sum(abs(a) for a in ex)
            lo, hi = max(core, lo-uj, lj-hi), hi+uj
        norm = sum(abs(a) for a in ex)
        lo = max(lo, norm)
        if (lo-norm) % 2:
            lo += 1
        rows[i] = (ex, lo, hi, core)
        trace.append(rows[:])
    return trace


def vector(cert):
    return tuple(cert[key] for key in ("atomic_length", "peak_total_length", "work"))


def dominates(a, b):
    return a != b and all(x <= y for x, y in zip(a, b))


def rank(cert):
    a, b, w = vector(cert)
    return a, w, b, cert["moves"]


def frontier(certificates):
    values = list({tuple(c["moves"]): c for c in certificates}.values())
    return sorted((c for c in values if not any(dominates(vector(d), vector(c))
        for d in values)), key=rank)


def native(source, moves):
    states = [source]
    for move in moves:
        states.append(step(states[-1], move))
    totals = [sum(map(len, state)) for state in states]
    return states, (len(moves), max(totals), sum(totals))


def check_certificate(source, cert, states, exact):
    assert vector(cert) == exact
    assert cert["states_digest"] == canonical(states)
    assert cert["source"] == [list(w) for w in source]
    assert cert["target"] == [list(w) for w in states[-1]]
    assert cert["spec"] == "ac-r2-v1"


def design():
    body = {"schema": "Theory282ACIndependentReviewDesign-v1",
        "automatic_promotions": 0, "author_imports": 0,
        "method": "new adjacent-cancellation literal kernel; independent bound recurrence; all frozen proposals and prefixes; chronological pruning audit",
        "bounds": "all 100 recorded comparisons, all proposed full paths and both arms' attempted prefixes",
        "pins": {name: sha(ROOT/name) for name in PINS},
        "nonclaims": ["new search", "recognizer completeness", "hard AC success",
            "wall-clock speedup", "kernel-checked group theorem"]}
    body["digest"] = canonical(body)
    return body


def run(path):
    frozen = json.loads(path.read_text())
    assert frozen == design(), "review design/dependencies changed"
    evidence = json.loads((ROOT/"theory282-ac.json").read_text())
    authored_design = json.loads((ROOT/"theory282-ac-design.json").read_text())
    assert evidence["status"] == "completed"
    assert evidence["design_sha256"] == sha(ROOT/"theory282-ac-design.json")
    for name, digest in authored_design["pins"].items():
        assert sha(ROOT/name) == digest, name
    counts = Counter()
    totals = {}
    unique_paths = set()
    source_rows = {c["id"]: c for c in authored_design["cases"]}
    for row in evidence["cases"]:
        source = tuple(tuple(w) for w in row["source"])
        assert row["source"] == source_rows[row["id"]]["source"]
        caps = tuple(row["limits"][key] for key in
            ("max_path_length", "max_total_relator_length", "max_work"))
        left, right = (row["arms"][a] for a in ("paid-pareto", "abstract-pruned"))
        assert left["proposal"] == right["proposal"]
        candidates = sorted(right["proposal"]["candidates"], key=lambda c:
            (c["predicted_exact_atoms"], len(c["basis_path"]), c["basis_path"], c["native_path"]))
        full, bounds = {}, {}
        for candidate in candidates:
            key = tuple(candidate["basis_path"])
            moves = candidate["native_path"]
            assert len(moves) == candidate["predicted_exact_atoms"]
            beta = tuple(tuple(w) for w in candidate["beta"])
            gamma = tuple(tuple(w) for w in candidate["inverse_beta"])
            assert tuple(substitute(w, beta) for w in gamma) == TARGET
            assert tuple(substitute(w, gamma) for w in beta) == TARGET
            assert [list(substitute(w, gamma)) for w in source] == candidate["transformed_source"]
            states, exact = native(source, moves)
            assert states[-1] == TARGET
            counts["proposal_occurrences"] += 1
            counts["proposal_native_transitions"] += len(moves)
            unique_paths.add((source, tuple(moves)))
            ab = abstract(source, moves)
            emitted = next(b["bound"] for b in right["bounds"] if tuple(b["basis_path"]) == key)
            assert len(ab) == len(states) == len(emitted["trace"])
            for native_state, abstract_state, printed in zip(states, ab, emitted["trace"]):
                for i, (ex, lo, hi, core) in enumerate(abstract_state):
                    word = native_state[i]
                    assert ex == exponent(word)
                    assert lo <= len(word) <= hi and core <= cyclic(word)
                    assert list(ex) == printed["matrix"][i]
                    assert (lo, hi, core) == tuple(printed[k][i] for k in ("lower", "upper", "cyclic_floor"))
                assert printed["total_lower"] == sum(r[1] for r in abstract_state)
                counts["abstract_state_enclosures"] += 1
            ls = [sum(r[1] for r in state) for state in ab]
            bv = len(moves), max(ls), sum(ls)
            assert bv == vector(emitted)
            assert all(a <= b for a, b in zip(bv, exact))
            assert emitted["native_calls"] == 0
            full[key], bounds[key] = (states, exact), bv
        for armname, arm in row["arms"].items():
            attempts = {tuple(a["basis_path"]): a["outcome"] for a in arm["attempts"]}
            skips = {tuple(a["basis_path"]): a for a in arm["skipped"]}
            assert len(attempts) + len(skips) == len(candidates)
            complete, used = [], 0
            for c in candidates:
                key = tuple(c["basis_path"])
                bv = bounds[key]
                if key in skips:
                    s = skips[key]
                    reason = s["reason"]
                    if reason == "exact_atom_cap":
                        assert bv[0] > caps[0]
                    elif reason == "certified_peak_lower_bound":
                        assert bv[1] > caps[1]
                    elif reason == "certified_work_lower_bound":
                        assert bv[2] > caps[2]
                    elif reason == "certified_strict_dominance":
                        witness = next(d for d in complete if d["moves"] == s["dominator_moves"])
                        assert list(vector(witness)) == s["dominator_vector"]
                        assert dominates(vector(witness), bv)
                    elif reason == "insufficient_complete_replay_reserve":
                        assert 2*bv[0] > authored_design["allowance"]-used
                    else:
                        raise AssertionError(reason)
                    if armname == "abstract-pruned":
                        assert s["native_path"] == c["native_path"]
                    counts["skipped_"+reason] += 1
                    continue
                assert 2*bv[0] <= authored_design["allowance"]-used
                outcome = attempts[key]
                moves = outcome["attempted_native_moves"]
                assert c["native_path"][:len(moves)] == moves
                states, exact = native(source, moves)
                assert [[list(w) for w in state] for state in states] == outcome["literal_states"]
                assert exact[1:] == (outcome["observed_peak"], outcome["observed_work"])
                assert outcome["native_calls_total"] == 2*len(moves)
                assert outcome["native_execution_calls"] == outcome["native_replay_calls"] == len(moves)
                costs = [sum(map(len, s)) for s in states]
                violations = [i for i in range(1, len(states))
                    if costs[i] > caps[1] or sum(costs[:i+1]) > caps[2]]
                if outcome["certificate"]:
                    assert not violations and len(moves) == len(c["native_path"])
                    assert states[-1] == TARGET
                    check_certificate(source, outcome["certificate"], states, exact)
                    complete.append(outcome["certificate"])
                else:
                    assert violations == [len(moves)]
                    check_certificate(source, outcome["prefix_replay"], states, exact)
                used += 2*len(moves)
                counts["attempt_occurrences"] += 1
                counts["attempt_native_transitions"] += len(moves)
            assert used == arm["native_calls_total"] <= authored_design["allowance"]
            expected = frontier(complete)
            assert expected == arm["pareto_certificates"]
            assert (expected[0] if expected else None) == arm["certificate"]
            assert arm["enumeration_complete_under_box"]
            bucket = totals.setdefault(row["stratum"]+":"+row["box"], {}).setdefault(armname,
                {"found": 0, "calls": 0, "comparisons": 0})
            bucket["found"] += bool(arm["certificate"])
            bucket["calls"] += used
            bucket["comparisons"] += 1
        assert left["pareto_certificates"] == right["pareto_certificates"]
        assert left["certificate"] == right["certificate"]
        counts["comparisons"] += 1
    counts["distinct_source_path_pairs"] = len(unique_paths)
    result = {"schema": "Theory282ACIndependentReview-v1", "passed": True,
        "automatic_promotions": 0, "author_imports": 0,
        "design_digest": frozen["digest"], "pins": frozen["pins"],
        "counts": dict(counts), "totals": totals,
        "authority": "independent new literal replay and exact finite decision reconstruction",
        "written_proof_verdict": "accept scoped bound and complete-family preservation theorems",
        "native_calls_are_reviewer_calls_not_author_allowance": True}
    result["digest"] = canonical(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--design", action="store_true")
    parser.add_argument("--run-frozen", type=Path)
    options = parser.parse_args()
    print(json.dumps(design() if options.design else run(options.run_frozen), indent=2, sort_keys=True))
