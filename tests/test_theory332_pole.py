"""Independent actual-product jets, exact polar controls, and hostile guards."""
from copy import deepcopy
from fractions import Fraction as Q
from math import factorial
import unittest

import theory332_pole as p

G = p.Gaussian


class Jet:
    """Independent q^<=2 epsilon^<=1 algebra; not production germ code."""
    def __init__(self, value=0):
        self.c = value if type(value) is dict else {(0, 0): G.coerce(value)}
        self.c = {k: G.coerce(v) for k, v in self.c.items() if v != G()}

    @staticmethod
    def coerce(v):
        return v if isinstance(v, Jet) else Jet(v)

    def __add__(self, v):
        v = self.coerce(v)
        out = dict(self.c)
        for k, c in v.c.items():
            out[k] = out.get(k, G())+c
        return Jet(out)

    __radd__ = __add__

    def __neg__(self):
        return Jet({k: -v for k, v in self.c.items()})

    def __sub__(self, v):
        return self+-self.coerce(v)

    def __rsub__(self, v):
        return self.coerce(v)+-self

    def __mul__(self, v):
        v = self.coerce(v)
        out = {}
        for (a, b), c in self.c.items():
            for (x, y), d in v.c.items():
                if a+x <= 2 and b+y <= 1:
                    k = (a+x, b+y)
                    out[k] = out.get(k, G())+c*d
        return Jet(out)

    __rmul__ = __mul__

    def __pow__(self, n):
        out = Jet(1)
        for _ in range(n):
            out = out*self
        return out

    def inverse(self):
        c = self.c.get((0, 0), G())
        if c == G():
            raise ZeroDivisionError
        w = self*(1/c)-1
        return (1-w+w*w-w**3)*(1/c)

    def __truediv__(self, v):
        return self*self.coerce(v).inverse()

    def __rtruediv__(self, v):
        return self.coerce(v)*self.inverse()


def independent_product_jets(a, nu):
    q, epsilon = Jet({(1, 0): G(1)}), Jet({(0, 1): G(1)})
    aa = Jet(a)
    x, y2 = (aa*q+1)/(q+aa), (q+aa)/(aa*q+1)
    t = x+nu+epsilon
    ff = lambda z: z*(z-1)*(z-aa)
    root_squared = ff(x)/ff(t)
    w = root_squared/root_squared.c[(0, 0)]-1
    root_over_R0 = 1+w/2-w*w/8+w**3/16
    # Literal product formula after clearing only the necessary q factors.
    product_scaled = Jet(-p.I)*(aa*q+1)*(q+aa)/((aa-1)**2*(aa+1)*(1-q))
    qH = Q(3, 2)*(aa*q+1)/(1-aa*aa)+q*((2*aa-1)/(aa*(aa-1))+Q(3, 2)/(t-aa))
    qf2 = (q+aa)*(q-1)/(2*(aa+1)*(aa*q+1))
    f1 = t*(t-1)/(2*(t-aa))
    xq, yq = (aa*aa-1)/(q+aa)**2, (1-aa*aa)/(aa*q+1)**2
    r = aa*(1-aa)
    U = 2*r*qH*product_scaled*(q*f1*yq-qf2*xq)*root_over_R0
    V = -r*qH*qf2*product_scaled*root_over_R0
    return U.c, V.c


