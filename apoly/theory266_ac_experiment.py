"""Frozen Theory266 AC acquisition comparison; stdout only; siblings read-only."""
from __future__ import annotations

from dataclasses import asdict, replace
import hashlib
import json
from pathlib import Path

import theory264_ac_receiver as ac
import theory265_ac_substitution as sub
from theory265_ac_experiment import audit, pack_arcs, pin, reject
import theory266_ac_acquisition as aq

ROOT = Path(__file__).resolve().parents[1]


def finite_image(source):
    """A nonidentity quotient witness; independently evaluated permutations."""
    identity = tuple(range(5))
    x, y = (1, 0, 3, 2, 4), (0, 2, 4, 3, 1)

    def multiply(a, b):
        return tuple(a[b[i]] for i in range(5))

    def inverse(a):
        return tuple(a.index(i) for i in range(5))

    values = {1: x, -1: inverse(x), 2: y, -2: inverse(y)}
    images = []
    for word in source:
        value = identity
        for letter in word:
            value = multiply(value, values[letter])
        images.append(value)
    assert all(value == identity for value in images)
    assert x != identity
    closure, queue = {identity}, [identity]
    while queue:
        state = queue.pop()
        for generator in (x, y):
            target = multiply(state, generator)
            if target not in closure:
                closure.add(target)
                queue.append(target)
    return {"degree": 5, "generator_images": [x, y], "relator_images": images,
            "composition": "(a b)(i)=a(b(i)); letters multiplied left to right",
            "generated_image_order": len(closure), "nonidentity_generator": True,
            "authority": "exact finite quotient certificate: this presentation is nontrivial, not a bounded-search obstruction"}


def bounds(packet):
    m = len(packet.source[packet.helper_row])
    q = packet.source[packet.target_row]
    n = sum(abs(letter) == packet.generator for letter in q)
    b = len(q) + n * max(m - 2, 0)
    atoms = n * (2 * b + 2 * m + 1) + (m - 1) * (2 * m - 1) + 4
    peak = 3 * (b + m) + 1
    return {"helper_length_m": m, "initial_occurrences_N": n, "projected_word_bound_B": b,
            "native_atom_bound": atoms, "peak_total_length_bound": peak,
            "work_bound": (atoms + 1) * peak}


