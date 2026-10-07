import copy
from fractions import Fraction as F
import unittest
import theory347_actions as a


class ActionsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.receipt = a.certificate()

    def test_signed_lagrangian_and_hostile_signs(self):
        good = a.pullback(a.moment_jacobian(), a.symplectic_form())
        self.assertEqual(good, ((0, 0, 0),)*3)
        for bad in (a.pullback(a.moment_jacobian(1), a.symplectic_form()),
                    a.pullback(a.moment_jacobian(), a.symplectic_form(-1))):
            self.assertEqual(bad[0][2], 2)
            self.assertEqual(bad[2][0], -2)
        self.assertEqual(a.pullback(a.INVERSION_JACOBIAN, a.symplectic_form()),
                         a.scale(-1, a.symplectic_form()))
        self.assertEqual(a.multiplicativity_forms()[0], a.multiplicativity_forms()[1])

    def test_global_sphere_groupoid_and_composability_guard(self):
        g = (F(3, 5), F(4, 5))
        y = (F(3, 5), F(0), F(4, 5))
        z = (F(0), F(1), F(0))
        q = (g, F(2, 7), y, z)
        self.assertEqual(a.invert(a.invert(q)), q)
        self.assertEqual(a.compose(a.invert(q), q), a.unit(*a.source(q)))
        self.assertEqual(a.compose(q, a.invert(q)), a.unit(*a.target(q)))
        self.assertEqual(a.retract(a.retract(q)), a.retract(q))
        self.assertEqual(a.invert(a.unit(g, y)), a.unit(g, y))
        with self.assertRaises(ValueError):
            a.compose(q, q)
        with self.assertRaises(ValueError):
            a.unit((F(1), F(1)), y)
        with self.assertRaises(ValueError):
            a.unit(g, (0, 0, 0))

    def test_actual_mixed_response_has_curvature_guard(self):
        jets = a.rotation_jets_at_meridian()
        self.assertEqual(jets['action_theta_z'], (0, F(-3, 4), 0))
        self.assertEqual(sum(x*y for x, y in zip(jets['point'], jets['action_theta'])), 0)
        self.assertEqual(sum(x*y for x, y in zip(jets['point'], jets['action_theta_phi'])),
                         -sum(x*x for x in jets['action_theta']))
        self.assertEqual(jets['moment_dz'], -1)
        with self.assertRaises(ValueError):
            a.rotation_jets_at_meridian(1, 0)

    def test_line_plane_and_integral_conjugation_guards(self):
        r = self.receipt['lattice']['analysis']['result']
        self.assertEqual(r['reduction_group_order'], 168)
        self.assertEqual(r['stabilizer_orders'], [24, 24])
        self.assertEqual(r['indices'], [7, 7])
        e12, e21 = a.elementary(0, 1), a.elementary(1, 0)
        self.assertTrue(a.in_a(e12)); self.assertFalse(a.in_b(e12))
        self.assertFalse(a.in_a(e21)); self.assertTrue(a.in_b(e21))
        with self.assertRaises(ValueError):
            a.delta(e21)
        for rep in a.coset_representatives('A'):
            self.assertEqual(a.mm(a.inv(rep), rep), a.eye(3))
        self.assertEqual(len({a.coset_label(x, 'A') for x in a.coset_representatives('A')}), 7)
        self.assertEqual(len({a.coset_label(x, 'B') for x in a.coset_representatives('B')}), 7)

    def test_ratio_phase_and_coboundary_gauge(self):
        s, t = a.elementary(1, 2), a.elementary(2, 0, 2)
        self.assertEqual(a.beta(s, t), F(1, 7))
        self.assertEqual(a.phase(a.mu(s, t)+a.omega(a.delta(s), a.delta(t))), F(6, 7))
        self.assertNotEqual(a.beta(s, t), 0)
        self.assertEqual(a.mu(a.elementary(0, 2), a.elementary(2, 1)), F(4, 5))
        self.assertEqual(a.omega(a.elementary(1, 2), a.elementary(2, 0)), F(6, 7))
        model = a.LatticeCorrespondence()
        k = a.mm(a.elementary(1, 2), a.elementary(2, 0))
        lam = a.mm(a.elementary(0, 2), a.elementary(2, 1))
        for i in range(7):
            z, (j, out) = model.left(k, (i, lam))
            gauge_before = a.phase(a.f(model.reps[i])+a.h(lam))
            gauge_after = a.phase(a.f(model.reps[j])+a.h(out))
            self.assertEqual(a.phase(z+gauge_after-gauge_before), a.f(k))

    def test_module_dimensions_and_no_global_promotion(self):
        r = self.receipt['lattice']['analysis']['result']
        self.assertEqual((r['left_dimension'], r['right_dimension'], r['fiber_dimension']), (7, 7, 1))
        self.assertFalse(r['nontrivial_cocycle_cohomology_produced'])
        self.assertFalse(r['arithmetic_exhaustion_proved'])
        self.assertFalse(r['boundary_or_building_comparison_supplied'])
        self.assertFalse(self.receipt['moment']['analysis']['result']['floer_unobstructedness_proved'])
        for mode in a.MODES:
            self.assertIs(type(self.receipt[mode]['automatic_promotions']), int)
            self.assertEqual(self.receipt[mode]['automatic_promotions'], 0)
            self.assertEqual(self.receipt[mode]['analysis']['result']['output_sort'], a.OUTPUT_SORT)

    def test_typed_receivers_reject_changed_claims(self):
        cases = [('moment', 'moment', 'plus-height'), ('moment', 'cotangent_sign', '-omega_can'),
                 ('moment', 'negative_generator', 1), ('lattice', 'module_trace', 'normalized'),
                 ('lattice', 'cocycle_claim', 'nontrivial-H2')]
        for mode, field, value in cases:
            with self.subTest(mode=mode, field=field):
                p = copy.deepcopy(a.fixture(mode)); p[field] = value
                with self.assertRaises(ValueError):
                    a.receive_packet(p)
        p = a.fixture('lattice'); p['propertyT_for_changed_group'] = True
        with self.assertRaises(ValueError):
            a.receive_packet(p)


if __name__ == '__main__':
    unittest.main()
