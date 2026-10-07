import unittest
from copy import deepcopy
from fractions import Fraction
import theory348_semantics as s
import theory348_integral as g


class NativeSemanticsTests(unittest.TestCase):
    def test_polynomial_stokes_and_receiver_change(self):
        for cube, vertex in enumerate(g.VERTICES):
            r=s.polynomial_pairing(cube)
            self.assertEqual(r['pairing_defect'],(vertex[0]+1)%3-vertex[0])
            self.assertEqual(r['pairing_closed'],0)
            cycle=g.boundary(4,{cube:1},g.COMPLETED)
            self.assertEqual(g.boundary(3,cycle,g.RETAINED),{})
            self.assertTrue(g.top_coordinates(cycle))
            self.assertTrue(r['retained_top_cocycle'])
            self.assertFalse(r['extends_as_completed_cocycle'])

    def test_closed_polynomial_has_integral_period_one(self):
        r=s.polynomial_pairing()
        phi={a:int(v) for a,v in r['closed_cochain']}
        self.assertEqual(g.delta(3,phi,g.COMPLETED),{})
        torus=g.coordinate_inclusion(3,{(1,2,3):1})
        self.assertEqual(g.evaluate(phi,torus),1)
        self.assertEqual(len(phi),3)

    def test_complete_diagonal_choice_fibre(self):
        for receiver,count,incidences in [(g.RETAINED,1215,4536),(g.COMPLETED,1296,5184)]:
            for k in [(0,0),(0,1),(1,0),(1,1)]:
                r=s.incidence_choice_fibre(receiver,k)
                self.assertEqual(r['cells'],count)
                self.assertEqual(r['nonzero_incidence_occurrences'],incidences)
                self.assertEqual(len(r['connecting_forest']),count-1)
                self.assertEqual(r['global_natural_choice_count'],4)
                self.assertEqual(r['selected'],list(k))
                self.assertEqual(r['parallel_control']['simultaneous_choice_fibre'],[])
                for degree,cell,face,sign in r['connecting_forest']:
                    self.assertEqual(g.boundary(degree,{cell:1},receiver)[face],sign)

    def test_tensor_maps_retain_selected_choice(self):
        # Independent coefficient lift check for the genuine top fold/transfer.
        for k in [(0,0),(0,1),(1,0),(1,1)]:
            for I in g.AXIS_SETS[3]:
                torus=g.coordinate_inclusion(3,{I:1})
                q=g.fold(3,torus,g.COMPLETED)
                self.assertEqual(q,{I:27})
                # Scalar integer maps reduce modulo2 but do not alter k.
                self.assertEqual([(27*x)%2 for x in k],list(k))
                t=g.transfer(3,{I:1},g.COMPLETED)
                self.assertEqual(g.fold(3,t,g.COMPLETED),{I:81})

    def test_commutative_and_odd_products_are_distinct(self):
        r=s.lefschetz_adapter(0)
        self.assertEqual(r['commutative_middle_multiplication'],[[1,1,0],[1,0,1],[0,1,1]])
        self.assertEqual(r['actual_odd_seam_middle_multiplication'],[[-1,1,0],[-1,0,1],[0,-1,1]])
        self.assertEqual(r['source_ranks'],{'0':3,'2':2,'3':3})
        self.assertEqual(r['native_ranks'],{'0':2,'2':2,'3':2})
        self.assertIn('rejected',r['source_to_native_algebra_adapter'])
        self.assertTrue(all(c['period']==2 for c in r['commutation_residuals']))
        self.assertIn('valid',s.lefschetz_adapter(2)['source_to_native_algebra_adapter'])

    def test_native_guard_rejections(self):
        for key,value in [('cube',True),('prime',False),('cube',Fraction(1,2)),
                          ('orientation','unsigned'),('coefficient','Z'),
                          ('automatic_promotions',True),('automatic_promotions',1)]:
            p=s.fixture();p[key]=value
            with self.assertRaises(ValueError):s.receive_packet(p)
        p=s.fixture('Lefschetz-field-adapter');p['prime']=9
        with self.assertRaises(ValueError):s.receive_packet(p)
        p=s.fixture();p['claim']='source theorem promoted'
        with self.assertRaises(ValueError):s.receive_packet(p)


if __name__=='__main__':unittest.main()
