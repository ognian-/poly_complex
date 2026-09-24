"""The bulk merger must never convert flags or incomplete roles to authority."""
from copy import deepcopy
import unittest
from theory258_bulk_review import accepted


class BulkReviewTests(unittest.TestCase):
    def test_complete_role_is_not_a_fresh_proof(self):
        row = {"record_role_verified": True, "mathematical_claim_verified": False,
               "automatic_promotions": 0, "retained_claim": {"scope": "declaration"},
               "support_sources": [{"path": "native"}], "retained_debt": ["receiver absent"]}
        self.assertTrue(accepted(row))
        for key, value in (("mathematical_claim_verified", True), ("automatic_promotions", 1),
                           ("record_role_verified", False), ("retained_claim", {}),
                           ("support_sources", []), ("retained_debt", [])):
            changed = deepcopy(row)
            changed[key] = value
            self.assertFalse(accepted(changed), key)

    def test_address_rejection_requires_actual_argument(self):
        row = {"record_role_verified": False, "mathematical_claim_verified": False,
               "automatic_promotions": 0, "disposition": "reviewed-role-rejection",
               "retained_claim": {"addressed_work": 1, "referenced_work": 2},
               "support_sources": [{"path": "native"}], "retained_debt": ["correct exact address"]}
        self.assertTrue(accepted(row))
        self.assertFalse(accepted({**row, "retained_claim": {}}))


if __name__ == "__main__":
    unittest.main()
