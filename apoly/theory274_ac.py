"""Frozen success-adaptive scheduling of inherited paid native AC workers."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import time
from unittest.mock import patch

import theory264_ac_receiver as ac
import theory271_ac as pool
import theory272_ac as signed
import theory273_ac as worker
import theory273_ac_experiment as verifier

ROOT = Path(__file__).resolve().parents[1]
DESIGN = ROOT / "theory274-ac-design.json"
ARMS = ("C2-single", "C2-paid-alignment-eight", "C2-success-adaptive")
ALLOWANCE = 4096
SALT = "theory274-success-adaptive-alignment-v1:"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def install(path, value):
    with Path(path).open("x") as stream:
        json.dump(value, stream, indent=2, sort_keys=True)
        stream.write("\n")


def signed_key(source):
    return min(signed.action(source, element) for element in worker.GROUP)


def freeze():
    start = time.perf_counter()
    excluded = set()
    def collect(value):
        if isinstance(value, dict):
            source = value.get("source")
            if (isinstance(source, list) and len(source) == 2
                and all(isinstance(w, list) for w in source)
                and all(type(a) is int and abs(a) in (1, 2) for w in source for a in w)):
                excluded.add(signed_key(tuple(tuple(w) for w in source)))
            for v in value.values():
                collect(v)
        elif isinstance(value, list):
            for v in value:
                collect(v)
    historical = [f"theory{n}-ac-freeze.json" for n in range(265, 274)]
    for path in historical:
        collect(json.loads((ROOT / path).read_text()))
    candidates, raw = [], 0
    for source in pool.exact_length_states(8):
        ex = [[sum(1 if a > 0 else -1 for a in w if abs(a) == g)
               for g in (1, 2)] for w in source]
        if abs(ex[0][0] * ex[1][1] - ex[0][1] * ex[1][0]) != 1:
            continue
        raw += 1
        key = signed_key(source)
        if key not in excluded:
            score = hashlib.sha256((SALT + json.dumps(source, separators=(",", ":"))).encode()).hexdigest()
            candidates.append((score, source, key))
    chosen, seen = [], set()
    for score, source, key in sorted(candidates):
        if key in seen:
            continue
        seen.add(key)
        chosen.append({"id": f"fresh-{len(chosen):02d}", "source": source,
                       "signed_orbit_key": key, "selection_hash": score})
        if len(chosen) == 8:
            break
    assert len(chosen) == 8
    paths = historical + ["theory274-ac-design.md", "apoly/theory274_ac.py",
             "apoly/test_theory274_ac.py", "apoly/theory273_ac.py",
             "apoly/theory273_ac_experiment.py", "apoly/theory272_ac.py",
             "apoly/theory272_ac_alignment_validation.py", "apoly/theory271_ac.py",
             "apoly/theory270_ac.py", "apoly/theory264_ac_receiver.py",
             "apoly/presentation_residual_core.py", "apoly/test_theory270_ac_independent.py",
             "theory272-ac.md"]
    value = {"schema": "Theory274ACFreeze-v1",
             "baseline": "edbb7273ac0c3ef3e5a08277ed281c5ee6b76edc",
             "salt": SALT, "cases": chosen,
             "controls": [{"id": "calibration", "source": [[-1], [1, 2]]}],
             "raw_unimodular_sources": raw, "eligible_signed_orbits": len({x[2] for x in candidates}),
             "excluded_signed_orbits": sorted(excluded), "arms": ARMS,
             "target": ac.TARGET, "limits": asdict(worker.LIMITS),
             "native_allowance_per_arm": ALLOWANCE, "pilot_allowance": 512,
             "repetitions": 1, "native_moves_before_freeze": 0,
             "selection_native_calls": 0, "selection_seconds": time.perf_counter() - start,
             "automatic_promotions": 0, "pins": {p: sha(ROOT / p) for p in paths}}
    install(DESIGN, value)
    return {"frozen": DESIGN.name, "sha256": sha(DESIGN), "fresh_cases": 8,
            "selection_seconds": value["selection_seconds"]}


def adaptive(source, allowance=ALLOWANCE, target=ac.TARGET):
    if type(allowance) is not int or allowance < 0:
        raise ac.GuardError("literal nonnegative allowance required")
    ac.replay(source, (), limits=worker.LIMITS)
    if target != ac.TARGET:
        raise ac.GuardError("literal positive ordered target required")
    workers, decisions = [], []
    spent = 0
    selection_actions = 0
    for stage in range(3):
        if stage < 2:
            element = (worker.IDENTITY, worker.UNSIGNED_SWAP)[stage]
            allocation = min(512, allowance - spent)
            rule = "identity-pilot" if stage == 0 else "swap-after-failed-identity"
        else:
            eligible = [g for g in worker.GROUP if any(e == -1 for e in g[1])]
            ranked = sorted((sum(e == -1 for e in g[1]), signed.action(source, g), g)
                            for g in eligible)
            selection_actions += len(eligible)
            element = ranked[0][2]
            allocation = allowance - spent
            rule = "signed-restart-after-two-failures-static-min-negative-then-lex"
        if allocation <= 0:
            decisions.append({"stage": stage, "decision": "total-allowance-stop"})
            break
        row = worker._one_worker(source, element, allocation, worker.LIMITS)
        workers.append(row)
        spent += row["native_calls_total"]
        decisions.append({"stage": stage, "rule": rule, "allocation": allocation,
                          "observed_status": row["status"], "spent_after": spent,
                          "remaining": allowance - spent})
        if row["literal_certificate"] is not None:
            decisions[-1]["decision"] = "stop-on-literal-certificate"
            break
        if element == worker.IDENTITY and row["status"] == "capped_infeasible":
            decisions[-1]["decision"] = "stop-on-full-cap-identity-exhaustion"
            break
    certificates = [{"worker_index": i, "certificate": w["literal_certificate"]}
                    for i, w in enumerate(workers) if w["literal_certificate"] is not None]
    identity_exhausted = any(w["element"] == worker.IDENTITY and w["status"] == "capped_infeasible"
                             for w in workers)
    categories = {k: sum(w["native_calls"][k] for w in workers)
                  for k in ("search", "interior_replay", "literal_lift_replay")}
    assert sum(categories.values()) == spent <= allowance
    return {"arm": ARMS[2], "source": source, "target": target,
            "limits": asdict(worker.LIMITS), "native_allowance": allowance,
            "native_calls": categories, "native_calls_total": spent,
            "unused_allowance": allowance - spent, "workers": workers,
            "certificates": certificates, "selected_certificate": certificates[0] if certificates else None,
            "status": "found" if certificates else "capped_infeasible" if identity_exhausted else "budget_stop",
            "decisions": decisions, "policy_selection_source_actions": selection_actions,
            "policy_selection_source_letters": selection_actions * sum(map(len, source)),
            "source_action_evaluations": sum(w["worker_source_action_evaluations"] for w in workers),
            "canonicalizations": sum(w["interior_result"]["canonicalizations"] for w in workers
                                     if w["interior_result"] is not None),
            "signed_orbit_merging": False, "automatic_promotions": 0}


def run():
    import unittest
    import test_theory274_ac
    frozen = json.loads(DESIGN.read_text())
    for path, digest in frozen["pins"].items():
        if sha(ROOT / path) != digest:
            raise ValueError("changed frozen dependency: " + path)
    attempt = 1
    while (ROOT / f"theory274-ac-attempt-{attempt:03d}.json").exists():
        attempt += 1
    attempt_path = ROOT / f"theory274-ac-attempt-{attempt:03d}.json"
    record = {"schema": "Theory274ACExperiment-v1", "status": "started",
              "freeze_sha256": sha(DESIGN), "cases": [], "automatic_promotions": 0}
    install(attempt_path, record)
    start = time.perf_counter()
    try:
        with patch.object(ac, "apply", wraps=ac.apply) as watched:
            suite = unittest.defaultTestLoader.loadTestsFromTestCase(test_theory274_ac.ScheduleTests)
            result = unittest.TextTestRunner(verbosity=1).run(suite)
            record["tests"] = {"run": result.testsRun, "errors": len(result.errors),
                               "failures": len(result.failures), "native_calls": watched.call_count}
            assert result.wasSuccessful() and watched.call_count == 0
        for index, case in enumerate(frozen["cases"] + frozen["controls"]):
            source = tuple(tuple(w) for w in case["source"])
            row = {"id": case["id"], "source": source, "fresh": case["id"].startswith("fresh"),
                   "arms": {}, "audit": {}}
            order = ARMS[index % 3:] + ARMS[:index % 3]
            for arm in order:
                then = time.perf_counter()
                with patch.object(ac, "apply", wraps=ac.apply) as counted:
                    outcome = adaptive(source) if arm == ARMS[2] else worker.run_arm(
                        source, arm=arm, allowance=ALLOWANCE)
                assert counted.call_count == outcome["native_calls_total"] <= ALLOWANCE
                outcome["instrumented_author_native_calls"] = counted.call_count
                outcome["elapsed_seconds"] = time.perf_counter() - then
                row["arms"][arm] = outcome
                with patch.object(verifier.independent, "independent_step",
                                  wraps=verifier.independent.independent_step) as counted_audit:
                    audit = verifier.audit_outcome(source, outcome)
                assert counted_audit.call_count == audit["inherited_independent_native_calls"]
                row["audit"][arm] = audit
            record["cases"].append(row)
            print(json.dumps({"case": row["id"], "statuses": {a: row["arms"][a]["status"] for a in ARMS}}), flush=True)
        record["totals"] = {}
        for arm in ARMS:
            fresh = [r for r in record["cases"] if r["fresh"]]
            record["totals"][arm] = {
                "fresh_found": sum(r["arms"][arm]["status"] == "found" for r in fresh),
                "fresh_cases": len(fresh),
                "fresh_native_calls": sum(r["arms"][arm]["native_calls_total"] for r in fresh),
                "all_native_calls": sum(r["arms"][arm]["native_calls_total"] for r in record["cases"]),
                "independent_replay_calls": sum(r["audit"][arm]["inherited_independent_native_calls"] for r in record["cases"]),
                "all_worker_invocations": sum(len(r["arms"][arm]["workers"]) for r in record["cases"]),
                "all_policy_selection_actions": sum(r["arms"][arm].get("policy_selection_source_actions", 0) for r in record["cases"]),
                "all_policy_selection_letters": sum(r["arms"][arm].get("policy_selection_source_letters", 0) for r in record["cases"]),
                "native_call_categories": {k: sum(r["arms"][arm]["native_calls"][k] for r in record["cases"])
                                           for k in ("search", "interior_replay", "literal_lift_replay")}}
        record["status"] = "completed"
        record["selection_seconds"] = frozen["selection_seconds"]
        record["selection_native_calls"] = 0
        record["no_full_cap_negative_oracle"] = True
        record["native_binding_added"] = False
    except Exception as error:
        record["status"] = "failed-retained"
        record["error"] = repr(error)
        raise
    finally:
        record["elapsed_seconds"] = time.perf_counter() - start
        attempt_path.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")
    install(ROOT / "theory274-ac.json", record)
    return {"status": record["status"], "totals": record["totals"], "elapsed_seconds": record["elapsed_seconds"]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("freeze", "run"))
    args = parser.parse_args()
    print(json.dumps(freeze() if args.command == "freeze" else run(), sort_keys=True))
