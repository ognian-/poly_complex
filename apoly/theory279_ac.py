"""Paid cyclic-streaming substitution in the ordinary rank-two AC receiver.

Recognition is not a native move. Every mutation, including cyclic exposure,
is emitted as an actual one of the fourteen native IDs and replayed.
"""
from __future__ import annotations

from dataclasses import asdict
import argparse
import hashlib
import itertools
import json
from pathlib import Path
import time
from unittest.mock import patch

import theory264_ac_receiver as ac
import theory271_ac as pool
import theory272_ac as inherited
import theory273_ac as policies
import test_theory270_ac_independent as independent

ROOT = Path(__file__).resolve().parents[1]
DESIGN = ROOT / "theory279-ac-design.json"
SALT = "theory279-cyclic-stream-v1:"
LIMITS = ac.Limits(64, 48, 3072)
ALLOWANCE = 4096
ARMS = ("plain", "C2-single", "restored-factor", "cyclic-stream")


def exponent(word, generator):
    return sum(1 if a > 0 else -1 for a in word if abs(a) == generator)


def power(generator, amount):
    return ((generator if amount >= 0 else -generator),) * abs(amount)


def recognize(source):
    ac.validate_state(source, ac.ORDINARY)
    matrix = [[exponent(w, g) for g in (1, 2)] for w in source]
    determinant = matrix[0][0]*matrix[1][1] - matrix[0][1]*matrix[1][0]
    if abs(determinant) != 1:
        raise ac.GuardError("non-unimodular abelianization")
    cores, letter_visits = [], 0
    for row, word in enumerate(source):
        cut = 0
        while len(word)-2*cut > 1 and word[cut] == -word[-cut-1]:
            cut += 1
        core = word[cut:len(word)-cut] if cut else word
        cores.append({"row": row, "cut": cut, "core": core})
        for generator in (1, 2):
            letter_visits += len(core)
            offsets = [i for i, a in enumerate(core) if abs(a) == generator]
            if len(offsets) != 1:
                continue
            offset = offsets[0]
            epsilon = 1 if core[offset] > 0 else -1
            other = 3-generator
            p, q = exponent(core[:offset], other), exponent(core[offset+1:], other)
            d = p+q
            active = source[1-row]
            locations = [i for i, a in enumerate(active) if abs(a) == generator]
            scanned = len(active)-locations[0] if locations else 0
            m = len(locations)
            opposite = sum(active[i] != epsilon*generator for i in locations)
            projected_exponent = exponent(active, other)-epsilon*d*exponent(active, generator)
            assert abs(projected_exponent) == 1
            signs = int(epsilon < 0)+int(projected_exponent < 0)
            swap = int(generator != row+1)
            streaming_atoms = scanned if d == 0 else scanned+m*abs(d)+2*opposite
            clear_atoms = abs(d)+1 if d else 0
            atoms = cut+abs(q)+streaming_atoms+clear_atoms+signs+5*swap
            length = sum(map(len, source))
            peak_bound = max(length+m*max(abs(d)-1, 0), 4 if swap else 0)
            return {"helper_row": row, "active_row": 1-row,
                    "generator": generator, "other_generator": other,
                    "epsilon": epsilon, "conjugator": word[:cut], "core": core,
                    "p": p, "q": q, "d": d, "E": projected_exponent,
                    "active_occurrences": m, "opposite_occurrences": opposite,
                    "scanned_letters": scanned, "sign_inversions": signs,
                    "row_swap": bool(swap), "determinant": determinant,
                    "exact_streaming_atoms": atoms,
                    "peak_bound": peak_bound, "work_bound": (atoms+1)*peak_bound,
                    "scan_core_letter_visits": letter_visits,
                    "exponent_input_letter_visits": 2*length+2*len(active),
                    "cyclic_cores_seen": cores}
    raise ac.GuardError("no unique occurrence in either cyclic core")


class Halt(Exception):
    pass


