#!/usr/bin/env python3
"""Regression tests for the Theory 198 typed-flow campaign."""
from __future__ import annotations

import unittest
from fractions import Fraction

from theory198_campaign import build as build_campaign
from theory198_closure import (
    all_d_reconstruction, cubical_reconstruction, lie_reconstruction,
    prescribed_reconstruction,
)
from theory198_math import divisor_box_formula, prescribed_flow_packet
from theory198_publication import build as build_publication


class Theory198Tests(unittest.TestCase):
    def test_campaign_and_publication_are_green(self):
        campaign = build_campaign(False)
        publication = build_publication(False)
        self.assertEqual(campaign["failures"], 0)
        self.assertEqual(len(campaign["rows"]), 288)
        self.assertEqual(publication["failures"], 0)

    def test_all_dimensional_curvature(self):
        self.assertEqual(divisor_box_formula(8)["mean"], Fraction(-53, 3))
        self.assertEqual(divisor_box_formula(8)["variance"], Fraction(56, 9))
        self.assertTrue(all(all_d_reconstruction()["checks"].values()))

    def test_prescribed_flow_clients(self):
        clients = prescribed_flow_packet()
        self.assertEqual([row["uniform_curvature"] for row in clients], [Fraction(0), Fraction(-2, 3)])
        self.assertTrue(all(prescribed_reconstruction()["checks"].values()))

    def test_cubical_and_discrete_lie(self):
        self.assertTrue(all(cubical_reconstruction()["checks"].values()))
        self.assertTrue(all(lie_reconstruction()["checks"].values()))


if __name__ == "__main__":
    unittest.main()
