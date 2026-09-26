import unittest
from unittest.mock import patch
import theory274_ac as new


class ScheduleTests(unittest.TestCase):
    def fake(self, success_at=None):
        seen = []
        def worker(source, element, allocation, limits):
            i = len(seen)
            seen.append((element, allocation))
            found = i == success_at
            return {"element": element, "status": "found" if found else "budget_stop",
                    "literal_certificate": {"moves": []} if found else None,
                    "native_calls_total": allocation, "native_calls": {"search": allocation,
                    "interior_replay": 0, "literal_lift_replay": 0},
                    "worker_source_action_evaluations": 1,
                    "interior_result": {"canonicalizations": 0}}
        return seen, worker

    def test_stop_on_actual_success_each_stage(self):
        for stage in (0, 1, 2):
            seen, fake = self.fake(stage)
            with patch.object(new.worker, "_one_worker", side_effect=fake):
                result = new.adaptive(((1,), (2,)))
            self.assertEqual(len(seen), stage + 1)
            self.assertEqual(result["status"], "found")
            self.assertEqual(result["decisions"][-1]["decision"], "stop-on-literal-certificate")

    def test_failure_restarts_charge_remaining(self):
        seen, fake = self.fake()
        with patch.object(new.worker, "_one_worker", side_effect=fake):
            result = new.adaptive(((1,), (2,)))
        self.assertEqual([x[1] for x in seen], [512, 512, 3072])
        self.assertTrue(any(e == -1 for e in seen[-1][0][1]))
        self.assertEqual(result["native_calls_total"], 4096)
        self.assertEqual(result["status"], "budget_stop")

    def test_literal_target_and_allowance_guards(self):
        for amount in (-1, True, 1.5):
            with self.assertRaises(new.ac.GuardError):
                new.adaptive(((1,), (2,)), allowance=amount)
        with self.assertRaises(new.ac.GuardError):
            new.adaptive(((1,), (2,)), target=((2,), (1,)))


if __name__ == "__main__":
    unittest.main()
