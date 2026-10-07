"""Independent signed incidence and primitive-lattice hostile reconstruction."""
from copy import deepcopy
from fractions import Fraction
from itertools import combinations, product
import unittest

import theory348_integral as n


POINTS = tuple(product(range(3), repeat=4))
POINT_INDEX = {p: i for i, p in enumerate(POINTS)}
AXES = tuple(tuple(combinations(range(4), degree)) for degree in range(5))


def independent_boundary(degree, chain):
    result = {}
    for index, value in chain.items():
        origin, slot = divmod(index, len(AXES[degree]))
        point, axes = POINTS[origin], AXES[degree][slot]
        for k, axis in enumerate(axes):
            face = tuple(a for a in axes if a != axis)
            upper = tuple((p + int(j == axis)) % 3 for j, p in enumerate(point))
            for endpoint, orientation in ((upper, (-1) ** k), (point, -(-1) ** k)):
                address = len(AXES[degree - 1]) * POINT_INDEX[endpoint] + AXES[degree - 1].index(face)
                result[address] = result.get(address, 0) + orientation * value
    return {a: value for a, value in result.items() if value}


def modular_rank(columns, prime):
    """Sparse elimination independent of the constructor's integral splitting."""
    pivots = {}
    for column in columns:
        vector = {a: v % prime for a, v in column.items() if v % prime}
        while vector:
            address = min(vector)
            if address not in pivots:
                inverse = pow(vector[address], -1, prime)
                pivots[address] = {a: v * inverse % prime for a, v in vector.items()}
                break
            factor = vector[address]
            for a, value in pivots[address].items():
                vector[a] = (vector.get(a, 0) - factor * value) % prime
                if not vector[a]:
                    del vector[a]
    return len(pivots)


