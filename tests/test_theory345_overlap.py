"""Independent integral incidence, primitive Smith, native cup and fold checks."""
from copy import deepcopy
from itertools import combinations, permutations, product
import json
import unittest

import theory345_overlap as n


def combine(*terms):
    result = {}
    for chain, multiplier in terms:
        for key, coefficient in chain.items():
            result[key] = result.get(key, 0)+multiplier*coefficient
    return {key: value for key, value in result.items() if value}


POINTS = tuple(product(range(3), repeat=4))
POINT_INDEX = {p: i for i, p in enumerate(POINTS)}
AXES = tuple(tuple(combinations(range(4), d)) for d in range(5))


def address(point, axes):
    return len(AXES[len(axes)])*POINT_INDEX[point]+AXES[len(axes)].index(axes)


def independent_faces(degree, index):
    origin, axes_index = divmod(index, len(AXES[degree]))
    point, axes = POINTS[origin], AXES[degree][axes_index]
    result = []
    for k, axis in enumerate(axes):
        shifted = tuple((p+int(i == axis)) % 3 for i, p in enumerate(point))
        face = tuple(a for a in axes if a != axis)
        result.append(({address(shifted, face): (-1)**k}, 1))
        result.append(({address(point, face): -(-1)**k}, 1))
    return combine(*result)


def independent_boundary(degree, chain):
    return combine(*[(independent_faces(degree, index), coefficient) for index, coefficient in chain.items()])


def parity(word):
    return (-1)**sum(a > b for k, a in enumerate(word) for b in word[k+1:])


def native_vertex(point):
    return sum((coordinate % 3)*3**axis for axis, coordinate in enumerate(point))


def independent_native(degree, index):
    origin, axes_index = divmod(index, len(AXES[degree]))
    point, axes = POINTS[origin], AXES[degree][axes_index]
    terms = []
    for word in permutations(axes):
        current = list(point); entered = [native_vertex(current)]
        for axis in word:
            current[axis] += 1; entered.append(native_vertex(current))
        terms.append(({tuple(sorted(entered)): parity(word)*parity(entered)}, 1))
    return combine(*terms)


class IntegralThreeCells(unittest.TestCase):
    def test_actual_cells_and_all_signed_boundary_subdivision_columns(self):
        for degree, count in enumerate(n.CELL_COUNTS):
            for index in range(count):
                point, axes = n.decode_cell(degree, index)
                self.assertEqual(n.cell_address(point, axes), index)
                self.assertEqual(n.boundary(degree, {index: 1}), independent_faces(degree, index))
                self.assertEqual(n.native_cell(degree, index), independent_native(degree, index))
                if degree:
                    self.assertFalse(independent_boundary(degree-1, independent_faces(degree, index)))
        self.assertEqual(len(set(cell for i in range(324) for cell in independent_native(3, i))), 1944)
        self.assertEqual([len(independent_faces(3, i)) for i in range(324)], [6]*324)

    def test_independent_integer_Smith_and_unfilled_H3(self):
        from sage.all import GF, ZZ, matrix
        counts = [81, 324, 486, 324, 81]
        boundaries = []
        for degree in range(1, 5):
            d = matrix(ZZ, counts[degree-1], counts[degree])
            for index in range(counts[degree]):
                for row, coefficient in independent_faces(degree, index).items():
                    d[row, index] = coefficient
            boundaries.append(d)
        for first, second in zip(boundaries, boundaries[1:]):
            self.assertTrue((first*second).is_zero())
        ranks = [80, 240, 240, 80]
        for d, expected in zip(boundaries, ranks):
            invariants = list(d.elementary_divisors())
            self.assertEqual([value for value in invariants if value], [1]*expected)
            self.assertEqual(d.change_ring(GF(3)).rank(), expected)
        self.assertEqual(486-ranks[1]-ranks[2], 6)
        self.assertEqual(324-ranks[2], 84) # no attached four-cells
        self.assertEqual(324-ranks[2]-ranks[3], 4) # the separately named full4-torus
        self.assertEqual(81-ranks[3], 1)
        self.assertEqual(81-324+486-324, 1-4+6-84)

    def test_primitive_integral_classes_and_every_zero_class_cycle_filler(self):
        for degree in range(3):
            for axes in AXES[degree]:
                cycle = n.inclusion(degree, {axes: 1})
                self.assertFalse(n.boundary(degree, cycle))
                self.assertEqual(n.homology_class(degree, cycle), {axes: 1})
                self.assertFalse(n.cycle_filler(degree, cycle))
            for index in range(n.CELL_COUNTS[degree+1]):
                cycle = independent_faces(degree+1, index)
                filler = n.cycle_filler(degree, cycle)
                self.assertEqual(independent_boundary(degree+1, filler), cycle)
                self.assertFalse(n.homology_class(degree, cycle))
        for index in range(324):
            self.assertFalse(n.projection(2, independent_faces(3, index)))

    def test_a_missing_cube_need_not_change_H2_but_is_not_the_same_cover(self):
        # ∂3∂4=0 replaces one missing cube's boundary by seven others.
        # No ambient4-cell is being added to the receiver.
        relation = independent_faces(4, 0)
        self.assertEqual(len(relation), 8)
        missing, sign_of_missing = next(iter(relation.items()))
        replacement = {i: -c*sign_of_missing for i, c in relation.items() if i != missing}
        self.assertEqual(independent_boundary(3, replacement), independent_faces(3, missing))
        self.assertNotIn(missing, replacement)
        # The changed top chain rank is323; d3 retains its primitive rank240.
        self.assertEqual(323-240, 83)
        # Reversing only the native filler breaks the fixed attached incidence.
        reversed_native = {cell: -c for cell, c in n.native_cell(3, missing).items()}
        self.assertNotEqual(n.previous.simplex_boundary(reversed_native),
                            n.native_chain(2, independent_faces(3, missing)))
        with self.assertRaises(ValueError): n.boundary(4, {0: 1})
        with self.assertRaises(ValueError): n.contraction(3, {0: 1})
        with self.assertRaises(ValueError): n.cell_address((0, 0, 0, 0), (0, 1, 2, 3))


