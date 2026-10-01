"""Bounded independent reviewer controls; no author-file or source mutations.

These tests deliberately reconstruct small inputs from different presentations.
They are computational review evidence, not formal verification of the proofs.
"""
from fractions import Fraction as F
from itertools import combinations, permutations, product
import unittest

import theory345_cross as cross_client
import theory345_geometric as geometry
import theory345_normalization as normalization
import theory345_overlap as overlap
import theory345_pole as metric
import theory345_uniform as capture


POINTS = tuple(product(range(3), repeat=4))
POINT_NUMBER = {p: i for i, p in enumerate(POINTS)}
AXES = tuple(tuple(combinations(range(4), d)) for d in range(5))


def combine(*chains):
    answer = {}
    for chain, multiplier in chains:
        for key, value in chain.items():
            answer[key] = answer.get(key, 0) + multiplier * value
    return {key: value for key, value in answer.items() if value}


def independent_boundary(degree, chain):
    if not degree:
        return {}
    answer = []
    for address, coefficient in chain.items():
        origin, slot = divmod(address, len(AXES[degree]))
        p, axes = POINTS[origin], AXES[degree][slot]
        for position, axis in enumerate(axes):
            face = tuple(a for a in axes if a != axis)
            upper = tuple((v + (j == axis)) % 3 for j, v in enumerate(p))
            for point, sign in ((upper, 1), (p, -1)):
                row = len(AXES[degree - 1]) * POINT_NUMBER[point] + AXES[degree - 1].index(face)
                answer.append(({row: coefficient * sign * (-1) ** position}, 1))
    return combine(*answer)


def shift_add(values, modulus=None):
    answer = [0] * len(values)
    for j, value in enumerate(values):
        answer[j] += value
        answer[(j + 1) % len(values)] += value
    return [v % modulus for v in answer] if modulus else answer


def independent_quaternion(left, right):
    a, x = left[0], left[1:]
    b, y = right[0], right[1:]
    wedge = (x[1] * y[2] - x[2] * y[1],
             x[2] * y[0] - x[0] * y[2],
             x[0] * y[1] - x[1] * y[0])
    return (a * b - sum(u * v for u, v in zip(x, y)),
            *(a * y[i] + b * x[i] + wedge[i] for i in range(3)))


def elimination_determinant(columns):
    rows = [[F(column[i]) for column in columns] for i in range(4)]
    answer = F(1)
    for j in range(4):
        pivot = next((i for i in range(j, 4) if rows[i][j]), None)
        if pivot is None:
            return F(0)
        if pivot != j:
            rows[j], rows[pivot] = rows[pivot], rows[j]
            answer *= -1
        entry = rows[j][j]
        answer *= entry
        rows[j] = [v / entry for v in rows[j]]
        for i in range(j + 1, 4):
            multiple = rows[i][j]
            rows[i] = [a - multiple * b for a, b in zip(rows[i], rows[j])]
    return answer


