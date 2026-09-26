"""Independent archived-path and finite-Pareto reviewer; no author imports."""

import hashlib
import itertools
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
FILES = ("theory281-ac-proof.md", "theory281-ac.md", "theory281-ac-design.json",
         "theory281-ac.json", "theory281-ac-supplement-design.json",
         "theory281-ac-supplement.json", "apoly/theory281_ac.py",
         "apoly/theory280_ac.py", "apoly/theory279_ac.py", "theory281-ac-review.py")


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def pins():
    return {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in FILES}


def reduced(word):
    result = []
    for letter in word:
        assert type(letter) is int and abs(letter) in (1, 2)
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)


def inv(word):
    return tuple(-letter for letter in word[::-1])


def step(state, atom):
    assert type(atom) is int and 0 <= atom < 14
    words = list(state)
    if atom < 2:
        words[atom] = inv(words[atom])
    elif atom < 6:
        row, sign = (atom-2)//2, 1 if (atom-2) % 2 == 0 else -1
        other = words[1-row] if sign == 1 else inv(words[1-row])
        words[row] = reduced(words[row]+other)
    else:
        row, offset = (atom-6)//4, (atom-6) % 4
        letter = (1, -1, 2, -2)[offset]
        words[row] = reduced((letter,)+words[row]+(-letter,))
    return tuple(words)


def replay(source, moves):
    state = tuple(tuple(word) for word in source)
    assert len(state) == 2 and all(reduced(word) == word for word in state)
    history = [state]
    for move in moves:
        state = step(state, move)
        history.append(state)
    lengths = [sum(map(len, row)) for row in history]
    return history, (len(moves), max(lengths), sum(lengths))


def vector(cert):
    return tuple(cert[key] for key in ("atomic_length", "peak_total_length", "work"))


def rank(cert):
    a, b, w = vector(cert)
    return a, w, b, tuple(cert["moves"])


def selected(archive, box):
    feasible = [c for c in archive if all(x <= y for x, y in zip(vector(c), box))]
    return min(feasible, key=rank) if feasible else None


def retained(archive):
    distinct = {tuple(c["moves"]): c for c in archive}
    kept = []
    for path, c in distinct.items():
        dominated = any(vector(d) != vector(c) and all(x <= y for x, y in zip(vector(d), vector(c)))
                        for d in distinct.values())
        if not dominated:
            kept.append(c)
    return sorted(kept, key=rank)


def cap_box(row):
    limits = row.get("limits", {})
    return tuple(limits.get(key, default) for key, default in
                 (("max_path_length", 96), ("max_total_relator_length", 96), ("max_work", 8192)))


def check_outcome(source, outcome, box, label, accounting=True):
    moves = outcome.get("attempted_native_moves")
    if moves is None:
        cert = outcome.get("certificate")
        if cert is None:
            return None
        moves = cert["moves"]
    history, costs = replay(source, moves)
    if "literal_states" in outcome:
        assert digest(history) == digest(outcome["literal_states"]), label
    cert = outcome.get("certificate")
    if cert:
        assert tuple(history[-1]) == ((1,), (2,)), label
        assert costs == vector(cert), label
        assert digest(history) == cert["states_digest"], label
        assert all(x <= y for x, y in zip(costs, box)), label
    if "observed_peak" in outcome:
        assert costs[1:] == (outcome["observed_peak"], outcome["observed_work"]), label
        assert outcome["native_calls_total"] == 2*len(moves), label
    if outcome.get("reason") in ("work_cap", "peak_cap"):
        assert moves and any(x > y for x, y in zip(costs, box)), label
        earlier_lengths = [sum(map(len, state)) for state in history[:-1]]
        assert max(earlier_lengths) <= box[1] and sum(earlier_lengths) <= box[2], label
        assert outcome.get("prefix_replay", {}).get("states_digest") == digest(history), label
    return {"label": label, "atoms": len(moves), "costs": costs,
            "completed": bool(cert), "status": outcome["status"], "reason": outcome.get("reason"),
            "path_digest": digest([source, moves]), "history_digest": digest(history)}


def abstract_checks():
    vectors = list(itertools.product(range(1, 3), repeat=3)) + [(1, 1, 1)]
    pool = [{"atomic_length": a, "peak_total_length": b, "work": w, "moves": [index]}
            for index, (a, b, w) in enumerate(vectors)]
    boxes, stable, equal_ties = 0, 0, 0
    for mask in range(1 << len(pool)):
        archive = [cert for j, cert in enumerate(pool) if mask & (1 << j)]
        kept = retained(archive)
        assert retained(kept) == kept
        assert retained(list(reversed(archive))) == kept
        for box in itertools.product(range(4), repeat=3):
            assert selected(archive, box) == selected(kept, box)
            boxes += 1
        for cut in range(len(archive)+1):
            assert retained(archive) == retained(retained(archive[:cut])+archive[cut:])
            stable += 1
        if pool[0] in archive and pool[-1] in archive:
            assert pool[0] in kept and pool[-1] in kept
            equal_ties += 1
    return {"archives": 1 << len(pool), "cap_boxes": boxes,
            "incremental_updates": stable, "equal_cost_distinct_path_checks": equal_ties}


