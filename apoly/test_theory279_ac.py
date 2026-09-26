"""Finite independent replay and hostile checks for the streaming theorem."""
from dataclasses import replace
import unittest

import theory264_ac_receiver as ac
import theory279_ac as stream
import test_theory270_ac_independent as independent

EXHAUSTIVE = {}


def words(cap):
    layer = [()]
    result = list(layer)
    for _ in range(cap):
        layer = [w+(a,) for w in layer for a in (1, -1, 2, -2)
                 if not w or w[-1] != -a]
        result.extend(layer)
    return result


class StreamTests(unittest.TestCase):
    def test_all_short_active_words_and_triangular_helpers(self):
        cases = 0
        domains = words(5)
        for a in (1, 2):
            b = 3-a
            for epsilon in (1, -1):
                for p in (-1, 0, 1):
                    for q in (-1, 0, 1):
                        helper = stream.power(b, p)+(epsilon*a,)+stream.power(b, q)
                        for active in domains:
                            E = stream.exponent(active, b)-epsilon*(p+q)*stream.exponent(active, a)
                            if abs(E) != 1:
                                continue
                            for row in (0, 1):
                                source = (helper, active) if row == 0 else (active, helper)
                                outcome = stream.compile_source(source)
                                self.assertEqual(outcome["status"], "found")
                                stream.audit(source, outcome)
                                cases += 1
        EXHAUSTIVE.update(active_word_cap=5, active_word_count=len(domains),
                          p_values=[-1, 0, 1], q_values=[-1, 0, 1],
                          generators=[1, 2], signs=[1, -1], row_addresses=[0, 1],
                          unimodular_cases=cases, all_literal_endpoints_and_costs=True)

    def test_paid_cyclic_core_exposure(self):
        source = ((1, 2, 1, -2, -1), (1, 2, 1, 2, -1, -1, -2))
        # The helper has no raw unique occurrence; active is reduced and E=1.
        self.assertFalse(stream.raw_unique(source))
        outcome = stream.compile_source(source)
        self.assertEqual(outcome["status"], "found")
        self.assertGreater(len(outcome["recognition"]["conjugator"]), 0)
        stream.audit(source, outcome)

    def test_factor_control_literal_target(self):
        for source in (((1, 2, 2), (1, 2, -1)),
                       ((2, 1, -2), (-1, 2, 1)),
                       ((2,), (1, 2, 2, 2))):
            for arm in ("restored-factor", "cyclic-stream"):
                result = stream.compile_source(source, arm=arm)
                self.assertEqual(result["status"], "found")
                stream.audit(source, result)

    def test_hostile_guards_and_caps(self):
        for source in (((True,), (2,)), ((1, -1), (2,)), ((3,), (2,)), ((1,),)):
            with self.assertRaises(ac.GuardError):
                stream.compile_source(source)
        self.assertEqual(stream.compile_source(((1,), (2, 2)))["status"], "guard_rejected")
        # Unimodular, but neither cyclic core has a unique generator occurrence.
        source = ((1, 1, 2, 2, 2), (1, 1, 1, 2, 2, 2, 2))
        result = stream.compile_source(source)
        self.assertEqual(result["status"], "guard_rejected")
        self.assertEqual(result["native_calls_total"], 0)
        with self.assertRaises(ac.GuardError):
            stream.compile_source(ac.TARGET, target=((2,), (1,)))
        for invalid in (True, -1, 1.2):
            with self.assertRaises(ac.GuardError):
                stream.compile_source(ac.TARGET, allowance=invalid)
        source = ((2,), (1,))
        full = stream.compile_source(source)
        self.assertEqual(full["certificate"]["moves"], (2, 5, 2, 9, 1))
        self.assertEqual((full["certificate"]["atomic_length"], full["certificate"]["peak_total_length"],
                          full["certificate"]["work"]), (5, 4, 16))
        for limits, reason in ((ac.Limits(4, 4, 16), "atom_cap"),
                               (ac.Limits(5, 3, 16), "peak_cap"),
                               (ac.Limits(5, 4, 15), "work_cap")):
            result = stream.compile_source(source, limits=limits)
            self.assertEqual(result["status"], "bounded_stop")
            self.assertEqual(result["reason"], reason)
            stream.audit(source, result)
        result = stream.compile_source(source, allowance=9)
        self.assertEqual(result["reason"], "native_allowance_including_replay")
        self.assertLessEqual(result["native_calls_total"], 9)
        stream.audit(source, result)


if __name__ == "__main__":
    unittest.main()