class CupAndFold(unittest.TestCase):
    def test_integral_signed_exterior_classes_and_named_dual_pairings(self):
        for degree in (1, 2):
            for axes in AXES[degree]:
                self.assertFalse(n.coboundary(degree, n.seam_cochain(axes)))
        for i in range(4):
            a = n.seam_cochain((i,))
            self.assertFalse(n.cup(1, a, 1, a))
            for j in range(4):
                if i == j: continue
                expected = {index: parity((i, j))*c for index, c in n.seam_cochain(tuple(sorted((i, j)))).items()}
                self.assertEqual(n.cup(1, a, 1, n.seam_cochain((j,))), expected)
        for word in permutations(range(4), 3):
            one, two, three = [n.seam_cochain((i,)) for i in word]
            left = n.cup(2, n.cup(1, one, 1, two), 1, three)
            right = n.cup(1, one, 2, n.cup(1, two, 1, three))
            self.assertEqual(left, right)
            self.assertEqual(left, {index: parity(word)*c for index, c in n.seam_cochain(tuple(sorted(word))).items()})
        for i, axes in enumerate(AXES[2]):
            plane = n.inclusion(2, {axes: 1})
            self.assertEqual([n.evaluate(n.seam_cochain(other), plane) for other in AXES[2]],
                             [int(i == j) for j in range(6)])

    def test_full_nonclosed_cup_Leibniz_and_odd_sign(self):
        # Deterministic arbitrary cochains; this is not a cocycle-only check.
        a = {i: (5*i+2) % 7-3 for i in range(324) if (5*i+2) % 7 != 3}
        b = {i: (3*i+1) % 5-2 for i in range(324) if (3*i+1) % 5 != 2}
        da, db = n.coboundary(1, a), n.coboundary(1, b)
        self.assertTrue(da); self.assertTrue(db)
        first, second = n.cup(2, da, 1, b), n.cup(1, a, 2, db)
        actual = n.coboundary(2, n.cup(1, a, 1, b))
        self.assertEqual(actual, combine((first, 1), (second, -1)))
        self.assertNotEqual(actual, combine((first, 1), (second, 1)))

    def test_honest_degree_sensitive_fold_and_local81sheet_transfer(self):
        from sage.all import GF, ZZ, matrix
        for degree in range(4):
            for axes in AXES[degree]:
                plane = n.inclusion(degree, {axes: 1})
                self.assertEqual(n.fold(degree, plane), {axes: 3**degree})
                lifted = n.transfer(degree, {axes: 1})
                self.assertEqual(len(lifted), 81)
                self.assertEqual(n.fold(degree, lifted), {axes: 81})
                self.assertEqual(n.projection(degree, lifted), {axes: 3**(4-degree)})
                self.assertFalse(independent_boundary(degree, lifted))
                if degree == 3:
                    correction = combine((lifted, 1), (plane, -3))
                    self.assertTrue(correction) # C4(source)=0, so this is nonzero native H3.
                    self.assertEqual(len(correction), 81)
                    self.assertFalse(independent_boundary(3, correction))
                    self.assertFalse(n.projection(3, correction))
                    self.assertFalse(n.fold(3, correction))
                    self.assertEqual(independent_boundary(4, n._contraction(3, correction)), correction)
        q2 = matrix(ZZ, [[n.fold(2, n.inclusion(2, {axes: 1})).get(other, 0)
                         for axes in AXES[2]] for other in AXES[2]])
        self.assertEqual(list(q2.elementary_divisors()), [9]*6)
        self.assertEqual(q2.change_ring(GF(3)).rank(), 0)
        self.assertNotEqual(n.fold(2, n.transfer(2, {(0, 1): 1})), {(0, 1): 9})
        for index in range(81):
            cycle = n.ambient_four_cell_boundary(index)
            self.assertFalse(n.boundary(3, cycle))
            self.assertFalse(n.fold(3, cycle))

    def test_ambient_intersection_is_signed_but_not_intrinsic_3skeleton(self):
        from sage.all import ZZ, matrix
        receipt = n.cup_certificate()
        form = receipt['ambient_intersection']['complementary_plane_matrix']
        expected = [[parity(one+two) if set(one+two) == set(range(4)) else 0
                     for two in AXES[2]] for one in AXES[2]]
        self.assertEqual(form, expected)
        self.assertEqual(matrix(ZZ, form).det(), -1)
        self.assertEqual([form[0][5], form[1][4], form[2][3]], [1, -1, 1])
        self.assertFalse(receipt['ambient_intersection']['intrinsic_3skeleton_intersection_form_claimed'])
        self.assertEqual(receipt['ambient_intersection']['four_cells_adjoined_to_source'], 0)
        self.assertEqual(receipt['ambient_intersection']['actual_ambient_four_simplices'], 1944)
        ambient = combine(*[(independent_native(4, i), 1) for i in range(81)])
        self.assertEqual(len(ambient), 1944)
        self.assertFalse(n.previous.simplex_boundary(ambient))
        for index in range(81):
            self.assertEqual(n.ambient_native_four_cell(index), independent_native(4, index))
        self.assertEqual(receipt['signed_native_cup_columns_checked'], 14904)
        with self.assertRaises(ValueError): n.cup(2, n.seam_cochain((0, 1)), 2, n.seam_cochain((2, 3)))


