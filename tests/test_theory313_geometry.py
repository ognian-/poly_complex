import copy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'apoly'))
from theory312_geometric_work2 import witness
from theory313_geometry import (ZERO, INFINITY, boundary, cap, certificate,
    face_chain, graph_chain, product_chain, receive_graph_square, sphere, thom_value)


def service_witness(*params):
    return {'status':'constructed', **witness(*params),
            'output_kind':'literal algebraic graph-square recipe', 'automatic_promotions':0}


class Geometry313Tests(unittest.TestCase):
    def test_octrahedral_and_product_orientations(self):
        self.assertEqual(len(sphere()), 8)
        self.assertEqual(len(graph_chain()), 384)
        self.assertEqual(boundary(sphere()), {})
        self.assertEqual(boundary(graph_chain()), {})
        self.assertEqual(sum(c*thom_value(tuple((v,0) for v in s),0,ZERO)
                             for s,c in sphere().items()),1)
        self.assertEqual(sum(c*thom_value(tuple((v,0) for v in s),0,INFINITY)
                             for s,c in sphere().items()),1)

    def test_exhaustive_exact_finite_model(self):
        receipt = certificate()
        self.assertEqual(receipt['f_vector'][0],36)
        self.assertEqual(receipt['f_vector'][-1],384)
        self.assertGreater(receipt['cap_boundary_checks'], 5000)
        self.assertFalse(receipt['arbitrary_simplicial_caps_commute'])
        self.assertFalse(receipt['native_chow_return'])

    def test_each_face_and_corner_with_normal_orientation(self):
        for p in (ZERO,INFINITY):
            for factor in (0,1):
                self.assertEqual(cap(graph_chain(),factor,p),face_chain(factor,p))
            for q in (ZERO,INFINITY):
                self.assertEqual(cap(cap(graph_chain(),0,p),1,q),{((p,q),):1})
                self.assertEqual(cap(cap(graph_chain(),1,q),0,p),{((p,q),):1})

    def test_parameters_transport_not_new_combinatorics(self):
        for params in ((-2,3,5,-7), (3,0,4,-1), (-100,100,100,-100)):
            result = receive_graph_square(service_witness(*params))
            self.assertEqual(result['parameters'], list(params))
            self.assertEqual(result['output_kind'],'NativeIntegralThomCapGraphSquare')

    def test_input_not_trusted_flags(self):
        original = service_witness(0,2,3,5)
        for field, value in [('parameters',[0,0,3,5]), ('parameters',[True,2,3,5]),
                             ('graph_functions',['x','y']),
                             ('native_graph_square',1), ('boundary_squared_zero',False),
                             ('square_corners',[]), ('output_kind','TopologicalClass')]:
            forged = copy.deepcopy(original)
            forged[field] = value
            with self.assertRaises(ValueError):
                receive_graph_square(forged)
        with self.assertRaises(ValueError): receive_graph_square(witness(0,2,3,5))
        with self.assertRaises(ValueError): receive_graph_square(service_witness(-101,2,3,5))
        for alias in (True,1.0):
            nested = copy.deepcopy(original)
            nested['square_corners'][0]['first_boundary'] = alias
            with self.assertRaises(ValueError): receive_graph_square(nested)
        nested = copy.deepcopy(original)
        nested['square_corners'][0]['point'][0] = False
        with self.assertRaises(ValueError): receive_graph_square(nested)

    def test_exact312_service_envelope(self):
        raw=witness(-2,3,5,-7)
        packet={'status':'constructed',**raw,'output_kind':'literal algebraic graph-square recipe',
                'automatic_promotions':0}
        self.assertEqual(receive_graph_square(packet)['output_sort'],'NativeThomCapGraphSquare')
        packet['unreviewed_claim']='arbitrary integral commuting caps'
        with self.assertRaises(ValueError): receive_graph_square(packet)

    def test_product_boundary_sign_on_odd_factor(self):
        e={(0,1):1};f={(1,2):1}
        lhs=boundary(product_chain(e,f))
        a=product_chain(boundary(e),f);b=product_chain(e,boundary(f))
        rhs=dict(a)
        for s,c in b.items(): rhs[s]=rhs.get(s,0)-c
        self.assertEqual(lhs,{s:c for s,c in rhs.items() if c})


if __name__ == '__main__': unittest.main()
