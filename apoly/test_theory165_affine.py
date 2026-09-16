#!/usr/bin/env python3
import unittest
from theory165_affine import IDENTITY,ball,coxeter_checks,full_panel,hecke_checks,simple_right


class AffineA2Tests(unittest.TestCase):
    def test_coxeter(self):
        p=coxeter_checks();self.assertTrue(p["involutions"] and p["braids"] and p["length_steps"])

    def test_growth(self):
        d,_=ball(6);self.assertEqual(len(d),1+sum(3*r for r in range(1,7)))

    def test_Hecke(self):
        p=hecke_checks();self.assertTrue(p["quadratic"] and p["braid"] and p["q1_group_algebra"])

    def test_full(self):
        p=full_panel();self.assertTrue(p["window_model"]["growth_exact"])
        self.assertTrue(p["semidirect"]["retraction_multiplicative"])
        self.assertFalse(p["finite_ball"]["boundary_square_failures"])

    def test_scope(self):
        p=full_panel()["scope"]
        self.assertTrue(p["thin_affine_apartment"])
        self.assertFalse(p["thick_building"] or p["lattice_rigidity"] or p["Satake"])


if __name__=="__main__":unittest.main()
