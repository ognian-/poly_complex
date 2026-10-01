import unittest
from copy import deepcopy
import theory343_cross as c

class CrossProbes(unittest.TestCase):
    def test_all_native_modes(self):
        for mode in c.MODES:self.assertTrue(c.receive_packet(c.fixture(mode))['accepted'])
    def test_graph_injection_and_seam_signs(self):
        r=c.graph_embedding()
        self.assertEqual(r['erased_orientation_bad_edges'],108)
        self.assertEqual(r['deck_edge_squares_checked'],26244)
        self.assertEqual(len({r['native_index'] for r in r['vertex_map']}),81)
        self.assertEqual(len({r['native_edge_index'] for r in r['embedded_edge_indices']}),324)
        self.assertFalse(r['homology_equivalence_claimed'])
    def test_coefficient_guard(self):
        r=c.averaging_separator();self.assertTrue(r['Q_average_idempotent'])
        self.assertTrue(r['F3_norm_not_projector'])
        self.assertFalse(r['F3_inverse_of_three_exists'])
    def test_moment_not_betti_cast(self):
        r=c.positive_moment()
        self.assertEqual(r['A']['first_moment'],'7/3')
        self.assertEqual(r['B']['first_moment'],'5/3')
        self.assertFalse(r['actual_Abel_or_PSL2Z_spectral_measure'])
    def test_global_and_coeff_hostiles(self):
        for key,value in [('automatic_promotions',1),('automatic_promotions',False),('automatic_promotions',0.0),('coefficient','all coefficients identified'),('extra','global')]:
            p=c.fixture();p[key]=value
            with self.assertRaises(ValueError):c.receive_packet(p)
    def test_detachment(self):
        p=c.fixture('positive-moment');q=deepcopy(p);r=c.receive_packet(p)
        r['analysis']['input']['mode']='changed';self.assertEqual(p,q)

if __name__=='__main__':unittest.main()
