"""Paid, cap-aware portfolios of witnessed inverse-coordinate AC routes.

No cost oracle: full candidates and stopped prefixes are executed and replayed.
Only completed receiver certificates enter the Pareto archive. Pure ranking is
not a verifier; this module's construction is its certificate trust boundary.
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
import theory280_ac as prior
import test_theory270_ac_independent as independent

ROOT = Path(__file__).resolve().parents[1]
DESIGN = ROOT / "theory281-ac-design.json"
BASELINE = "72ab2b6acf701e90971006dad333dd08e0cc8ddf"
SALT = "theory281-generic-unconditioned-v1:"
LIMITS = ac.Limits(96, 96, 8192)
ALLOWANCE = 4096
ARMS = ("C2-single", "atom-min", "paid-pareto")


def vector(certificate):
    values = tuple(certificate[k] for k in ("atomic_length", "peak_total_length", "work"))
    if any(type(v) is not int or v < 0 for v in values):
        raise ac.GuardError("literal nonnegative resource vector required")
    return values


def dominates(left, right):
    """Strict componentwise dominance, costs ordered (atoms, peak, work)."""
    a, b = vector(left), vector(right)
    return all(x <= y for x, y in zip(a, b)) and a != b


def rank(certificate):
    a, b, w = vector(certificate)
    return a, w, b, tuple(certificate["moves"])


def frontier(certificates):
    """Pure finite ordering of already verified certificates; not verification.

    Equal-cost different paths are retained. Identical paths are deduplicated.
    """
    unique = {tuple(c["moves"]): c for c in certificates}
    return sorted((c for c in unique.values()
                   if not any(dominates(d, c) for d in unique.values())), key=rank)


def choose(certificates, limits):
    """Choose from a verified archive under a new resource box, without a call."""
    limits.validate()
    caps = (limits.max_path_length, limits.max_total_relator_length, limits.max_work)
    feasible = [c for c in certificates if all(a <= b for a, b in zip(vector(c), caps))]
    return min(feasible, key=rank) if feasible else None


def paid_execute(source, candidate, *, limits=LIMITS, allowance=ALLOWANCE):
    """Inherited construction plus a charged complete replay of stopped prefix.

    A cap-violating last atom stays in the prefix. Replaying that prefix uses
    its observed bounding box, never promotes it, and verifies literal history.
    """
    outcome = prior.execute(source, {"selected": candidate, "reason": None},
                            limits=limits, allowance=allowance)
    if outcome["status"] == "bounded_stop":
        moves = tuple(outcome["attempted_native_moves"])
        observed = ac.Limits(len(moves), outcome["observed_peak"], outcome["observed_work"])
        receipt = ac.replay(source, moves, limits=observed)
        assert receipt.states_digest == ac.digest(outcome["literal_states"])
        outcome["prefix_replay"] = asdict(receipt)
        outcome["native_replay_calls"] = len(moves)
        outcome["native_calls_total"] += len(moves)
    assert outcome["native_calls_total"] <= allowance
    return outcome


def portfolio(source, *, limits=LIMITS, allowance=ALLOWANCE, depth=2, target=ac.TARGET):
    if target != ac.TARGET:
        raise ac.GuardError("literal positive ordered target required")
    if type(allowance) is not int or allowance < 0:
        raise ac.GuardError("literal nonnegative allowance required")
    ac.replay(source, (), limits=limits)
    proposal = prior.propose(source, depth=depth)
    candidates = sorted(proposal["candidates"], key=lambda c: (
        c["predicted_exact_atoms"], len(c["basis_path"]), c["basis_path"], c["native_path"]))
    attempts, skipped, complete = [], [], []
    used = 0
    for candidate in candidates:
        atoms = candidate["predicted_exact_atoms"]
        if atoms > limits.max_path_length:
            skipped.append({"basis_path": candidate["basis_path"], "reason": "exact_atom_cap"})
            continue
        if 2*atoms > allowance-used:
            skipped.append({"basis_path": candidate["basis_path"], "reason": "insufficient_complete_replay_reserve"})
            continue
        outcome = paid_execute(source, candidate, limits=limits, allowance=allowance-used)
        attempts.append({"basis_path": candidate["basis_path"], "outcome": outcome})
        used += outcome["native_calls_total"]
        if outcome["certificate"]:
            complete.append(outcome["certificate"])
    retained = frontier(complete)
    selected = choose(retained, limits)
    return {"status": "found" if selected else ("guard_rejected" if not candidates else "bounded_stop"),
            "certificate": selected, "proposal": proposal, "attempts": attempts,
            "skipped": skipped, "pareto_certificates": retained,
            "completed_proposals": len(complete), "native_calls_total": used,
            "selection_order": "atoms,work,peak,path", "automatic_promotions": 0,
            "enumeration_complete_under_box": not any(r["reason"] == "insufficient_complete_replay_reserve" for r in skipped)}


def run_arm(source, arm, *, limits=LIMITS, allowance=ALLOWANCE):
    if arm == "paid-pareto":
        return portfolio(source, limits=limits, allowance=allowance)
    if arm == "atom-min":
        proposal = prior.propose(source)
        if proposal["selected"] is None:
            return {**prior.execute(source, proposal, limits=limits, allowance=allowance), "proposal": proposal}
        return {**paid_execute(source, proposal["selected"], limits=limits, allowance=allowance), "proposal": proposal}
    if arm == "C2-single":
        return prior.c2(source, allowance, limits)
    raise ac.GuardError("unknown comparison arm")


def audit_all(source, outcome):
    """Every attempted candidate, including a violating prefix, is audited."""
    if "attempts" not in outcome:
        return [cyclic.audit(source, outcome)]
    return [cyclic.audit(source, row["outcome"]) for row in outcome["attempts"]]


def historical_orbits():
    names = [f"theory{n}-ac-freeze.json" for n in range(265, 274)] + [
        "theory274-ac-design.json", "theory279-ac-design.json", "theory280-ac-design.json"]
    excluded = set()
    def collect(value):
        if isinstance(value, dict):
            s = value.get("source")
            if isinstance(s, list) and len(s) == 2 and all(isinstance(w, list) for w in s) \
                    and all(type(a) is int and abs(a) in (1, 2) for w in s for a in w):
                source = tuple(tuple(w) for w in s)
                if all(ac.free_reduce(w) == w for w in source):
                    excluded.add(cyclic.signed_key(source))
            for child in value.values(): collect(child)
        elif isinstance(value, list):
            for child in value: collect(child)
    for name in names: collect(json.loads((ROOT/name).read_text()))
    return excluded, names


def hashed_word(length, label):
    """Unbiased rejection sampling of each legal next letter from SHA256 bytes."""
    out, block = [], 0
    while len(out) < length:
        raw = hashlib.sha256((SALT+label+":"+str(block)).encode()).digest()
        block += 1
        for byte in raw:
            allowed = tuple(a for a in (1, -1, 2, -2) if not out or a != -out[-1])
            cutoff = 256-(256 % len(allowed))
            if byte >= cutoff: continue
            out.append(allowed[byte % len(allowed)])
            if len(out) == length: break
    return tuple(out)


def select_cases():
    excluded, names = historical_orbits()
    seen, cases, counts = set(), [], {}
    for lengths in ((3, 4), (4, 5), (5, 6), (6, 7)):
        selected = attempts = 0
        while selected < 8:
            label = str(lengths)+":"+str(attempts)
            source = tuple(hashed_word(n, label+":"+str(i)) for i, n in enumerate(lengths))
            attempts += 1
            key = cyclic.signed_key(source)
            if key in excluded or key in seen: continue
            seen.add(key)
            cases.append({"id": "generic-"+str(lengths[0])+"-"+str(selected),
                          "stratum": "generic", "source": source, "lengths": lengths,
                          "draw_index": attempts-1, "signed_orbit_key": key})
            selected += 1
        counts[str(lengths)] = {"selected": selected, "raw_draws": attempts}
    prior_cases = json.loads((ROOT/"theory280-ac-design.json").read_text())["cases"]
    by_id = {c["id"]: c for c in prior_cases}
    controls = []
    for name, old_id, limits in (("work-recovery", "direct-unique-2", ac.Limits(96, 96, 51)),
                                 ("peak-recovery", "direct-unique-3", ac.Limits(96, 9, 8192))):
        controls.append({"id": name, "stratum": "historical-hostile-cost",
                         "source": by_id[old_id]["source"], "limits": asdict(limits),
                         "provenance": "theory280-ac-design.json:"+old_id})
    for name in ("abelian-obstruction", "order60-nontrivial"):
        controls.append({"id": name, "stratum": "historical-exact-obstruction",
                         "source": by_id[name]["source"], "limits": asdict(LIMITS),
                         "provenance": "theory280-ac-design.json:"+name})
    return cases+controls, counts, names


def freeze():
    with patch.object(ac, "apply", side_effect=AssertionError("native selection before freeze")), \
         patch.object(prior, "propose", side_effect=AssertionError("structural applicability selection prohibited")), \
         patch.object(cyclic, "recognize", side_effect=AssertionError("recognition selection prohibited")):
        cases, counts, names = select_cases()
    dependencies = names+["theory281-ac-design.md", "apoly/theory281_ac.py", "apoly/test_theory281_ac.py",
        "apoly/theory280_ac.py", "apoly/test_theory280_ac.py", "apoly/theory279_ac.py", "apoly/theory264_ac_receiver.py",
        "apoly/theory270_ac.py", "apoly/theory271_ac.py", "apoly/theory272_ac.py", "apoly/theory273_ac.py",
        "apoly/test_theory270_ac_independent.py", "apoly/presentation_residual_core.py"]
    value = {"schema": "Theory281ACDesign-v1", "baseline": BASELINE, "salt": SALT,
             "cases": cases, "draw_counts": counts, "arms": ARMS, "limits": asdict(LIMITS),
             "allowance": ALLOWANCE, "coordinate_depth": 2,
             "native_calls_before_freeze": 0, "generic_selection_recognition_calls": 0,
             "pins": {name: cyclic.sha(ROOT/name) for name in dependencies},
             "automatic_promotions": 0}
    cyclic.install(DESIGN, value)
    return {"design_sha256": cyclic.sha(DESIGN), "cases": len(cases), "draw_counts": counts}


def run():
    import unittest
    import test_theory281_ac as tests
    frozen = json.loads(DESIGN.read_text())
    for name, digest in frozen["pins"].items():
        assert cyclic.sha(ROOT/name) == digest, "changed frozen dependency: "+name
    index = 1
    while (ROOT/f"theory281-ac-attempt-{index:03d}.json").exists(): index += 1
    record = {"schema": "Theory281ACExperiment-v1", "status": "started", "cases": [],
              "design_sha256": cyclic.sha(DESIGN), "automatic_promotions": 0}
    started = time.perf_counter()
    try:
        with patch.object(ac, "apply", wraps=ac.apply) as counted, \
             patch.object(independent, "independent_step", wraps=independent.independent_step) as audited:
            tested = unittest.TextTestRunner(verbosity=1).run(unittest.defaultTestLoader.loadTestsFromTestCase(tests.PortfolioTests))
        record["tests"] = {"run": tested.testsRun, "failures": len(tested.failures), "errors": len(tested.errors),
                           "author_native_calls": counted.call_count, "independent_native_calls": audited.call_count,
                           "domains": tests.DOMAINS}
        assert tested.wasSuccessful()
        for number, case in enumerate(frozen["cases"]):
            source = tuple(tuple(w) for w in case["source"])
            limits = ac.Limits(**case.get("limits", frozen["limits"]))
            row = {**case, "arms": {}, "audits": {}}
            for arm in ARMS[number % 3:]+ARMS[:number % 3]:
                tick = time.perf_counter()
                with patch.object(ac, "apply", wraps=ac.apply) as counted:
                    outcome = run_arm(source, arm, limits=limits)
                assert counted.call_count == outcome["native_calls_total"] <= ALLOWANCE
                outcome["elapsed_seconds"] = time.perf_counter()-tick
                row["arms"][arm] = outcome
                with patch.object(independent, "independent_step", wraps=independent.independent_step) as audited:
                    checked = audit_all(source, outcome)
                row["audits"][arm] = {"paths": checked, "native_calls": audited.call_count}
            record["cases"].append(row)
            print(json.dumps({"case": case["id"], "status": {a: row["arms"][a]["status"] for a in ARMS}}), flush=True)
        record["totals"] = {}
        for stratum in ("generic", "historical-hostile-cost", "historical-exact-obstruction"):
            rows = [r for r in record["cases"] if r["stratum"] == stratum]
            record["totals"][stratum] = {a: {
                "cases": len(rows), "found": sum(r["arms"][a]["certificate"] is not None for r in rows),
                "author_native_calls": sum(r["arms"][a]["native_calls_total"] for r in rows),
                "independent_native_calls": sum(r["audits"][a]["native_calls"] for r in rows),
                "atoms": sum(r["arms"][a]["certificate"]["atomic_length"] for r in rows if r["arms"][a]["certificate"]),
                "work": sum(r["arms"][a]["certificate"]["work"] for r in rows if r["arms"][a]["certificate"])} for a in ARMS}
        record["status"] = "completed"
    except Exception as error:
        record.update(status="failed", failure={"class": type(error).__name__, "message": str(error)})
        raise
    finally:
        record["elapsed_seconds"] = time.perf_counter()-started
        cyclic.install(ROOT/f"theory281-ac-attempt-{index:03d}.json", record)
    cyclic.install(ROOT/"theory281-ac.json", record)
    return record["totals"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("freeze", "run"))
    mode = parser.parse_args().mode
    print(json.dumps(freeze() if mode == "freeze" else run(), sort_keys=True))