class ActualAnalyticGermTests(unittest.TestCase):
    def test_actual_literal_product_equals_rational_analytic_factors(self):
        for a in (G(Q(-1), Q(1, 16)), G(Q(-31, 32), Q(1, 32))):
            for s in (Q(-1, 7), Q(1, 17), Q(3, 5)):
                for nu in (G(), G(Q(1, 1024)), G(Q(-1, 1024), Q(1, 1024))):
                    literal = p.literal_scaled(a, s, nu)
                    u, v = p.analytic_factors(a, s*s, nu)
                    self.assertEqual(literal, (u/s**4, v/s**5))

    def test_independent_two_variable_formal_product_reconstructs_all_germs(self):
        for a in (G(Q(-1), Q(1, 16)), G(Q(-31, 32), Q(1, 32)), G(Q(-65, 64), Q(1, 64))):
            for nu in (G(), G(Q(1, 1024)), G(Q(-1, 1024), Q(1, 1024))):
                germs = p.coefficient_germs(a, nu)
                u, v = independent_product_jets(a, nu)
                self.assertEqual(germs["A"], {-4: u[(0, 0)], -2: u[(1, 0)]})
                self.assertEqual(germs["B"], {-5: v[(0, 0)], -3: v[(1, 0)], -1: v[(2, 0)]})
                self.assertEqual(germs["dA_dnu"], {-4: u[(0, 1)], -2: u[(1, 1)]})

    def test_cut_zero_compatibility_with_inherited_entire_laurent_identity(self):
        for a in (G(Q(-1), Q(1, 16)), G(Q(-31, 32), Q(1, 32))):
            germs = p.coefficient_germs(a, G())
            cut = p.prior.parent.cut_coefficients(a)
            normal = p.prior.normal_coefficients(a)
            self.assertEqual(germs["R0_squared"], G(1))
            self.assertEqual(germs["A"], {k: p.I*cut[k] for k in (-4, -2)})
            self.assertEqual(germs["B"], {k: p.I*normal[k] for k in (-5, -3, -1)})
            for s in (Q(-1, 7), Q(1, 17)):
                literal = p.literal_scaled(a, s, G())
                self.assertEqual(literal[0], p.I*sum(v*p.prior.parent.signed_power(s, k) for k, v in cut.items()))
                self.assertEqual(literal[1], p.I*sum(v*p.prior.parent.signed_power(s, k) for k, v in normal.items()))

    def test_nonexact_leading_curvature_matches_theory331_at_nu_zero(self):
        a = G(Q(-1), Q(1, 16))
        germs = p.coefficient_germs(a, G())
        leading = 15*p.I*a**3/(4*(a-1)**2*(a+1)**3)
        self.assertEqual(p.curvature_modes(germs)[-6], leading)
        self.assertNotEqual(leading, G())
        self.assertEqual(germs["N"][-5], -3*p.I*a**3/(4*(a-1)**2*(a+1)**3))

    def test_Q_plus_eta_equals_both_actual_principal_parts(self):
        for nu in (G(), G(Q(1, 1024), Q(-1, 1024))):
            germs = p.coefficient_germs(G(Q(-1), Q(1, 16)), nu)
            qnormal = {-3: -germs["dA_dnu"][-4]/3, -1: -germs["dA_dnu"][-2]}
            self.assertEqual({k: v+qnormal.get(k, G()) for k, v in germs["N"].items()}, germs["B"])

    def test_all_three_curvature_modes_match_independent_differentiation(self):
        germs = p.coefficient_germs(G(Q(-1), Q(1, 16)), G(Q(1, 1024)))
        direct = {k-1: k*v for k, v in germs["B"].items()}
        for k, v in germs["dA_dnu"].items():
            direct[k] = direct.get(k, G())-v
        self.assertEqual(p.curvature_modes(germs), direct)

    def test_normal_coefficient_really_varies_off_cut(self):
        a = G(Q(-1), Q(1, 16))
        zero, shifted = p.coefficient_germs(a, G()), p.coefficient_germs(a, G(Q(1, 1024)))
        self.assertNotEqual(shifted["R0_squared"], G(1))
        self.assertNotEqual(shifted["N"][-1], zero["N"][-1])
        self.assertNotEqual(shifted["dA_dnu"][-4], zero["dA_dnu"][-4])


