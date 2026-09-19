#!/usr/bin/env python3
"""Regression tests for the Theory 197 demanded-adapter campaign."""
from __future__ import annotations

import unittest
from fractions import Fraction

from theory197_campaign import build as build_campaign
from theory197_closure import (
    carry_reconstruction, common_reconstruction, curvature_reconstruction,
    equivariant_reconstruction,
)
from theory197_math import gm_switching_witness, rdic_curvature_packet, weighted_carry_defect
from theory197_publication import build as build_publication


class Theory197Tests(unittest.TestCase):
    def test_campaign_and_publication_are_green(self):
        campaign = build_campaign(False)
        publication, _values = build_publication(False)
        self.assertEqual(campaign["failures"], 0)
        self.assertEqual(len(campaign["rows"]), 240)
        self.assertEqual(publication["failures"], 0)

    def test_common_fiber_and_equivariant_packet(self):
        common = common_reconstruction()
        equivariant = equivariant_reconstruction()
        self.assertEqual(common["failures"], 0)
        self.assertEqual(common["profile"], [1, 2, 1])
        self.assertEqual(equivariant["character"], [7, 3, 1])
        self.assertEqual(equivariant["invariants"], [1, 3, 3, 1])

    def test_curvature_observers_separate(self):
        boxes = rdic_curvature_packet()
        self.assertEqual([box["edges"] for box in boxes], [2, 12, 54])
        self.assertEqual(curvature_reconstruction()["failures"], 0)
        self.assertTrue(all(box["ollivier_nonlazy_distribution"] == [(Fraction(0), box["edges"])] for box in boxes))
        self.assertEqual(len({tuple(box["ollivier_half_lazy_distribution"]) for box in boxes}), 3)

    def test_weighted_carry_and_switching_hostile(self):
        self.assertEqual(weighted_carry_defect(2, 1, 3), Fraction(1))
        self.assertEqual(carry_reconstruction()["failures"], 0)
        witness = gm_switching_witness()
        self.assertTrue(witness["conjugation_exact"] and witness["conjugator_square_identity"])
        self.assertEqual(len(witness["components_original"]), 2)
        self.assertEqual(len(witness["components_switched"]), 1)


if __name__ == "__main__":
    unittest.main()
