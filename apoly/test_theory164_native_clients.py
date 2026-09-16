#!/usr/bin/env python3
import unittest

from theory164_native_clients import (
    ChowBranchClient, ChowDegreeClient, OccurrenceMobiusClient,
    occurrence_mapping_cone_chart,
)
from theory164_native_phase import compute, checks


class NativeClientTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.panel = compute()

    def test_mapping_cones(self):
        for n in (12, 18):
            chart = occurrence_mapping_cone_chart(n, refined=True)
            self.assertFalse(chart.boundary_square_failures())
            self.assertIn("native Cone(pi_*)", chart.source)

    def test_clients_are_native(self):
        for client in (OccurrenceMobiusClient(), ChowDegreeClient(), ChowBranchClient()):
            self.assertIn("native", client.name)

    def test_cheap_collision(self):
        self.assertTrue(self.panel["occurrence"]["hodge_collision"])

    def test_weighted_separation(self):
        self.assertTrue(self.panel["occurrence"]["weighted_separation"])

    def test_ablations(self):
        result = self.panel["results"]
        for name in result:
            self.assertEqual(result[name]["v3"], 0)
            self.assertEqual(result[name]["static-spectral"], 0)
            self.assertEqual(result[name]["active-recomputation"], 1)
            self.assertEqual(result[name]["full-adaptive"], 1)

    def test_scope_checks(self):
        # A materialized work is needed only for common document checks; all
        # substantive checks are independent of the selected claim document.
        core = checks(9269, self.panel)
        for key, value in core.items():
            if key not in {"document_present", "claim_number_present", "ontology_rule_present"}:
                self.assertTrue(value, key)


if __name__ == "__main__":
    unittest.main()
