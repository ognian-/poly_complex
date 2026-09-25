import sys
from pathlib import Path
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'apoly'))
from theory264_plane_cover import charts, boundary_transport, reduce_node
from theory262_semistable import _v


class PlaneCoverTests(unittest.TestCase):
    def test_both_collisions(self):
        for c in (-2, 2):
            out = charts(c)
            self.assertFalse(out['equation_residual'])
            self.assertFalse(out['tail_equation_residual'])
            self.assertTrue(all(not v for v in out['chart_residuals'].values()))
            self.assertEqual(set(out['central_degree_checks'].values()), {8})

    def test_node_relations(self):
        w, a, V, t = [_v(v) for v in ('w', 's', 'V', 't')]
        self.assertFalse(reduce_node(V**2-1+a**8).terms)
        self.assertFalse(reduce_node(t**2-4+4*w**8*a**8).terms)
        self.assertTrue(reduce_node(V**2-1-a**8).terms)

    def test_erasing_multiplicity_breaks_degree(self):
        out = charts()
        self.assertNotEqual(out['erased_multiplicity_bridge_degree'], out['generic_degree'])
        with self.assertRaises(ValueError): boundary_transport(reduced_source=True)

    def test_unit_and_degree(self):
        for k in (-3, 0, 1, 4):
            out = boundary_transport(k)
            self.assertEqual(out['push_of_pulled_boundary'], 64*k)
            self.assertEqual(out['nonzero_from_inherited_beta'], k != 0)
            self.assertFalse(out['octic_join_nonvanishing_constructed'])

    def test_foreign_family_and_parameters(self):
        for c in (0, 2.0, True):
            with self.assertRaises(ValueError): charts(c)
        with self.assertRaises(ValueError): charts(family='arbitrary-octic')
        with self.assertRaises(ValueError): boundary_transport(True)


if __name__ == '__main__': unittest.main()
