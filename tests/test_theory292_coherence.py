"""Exact arity-five, higher AW comparison, native gluing, and cast rejection."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'apoly'))
import theory292_coherence as c
import theory292_etp as e
from theory290_coherence import Form, dupont, integration, whitney


class ArityFive(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = c.build_report()

    def test_complete_basis_and_face_counts(self):
        self.assertEqual(self.report['local']['1']['nonzero_b5_tuples'], 10)
        self.assertEqual(self.report['local']['2']['nonzero_b5_tuples'], 1524)
        self.assertEqual(self.report['local']['2']['coderivation_checks'], 16807)
        self.assertEqual(self.report['triangle_edge_naturality_checks'], 50421)
        saved = ROOT/'theory292-coherence.json'
        if saved.exists():
            self.assertEqual(json.loads(saved.read_text()), json.loads(json.dumps(self.report)))

    def test_fourteen_independent_planar_trees(self):
        def trees(size):
            if size == 1:
                return [None]
            return [(a,z) for k in range(1,size) for a in trees(k) for z in trees(size-k)]
        def leaves(tree):
            return 1 if tree is None else leaves(tree[0])+leaves(tree[1])
        def evaluate(tree, args, root=False):
            if tree is None:
                return whitney(args[0])
            split = leaves(tree[0])
            left, right = evaluate(tree[0], args[:split]), evaluate(tree[1], args[split:])
            value = (left*right).scale(c.parity_sign(left.degree))
            return value if root else dupont(value)
        self.assertEqual(len(trees(5)),14)
        args = tuple(c.basis(2)[i] for i in (0,0,3,6,6))
        forms = Form(2,2,{})
        for tree in trees(5):
            forms = forms+evaluate(tree,args,root=True)
        self.assertEqual(integration(forms),c.b(*args))
        self.assertEqual(c.b(*args).values,(-Q(1,2880),))

    def test_nonzero_and_omission_controls(self):
        interval = c.basis(1)
        self.assertEqual(c.b(interval[0],*(interval[2],)*4).values,(-Q(1,720),))
        args=(interval[0],interval[0],interval[2],interval[2],interval[2])
        self.assertEqual(c.coderivation_residual(args,omit_b5=True).values,(-Q(1,144),))
        tri=c.basis(2)
        args=tuple(tri[i] for i in (0,0,1,6,6))
        self.assertEqual(c.coderivation_residual(args,omit_b5=True).values,(-Q(1,810),))
        self.assertTrue(c.coderivation_residual(args).is_zero())

    def test_actual_gluing_and_mismatch(self):
        k=c.Complex(((0,1,2),(1,2,3)))
        args=tuple(c.GlobalCochain(k,d,tuple(Q(j+1,i+2) for j in range(len(k.faces(d)))))
                   for i,d in enumerate((0,1,1,1,1)))
        out=c.global_b(*args)
        for facet in k.facets:
            self.assertEqual(out.restrict(facet),c.b(*(a.restrict(facet) for a in args)))
        with self.assertRaisesRegex(ValueError,'common-face mismatch'):
            c.glue(k,(c.Cochain(2,1,(0,0,1)),c.Cochain(2,1,(0,0,0))))

    def test_literal_service_guards(self):
        value={'dimension':1,'inputs':[{'degree':0,'values':[1,0]}]+[{'degree':1,'values':[1]} for _ in range(4)]}
        self.assertEqual(c.service(value)['b5_values'],['-1/720'])
        for wrong in (0.5,True,'1/0'):
            value['inputs'][1]['values']=[wrong]
            with self.assertRaises(ValueError):
                c.service(value)
        with self.assertRaises(ValueError):
            c.service({'dimension':3,'inputs':[]})


class HigherComparison(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report=e.build_report()

    def test_full_native_comparison(self):
        self.assertEqual(self.report['local']['1']['morphism_equations_checked'],72)
        self.assertEqual(self.report['local']['2']['morphism_equations_checked'],784)
        self.assertEqual(self.report['local']['2']['edge_naturality_equations_checked'],2352)
        self.assertEqual(self.report['truncated_bar']['chain_map_checks'],876)
        self.assertEqual(self.report['strict_unit_higher_component_checks'],388)
        saved=ROOT/'theory292-etp.json'
        if saved.exists():
            self.assertEqual(json.loads(saved.read_text()),json.loads(json.dumps(self.report)))

    def test_interval_maps_are_not_strict_casts(self):
        e0,_,u=c.basis(1)
        self.assertEqual(e.f(u,u).values,(Q(1,2),))
        self.assertEqual(e.f(u,u,u).values,(Q(1,6),))
        self.assertEqual(e.inverse_f(u,u,u).values,(Q(1,3),))
        self.assertEqual(e.morphism_residual((e0,u),omit_highest=True).values,(Q(1,2),))
        self.assertEqual(e.morphism_residual((e0,u,u),omit_highest=True).values,(Q(1,6),))
        self.assertFalse(self.report['ETP_boundary']['strict_AW_E4512']['nonzero_residual_coordinates'])
        self.assertTrue(self.report['ETP_boundary']['higher_comparison_does_not_transport_strict_magma_laws'])

    def test_dense_morphisms_and_inverses(self):
        args=(c.Cochain(2,0,(Q(2,3),-4,7)),c.Cochain(2,2,(Q(4,5),)),c.Cochain(2,2,(Q(8,9),)))
        for inverse in (False,True):
            self.assertTrue(e.morphism_residual(args,inverse=inverse).is_zero())
            self.assertTrue(e.composition_residual(args,reverse=inverse).is_zero())

    def test_fourth_map_cannot_be_silently_omitted(self):
        e0,_,u=c.basis(1)
        args=(e0,u,u,u)
        out=c.zero(1,1)
        for split in range(1,4):
            out=out+e.aw_b(e.f(*args[:split]),e.f(*args[split:]))
        for k in range(2,5):
            for j in range(5-k):
                sign=c.parity_sign(sum(a.degree-1 for a in args[:j]))
                out=out-e.f(*(args[:j]+(c.b(*args[j:j+k]),)+args[j+k:])).scale(sign)
        self.assertEqual(out.values,(Q(1,24),))

    def test_sparse_exact_solver_and_rejection(self):
        solution,rank=e.solve_rational([({0:2,1:1},Q(3)),({0:1,1:1},Q(2))],2)
        self.assertEqual((solution,rank),((Q(1),Q(1)),2))
        with self.assertRaisesRegex(ValueError,'inconsistent'):
            e.solve_rational([({},Q(1))],1)
        with self.assertRaisesRegex(ValueError,'word-length'):
            e.bar_map(1,{(2,2,2,2):Q(1)})

    def test_comparison_literal_service_guards(self):
        value={'dimension':1,'inputs':[{'degree':1,'values':[1]} for _ in range(3)],'direction':'whitney-to-aw'}
        self.assertEqual(e.service(value)['higher_map_values'],['1/6'])
        value['direction']='aw-to-whitney'
        self.assertEqual(e.service(value)['higher_map_values'],['1/3'])
        value['direction']='strict-magma'
        with self.assertRaises(ValueError):
            e.service(value)


if __name__=='__main__':
    unittest.main()
