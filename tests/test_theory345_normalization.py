import unittest
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction
from itertools import combinations_with_replacement, product

import theory345_normalization as m


def ring_code(a):
    return a[0] + 2 * a[1]


def ring_multiply(a, b):
    return (a & b & 1) | (2 * (((a & 1) * (b >> 1) + (a >> 1) * (b & 1)) % 2))


def actual_maps():
    return [(s, t, tuple(v)) for s, t in product((1, 2), repeat=2)
            for v in combinations_with_replacement(range(1, t + 1), s)]


def direct_composition(a, b):
    if b[1] != a[0]:
        raise ValueError("endpoints")
    return b[0], a[1], tuple(a[2][i - 1] for i in b[2])


def category_algebra_product(a, b):
    basis = ((2, 2, (1, 2)), (2, 2, (1, 1)), (2, 2, (2, 2)))
    out = [0, 0, 0]
    for i, j in product(range(3), repeat=2):
        out[basis.index(direct_composition(basis[i], basis[j]))] ^= ring_multiply(a[i], b[j])
    return out


def direct_shift_add(v, characteristic=0):
    out = [0] * len(v)
    for j, c in enumerate(v):
        out[j] += c
        out[(j + 1) % len(v)] += c
    return [c % 2 for c in out] if characteristic else out


def rational_rank_det(A):
    A = [[Fraction(v) for v in row] for row in A]
    rank, determinant = 0, Fraction(1)
    for j in range(len(A[0])):
        pivot = next((i for i in range(rank, len(A)) if A[i][j]), None)
        if pivot is None:
            determinant = 0
            continue
        if pivot != rank:
            A[pivot], A[rank] = A[rank], A[pivot]
            determinant = -determinant
        entry = A[rank][j]
        determinant *= entry
        A[rank] = [v / entry for v in A[rank]]
        for i in range(rank + 1, len(A)):
            entry = A[i][j]
            A[i] = [a - entry * b for a, b in zip(A[i], A[rank])]
        rank += 1
        if rank == len(A):
            break
    return rank, determinant


def f2_rank(A):
    A = [[v % 2 for v in row] for row in A]
    rank = 0
    for j in range(len(A[0])):
        pivot = next((i for i in range(rank, len(A)) if A[i][j]), None)
        if pivot is None:
            continue
        A[pivot], A[rank] = A[rank], A[pivot]
        for i in range(len(A)):
            if i != rank and A[i][j]:
                A[i] = [a ^ b for a, b in zip(A[i], A[rank])]
        rank += 1
    return rank


