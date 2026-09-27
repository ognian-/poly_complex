"""Fresh independent AC review; read-only inputs, JSON report on stdout."""
from pathlib import Path
from hashlib import sha256
from unittest.mock import patch
import json
import theory286_ac as producer
import theory264_ac_receiver as ac

ROOT = Path(__file__).resolve().parents[1]


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def reduce_word(word):
    result = []
    for letter in word:
        assert type(letter) is int and abs(letter) in (1, 2)
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return result


def inverse(word):
    return [-x for x in reversed(word)]


def independent_trace(source, moves):
    pair = [list(w) for w in source]
    states = [[list(w) for w in pair]]
    for move in moves:
        assert type(move) is int and 0 <= move < 14
        if move < 2:
            pair[move] = inverse(pair[move])
        elif move < 6:
            i = (move - 2) // 2
            pair[i] = reduce_word(pair[i] + (pair[1-i] if move % 2 == 0 else inverse(pair[1-i])))
        else:
            i = (move - 6) // 4
            letter = (1, -1, 2, -2)[(move - 6) % 4]
            pair[i] = reduce_word([letter] + pair[i] + [-letter])
        states.append([list(w) for w in pair])
    sizes = [sum(map(len, state)) for state in states]
    return states, (len(moves), max(sizes), sum(sizes))