class PrincipalValueResidualTests(unittest.TestCase):
    def test_contact_derivatives_and_wedge_types_not_suppressed(self):
        a = G(Q(-1), Q(1, 16))
        germs = p.coefficient_germs(a, G())
        modes = p.residue_contact_modes(germs)
        self.assertEqual(modes["tangential"], {3: -germs["A"][-4]/6, 1: -germs["A"][-2]})
        self.assertEqual(modes["normal"], {4: germs["B"][-5]/24, 2: germs["B"][-3]/2, 0: germs["B"][-1]})
        self.assertEqual(modes["Q_scalar"], {2: -germs["A"][-4]/6, 0: -germs["A"][-2]})
        self.assertNotEqual(modes["normal"][0], modes["eta_normal"][0])

    def test_scalar_monomial_actions_use_derivative_not_pointwise_residue(self):
        germs = p.coefficient_germs(G(Q(-1), Q(1, 16)), G())
        for row in p.residue_contact_modes(germs).values():
            for j in range(5):
                self.assertEqual(p.contact_action(row, j, 0), (-1)**j*factorial(j)*row.get(j, G()))
                self.assertEqual(p.contact_action(row, j, 1), G())

    def test_current_scope_retains_exact_subtraction_contact_debt(self):
        result = p.receive_packet(p.fixture("current"))["analysis"]["result"]
        self.assertFalse(result["distributionally_exact_subtraction_alone_is_smooth"])
        self.assertFalse(result["KLM_real_cut_face_admissibility_or_normalization_supplied"])
        self.assertIn("-dbar(PV(Q))", result["PV_identity"])
        self.assertIn("[beta_reg]", result["smooth_current_identity"])


class StrictPoleGuards(unittest.TestCase):
    def test_receiver_sheet_curvature_ontology_and_authority_hostiles_raise(self):
        for key, value in (("sheet", "independent-minus-R0"), ("receiver", "abstract-tube"),
                           ("coordinate", "unmarked-reparameterization"),
                           ("germ_scope", "extrapolate-cut-finite-jets"),
                           ("curvature_policy", "preserve-curvature-by-exact-smoothing"),
                           ("current_convention", "unspecified-finite-part"),
                           ("output", "global-normalized-KLM-regulator"),
                           ("automatic_promotions", False), ("automatic_promotions", 1),
                           ("unknown", True)):
            packet = p.fixture()
            packet[key] = value
            with self.assertRaises(ValueError, msg=key):
                p.receive_packet(packet)

    def test_parameter_normal_domain_and_literal_rationals_raise(self):
        for key, value in (("parameter", ["-1", "0"]), ("parameter", ["-1", "-1/16"]),
                           ("parameter", ["-1", "1/8"]), ("parameter", [-1, "1/16"]),
                           ("normal_coordinate", ["1", "0"]),
                           ("normal_coordinate", ["0/1", "0"]),
                           ("normal_coordinate", ["1/1025", "0"])):
            packet = p.fixture()
            packet[key] = value
            with self.assertRaises(ValueError, msg=(key, value)):
                p.receive_packet(packet)

    def test_current_exponents_bool_overbudget_and_mode_raise(self):
        for v in ([True, 0], [5, 0], [0], (0, 0), [0, "0"]):
            packet = p.fixture("current")
            packet["test_monomial"] = v
            with self.assertRaises(ValueError):
                p.receive_packet(packet)
        for v in (None, "cut", True):
            with self.assertRaises(ValueError):
                p.fixture(v)

    def test_results_input_and_fixtures_are_not_aliased(self):
        for mode in ("counterterm", "current"):
            packet = p.fixture(mode)
            snapshot = deepcopy(packet)
            result = p.receive_packet(packet)
            self.assertEqual(packet, snapshot)
            result["analysis"]["input"]["parameter"][0] = "0"
            result["analysis"]["result"]["root_germ"]["R0_squared"][0] = "9"
            self.assertEqual(packet, snapshot)
            self.assertEqual(p.fixture(mode), snapshot)


if __name__ == "__main__":
    unittest.main()
