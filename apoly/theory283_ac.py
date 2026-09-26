"""New paid AC producer: depth-four coordinates and all unique-core helpers.

Only literal14 execution/replay produces certificates. Symbolic proposals and
Theory282 certified bounds never do. Automatic promotions remain zero.
"""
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
import theory280_ac as transport
import theory281_ac as paid
import theory282_ac as bounds
import test_theory270_ac_independent as independent

ROOT = Path(__file__).resolve().parents[1]
DESIGN = ROOT / "theory283-ac-design.json"
BASELINE = "1fd7628b9eb45ddcae11f29fe488acfa0f285779"
SALT = "theory283-deeper-all-helpers-v1:"
ARMS = ("depth2-first", "depth4-first", "depth4-all")
BOXES = {"wide": ac.Limits(96, 96, 8192), "tight": ac.Limits(96, 24, 160)}
ALLOWANCE = 4096


def recognize_all(source):
    """Enumerate, rather than first-return, every inherited admissible helper.

    This does not add a primitive-word test. The formula for each separately
    selected (row,generator) is exactly the inherited streaming formula.
    """
    ac.validate_state(source, ac.ORDINARY)
    determinant = bounds.determinant(source)
    if abs(determinant) != 1:
        return {"recognitions": [], "core_letter_visits": 0,
                "reason": "non-unimodular abelianization"}
    choices, cores, visits = [], [], 0
    length = sum(map(len, source))
    for row, word in enumerate(source):
        cut = 0
        while len(word)-2*cut > 1 and word[cut] == -word[-cut-1]:
            cut += 1
        core = word[cut:len(word)-cut] if cut else word
        cores.append({"row": row, "cut": cut, "core": core})
        for generator in (1, 2):
            visits += len(core)
            offsets = [i for i, a in enumerate(core) if abs(a) == generator]
            if len(offsets) != 1:
                continue
            offset = offsets[0]
            epsilon = 1 if core[offset] > 0 else -1
            other = 3-generator
            p = cyclic.exponent(core[:offset], other)
            q = cyclic.exponent(core[offset+1:], other)
            d = p+q
            active = source[1-row]
            locations = [i for i, a in enumerate(active) if abs(a) == generator]
            scanned = len(active)-locations[0] if locations else 0
            m = len(locations)
            opposite = sum(active[i] != epsilon*generator for i in locations)
            projected = cyclic.exponent(active, other)-epsilon*d*cyclic.exponent(active, generator)
            assert abs(projected) == 1
            signs = int(epsilon < 0)+int(projected < 0)
            swap = int(generator != row+1)
            streaming = scanned if d == 0 else scanned+m*abs(d)+2*opposite
            atoms = cut+abs(q)+streaming+(abs(d)+1 if d else 0)+signs+5*swap
            peak = max(length+m*max(abs(d)-1, 0), 4 if swap else 0)
            choices.append({"helper_row": row, "active_row": 1-row,
                "generator": generator, "other_generator": other,
                "epsilon": epsilon, "conjugator": word[:cut], "core": core,
                "p": p, "q": q, "d": d, "E": projected,
                "active_occurrences": m, "opposite_occurrences": opposite,
                "scanned_letters": scanned, "sign_inversions": signs,
                "row_swap": bool(swap), "determinant": determinant,
                "exact_streaming_atoms": atoms, "peak_bound": peak,
                "work_bound": (atoms+1)*peak, "scan_core_letter_visits": visits,
                "exponent_input_letter_visits": 2*length+2*len(active),
                "cyclic_cores_seen": list(cores)})
    return {"recognitions": choices, "core_letter_visits": visits,
            "reason": None if choices else "no unique occurrence in either cyclic core"}


def make_candidate(source, basis_path, beta, gamma, moved, data):
    path, phases = transport.streaming_schedule(moved, data)
    lifted, lifted_phases = transport.lift_schedule(path, phases, beta, basis_path)
    helper = (data["helper_row"], data["generator"])
    return {"candidate_id": ac.digest((basis_path, helper)), "basis_path": basis_path,
            "helper_choice": helper, "beta": beta, "inverse_beta": gamma,
            "transformed_source": moved, "recognition": data,
            "coordinate_path": path, "native_path": lifted,
            "phases": lifted_phases, "predicted_exact_atoms": len(lifted),
            "basis_alignment_atoms": len(basis_path)}