class Emitter:
    def __init__(self, source, limits, allowance):
        self.source = self.state = source
        self.limits, self.allowance = limits, allowance
        self.moves, self.states, self.phases = [], [source], []
        self.calls = 0
        self.work = self.peak = sum(map(len, source))

    def emit(self, move, phase):
        if len(self.moves) >= self.limits.max_path_length:
            raise Halt("atom_cap")
        # Reserve a full replay of every emitted prefix. Legal no-ops cost too.
        if 2*(len(self.moves)+1) > self.allowance:
            raise Halt("native_allowance_including_replay")
        move_id = ac.move_table(ac.ORDINARY).index(move)
        self.calls += 1
        self.state = ac.apply(self.state, move_id)
        self.moves.append(move_id)
        self.states.append(self.state)
        self.phases.append(phase)
        length = sum(map(len, self.state))
        self.work += length
        self.peak = max(self.peak, length)
        if self.peak > self.limits.max_total_relator_length:
            raise Halt("peak_cap")
        if self.work > self.limits.max_work:
            raise Halt("work_cap")

    def conjugate(self, row, letter, phase):
        self.emit(ac.Move("conjugate", row, letter=letter), phase)

    def multiply(self, row, sign, phase):
        self.emit(ac.Move("multiply", row, 1-row, sign), phase)

    def factor(self, row, sign, conjugator, phase):
        # Exactly Theory265's unchanged-row factor construction.
        for a in reversed(conjugator):
            self.conjugate(1-row, a, phase)
        self.multiply(row, sign, phase)
        for a in conjugator:
            self.conjugate(1-row, -a, phase)


