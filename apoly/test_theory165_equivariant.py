#!/usr/bin/env python3
import unittest

from theory165_equivariant import family_packet, hook_dimension, kostka


class EquivariantFamilyTests(unittest.TestCase):
    def test_hook_and_kostka(self):
        self.assertEqual(hook_dimension((2,1)),2)
        self.assertEqual(kostka((2,1),(2,1)),1)
        self.assertEqual(kostka((3,),(2,1)),1)

    def test_S3_reconstruction(self):
        p=family_packet((3,))
        d0=p["degrees"][0]["multiplicities"]
        d1=p["degrees"][1]["multiplicities"]
        self.assertEqual(d0,{((2,1),):2})
        self.assertEqual(d1,{((2,1),):2,((1,1,1),):1})

    def test_all_dimensions(self):
        for e in ((2,),(3,),(4,),(2,2),(3,1),(2,1,1),(3,2),(2,2,1)):
            p=family_packet(e)
            self.assertTrue(p["dimension_exact"],e)
            self.assertEqual(p["trivial_kernel_multiplicity"],0,e)

    def test_homology_character(self):
        for e in ((2,),(3,),(4,),(2,2),(3,1),(2,1,1),(3,2)):
            p=family_packet(e)
            self.assertEqual(p["homology"]["dimension"],1)
            self.assertEqual(p["homology"]["irrep"],tuple((1,)*x for x in e))

    def test_squarefree(self):
        p=family_packet((1,1,1,1))
        self.assertTrue(p["squarefree_kernel_zero"])


if __name__ == "__main__":
    unittest.main()
