"""Advisory, paid Nielsen-coordinate streaming and cost-aware C2 proposals.

Coordinate words and schedules are symbolic data, not native transitions.
Every actual path construction atom and final replay calls the literal14 kernel.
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
import theory279_ac as old
import theory273_ac as policies
import test_theory270_ac_independent as independent

ROOT = Path(__file__).resolve().parents[1]
DESIGN = ROOT / "theory280-ac-design.json"
LIMITS = ac.Limits(96, 96, 8192)
ALLOWANCE = 4096
EARLY_C2 = 512
ARMS = ("C2-single", "cyclic-stream", "Nielsen-stream", "cost-aware")
BASELINE = "e46e760af8b05f00c936f682456d6a20d09f3776"
SALT = "theory280-paid-coordinate-v1:"


def substitute(word, images, counters=None):
    pieces = [images[abs(a)-1] if a > 0 else ac.inverse(images[abs(a)-1]) for a in word]
    if counters is not None:
        counters["morphism_evaluations"] += 1
        counters["morphism_input_letters"] += len(word)
        counters["morphism_expanded_letters"] += sum(map(len, pieces))
    return ac.free_reduce(a for piece in pieces for a in piece)


def coordinates(path, counters=None):
    """beta and beta^-1 for a word of right Nielsen shears, with both checks.

If beta_new=beta_old o tau, its inverse is tau^-1 o beta_old^-1.
The supplied path is also the literal right-row-multiplication path T->beta(T).
No execution of that path is used for recognition or hidden precomputation.
"""
    if type(path) is not tuple or any(type(m) is not int or m not in (2, 3, 4, 5) for m in path):
        raise ac.GuardError("literal tuple of right Nielsen shear IDs required")
    beta = gamma = ac.TARGET
    for move_id in path:
        move = ac.decode(move_id, ac.ORDINARY)
        tau = list(ac.TARGET)
        tau[move.i] = (move.i+1, move.sign*(move.j+1))
        tau_inv = list(ac.TARGET)
        tau_inv[move.i] = (move.i+1, -move.sign*(move.j+1))
        beta = tuple(substitute(w, beta, counters) for w in tau)
        gamma = tuple(substitute(w, tau_inv, counters) for w in gamma)
    if tuple(substitute(w, gamma, counters) for w in beta) != ac.TARGET or \
       tuple(substitute(w, beta, counters) for w in gamma) != ac.TARGET:
        raise ac.GuardError("two-sided coordinate inverse identity failed")
    return beta, gamma


def coordinate_paths(depth=2):
    if type(depth) is not int or not 0 <= depth <= 4:
        raise ac.GuardError("bounded coordinate depth 0..4 required")
    # Cancelled adjacent shears only duplicate shorter witnesses.
    return tuple(p for n in range(depth+1) for p in itertools.product((2, 3, 4, 5), repeat=n)
                 if all(b != ac.inverse_move(a, ac.ORDINARY) for a, b in zip(p, p[1:])))


def streaming_schedule(source, data):
    """Theorem279's closed-form schedule, without executing native transitions."""
    table = ac.move_table(ac.ORDINARY)
    moves, phases = [], []
    def emit(move, phase):
        moves.append(table.index(move)); phases.append(phase)
    def conj(row, letter, phase):
        emit(ac.Move("conjugate", row, letter=letter), phase)
    def mult(row, sign, phase):
        emit(ac.Move("multiply", row, 1-row, sign), phase)
    row, active = data["helper_row"], data["active_row"]
    a, b, epsilon, d = (data[k] for k in ("generator", "other_generator", "epsilon", "d"))
    for letter in data["conjugator"]:
        conj(row, -letter, "coordinate-cyclic-exposure")
    for letter in reversed(old.power(b, data["q"])):
        conj(row, letter, "coordinate-triangular-normalization")
    original = source[active]
    for offset in range(len(original)-1, len(original)-data["scanned_letters"]-1, -1):
        letter = original[offset]
        sign = 1 if letter > 0 else -1
        if abs(letter) == b:
            conj(active, letter, "coordinate-stream-b")
        elif not d:
            mult(active, -sign*epsilon, "coordinate-stream-singleton")
        else:
            opposite = sign != epsilon
            if opposite:
                conj(row, epsilon*a, "coordinate-helper-turn")
            mult(active, 1 if opposite else -1, "coordinate-substitute")
            for turn in old.power(b, d if opposite else -d):
                conj(active, turn, "coordinate-power-rotation")
            if opposite:
                conj(row, -epsilon*a, "coordinate-helper-restore")
    if d:
        conj(row, epsilon*a, "coordinate-clear-turn")
        for _ in range(abs(d)):
            mult(row, -(1 if d > 0 else -1)*data["E"], "coordinate-clear")
    for address, sign in ((row, epsilon), (active, data["E"])):
        if sign < 0:
            emit(ac.Move("invert", address), "coordinate-sign-alignment")
    if data["row_swap"]:
        for move_id in (2, 5, 2, 9, 1):
            emit(ac.decode(move_id, ac.ORDINARY), "coordinate-row-alignment")
    assert len(moves) == data["exact_streaming_atoms"]
    return tuple(moves), tuple(phases)