class IntegralTopReceiver(unittest.TestCase):
    def test_independent_signed_incidence_and_rank_controls(self):
        ranks = []
        for degree in range(1, 5):
            columns = []
            for address in range(n.CELL_COUNTS[degree]):
                actual = n.boundary(degree, {address: 1}, n.COMPLETED)
                independent = independent_boundary(degree, {address: 1})
                self.assertEqual(actual, independent)
                self.assertEqual(len(actual), 2 * degree)
                if degree > 1:
                    self.assertFalse(independent_boundary(degree - 1, actual))
                columns.append(independent)
            ranks.append(modular_rank(columns, 3))
        self.assertEqual(ranks, [80, 240, 240, 80])
        self.assertEqual(modular_rank([independent_boundary(4, {a: 1}) for a in range(81)], 2), 80)

    def test_actual_integral_basis_dual_and_splitting(self):
        self.assertEqual(n.split_checks(n.RETAINED)["split_columns_checked"], 1215)
        self.assertEqual(n.split_checks(n.COMPLETED)["split_columns_checked"], 1296)
        basis, dual = n.top_basis(), n.top_dual()
        self.assertEqual(len(basis), 84)
        for label, cycle in basis.items():
            self.assertFalse(independent_boundary(3, cycle))
            self.assertEqual(n.top_coordinates(cycle), {label: 1})
            for other, cochain in dual.items():
                self.assertEqual(n.evaluate(cochain, cycle), int(label == other))
            self.assertTrue(all(type(value) is int for value in dual[label].values()))
        # Rational rank alone would miss the nonprimitive doubled-lattice substitution.
        self.assertEqual(n.evaluate(dual[("boundary", 0)], {a: 2 * v for a, v in basis[("boundary", 0)].items()}), 2)
        with self.assertRaises(ValueError):
            n.top_coordinates({0: 1})

    def test_root_transport_and_restricted_norm_optimum(self):
        table = n.root_norm_table()
        self.assertEqual([r["root"] for r in table if r["boundary_dual_max_l1"] == 7], [79])
        self.assertEqual([r["root"] for r in table if r["full_coordinate_projection_l1"] == 28], [79])
        self.assertEqual(table[0]["boundary_dual_max_l1"], 14)
        self.assertEqual(table[0]["full_coordinate_projection_l1"], 80)
        for label in n.top_labels(0):
            image = n.change_top_root({label: 1}, 0, 79)
            self.assertEqual(n.inclusion(3, image, root=79), n.top_basis(0)[label])
            self.assertEqual(n.change_top_root(image, 79, 0), {label: 1})
        witness = n.change_top_root({("boundary", 79): 1}, 0, 79)
        self.assertEqual(sum(map(abs, witness.values())), 80)

    def test_completion_and_orientation_hostiles(self):
        fundamental = {a: 1 for a in range(81)}
        self.assertFalse(independent_boundary(4, fundamental))
        self.assertEqual(n.fold(4, fundamental, n.COMPLETED), {(0, 1, 2, 3): 81})
        self.assertEqual(n.projection(4, fundamental, n.COMPLETED), {(0, 1, 2, 3): 1})
        removed = independent_boundary(4, {a: 1 for a in range(1, 81)})
        reversed_orientation = independent_boundary(4, {a: (-1 if a == 0 else 1) for a in range(81)})
        b0 = independent_boundary(4, {0: 1})
        self.assertEqual(removed, {a: -v for a, v in b0.items()})
        self.assertEqual(reversed_orientation, {a: -2 * v for a, v in b0.items()})
        for operation in (n.boundary, n.native_cell, n.projection, n.contraction):
            with self.assertRaises(ValueError):
                operation(4, {0: 1} if operation != n.native_cell else 0, n.RETAINED)
        self.assertEqual(n.contraction(3, b0, n.RETAINED), {})
        self.assertTrue(n.contraction(3, b0, n.COMPLETED))

    def test_complete_top_filler_fibre_and_optimal_norms(self):
        for axes in AXES[3]:
            transfer = n.transfer(3, {axes: 1}, n.COMPLETED)
            correction = n.add((transfer, 1), (n.coordinate_inclusion(3, {axes: 3}), -1))
            fibre = n.top_filler_fibre(correction)
            self.assertTrue(n.top_coordinates(correction))
            self.assertEqual(sum(map(abs, fibre["default_filler"].values())), 81)
            self.assertEqual(fibre["minimum_integral_l1"], 54)
            self.assertEqual(fibre["minimum_integral_linf"], 1)
            for key in ("default_filler", "root_normalized_filler", "l1_minimizing_filler", "linf_minimizing_filler"):
                self.assertEqual(independent_boundary(4, fibre[key]), correction)
            for integer in range(-4, 5):
                filler = n.add((fibre["default_filler"], 1), (fibre["fundamental_four_cycle"], integer))
                self.assertEqual(independent_boundary(4, filler), correction)
                self.assertGreaterEqual(sum(map(abs, filler.values())), 54)
                self.assertGreaterEqual(n.inf_norm(filler), 1)
            other = n.top_filler_fibre(correction, root=0)
            self.assertEqual(fibre["l1_minimizing_filler"], other["l1_minimizing_filler"])
        with self.assertRaises(ValueError):
            n.top_filler_fibre(n.coordinate_inclusion(3, {(0, 1, 2): 1}))

    def test_every_fold_transfer_and_top_correction(self):
        for degree in range(5):
            for axes in AXES[degree]:
                transfer = n.transfer(degree, {axes: 1}, n.COMPLETED)
                self.assertEqual(n.fold(degree, transfer, n.COMPLETED), {axes: 81})
                self.assertEqual(n.coordinate_projection(degree, transfer), {axes: 3 ** (4 - degree)})
                self.assertEqual(n.fold(degree, n.coordinate_inclusion(degree, {axes: 1}), n.COMPLETED), {axes: 3 ** degree})
                if degree:
                    self.assertFalse(independent_boundary(degree, transfer))

    def test_completed_correction_and_retained_wrong_receiver(self):
        f, witness = n.correction_fixture()
        result = n.coefficient_correction(3, f, witness)
        self.assertTrue(result["coboundary"])
        self.assertEqual(result["lifting_volume"], Fraction(1, 54))
        self.assertEqual(result["bound"], Fraction(163, 54))
        self.assertEqual(result["error"], Fraction(1522, 1053))
        self.assertEqual(n.delta(3, result["corrected_integral_cochain"], n.COMPLETED), n.delta(3, f, n.COMPLETED))
        self.assertTrue(all(type(v) is int for v in result["corrected_integral_cochain"].values()))
        # Half period on an actual primitive retained cycle cannot be discarded.
        b0 = independent_boundary(4, {0: 1})
        half_period = {a: Fraction(v, 16) for a, v in b0.items()}
        self.assertEqual(n.evaluate(half_period, b0), Fraction(1, 2))
        self.assertTrue(n.delta(3, half_period, n.COMPLETED))
        with self.assertRaises(ValueError):
            n.coefficient_correction(3, half_period, {}, n.COMPLETED)
        retained = n.coefficient_correction(3, {0: Fraction(1, 2)}, {}, n.RETAINED)
        self.assertEqual(retained["error"], Fraction(1, 2))

    def test_strict_native_packet_and_sparse_guards(self):
        for mode in n.MODES:
            packet = n.fixture(mode)
            self.assertTrue(n.receive_packet(packet)["accepted"])
            for field, wrong in (("root", True), ("coefficient", "R"),
                                 ("automatic_promotions", False), ("orientation", "unsigned"),
                                 ("periods", [1, 1, 1, 1]), ("receiver", "ambient")):
                changed = deepcopy(packet); changed[field] = wrong
                with self.assertRaises(ValueError):
                    n.receive_packet(changed)
        for bad in ({True: 1}, {0: True}, {0: 0.5}, {0: 0}, {0: 2 ** 256}):
            with self.assertRaises(ValueError):
                n.boundary(3, bad)
        with self.assertRaises(ValueError):
            n.inclusion(3, {("boundary", True): 1})
        changed = n.fixture(n.MODES[2]); changed["integral_witness"] = []
        with self.assertRaises(ValueError):
            n.receive_packet(changed)


if __name__ == "__main__":
    unittest.main()
