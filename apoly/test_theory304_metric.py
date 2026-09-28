import copy
import unittest

import sympy as s

from theory301_metric import L, forward
from theory304_metric import (Z, construct, evaluate, gap_certificate, recover,
                              reconstruct_response, samples_from_native)


def literal_request(apices, codes, epsilon):
    from theory299_transport import serial
    return serial({'epsilon': s.Rational(epsilon), 'codes': list(map(s.Rational, codes)),
                   'samples': samples_from_native(apices, codes, epsilon)})


class SampleMetric(unittest.TestCase):
    def test_nonuniform_signed_geometry_response_only(self):
        apices = ((-2, s.Rational(1,4)), (s.Rational(1,3), s.Rational(1,6)),
                  (s.Rational(7,5), s.Rational(2,9)))
        codes = [1,2,5]
        e = s.Rational(2,3)
        answer = recover(e, codes, samples_from_native(apices, codes, e))
        self.assertEqual(answer['apices'], apices)
        expected = forward(apices, codes, e)
        for z in (-s.Rational(1,7), -19, 0):
            self.assertEqual(evaluate(answer['response_packet'], z), evaluate(expected, z))
        self.assertTrue(answer['pole_extraction_certified'])
        self.assertFalse(answer['external_black_box_authenticated'])

    def test_sizes_one_through_eight(self):
        for m in range(1,9):
            geometry = tuple((s.Rational(i-2,i+1), s.Rational(i+1,m+1)) for i in range(m))
            answer = recover(2, list(range(1,m+1)), samples_from_native(geometry, list(range(1,m+1)), 2))
            self.assertEqual(answer['apices'], geometry)
            self.assertEqual(answer['response_packet']['degree'], m)

    def test_nonconsecutive_frequency_samples(self):
        geometry = [(s.Rational(-5,3), s.Rational(3,7)), (2,s.Rational(8,5))]
        points = [-s.Rational(1,11), -s.Rational(7,3), -9, -14]
        self.assertEqual(recover(3,[2,7],samples_from_native(geometry,[2,7],3,points))['apices'], tuple(geometry))

    def test_collision_and_changed_probe(self):
        geometry = [(0,s.Rational(1,4)), (1,s.Rational(1,6))]
        data = samples_from_native(geometry,[1,2],1)
        packet = reconstruct_response(2,data)
        self.assertEqual(packet['degree'],1)
        self.assertFalse(packet['native_realization_certified'])
        with self.assertRaisesRegex(ValueError,'collision'):
            recover(1,[1,2],data)
        self.assertEqual(recover(2,[1,2],samples_from_native(geometry,[1,2],2))['apices'],tuple(geometry))

    def test_constant_energy_is_not_optional(self):
        data = samples_from_native([(0,1),(2,3)],[1,2],1)
        # L annihilates ONE, so the scalar reconstruction sees no difference.
        changed = [{'z': row['z'], 'response': row['response']+L} for row in data]
        packet = reconstruct_response(2,changed)
        self.assertEqual(packet['degree'],2)
        with self.assertRaisesRegex(ValueError,'constant block'):
            recover(1,[1,2],changed)

    def test_full_matrix_common_denominator_check(self):
        data = samples_from_native([(0,1),(2,3)],[1,2],1)
        data[-1]['response'] += L
        with self.assertRaisesRegex(ValueError,'common-denominator'):
            reconstruct_response(2,data)

    def test_wrong_codes_and_non_rank_one_data(self):
        data = samples_from_native([(0,1),(2,3)],[1,2],1)
        with self.assertRaisesRegex(ValueError,'code'):
            recover(1,[2,3],data)
        packet = forward([(0,1)],[1],1)
        q, S = packet['poles'][0]
        packet['poles'] = ((q,S+L),)
        corrupt = [{'z':-1,'response':evaluate(packet,-1)}, {'z':-2,'response':evaluate(packet,-2)}]
        with self.assertRaisesRegex(ValueError,'rank-one'):
            recover(1,[1],corrupt)

    def test_unrestricted_alias_cannot_be_authenticated(self):
        geometry = [(0,1),(2,3)]
        data = samples_from_native(geometry,[1,2],1)
        base = forward(geometry,[1,2],1)
        alias_term = s.prod(Z-row['z'] for row in data)/(Z-7)**5
        for row in data:
            self.assertEqual(alias_term.subs(Z,row['z']),0)
        self.assertNotEqual(alias_term.subs(Z,-5),0)
        native = recover(1,[1,2],data)
        self.assertFalse(native['external_black_box_authenticated'])
        self.assertNotEqual(evaluate(base,-5)+alias_term.subs(Z,-5)*L, evaluate(base,-5))

    def test_positive_nonsimple_and_irrational_pole_guards(self):
        data = [{'z':z, 'response':z*s.eye(2)+s.Matrix([[z/(z+1),0],[0,0]])}
                for z in map(s.Integer,(-2,-3))]
        with self.assertRaisesRegex(ValueError,'positive simple rational poles'):
            reconstruct_response(1,data)
        # A rational strictly proper scalar can have irrational poles; bounded
        # rational-native receiver refuses, without declaring it non-realizable elsewhere.
        data = [{'z':z, 'response':z*s.eye(2)+s.Matrix([[z/(z*z-2),0],[0,0]])}
                for z in map(s.Integer,(-2,-3,-4,-5))]
        with self.assertRaisesRegex(ValueError,'positive simple rational poles'):
            reconstruct_response(2,data)
        data = [{'z':z, 'response':z*s.eye(2)+s.Matrix([[z/(z-1)**2,0],[0,0]])}
                for z in map(s.Integer,(-2,-3,-4,-5))]
        with self.assertRaisesRegex(ValueError,'positive simple rational poles'):
            reconstruct_response(2,data)

    def test_request_receiver_and_literal_guards(self):
        request = literal_request([(0,1),(2,3)],[1,2],1)
        result = construct(request)
        self.assertEqual(result['result']['apices'],[['0','1'],['2','3']])
        bad = copy.deepcopy(request)
        bad['samples'][0]['z'] = -1.0
        with self.assertRaises(ValueError): construct(bad)
        bad = copy.deepcopy(request)
        bad['epsilon'] = True
        with self.assertRaises(ValueError): construct(bad)
        bad = copy.deepcopy(request)
        bad['samples'][0]['response'][0][0] = '__import__("os")'
        with self.assertRaises(ValueError): construct(bad)
        bad = copy.deepcopy(request)
        bad['epsilon'] = 1 << 513
        with self.assertRaises(ValueError): construct(bad)
        bad = copy.deepcopy(request)
        bad['codes'] = list(range(1,10))
        with self.assertRaises(ValueError): construct(bad)

    def test_sample_guards(self):
        source = samples_from_native([(0,1),(2,3)],[1,2],1)
        for mutation in ('duplicate','zero','positive','few','nonsymmetric'):
            data = copy.deepcopy(source)
            if mutation == 'duplicate': data[0] = data[1]
            elif mutation == 'zero': data[0]['z'] = 0
            elif mutation == 'positive': data[0]['z'] = 1
            elif mutation == 'few': data.pop()
            else: data[0]['response'][0,1] += 1
            with self.assertRaises(ValueError): recover(1,[1,2],data)

    def test_unequal_stiffness_grid_certificate(self):
        result = gap_certificate([2,3],[1,2],s.Rational(1,10),4,128)
        lower, upper = result['optimum_interval']
        e = result['epsilon']
        self.assertEqual(abs(2/(1+e)-3/(1+2*e)),lower)
        # Independent finer rational validation is a companion, not the proof.
        for n in range(1001):
            x = s.Rational(1,10)+s.Rational(39*n,10000)
            self.assertLessEqual(abs(2/(1+x)-3/(1+2*x)),upper)
        self.assertEqual(2/(1+s.Integer(1))-3/(1+2*s.Integer(1)),0)
        self.assertGreater(upper,lower)

    def test_equal_stiffness_optimum_inside_design_box(self):
        result = gap_certificate([1,1],[1,2],s.Rational(1,10),2,256)
        optimum = 3-2*s.sqrt(2)
        lower, upper = result['optimum_interval']
        self.assertTrue(lower <= optimum <= upper)

    def test_design_guards(self):
        for arguments in (([2],[1],1,2,2), ([2,3],[1,1],1,2,2),
                          ([2,3],[1,2],2,1,2), ([2,3],[1,2],1,2,True)):
            with self.assertRaises(ValueError): gap_certificate(*arguments)


if __name__ == '__main__':
    unittest.main()