def lift_schedule(path, phases, beta, basis_path):
    lifted, lifted_phases = [], []
    table = ac.move_table(ac.ORDINARY)
    for move_id, phase in zip(path, phases):
        move = ac.decode(move_id, ac.ORDINARY)
        if move.kind == "conjugate":
            word = beta[abs(move.letter)-1]
            if move.letter < 0:
                word = ac.inverse(word)
            # C_(a1...ak) = C_a1 o ... o C_ak: execute reversed letters.
            for letter in reversed(word):
                lifted.append(table.index(ac.Move("conjugate", move.i, letter=letter)))
                lifted_phases.append("paid-pullback:"+phase)
        else:
            lifted.append(move_id); lifted_phases.append(phase)
    for move_id in reversed(basis_path):
        lifted.append(ac.inverse_move(move_id, ac.ORDINARY))
        lifted_phases.append("paid-terminal-basis-alignment")
    return tuple(lifted), tuple(lifted_phases)


def propose(source, *, depth=2):
    ac.validate_state(source, ac.ORDINARY)
    counters = dict(morphism_evaluations=0, morphism_input_letters=0,
                    morphism_expanded_letters=0, coordinate_candidates=0,
                    recognizer_calls=0, symbolic_schedule_atoms=0)
    matrix = [[old.exponent(w, g) for g in (1, 2)] for w in source]
    determinant = matrix[0][0]*matrix[1][1]-matrix[0][1]*matrix[1][0]
    paths = coordinate_paths(depth)
    if abs(determinant) != 1:
        return {"status": "guard_rejected", "reason": "non-unimodular abelianization",
                "selected": None, "candidates": [], "non_native": counters, "native_calls_total": 0}
    candidates = []
    for basis_path in paths:
        counters["coordinate_candidates"] += 1
        beta, gamma = coordinates(basis_path, counters)
        moved = tuple(substitute(w, gamma, counters) for w in source)
        counters["recognizer_calls"] += 1
        try:
            data = old.recognize(moved)
        except ac.GuardError:
            continue
        path, phases = streaming_schedule(moved, data)
        lifted, lifted_phases = lift_schedule(path, phases, beta, basis_path)
        counters["symbolic_schedule_atoms"] += len(path)+len(lifted)
        candidates.append({"basis_path": basis_path, "beta": beta, "inverse_beta": gamma,
                           "transformed_source": moved, "recognition": data,
                           "coordinate_path": path, "native_path": lifted,
                           "phases": lifted_phases, "predicted_exact_atoms": len(lifted),
                           "basis_alignment_atoms": len(basis_path)})
    selected = min(candidates, key=lambda c: (c["predicted_exact_atoms"], len(c["basis_path"]),
                                             c["basis_path"], c["native_path"])) if candidates else None
    return {"status": "proposed" if selected else "guard_rejected", "selected": selected,
            "reason": None if selected else "bounded coordinate exposure exhausted",
            "candidates": candidates, "non_native": counters, "native_calls_total": 0,
            "automatic_promotions": 0}


