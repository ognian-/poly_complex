"""Independent complete-map checks for the new integral higher filler."""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as F
import cmath
import json
import unittest

import theory350_geometry as previous
import theory351_geometry as g


def independent_key(factors):
    keys = []
    for factor in factors:
        values = [(F(v['u']), F(v['exponent']), F(v['phase'])) for v in factor]
        if all(u == 0 for u, _, _ in values):
            keys.append(('pole', 0)); continue
        if all(u == 1 for u, _, _ in values):
            keys.append(('pole', 1)); continue
        phase = values[0][2]
        shift = phase.numerator//phase.denominator
        keys.append(('actual-radial-map', tuple(v[0] for v in values),
                     tuple(v[1] for v in values), tuple(v[2]-shift for v in values)))
    return (len(factors[0])-1, *keys)


def independent_chain(rows):
    result = defaultdict(int)
    for row in rows:
        result[independent_key(row['factor_affine_vertex_values'])] += row['coefficient']
    return {key: c for key, c in result.items() if c}


def independent_boundary(rows):
    result = defaultdict(int)
    for row in rows:
        factors = row['factor_affine_vertex_values']
        for omitted in range(row['dimension']+1):
            face = [factor[:omitted]+factor[omitted+1:] for factor in factors]
            result[independent_key(face)] += row['coefficient']*(-1)**omitted
    return {key: c for key, c in result.items() if c}


def evaluate(row, weights):
    points = []
    for factor in row['factor_affine_vertex_values']:
        u, exponent, phase = [sum(float(F(v[key]))*weight for v, weight in zip(factor, weights))
                              for key in ('u', 'exponent', 'phase')]
        points.append(((1-u)**exponent, u**exponent*cmath.exp(2j*cmath.pi*phase)))
    a,b = points[0]; c,d = points[1]
    return (2*a*c, 2*b*d, a*d-b*c, a*d+b*c)


