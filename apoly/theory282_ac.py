"""Certified abstract length bounds for paid finite AC Pareto portfolios.

No native transition is used to compute a bound. Native realizations remain
the inherited fully paid Theory281 paths. Advisory; automatic_promotions=0.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import itertools
import json
from pathlib import Path
import time
from unittest.mock import patch

import theory264_ac_receiver as ac
import theory279_ac as cyclic
import theory280_ac as producer
import theory281_ac as paid
import test_theory270_ac_independent as independent

ROOT = Path(__file__).resolve().parents[1]
DESIGN = ROOT / "theory282-ac-design.json"
BASELINE = "da1eb8ff9"
SALT = "theory282-unimodular-abstract-v1:"
ALLOWANCE = 4096
ARMS = ("paid-pareto", "abstract-pruned")
BOXES = {"wide": ac.Limits(96, 96, 8192), "tight": ac.Limits(96, 24, 160)}


def matrix(source):
    return tuple(tuple(cyclic.exponent(w, g) for g in (1, 2)) for w in source)


def determinant(source):
    a, b = matrix(source)
    return a[0]*b[1]-a[1]*b[0]


def cyclic_length(word):
    cut = 0
    while 2*cut+1 < len(word) and word[cut] == -word[-cut-1]:
        cut += 1
    return len(word)-2*cut


def lower_bound(source, moves):
    """Sound per-state row intervals for any ordinary literal14 path.

    The exact abelian trace is an obstruction/bound only, never realization.
    No endpoint assumption or unimodularity is needed for this function.
    """
    ac.validate_state(source, ac.ORDINARY)
    moves = tuple(moves)
    rows = list(matrix(source))
    lower = list(map(len, source)); upper = lower.copy()
    core = [cyclic_length(w) for w in source]
    trace = []
    def record():
        trace.append({"matrix": tuple(rows), "lower": tuple(lower),
                      "upper": tuple(upper), "cyclic_floor": tuple(core),
                      "total_lower": sum(lower)})
    record()
    for move_id in moves:
        move = ac.decode(move_id, ac.ORDINARY)
        i = move.i
        if move.kind == "invert":
            rows[i] = tuple(-a for a in rows[i])
        elif move.kind == "conjugate":
            lower[i] = max(core[i], lower[i]-2)
            upper[i] += 2
        elif move.kind == "multiply":
            j = move.j
            rows[i] = tuple(a+move.sign*b for a, b in zip(rows[i], rows[j]))
            norm = sum(map(abs, rows[i]))
            lower[i] = max(norm, lower[i]-upper[j], lower[j]-upper[i])
            upper[i] += upper[j]
            core[i] = norm
        norm = sum(map(abs, rows[i]))
        lower[i] = max(lower[i], norm)
        lower[i] += (norm-lower[i]) % 2
        assert 0 <= lower[i] <= upper[i]
        record()
    totals = [r["total_lower"] for r in trace]
    return {"atomic_length": len(moves), "peak_total_length": max(totals),
            "work": sum(totals), "trace": trace, "abstract_steps": len(moves),
            "source_letter_visits": 3*sum(map(len, source)),
            "native_calls": 0, "authority": "certified-lower-bound-not-certificate"}


def pruning_reason(bound, completed, limits):
    """Only verified, same-source/target completions may be supplied internally."""
    if bound["atomic_length"] > limits.max_path_length:
        return {"reason": "exact_atom_cap"}
    if bound["peak_total_length"] > limits.max_total_relator_length:
        return {"reason": "certified_peak_lower_bound"}
    if bound["work"] > limits.max_work:
        return {"reason": "certified_work_lower_bound"}
    for certificate in sorted(completed, key=paid.rank):
        if paid.dominates(certificate, bound):
            return {"reason": "certified_strict_dominance",
                    "dominator_moves": certificate["moves"],
                    "dominator_vector": paid.vector(certificate)}
    return None


def portfolio(source, *, limits=BOXES["wide"], allowance=ALLOWANCE, depth=2,
              target=ac.TARGET):
    if target != ac.TARGET:
        raise ac.GuardError("literal positive ordered target required")
    if type(allowance) is not int or allowance < 0:
        raise ac.GuardError("literal nonnegative allowance required")
    ac.replay(source, (), limits=limits)
    proposal = producer.propose(source, depth=depth)
    candidates = sorted(proposal["candidates"], key=lambda c: (
        c["predicted_exact_atoms"], len(c["basis_path"]), c["basis_path"], c["native_path"]))
    attempts, skipped, completed, bounds = [], [], [], []
    used = 0
    for candidate in candidates:
        bound = lower_bound(source, candidate["native_path"])
        bounds.append({"basis_path": candidate["basis_path"], "bound": bound})
        reason = pruning_reason(bound, completed, limits)
        if reason is not None:
            skipped.append({"basis_path": candidate["basis_path"],
                            "native_path": candidate["native_path"], **reason})
            continue
        if 2*candidate["predicted_exact_atoms"] > allowance-used:
            skipped.append({"basis_path": candidate["basis_path"],
                            "native_path": candidate["native_path"],
                            "reason": "insufficient_complete_replay_reserve"})
            continue
        outcome = paid.paid_execute(source, candidate, limits=limits, allowance=allowance-used)
        attempts.append({"basis_path": candidate["basis_path"], "outcome": outcome})
        used += outcome["native_calls_total"]
        if outcome["certificate"]:
            completed.append(outcome["certificate"])
    retained = paid.frontier(completed)
    selected = paid.choose(retained, limits)
    return {"status": "found" if selected else ("guard_rejected" if not candidates else "bounded_stop"),
            "certificate": selected, "proposal": proposal, "attempts": attempts,
            "skipped": skipped, "bounds": bounds, "pareto_certificates": retained,
            "completed_proposals": len(completed), "native_calls_total": used,
            "abstract_steps": sum(r["bound"]["abstract_steps"] for r in bounds),
            "enumeration_complete_under_box": not any(r["reason"] == "insufficient_complete_replay_reserve" for r in skipped),
            "automatic_promotions": 0}


def hashed_word(length, label):
    out, block = [], 0
    while len(out) < length:
        raw = hashlib.sha256((SALT+label+":"+str(block)).encode()).digest()
        block += 1
        for byte in raw:
            allowed = tuple(a for a in (1, -1, 2, -2) if not out or a != -out[-1])
            if byte >= 256-256 % len(allowed):
                continue
            out.append(allowed[byte % len(allowed)])
            if len(out) == length:
                break
    return tuple(out)


def select_cases():
    excluded, names = paid.historical_orbits()
    extra = "theory281-ac-design.json"
    for case in json.loads((ROOT/extra).read_text())["cases"]:
        excluded.add(cyclic.signed_key(tuple(tuple(w) for w in case["source"])))
    names = names+[extra]
    cases, seen, counts = [], set(), {}
    for lengths in ((5, 6), (7, 8), (9, 10), (11, 12)):
        draw = accepted = nonunimodular = repeated = 0
        while accepted < 12:
            label = str(lengths)+":"+str(draw)
            source = tuple(hashed_word(n, label+":"+str(i)) for i, n in enumerate(lengths))
            draw += 1
            det = determinant(source)
            if abs(det) != 1:
                nonunimodular += 1
                continue
            key = cyclic.signed_key(source)
            if key in excluded or key in seen:
                repeated += 1
                continue
            seen.add(key)
            cases.append({"id": f"unimodular-{lengths[0]}-{accepted}",
                          "stratum": "prospective-unimodular", "source": source,
                          "row_lengths": lengths, "determinant": det,
                          "draw_index": draw-1, "signed_orbit_key": key})
            accepted += 1
        counts[str(lengths)] = {"draws": draw, "selected": accepted,
                              "nonunimodular_rejections": nonunimodular, "orbit_rejections": repeated}
    historical = json.loads((ROOT/extra).read_text())["cases"]
    controls = [c for c in historical if c["stratum"].startswith("historical")]
    return cases+controls, counts, names


def freeze():
    with patch.object(ac, "apply", side_effect=AssertionError("native before freeze")), \
         patch.object(producer, "propose", side_effect=AssertionError("proposal before freeze")), \
         patch.object(cyclic, "recognize", side_effect=AssertionError("recognition before freeze")), \
         patch(__name__+".lower_bound", side_effect=AssertionError("bound outcome before freeze")):
        cases, counts, names = select_cases()
    dependencies = names+["theory282-ac-design.md", "apoly/theory282_ac.py",
        "apoly/test_theory282_ac.py", "apoly/theory281_ac.py", "apoly/theory280_ac.py",
        "apoly/theory279_ac.py", "apoly/theory264_ac_receiver.py", "apoly/theory270_ac.py",
        "apoly/theory271_ac.py", "apoly/theory272_ac.py", "apoly/theory273_ac.py",
        "apoly/test_theory270_ac_independent.py", "apoly/presentation_residual_core.py"]
    value = {"schema": "Theory282ACDesign-v1", "baseline": BASELINE,
             "salt": SALT, "cases": cases, "draw_counts": counts,
             "arms": ARMS, "boxes": {k: asdict(v) for k, v in BOXES.items()},
             "allowance": ALLOWANCE, "coordinate_depth": 2,
             "native_calls_before_freeze": 0, "recognition_calls_before_freeze": 0,
             "bound_outcome_calls_before_freeze": 0,
             "pins": {name: cyclic.sha(ROOT/name) for name in dependencies},
             "automatic_promotions": 0}
    cyclic.install(DESIGN, value)
    return {"design_sha256": cyclic.sha(DESIGN), "cases": len(cases), "draw_counts": counts}


def audit_proposals(source, outcome):
    """Post-decision independent complete replay of *all* proposed sequences.

    Pruned paths remain proposal data, never fed back into the author archive.
    """
    audits = []
    for candidate in outcome["proposal"]["candidates"]:
        moves = candidate["native_path"]
        state = source
        states = [state]
        for move_id in moves:
            state = independent.independent_step(state, move_id)
            states.append(state)
        assert state == ac.TARGET
        bound = lower_bound(source, moves)
        for state, abstract in zip(states, bound["trace"]):
            assert matrix(state) == abstract["matrix"]
            for i, word in enumerate(state):
                assert abstract["lower"][i] <= len(word) <= abstract["upper"][i]
                assert abstract["cyclic_floor"][i] <= cyclic_length(word)
        totals = [sum(map(len, s)) for s in states]
        exact = (len(moves), max(totals), sum(totals))
        assert all(a <= b for a, b in zip(paid.vector(bound), exact))
        audits.append({"basis_path": candidate["basis_path"], "moves": moves,
                       "exact_vector": exact, "bound_vector": paid.vector(bound),
                       "states_digest": ac.digest(states), "native_calls": len(moves)})
    return audits


def run():
    import unittest
    import test_theory282_ac as tests
    frozen = json.loads(DESIGN.read_text())
    for name, digest in frozen["pins"].items():
        assert cyclic.sha(ROOT/name) == digest, "changed frozen dependency: "+name
    index = 1
    while (ROOT/f"theory282-ac-attempt-{index:03d}.json").exists():
        index += 1
    record = {"schema": "Theory282ACExperiment-v1", "status": "started", "cases": [],
              "design_sha256": cyclic.sha(DESIGN), "automatic_promotions": 0}
    started = time.perf_counter()
    try:
        with patch.object(ac, "apply", wraps=ac.apply) as calls, \
             patch.object(independent, "independent_step", wraps=independent.independent_step) as external:
            tested = unittest.TextTestRunner(verbosity=1).run(unittest.defaultTestLoader.loadTestsFromTestCase(tests.BoundTests))
        record["tests"] = {"run": tested.testsRun, "failures": len(tested.failures),
                           "errors": len(tested.errors), "author_native_calls": calls.call_count,
                           "independent_native_calls": external.call_count, "domains": tests.DOMAINS}
        assert tested.wasSuccessful()
        for number, case in enumerate(frozen["cases"]):
            source = tuple(tuple(w) for w in case["source"])
            boxes = {"historical": ac.Limits(**case["limits"])} if "limits" in case else BOXES
            for box_index, (box, limits) in enumerate(boxes.items()):
                row = {**case, "box": box, "limits": asdict(limits), "arms": {}, "audits": {}}
                turn = (number+box_index) % 2
                for arm in ARMS[turn:]+ARMS[:turn]:
                    tick = time.perf_counter()
                    with patch.object(ac, "apply", wraps=ac.apply) as counted:
                        outcome = (paid.portfolio if arm == "paid-pareto" else portfolio)(source, limits=limits)
                    assert counted.call_count == outcome["native_calls_total"] <= ALLOWANCE
                    outcome["elapsed_seconds"] = time.perf_counter()-tick
                    row["arms"][arm] = outcome
                    with patch.object(independent, "independent_step", wraps=independent.independent_step) as audited:
                        receipts = paid.audit_all(source, outcome)
                    row["audits"][arm] = {"attempts": receipts, "native_calls": audited.call_count}
                with patch.object(independent, "independent_step", wraps=independent.independent_step) as audited:
                    row["all_proposal_audit"] = audit_proposals(source, row["arms"]["abstract-pruned"])
                row["all_proposal_audit_calls"] = audited.call_count
                left, right = (row["arms"][a] for a in ARMS)
                assert left["proposal"] == right["proposal"]
                if all(o["enumeration_complete_under_box"] for o in (left, right)):
                    assert left["certificate"] == right["certificate"]
                    assert left["pareto_certificates"] == right["pareto_certificates"]
                record["cases"].append(row)
                print(json.dumps({"case": case["id"], "box": box,
                    "found": {a: bool(row["arms"][a]["certificate"]) for a in ARMS},
                    "calls": {a: row["arms"][a]["native_calls_total"] for a in ARMS}}), flush=True)
        record["totals"] = {}
        for stratum, box in sorted({(r["stratum"], r["box"]) for r in record["cases"]}):
            rows = [r for r in record["cases"] if (r["stratum"], r["box"]) == (stratum, box)]
            record["totals"][stratum+":"+box] = {a: {
                "cases": len(rows), "found": sum(bool(r["arms"][a]["certificate"]) for r in rows),
                "author_native_calls": sum(r["arms"][a]["native_calls_total"] for r in rows),
                "attempt_audit_calls": sum(r["audits"][a]["native_calls"] for r in rows),
                "abstract_steps": sum(r["arms"][a].get("abstract_steps", 0) for r in rows),
                "skips": {reason: sum(s["reason"] == reason for r in rows for s in r["arms"][a]["skipped"])
                          for reason in sorted({s["reason"] for r in rows for s in r["arms"][a]["skipped"]})},
                "complete_family": sum(r["arms"][a]["enumeration_complete_under_box"] for r in rows)} for a in ARMS}
        record["all_proposal_audit_calls"] = sum(r["all_proposal_audit_calls"] for r in record["cases"])
        record["status"] = "completed"
    except Exception as error:
        record.update(status="failed", failure={"class": type(error).__name__, "message": str(error)})
        raise
    finally:
        record["elapsed_seconds"] = time.perf_counter()-started
        cyclic.install(ROOT/f"theory282-ac-attempt-{index:03d}.json", record)
    cyclic.install(ROOT/"theory282-ac.json", record)
    return record["totals"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("freeze", "run"))
    mode = parser.parse_args().mode
    print(json.dumps(freeze() if mode == "freeze" else run(), sort_keys=True))