def compile_source(source, *, arm="cyclic-stream", limits=LIMITS,
                   allowance=ALLOWANCE, target=ac.TARGET):
    if arm not in ("cyclic-stream", "restored-factor"):
        raise ac.GuardError("unknown structured compiler")
    if type(allowance) is not int or allowance < 0:
        raise ac.GuardError("nonnegative literal native allowance required")
    if target != ac.TARGET:
        raise ac.GuardError("literal positive ordered target required")
    ac.replay(source, (), limits=limits)
    meter = Emitter(source, limits, allowance)
    result = {"arm": arm, "source": source, "target": target,
              "limits": asdict(limits), "native_allowance": allowance,
              "certificate": None, "automatic_promotions": 0}
    try:
        data = recognize(source)
    except ac.GuardError as error:
        result.update(status="guard_rejected", reason=str(error),
                      native_calls_total=0, native_execution_calls=0,
                      native_replay_calls=0, recognition=None)
        return result
    result["recognition"] = data
    row, active = data["helper_row"], data["active_row"]
    a, b, epsilon, d = (data[k] for k in ("generator", "other_generator", "epsilon", "d"))
    identities = []
    try:
        for letter in data["conjugator"]:
            meter.conjugate(row, -letter, "cyclic-core-exposure")
        for letter in reversed(power(b, data["q"])):
            meter.conjugate(row, letter, "triangular-normalization")
        assert meter.state[row] == power(b, d)+(epsilon*a,)
        if arm == "cyclic-stream":
            original, carry = source[active], 0
            count = data["scanned_letters"]
            for offset in range(len(original)-1, len(original)-count-1, -1):
                letter = original[offset]
                sign = 1 if letter > 0 else -1
                if abs(letter) == b:
                    meter.conjugate(active, letter, "stream-b")
                    carry += sign
                elif d == 0:
                    meter.multiply(active, -sign*epsilon, "stream-a-singleton")
                else:
                    opposite = sign != epsilon
                    if opposite:
                        meter.conjugate(row, epsilon*a, "stream-helper-turn")
                    meter.multiply(active, 1 if opposite else -1, "stream-substitute")
                    appended = d if opposite else -d
                    for turn in power(b, appended):
                        meter.conjugate(active, turn, "stream-power-rotation")
                    if opposite:
                        meter.conjugate(row, -epsilon*a, "stream-helper-restore")
                    carry += appended
                expected = ac.free_reduce(power(b, carry)+original[:offset])
                assert meter.state[active] == expected
                assert meter.state[row] == power(b, d)+(epsilon*a,)
                identities.append({"processed_original_offset": offset, "carry": carry,
                                   "prefix": original[:offset], "literal_active": expected})
        else:
            while any(abs(letter) == a for letter in meter.state[active]):
                old = meter.state[active]
                offset = next(i for i, letter in enumerate(old) if abs(letter) == a)
                suffix = old[offset+1:]
                same = old[offset] == epsilon*a
                conjugator = ac.free_reduce(ac.inverse(suffix)+(power(b, -d) if not same else ()))
                meter.factor(active, -1 if same else 1, conjugator, "restored-factor-substitute")
        assert meter.state[active] == power(b, data["E"])
        if d:
            if arm == "cyclic-stream":
                meter.conjugate(row, epsilon*a, "singleton-clear-rotate")
                for _ in range(abs(d)):
                    meter.multiply(row, -(1 if d > 0 else -1)*data["E"], "singleton-clear")
            else:
                while any(abs(letter) == b for letter in meter.state[row]):
                    old = meter.state[row]
                    offset = next(i for i, letter in enumerate(old) if abs(letter) == b)
                    sign = -(1 if old[offset] > 0 else -1)*data["E"]
                    meter.factor(row, sign, ac.inverse(old[offset+1:]), "restored-factor-clear")
        for address in range(2):
            assert len(meter.state[address]) == 1
            if meter.state[address][0] < 0:
                meter.emit(ac.Move("invert", address), "sign-alignment")
        if meter.state != ac.TARGET:
            assert meter.state == ((2,), (1,))
            for move_id in (2, 5, 2, 9, 1):
                meter.emit(ac.decode(move_id, ac.ORDINARY), "paid-row-alignment")
        certificate = ac.replay(source, meter.moves, target=target, limits=limits)
        if arm == "cyclic-stream":
            assert certificate.atomic_length == data["exact_streaming_atoms"]
            assert certificate.peak_total_length <= data["peak_bound"]
            assert certificate.work <= data["work_bound"]
        result.update(status="found", reason=None, certificate=asdict(certificate),
                      native_replay_calls=len(meter.moves))
    except Halt as error:
        result.update(status="bounded_stop", reason=str(error), native_replay_calls=0)
    result.update(native_execution_calls=meter.calls,
                  native_calls_total=meter.calls+result["native_replay_calls"],
                  attempted_native_moves=meter.moves, literal_states=meter.states,
                  phases=meter.phases, streaming_identities=identities,
                  free_word_identity_checks=len(identities),
                  free_word_identity_input_letters=sum(abs(i["carry"])+len(i["prefix"]) for i in identities),
                  observed_peak=meter.peak, observed_work=meter.work,
                  reopening=[] if result["certificate"] else
                      ["native caps or allowance", "different structured producer"])
    assert result["native_calls_total"] <= allowance
    return result


def signed_key(source):
    return min(inherited.action(source, element) for element in policies.GROUP)


def raw_unique(source):
    return any(sum(abs(a) == g for a in word) == 1 for word in source for g in (1, 2))


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def install(path, value):
    with Path(path).open("x") as stream:
        json.dump(value, stream, sort_keys=True, indent=2)
        stream.write("\n")


