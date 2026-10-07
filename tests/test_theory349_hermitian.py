"""Independent geometric and saturation controls for the F4 receiver."""
import unittest
from fractions import Fraction
from itertools import combinations, product
import theory349_hermitian as h


class HermitianGeneratorTests(unittest.TestCase):
    def test_field_and_actual_polynomial_lines(self):
        self.assertEqual(h.mul(2, 2), 3)
        self.assertEqual(h.mul(2, 3), 1)
        self.assertEqual(h.mul(3, 3), 2)
        for x in (1, 2, 3): self.assertEqual(h.fpow(x, 3), 1)
        self.assertEqual(len(h.lines()), 27)
        all_points = set()
        for line in h.lines():
            point_set = set()
            ideal = h.nullspace(line)
            for s, t in product(range(4), repeat=2):
                if s == t == 0: continue
                v = tuple(h.mul(s, a)^h.mul(t, b) for a, b in zip(*line))
                self.assertEqual(h.dot(v, [h.fpow(x, 2) for x in v]), 0)
                self.assertTrue(all(h.dot(f, v) == 0 for f in ideal))
                point_set.add(h.canonical_point(v))
            self.assertEqual(len(point_set), 5)
            all_points.update(point_set)
        self.assertEqual(len(all_points), 45)
        # Set-theoretic point checks alone do not imply geometric containment:
        # the implementation also emits the four literal polynomial coefficients.
        self.assertTrue(all(h.cubic_coefficients(*line) == (0, 0, 0, 0) for line in h.lines()))

    def test_intersections_are_geometric_not_rational_point_counts(self):
        ls, gram = h.lines(), h.gram()
        point_sets = []
        for line in ls:
            point_sets.append({h.canonical_point(tuple(h.mul(s, a)^h.mul(t, b) for a, b in zip(*line)))
                for s, t in product(range(4), repeat=2) if s or t})
        for i, j in combinations(range(27), 2):
            self.assertEqual(gram[i][j], len(point_sets[i]&point_sets[j]))
        for i in range(27):
            self.assertEqual(gram[i][i], 2-3)  # deg N_{line/X}=2*1-3.
            self.assertNotEqual(gram[i][i], len(point_sets[i]))
        self.assertEqual(sum(gram[i][j] for i, j in combinations(range(27), 2)), 135)

    def test_full_target_and_unimodular_integral_comparison(self):
        r = h.line_lattice()
        self.assertEqual(r['cohomology_dimension_derivation']['b2'], 7)
        self.assertEqual(r['cohomology_dimension_derivation']['l_adic_Euler_characteristic'], 9)
        lat = r['lattice']; ids = lat['marked_line_ids']
        self.assertEqual(ids, [0, 4, 8, 19, 21, 26, 1])
        for i, j in combinations(ids[:6], 2): self.assertEqual(h.gram()[i][j], 0)
        self.assertEqual(sum(h.gram()[ids[-1]][i] for i in ids[:6]), 2)
        self.assertEqual(h.determinant(lat['basis_gram']), 1)
        # Any integer pairings with the actual seven producers have integer
        # coordinates. This tests saturation beyond the27 supplied lines.
        pairings = [13, -7, 19, 0, 31, -23, 4]
        coords = h.matmul([pairings], lat['inverse_gram'])[0]
        self.assertTrue(all(type(x) is int for x in coords))
        self.assertEqual(h.matmul([coords], lat['basis_gram'])[0], pairings)
        self.assertEqual(lat['nonzero_Gram_Smith_factors'], [1]*7)
        self.assertFalse(r['p_adic_minimal_receiver']['source_bound_sharp_on_this_receiver'])
        self.assertFalse(r['complex_Fermat_adapter'])
        self.assertFalse(r['integral_etale_torsion_claim'])
        # Six skew lines already have det1, yet do not span the rank7 target.
        self.assertEqual(h.determinant([row[:6] for row in lat['basis_gram'][:6]]), 1)
        self.assertLess(6, r['full_comparison']['target_dimension'])

    def test_all45_scheme_factorizations_and_principal_divisors(self):
        for i in range(45):
            r = h.plane_relation(i)
            self.assertEqual(len(r['actual_line_ids']), 3)
            self.assertEqual(r['geometric_multiplicities'], [1, 1, 1])
            factors = r['actual_linear_factors']
            # The three distinct restrictions certify reduced components.
            self.assertEqual(len(set(map(tuple, factors))), 3)
            self.assertEqual(r['class_coordinates'], h.lattice_data()['hyperplane_coordinates'])
            self.assertFalse(r['singular_bounding_chain_over_C_supplied'])
        self.assertNotEqual(h.plane_relation(1)['actual_plane_form'], h.plane_relation(0)['actual_plane_form'])

    def test_full20_integral_relations_emit_literal_rational_functions(self):
        basis = h.principal_relation_basis()
        self.assertEqual(basis['principal_relation_saturation_index'], 1)
        rows = basis['actual_principal_divisor_kernel_basis']
        self.assertEqual(len(rows), 20)
        for row in rows:
            out = h.compile_line_relation(row)
            self.assertEqual(out['status'], 'principal-relation-constructed')
            divisor = [0]*27
            rational = out['rational_function']
            for sign, side in ((1, 'numerator'), (-1, 'denominator')):
                for term in rational[side]:
                    plane = term['plane_id']
                    self.assertEqual(term['actual_linear_form'], list(h.points_and_planes()[plane][1]))
                    # Reconstruct divisor directly from actual contained ideals.
                    for i, line in enumerate(h.lines()):
                        if all(h.dot(term['actual_linear_form'], v) == 0 for v in line):
                            divisor[i] += sign*term['exponent']
            self.assertEqual(divisor, row)
            self.assertEqual(sum(t['exponent'] for t in rational['numerator']),
                             sum(t['exponent'] for t in rational['denominator']))
        combined = [sum(((-1)**i)*(i+2)*row[j] for i, row in enumerate(rows)) for j in range(27)]
        self.assertEqual(h.compile_line_relation(combined)['actual_principal_divisor'], combined)
        nonzero = [1]+[0]*26
        self.assertEqual(h.compile_line_relation(nonzero)['status'], 'nonzero-class-obstruction')

    def test_primitive_E6_is_not_the_ambient_generator_discriminant(self):
        r = h.primitive_lattice()
        self.assertEqual(h.determinant(r['negative_E6_gram']), 3)
        self.assertTrue(r['primitive_form_negative_definite'])
        self.assertTrue(r['ambient_integral_lattice_unimodular'])
        self.assertEqual(r['hyperplane_plus_primitive_direct_sum_index'], 3)
        # Independently reconstruct an arbitrary integral primitive class from
        # the displayed root formula, including large and negative coefficients.
        a = 7; b = [-4, 3, -12, 8, -19, 3]
        self.assertEqual(3*a+sum(b), 0)
        adjusted = [x+a if i < 3 else x for i, x in enumerate(b)]
        coeff = [sum(adjusted[:i+1]) for i in range(5)]+[a]
        canonical = h.lattice_data()['canonical_H_and_E_rows']
        target = [a*canonical[0][j]+sum(b[i]*canonical[i+1][j] for i in range(6)) for j in range(7)]
        self.assertEqual(h.matmul([coeff], r['root_rows_in_marked_line_basis'])[0], target)

    def test_runtime_guard_rejects_receiver_and_authority_coercions(self):
        for mode in h.MODES: self.assertTrue(h.receive_packet(h.fixture(mode))['accepted'])
        changes = [('field', 'C'), ('comparison', 'complex Hodge H2'),
                   ('orientation', 'point-count diagonal'), ('grading', 'untwisted H2'),
                   ('receiver', 'Fermat cubic over C'), ('plane', True), ('plane', 45),
                   ('plane', Fraction(1, 2)), ('automatic_promotions', True),
                   ('automatic_promotions', 1), ('relation', [0]*26)]
        for key, value in changes:
            p = h.fixture(); p[key] = value
            with self.assertRaises(ValueError): h.receive_packet(p)
        p = h.fixture(); p['relation'][0] = True
        with self.assertRaises(ValueError): h.receive_packet(p)


if __name__ == '__main__': unittest.main()
