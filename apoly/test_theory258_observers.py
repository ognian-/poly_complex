"""Hostile applicability checks; no historical mathematical campaigns run."""
import copy
import unittest

from theory258_bulk_selection import selected
from theory258_observers import ObserverReview, shape, root_refinement_receipt


class ObserverTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows={r["record_id"]:r for r in selected()}
        cls.review=ObserverReview()

    def test_exact_coordinate_does_not_promote(self):
        r=self.review.adjudicate(self.rows["coord-t238-hodge"])
        self.assertTrue(r["semantic_review_complete"])
        self.assertFalse(r["mathematical_claim_verified"])
        self.assertEqual(r["automatic_promotions"],0)
        self.assertIn("Very-general",r["retained_claim"])

    def test_mutated_payload_refused(self):
        r=copy.deepcopy(self.rows["coord-t238-hodge"])
        r["payload"]["values"][0]=344
        with self.assertRaises(ValueError):self.review.adjudicate(r)

    def test_wrong_occurrence_refused(self):
        r=copy.deepcopy(self.rows["T225-RESIDUAL-ISOTROPY"])
        r["source_locator"]["line"]+=1
        with self.assertRaises(ValueError):self.review.adjudicate(r)

    def test_unknown_coordinate_not_completed(self):
        r=copy.deepcopy(self.rows["coord-t238-hodge"])
        r["collection"]="nodes"
        with self.assertRaises(ValueError):self.review.adjudicate(r)

    def test_historical_shape_schema(self):
        r=self.review.adjudicate(self.rows["coord-small-diagonal-betti"])
        self.assertEqual(r["coordinate_contract"]["values"],[1,6,16,22,16,6,1])

    def test_extra_geometric_proof_required(self):
        r=self.review.adjudicate(self.rows["coord-t244-edge-integral"])
        self.assertIn("theory244-edgepair.md",{x["path"] for x in r["support_sources"]})
        self.assertTrue(r["advisory_refinements"][0]["values_unchanged"])

    def test_native_definition_not_ladder_index(self):
        r=self.review.adjudicate(self.rows["coord-t200-observer-betti"])
        self.assertEqual(r["coordinate_contract"]["values"],[0,0])
        self.assertIn("apoly/theory200_campaign.py",{x["path"] for x in r["support_sources"]})

    def test_benchmark_is_not_discharged(self):
        r=self.review.adjudicate(self.rows["T225-RESIDUAL-BENCHMARK-HODGE-CYCLE-CLASS-PASSAGE"])
        self.assertEqual(r["kernel_id"],"benchmark-native-input-obligation")
        self.assertFalse(r["mathematical_claim_verified"])
        self.assertIn("conditional",r["retained_claim"])

    def test_axis_boolean_is_policy(self):
        r=self.review.adjudicate(self.rows["T159-NEGATIVE-045"])
        self.assertEqual(r["native_declaration_bindings"][0]["native_literal"]["assignment"],"literal True")
        self.assertFalse(r["mathematical_claim_verified"])

    def test_no_cycle_is_bounded_endpoint_census(self):
        r=self.review.adjudicate(self.rows["T165-SIDECAR-REJECT-NoCycle"])
        self.assertEqual(r["record_contract"]["kernel"],"1543 no-cycle")
        self.assertEqual(r["native_declaration_bindings"][0]["native_literal"]["incidence_bounds"],[3,12])

    def test_sealed_inputs_refused(self):
        for path in ("theory258-blind-key.json","theory258-blind-questions.json","theory258-corpus-review.md"):
            with self.assertRaises(ValueError):self.review.s.raw(path)

    def test_ragged_values_refused(self):
        with self.assertRaises(ValueError):shape([[1],[2,3]])

    def test_exact_root_refinement_separate_authority(self):
        r=root_refinement_receipt()
        self.assertTrue(r["mathematical_claim_verified"])
        self.assertEqual([x["least_root"] for x in r["cases"]],["-5/2","-11/2"])
        self.assertEqual(r["automatic_promotions"],0)


if __name__=="__main__":unittest.main()
