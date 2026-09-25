"""Independent equation, enumeration, and hostile-input tests for T259 receivers."""
from copy import deepcopy
from fractions import Fraction
from itertools import product
import shutil
import unittest
from unittest.mock import patch

import theory259_receivers as receivers
from theory259_receivers import construct


def affine(a, b, coefficient="Q", offset=None, source_rank=None):
    return {"source_rank": source_rank if source_rank is not None else (len(a[0]) if a else 0),
            "target_rank": len(a), "matrix": a, "offset": offset if offset is not None else [0]*len(a),
            "rhs": b, "coefficient": coefficient}


def group(n, action):
    return {"group": {"table": [[(g+h) % n for h in range(n)] for g in range(n)], "identity": 0},
            "action": action}


def square(coefficient="Z", p=0):
    return {"coefficient": coefficient, "variance": "cochain",
            "cells": [{"p": p+x, "q": y, "rank": 1} for x, y in product(range(2), repeat=2)],
            "horizontal": [{"source": [p+x, y], "matrix": [[1]] if x == 0 else []}
                           for x, y in product(range(2), repeat=2)],
            "vertical": [{"source": [p+x, y], "matrix": [[1]] if y == 0 else []}
                         for x, y in product(range(2), repeat=2)]}


def mul(a, x):
    return [sum(Fraction(t)*Fraction(z) for t, z in zip(row, x)) for row in a]


def mm(a, b, rows, inner, cols):
    return [[sum(Fraction(a[i][k])*Fraction(b[k][j]) for k in range(inner))
             for j in range(cols)] for i in range(rows)]


class RationalAffineTests(unittest.TestCase):
    def test_family_exact_witnesses_and_obstructions(self):
        for entries in product(range(-1, 2), repeat=4):
            a = [list(entries[:2]), list(entries[2:])]
            for b in ([0, 0], [1, 2]):
                result = construct("rational_affine_fibre", affine(a, b))
                self.assertIn(result["status"], ("constructed", "obstructed"))
                if result["status"] == "constructed":
                    self.assertEqual(mul(a, result["origin"]), b)
                    for k in zip(*result["kernel_basis"]):
                        self.assertEqual(mul(a, k), [0, 0])
                    self.assertEqual(result["image_rank"] + result["kernel_rank"], 2)
                else:
                    f = result["obstruction"]["functional"]
                    self.assertEqual(mul([[a[i][j] for i in range(2)] for j in range(2)], f), [0, 0])
                    self.assertNotEqual(sum(Fraction(x)*y for x, y in zip(f, b)), 0)

    def test_offsets_rational_coefficients_and_parameterization(self):
        a = [["1/2", "3/4", 0], [1, "3/2", 0]]
        result = construct("rational_affine_fibre", affine(a, [3, 8], offset=[1, 4]))
        self.assertEqual(result["status"], "constructed")
        self.assertEqual(result["kernel_rank"], 2)
        for parameters in product(range(-2, 3), repeat=2):
            displacement = mul(result["kernel_basis"], parameters)
            x = [Fraction(v)+k for v, k in zip(result["origin"], displacement)]
            self.assertEqual(mul(a, x), [2, 4])
        bad = construct("rational_affine_fibre", affine(a, [3, 7], offset=[1, 4]))
        self.assertEqual(bad["status"], "obstructed")

    def test_zero_dimensions(self):
        for kind, coefficient in (("rational_affine_fibre", "Q"), ("integral_affine_lift", "Z")):
            empty_target = construct(kind, affine([], [], coefficient, source_rank=3))
            self.assertEqual(empty_target["kernel_rank"], 3)
            self.assertEqual(empty_target["origin"], [0, 0, 0] if coefficient == "Z" else ["0"]*3)
            self.assertEqual(construct(kind, affine([[]], [0], coefficient))["status"], "constructed")
            self.assertEqual(construct(kind, affine([[]], [1], coefficient))["status"], "obstructed")

    def test_strict_input_guards(self):
        base = affine([[1]], [2])
        for key, value in (("matrix", [[True]]), ("rhs", [2.0]), ("offset", [False]),
                           ("source_rank", True), ("coefficient", "R"), ("matrix", [[1, 2]])):
            p = deepcopy(base)
            p[key] = value
            self.assertEqual(construct("rational_affine_fibre", p)["status"], "rejected")
        self.assertEqual(construct("rational_affine_fibre", {**base, "assume_image": True})["status"], "rejected")


class IntegralAffineTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which("sage"), "Sage Smith backend unavailable")
    def test_smith_equations_lattice_kernel_and_both_obstruction_types(self):
        cases = [([[2]], [1]), ([[2]], [4]), ([[2, 4], [4, 8]], [2, 4]),
                 ([[2, 4], [4, 8]], [2, 5]), ([[2, 4], [0, 6]], [4, 12]),
                 ([[0, -6, 9], [4, 8, 0]], [3, 4]), ([[0, 0]], [0]),
                 ([[1, 2, 3], [0, 0, 0]], [1, 1]), ([[6, 10]], [2]),
                 ([[6, 10]], [1]), ([[2], [4], [6]], [4, 8, 12]),
                 ([[2, 3, 5]], [1]), ([[-2]], [2])]
        seen = set()
        for a, b in cases:
            result = construct("integral_affine_lift", affine(a, b, "Z"))
            self.assertIn(result["status"], ("constructed", "obstructed"), result)
            m, n = len(a), len(a[0])
            snf = result["smith"]
            self.assertEqual(mm(mm(snf["left"], a, m, m, n), snf["right"], m, n, n), snf["diagonal_matrix"])
            self.assertEqual(mm(snf["left"], snf["left_inverse"], m, m, m), [[int(i == j) for j in range(m)] for i in range(m)])
            self.assertEqual(mm(snf["right"], snf["right_inverse"], n, n, n), [[int(i == j) for j in range(n)] for i in range(n)])
            for k in zip(*result["kernel_basis"]):
                self.assertEqual(mul(a, k), [0]*m)
            if result["status"] == "constructed":
                self.assertEqual(mul(a, result["origin"]), b)
                for x in product(range(-2, 3), repeat=n):
                    if mul(a, x) == b:
                        delta = [x[i]-result["origin"][i] for i in range(n)]
                        smith_delta = mul(snf["right_inverse"], delta)
                        self.assertEqual(smith_delta[:result["image_rank"]], [0]*result["image_rank"])
                        self.assertEqual(mul(result["kernel_basis"], smith_delta[result["image_rank"]:]), delta)
            else:
                obstruction = result["obstruction"]
                seen.add(obstruction["kind"])
                f = obstruction["functional"]
                value = sum(u*v for u, v in zip(f, b))
                self.assertEqual(value, obstruction["value"])
                functional_image = [sum(f[i]*a[i][j] for i in range(m)) for j in range(n)]
                if obstruction["divisor"]:
                    self.assertTrue(all(x % obstruction["divisor"] == 0 for x in functional_image))
                    self.assertNotEqual(value % obstruction["divisor"], 0)
                else:
                    self.assertEqual(functional_image, [0]*n)
                    self.assertNotEqual(value, 0)
        self.assertEqual(seen, {"zero-row", "divisibility"})

    def test_backend_failure_never_means_obstruction(self):
        with patch.object(receivers, "smith_witness", side_effect=receivers.BackendUnavailable("missing")):
            result = construct("integral_affine_lift", affine([[1]], [0], "Z"))
        self.assertEqual(result["status"], "dependency-unavailable")
        self.assertTrue(result["no_nonexistence_claim"])

    def test_integral_guard(self):
        for scalar in (True, 1.0, "1", "1/2"):
            self.assertEqual(construct("integral_affine_lift", affine([[scalar]], [0], "Z"))["status"], "rejected")