class ReceiverGuards(unittest.TestCase):
    def test_receiver_constructs_new_cells_without_promoting_broad_clients(self):
        packet = n.fixture(); n.envelope(packet)
        self.assertLess(len(json.dumps(packet).encode()), 1000000)
        result = n.receive_packet(packet)['analysis']['result']['construction']
        self.assertEqual([row['rank'] for row in result['integral_homology']], [1, 4, 6, 84])
        self.assertEqual(result['adjoined_three_cells'], 324)
        self.assertEqual(result['adjoined_four_cells'], 0)
        self.assertEqual(result['integral_contraction_columns_checked'], 891)
        self.assertEqual(result['native_chain_map_columns_checked'], 1215)
        self.assertEqual(result['signed_cube_action_squares_checked'], 26244)
        self.assertEqual(result['subdivided_cell_counts'], [81, 1134, 2916, 1944])
        self.assertFalse(result['standing_hard_gate_discharged'])

    def test_missing_reversed_duplicate_coefficient_and_authority_controls(self):
        for field, value in [('coefficient', 'Q'), ('automatic_promotions', False),
                             ('authority', 'promoted-by-agreement'), ('extra', 0)]:
            packet = n.fixture(); packet[field] = value
            with self.subTest(field=field), self.assertRaises(ValueError): n.receive_packet(packet)
        for mutation in ('missing', 'reversed-addresses', 'duplicate', 'reversed-cell', 'boolean', 'fourcell'):
            packet = deepcopy(n.fixture())
            if mutation == 'missing': packet['recipe']['cube_addresses'].pop()
            elif mutation == 'reversed-addresses': packet['recipe']['cube_addresses'].reverse()
            elif mutation == 'duplicate': packet['recipe']['cube_addresses'][1] = 0
            elif mutation == 'reversed-cell': packet['recipe']['cube_orientations'][0] = -1
            elif mutation == 'boolean': packet['recipe']['cube_orientations'][0] = True
            else: packet['recipe']['adjoined_four_cells'] = 81
            with self.subTest(mutation=mutation), self.assertRaises(ValueError): n.receive_packet(packet)
        for chain in ({True: 1}, {0: True}, {0: 0}, {324: 1}):
            with self.assertRaises(ValueError): n.boundary(3, chain)
        with self.assertRaises(ValueError): n.cycle_filler(2, {0: 1})
        with self.assertRaises(ValueError): n.seam_cochain((True,))
        with self.assertRaises(ValueError): n.inclusion(1, {(True,): 1})
        with self.assertRaises(ValueError): n.transfer(1, {(True,): 1})


if __name__ == '__main__': unittest.main()