def execute(source, proposal, *, limits=LIMITS, allowance=ALLOWANCE):
    if type(allowance) is not int or allowance < 0:
        raise ac.GuardError("literal nonnegative native allowance required")
    ac.replay(source, (), limits=limits)
    selected = proposal["selected"]
    if selected is None:
        return {"status": "guard_rejected", "reason": proposal["reason"], "certificate": None,
                "native_calls_total": 0, "attempted_native_moves": [], "literal_states": [source]}
    # Rebuild the entire plan; an arbitrary injected schedule is not authorized.
    beta, gamma = coordinates(tuple(selected["basis_path"]))
    moved = tuple(substitute(w, gamma) for w in source)
    data = old.recognize(moved)
    path, phases = streaming_schedule(moved, data)
    lifted, lifted_phases = lift_schedule(path, phases, beta, tuple(selected["basis_path"]))
    if tuple(selected["native_path"]) != lifted or selected["predicted_exact_atoms"] != len(lifted):
        raise ac.GuardError("forged proposal schedule or cost")
    meter = old.Emitter(source, limits, allowance)
    try:
        for move_id, phase in zip(lifted, lifted_phases):
            meter.emit(ac.decode(move_id, ac.ORDINARY), phase)
        certificate = ac.replay(source, meter.moves, target=ac.TARGET, limits=limits)
        result = {"status": "found", "reason": None, "certificate": asdict(certificate),
                  "native_replay_calls": len(meter.moves)}
    except old.Halt as error:
        result = {"status": "bounded_stop", "reason": str(error), "certificate": None,
                  "native_replay_calls": 0}
    result.update(native_execution_calls=meter.calls,
                  native_calls_total=meter.calls+result["native_replay_calls"],
                  attempted_native_moves=meter.moves, literal_states=meter.states,
                  phases=meter.phases, predicted_exact_atoms=len(lifted),
                  observed_peak=meter.peak, observed_work=meter.work,
                  automatic_promotions=0)
    return result


def c2(source, allowance=ALLOWANCE, limits=LIMITS):
    result = policies.run_arm(source, allowance=allowance, limits=limits)
    selected = result["selected_certificate"]
    result["certificate"] = selected["certificate"] if selected else None
    return result


def run_arm(source, arm, *, allowance=ALLOWANCE, limits=LIMITS, target=ac.TARGET):
    if target != ac.TARGET:
        raise ac.GuardError("literal positive ordered target required")
    if type(allowance) is not int or allowance < 0:
        raise ac.GuardError("literal nonnegative native allowance required")
    if arm == "C2-single":
        return c2(source, allowance, limits)
    if arm == "cyclic-stream":
        return old.compile_source(source, allowance=allowance, limits=limits)
    if arm not in ("Nielsen-stream", "cost-aware"):
        raise ac.GuardError("unknown arm")
    proposal = propose(source)
    if arm == "Nielsen-stream":
        return {**execute(source, proposal, limits=limits, allowance=allowance), "proposal": proposal}
    selected = proposal["selected"]
    possible = selected is not None and selected["predicted_exact_atoms"] <= limits.max_path_length \
        and 2*selected["predicted_exact_atoms"] <= allowance
    if not possible:
        return {**c2(source, allowance, limits), "proposal": proposal,
                "policy_decision": "no-fitting-proposal-full-C2"}
    early = min(EARLY_C2, allowance-2*selected["predicted_exact_atoms"])
    searched = c2(source, early, limits)
    incumbent = searched["certificate"]
    # Primary objective A. Equal A is not assumed to improve W or B.
    if incumbent and incumbent["atomic_length"] <= selected["predicted_exact_atoms"]:
        return {**searched, "proposal": proposal,
                "policy_decision": "incumbent-atoms-no-worse-skip-constructor"}
    built = execute(source, proposal, limits=limits,
                    allowance=allowance-searched["native_calls_total"])
    certificates = [r["certificate"] for r in (searched, built) if r["certificate"]]
    certificate = min(certificates, key=lambda c: (c["atomic_length"], c["work"],
                                                  c["peak_total_length"], c["moves"])) if certificates else None
    return {"status": "found" if certificate else "bounded_stop", "certificate": certificate,
            "native_calls_total": searched["native_calls_total"]+built["native_calls_total"],
            "proposal": proposal, "early_C2": searched, "constructed": built,
            "policy_decision": "construct-after-bounded-C2", "automatic_promotions": 0}