def run():
    design_path = ROOT/"theory281-ac-review-design.json"
    design = json.loads(design_path.read_text())
    assert design["pins"] == pins()
    panel = json.loads((ROOT/"theory281-ac.json").read_text())
    supplement = json.loads((ROOT/"theory281-ac-supplement.json").read_text())
    rows, archive_boxes = [], 0
    archives = []
    for case in panel["cases"]:
        source, box = case["source"], cap_box(case)
        for arm, outcome in case["arms"].items():
            attempts = outcome.get("attempts")
            if attempts is None:
                result = check_outcome(source, outcome, box, case["id"]+":"+arm)
                if result is not None: rows.append(result)
            else:
                for index, attempt in enumerate(attempts):
                    result = check_outcome(source, attempt["outcome"], box,
                        case["id"]+":"+arm+":"+str(index))
                    if result is not None: rows.append(result)
                assert outcome["native_calls_total"] == sum(attempt["outcome"]["native_calls_total"]
                                                            for attempt in attempts)
                complete = [attempt["outcome"]["certificate"] for attempt in attempts
                            if attempt["outcome"].get("certificate")]
                assert retained(complete) == outcome["pareto_certificates"]
                assert selected(complete, box) == outcome["certificate"]
                archives.append((case["id"], complete))
    for case in supplement["cases"]:
        outcome = case["full_box_result"]
        for index, attempt in enumerate(outcome["attempts"]):
            rows.append(check_outcome(case["source"], attempt["outcome"], (96, 96, 8192),
                                     "supplement:"+case["id"]+":"+str(index)))
        complete = [attempt["outcome"]["certificate"] for attempt in outcome["attempts"]
                    if attempt["outcome"].get("certificate")]
        assert retained(complete) == outcome["pareto_certificates"]
        assert selected(complete, cap_box(case)) == case["tight_selection"]
        archives.append(("supplement:"+case["id"], complete))
    for label, archive in archives:
        for cert in archive:
            a, b, w = vector(cert)
            for box in ((a,b,w), (max(0,a-1),b,w), (a,max(0,b-1),w), (a,b,max(0,w-1))):
                assert selected(archive, box) == selected(retained(archive), box), label
                archive_boxes += 1
    generic = [case for case in panel["cases"] if case["stratum"] == "generic"]
    generic_summary = {arm: {"solved": sum(bool(case["arms"][arm]["certificate"]) for case in generic),
                            "author_calls": sum(case["arms"][arm]["native_calls_total"] for case in generic)}
                       for arm in ("C2-single", "atom-min", "paid-pareto")}
    return {"schema": "Theory281ACIndependentReview-v1", "automatic_promotions": 0,
            "reviewer": "solid lane author; no AC author code or kernel imported",
            "design_sha256": hashlib.sha256(design_path.read_bytes()).hexdigest(),
            "pins": pins(), "abstract_checks": abstract_checks(), "replays": rows,
            "replay_occurrences": len(rows), "unique_source_paths": len({row["path_digest"] for row in rows}),
            "independent_native_steps": sum(row["atoms"] for row in rows),
            "completed_occurrences": sum(row["completed"] for row in rows),
            "native_archive_boxes": archive_boxes, "generic_summary": generic_summary,
            "search_reruns": 0, "failures": [],
            "scope": "new retained paths and stopped prefixes only; no discarded C2 search transitions replayed"}


if __name__ == "__main__":
    if sys.argv[1:] == ["--design"]:
        result = {"schema": "Theory281ACIndependentReviewDesign-v1", "pins": pins(),
                  "scope": "independent literal replay of new panel/supplement paths, finite Pareto proof stress",
                  "abstract_pool": "all eight positive {1,2}^3 vectors plus an equal-cost distinct path",
                  "archive_subsets": 512, "boxes_per_subset": 64,
                  "native_author_imports": 0, "search_reruns": 0, "automatic_promotions": 0}
    elif sys.argv[1:] == ["--run"]:
        result = run()
    else:
        raise SystemExit("Use --design or --run")
    print(json.dumps(result, indent=2, sort_keys=True))