def propose(source, *, depth=4, all_helpers=True):
    ac.validate_state(source, ac.ORDINARY)
    paths = transport.coordinate_paths(depth)
    if type(all_helpers) is not bool:
        raise ac.GuardError("literal helper-enumeration flag required")
    counters = dict(morphism_evaluations=0, morphism_input_letters=0,
                    morphism_expanded_letters=0, coordinate_candidates=0,
                    recognizer_calls=0, symbolic_schedule_atoms=0,
                    helper_choices=0, core_letter_visits=0)
    if abs(bounds.determinant(source)) != 1:
        return {"candidates": [], "non_native": counters,
                "reason": "non-unimodular abelianization", "native_calls_total": 0}
    candidates = []
    for basis_path in paths:
        counters["coordinate_candidates"] += 1
        beta, gamma = transport.coordinates(basis_path, counters)
        moved = tuple(transport.substitute(w, gamma, counters) for w in source)
        counters["recognizer_calls"] += 1
        if all_helpers:
            recognized = recognize_all(moved)
            choices = recognized["recognitions"]
            counters["core_letter_visits"] += recognized["core_letter_visits"]
        else:
            try:
                first = cyclic.recognize(moved)
                choices = [first]
                counters["core_letter_visits"] += first["scan_core_letter_visits"]
            except ac.GuardError:
                choices = []
                # Every unsuccessful inherited scan visits both cyclic cores
                # once for each of the two generators.
                counters["core_letter_visits"] += 2*sum(bounds.cyclic_length(w) for w in moved)
        counters["helper_choices"] += len(choices)
        for data in choices:
            candidate = make_candidate(source, basis_path, beta, gamma, moved, data)
            counters["symbolic_schedule_atoms"] += len(candidate["coordinate_path"])+len(candidate["native_path"])
            candidates.append(candidate)
    return {"candidates": candidates, "non_native": counters,
            "reason": None if candidates else "bounded coordinate/helper exposure exhausted",
            "native_calls_total": 0, "automatic_promotions": 0}


def execute(source, candidate, *, limits=BOXES["wide"], allowance=ALLOWANCE):
    """Rebuild the exact authorized choice before paid native realization."""
    if type(allowance) is not int or allowance < 0:
        raise ac.GuardError("literal nonnegative allowance required")
    ac.replay(source, (), limits=limits)
    basis_path = tuple(candidate["basis_path"])
    if len(basis_path) > 4 or basis_path not in transport.coordinate_paths(4):
        raise ac.GuardError("candidate outside finite depth-four witness family")
    beta, gamma = transport.coordinates(basis_path)
    moved = tuple(transport.substitute(w, gamma) for w in source)
    choices = recognize_all(moved)["recognitions"]
    chosen = [d for d in choices if (d["helper_row"], d["generator"]) == tuple(candidate["helper_choice"])]
    if len(chosen) != 1:
        raise ac.GuardError("unauthorized helper choice")
    rebuilt = make_candidate(source, basis_path, beta, gamma, moved, chosen[0])
    # Metadata and phases are checked too; a serialized valid candidate is OK.
    if ac.digest(candidate) != ac.digest(rebuilt):
        raise ac.GuardError("forged proposal metadata, path, phases, or cost")
    if 2*len(rebuilt["native_path"]) > allowance:
        raise ac.GuardError("complete execution-plus-replay reserve required")
    meter = cyclic.Emitter(source, limits, allowance)
    try:
        for move_id, phase in zip(rebuilt["native_path"], rebuilt["phases"]):
            meter.emit(ac.decode(move_id, ac.ORDINARY), phase)
        certificate = ac.replay(source, meter.moves, target=ac.TARGET, limits=limits)
        result = {"status": "found", "reason": None, "certificate": asdict(certificate)}
    except cyclic.Halt as error:
        observed = ac.Limits(len(meter.moves), meter.peak, meter.work)
        receipt = ac.replay(source, meter.moves, limits=observed)
        assert receipt.states_digest == ac.digest(meter.states)
        result = {"status": "bounded_stop", "reason": str(error),
                  "certificate": None, "prefix_replay": asdict(receipt)}
    result.update(native_execution_calls=meter.calls,
        native_replay_calls=len(meter.moves), native_calls_total=2*len(meter.moves),
        attempted_native_moves=meter.moves, literal_states=meter.states,
        phases=meter.phases, observed_peak=meter.peak, observed_work=meter.work,
        predicted_exact_atoms=len(rebuilt["native_path"]), automatic_promotions=0)
    return result


