"""Fresh finite tests, with all test-native calls instrumented and reported."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import json
from pathlib import Path
import time
import unittest
from unittest.mock import patch

import theory264_ac_receiver as ac
import theory272_ac as old
import theory272_ac_alignment_validation as old_alignment
import theory273_ac as new
import test_theory270_ac_independent as independent
from theory257_adjudication import install, json_data

ROOT = Path(__file__).resolve().parents[1]


class EndpointAlignment(unittest.TestCase):
    def test_inverse_all_eight(self):
        for g in new.GROUP:
            inverse = new.inverse_element(g)
            self.assertEqual(old.compose(g, inverse), new.IDENTITY)
            self.assertEqual(old.compose(inverse, g), new.IDENTITY)
            source = ((1, 2, 1), (-2, 1))
            self.assertEqual(old.action(old.action(source, g), inverse), source)
        self.assertNotEqual(new.inverse_element(((1, 0), (1, -1))), ((1, 0), (1, -1)))

    def test_move_permutation_matches_independent_alignment(self):
        for g in new.GROUP:
            moves = tuple(new.uncorrected_move(m, g) for m in range(14))
            self.assertEqual(set(moves), set(range(14)))
            self.assertEqual(moves, tuple(old_alignment.uncorrected_move(m, g) for m in range(14)))

    def test_finite_boundary_formula_independent(self):
        for source in independent.independent_states(2):
            for path in ((), (2,), (4,), (6, 13), (2, 4, 6, 1)):
                original = independent.independent_trace(source, path)
                for g in new.GROUP:
                    transformed = old_alignment.signed_state(source, g)
                    trace = independent.independent_trace(transformed, new.boundary_path(path, g))
                    q = sum(e == -1 for e in g[1])
                    self.assertEqual(trace['target'], old_alignment.signed_state(original['target'], g))
                    self.assertEqual(trace['atomic_length'], len(path) + 2*q)
                    self.assertEqual(trace['peak_total_length'], original['peak_total_length'])
                    self.assertEqual(trace['work'], original['work'] + q*(sum(map(len, source))
                                                                        + sum(map(len, original['target']))))

    def test_reserved_resource_caps(self):
        source = ((1, 2, 1, 2), (1, -2, 1, -2))
        for g in new.GROUP:
            q = sum(e == -1 for e in g[1])
            self.assertEqual(asdict(new.interior_limits(source, g)), {
                'max_path_length': 7-2*q, 'max_total_relator_length': 10, 'max_work': 58-10*q})
        self.assertIsNone(new.interior_limits(ac.TARGET, ((0, 1), (-1, -1)), ac.Limits(3, 2, 20)))

    def test_literal_target_guard(self):
        for arm in new.ARMS:
            for target in (((2,), (1,)), ((-1,), (2,)), ((-1,), (-2,))):
                with self.assertRaises(ac.GuardError):
                    new.run_arm(ac.TARGET, arm=arm, target=target)

    def test_invalid_inputs(self):
        for budget in (-1, True, 1.5):
            with self.assertRaises(ac.GuardError):
                new.run_arm(ac.TARGET, allowance=budget)
        with self.assertRaises(ac.GuardError):
            new.run_arm(ac.TARGET, arm='free-signed-quotient')
        with self.assertRaises(ac.GuardError):
            new.boundary_path((True,), new.IDENTITY)

    def test_instrumented_call_ceiling(self):
        for arm in new.ARMS:
            for source in (ac.TARGET, ((-1,), (1, 2)), ((-1,), (-2,))):
                for allowance in (0, 7, 24, 128):
                    with patch.object(ac, 'apply', wraps=ac.apply) as watched:
                        result = new.run_arm(source, arm=arm, allowance=allowance)
                    self.assertEqual(watched.call_count, result['native_calls_total'])
                    self.assertLessEqual(watched.call_count, allowance)
                    self.assertEqual(sum(w['allocation'] for w in result['workers']), allowance)
                    for item in result['certificates']:
                        cert = item['certificate']
                        trace = independent.independent_trace(source, cert['moves'])
                        self.assertEqual(trace['target'], ac.TARGET)
                        self.assertEqual(trace['work'], cert['work'])

    def test_tiny_exhausted_queues_against_independent_oracle(self):
        limits = ac.Limits(2, 4, 10)
        for source in (ac.TARGET, ((-1,), (2,)), ((2,), (1,)), ((1, 1), (2, 2))):
            oracle = independent.independent_oracle(source, 2, 4, 10)
            result = new.run_arm(source, allowance=4096, limits=limits)
            self.assertNotEqual(result['status'], 'budget_stop')
            self.assertEqual(result['status'] == 'found', oracle['found'])

    def test_alternate_paths_retained_and_duplicate_control_disclosed(self):
        result = new.run_arm(((-1,), (1, 2)), arm='C2-unsigned-eight', allowance=2048)
        self.assertEqual(len(result['workers']), 8)
        for i in range(2, 8):
            self.assertEqual(result['workers'][i], result['workers'][i % 2])
        self.assertEqual(len(result['certificates']),
                         sum(w['literal_certificate'] is not None for w in result['workers']))
        self.assertFalse(result['signed_orbit_merging'])


def main(record=False):
    start = time.perf_counter_ns()
    with patch.object(ac, 'apply', wraps=ac.apply) as author:
        with patch.object(independent, 'independent_step', wraps=independent.independent_step) as other:
            suite = unittest.defaultTestLoader.loadTestsFromTestCase(EndpointAlignment)
            result = unittest.TextTestRunner(verbosity=2).run(suite)
            receipt = {'schema': 'Theory273ACTests-v1', 'tests': result.testsRun,
                'failures': len(result.failures), 'errors': len(result.errors),
                'author_native_calls': author.call_count,
                'inherited_independent_native_calls': other.call_count,
                'elapsed_ns': time.perf_counter_ns()-start,
                'automatic_promotions': 0}
    if record:
        import hashlib
        receipt['freeze_sha256'] = hashlib.sha256((ROOT/'theory273-ac-freeze.json').read_bytes()).hexdigest()
        install('theory273-ac-tests.json', json_data(receipt))
    print(json.dumps(receipt, sort_keys=True))
    raise SystemExit(0 if result.wasSuccessful() else 1)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--record', action='store_true')
    main(parser.parse_args().record)
