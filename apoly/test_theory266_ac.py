from __future__ import annotations

from dataclasses import replace
import itertools
import json
from pathlib import Path
import unittest

import theory264_ac_receiver as ac
import theory265_ac_substitution as sub
import theory266_ac_acquisition as aq
import theory266_ac_inputs as inputs
import theory266_ac_experiment as experiment

ROOT = Path(__file__).resolve().parents[1]


def power(letter, exponent):
    return (letter if exponent >= 0 else -letter,) * abs(exponent)


class AcquisitionTests(unittest.TestCase):
    def test_prospective_freeze_exact(self):
        self.assertEqual(json.loads((ROOT / 'theory266-ac-freeze.json').read_text()),
                         json.loads(json.dumps(inputs.build_freeze())))

    def test_frozen_instances_and_negative_results(self):
        freeze = json.loads((ROOT / 'theory266-ac-freeze.json').read_text())
        successes = 0
        for row in freeze['cases']:
            source = tuple(tuple(w) for w in row['source'])
            packet = aq.acquire(source)
            if packet.status == 'acquired':
                cert, costs = aq.compile_acquisition(packet)
                self.assertEqual(cert.target, ())
                self.assertEqual(costs['atomic_probes'], cert.atomic_length)
                ac.check_certificate(cert)
                successes += 1
            else:
                self.assertEqual(packet.reason, 'unique-occurrence scan exhausted')
        self.assertEqual(successes, 11)

    def test_exhaustive_local_signs_offsets_and_row_addresses(self):
        checked = native = 0
        for generator, epsilon, a, b, helper_row in itertools.product((1, 2), (1, -1), (-1, 0, 1), (-1, 0, 1), (0, 1)):
            other = 3 - generator
            helper = power(other, a) + (epsilon * generator,) + power(other, b)
            for size in range(1, 5):
                for q in itertools.product((1, -1, 2, -2), repeat=size):
                    if ac.free_reduce(q) != q:
                        continue
                    source = (helper, q) if helper_row == 0 else (q, helper)
                    if abs(inputs.determinant(source)) != 1:
                        continue
                    packet = aq.acquire(source)
                    self.assertEqual(packet.status, 'acquired')
                    sub.evaluate_witness(source, packet.witness, exclude=packet.target_row)
                    self.assertEqual(len(packet.projected_word), 1)
                    checked += 1
                    if checked % 37 == 0:
                        certificate, _ = aq.compile_acquisition(packet)
                        ac.check_certificate(certificate)
                        native += 1
        self.assertEqual((checked, native), (2576, 69))

    def test_local_growth_is_retained(self):
        source = ((2, -1, -1, -2, 1), (1, 1, 2, 1, 1))
        packet = aq.acquire(source)
        self.assertTrue(any(len(step['after']) > len(step['before']) for step in packet.steps))
        self.assertGreater(packet.costs.free_reduction_input_letters, 0)

    def test_acquisition_budgets_and_retained_partial(self):
        source = ((2, 1, 1), (1, 2, -1, -1, -2, 1, 1))
        for cap in (0, 1):
            packet = aq.acquire(source, replace(aq.AcquisitionLimits(), max_occurrence_rewrites=cap))
            self.assertEqual(packet.status, 'bounded_stop')
            self.assertEqual(packet.costs.occurrence_rewrites, cap)
            self.assertEqual(len(packet.steps), cap)
            with self.assertRaises(ac.GuardError):
                aq.compile_acquisition(packet)
        packet = aq.acquire(source, replace(aq.AcquisitionLimits(), max_row_generator_scans=0))
        self.assertEqual(packet.costs.row_generator_scans, 0)
        packet = aq.acquire(source, replace(aq.AcquisitionLimits(), max_intermediate_word_length=1))
        self.assertEqual(packet.reason, 'initial/defining word-length budget exhausted')
        growing = ((2, -1, -1, -2, 1), (1, 1, 2, 1, 1))
        packet = aq.acquire(growing, replace(aq.AcquisitionLimits(), max_intermediate_word_length=5))
        self.assertEqual(packet.steps[-1]['status'], 'length_rejected')

    def test_unimodular_nontrivial_image(self):
        source = ((1, 1, -2, -2, -2), (1, 1) + (2, -1) * 5)
        packet = aq.acquire(source)
        self.assertEqual(packet.determinant, 1)
        self.assertEqual(packet.status, 'bounded_stop')
        self.assertEqual(experiment.finite_image(source)['generated_image_order'], 60)

    def test_malformed_inputs_and_forged_packets(self):
        for source in (((True,), (2,)), ((3,), (2,)), ((1, -1), (2,)), ((1,),), [[1], [2]]):
            with self.assertRaises(ac.GuardError):
                aq.acquire(source)
        with self.assertRaises(ac.GuardError):
            aq.acquire(((1,), (2,)), replace(aq.AcquisitionLimits(), max_occurrence_rewrites=True))
        packet = aq.acquire(((2, 1, 1), (1, 2, -1, -1, -2, 1, 1)))
        with self.assertRaises(ac.GuardError):
            aq.compile_acquisition(replace(packet, witness=replace(packet.witness, word=(1,))))
        with self.assertRaises(ac.GuardError):
            aq.compile_acquisition(packet, budget=0)
        certificate, _ = aq.compile_acquisition(packet)
        with self.assertRaises(ac.GuardError):
            ac.check_certificate(replace(certificate, work=1))


if __name__ == '__main__':
    unittest.main()
