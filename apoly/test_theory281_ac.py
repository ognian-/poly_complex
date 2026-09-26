"""Fresh bounded portfolio tests; native executions only after design freeze."""
from copy import deepcopy
import itertools
import unittest
from unittest.mock import patch

import theory264_ac_receiver as ac
import theory279_ac as cyclic
import theory280_ac as prior
import theory281_ac as new
from test_theory280_ac import permutation_image

DOMAINS = {}


class PortfolioTests(unittest.TestCase):
    def test_finite_frontier_and_cap_selection(self):
        # Abstract vectors test selection, not mathematical AC realization.
        pool = [{"atomic_length": a, "peak_total_length": b, "work": w, "moves": (i,)}
                for i, (a, b, w) in enumerate(itertools.product(range(1, 4), repeat=3))]
        counts = 0
        for offset in range(5):
            items = pool[offset::3]
            kept = new.frontier(items)
            for cap in itertools.product(range(5), repeat=3):
                limits = ac.Limits(*cap)
                self.assertEqual(new.choose(items, limits), new.choose(kept, limits))
                counts += 1
            for order in (items, list(reversed(items))):
                self.assertEqual(new.frontier(order), kept)
        DOMAINS["abstract_frontier_box_checks"] = counts

    def test_hostile_work_and_peak_recovery(self):
        controls = ((((-1, -2, 1), (-2, -2, -2, -1, 2)), ac.Limits(96, 96, 51), "work_cap"),
                    (((-1, -2, -1), (2, 1, 1, 1, 2)), ac.Limits(96, 9, 8192), "peak_cap"))
        records = []
        for source, limits, reason in controls:
            proposed = prior.propose(source)
            direct = new.paid_execute(source, proposed["selected"], limits=limits)
            self.assertEqual(direct["status"], "bounded_stop")
            self.assertEqual(direct["reason"], reason)
            self.assertEqual(direct["native_calls_total"], 2*len(direct["attempted_native_moves"]))
            new.audit_all(source, direct)
            result = new.portfolio(source, limits=limits)
            self.assertEqual(result["status"], "found")
            self.assertEqual(result["attempts"][0]["outcome"]["status"], "bounded_stop")
            self.assertTrue(result["enumeration_complete_under_box"])
            new.audit_all(source, result)
            records.append({"source": source, "reason": reason, "selected": result["certificate"],
                            "native_calls": result["native_calls_total"]})
        DOMAINS["historical_cost_recoveries"] = records

    def test_paid_accounting_and_budget_boundary(self):
        source = ((1, 2, 1, 2, 2), (1, 2, 1, 2, 1, 2, 2))
        with patch.object(ac, "apply", side_effect=AssertionError("native symbolic proposal")):
            proposed = prior.propose(source)
        atoms = proposed["selected"]["predicted_exact_atoms"]
        records = []
        for allowance in (0, 2*atoms-1, 2*atoms, 97, 4096):
            with patch.object(ac, "apply", wraps=ac.apply) as counted:
                result = new.portfolio(source, allowance=allowance)
            self.assertEqual(result["native_calls_total"], counted.call_count)
            self.assertLessEqual(counted.call_count, allowance)
            new.audit_all(source, result)
            self.assertEqual(result["status"] == "found", allowance >= 2*atoms)
            records.append({"allowance": allowance, "calls": counted.call_count, "status": result["status"]})
        DOMAINS["budget_boundaries"] = records

    def test_native_archive_selection_and_all_prefixes(self):
        sources = (ac.TARGET, ((2,), (1,)), ((-1, -2, -1), (2, 1, 1, 1, 2)),
                   ((1, 2, 1, 2, 2), (1, 2, 1, 2, 1, 2, 2)))
        checked = boxes = 0
        for source in sources:
            result = new.portfolio(source)
            new.audit_all(source, result)
            all_certificates = [r["outcome"]["certificate"] for r in result["attempts"] if r["outcome"]["certificate"]]
            self.assertEqual(result["certificate"], new.choose(all_certificates, new.LIMITS))
            for certificate in all_certificates:
                # Cut one atom, peak or work below each observed value.
                a, b, w = new.vector(certificate)
                for caps in ((a, b, w), (max(0, a-1), b, w), (a, max(0, b-1), w), (a, b, max(0, w-1))):
                    limits = ac.Limits(*caps)
                    self.assertEqual(new.choose(all_certificates, limits), new.choose(result["pareto_certificates"], limits))
                    boxes += 1
            checked += len(all_certificates)
        DOMAINS.update(native_complete_proposals=checked, native_archive_cap_boxes=boxes)

    def test_guards_forgery_and_nontrivial_image(self):
        for source in (((True,), (2,)), ((3,), (2,)), ((1, -1), (2,)), ((1,),)):
            with self.assertRaises(ac.GuardError): new.portfolio(source)
        for allowance in (True, -1, 2.5):
            with self.assertRaises(ac.GuardError): new.portfolio(ac.TARGET, allowance=allowance)
        with self.assertRaises(ac.GuardError): new.portfolio(ac.TARGET, target=((2,), (1,)))
        source = ((2,), (1,))
        selected = prior.propose(source)["selected"]
        for key, value in (("native_path", ()), ("predicted_exact_atoms", -1), ("basis_path", (True,))):
            bad = deepcopy(selected); bad[key] = value
            with self.assertRaises(ac.GuardError): new.paid_execute(source, bad)
        nontrivial = ((1, 1, -2, -2, -2), (1, 1)+(2, -1)*5)
        changed = (ac.free_reduce((2,)+nontrivial[0]+(-2,)), ac.inverse(nontrivial[1]))
        images, order, nonidentity = permutation_image(changed)
        self.assertEqual(images, [tuple(range(5))]*2)
        self.assertEqual(order, 60); self.assertTrue(nonidentity)
        for source in (changed, ((1, 1), (2, 2))):
            result = new.portfolio(source)
            self.assertEqual(result["status"], "guard_rejected")
            self.assertEqual(result["native_calls_total"], 0)
        DOMAINS["exact_nontrivial_control"] = {"source": changed, "image_order": order, "relator_images": images}


if __name__ == "__main__":
    unittest.main()