class IndependentTheory345Review(unittest.TestCase):
    def test_signed_integral_contraction_on_mixed_columns(self):
        # Integral chains with negative/nonunit coefficients, not rank inference.
        for degree in range(3):
            count = (81, 324, 486)[degree]
            chain = {i: ((i * 7 + 3) % 11) - 5 for i in range(0, count, 7)
                     if ((i * 7 + 3) % 11) != 5}
            lhs = independent_boundary(degree + 1, overlap.contraction(degree, chain))
            if degree:
                lhs = combine((lhs, 1), (overlap.contraction(degree - 1,
                    independent_boundary(degree, chain)), 1))
            rhs = combine((chain, 1), (overlap.inclusion(degree,
                overlap.projection(degree, chain)), -1))
            self.assertEqual(lhs, rhs)

    def test_top_transfer_is_not_its_minimal_projection(self):
        for axes in AXES[3]:
            lifted = overlap.transfer(3, {axes: 1})
            representative = overlap.inclusion(3, {axes: 3})
            correction = combine((lifted, 1), (representative, -1))
            self.assertEqual(sorted(correction.values()).count(-2), 27)
            self.assertEqual(sorted(correction.values()).count(1), 54)
            self.assertFalse(independent_boundary(3, correction))
            self.assertFalse(overlap.projection(3, correction))
            self.assertFalse(overlap.fold(3, correction))
            self.assertTrue(correction)  # C4(source)=0, so it cannot be a source boundary.
            with self.assertRaises(ValueError):
                overlap.boundary(4, {0: 1})

    def test_degree_sensitive_integral_fold_does_not_become_mod3_rank6(self):
        for axes in AXES[2]:
            image = overlap.fold(2, overlap.inclusion(2, {axes: 1}))
            self.assertEqual(image, {axes: 9})
            self.assertEqual(image[axes] % 3, 0)
            lifted = overlap.transfer(2, {axes: 1})
            self.assertEqual(overlap.fold(2, lifted), {axes: 81})
            self.assertEqual(overlap.projection(2, lifted), {axes: 9})

    def test_reedy_off_diagonal_from_naturality_not_field_rank(self):
        # Delta2(1)=0, Delta2(2)=R; Delta1=P1. Naturality of s says y1+y2=0.
        ring = list(product(range(2), repeat=2))
        solutions = [(u, v) for u, v in product(ring, repeat=2)
                     if tuple(a ^ b for a, b in zip(u, v)) == (0, 0)]
        self.assertEqual(solutions, [(v, v) for v in ring])
        for a in ring:
            record = normalization.reedy_receiver(list(a))
            self.assertEqual(record['normalized_off_diagonal']['native_image_basis'], [[1, 0], [1, 0]])
            self.assertEqual(record['normalized_off_diagonal']['Hom_Delta1_Delta2'], 0)
            phi = record['selected']['Phi']
            constants = ([[0, 0], [1, 0], [0, 0]], [[0, 0], [0, 0], [1, 0]])
            self.assertTrue(any(normalization.algebra_product(phi, constant) !=
                                normalization.algebra_product(constant, phi)
                                for constant in constants))

    def test_cyclic_N1_multiplicity_and_full_small_F2_fibres(self):
        self.assertEqual(normalization.cyclic_operator(1), [[2]])
        self.assertEqual(normalization.cyclic_operator(1, 2), [[0]])
        self.assertIsNone(normalization.cyclic_receiver([1])['chosen_section'])
        self.assertEqual(normalization.cyclic_receiver([2])['chosen_section'], [1])
        for size in range(1, 6):
            for target in product((0, 1), repeat=size):
                expected = [v for v in product((0, 1), repeat=size)
                            if shift_add(v, 2) == list(target)]
                got = normalization.cyclic_receiver(list(target), 2)['choice_fibre']
                self.assertCountEqual([tuple(v) for v in got], expected)

    def test_free_lower_boundary_cannot_be_paid_by_cyclic_wraparound(self):
        rows = [dict(id='at0', start=0, end=0, multiplicity=1),
                dict(id='at2', start=2, end=2, multiplicity=1)]
        free = normalization.free_segments(rows)
        self.assertFalse(free['speh_type_numerical_criterion'])
        self.assertNotEqual(free['orbit_profiles'][0]['below_support_check']['coefficient'], 0)
        cyclic = normalization.cyclic_receiver([1, 0, 1])
        self.assertEqual(cyclic['chosen_section'], [0, 0, 1])
        self.assertEqual(shift_add(cyclic['chosen_section']), [1, 0, 1])

    def test_marked_toric_covectors_pair_with_recovered_rays(self):
        for parameter in range(-8, 9):
            rays = ((1, 0), (0, 1), (-1, parameter), (0, -1))
            expected = []
            for i in range(4):
                v, w = rays[i], rays[(i + 1) % 4]
                det = v[0] * w[1] - v[1] * w[0]
                covectors = ((w[1] // det, -w[0] // det),
                             (-v[1] // det, v[0] // det))
                for j, covector in enumerate(covectors):
                    self.assertEqual([sum(a * b for a, b in zip(covector, ray))
                                      for ray in (v, w)], [int(j == k) for k in range(2)])
                expected.append(tuple(sorted(covectors)))
            self.assertEqual(cross_client.fan_packet(parameter), tuple(sorted(expected)))
            self.assertEqual(cross_client.recover_fan(tuple(sorted(expected))),
                             tuple(sorted(tuple(sorted((rays[i], rays[(i + 1) % 4])))
                                          for i in range(4))))

    def test_quaternion_identity_by_vector_product_and_elimination(self):
        for sample in range(24):
            vectors = [tuple(F((sample * 3 + j * 5 + k * 2) % 11 - 5, k + 1)
                             for k in range(4)) for j in range(4)]
            u1, u2, w1, w2 = vectors
            columns = [independent_quaternion(u, w) for u, w in
                       ((u1, w1), (u1, w2), (u2, w1), (u2, w2))]
            actual = elimination_determinant(columns)
            self.assertEqual(str(actual), metric.quaternion_identity(vectors)['determinant'])
            self.assertLessEqual(actual, 0)

    def test_global_mixed_bound_constant_and_local_Leibniz_control(self):
        # sqrt(2)<3/2 and pi<22/7 give a rational upper bound strictly below8.
        trig_constant_upper = 1 + F(5, 4) * F(3, 2) + F(3, 2) * F(22, 7)
        self.assertLess(trig_constant_upper, 8)
        K_lower = F(1, 8) / 8
        scalar_lower = F(1, 2) * F(3, 4)
        self.assertEqual(-(K_lower * scalar_lower) ** 2, -F(9, 262144))
        # On phi=y1, F_R=dy2 at y1=0, the scalar factor is1 and its derivative
        # gives a nonzero dy1 wedge dy2 coefficient even though dF_R=0 locally.
        epsilon = F(1, 8)
        self.assertEqual(-2 * epsilon, -F(1, 4))
        r = metric.receive_packet(metric.fixture())['analysis']['result']
        self.assertIn('dphi-wedge-F_R', r['actual_B'])
        self.assertFalse(r['operator_domain_equality_claimed'])
        self.assertFalse(r['heat_or_Schur_asymptotics_computed'])

    def test_conic_and_degree2_transfer_have_different_unramified_guards(self):
        conic = geometry.conic_constructor(2)
        self.assertEqual(conic['E_line_degrees'], [0, 2])
        self.assertEqual(conic['normal_bundle'], 'O_P1(4)')
        self.assertTrue(conic['unramified_everywhere'])
        with self.assertRaises(ValueError):
            geometry.conic_constructor(2, map_kind='frobenius-veronese')
        transfer = geometry.degree_two_constructor(2, ['1', '2', '3', '4'])
        self.assertFalse(transfer['separable'])
        self.assertFalse(transfer['unramified'])
        self.assertEqual(transfer['push_pull'], ['2', '4', '6', '8'])
        self.assertEqual(transfer['graph_push_pull'], ['2', '0', '2', '2', '0', '2'])

    def test_full_capture_reconstruction_and_selected_dependency_deletion(self):
        manifest, rows = capture.read_capture(capture.MANIFEST,
            capture.file_sha(capture.ROOT / capture.MANIFEST))
        self.assertEqual(sum(chunk['raw_bytes'] for chunk in manifest['chunks']),
                         sum(len(capture.canonical(row)) + 1 for row in rows))
        self.assertEqual(len(rows), manifest['row_count'])
        self.assertTrue(all(chunk['raw_bytes'] <= capture.RAW_CHUNK_LIMIT
                            for chunk in manifest['chunks']))
        # Delete an internal noninitial address rather than merely the first row.
        candidate = next(i for i, row in enumerate(rows)
                         if row['points'][0] > 0 and row['degree'] > 0)
        with self.assertRaises(ValueError):
            capture.verify_rows(manifest, rows[:candidate] + rows[candidate + 1:])


if __name__ == '__main__':
    unittest.main()
