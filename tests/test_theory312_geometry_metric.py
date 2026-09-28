import sys
from pathlib import Path
import unittest
from fractions import Fraction
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'apoly'))
from theory312_geometric_work2 import witness, shared_edges
from theory312_integral_composition import certificate

class GeometryMetricTests(unittest.TestCase):
    def test_actual_geometric_square(self):
        for values in ((0,2,3,5),(-7,9,-2,8),(3,0,4,-1)):
            row=witness(*values)
            self.assertTrue(row['native_graph_square'])
            self.assertEqual(len(row['square_corners']),4)
            for point in row['square_corners']:
                self.assertEqual(point['first_boundary']+point['second_boundary'],0)

    def test_degenerate_or_nonliteral_rejected(self):
        for values in ((0,0,1,2),(0,1,2,2),(True,1,2,3),(0.0,1,2,3)):
            with self.assertRaises(ValueError): witness(*values)

    def test_all_boundary_collision_types(self):
        rows=shared_edges()
        self.assertEqual(len(rows),16)
        for row in rows:
            lo,hi=row['edge']
            point=list(map(Fraction,row['point']))
            self.assertEqual(point,[(Fraction(a)+b)/2 for a,b in zip(lo,hi)])
            self.assertEqual(sum(a!=b for a,b in zip(lo,hi)),2)

    def test_integral_extension_not_direct_sum(self):
        row=certificate()
        self.assertEqual(row['stage_exponents'],[2,2])
        self.assertEqual(row['total_glue_exponent'],4)
        self.assertEqual(row['staged_discriminant_orders'],[128,32])
        self.assertTrue(row['staged_equals_direct_partition'])

    def test_independent_fraction_projector(self):
        # Reconstruct the first projector without SymPy or the producer helper.
        row=(Fraction(1),Fraction(-1,2),Fraction(1,4))
        P=[row,(0,0,0),(0,0,0)]
        for i in range(3):
            for j in range(3):
                self.assertEqual(sum(P[i][k]*P[k][j] for k in range(3)),P[i][j])
        self.assertNotEqual((2*P[0][2]).denominator,1)
        self.assertEqual((4*P[0][2]).denominator,1)

if __name__=='__main__': unittest.main()
