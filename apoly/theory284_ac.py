"""Paid literal relator-row prefixes before the fixed depth-two all-helper compiler."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import time
from unittest.mock import patch

import theory264_ac_receiver as ac
import theory279_ac as cyclic
import theory281_ac as paid
import theory282_ac as bounds
import theory283_ac as helper
import test_theory270_ac_independent as independent

ROOT = Path(__file__).resolve().parents[1]
DESIGN = ROOT / "theory284-ac-design.json"
BASELINE = "98e56028ecf097520d1746e9d0a3da106a7d81a4"
SALT = "theory284-paid-row-prefix-v1:"
ARMS = ("depth2-all", "paid-row-prefix2")
ALLOWANCE = 4096
BOXES = {"wide": ac.Limits(96, 96, 8192), "tight": ac.Limits(96, 24, 160)}


def prefixes():
    return tuple((a,) for a in (2, 3, 4, 5)) + tuple(
        (a, b) for a in (2, 3, 4, 5) for b in (2, 3, 4, 5)
        if b != ac.inverse_move(a))


def paid_path(source, moves, *, limits, allowance, target=None, phase="completion"):
    """Literal execution plus full observed-prefix replay, including violations."""
    ac.replay(source, (), limits=limits)
    moves = tuple(moves)
    for move in moves:
        ac.decode(move, ac.ORDINARY)
    if type(allowance) is not int or allowance < 2*len(moves):
        raise ac.GuardError("complete execution-plus-replay reserve required")
    meter = cyclic.Emitter(source, limits, allowance)
    reason = None
    try:
        for move in moves:
            meter.emit(ac.decode(move, ac.ORDINARY), phase)
    except cyclic.Halt as error:
        reason = str(error)
    observed = ac.Limits(len(meter.moves), meter.peak, meter.work)
    replay = ac.replay(source, meter.moves, limits=observed)
    assert replay.states_digest == ac.digest(meter.states)
    complete = reason is None and len(meter.moves) == len(moves)
    if complete and target is not None and replay.target != target:
        raise AssertionError("compiled literal target mismatch")
    return {"status": "completed" if complete else "bounded_stop", "reason": reason,
        "requested_moves": moves, "attempted_native_moves": meter.moves,
        "literal_states": meter.states, "phases": meter.phases,
        "certificate": asdict(replay) if complete and target is not None else None,
        "prefix_replay": asdict(replay), "observed_peak": meter.peak,
        "observed_work": meter.work, "native_execution_calls": len(meter.moves),
        "native_replay_calls": len(meter.moves), "native_calls_total": 2*len(meter.moves),
        "automatic_promotions": 0}


def candidate(source, prefix, acquired, tail):
    full = tuple(prefix) + tuple(tail["native_path"])
    return {"candidate_id": ac.digest((source, prefix, tail["candidate_id"])),
        "row_prefix": tuple(prefix), "acquired_state": acquired,
        "tail": tail, "native_path": full, "predicted_exact_atoms": len(full),
        "phases": ["paid-row-prefix"]*len(prefix) + list(tail["phases"])}


def rank(c):
    return (c["predicted_exact_atoms"], len(c["row_prefix"]), c["row_prefix"],
            helper.candidate_rank(c["tail"]))


def portfolio(source, *, arm="paid-row-prefix2", limits=BOXES["wide"],
              allowance=ALLOWANCE, target=ac.TARGET, prune=True):
    if arm not in ARMS or type(prune) is not bool:
        raise ac.GuardError("unknown arm or nonliteral pruning flag")
    if target != ac.TARGET:
        raise ac.GuardError("literal positive ordered target required")
    if type(allowance) is not int or allowance < 0:
        raise ac.GuardError("literal nonnegative allowance required")
    ac.replay(source, (), limits=limits)
    acquisitions, proposals, attempts, decisions, completed = [], [], [], [], []
    symbolic, used, abstract_steps = {}, 0, 0
    if abs(bounds.determinant(source)) != 1:
        return {"status": "guard_rejected", "reason": "non-unimodular abelianization",
            "certificate": None, "acquisitions": [], "candidates": [], "attempts": [],
            "decisions": [], "pareto_certificates": [], "native_calls_total": 0,
            "acquisition_calls": 0, "completion_calls": 0, "symbolic": {},
            "abstract_steps": 0, "enumeration_complete_under_box": True,
            "automatic_promotions": 0}
    for prefix in ((),) + (prefixes() if arm == "paid-row-prefix2" else ()):
        endpoint = source
        entry = {"prefix": prefix}
        if prefix:
            if 2*len(prefix) > allowance-used:
                acquisitions.append({**entry, "status": "insufficient_acquisition_reserve"})
                continue
            outcome = paid_path(source, prefix, limits=limits, allowance=allowance-used,
                                phase="paid-row-acquisition")
            used += outcome["native_calls_total"]
            entry.update(status=outcome["status"], outcome=outcome)
            if outcome["status"] != "completed":
                acquisitions.append(entry)
                continue
            endpoint = tuple(tuple(w) for w in outcome["prefix_replay"]["target"])
        proposal = helper.propose(endpoint, depth=2, all_helpers=True)
        for key, value in proposal["non_native"].items():
            symbolic[key] = symbolic.get(key, 0) + value
        entry.update(status="acquired" if prefix else "literal-source", endpoint=endpoint,
                     tail_candidates=len(proposal["candidates"]), reason=proposal["reason"])
        acquisitions.append(entry)
        proposals.extend(candidate(source, prefix, endpoint, tail) for tail in proposal["candidates"])
    acquisition_calls = used
    for c in sorted(proposals, key=rank):
        decision = {"candidate_id": c["candidate_id"]}
        atoms = c["predicted_exact_atoms"]
        if atoms > limits.max_path_length:
            decisions.append({**decision, "reason": "exact_atom_cap", "exact_atoms": atoms})
            continue
        if prune:
            bound = bounds.lower_bound(source, c["native_path"])
            abstract_steps += atoms
            decision.update(bound_vector=paid.vector(bound), bound_trace_sha256=ac.digest(bound["trace"]))
            reason = bounds.pruning_reason(bound, completed, limits)
            if reason is not None:
                decisions.append({**decision, **reason})
                continue
        if 2*atoms > allowance-used:
            decisions.append({**decision, "reason": "insufficient_complete_replay_reserve"})
            continue
        outcome = paid_path(source, c["native_path"], limits=limits,
                            allowance=allowance-used, target=ac.TARGET)
        attempts.append({"candidate_id": c["candidate_id"], "outcome": outcome})
        decisions.append({**decision, "reason": "paid_attempt", "attempt_index": len(attempts)-1,
                          "calls_before": used, "calls_after": used+outcome["native_calls_total"]})
        used += outcome["native_calls_total"]
        if outcome["certificate"]:
            completed.append(outcome["certificate"])
    frontier = paid.frontier(completed)
    chosen = paid.choose(frontier, limits)
    return {"status": "found" if chosen else "bounded_no_certificate", "certificate": chosen,
        "acquisitions": acquisitions, "candidates": proposals, "attempts": attempts,
        "decisions": decisions, "pareto_certificates": frontier,
        "native_calls_total": used, "acquisition_calls": acquisition_calls,
        "completion_calls": used-acquisition_calls, "symbolic": symbolic,
        "abstract_steps": abstract_steps,
        "enumeration_complete_under_box": not any(
            r["status"] == "insufficient_acquisition_reserve" for r in acquisitions) and not any(
            d["reason"] == "insufficient_complete_replay_reserve" for d in decisions),
        "automatic_promotions": 0}


def hashed_word(length, label):
    word, block = [], 0
    while len(word) < length:
        raw = hashlib.sha256((SALT+label+":"+str(block)).encode()).digest()
        block += 1
        for byte in raw:
            allowed = tuple(a for a in (1, -1, 2, -2) if not word or a != -word[-1])
            if byte >= 256-256 % len(allowed):
                continue
            word.append(allowed[byte % len(allowed)])
            if len(word) == length:
                break
    return tuple(word)


def select_cases():
    excluded, names = paid.historical_orbits()
    for name in ("theory281-ac-design.json", "theory282-ac-design.json", "theory283-ac-design.json"):
        names.append(name)
        for row in json.loads((ROOT/name).read_text())["cases"]:
            excluded.add(cyclic.signed_key(tuple(tuple(w) for w in row["source"])))
    cases, seen, counts = [], set(), {}
    for lengths in ((5, 6), (7, 8), (9, 10), (11, 12)):
        draw = accepted = det_reject = orbit_reject = 0
        while accepted < 6:
            label = str(lengths)+":"+str(draw)
            source = tuple(hashed_word(n, label+":"+str(i)) for i, n in enumerate(lengths))
            draw += 1
            det = bounds.determinant(source)
            if abs(det) != 1:
                det_reject += 1
                continue
            key = cyclic.signed_key(source)
            if key in excluded or key in seen:
                orbit_reject += 1
                continue
            seen.add(key)
            cases.append({"id": f"row-{lengths[0]}-{accepted}", "source": source,
                "row_lengths": lengths, "determinant": det, "draw_index": draw-1,
                "signed_orbit_key": key})
            accepted += 1
        counts[str(lengths)] = {"draws": draw, "accepted": accepted,
            "determinant_rejections": det_reject, "orbit_rejections": orbit_reject}
    return cases, counts, names


def freeze():
    with patch.object(ac, "apply", side_effect=AssertionError("native before freeze")), \
         patch.object(helper, "propose", side_effect=AssertionError("proposal before freeze")), \
         patch.object(helper, "recognize_all", side_effect=AssertionError("recognition before freeze")), \
         patch.object(cyclic, "recognize", side_effect=AssertionError("recognition before freeze")), \
         patch.object(bounds, "lower_bound", side_effect=AssertionError("bound before freeze")):
        cases, counts, names = select_cases()
    names += ["theory284-ac-design.md", "apoly/theory284_ac.py", "apoly/test_theory284_ac.py",
        "apoly/theory283_ac.py", "apoly/theory282_ac.py", "apoly/theory281_ac.py",
        "apoly/theory280_ac.py", "apoly/theory279_ac.py", "apoly/theory264_ac_receiver.py",
        "apoly/test_theory270_ac_independent.py", "apoly/theory270_ac.py", "apoly/theory271_ac.py",
        "apoly/theory272_ac.py", "apoly/theory273_ac.py", "apoly/presentation_residual_core.py"]
    helper.install(DESIGN, {"schema": "Theory284ACProspectiveDesign-v1", "baseline": BASELINE,
        "salt": SALT, "cases": cases, "draw_counts": counts, "arms": ARMS,
        "allowance": ALLOWANCE, "boxes": {k: asdict(v) for k, v in BOXES.items()},
        "prefixes": prefixes(), "coordinate_depth": 2, "all_helpers": True,
        "native_calls_before_freeze": 0, "recognizer_calls_before_freeze": 0,
        "pins": {name: cyclic.sha(ROOT/name) for name in names}, "automatic_promotions": 0})
    return {"design_sha256": cyclic.sha(DESIGN), "cases": len(cases), "draw_counts": counts}


def audit_outcome(source, outcome):
    audited, calls = [], 0
    records = [("acquisition", r["outcome"]) for r in outcome["acquisitions"] if "outcome" in r]
    records += [("completion", r["outcome"]) for r in outcome["attempts"]]
    for kind, row in records:
        trace = independent.independent_trace(source, row["attempted_native_moves"])
        assert ac.digest(trace["states"]) == ac.digest(row["literal_states"])
        assert trace["work"] == row["observed_work"]
        assert trace["peak_total_length"] == row["observed_peak"]
        assert row["native_calls_total"] == 2*trace["atomic_length"]
        if row["certificate"]:
            assert trace["target"] == ac.TARGET
            assert paid.vector(trace) == paid.vector(row["certificate"])
        calls += trace["atomic_length"]
        audited.append({"kind": kind, "states_digest": ac.digest(trace["states"]),
                        "native_calls": trace["atomic_length"]})
    return {"records": audited, "native_calls": calls}


def run():
    import unittest
    import test_theory284_ac as tests
    design = json.loads(DESIGN.read_text())
    for name, digest in design["pins"].items():
        assert cyclic.sha(ROOT/name) == digest, "changed frozen dependency: "+name
    index = 1
    while (ROOT/f"theory284-ac-attempt-{index:03d}.json").exists():
        index += 1
    record = {"schema": "Theory284ACExperiment-v1", "status": "started", "cases": [],
        "design_sha256": cyclic.sha(DESIGN), "automatic_promotions": 0}
    start = time.perf_counter()
    try:
        with patch.object(ac, "apply", wraps=ac.apply) as author, \
             patch.object(independent, "independent_step", wraps=independent.independent_step) as external:
            result = unittest.TextTestRunner(verbosity=1).run(unittest.defaultTestLoader.loadTestsFromTestCase(tests.PrefixTests))
        record["tests"] = {"run": result.testsRun, "errors": len(result.errors),
            "failures": len(result.failures), "author_native_calls": author.call_count,
            "independent_native_calls": external.call_count}
        assert result.wasSuccessful()
        for number, case in enumerate(design["cases"]):
            source = tuple(tuple(w) for w in case["source"])
            row, registry = {**case, "comparisons": []}, {}
            for box_index, (box, limits) in enumerate(BOXES.items()):
                comparison = {"box": box, "limits": asdict(limits), "arms": {}}
                turn = (number+box_index) % 2
                for arm in ARMS[turn:]+ARMS[:turn]:
                    with patch.object(ac, "apply", wraps=ac.apply) as counted:
                        outcome = portfolio(source, arm=arm, limits=limits)
                    assert counted.call_count == outcome["native_calls_total"] <= ALLOWANCE
                    proposals = outcome.pop("candidates")
                    outcome["candidate_ids"] = [c["candidate_id"] for c in proposals]
                    for c in proposals:
                        key = c["candidate_id"]
                        if key in registry:
                            assert ac.digest(registry[key]) == ac.digest(c)
                        registry[key] = c
                    comparison["arms"][arm] = outcome
                assert set(comparison["arms"][ARMS[0]]["candidate_ids"]) <= set(comparison["arms"][ARMS[1]]["candidate_ids"])
                row["comparisons"].append(comparison)
                print(json.dumps({"case": case["id"], "box": box,
                    "found": {a: bool(comparison["arms"][a]["certificate"]) for a in ARMS},
                    "calls": {a: comparison["arms"][a]["native_calls_total"] for a in ARMS}}), flush=True)
            # External replay is deliberately after all source arm/box decisions.
            with patch.object(independent, "independent_step", wraps=independent.independent_step) as external:
                for comparison in row["comparisons"]:
                    for outcome in comparison["arms"].values():
                        outcome["attempt_audits"] = audit_outcome(source, outcome)
                row["proposal_audits"] = helper.audit_registry(source, registry)
            row["external_native_calls"] = external.call_count
            row["candidate_registry"] = registry
            record["cases"].append(row)
        totals = {}
        for box in BOXES:
            totals[box] = {}
            for arm in ARMS:
                outcomes = [c["arms"][arm] for r in record["cases"] for c in r["comparisons"] if c["box"] == box]
                totals[box][arm] = {"sources": len(outcomes),
                    "found": sum(bool(o["certificate"]) for o in outcomes),
                    "source_exposure": sum(bool(o["candidate_ids"]) for o in outcomes),
                    "candidate_occurrences": sum(len(o["candidate_ids"]) for o in outcomes),
                    "native_calls": sum(o["native_calls_total"] for o in outcomes),
                    "acquisition_calls": sum(o["acquisition_calls"] for o in outcomes),
                    "completion_calls": sum(o["completion_calls"] for o in outcomes),
                    "complete_family": sum(o["enumeration_complete_under_box"] for o in outcomes),
                    "dead_end_acquisitions": sum(r["status"] == "acquired" and not r["tail_candidates"] for o in outcomes for r in o["acquisitions"])}
        record.update(status="completed", totals=totals,
            external_native_calls=sum(r["external_native_calls"] for r in record["cases"]))
    except Exception as error:
        record.update(status="failed", failure={"class": type(error).__name__, "message": str(error)})
        raise
    finally:
        record["elapsed_seconds"] = time.perf_counter()-start
        helper.install(ROOT/f"theory284-ac-attempt-{index:03d}.json", record)
    helper.install(ROOT/"theory284-ac.json", record)
    return record["totals"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("freeze", "run"))
    args = parser.parse_args()
    print(json.dumps(freeze() if args.mode == "freeze" else run(), sort_keys=True))