def words(length, alphabet=(1, -1, 2, -2)):
    if not length:
        yield (); return
    for prefix in words(length-1, alphabet):
        for letter in alphabet:
            if not prefix or prefix[-1] != -letter:
                yield prefix+(letter,)


def select_cases():
    historical = [f"theory{n}-ac-freeze.json" for n in range(265, 274)] \
        + ["theory274-ac-design.json", "theory279-ac-design.json"]
    excluded = set()
    def collect(value):
        if isinstance(value, dict):
            s = value.get("source")
            if isinstance(s, list) and len(s) == 2 and all(isinstance(w, list) for w in s) \
               and all(type(a) is int and abs(a) in (1, 2) for w in s for a in w):
                source = tuple(tuple(w) for w in s)
                if all(ac.free_reduce(w) == w for w in source):
                    excluded.add(old.signed_key(source))
            for child in value.values(): collect(child)
        elif isinstance(value, list):
            for child in value: collect(child)
    for name in historical:
        collect(json.loads((ROOT/name).read_text()))
    cases, counts = [], {}
    for stratum, lengths, alphabet in (("direct-unique", (3, 5), (1, -1, 2, -2)),
                                      ("cyclic-only", (5, 5), (1, -1, 2, -2)),
                                      ("Nielsen-only", (5, 7), (1, 2))):
        eligible = []
        for source in itertools.product(tuple(words(lengths[0], alphabet)), tuple(words(lengths[1], alphabet))):
            try:
                recognized = old.recognize(source)
            except ac.GuardError:
                recognized = None
            if stratum == "direct-unique" and (recognized is None or not old.raw_unique(source)):
                continue
            if stratum == "cyclic-only" and (recognized is None or old.raw_unique(source)):
                continue
            if stratum == "Nielsen-only" and (recognized is not None or propose(source)["selected"] is None):
                continue
            key = old.signed_key(source)
            if key in excluded: continue
            score = hashlib.sha256((SALT+json.dumps(source, separators=(",", ":"))).encode()).hexdigest()
            eligible.append((score, source, key))
        seen = set()
        counts[stratum] = {"eligible_literals": len(eligible), "eligible_signed_orbits": len({r[2] for r in eligible})}
        for score, source, key in sorted(eligible):
            if key in seen: continue
            seen.add(key)
            cases.append({"id": stratum+"-"+str(len(seen)-1), "stratum": stratum,
                          "source": source, "selection_hash": score, "signed_orbit_key": key})
            if len(seen) == 4: break
        assert len(seen) == 4
    # Fresh spellings preserve inherited exact obstructions under row inversion/conjugation.
    nontrivial = ((1, 1, -2, -2, -2), (1, 1)+(2, -1)*5)
    controls = [((2, 1, 1, -2), (1, 2, 2, -1)),
                (ac.free_reduce((2,)+nontrivial[0]+(-2,)), ac.inverse(nontrivial[1]))]
    for name, source in zip(("abelian-obstruction", "order60-nontrivial"), controls):
        assert old.signed_key(source) not in excluded
        cases.append({"id": name, "stratum": "hostile-nontrivial", "source": source})
    return cases, counts, historical


def freeze():
    started = time.perf_counter()
    with patch.object(ac, "apply", side_effect=AssertionError("native call before freeze")):
        cases, counts, historical = select_cases()
    dependencies = historical+["theory280-ac-design.md", "apoly/theory280_ac.py", "apoly/test_theory280_ac.py",
        "apoly/theory279_ac.py", "apoly/theory264_ac_receiver.py", "apoly/presentation_residual_core.py",
        "apoly/theory270_ac.py", "apoly/theory271_ac.py", "apoly/theory272_ac.py",
        "apoly/theory273_ac.py", "apoly/test_theory270_ac_independent.py"]
    value = {"schema": "Theory280ACDesign-v1", "baseline": BASELINE, "salt": SALT,
             "cases": cases, "candidate_counts": counts, "arms": ARMS,
             "limits": asdict(LIMITS), "allowance": ALLOWANCE, "early_C2": EARLY_C2,
             "coordinate_depth": 2, "native_calls_before_freeze": 0,
             "selection_seconds": time.perf_counter()-started,
             "pins": {p: old.sha(ROOT/p) for p in dependencies}, "automatic_promotions": 0}
    old.install(DESIGN, value)
    return {"sha256": old.sha(DESIGN), "counts": counts, "cases": len(cases)}


