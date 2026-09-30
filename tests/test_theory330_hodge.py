"""New local finite parts, actual basepoint comparisons, and source repair."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
import unittest

import theory330_hodge as h


class ActualCutTests(unittest.TestCase):
    def test_exact_four_term_identity_on_actual_sector(self):
        for a in (h.Gaussian(Q(-1),Q(1,16)), h.Gaussian(Q(-31,32),Q(1,32)),
                  h.Gaussian(Q(-65,64),Q(1,64))):
            expected = h.prior.cut_laurent_coefficients(a)
            self.assertEqual(h.cut_coefficients(a), expected)
            for s in (Q(-3,4),Q(-1,7),Q(1,8),Q(2,3)):
                literal = sum(c*h.signed_power(s,p) for p,c in h.cut_coefficients(a).items())
                self.assertEqual(literal,h.prior.cut_primitive_over_i(a,s))

    def test_primitive_derivative_and_absent_logarithmic_residue(self):
        a = h.Gaussian(Q(-1),Q(1,16))
        c = h.cut_coefficients(a)
        # Independent Laurent differentiation: d(s^n)=n s^(n-1) ds.
        primitive = {-3: -c[-4]/3,-1: -c[-2]}
        derivative = {p-1:p*v for p,v in primitive.items()}
        self.assertEqual(derivative,{-4:c[-4],-2:c[-2]})
        self.assertNotIn(-1,c)
        self.assertNotEqual(c[-4],h.Gaussian())

    def test_literal_antiderivative_and_finite_epsilon_tail(self):
        a = h.Gaussian(Q(-1),Q(1,16))
        c = h.cut_coefficients(a)
        def antiderivative(s):
            return sum(v*h.signed_power(s,p+1)/(p+1) for p,v in c.items())
        for epsilon in (Q(1,4),Q(1,16),Q(1,127)):
            literal = antiderivative(-epsilon)-antiderivative(Q(-1))+antiderivative(Q(1))-antiderivative(epsilon)
            self.assertEqual(literal,h.punctured_integral(a,epsilon))
            data = h.cut_analysis(a,epsilon)
            self.assertEqual(data["prescribed_finite_part_over_i"],["2048","-64"])
            self.assertEqual(data["prescribed_finite_part"],["64","2048"])
            self.assertFalse(data["moving_boundary_forcing_constructed"])

    def test_endpoint_correction_and_independent_side_constants(self):
        a = h.Gaussian(Q(-1),Q(1,16))
        c = h.cut_coefficients(a)
        regular = 2*c[0]+2*c[2]/3
        endpoint = h.polar_primitive(a,Q(1))-h.polar_primitive(a,Q(-1))
        self.assertNotEqual(endpoint,h.Gaussian())
        self.assertEqual(regular+endpoint,h.finite_part(a))
        jump = h.Gaussian(Q(3,7),Q(-2,5))
        data = h.cut_analysis(a,Q(1,16),jump)
        self.assertEqual(data["corrected_integral_with_independent_side_constants"],
                         h.gaussian_json(h.Gaussian(Q(64),Q(2048))+jump))


class PointedComparisonTests(unittest.TestCase):
    def test_all_degrees_interval_triangle_tetrahedron(self):
        for n in (1,2,3):
            p = (Q(0),)*n
            q = (Q(1),)+(Q(0),)*(n-1)
            r = (Q(1,2),) if n == 1 else (Q(0),Q(1))+(Q(0),)*(n-2)
            receipt = h.comparison_checks(n,(p,q,r),0)
            self.assertEqual(len(receipt["all_degree_pairs"]),(n+1)**2)
            if n == 3:
                self.assertGreater(receipt["nonzero_N"],0)

    def test_translated_radial_formula_and_scalar_projection(self):
        xdy = h.form(2,(1,0),(1,))
        p = (Q(1),Q(0))
        # h_p(x dy)=((x+1)/2)*y, an actual radial integral.
        expected = h.prior.form_add(h.form(2,(1,1),coefficient=Q(1,2)),
                                   h.form(2,(0,1),coefficient=Q(1,2)))
        self.assertEqual(h.radial(xdy,p),expected)
        f = h.form(2,(2,1))
        self.assertEqual(h.epsilon_form(f,(Q(2),Q(3))),h.form(2,(0,0),coefficient=Q(12)))

    def test_nonclosed_forms_and_changed_rational_basepoints(self):
        for n in (2,3):
            points = (tuple(Q(i,3) for i in range(n)),tuple(Q(i+1,4) for i in range(n)),
                      tuple(Q(-i-1,5) for i in range(n)))
            alpha = h.form(n,(1,)+(0,)*(n-1),tuple(range(1,n)))
            beta = h.form(n,(0,)*(n-1)+(1,),(0,))
            self.assertTrue(h.prior.de_rham(alpha).terms)
            p,q,r = points
            self.assertEqual(h.hom_boundary(lambda a,b:h.J(a,b,p,q),-2,alpha,beta),
                h.prior.native.add(h.K(alpha,beta,q),h.prior.native.scale(h.K(alpha,beta,p),-1)))
            self.assertEqual(h.hom_boundary(lambda a,b:h.N(a,b,p,q,r),-3,alpha,beta),
                             h.triangle_defect(alpha,beta,p,q,r))

    def test_explicit_nonzero_triangle_basepoint_change(self):
        area, dx = h.form(2,(0,0),(0,1)),h.form(2,(0,0),(0,))
        p,q = (Q(0),Q(0)),(Q(1),Q(0))
        self.assertEqual(h.J(area,dx,p,q),{(1,2):Q(1,4)})
        self.assertEqual(h.K(area,dx,p),{(0,1,2):Q(-1,12)})
        self.assertEqual(h.K(area,dx,q),{(0,1,2):Q(1,6)})
        # Omitting J leaves a literal nonzero cochain defect.
        self.assertNotEqual(h.K(area,dx,p),h.K(area,dx,q))

    def test_explicit_tetrahedron_next_filler_is_necessary(self):
        p,q,r = (Q(0),Q(0),Q(0)),(Q(1),Q(0),Q(0)),(Q(0),Q(1),Q(0))
        volume = h.form(3,(0,0,0),(0,1,2))
        witnesses = []
        for beta in h.forms(3,1):
            if h.N(volume,beta,p,q,r):
                witnesses.append((beta,h.N(volume,beta,p,q,r)))
            self.assertEqual(h.hom_boundary(lambda a,b:h.N(a,b,p,q,r),-3,volume,beta),
                             h.triangle_defect(volume,beta,p,q,r))
        self.assertTrue(witnesses)
        self.assertTrue(any(h.triangle_defect(volume,beta,p,q,r) for beta,_ in witnesses))
        dz, z = h.form(3,(0,0,0),(2,)),h.form(3,(0,0,1))
        negative = {(0,3):Q(-1,12),(1,3):Q(-1,12),(2,3):Q(-1,12)}
        self.assertEqual(h.N(volume,dz,p,q,r),negative)
        self.assertEqual(h.triangle_defect(volume,z,p,q,r),
                         {edge:-c for edge,c in negative.items()})

    def test_affine_simplex_stokes_and_independent_volumes(self):
        for n in (1,2,3):
            for value in h.forms(n,1):
                self.assertEqual(h.integrate(h.prior.de_rham(value)),
                                 h.prior.cochain_delta(h.integrate(value),value.degree,n))
        self.assertEqual(h.integrate(h.form(3,(0,0,0),(0,1,2))),{(0,1,2,3):Q(1,6)})
        self.assertEqual(h.integrate(h.form(3,(1,0,0),(0,1,2))),{(0,1,2,3):Q(1,24)})


class SourceAndGuardTests(unittest.TestCase):
    def test_actual_discriminant_overlap_falsifies_direct_sum(self):
        receipt = h.source_polar_checks()
        self.assertEqual(receipt["rows"][0]["delta_t_coefficient"],4)
        self.assertTrue(receipt["extension_conclusion_repaired"])
        # At r=2, Delta=4t+epsilon^2; witness 1/Delta belongs to both terms.
        for epsilon,t in product((Q(1),Q(2,3)),(Q(1),Q(-1,3))):
            delta = 4*t+epsilon**2
            self.assertEqual(1/delta,(1-epsilon**2/delta)/(4*t))

    def test_receiver_scope_type_and_resource_hostiles(self):
        hostiles = (("cut","parameter",["-1","0"]),("cut","parameter",["-1","-1/16"]),
            ("cut","parameter",["-1","1/8"]),("cut","epsilon",True),
            ("cut","epsilon","0"),("cut","epsilon","2/4"),("cut","epsilon","1/2048"),
            ("cut","constant_jump",[0,0]),("cut","output","normalized-regulator"),
            ("comparison","dimension",True),("comparison","dimension",4),
            ("comparison","polynomial_degree",2),("comparison","basepoints",[["0"]]*3),
            ("comparison","ordering","reverse-AW"),("comparison","output","global-descent"))
        for mode,key,value in hostiles:
            packet = h.fixture(mode)
            packet[key] = value
            self.assertFalse(h.receive_packet(packet)["accepted"],(mode,key,value))
        for mode in ("cut","comparison"):
            packet = h.fixture(mode)
            packet["automatic_promotions"] = False
            self.assertFalse(h.receive_packet(packet)["accepted"])
            packet = h.fixture(mode)
            packet["unknown"] = True
            self.assertFalse(h.receive_packet(packet)["accepted"])

    def test_public_acceptance_and_nonaliasing(self):
        for mode in ("cut","comparison"):
            packet = h.fixture(mode)
            if mode == "comparison":
                packet["polynomial_degree"] = 0
            before = deepcopy(packet)
            result = h.receive_packet(packet)
            self.assertTrue(result["accepted"])
            self.assertEqual(packet,before)
            result["analysis"]["input"]["mode"] = "mutated"
            self.assertEqual(packet,before)
            self.assertFalse(result["analysis"]["standing_hard_gate_discharged"])


if __name__ == "__main__":
    unittest.main()
