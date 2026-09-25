"""Fresh-allocation authority and exact-occurrence hostile checks, not theorem replay."""
from copy import deepcopy
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
from theory258_bulk_histories import eligible_history, eligible_canonical
from theory257_route_history_kernels import RESIDUAL
from theory261_bulk_selection import selected
from theory261_bulk_review import AllocatedHigher, complete
from theory261_bulk_residual_tail import IDS, ResidualTail
from theory261_bulk_tail import FifthTail


class AuthorityTests(unittest.TestCase):
    def test_completion_keeps_payload_and_rejects_promoted_math(self):
        row = {"record_id": "test", "collection": "nodes", "stratum": "canonical-base",
               "payload_sha256": "fixture", "payload": {"id": "test", "guards": ["native"]}}
        verdict = {"record_id": "test", "retained_claim": "named declaration", "support_sources": ["fixture"],
                   "retained_debt": ["supply actual receiver"], "record_role_verified": True,
                   "mathematical_claim_verified": False, "automatic_promotions": 0}
        result = complete(row, verdict, "test")
        self.assertEqual(result["selected_payload"], row["payload"])
        self.assertEqual(result["main_adjudication_status"], "pending")
        self.assertFalse(result["fresh_mathematical_result"])
        for patch in ({"mathematical_claim_verified": True}, {"automatic_promotions": 1},
                      {"payload_sha256": "wrong"}, {"retained_debt": []}):
            with self.assertRaises(ValueError):
                complete(row, {**verdict, **patch}, "test")

    def test_old_mathematical_checkers_excluded_before_call(self):
        class Matches:
            def matches(self, row):
                return True
        self.assertFalse(eligible_history(Matches(), {"payload": {"evidence": RESIDUAL}}))
        self.assertFalse(eligible_canonical(Matches(), {"payload": {"role": "native-gauge-orbit"}}))


class ResidualTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {r["record_id"]: r for r in selected() if r["record_id"] in IDS}
        cls.engine = ResidualTail(list(cls.rows.values()))

    def test_actual_two_new_bindings_and_scope(self):
        nearby = self.engine.adjudicate(self.rows["t155-residual-nearby"])
        self.assertIsNone(nearby["literal_record_semantics"]["historical_zero_means_field"])
        self.assertFalse(nearby["retained_claim"]["invented_standard_fields"])
        scope = self.engine.adjudicate(self.rows["T157-SCOPE-03"])
        self.assertEqual(scope["selected_payload"]["zero_means"],
                         "stable coefficient extraction is not a tree bijection")
        self.assertFalse(scope["mathematical_claim_verified"])
        self.assertTrue(scope["retained_claim_fields"]["zero_field_is_not_formal_vanishing_equivalence"])

    def test_tampered_payload_rejected(self):
        for rid in IDS:
            row = deepcopy(self.rows[rid])
            row["payload"]["status"] = "proved-universally"
            with self.assertRaises(ValueError):
                self.engine.adjudicate(row)

    def test_unallocated_id_rejected(self):
        row = deepcopy(self.rows["T157-SCOPE-03"])
        row["record_id"] = "T157-SCOPE-04"
        with self.assertRaises(ValueError):
            self.engine.adjudicate(row)

    def test_source_locator_changed_rejected(self):
        row = deepcopy(self.rows["T157-SCOPE-03"])
        row["source_locator"]["line"] += 1
        with self.assertRaises(ValueError):
            self.engine.adjudicate(row)

    def test_fresh_higher_allocation_not_legacy_ids(self):
        row = {"record_id": "fresh-only", "collection": "higher_cells", "stratum": "canonical-base"}
        reader = AllocatedHigher([row])
        self.assertEqual(reader.ids, {"fresh-only"})


class IndividualTailTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        chosen = {"ATLAS:T127:lean:022", "NCD-MC-ORBIT-2", "P6878", "t160-h-benchmark-horns", "t158s-h-chow"}
        cls.rows = {r["record_id"]: r for r in selected() if r["record_id"] in chosen}
        cls.engine = FifthTail(list(cls.rows.values()))

    def test_actual_formal_statement_is_arithmetic_not_geometry(self):
        result = self.engine.adjudicate(self.rows["ATLAS:T127:lean:022"])
        self.assertIn("oddToEven = 0", result["retained_claim"]["native_operand"]["actual_formal_statement"])
        self.assertIn("Natural-number", result["retained_claim"]["operative_scope"])
        self.assertFalse(result["mathematical_claim_verified"])

    def test_native_arity_defect_not_repaired_or_executable(self):
        result = self.engine.adjudicate(self.rows["P6878"])
        self.assertEqual(result["selected_payload"]["arity"], 3)
        self.assertEqual(len(result["selected_payload"]["input_sorts"]), 2)
        self.assertFalse(result["retained_claim"]["well_formed_input_arity"])
        self.assertFalse(result["retained_claim"]["executable_binding_admissible"])

    def test_historical_five_clients_and_heuristic_horn(self):
        result = self.engine.adjudicate(self.rows["t160-h-benchmark-horns"])
        self.assertEqual(len(result["retained_claim"]["native_operand"]), 5)
        horn = self.engine.adjudicate(self.rows["t158s-h-chow"])
        self.assertEqual(horn["selected_payload"]["fiber"]["authority"], "heuristic-only")
        self.assertFalse(horn["fresh_mathematical_result"])

    def test_gauge_orbit_archival_operand_not_replayed(self):
        result = self.engine.adjudicate(self.rows["NCD-MC-ORBIT-2"])
        self.assertFalse(result["retained_claim"]["native_gauge_orbit_checker_replayed"])
        original = self.engine.data
        def altered(path):
            data = deepcopy(original(path))
            if path == "evidence/Nonlinear-coefficiented-descent-independent-reconstruction-v1.json":
                data["R1_MC_gauge"]["orbits"][1] = []
            return data
        with patch.object(self.engine, "data", side_effect=altered):
            with self.assertRaises(ValueError):
                self.engine.adjudicate(self.rows["NCD-MC-ORBIT-2"])

    def test_altered_tail_payload_rejected(self):
        row = deepcopy(self.rows["P6878"])
        row["payload"]["arity"] = 2
        with self.assertRaises(ValueError):
            self.engine.adjudicate(row)


if __name__ == "__main__":
    unittest.main()