class IntegralHigherComposition(unittest.TestCase):
    def test_all_192_pair_realizations_bound_the_frozen_350_residual(self):
        for k in range(1,9):
            for l in range(1,9):
                for realization in ({'axis': 0}, {'axis': 1}, {'reduced': (2,3)}):
                    frozen = (previous.degree_correction(k*l, **realization)+
                              tuple((-c, s) for c,s in g.cover_push(previous.degree_correction(l, **realization), k))+
                              tuple((-l*c, s) for c,s in previous.degree_correction(k, **realization)))
                    four = previous.encode_chain(g.four_filler(k,l, **realization))
                    self.assertEqual(independent_boundary(four), independent_chain(previous.encode_chain(frozen)))
                    self.assertFalse(independent_boundary(previous.encode_chain(frozen)))
                    self.assertTrue(all(row['dimension'] == 4 for row in four))

    def test_pole_edge_correction_is_necessary_in_the_parameter_domain(self):
        k,l = 2,3
        raw = (g._angular_cone(k*l)+g._scale(g._angular_cone(l),-1)+
               tuple(item for j in range(l) for item in g._scale(g._strip(g._angular_cone(k),j,l),-1)))
        # This raw domain chain is not closed. Its mapped boundary vanishes
        # only because the remaining faces lie at poles with total coefficient zero.
        self.assertTrue(previous._domain_boundary(raw))
        pole_boundary = g._mapped(tuple((c,vs) for vs,c in previous._domain_boundary(raw).items()),
                                  k*l, lambda _: F(1), axis=0)
        self.assertFalse(independent_chain(previous.encode_chain(pole_boundary)))
        cone = g.angular_composition_filler_domain(k,l)
        self.assertTrue(cone)
        angular_boundary = independent_boundary(previous.encode_chain(g._mapped(cone,k*l,lambda _: F(1),axis=0)))
        angular_target = independent_chain(previous.encode_chain(g._mapped(raw,k*l,lambda _: F(1),axis=0)))
        self.assertEqual(angular_boundary, angular_target)

    def test_actual_interior_maps_and_vertex_only_hostile(self):
        rows = previous.encode_chain(g.four_filler(2,3,reduced=(2,3)))
        for row in rows:
            for weights in ((.2,.2,.2,.2,.2), (.05,.1,.15,.3,.4)):
                point = evaluate(row,weights)
                self.assertGreater(max(abs(v) for v in point), 0)
                self.assertLess(abs(point[0]*point[1]+point[2]**2-point[3]**2), 1e-11)
            for factor in row['factor_affine_vertex_values']:
                for vertex in factor:
                    self.assertTrue(0 <= F(vertex['u']) <= 1)
                    self.assertGreater(F(vertex['exponent']),0)
        first = previous.encode_chain(previous.canonical_cycle(axis=0))[1]
        changed = deepcopy(first)
        changed['factor_affine_vertex_values'][0][1]['phase'] = '2'
        # Both vertex targets are poles, yet the angular interior map changed.
        self.assertNotEqual(independent_key(first['factor_affine_vertex_values']),
                            independent_key(changed['factor_affine_vertex_values']))

    def test_three_associative_paths_give_nonzero_but_closed_four_chain(self):
        for degrees in ((2,2,2),(2,3,2),(3,2,3),(8,7,6)):
            rows = previous.encode_chain(g.triple_residual(*degrees,axis=0))
            self.assertFalse(independent_boundary(rows))
            self.assertTrue(independent_chain(rows))
            self.assertTrue(all(all(F(v['u']) == 0 for v in row['factor_affine_vertex_values'][1])
                                for row in rows))
        self.assertFalse(independent_chain(previous.encode_chain(g.triple_residual(1,3,2,axis=0))))
        result = g.receive_packet(g.fixture(g.MODES[1]))['analysis']['result']['construction']
        self.assertFalse(result['literal_strict_coherence'])
        self.assertIn('no explicit five-chain',result['five_chain_status'])

    def test_fundamental_quadric_cycle_and_ambient_filler_ambiguity(self):
        omega = previous.encode_chain(g.fundamental_quadric_cycle())
        self.assertEqual(len(omega),96)
        self.assertFalse(independent_boundary(omega))
        self.assertTrue(independent_chain(omega))
        for multiple in (-3,0,2):
            packet = g.fixture(g.MODES[3],ambiguity_multiple=multiple)
            result = g.receive_packet(packet)['analysis']['result']['construction']
            self.assertEqual(result['alternate_minus_chosen_integral_H4_coordinate'],multiple)
            expected = previous.encode_chain(g.composition_residual(2,3,axis=0))
            self.assertEqual(independent_boundary(result['actual_alternate_four_filler']),independent_chain(expected))
            self.assertEqual(result['same_first_ruling_cover_extensions']['integral_H4_pushforward_degrees'],[2,4])

    def test_actual_postcomposition_respects_boundary_and_strict_chain_maps(self):
        for name in g.REALIZATIONS:
            packet = g.fixture(g.MODES[2],realization=name,postcomposition_powers=[3,2])
            construction = g.receive_packet(packet)['analysis']['result']['construction']
            self.assertEqual(independent_boundary(construction['actual_integral_four_chain']),
                             independent_chain(construction['actual_three_boundary']))
            self.assertTrue(construction['strict_double_postcomposition_verified'])
            self.assertFalse(construction['canonical_cycle_replacement'])

    def test_unnormalized_cap_or_sign_changes_are_detected(self):
        rows = previous.encode_chain(g.four_filler(2,3,axis=0))
        expected = independent_boundary(rows)
        bad = deepcopy(rows)
        bad[0]['coefficient'] *= -1
        self.assertNotEqual(independent_boundary(bad),expected)
        capless = [row for row in rows if len(set(v['u'] for v in row['factor_affine_vertex_values'][0])) > 1]
        self.assertNotEqual(independent_boundary(capless),expected)

    def test_native_json_guards_and_derived_cover_products(self):
        for mode in g.MODES:
            packet = json.loads(json.dumps(g.fixture(mode)))
            result = g.receive_packet(packet)
            self.assertEqual(result['analysis']['input'],packet)
            self.assertEqual(result['analysis']['result']['output_sort'],g.OUTPUT_SORT)
            self.assertEqual(result['automatic_promotions'],0)
        for degrees in ([0,2],[-1,2],[True,2],[1.0,2],[9,2],['2',3]):
            with self.assertRaises(ValueError): g.receive_packet(g.fixture(cover_degrees=degrees))
        for key,value in (('coefficient','F4'),('receiver','retained Work2 C4'),
                          ('chain_convention','normalized chains'),('automatic_promotions',True),
                          ('normalization_powers',[2,4]),('ambiguity_multiple',True),
                          ('ambiguity_multiple',9),('third_cover_degree',0)):
            packet=g.fixture(); packet[key]=value
            with self.assertRaises(ValueError): g.receive_packet(packet)
        packet=g.fixture(); packet['unknown_filler_uniqueness']=True
        with self.assertRaises(ValueError):g.receive_packet(packet)
        # Derived degree 8*7*6=336 is legal although each supplied power is bounded by 8.
        packet=g.fixture(g.MODES[1],cover_degrees=[8,7],third_cover_degree=6)
        self.assertTrue(g.receive_packet(packet)['accepted'])


if __name__ == '__main__': unittest.main()