def candidate_rank(candidate):
    return (candidate["predicted_exact_atoms"], len(candidate["basis_path"]),
            candidate["basis_path"], candidate["native_path"], candidate["helper_choice"])


def portfolio(source, *, arm="depth4-all", limits=BOXES["wide"], allowance=ALLOWANCE,
              target=ac.TARGET, prune=True):
    if arm not in ARMS or type(prune) is not bool:
        raise ac.GuardError("unknown arm or nonliteral pruning flag")
    if target != ac.TARGET:
        raise ac.GuardError("literal positive ordered target required")
    if type(allowance) is not int or allowance < 0:
        raise ac.GuardError("literal nonnegative allowance required")
    ac.replay(source, (), limits=limits)
    proposal = propose(source, depth=2 if arm == "depth2-first" else 4,
                       all_helpers=arm == "depth4-all")
    completed, attempts, decisions = [], [], []
    used = abstract_steps = 0
    for candidate in sorted(proposal["candidates"], key=candidate_rank):
        decision = {"candidate_id": candidate["candidate_id"]}
        atoms = candidate["predicted_exact_atoms"]
        if atoms > limits.max_path_length:
            decision.update(reason="exact_atom_cap", exact_atoms=atoms)
            decisions.append(decision)
            continue
        if prune:
            bound = bounds.lower_bound(source, candidate["native_path"])
            abstract_steps += atoms
            decision["bound_vector"] = paid.vector(bound)
            decision["bound_trace_sha256"] = ac.digest(bound["trace"])
            reason = bounds.pruning_reason(bound, completed, limits)
            if reason is not None:
                decision.update(reason)
                decisions.append(decision)
                continue
        if 2*atoms > allowance-used:
            decision["reason"] = "insufficient_complete_replay_reserve"
            decisions.append(decision)
            continue
        outcome = execute(source, candidate, limits=limits, allowance=allowance-used)
        attempts.append({"candidate_id": candidate["candidate_id"], "outcome": outcome})
        decision.update(reason="paid_attempt", attempt_index=len(attempts)-1,
                        calls_before=used, calls_after=used+outcome["native_calls_total"])
        decisions.append(decision)
        used += outcome["native_calls_total"]
        if outcome["certificate"]:
            completed.append(outcome["certificate"])
    frontier = paid.frontier(completed)
    chosen = paid.choose(frontier, limits)
    return {"status": "found" if chosen else "bounded_no_certificate",
            "certificate": chosen, "proposal": proposal, "attempts": attempts,
            "decisions": decisions, "pareto_certificates": frontier,
            "native_calls_total": used, "abstract_steps": abstract_steps,
            "enumeration_complete_under_box": not any(d["reason"] == "insufficient_complete_replay_reserve" for d in decisions),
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
    for name in ("theory281-ac-design.json", "theory282-ac-design.json"):
        names.append(name)
        for row in json.loads((ROOT/name).read_text())["cases"]:
            excluded.add(cyclic.signed_key(tuple(tuple(w) for w in row["source"])))
    cases, seen, counts = [], set(), {}
    for lengths in ((5, 6), (7, 8), (9, 10), (11, 12)):
        draws = accepted = rejected_det = rejected_orbit = 0
        while accepted < 12:
            label = str(lengths)+":"+str(draws)
            source = tuple(hashed_word(n, label+":"+str(i)) for i, n in enumerate(lengths))
            draws += 1
            determinant = bounds.determinant(source)
            if abs(determinant) != 1:
                rejected_det += 1
                continue
            key = cyclic.signed_key(source)
            if key in excluded or key in seen:
                rejected_orbit += 1
                continue
            seen.add(key)
            cases.append({"id": f"fresh-{lengths[0]}-{accepted}",
                "stratum": "prospective-unimodular", "source": source,
                "row_lengths": lengths, "determinant": determinant,
                "draw_index": draws-1, "signed_orbit_key": key})
            accepted += 1
        counts[str(lengths)] = {"draws": draws, "accepted": accepted,
            "determinant_rejections": rejected_det, "orbit_rejections": rejected_orbit}
    historical = json.loads((ROOT/"theory281-ac-design.json").read_text())["cases"]
    cases += [c for c in historical if c["stratum"].startswith("historical")]
    return cases, counts, names


def install(path, value):
    """Append-only generated evidence; compact encoding preserves full paths."""
    with Path(path).open("x") as stream:
        json.dump(value, stream, sort_keys=True, separators=(",", ":"))
        stream.write("\n")


def freeze():
    with patch.object(ac, "apply", side_effect=AssertionError("native before freeze")), \
         patch.object(cyclic, "recognize", side_effect=AssertionError("recognition before freeze")), \
         patch(__name__+".recognize_all", side_effect=AssertionError("new recognition before freeze")), \
         patch(__name__+".propose", side_effect=AssertionError("proposal before freeze")), \
         patch.object(bounds, "lower_bound", side_effect=AssertionError("bound before freeze")):
        cases, counts, names = select_cases()
    dependencies = names+["theory283-ac-design.md", "theory283-ac-proof.md",
        "apoly/theory283_ac.py", "apoly/test_theory283_ac.py", "apoly/theory282_ac.py",
        "apoly/theory281_ac.py", "apoly/theory280_ac.py", "apoly/theory279_ac.py",
        "apoly/theory264_ac_receiver.py", "apoly/test_theory270_ac_independent.py",
        "apoly/theory270_ac.py", "apoly/theory271_ac.py", "apoly/theory272_ac.py",
        "apoly/theory273_ac.py", "apoly/presentation_residual_core.py"]
    frozen = {"schema": "Theory283ACDesign-v1", "baseline": BASELINE,
        "salt": SALT, "arms": ARMS, "allowance": ALLOWANCE,
        "boxes": {key: asdict(value) for key, value in BOXES.items()},
        "cases": cases, "draw_counts": counts,
        "native_calls_before_freeze": 0, "recognition_calls_before_freeze": 0,
        "bound_outcome_calls_before_freeze": 0,
        "pins": {name: cyclic.sha(ROOT/name) for name in dependencies},
        "automatic_promotions": 0}
    install(DESIGN, frozen)
    return {"design_sha256": cyclic.sha(DESIGN), "cases": len(cases), "draw_counts": counts}


def audit_registry(source, registry):
    """Post-decision external replay, unique literal paths charged once/case.

    Every alternative proposal remains in registry. Identical expanded paths
    can share their exact audit, never an independent-family success count.
    """
    audits = {}
    for candidate in registry.values():
        moves = tuple(candidate["native_path"])
        key = ac.digest(moves)
        if key in audits:
            continue
        trace = independent.independent_trace(source, moves)
        assert trace["target"] == ac.TARGET
        bound = bounds.lower_bound(source, moves)
        for state, abstract in zip(trace["states"], bound["trace"]):
            assert bounds.matrix(state) == abstract["matrix"]
            for i in (0, 1):
                assert abstract["lower"][i] <= len(state[i]) <= abstract["upper"][i]
                assert abstract["cyclic_floor"][i] <= bounds.cyclic_length(state[i])
        vector = paid.vector(trace)
        assert all(a <= b for a, b in zip(paid.vector(bound), vector))
        audits[key] = {"native_path_sha256": key, "exact_vector": vector,
            "bound_vector": paid.vector(bound), "states_digest": ac.digest(trace["states"]),
            "bound_trace_sha256": ac.digest(bound["trace"]), "native_calls": len(moves)}
    return audits


def run():
    import unittest
    import test_theory283_ac as tests
    design = json.loads(DESIGN.read_text())
    for name, digest in design["pins"].items():
        assert cyclic.sha(ROOT/name) == digest, "changed frozen dependency: "+name
    index = 1
    while (ROOT/f"theory283-ac-attempt-{index:03d}.json").exists():
        index += 1
    record = {"schema": "Theory283ACExperiment-v1", "status": "started", "cases": [],
        "design_sha256": cyclic.sha(DESIGN), "automatic_promotions": 0}
    start = time.perf_counter()
    try:
        with patch.object(ac, "apply", wraps=ac.apply) as author, \
             patch.object(independent, "independent_step", wraps=independent.independent_step) as external:
            tested = unittest.TextTestRunner(verbosity=1).run(unittest.defaultTestLoader.loadTestsFromTestCase(tests.ProducerTests))
        record["tests"] = {"run": tested.testsRun, "errors": len(tested.errors),
            "failures": len(tested.failures), "author_native_calls": author.call_count,
            "independent_native_calls": external.call_count, "domains": tests.DOMAINS}
        assert tested.wasSuccessful()
        for number, case in enumerate(design["cases"]):
            source = tuple(tuple(w) for w in case["source"])
            boxes = {"historical": ac.Limits(**case["limits"])} if "limits" in case else BOXES
            registry = {}
            row = {**case, "comparisons": []}
            for box_index, (box, limits) in enumerate(boxes.items()):
                comparison = {"box": box, "limits": asdict(limits), "arms": {}}
                turn = (number+box_index) % len(ARMS)
                for arm in ARMS[turn:]+ARMS[:turn]:
                    tick = time.perf_counter()
                    with patch.object(ac, "apply", wraps=ac.apply) as counted:
                        outcome = portfolio(source, arm=arm, limits=limits)
                    assert counted.call_count == outcome["native_calls_total"] <= ALLOWANCE
                    outcome["elapsed_seconds"] = time.perf_counter()-tick
                    with patch.object(independent, "independent_step", wraps=independent.independent_step) as external:
                        outcome["attempt_audits"] = paid.audit_all(source, outcome)
                    outcome["attempt_audit_calls"] = external.call_count
                    candidates = outcome["proposal"].pop("candidates")
                    outcome["proposal"]["candidate_ids"] = [c["candidate_id"] for c in candidates]
                    for candidate in candidates:
                        key = candidate["candidate_id"]
                        if key in registry:
                            assert ac.digest(registry[key]) == ac.digest(candidate)
                        registry[key] = candidate
                    comparison["arms"][arm] = outcome
                a, b, c = (comparison["arms"][arm] for arm in ARMS)
                assert set(a["proposal"]["candidate_ids"]) <= set(b["proposal"]["candidate_ids"]) <= set(c["proposal"]["candidate_ids"])
                row["comparisons"].append(comparison)
                print(json.dumps({"case": case["id"], "box": box,
                    "found": {arm: bool(comparison["arms"][arm]["certificate"]) for arm in ARMS},
                    "calls": {arm: comparison["arms"][arm]["native_calls_total"] for arm in ARMS}}), flush=True)
            # Deliberately after every arm/box decision for this source.
            with patch.object(independent, "independent_step", wraps=independent.independent_step) as external:
                row["proposal_audits"] = audit_registry(source, registry)
            row["proposal_audit_calls"] = external.call_count
            row["candidate_registry"] = registry
            record["cases"].append(row)
        totals = {}
        keys = sorted({(r["stratum"], c["box"]) for r in record["cases"] for c in r["comparisons"]})
        for stratum, box in keys:
            comparisons = [c for r in record["cases"] if r["stratum"] == stratum
                           for c in r["comparisons"] if c["box"] == box]
            totals[stratum+":"+box] = {}
            for arm in ARMS:
                outcomes = [c["arms"][arm] for c in comparisons]
                reasons = sorted({d["reason"] for o in outcomes for d in o["decisions"]})
                totals[stratum+":"+box][arm] = {
                    "cases": len(outcomes), "found": sum(bool(o["certificate"]) for o in outcomes),
                    "author_native_calls": sum(o["native_calls_total"] for o in outcomes),
                    "attempt_audit_calls": sum(o["attempt_audit_calls"] for o in outcomes),
                    "abstract_steps": sum(o["abstract_steps"] for o in outcomes),
                    "complete_family": sum(o["enumeration_complete_under_box"] for o in outcomes),
                    "decisions": {reason: sum(d["reason"] == reason for o in outcomes for d in o["decisions"]) for reason in reasons}}
        record.update(status="completed", totals=totals,
                      proposal_audit_calls=sum(r["proposal_audit_calls"] for r in record["cases"]))
    except Exception as error:
        record.update(status="failed", failure={"class": type(error).__name__, "message": str(error)})
        raise
    finally:
        record["elapsed_seconds"] = time.perf_counter()-start
        install(ROOT/f"theory283-ac-attempt-{index:03d}.json", record)
    install(ROOT/"theory283-ac.json", record)
    return record["totals"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("freeze", "run"))
    args = parser.parse_args()
    print(json.dumps(freeze() if args.mode == "freeze" else run(), sort_keys=True))
