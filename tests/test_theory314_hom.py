"""Exact changed-dependency tests for the full bounded Theory314 Hom chart."""
import sys
from pathlib import Path
import unittest
from fractions import Fraction as Q
from itertools import islice, product

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory314_hom as h
from theory313_hom import hom_basis, arity_three_lower


class FullHigherHomTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = h.native_pair()
        cls.hc = h.contraction()

    def test_sparse_insertion_matches_inherited_arity3_on_every_binary_coordinate(self):
        for f in hom_basis(self.hc, 2, 0):
            self.assertEqual(h.lower_linear(f), arity_three_lower(
                f, self.d["bs"], self.d["bt"], self.d["sdr"]))

    def test_sparse_hom_contraction_identity_all_binary_and_ternary_degree0_maps(self):
        counts = {}
        for n in (2, 3):
            count = 0
            for f in hom_basis(self.hc, n, 0):
                lhs = self.hc.delta(h.native_h(f)).plus(h.native_h(self.hc.delta(f)))
                self.assertEqual(lhs, f.plus(self.hc.include(self.hc.project(f)).scaled(-1)))
                count += 1
            counts[n] = count
        self.assertEqual(counts, {2: 449, 3: 3321})

    def test_sparse_hom_identity_higher_noncycle_and_odd_prefix_coordinates(self):
        a, u, v = (self.d[x] for x in ("a", "u", "v"))
        ac = self.d["labels"].index("ac")
        for n in (4, 5):
            maps = list(islice(hom_basis(self.hc, n, 0), 0, 400))
            maps += [h.HomMap(n, 0, {((ac, u)+(a,)*(n-2), ac): Q(1)}),
                     h.HomMap(n, 1, {((a,)*n, v): Q(1)})]
            for f in maps:
                lhs = self.hc.delta(h.native_h(f)).plus(h.native_h(self.hc.delta(f)))
                self.assertEqual(lhs, f.plus(self.hc.include(self.hc.project(f)).scaled(-1)))

    def test_positive_canonical_actual_fourth_and_fifth_primitives(self):
        r = h.continue_family()
        self.assertEqual(r["solved_through"], 5)
        self.assertEqual(r["components"], h.canonical())
        for n in (4, 5):
            r_n = h.residual(n, r["components"])
            self.assertTrue(r_n.entries)
            self.assertEqual(self.hc.delta(r["components"][n]), r_n)

    def test_both_full_nonminimal_clients_with_honest_negative_boundary(self):
        negative = h.continue_family(nonformal=True)
        self.assertEqual(negative["first_obstructed_arity"], 3)
        self.assertNotIn(4, negative["components"])
        with self.assertRaisesRegex(ValueError, "already obstructed"):
            h.residual(4, h.canonical(), nonformal=True)

    def test_complete_parameter_domain_counts_not_moduli_dimensions(self):
        expected_theta = (255, 1495, 7707, 36459)
        expected_gauge = (538, 5232, 42417, 306900)
        self.assertEqual(tuple(h.count_hom(self.d["sdr"].h_degrees, n, 0)
                               for n in range(2, 6)), expected_theta)
        self.assertEqual(tuple(h.count_hom(self.d["sdr"].degrees, n, -1)
                               for n in range(2, 6)), expected_gauge)

    def test_log_exact_gauges_and_cohomology_both_retained(self):
        z = h.family_add(h.cohomological_log_example(), h.exact_gauge_log_example())
        self.assertTrue(self.hc.project(z[2]).entries)
        self.assertTrue(any(self.d["u"] in word for word, _ in z[2].entries))
        self.assertTrue(all(not f.entries for f in h.linear_log_defects(z).values()))
        f = h.from_log(z)
        self.assertTrue(all(not x.entries for x in h.morphism_defects(f).values()))
        back = h.to_log(f)
        self.assertTrue(all(back[n] == z.get(n, h.empty(n)) for n in range(2, 6)))
        theta, gauges = h.parameters_of(f)
        self.assertEqual(h.continue_family(theta, gauges)["components"], f)

    def test_exp_log_inverse_for_arbitrary_not_necessarily_closed_coderivations(self):
        # Domain is not restricted to the specially constructed closed exhibit.
        z = {}
        for n in (2, 3, 4, 5):
            value = h.empty(n)
            for j, x in enumerate(islice(hom_basis(self.hc, n, 0), 0, 7)):
                value = value.plus(x.scaled(Q(j-3, j+1)))
            z[n] = value
        g = h.exp_coderivation(z)
        self.assertEqual(h.log_coalgebra(g), z)
        inverse = h.inverse_coalgebra(g)
        for composition in (h.substitute(g, inverse), h.substitute(inverse, g)):
            self.assertEqual(composition[1], h.identity())
            self.assertTrue(all(not composition[n].entries for n in range(2, 6)))

    def test_actual_quadratic_obstruction_and_arity3_choice_repair(self):
        z = h.cohomological_log_example()
        word = tuple(self.d["labels"].index(x) for x in ("a", "t", "b", "t"))
        out = self.d["labels"].index("at")
        for s in (Q(-2), Q(-1, 2), Q(0), Q(1), Q(3, 2)):
            result = h.continue_family({2: self.hc.project(z[2]).scaled(s)})
            if s:
                self.assertEqual(result["first_obstructed_arity"], 4)
                actual = self.hc.include(result["obstructions"][4])
                self.assertEqual(actual.entries[(word, out)], s*s)
            else:
                self.assertEqual(result["solved_through"], 5)
            repaired = h.from_log({2: z[2].scaled(s)})
            self.assertTrue(all(not x.entries for x in h.morphism_defects(repaired).values()))

    def test_actual_arity5_obstruction_and_cubic_lower_choice_repair(self):
        z = h.cohomological_log_example()
        word = tuple(self.d["labels"].index(x) for x in ("a", "b", "t", "b", "t"))
        out = self.d["labels"].index("at")
        for s in (Q(-1), Q(1, 2), Q(1), Q(2)):
            f = h.from_log({2: z[2].scaled(s)})
            theta, gauges = h.parameters_of(f)
            partial = h.continue_family({n: x for n, x in theta.items() if n <= 3}, gauges)
            self.assertEqual(partial["first_obstructed_arity"], 5)
            actual = self.hc.include(partial["obstructions"][5])
            self.assertEqual(actual.entries[(word, out)], -s**3/2)
            self.assertEqual(h.continue_family(theta, gauges)["components"], f)

    def test_quadratic_term_cannot_be_erased_as_exact_gauge(self):
        f = h.from_log(h.cohomological_log_example())
        q = h.quadratic(f[2], f[2])
        self.assertTrue(self.hc.project(q).entries)
        wrong = self.hc.delta(f[4]).plus(h.lower_linear(f[3]).scaled(-1))
        self.assertEqual(wrong, q.scaled(-1))
        self.assertTrue(wrong.entries)

    def test_top_exact_gauge_changes_actual_arity5_but_not_projection(self):
        a, v = self.d["a"], self.d["v"]
        lam = h.HomMap(4, -1, {((v, a, a, a), a): Q(1)})
        f = h.canonical()
        f[4] = f[4].plus(self.hc.delta(lam))
        changed = h.residual(5, f)
        original = h.residual(5, h.canonical())
        self.assertNotEqual(changed, original)
        self.assertEqual(self.hc.project(changed), self.hc.project(original))
        result = h.continue_family(gauges={4: lam})
        self.assertEqual(result["solved_through"], 5)
        self.assertEqual(self.hc.delta(result["components"][5]), changed)

    def test_wrong_sign_nonclosed_and_parameter_guards(self):
        a, u = self.d["a"], self.d["u"]
        for coefficient in (True, 1.0):
            with self.assertRaises(ValueError):
                h.continue_family(theta={2: h.HomMap(2, 0, {((a, a), a): coefficient})})
        for bound in (True, 1, 6):
            with self.assertRaises(ValueError):
                h.continue_family(through=bound)
        with self.assertRaises(ValueError):
            h.continue_family(theta={2: {}})
        with self.assertRaises(ValueError):
            h.continue_family(gauges={2: h.HomMap(2, 0, {((a, a), u): Q(1)})})
        with self.assertRaises(ValueError):
            h.from_log({2: h.HomMap(2, 0, {((a, a), u): Q(1)})})
        f = h.canonical()
        f[3] = f[3].scaled(-1)
        self.assertTrue(h.morphism_defects(f)[3].entries)
        with self.assertRaises(ValueError):
            h.parameters_of(f)

    def test_receipt(self):
        r = h.receipt()
        self.assertTrue(r["full_nonformal_client"]["higher_extension_space_empty"])
        self.assertEqual(r["mixed_cohomology_and_exact_log_exhibit"]["morphism_component_support"]["5"], 1133)
        self.assertEqual(r["automatic_promotions"], 0)


if __name__ == "__main__":
    unittest.main()