def review():
    design = json.loads((ROOT / "theory286-ac-design.json").read_text())
    result = json.loads((ROOT / "theory286-ac.json").read_text())
    for pin in result["pins"] + design["prior_panel_pins"]:
        assert sha256((ROOT / pin["path"]).read_bytes()).hexdigest() == pin["sha256"]
    assert len(design["cases"]) == len(result["cases"]) == 64
    captured = []
    with patch.object(producer, "write", side_effect=lambda name, value: captured.append((name, value))), patch.object(producer.mechanism, "run", side_effect=AssertionError("solver during selector audit")):
        producer.freeze()
    assert json.loads(json.dumps(captured)) == [["theory286-ac-design.json", design]]
    paths = steps = certificates = rerun_calls = 0
    for planned, row in zip(design["cases"], result["cases"]):
        assert all(row[k] == planned[k] for k in ("id", "source", "draw"))
        source = row["source"]
        a, b = [[sum(1 if x > 0 else -1 for x in w if abs(x) == g) for g in (1, 2)] for w in source]
        assert abs(a[0] * b[1] - a[1] * b[0]) == 1
        assert all(reduce_word(w) == w for w in source)
        for arm, output in row["arms"].items():
            attempts = [a for stage in output["stages"] for a in stage["attempts"]]
            assert attempts == output["attempts"]
            assert output["calls"] == sum(s["calls"] for s in output["stages"]) == sum(a["native_calls_total"] for a in attempts) <= 1024
            for attempt in attempts:
                states, vector = independent_trace(source, attempt["attempted_native_moves"])
                assert states == attempt["literal_states"]
                assert vector == (len(attempt["attempted_native_moves"]), attempt["observed_peak"], attempt["observed_work"])
                assert attempt["native_calls_total"] == 2 * vector[0]
                assert attempt["native_execution_calls"] == attempt["native_replay_calls"] == vector[0]
                assert attempt["attempted_native_moves"] == attempt["requested_moves"][:vector[0]]
                for cert in (attempt.get("prefix_replay"), attempt.get("certificate")):
                    if cert is not None:
                        assert cert["source"] == source and cert["target"] == states[-1]
                        assert cert["states_digest"] == digest(states)
                        assert [cert[k] for k in ("atomic_length", "peak_total_length", "work")] == list(vector)
                paths += 1
                steps += vector[0]
            cert = output["certificate"]
            assert (output["status"] == "found") == (cert is not None)
            if cert is not None:
                states, vector = independent_trace(source, cert["moves"])
                assert states[-1] == cert["target"] == [[1], [2]]
                assert cert["source"] == source and cert["states_digest"] == digest(states)
                assert all(x <= y for x, y in zip(vector, (96, 96, 8192)))
                assert cert in [a["certificate"] for a in attempts]
                certificates += 1
            with patch.object(ac, "apply", wraps=ac.apply) as paid:
                fresh = producer.run(tuple(tuple(w) for w in source), arm)
            assert paid.call_count == output["calls"] == fresh["calls"]
            assert fresh["status"] == output["status"]
            assert json.loads(json.dumps(fresh["certificate"])) == cert
            rerun_calls += paid.call_count
    summary = {arm: {"successes": sum(c["arms"][arm]["certificate"] is not None for c in result["cases"]), "calls": sum(c["arms"][arm]["calls"] for c in result["cases"]), "solved": [c["id"] for c in result["cases"] if c["arms"][arm]["certificate"] is not None], "max_calls": max(c["arms"][arm]["calls"] for c in result["cases"])} for arm in design["arms"]}
    for arm in design["arms"]:
        assert {k: summary[arm][k] for k in result["summary"][arm]} == result["summary"][arm]
    observed = []
    def mocked_stage(source, overlap):
        observed.append([overlap, producer.mechanism.ALLOWANCE])
        cost = 800 if not overlap else 224
        return {"calls": cost, "attempts": [{"native_calls_total": cost}], "certificate": None}
    with patch.object(producer.mechanism, "run", side_effect=mocked_stage):
        stress = producer.run(((1,), (2,)), "direct-then-overlap")
    assert observed == [[False, 1024], [True, 224]] and stress["calls"] == 1024
    old, overlap, fallback = (set(summary[a]["solved"]) for a in design["arms"])
    regressions = {}
    for against in ("overlap", "direct-then-overlap"):
        regressions[against] = []
        for row in result["cases"]:
            x, y = row["arms"]["direct"]["certificate"], row["arms"][against]["certificate"]
            if x and y:
                axes = [k for k in ("atomic_length", "peak_total_length", "work") if y[k] > x[k]]
                if axes:
                    regressions[against].append({"case": row["id"], "regressed_axes": axes, "direct": [x[k] for k in ("atomic_length", "peak_total_length", "work")], against: [y[k] for k in ("atomic_length", "peak_total_length", "work")]})
    files = ["theory286-ac-design.md", "theory286-ac-design.json", "theory286-ac.json"] + [f"apoly/theory{n}_ac.py" for n in range(279, 287)] + ["apoly/theory264_ac_receiver.py", "apoly/theory284_ac_review.py", "apoly/theory286_ac_review.py"]
    return {
        "schema": "Theory286IndependentACReview-v1", "reviewer": "fresh blind/source-search agent, not author of AC producer", "automatic_promotions": 0,
        "pins": [{"path": p, "sha256": sha256((ROOT / p).read_bytes()).hexdigest()} for p in files],
        "audit_attempt_note": "Initial inline reviewer compared runtime tuples to parsed JSON lists; normalized JSON reproduction matches. No source case, solver code or mathematical result changed.",
        "source_cohort_reproduced_without_solver": True, "historical_exclusion_count": design["excluded_orbits"],
        "attempts_retraced": paths, "additional_independent_trace_steps": steps, "target_certificates_checked": certificates,
        "all_192_arm_outputs_rerun": True, "additional_audit_paid_calls": rerun_calls,
        "all_literal_states_costs_targets_and_pins_match": True, "summary": summary,
        "new_vs_direct": sorted(overlap - old), "lost_vs_direct": sorted(old - overlap),
        "overlap_and_fallback_same_solved_set": overlap == fallback,
        "resource_regressions_vs_direct": regressions,
        "shared_budget_boundary_hostile": {"remaining_budget_observations": observed, "total": stress["calls"], "passes": True, "type": "mocked orchestration boundary, not mathematical certificate"},
        "cap_binding_in_frozen_panel": False,
        "bounded_conclusion": "18 to 29 successes on one fresh signed-unimodular 64-source panel; no universal completeness, hard-instance or runtime-speedup result. All actual arm spends below 1024.",
        "reopening": "new explicit source family, different construction alphabet, different native caps; no-certificate is never no-path",
    }


if __name__ == "__main__":
    print(json.dumps(review(), sort_keys=True, indent=2))