class GraphTests(unittest.TestCase):
    def test_composite_moduli_against_full_enumeration(self):
        graphs = [(0, []), (1, []), (1, [[0, 0]]), (2, [[0, 1], [0, 1]]),
                  (3, [[0, 1], [1, 2], [2, 0]]), (4, [[0, 1], [2, 3]]),
                  (3, [[1, 0], [2, 1], [0, 2], [1, 1]])]
        for n in (1, 2, 4, 6):
            for v, edges in graphs:
                result = construct("graph_modular_homology", {"vertices": v, "edges": edges, "modulus": n})
                self.assertEqual(result["status"], "constructed")
                e = len(edges)
                co = result["cochain"]
                vertices = list(product(range(n), repeat=v))
                image = {tuple(int(x) % n for x in mul(co["differential"], a)) for a in vertices}
                kernel = [a for a in vertices if all(int(x) % n == 0 for x in mul(co["differential"], a))]
                self.assertEqual([len(kernel), n**e // len(image)], result["group_orders"])
                self.assertEqual(result["free_module_ranks"], [len(result["components"]), e-v+len(result["components"])])
                for edge_cochain in product(range(n), repeat=e):
                    projected = mul(co["H1_projection"], edge_cochain)
                    representative = mul(co["H1_inclusion"], projected)
                    difference = tuple(int(edge_cochain[j]-representative[j]) % n for j in range(e))
                    self.assertIn(difference, image)
                # Independent chain witness: fundamental cycles have zero boundary.
                for cycle in zip(*result["chain"]["H1_inclusion"]):
                    self.assertTrue(all(int(x) % n == 0 for x in mul(result["chain"]["boundary"], cycle)))

    def test_n_is_not_a_field_dimension(self):
        result = construct("graph_modular_homology", {"vertices": 1, "edges": [[0, 0]], "modulus": 4})
        self.assertEqual(result["group_orders"], [4, 4])
        self.assertFalse(result["uses_field_rank"])

    def test_guards(self):
        for p in ({"vertices": True, "edges": [], "modulus": 2},
                  {"vertices": 1, "edges": [[0, 1]], "modulus": 2},
                  {"vertices": 1, "edges": [[False, 0]], "modulus": 2},
                  {"vertices": 0, "edges": [], "modulus": 0},
                  {"vertices": 0, "edges": [], "modulus": 2.0}):
            self.assertEqual(construct("graph_modular_homology", p)["status"], "rejected")


class BicomplexTests(unittest.TestCase):
    def test_signed_square_and_negative_degrees(self):
        for p in (-3, 0, 1):
            result = construct("signed_bicomplex_totalization", square(p=p))
            self.assertEqual(result["status"], "constructed")
            self.assertEqual(result["ranks"], [1, 2, 1])
            self.assertEqual(mm(result["differentials"][1], result["differentials"][0], 1, 2, 1), [[0]])
            self.assertEqual(result["degree_min"], p)
            # Untwisted square adds two copies, and does NOT square to zero over Z.
            self.assertEqual(mm([[1, 1]], [[1], [1]], 1, 2, 1), [[2]])

    def test_all_zero_and_gapped(self):
        payload = {"coefficient": "Q", "variance": "cochain",
                   "cells": [{"p": 0, "q": 0, "rank": 0}, {"p": 2, "q": 0, "rank": 1}],
                   "horizontal": [{"source": [0, 0], "matrix": []}, {"source": [2, 0], "matrix": []}],
                   "vertical": [{"source": [0, 0], "matrix": []}, {"source": [2, 0], "matrix": []}]}
        result = construct("signed_bicomplex_totalization", payload)
        self.assertEqual(result["ranks"], [0, 0, 1])
        self.assertEqual(result["differentials"], [[], [[]]])

    def test_wrong_variance_noncommuting_and_shape_guards(self):
        variants = []
        p = square(); p["variance"] = "chain"; variants.append(p)
        p = square(); p["vertical"][2]["matrix"] = [[-1]]; variants.append(p)
        p = square(); p["horizontal"][0]["matrix"] = [[True]]; variants.append(p)
        p = square(); p["horizontal"][0]["matrix"] = [[1, 2]]; variants.append(p)
        p = square(); p["horizontal"].pop(); variants.append(p)
        p = square(); p["cells"][0]["p"] = 0.0; variants.append(p)
        for p in variants:
            self.assertEqual(construct("signed_bicomplex_totalization", p)["status"], "rejected")

    def test_each_differential_square_guard(self):
        for axis in (0, 1):
            cells = [(i, 0) if axis == 0 else (0, i) for i in range(3)]
            p = {"coefficient": "Z", "variance": "cochain",
                 "cells": [{"p": x, "q": y, "rank": 1} for x, y in cells]}
            for label, direction in (("horizontal", 0), ("vertical", 1)):
                p[label] = [{"source": list(cell), "matrix": [[1]] if direction == axis and i < 2 else []}
                            for i, cell in enumerate(cells)]
            self.assertEqual(construct("signed_bicomplex_totalization", p)["status"], "rejected")


class GroupoidTests(unittest.TestCase):
    def test_actual_group_action_orbits_and_isotropy(self):
        result = construct("finite_action_groupoid", group(4, [[(x+g) % 2 for x in range(2)] for g in range(4)]))
        self.assertEqual(result["orbits"], [[0, 1]])
        self.assertEqual(result["isotropy_at_representatives"][0]["elements"], [0, 2])
        self.assertEqual(result["isotropy_at_representatives"][0]["table"], [[0, 1], [1, 0]])
        self.assertEqual([len(h["elements"]) for h in result["hom_sets"]], [2]*4)

    def test_orbit_equality_does_not_imply_functor_equivalence(self):
        p = {"source": group(2, [[0], [0]]), "target": group(1, [[0]]), "object_map": [0], "group_map": [0, 0]}
        result = construct("action_groupoid_comparison", p)
        self.assertTrue(result["coarse_orbit_map_bijective"])
        self.assertFalse(result["fully_faithful"])
        self.assertFalse(result["supplied_functor_is_equivalence"])
        self.assertFalse(result["hom_set_failures"][0]["injective"])

    def test_group_orders_can_differ_for_equivalent_groupoids(self):
        p = {"source": group(2, [[0, 1], [1, 0]]), "target": group(1, [[0]]),
             "object_map": [0, 0], "group_map": [0, 0]}
        result = construct("action_groupoid_comparison", p)
        self.assertTrue(result["supplied_functor_is_equivalence"])

    def test_nonfull_inclusion_and_nonessential_functor(self):
        result = construct("action_groupoid_comparison", {
            "source": group(2, [[0], [0]]), "target": group(4, [[0]]*4),
            "object_map": [0], "group_map": [0, 2]})
        self.assertTrue(result["hom_set_failures"][0]["injective"])
        self.assertFalse(result["hom_set_failures"][0]["surjective"])
        result = construct("action_groupoid_comparison", {
            "source": group(1, [[0]]), "target": group(1, [[0, 1]]),
            "object_map": [0], "group_map": [0]})
        self.assertTrue(result["fully_faithful"])
        self.assertFalse(result["essentially_surjective"])

    def test_empty_action_and_guards(self):
        self.assertEqual(construct("finite_action_groupoid", group(2, [[], []]))["orbits"], [])
        variants = []
        p = group(2, [[0, 1], [1, 0]]); p["group"]["table"][1][1] = True; variants.append(p)
        p = group(2, [[0, 1], [1, 0]]); p["action"][1] = [1, 1]; variants.append(p)
        p = group(3, [[0, 1], [1, 0], [0, 1]]); variants.append(p)
        p = group(2, [[0, 1], [1, 0]]); p["group"]["identity"] = False; variants.append(p)
        for p in variants:
            self.assertEqual(construct("finite_action_groupoid", p)["status"], "rejected")
        p = {"source": group(2, [[0, 1], [1, 0]]), "target": group(2, [[0, 1], [1, 0]]),
             "object_map": [0, 0], "group_map": [0, 1]}
        self.assertEqual(construct("action_groupoid_comparison", p)["status"], "rejected")


class ExteriorTests(unittest.TestCase):
    def test_empty_generators_retain_unit_and_kill_positive_degrees(self):
        for degree in range(5):
            result = construct("exterior_degree", {"generator_degrees": [], "degree": degree, "coefficient": "Q"})
            self.assertEqual(result["dimension"], int(degree == 0))
            self.assertEqual(result["wedge_basis"], [[]] if degree == 0 else [])
            self.assertEqual(result["positive_degree_vacuous"], degree > 0)

    def test_named_generators_weighted_degree_and_guards(self):
        result = construct("exterior_degree", {"generator_degrees": [1, 1, 2], "degree": 2, "coefficient": "Q"})
        self.assertEqual(result["wedge_basis"], [[2], [0, 1]])
        for degrees in ([True], [1.0], [0], [-1]):
            self.assertEqual(construct("exterior_degree", {"generator_degrees": degrees, "degree": 2, "coefficient": "Q"})["status"], "rejected")


class NativeReceiverTests(unittest.TestCase):
    def test_actual_native_data_without_old_gates(self):
        pins, cases = receivers.native_cases()
        self.assertEqual(len(pins), 5)
        self.assertEqual(len(cases), 11)
        for case in cases:
            if case["kind"] == "integral_affine_lift" and not shutil.which("sage"):
                continue
            result = construct(case["kind"], case["payload"])
            self.assertIn(result["status"], ("constructed", "obstructed"))
            if case["id"] == "native-quadratic-C2-action":
                self.assertEqual(len(result["orbits"]), 13)
                self.assertEqual([row["order"] for row in result["isotropy_at_representatives"]].count(2), 1)
            if case["id"] == "native-fixed-zero-forget-isotropy":
                self.assertTrue(result["coarse_orbit_map_bijective"])
                self.assertFalse(result["supplied_functor_is_equivalence"])


if __name__ == "__main__":
    unittest.main()