class Normalization(unittest.TestCase):
    def result(self, mode):
        return m.receive_packet(m.fixture(mode))["analysis"]["result"]["construction"]

    def test_actual_category_and_reedy_factorizations(self):
        r = self.result("reedy-dual-number")
        expected = actual_maps()
        arrows = {a["id"]: (a["source"], a["target"], tuple(a["values"])) for a in r["category"]}
        self.assertCountEqual(arrows.values(), expected)
        expected_count = 0
        for a, b, c in product(expected, repeat=3):
            if c[1] == b[0] and b[1] == a[0]:
                self.assertEqual(direct_composition(a, direct_composition(b, c)),
                                 direct_composition(direct_composition(a, b), c))
                expected_count += 1
        self.assertEqual(r["associative_composable_triples"], expected_count)
        for left, right, target in r["composition_table"]:
            self.assertEqual(direct_composition(arrows[left], arrows[right]), arrows[target])
        for c, i, s in r["singular_factorizations"]:
            self.assertEqual(direct_composition(arrows[i], arrows[s]), arrows[c])
        self.assertEqual(m.compose("c1", "c2"), "c1")
        self.assertEqual(m.compose("c2", "c1"), "c2")

    def test_all_four_choices_and_noncentral_idempotents(self):
        r = self.result("reedy-dual-number")
        independent = []
        for a, b in product(range(4), repeat=2):
            if 1 ^ a ^ b == 0:
                independent.append([1, a, b])
        choices = [[ring_code(x) for x in c["Phi"]] for c in r["choice_fibre"]]
        self.assertCountEqual(choices, independent)
        self.assertEqual(len(choices), 4)
        for phi in choices:
            self.assertEqual(category_algebra_product(phi, phi), phi)
            self.assertEqual(category_algebra_product([0, 1, 0], phi), [0, 0, 0])
            self.assertEqual(category_algebra_product([0, 0, 1], phi), [0, 0, 0])
            self.assertTrue(any(category_algebra_product(phi, c) != [0, 0, 0]
                                for c in ([0, 1, 0], [0, 0, 1])))

    def test_representable_split_on_every_dual_number_vector(self):
        for a in product(range(2), repeat=2):
            p = m.fixture(); p["a"] = list(a)
            r = m.receive_packet(p)["analysis"]["result"]["construction"]
            phi = [ring_code(c) for c in r["selected"]["Phi"]]
            projection = [[ring_code(c) for c in row] for row in r["representable_at_2"]["R_Phi"]]
            complement = [[ring_code(c) for c in row] for row in r["representable_at_2"]["ideal_projection"]]
            for v in product(range(4), repeat=3):
                image = [0] * 3
                ideal = [0] * 3
                for i, j in product(range(3), repeat=2):
                    image[i] ^= ring_multiply(projection[i][j], v[j])
                    ideal[i] ^= ring_multiply(complement[i][j], v[j])
                self.assertEqual(image, category_algebra_product(v, phi))
                self.assertEqual([image[i] ^ ideal[i] for i in range(3)], list(v))
                self.assertEqual(ideal[0], 0)
                self.assertEqual(image[0], v[0])
                self.assertEqual(category_algebra_product(image, phi), image)
                self.assertEqual(category_algebra_product(ideal, phi), [0, 0, 0])

    def test_naturality_on_actual_representable_bases(self):
        # Postcomposition maps are independently formed from actual tuples.
        maps = actual_maps()
        bases = {v: [a for a in maps if a[0] == 2 and a[1] == v] for v in (1, 2)}
        end_basis = [(2, 2, v) for v in ((1, 2), (1, 1), (2, 2))]
        for a in range(4):
            phi = [1, a, 1 ^ a]
            def normalize_arrow(f):
                out = defaultdict(int)
                for c, e in zip(phi, end_basis):
                    out[direct_composition(f, e)] ^= c
                return {k: v for k, v in out.items() if v}
            for g in maps:
                for f in bases[g[0]]:
                    lhs = normalize_arrow(direct_composition(g, f))
                    out = defaultdict(int)
                    for h, c in normalize_arrow(f).items():
                        out[direct_composition(g, h)] ^= c
                    self.assertEqual(lhs, {k: v for k, v in out.items() if v})

    def test_parallel_individual_choices_but_no_joint_choice(self):
        r = self.result("reedy-dual-number")["parallel_section_control"]
        actual = []
        for h in (0, 2):
            # T_h*(1,k)^T=(1,h)^T, whereas S_k*1=(1,k)^T.
            actual.append([k for k in range(4) if [1, h] == [1, k]])
        self.assertEqual([[ring_code(x) for x in fibre] for fibre in r["individual_choice_fibres"]], actual)
        self.assertEqual(r["simultaneous_choice_fibre"], [])
        self.assertFalse(r["arbitrary_parallel_diagram_normalization_inferred"])

    def test_actual_off_diagonal_survives_all_normalization_choices(self):
        for a in range(4):
            p = m.fixture(); p["a"] = [a & 1, a >> 1]
            r = m.receive_packet(p)["analysis"]["result"]["construction"]["normalized_off_diagonal"]
            self.assertFalse(r["core_groupoid_Hom_orthogonality"])
            matrix = [[ring_code(c) for c in row] for row in r["Phi_on_target"]]
            image = set()
            for v in product(range(4), repeat=2):
                out = [ring_multiply(row[0], v[0]) ^ ring_multiply(row[1], v[1]) for row in matrix]
                image.add(tuple(out))
                again = [ring_multiply(row[0], out[0]) ^ ring_multiply(row[1], out[1]) for row in matrix]
                self.assertEqual(again, out)
            self.assertEqual(image, {(c, c) for c in range(4)})
            # Native postcomposition by s sends i1-i2 to zero, including nilpotent coefficients.
            self.assertTrue(all(c ^ c == 0 for c in range(4)))

    def test_all_n_rank_det_primitive_image_and_wraparound(self):
        for N in range(1, 17):
            A = [[int(i == j) + int(i == (j + 1) % N) for j in range(N)] for i in range(N)]
            self.assertEqual(m.cyclic_operator(N), A)
            rank, det = rational_rank_det(A)
            self.assertEqual(rank, N if N % 2 else N - 1)
            self.assertEqual(abs(det), 2 if N % 2 else 0)
            self.assertEqual(f2_rank(A), N - 1)
            if N % 2 == 0:
                minor = [row[1:] for row in A[1:]]
                self.assertEqual(abs(rational_rank_det(minor)[1]), 1)
            for char in (0, 2):
                S, scalar = m.signed_stencil(N, char)
                for j in range(N):
                    self.assertEqual(direct_shift_add([S[i][j] for i in range(N)], char),
                                     [scalar if i == j else 0 for i in range(N)])
        self.assertEqual(m.cyclic_operator(1), [[2]])
        self.assertEqual(m.cyclic_operator(1, 2), [[0]])

    def test_integer_image_conditions_and_sections_small_exhaustive(self):
        for N in range(1, 7):
            for target in product((-1, 0, 1), repeat=N):
                r = m.cyclic_receiver(list(target))
                expected = sum(target) % 2 == 0 if N % 2 else sum((-1) ** j * target[j] for j in range(N)) == 0
                self.assertEqual(r["chosen_section"] is not None, expected)
                if expected:
                    self.assertEqual(direct_shift_add(r["chosen_section"]), list(target))
                    for kernel in r["kernel_basis"]:
                        for t in (-3, -1, 0, 2):
                            self.assertEqual(direct_shift_add([n + t * k for n, k in zip(r["chosen_section"], kernel)]), list(target))
        self.assertIsNone(m.cyclic_receiver([1, 0, 0])["chosen_section"])
        self.assertEqual(m.cyclic_receiver([1, 0, 0])["initial_coordinate_denominator"], 2)
        self.assertIsNone(m.cyclic_receiver([1, 0, 0, 0])["chosen_section"])

    def test_nonnegative_cyclic_choice_fibres_independently_enumerated(self):
        for N in range(1, 6):
            fibres = defaultdict(list)
            for source in product(range(4), repeat=N):
                target = tuple(direct_shift_add(source))
                if all(c <= 3 for c in target):
                    fibres[target].append(source)
            for target, sources in fibres.items():
                r = m.cyclic_receiver(list(target))
                self.assertTrue(r["nonnegative_factorization"])
                if N % 2:
                    self.assertEqual(sources, [tuple(r["chosen_section"])])
                else:
                    low, high = r["nonnegative_parameter_interval"]
                    got = [tuple(n + t * k for n, k in zip(r["chosen_section"], r["kernel_basis"][0])) for t in range(low, high + 1)]
                    self.assertCountEqual(got, sources)
                    self.assertEqual(r["nonnegative_solution_count"], len(sources))
        self.assertEqual(m.cyclic_receiver([1, 1, 1, 1])["nonnegative_solution_count"], 2)

    def test_char_two_all_small_fibres_by_direct_enumeration(self):
        for N in range(1, 9):
            fibres = defaultdict(list)
            for source in product((0, 1), repeat=N):
                fibres[tuple(direct_shift_add(source, 2))].append(source)
            for target in product((0, 1), repeat=N):
                r = m.cyclic_receiver(list(target), 2)
                self.assertEqual(r["solution_count"], len(fibres[target]))
                self.assertCountEqual(map(tuple, r["choice_fibre"]), fibres[target])
                self.assertEqual(r["kernel_basis"], [[1] * N])

    def test_free_producers_multiplicities_orbits_and_boundary(self):
        for length in range(1, 6):
            for source in product(range(3), repeat=length):
                target = [source[0]] + [source[j] + source[j - 1] for j in range(1, length)] + [source[-1]]
                rows = [dict(id="r" + str(i), start=i, end=i + 1, multiplicity=c) for i, c in enumerate(target)]
                r = m.free_segments(rows)
                self.assertTrue(r["speh_type_numerical_criterion"])
                got = {v["start"]: v["multiplicity"] for v in r["nonnegative_producer"]}
                self.assertEqual(got, {i: c for i, c in enumerate(source) if c})
        r = self.result("free-segments")
        self.assertEqual([p["cardinality"] for p in r["orbit_profiles"]], [1, 2])
        self.assertEqual([v["multiplicity"] for v in r["nonnegative_producer"]], [1, 2])
        rows = [dict(id="d0", start=0, end=0, multiplicity=1),
                dict(id="d1", start=0, end=0, multiplicity=1),
                dict(id="d2", start=1, end=1, multiplicity=2)]
        r = m.free_segments(rows)
        self.assertEqual(len(r["input_occurrences"]), 3)
        self.assertEqual(r["nonnegative_producer"], [dict(start=0, end=0, multiplicity=2)])

    def test_free_negative_controls_and_folding_loss(self):
        singleton = [dict(id="only", start=0, end=0, multiplicity=1)]
        r = m.free_segments(singleton)
        p = r["orbit_profiles"][0]
        self.assertEqual(p["below_support_check"]["coefficient"], -1)
        self.assertFalse(p["finite_integer_solution"])
        self.assertFalse(r["speh_type_numerical_criterion"])
        # Finite support has an integer solution, but its interior coefficient is negative.
        r = m.free_segments([dict(id="a", start=0, end=0, multiplicity=1),
                             dict(id="b", start=3, end=3, multiplicity=1)])
        p = r["orbit_profiles"][0]
        self.assertTrue(p["finite_integer_solution"])
        self.assertFalse(p["nonnegative_factorization"])
        self.assertEqual(p["first_negative_start"], 2)
        # A finite cyclic quotient has a solution, unlike the singleton free shift.
        self.assertTrue(m.cyclic_receiver([2, 0, 0])["chosen_section"] is not None)
        self.assertFalse(m.free_segments([dict(id="two", start=0, end=0, multiplicity=2)])["speh_type_numerical_criterion"])
        cyclic = m.cyclic_receiver([1, 0, 1])
        self.assertEqual(cyclic["chosen_section"], [0, 0, 1])
        self.assertTrue(cyclic["nonnegative_factorization"])
        free = m.free_segments([dict(id="zero", start=0, end=0, multiplicity=1),
                                dict(id="two", start=2, end=2, multiplicity=1)])
        self.assertFalse(free["speh_type_numerical_criterion"])

    def test_q2_nonunit_is_not_a_finite_geometry_theorem(self):
        r = self.result("source-q2-guard")
        self.assertEqual(r["q_as_coefficient"], [0, 0])
        self.assertEqual(r["inverse_fibre"], [])
        self.assertFalse(r["finite_geometry_normalization_theorem_applicable"])
        self.assertFalse(r["simplex_normalization_uses_division"])
        self.assertTrue(r["no_rank_test_over_nonfield"])

    def test_maximum_cyclic_port_and_output_envelope(self):
        for mode in ("cyclic-integer", "cyclic-characteristic-two"):
            p = m.fixture(mode); p["multiplicities"] = [0] * 128
            r = m.receive_packet(p)
            m.envelope(r)
            counts = r["analysis"]["result"]["construction"]["construction_counts"]
            self.assertEqual(counts["input_coefficients"], 128)
            self.assertEqual(counts["operator_coordinates"], 16384)
            self.assertEqual(counts["entered_identity_and_shift_occurrences"], 256)
            self.assertEqual(r["io_counts"]["output_utf8_bytes"], m.utf8_bytes(r))

    def test_guards_and_detachment(self):
        for mode in m.MODES:
            p = m.fixture(mode); before = deepcopy(p)
            result = m.receive_packet(p)
            self.assertEqual(result["io_counts"]["output_utf8_bytes"], m.utf8_bytes(result))
            self.assertEqual(result["io_counts"]["output_literal_counts"], m.literal_counts(result))
            self.assertEqual(result["io_counts"]["input_literal_counts"], m.literal_counts(p))
            result["analysis"]["input"]["automatic_promotions"] = 1
            result["analysis"]["result"]["source_pins"]["2609.38992v1"]["tex_sha256"] = "changed"
            self.assertEqual(p, before)
            self.assertNotEqual(m.receive_packet(p)["analysis"]["result"]["source_pins"]["2609.38992v1"]["tex_sha256"], "changed")
            for key, value in (("coefficient", "Q"), ("automatic_promotions", False),
                               ("realization", "arbitrary graph"), ("baseline", "other")):
                q = deepcopy(p); q[key] = value
                with self.assertRaises(ValueError): m.receive_packet(q)
        p = m.fixture(); p["a"] = [True, 0]
        with self.assertRaises(ValueError): m.receive_packet(p)
        p = m.fixture("cyclic-integer"); p["multiplicities"] = [False]
        with self.assertRaises(ValueError): m.receive_packet(p)
        p["multiplicities"] = [0] * 129
        with self.assertRaises(ValueError): m.receive_packet(p)
        p = m.fixture("free-segments"); p["segments"][0]["multiplicity"] = True
        with self.assertRaises(ValueError): m.receive_packet(p)
        p = m.fixture("free-segments"); p["segments"][1]["id"] = p["segments"][0]["id"]
        with self.assertRaises(ValueError): m.receive_packet(p)
        p = m.fixture(); p["budget"]["segment_occurrences"] = 64.0
        with self.assertRaises(ValueError): m.receive_packet(p)


if __name__ == "__main__":
    unittest.main()
