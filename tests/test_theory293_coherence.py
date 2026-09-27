"""Actual f4, inverse, literal face laws and length-four bar certificates."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'apoly'))
import theory293_coherence as c
import theory292_etp as old
import theory291_etp as etp
from theory290_coherence import associator


class FourthComparison(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = c.build_report()

    def test_exhaustive_native_checks(self):
        self.assertEqual(self.report['local']['1']['linear_solver']['rank'], 1)
        self.assertEqual(self.report['local']['2']['linear_solver']['unknown_top_coefficients'], 216)
        self.assertEqual(self.report['local']['2']['linear_solver']['rank'], 161)
        self.assertEqual(self.report['local']['1']['morphism_checks'], 162)
        self.assertEqual(self.report['local']['2']['morphism_checks'], 4802)
        self.assertEqual(self.report['local']['2']['directed_edge_naturality_checks'], 14406)
        self.assertEqual(self.report['truncated_bar']['chain_map_checks'], 5840)
        self.assertEqual(self.report['strict_unit_arity4_checks'], 2960)
        saved = ROOT/'theory293-coherence.json'
        if saved.exists():
            self.assertEqual(json.loads(saved.read_text()), json.loads(json.dumps(self.report)))

    def test_interval_independent_scalar_inverse(self):
        e0, _, u = c.basis(1)
        self.assertEqual(c.f(u,u,u,u).values, (Q(1,24),))
        self.assertEqual(c.inverse_f(u,u,u,u).values, (-Q(1,4),))
        # Ordered-partition coefficient of F(G(t)), calculated as rational scalars.
        inverse = {1: Q(1), 2: -Q(1,2), 3: Q(1,3), 4: -Q(1,4)}
        forward = {1: Q(1), 2: Q(1,2), 3: Q(1,6), 4: Q(1,24)}
        for outer, inner in ((forward,inverse),(inverse,forward)):
            total = Q(0)
            for cuts in ((4,),(1,3),(2,2),(3,1),(1,1,2),(1,2,1),(2,1,1),(1,1,1,1)):
                term = outer[len(cuts)]
                for size in cuts:
                    term *= inner[size]
                total += term
            self.assertEqual(total, 0)
        self.assertEqual(c.morphism_residual((e0,u,u,u),omit_highest=True).values,(Q(1,24),))
        self.assertTrue(c.morphism_residual((e0,u,u,u)).is_zero())

    def test_lower_components_unchanged(self):
        for n in (1,2):
            for arity in (1,2,3):
                for args in product(c.basis(n),repeat=arity):
                    self.assertEqual(c.f(*args),old.f(*args))
                    self.assertEqual(c.inverse_f(*args),old.inverse_f(*args))

    def test_dense_triangle_and_gluing(self):
        args=(c.Cochain(2,0,(Q(2,3),-4,7)),c.Cochain(2,1,(2,Q(-1,3),5)),
              c.Cochain(2,2,(Q(4,5),)),c.Cochain(2,2,(Q(8,9),)))
        for inverse in (False,True):
            self.assertTrue(c.morphism_residual(args,inverse=inverse).is_zero())
            self.assertTrue(c.composition_residual(args,reverse=inverse).is_zero())
        k=c.Complex(((0,1,2),(1,2,3)))
        values=tuple(c.GlobalCochain(k,1,tuple(Q(j+i+1,i+2) for j in range(5))) for i in range(4))
        for inverse in (False,True):
            result=c.global_f(*values,inverse=inverse)
            operation=c.inverse_f if inverse else c.f
            for face in k.facets:
                self.assertEqual(result.restrict(face),operation(*(a.restrict(face) for a in values)))
        with self.assertRaisesRegex(ValueError,'common-face mismatch'):
            c.glue(k,(c.Cochain(2,1,(0,0,1)),c.Cochain(2,1,(0,0,0))))

    def test_etp_no_strict_transport(self):
        e0,_,u=c.basis(1)
        self.assertEqual(associator(e0,e0,u).values,(Q(1,4),))
        k=c.Complex(((0,1,2),(1,2,3)))
        self.assertTrue(etp.law_certificate(k,4512)['holds_for_all_rational_cochains'])
        with self.assertRaisesRegex(ValueError,'infinite'):
            etp.interpreted_implication(k,63,1692,'finite')
        self.assertFalse(self.report['strict_magma_transport'])

    def test_literal_service_and_bounds(self):
        packet={'dimension':1,'inputs':[{'degree':1,'values':[1]} for _ in range(4)],'direction':'whitney-to-aw'}
        self.assertEqual(c.service(packet)['higher_map_values'],['1/24'])
        packet['direction']='aw-to-whitney'
        self.assertEqual(c.service(packet)['higher_map_values'],['-1/4'])
        for wrong in (0.5,True,'1/0'):
            packet['inputs'][0]['values']=[wrong]
            with self.assertRaises(ValueError):
                c.service(packet)
        with self.assertRaisesRegex(ValueError,'word-length'):
            c.bar_map(1,{(2,2,2,2,2):Q(1)})
        with self.assertRaises(ValueError):
            c.service({'dimension':3,'inputs':[],'direction':'whitney-to-aw'})
        with self.assertRaises(ValueError):
            c.service({'dimension':1,'inputs':[],'direction':'strict-magma'})

    def test_next_zero_extension_fails(self):
        e0,_,u=c.basis(1)
        self.assertEqual(c.zero_fifth_extension_residual((e0,u,u,u,u)).values,(Q(1,120),))

    def test_actual_circle_client(self):
        packet={'receiver':c.CIRCLE_RECEIVER,'direction':'whitney-to-aw',
                'inputs':[{'degree':1,'values':[1,1,1]} for _ in range(4)]}
        self.assertEqual(c.circle_service(packet)['values'],['1/24']*3)
        packet['direction']='aw-to-whitney'
        self.assertEqual(c.circle_service(packet)['values'],['-1/4']*3)
        for edge in c.CIRCLE.facets:
            for t in (Q(0),Q(1,3),Q(1)):
                point=c.circle_chart(edge,t)
                self.assertEqual(sum(x*x for x in point['numerator']),point['normalizing_square'])
        self.assertEqual(c.circle_chart((0,1),0),c.circle_chart((0,2),0))
        self.assertEqual(c.circle_chart((0,1),1),c.circle_chart((1,2),0))
        self.assertEqual(c.circle_chart((0,2),1),c.circle_chart((1,2),1))
        packet['receiver']='complex-unit-circle-scheme'
        with self.assertRaises(ValueError):
            c.circle_service(packet)
        with self.assertRaises(ValueError):
            c.circle_chart((0,1),0.5)


if __name__ == '__main__':
    unittest.main()