def select_cases():
    excluded = set()
    historical = [f"theory{n}-ac-freeze.json" for n in range(265, 274)]+["theory274-ac-design.json"]
    def collect(value):
        if isinstance(value, dict):
            s = value.get("source")
            if isinstance(s, list) and len(s) == 2 and all(isinstance(w, list) for w in s):
                if all(type(a) is int and abs(a) in (1, 2) for w in s for a in w):
                    source = tuple(tuple(w) for w in s)
                    if all(ac.free_reduce(w) == w for w in source):
                        excluded.add(signed_key(source))
            for child in value.values():
                collect(child)
        elif isinstance(value, list):
            for child in value:
                collect(child)
    for name in historical:
        collect(json.loads((ROOT/name).read_text()))
    candidates = {"raw-unique": [], "cyclic-core-only": []}
    for source in pool.exact_length_states(10):
        shapes = tuple(map(len, source))
        if shapes not in ((3, 7), (4, 6), (6, 4), (7, 3), (5, 5)):
            continue
        matrix = [[exponent(w, g) for g in (1, 2)] for w in source]
        if abs(matrix[0][0]*matrix[1][1]-matrix[0][1]*matrix[1][0]) != 1:
            continue
        raw = raw_unique(source)
        if (shapes == (5, 5)) == raw:
            continue
        try:
            data = recognize(source)
        except ac.GuardError:
            continue
        if raw and (data["d"] == 0 or data["active_occurrences"] < 2):
            continue
        key = signed_key(source)
        if key in excluded:
            continue
        score = hashlib.sha256((SALT+json.dumps(source, separators=(",", ":"))).encode()).hexdigest()
        candidates["raw-unique" if raw else "cyclic-core-only"].append((score, source, key))
    cases = []
    counts = {}
    for stratum, rows in candidates.items():
        counts[stratum] = {"literal_candidates": len(rows), "signed_orbits": len({r[2] for r in rows})}
        seen = set()
        for score, source, key in sorted(rows):
            if key in seen:
                continue
            seen.add(key)
            cases.append({"id": f"{stratum}-{len(seen)-1:02d}", "stratum": stratum,
                          "source": source, "signed_orbit_key": key, "selection_hash": score})
            if len(seen) == 6:
                break
        assert len(seen) == 6
    return cases, counts, historical, excluded


def freeze():
    started = time.perf_counter()
    with patch.object(ac, "apply", side_effect=AssertionError("native move during freeze")):
        cases, counts, historical, excluded = select_cases()
    pins = historical+["theory279-ac-design.md", "apoly/theory279_ac.py", "apoly/test_theory279_ac.py",
                       "apoly/theory264_ac_receiver.py", "apoly/presentation_residual_core.py",
                       "apoly/theory265_ac_substitution.py", "apoly/theory266_ac_acquisition.py",
                       "apoly/theory270_ac.py", "apoly/theory271_ac.py", "apoly/theory272_ac.py",
                       "apoly/theory273_ac.py", "apoly/test_theory270_ac_independent.py"]
    value = {"schema": "Theory279ACDesign-v1", "baseline": "bc224f56132d652ea8eb3d18b9de4e9fd31a8e06",
             "salt": SALT, "cases": cases, "candidate_counts": counts,
             "excluded_signed_orbits": sorted(excluded), "arms": ARMS,
             "native_limits": asdict(LIMITS), "native_allowance": ALLOWANCE,
             "repetitions": 1, "native_moves_before_freeze": 0,
             "selection_native_calls": 0, "selection_seconds": time.perf_counter()-started,
             "pins": {p: sha(ROOT/p) for p in pins}, "automatic_promotions": 0}
    install(DESIGN, value)
    return {"design_sha256": sha(DESIGN), "cases": len(cases), "counts": counts}


def audit(source, result):
    certificate = result.get("certificate")
    if certificate is None:
        moves = result.get("attempted_native_moves", ())
    else:
        moves = certificate["moves"]
    trace = independent.independent_trace(source, moves)
    if certificate:
        assert trace["target"] == ac.TARGET
        for key in ("atomic_length", "peak_total_length", "work"):
            assert trace[key] == certificate[key]
        assert ac.digest(trace["states"]) == certificate["states_digest"]
    if "literal_states" in result:
        assert trace["states"] == result["literal_states"]
    return {"native_calls": len(moves), "literal_target": trace["target"],
            "states_digest": ac.digest(trace["states"]),
            "positive_certificate": certificate is not None,
            "authority": "inherited independent T270 implementation, not fresh mathematical lineage"}