def audit_all(source, result):
    audits = {"selected": old.audit(source, result)}
    if result.get("constructed"):
        audits["constructed"] = old.audit(source, result["constructed"])
    if result.get("early_C2"):
        audits["early_C2"] = old.audit(source, result["early_C2"])
    return audits


def run():
    import unittest
    import test_theory280_ac as tests
    frozen = json.loads(DESIGN.read_text())
    for name, digest in frozen["pins"].items():
        assert old.sha(ROOT/name) == digest, "changed dependency: "+name
    index = 1
    while (ROOT/f"theory280-ac-attempt-{index:03d}.json").exists(): index += 1
    record = {"schema": "Theory280ACExperiment-v1", "status": "started",
              "design_sha256": old.sha(DESIGN), "cases": [], "automatic_promotions": 0}
    start = time.perf_counter()
    try:
        with patch.object(ac, "apply", wraps=ac.apply) as native:
            with patch.object(independent, "independent_step", wraps=independent.independent_step) as audit:
                tested = unittest.TextTestRunner(verbosity=1).run(unittest.defaultTestLoader.loadTestsFromTestCase(tests.ProposalTests))
        record["tests"] = {"run": tested.testsRun, "failures": len(tested.failures), "errors": len(tested.errors),
                           "author_native_calls": native.call_count, "independent_native_calls": audit.call_count,
                           "domains": tests.DOMAINS}
        assert tested.wasSuccessful()
        for index_case, case in enumerate(frozen["cases"]):
            source = tuple(tuple(w) for w in case["source"])
            row = {**case, "arms": {}, "audits": {}}
            for arm in ARMS[index_case % len(ARMS):]+ARMS[:index_case % len(ARMS)]:
                tick = time.perf_counter()
                with patch.object(ac, "apply", wraps=ac.apply) as counted:
                    outcome = run_arm(source, arm)
                assert counted.call_count == outcome["native_calls_total"] <= ALLOWANCE
                outcome["elapsed_seconds"] = time.perf_counter()-tick
                row["arms"][arm] = outcome
                with patch.object(independent, "independent_step", wraps=independent.independent_step) as counted:
                    checked = audit_all(source, outcome)
                row["audits"][arm] = {"paths": checked, "native_calls": counted.call_count}
            record["cases"].append(row)
            print(json.dumps({"case": case["id"], "status": {a: row["arms"][a]["status"] for a in ARMS}}), flush=True)
        record["totals"] = {a: {"found": sum(r["arms"][a]["certificate"] is not None for r in record["cases"]),
            "author_native_calls": sum(r["arms"][a]["native_calls_total"] for r in record["cases"]),
            "independent_native_calls": sum(r["audits"][a]["native_calls"] for r in record["cases"]),
            "atoms": sum(r["arms"][a]["certificate"]["atomic_length"] for r in record["cases"] if r["arms"][a]["certificate"]),
            "work": sum(r["arms"][a]["certificate"]["work"] for r in record["cases"] if r["arms"][a]["certificate"])} for a in ARMS}
        record["status"] = "completed"
    except Exception as error:
        record.update(status="failed", failure={"class": type(error).__name__, "message": str(error)})
        raise
    finally:
        record["elapsed_seconds"] = time.perf_counter()-start
        old.install(ROOT/f"theory280-ac-attempt-{index:03d}.json", record)
    old.install(ROOT/"theory280-ac.json", record)
    return record["totals"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("freeze", "run"))
    mode = parser.parse_args().mode
    print(json.dumps(freeze() if mode == "freeze" else run(), sort_keys=True))
