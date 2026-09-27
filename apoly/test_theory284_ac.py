import unittest
from unittest.mock import patch

import theory284_ac as new
from theory284_ac import ac, helper, independent


class PrefixTests(unittest.TestCase):
    def test_prefix_family(self):
        rows = new.prefixes()
        self.assertEqual((len(rows), sum(map(len, rows))), (16, 28))
        self.assertEqual(len(set(rows)), 16)
        for p in rows:
            self.assertTrue(all(a in (2, 3, 4, 5) for a in p))
            if len(p) == 2:
                self.assertNotEqual(p[1], ac.inverse_move(p[0]))

    def test_paid_dead_ends(self):
        empty = {"candidates": [], "non_native": {}, "reason": "test forced dead-end"}
        with patch.object(helper, "propose", return_value=empty), patch.object(ac, "apply", wraps=ac.apply) as calls:
            out = new.portfolio(ac.TARGET)
        self.assertEqual(out["native_calls_total"], 56)
        self.assertEqual(calls.call_count, 56)
        self.assertEqual(out["acquisition_calls"], 56)
        self.assertEqual(sum(r["status"] == "acquired" for r in out["acquisitions"]), 16)
        self.assertFalse(out["certificate"])
        self.assertEqual(new.audit_outcome(ac.TARGET, out)["native_calls"], 28)

    def test_caps_include_violating_atom(self):
        with patch.object(ac, "apply", wraps=ac.apply) as calls:
            out = new.paid_path(ac.TARGET, (2, 2), limits=ac.Limits(96, 2, 100), allowance=4)
        self.assertEqual(out["status"], "bounded_stop")
        self.assertEqual(out["attempted_native_moves"], [2])
        self.assertEqual((calls.call_count, out["native_calls_total"]), (2, 2))
        self.assertEqual(out["literal_states"][-1], ((1, 2), (2,)))

    def test_budget_reserves(self):
        empty = {"candidates": [], "non_native": {}, "reason": "test forced dead-end"}
        for allowance in (0, 1, 2, 3, 4, 55, 56):
            with patch.object(helper, "propose", return_value=empty), patch.object(ac, "apply", wraps=ac.apply) as calls:
                out = new.portfolio(ac.TARGET, allowance=allowance)
            self.assertEqual(calls.call_count, out["native_calls_total"])
            self.assertLessEqual(calls.call_count, allowance)
            self.assertEqual(out["enumeration_complete_under_box"], allowance >= 56)

    def test_no_symbolic_native_and_baseline_identity(self):
        source = ((2, 1, 2, -1, -2), (2, 2, 2, 1, -2, -2))
        with patch.object(ac, "apply", side_effect=AssertionError("unpaid native")):
            prior = helper.propose(source, depth=2, all_helpers=True)
            out = new.portfolio(source, arm="depth2-all", allowance=0)
        self.assertEqual([c["tail"] for c in out["candidates"]], prior["candidates"])
        self.assertTrue(all(c["native_path"] == tuple(c["tail"]["native_path"]) for c in out["candidates"]))

    def test_literal_completions_and_accounting(self):
        source = ((1, 2), (2,))
        for arm in new.ARMS:
            with patch.object(ac, "apply", wraps=ac.apply) as calls:
                out = new.portfolio(source, arm=arm)
            self.assertIsNotNone(out["certificate"])
            self.assertEqual(calls.call_count, out["native_calls_total"])
            self.assertEqual(out["acquisition_calls"] + out["completion_calls"], calls.call_count)
            for c in out["candidates"]:
                trace = independent.independent_trace(source, c["native_path"])
                self.assertEqual(trace["target"], ac.TARGET)
                prefix = independent.independent_trace(source, c["row_prefix"])
                self.assertEqual(prefix["target"], c["acquired_state"])
            new.audit_outcome(source, out)

    def test_guard_rejections(self):
        for kwargs in ({"arm": "other"}, {"target": ((2,), (1,))}, {"allowance": True}, {"prune": 1}):
            with self.assertRaises(ac.GuardError):
                new.portfolio(ac.TARGET, **kwargs)
        with self.assertRaises(ac.GuardError):
            new.portfolio(((1, -1), (2,)))
        with self.assertRaises(ac.GuardError):
            new.paid_path(ac.TARGET, (True,), limits=new.BOXES["wide"], allowance=2)
        with self.assertRaises(ac.GuardError):
            new.paid_path(ac.TARGET, (2,), limits=new.BOXES["wide"], allowance=1)
        with patch.object(ac, "apply", side_effect=AssertionError("non-unimodular native")):
            out = new.portfolio(((1, 1), (2, 2)))
        self.assertEqual(out["status"], "guard_rejected")


if __name__ == "__main__":
    unittest.main()
