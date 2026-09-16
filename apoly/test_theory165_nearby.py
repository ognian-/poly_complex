#!/usr/bin/env python3
import unittest
from theory165_nearby import full_panel


class NearbyNodeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.p=full_panel()

    def test_branch_boundary(self):
        self.assertTrue(self.p["normalization"]["difference_is_interval_boundary"])
        self.assertTrue(self.p["node_pushforward"]["kills_difference"])

    def test_vanishing(self):
        self.assertEqual(self.p["specialization"]["kernel_rank"],1)
        self.assertTrue(self.p["variation"]["isomorphism"])

    def test_monodromy(self):
        self.assertTrue(self.p["monodromy"]["identity"])
        self.assertFalse(self.p["monodromy"]["global_Dehn_twist_claimed"])

    def test_orientation(self):self.assertTrue(self.p["orientation"]["equivariant"])

    def test_charts(self):
        self.assertTrue(all(not x["boundary_square_failures"] for x in self.p["operator_charts"].values()))

    def test_scope(self):
        self.assertFalse(any(self.p["derived_scope"].values()))
        self.assertFalse(self.p["Gersten"]["regulator_constructed"])


if __name__=="__main__":unittest.main()
