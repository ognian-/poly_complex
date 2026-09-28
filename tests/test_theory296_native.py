import unittest
from theory296_native import marked_lattice_service,cancellation_service

class NativeTests(unittest.TestCase):
    def test_lattice_scope(self):
        base={'coordinates':[8,0,0,0],'coefficient':'Q','receiver':'octic-Fermat-Theory293-ABCD-Betti'}
        self.assertTrue(marked_lattice_service(base)['integral'])
        self.assertFalse(marked_lattice_service({**base,'coordinates':[1,0,0,0]})['integral'])
        self.assertFalse(marked_lattice_service(base)['integral_Chow_representative_constructed'])
    def test_unit_not_rational_pivot(self):
        base={'boundary_matrix':[[2,0],[0,1]],'coefficient':'Z','receiver':'finite-free-chain-unit-pivot'}
        with self.assertRaises(ValueError):cancellation_service(base)
    def test_malformed(self):
        for fn in (marked_lattice_service,cancellation_service):
            with self.assertRaises(ValueError):fn({})
if __name__=='__main__':unittest.main()