def build():
    freeze_path = ROOT / 'theory266-ac-freeze.json'
    freeze = json.loads(freeze_path.read_text())
    limits = ac.Limits(**freeze['limits'])
    acquisition_limits = aq.AcquisitionLimits(**freeze['acquisition'])
    budget = freeze['native_probe_budget']
    results = []
    for case in freeze['cases']:
        source = tuple(tuple(word) for word in case['source'])
        packet = aq.acquire(source, acquisition_limits)
        row = {"id": case['id'], "source": source, "acquisition": asdict(packet)}
        if packet.status == 'acquired':
            cert, costs = aq.compile_acquisition(packet, budget=budget, limits=limits)
            theorem = bounds(packet)
            assert cert.atomic_length <= theorem['native_atom_bound']
            assert cert.peak_total_length <= theorem['peak_total_length_bound']
            assert cert.work <= theorem['work_bound']
            row['producer'] = {"status": "found", "certificate": asdict(cert),
                               "costs": costs, "theorem_bounds": theorem, "independent_audit": audit(cert)}
        else:
            row['producer'] = {"status": "bounded_stop", "atomic_probes": 0,
                               "reopening": ["a different witness-acquisition grammar", "checked preliminary native transformations", "non-unique-occurrence producer"],
                               "claim": "only this four-scan producer failed; no AC or triviality conclusion"}
        atomic = ac.search(source, target=(), spec=ac.STABLE, budget=budget,
                           limits=limits, ordering=freeze['atomic_baseline_ordering'])
        baseline = asdict(atomic)
        baseline['proof_arcs'] = pack_arcs(atomic.proof_arcs)
        baseline['final_replay_atoms_outside_probe_budget'] = atomic.certificate.atomic_length if atomic.certificate else 0
        if atomic.certificate:
            baseline['independent_audit'] = audit(atomic.certificate)
        else:
            baseline['reopening'] = ["more native probes", "different native move ordering", "wider limits", "checked symbolic acquisition"]
            baseline['claim'] = "not returned by this finite search; not non-reachability"
        row['atomic_baseline'] = baseline
        results.append(row)
    controls = []
    for case in freeze['controls']:
        source = tuple(tuple(word) for word in case['source'])
        packet = aq.acquire(source, acquisition_limits)
        row = {"id": case['id'], "acquisition": asdict(packet)}
        if case['id'] == 'unimodular-nontrivial-finite-image':
            assert abs(packet.determinant) == 1
            row['nontriviality_certificate'] = finite_image(source)
        else:
            row['nontriviality_certificate'] = {"abelianization": "Z/2 × Z/2", "determinant": packet.determinant}
        controls.append(row)
    source = ((2, 1, 1), (1, 2, -1, -1, -2, 1, 1))
    packet = aq.acquire(source)
    cert, _ = aq.compile_acquisition(packet)
    hostiles = {
        "boolean_letter": reject(lambda: aq.acquire(((True,), (2,)))),
        "out_of_rank": reject(lambda: aq.acquire(((3,), (2,)))),
        "unreduced": reject(lambda: aq.acquire(((1, -1), (2,)))),
        "wrong_rank": reject(lambda: aq.acquire(((1,),))),
        "boolean_acquisition_budget": reject(lambda: aq.acquire(source, replace(acquisition_limits, max_occurrence_rewrites=True))),
        "forged_factor": reject(lambda: aq.compile_acquisition(replace(packet, witness=replace(packet.witness, word=(1,))))),
        "forged_native_cost": reject(lambda: ac.check_certificate(replace(cert, work=1))),
        "native_budget_exhaustion": reject(lambda: aq.compile_acquisition(packet, budget=1)),
    }
    partials = [asdict(aq.acquire(source, replace(acquisition_limits, max_occurrence_rewrites=cap))) for cap in (0, 1)]
    partials.append(asdict(aq.acquire(source, replace(acquisition_limits, max_intermediate_word_length=1))))
    partials.append(asdict(aq.acquire(((2, -1, -1, -2, 1), (1, 1, 2, 1, 1)),
                                    replace(acquisition_limits, max_intermediate_word_length=5))))
    local = ['theory266-ac-freeze.json', 'apoly/theory266_ac_inputs.py', 'apoly/theory266_ac_acquisition.py',
             'apoly/theory266_ac_experiment.py', 'apoly/test_theory266_ac.py',
             'apoly/theory264_ac_receiver.py', 'apoly/theory265_ac_substitution.py',
             'apoly/theory265_ac_experiment.py', 'apoly/presentation_residual_core.py']
    sibling = ROOT.parent / 'Andrews-Curtis'
    sibling_files = ['competition/tools/verifier/core.py', 'competition/tools/verifier/stable_core.py',
                     'competition/tools/verifier/data/move_spec.json', 'competition/tools/verifier/data/stable_move_spec.json']
    return {
        "schema": "theory266-ac-input-only-witness-acquisition-v2", "baseline": freeze['baseline'],
        "retained_predecessors": ["theory266-ac.json"],
        "revision": "Also enforce the acquisition word-length cap on the initial target and derived defining word, before rewriting. Retain both this early rejection and an actual length-increasing rejected proposal. Add the finite-image unit test. Frozen inputs, acquired witnesses, native paths and comparison outcomes unchanged.",
        "automatic_promotions": 0, "source_input_digest": hashlib.sha256(freeze_path.read_bytes()).hexdigest(),
        "pins": [pin(ROOT / p) for p in local] + [pin(sibling / p) for p in sibling_files],
        "cases": results, "nontrivial_controls": controls, "typed_hostiles": hostiles,
        "retained_partial_acquisitions": partials,
        "evaluation": {"producer_successes": sum(r['producer']['status'] == 'found' for r in results),
                       "baseline_successes": sum(r['atomic_baseline']['status'] == 'found' for r in results),
                       "native_probe_budget_per_arm": budget, "limits": asdict(limits),
                       "information_and_cost_guard": freeze['comparison'],
                       "acquisition_counter_scope": "The named word scans, free-reduction calls/input letters, and equality checks are counted; input validation, tuple copying, arithmetic, compiler's independent witness validation, final replay and independent audits are not in these preprocessing counters. Not a CPU or total-instruction measure.",
                       "baseline_guard": "Frozen Theory264 257-move enumerator includes invalid rank/deletion moves; not a tuned symbolic solver. All attempted native atoms including invalid ones consume budget; all accepted arcs retained.",
                       "exposure": freeze['exposure'], "training": "none", "whole_lineage_holdout": False,
                       "temporal_holdout": False, "effective_independent_success_families_at_most": 1,
                       "RL_return_conditioned_readiness": "not met; no training enabled"},
        "trajectory_export": [{"family": "raw-rank-two-unique-occurrence-witness-acquisition", "instance": r['id'],
                               "receiver": ac.STABLE, "source": r['source'], "target": (),
                               "moves": r['producer']['certificate']['moves'],
                               "native_trace_digest": r['producer']['certificate']['states_digest'],
                               "authority": "native exact computational certificate; written acquisition theorem separate"}
                              for r in results if r['producer']['status'] == 'found'],
        "retained_development_attempts": [
            "First package-style test import encountered absent optional sympy in apoly/__init__.py; standalone module execution avoids unrelated dependency; no solver execution occurred in that failed attempt.",
            "Initial test-count expectation 3616/97 was wrong: actual frozen exhaustive loop contains 2576 acquisitions/69 sampled native replays. Expected count corrected without modifying inputs or solver.",
            "Initial growth assertion targeted spelled-nonmonotone-positive, which actually shortens 7→6→1; switched assertion to already frozen hash-reservoir-00 (5→8→1). No inputs or solver changed."
        ],
        "remaining_debt": ["no witness producer for five frozen nonsingle-occurrence reservoir tuples", "no arbitrary normal-closure search", "no general geometry acquisition or thickenability recognizer", "no general ordinary/stable AC", "no ordinary rank-two certificate inferred from stable deletion", "no Python-to-Lean bridge", "no general search speedup or learned-policy advantage"]}


if __name__ == '__main__':
    print(json.dumps(build(), sort_keys=True, indent=2))
