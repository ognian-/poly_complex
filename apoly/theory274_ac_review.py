"""Read-only independent selection, ledger and positive-certificate AC audit.

No author module is imported and no search is run. Native calls below replay
only the frozen returned certificates; they are additional reviewer work.
"""
from __future__ import annotations

import hashlib
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GROUP = tuple((p, e) for p in ((0, 1), (1, 0)) for e in itertools.product((1, -1), repeat=2))
TARGET = ((1,), (2,))


def packed(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def action(state, element):
    p, e = element
    images = {p[i] + 1: e[i] * (i + 1) for i in range(2)}
    rows = []
    for i in range(2):
        w = tuple(images[abs(a)] * (1 if a > 0 else -1) for a in state[p[i]])
        rows.append(w if e[i] == 1 else tuple(-a for a in reversed(w)))
    return tuple(rows)


def orbit(state):
    return min(action(state, g) for g in GROUP)


def reduce_word(word):
    word = tuple(word)
    while True:
        position = next((i for i in range(len(word) - 1) if word[i] == -word[i + 1]), None)
        if position is None:
            return word
        word = word[:position] + word[position + 2:]


def step(state, move):
    rows = list(state)
    if move < 2:
        rows[move] = tuple(-a for a in reversed(rows[move]))
    elif move < 6:
        i = (move - 2) // 2
        other = rows[1 - i]
        if move % 2:
            other = tuple(-a for a in reversed(other))
        rows[i] = reduce_word(rows[i] + other)
    else:
        assert 6 <= move < 14
        i = (move - 6) // 4
        a = (1, -1, 2, -2)[(move - 6) % 4]
        rows[i] = reduce_word((a,) + rows[i] + (-a,))
    return tuple(rows)


def audit():
    design = json.loads((ROOT / "theory274-ac-design.json").read_text())
    data = json.loads((ROOT / "theory274-ac.json").read_text())
    assert data == json.loads((ROOT / "theory274-ac-attempt-001.json").read_text())
    assert hashlib.sha256((ROOT / "theory274-ac-design.json").read_bytes()).hexdigest() == data["freeze_sha256"]
    for name, digest in design["pins"].items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    excluded = set()

    def collect(value):
        if isinstance(value, dict):
            source = value.get("source")
            if (isinstance(source, list) and len(source) == 2
                    and all(isinstance(w, list) for w in source)
                    and all(type(a) is int and abs(a) in (1, 2) for w in source for a in w)):
                excluded.add(orbit(tuple(tuple(w) for w in source)))
            for child in value.values():
                collect(child)
        elif isinstance(value, list):
            for child in value:
                collect(child)

    for n in range(265, 274):
        collect(json.loads((ROOT / f"theory{n}-ac-freeze.json").read_text()))
    assert sorted(excluded) == [tuple(tuple(w) for w in x) for x in design["excluded_signed_orbits"]]
    words = {0: [()]}
    for n in range(1, 9):
        words[n] = [w + (a,) for w in words[n - 1] for a in (1, -1, 2, -2)
                    if not w or a != -w[-1]]
    candidates, raw = [], 0
    for width in range(9):
        for source in itertools.product(words[width], words[8 - width]):
            exponent = [[sum((1 if a > 0 else -1) for a in w if abs(a) == g)
                         for g in (1, 2)] for w in source]
            if abs(exponent[0][0] * exponent[1][1] - exponent[0][1] * exponent[1][0]) != 1:
                continue
            raw += 1
            key = orbit(source)
            if key not in excluded:
                digest = hashlib.sha256(design["salt"].encode() + packed(source)).hexdigest()
                candidates.append((digest, source, key))
    chosen, seen = [], set()
    for digest, source, key in sorted(candidates):
        if key not in seen:
            chosen.append((digest, source, key))
            seen.add(key)
        if len(chosen) == 8:
            break
    for (digest, source, key), frozen in zip(chosen, design["cases"]):
        assert digest == frozen["selection_hash"]
        assert source == tuple(tuple(w) for w in frozen["source"])
        assert key == tuple(tuple(w) for w in frozen["signed_orbit_key"])
    assert raw == design["raw_unimodular_sources"]
    assert len({x[2] for x in candidates}) == design["eligible_signed_orbits"]
    calls = certificates = workers = 0
    totals = {arm: dict(native=0, audit=0, fresh_native=0, fresh_found=0, workers=0)
              for arm in design["arms"]}
    for row in data["cases"]:
        source = tuple(tuple(w) for w in row["source"])
        for arm, outcome in row["arms"].items():
            assert outcome["native_calls_total"] == outcome["instrumented_author_native_calls"]
            assert outcome["native_calls_total"] == sum(outcome["native_calls"].values()) <= 4096
            assert outcome["unused_allowance"] + outcome["native_calls_total"] == 4096
            assert outcome["native_calls_total"] == sum(w["native_calls_total"] for w in outcome["workers"])
            audit_rows = {x["worker_index"]: x for x in row["audit"][arm]["worker_certificates"]}
            local_audit = 0
            spent = 0
            for index, w in enumerate(outcome["workers"]):
                workers += 1
                assert w["native_calls_total"] == sum(w["native_calls"].values()) <= w["allocation"]
                assert w["unused_allowance"] + w["native_calls_total"] == w["allocation"]
                if arm == "C2-success-adaptive":
                    expected = min(512, 4096 - spent) if index < 2 else 4096 - spent
                    assert w["allocation"] == expected
                    if index < 2:
                        assert w["element"] == [[[0, 1], [1, 1]], [[1, 0], [1, 1]]][index]
                    else:
                        eligible = [g for g in GROUP if -1 in g[1]]
                        selected = min(eligible, key=lambda g: (g[1].count(-1), action(source, g), g))
                        assert tuple(tuple(x) for x in w["element"]) == selected
                spent += w["native_calls_total"]
                q = w["negative_rows"]
                assert w["boundary_atom_cost"] == 2 * q
                assert w["boundary_work_cost"] == q * (sum(map(len, source)) + 2)
                if w["interior_limits"] is not None:
                    assert w["interior_limits"] == dict(max_path_length=7 - 2*q,
                                                         max_total_relator_length=10,
                                                         max_work=58-q*(sum(map(len, source))+2))
                if w["literal_certificate"] is None:
                    assert index not in audit_rows
                    continue
                if arm == "C2-success-adaptive":
                    assert index == len(outcome["workers"]) - 1
                moved = action(source, w["element"])
                assert moved == tuple(tuple(x) for x in w["transformed_source"])
                for kind, start, cert in (("interior", moved, w["interior_result"]["certificate"]),
                                          ("literal_lift", source, w["literal_certificate"])):
                    states = [start]
                    for move in cert["moves"]:
                        states.append(step(states[-1], move))
                        calls += 1
                        local_audit += 1
                    certificates += 1
                    assert states[-1] == TARGET
                    lengths = [sum(map(len, x)) for x in states]
                    assert (len(cert["moves"]), max(lengths), sum(lengths)) == (
                        cert["atomic_length"], cert["peak_total_length"], cert["work"])
                    assert hashlib.sha256(packed(states)).hexdigest() == cert["states_digest"]
                    assert json.loads(json.dumps(states)) == audit_rows[index][kind]["full_trace"]["states"]
                inner, outer = w["interior_result"]["certificate"], w["literal_certificate"]
                assert outer["atomic_length"] == inner["atomic_length"] + 2*q
                assert outer["peak_total_length"] == inner["peak_total_length"] <= 10
                assert outer["work"] == inner["work"] + w["boundary_work_cost"] <= 58
                assert outer["atomic_length"] <= 7
            assert local_audit == row["audit"][arm]["inherited_independent_native_calls"]
            total = totals[arm]
            total["native"] += outcome["native_calls_total"]
            total["audit"] += local_audit
            total["workers"] += len(outcome["workers"])
            if row["fresh"]:
                total["fresh_native"] += outcome["native_calls_total"]
                total["fresh_found"] += outcome["status"] == "found"
    for arm, total in totals.items():
        stored = data["totals"][arm]
        for a, b in (("native", "all_native_calls"), ("audit", "independent_replay_calls"),
                     ("workers", "all_worker_invocations"), ("fresh_native", "fresh_native_calls"),
                     ("fresh_found", "fresh_found")):
            assert total[a] == stored[b]
    return {"all_checks_pass": True, "frozen_pins_checked": len(design["pins"]),
            "raw_sources": raw, "excluded_orbits": len(excluded),
            "eligible_orbits": len({x[2] for x in candidates}), "selected_orbits": len(chosen),
            "workers_checked": workers, "certificate_histories_replayed": certificates,
            "additional_reviewer_native_replay_calls": calls,
            "native_searches": 0, "author_module_imports": 0, "totals": totals,
            "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