def run_arm(source, arm):
    if arm in ("cyclic-stream", "restored-factor"):
        return compile_source(source, arm=arm)
    if arm == "C2-single":
        result = policies.run_arm(source, arm=arm, allowance=ALLOWANCE, limits=LIMITS)
        selected = result["selected_certificate"]
        result["certificate"] = selected["certificate"] if selected else None
        return result
    result = inherited.search(source, arm="literal", budget=ALLOWANCE-LIMITS.max_path_length,
                              limits=LIMITS, target=ac.TARGET)
    result["native_calls_total"] = result["native_calls"]+result["final_replay_native_calls"]
    return result


def run():
    import unittest
    import test_theory279_ac as test_module
    frozen = json.loads(DESIGN.read_text())
    for name, digest in frozen["pins"].items():
        assert sha(ROOT/name) == digest, "changed frozen dependency: "+name
    index = 1
    while (ROOT/f"theory279-ac-attempt-{index:03d}.json").exists():
        index += 1
    record = {"schema": "Theory279ACExperiment-v1", "status": "started",
              "design_sha256": sha(DESIGN), "automatic_promotions": 0, "cases": []}
    started = time.perf_counter()
    try:
        with patch.object(ac, "apply", wraps=ac.apply) as counted:
            with patch.object(independent, "independent_step", wraps=independent.independent_step) as audit_counted:
                suite = unittest.defaultTestLoader.loadTestsFromTestCase(test_module.StreamTests)
                tested = unittest.TextTestRunner(verbosity=1).run(suite)
        record["tests"] = {"run": tested.testsRun, "failures": len(tested.failures),
                           "errors": len(tested.errors), "author_native_calls": counted.call_count,
                           "independent_native_calls": audit_counted.call_count,
                           "exhaustive": test_module.EXHAUSTIVE}
        assert tested.wasSuccessful()
        for i, case in enumerate(frozen["cases"]):
            source = tuple(tuple(w) for w in case["source"])
            row = {**case, "arms": {}, "audit": {}}
            for arm in ARMS[i % len(ARMS):]+ARMS[:i % len(ARMS)]:
                tick = time.perf_counter()
                with patch.object(ac, "apply", wraps=ac.apply) as counted:
                    outcome = run_arm(source, arm)
                assert counted.call_count == outcome["native_calls_total"] <= ALLOWANCE
                outcome["elapsed_seconds"] = time.perf_counter()-tick
                outcome["instrumented_author_native_calls"] = counted.call_count
                row["arms"][arm] = outcome
                with patch.object(independent, "independent_step", wraps=independent.independent_step) as counted:
                    checked = audit(source, outcome)
                assert counted.call_count == checked["native_calls"]
                row["audit"][arm] = checked
            record["cases"].append(row)
            print(json.dumps({"case": case["id"], "status": {a: row["arms"][a]["status"] for a in ARMS}}), flush=True)
        record["totals"] = {a: {"found": sum(r["arms"][a]["certificate"] is not None for r in record["cases"]),
                                  "author_native_calls": sum(r["arms"][a]["native_calls_total"] for r in record["cases"]),
                                  "independent_native_calls": sum(r["audit"][a]["native_calls"] for r in record["cases"])}
                            for a in ARMS}
        record["status"] = "completed"
    except Exception as error:
        record["status"] = "failed"
        record["failure"] = {"class": type(error).__name__, "message": str(error)}
        raise
    finally:
        record["elapsed_seconds"] = time.perf_counter()-started
        install(ROOT/f"theory279-ac-attempt-{index:03d}.json", record)
    install(ROOT/"theory279-ac.json", record)
    return record["totals"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("freeze", "run"))
    mode = parser.parse_args().mode
    print(json.dumps(freeze() if mode == "freeze" else run(), sort_keys=True))
