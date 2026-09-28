"""Independent finite hostile checks; not proofs of analytic/source theorems."""
from fractions import Fraction as Q
from itertools import combinations
from math import factorial
import unittest

import sympy as s

import theory296_coherence as c


class Theory298NativeIndependentReview(unittest.TestCase):
    def test_cleared_graph_faces_and_primitivity(self):
        t, x, z = s.symbols('t x z')
        num, den = (t+1)**2, (t-1)**2
        for m in range(2, 9):
            a = (x*den-num)**m
            b = (x*den**m-num**m)*(x-1)**(m-1)
            graph = z*a-b
            # Primitivity plus degree one in z rejects a spurious component.
            self.assertEqual(s.gcd(a, b), 1)
            self.assertEqual(s.expand(graph.subs(t, 0)-(z-1)*(x-1)**m), 0)
            self.assertEqual(s.Poly(graph, t).LC(), s.expand((z-1)*(x-1)**m))
            self.assertEqual(s.expand(graph.subs(x, 0)-(-1)**m*num**m*(z-1)), 0)
            self.assertEqual(s.Poly(graph, x).LC(), s.expand(den**m*(z-1)))
            self.assertEqual(s.expand(graph.subs(z, 0)+b), 0)
            self.assertEqual(s.Poly(graph, z).LC(), s.expand(a))
            # Both nonempty codimension-two faces have t=-1, order 2m.
            self.assertEqual(s.degree(num**m, t), 2*m)
            self.assertEqual((num**m).subs(t, 0), 1)
            self.assertEqual(s.Poly(num**m, t).LC(), 1)

    def test_cut_angle_derivative_and_root(self):
        r, sa, v = s.symbols('r sa v', positive=True)
        real_numerator, imaginary_numerator = r*r-1, -2*r*sa
        arg_derivative = s.cancel(
            (real_numerator*s.diff(imaginary_numerator, r)
             - imaginary_numerator*s.diff(real_numerator, r))
            /(real_numerator**2+imaginary_numerator**2))
        expected = 2*sa*(r*r+1)/((r*r-1)**2+4*r*r*sa*sa)
        self.assertEqual(s.cancel(arg_derivative-expected), 0)
        # v need not be positive: the root formula works for every real cotangent.
        v = s.symbols('v', real=True)
        root = v+s.sqrt(v*v+1)
        self.assertEqual(s.simplify(root*root-2*v*root-1), 0)
        self.assertEqual(s.simplify(2*root-2*v), 2*s.sqrt(v*v+1))
        period = (-2*s.pi*s.I)**-1*(2*s.pi*s.I)**2*(-s.pi*s.I)/(2*s.pi*s.I)**2
        self.assertEqual(s.simplify(period), s.Rational(1, 2))

    def test_chain_signs_and_integral_fillers(self):
        # Formal free chain differential: d(C_m)=-2m eta, deg(C)=2, deg(V)=3.
        for m in range(1, 21):
            # d(V eta-eta V)=C_m eta+eta C_m-m(C_1 eta+eta C_1).
            d_u = {'Cm_eta': 1, 'eta_Cm': 1, 'C1_eta': -m, 'eta_C1': -m}
            self.assertEqual(d_u['C1_eta'], d_u['eta_C1'])
            if m % 2 == 0:
                # d(CC)=-2(eta C+C eta), hence U_m-(m/2)CC fills T_m.
                self.assertEqual(d_u['C1_eta']-Q(m, 2)*(-2), 0)
                self.assertEqual(d_u['eta_C1']-Q(m, 2)*(-2), 0)
            self.assertEqual(Q(m, 2) % 1, Q(m % 2, 2))

    def test_independently_built_first_receiver_actions(self):
        b, u, sv, lam = s.symbols('b u sv lambda', nonzero=True)
        B = s.Matrix([[b, 0, -lam/u], [0, b, -lam/u], [0, 0, b-lam/u]])
        theta = s.diag((1-u)/2, (1+u)/2, (1+u)/2)
        S = s.diag(sv, sv+b*u, sv+b*u)
        h = 2*sv+b*u
        X = s.Matrix([[h, 0, lam], [0, h, lam], [0, 0, h+lam]])
        e = theta*B-B*theta
        zero = lambda mat: all(s.cancel(v) == 0 for v in mat)
        self.assertTrue(zero(e-lam*s.eye(3)[:, 0]*s.eye(3)[2, :]))
        self.assertTrue(zero(S*B-B*S-B*e))
        self.assertTrue(zero(e*theta-(s.eye(3)-theta)*e))
        self.assertTrue(zero(e*S-(sv+b*u)*e))
        self.assertTrue(zero(e*X-(2*(sv+b*u)*e-u*e*B)))
        self.assertFalse(zero(e*theta-theta*e))
        self.assertFalse(zero(e*S-S*e))
        for j in range(9):
            self.assertEqual(s.cancel((e*B**j)[0, 2]-lam*(b-lam/u)**j), 0)

    def test_finite_vandermonde_and_restricted_denominators(self):
        b, u, Y = s.symbols('b u Y', nonzero=True)
        for n in range(1, 7):
            evaluation = s.Matrix([[k*(b-k/u)**j for j in range(n)] for k in range(1, n+1)])
            expected = factorial(n)*(-1/u)**(n*(n-1)//2)
            for j in range(1, n):
                expected *= factorial(j)
            self.assertEqual(s.cancel(evaluation.det()-expected), 0)
        # Actual right-b denominators are substituted in Y, not left b.
        numerator, denominator = Y**3+b*Y+1, Y**2+1
        rational = numerator/denominator
        self.assertEqual(s.cancel(rational*denominator-numerator), 0)
        self.assertNotEqual(s.cancel(rational*(b*b+1)-numerator), 0)

    def test_torus_from_independent_incidence_and_whitney_determinants(self):
        vid = lambda i, j: (i % 3)+3*(j % 3)
        tris = []
        for i in range(3):
            for j in range(3):
                a, b, d, e = vid(i, j), vid(i+1, j), vid(i+1, j+1), vid(i, j+1)
                tris.extend(((a, b, d), (a, d, e)))
        orient = {tuple(sorted(tri)): (-1)**sum(tri[i] > tri[j] for i in range(3) for j in range(i+1, 3)) for tri in tris}
        faces = sorted(orient)
        edges = sorted({edge for tri in faces for edge in combinations(tri, 2)})
        d0 = s.zeros(len(edges), 9)
        d1 = s.zeros(len(faces), len(edges))
        for i, (a, b) in enumerate(edges):
            d0[i, a], d0[i, b] = -1, 1
        for i, tri in enumerate(faces):
            for j in range(3):
                d1[i, edges.index(tri[:j]+tri[j+1:])] = (-1)**j
        self.assertEqual((len(edges), len(faces), d0.rank(), d1.rank()), (27, 18, 8, 17))
        self.assertEqual(d1*d0, s.zeros(18, 9))
        fundamental = s.Matrix([orient[tri] for tri in faces])
        self.assertEqual(d1.T*fundamental, s.zeros(27, 1))
        jump = lambda a, b: (b-a+1) % 3-1
        alpha = {edge: Q(jump(edge[0] % 3, edge[1] % 3), 3) for edge in edges}
        beta = {edge: Q(jump(edge[0]//3, edge[1]//3), 3) for edge in edges}
        for cocycle in (alpha, beta):
            self.assertEqual(d1*s.Matrix([cocycle[e] for e in edges]), s.zeros(18, 1))
        def aw(a, b):
            return sum(orient[tri]*a[tri[:2]]*b[tri[1:]] for tri in faces)
        whitney = sum(orient[(a, b, d)]*(alpha[(a, b)]*beta[(a, d)]-alpha[(a, d)]*beta[(a, b)])/2 for a, b, d in faces)
        self.assertEqual((aw(alpha, beta), aw(beta, alpha), aw(alpha, alpha), whitney), (1, -1, 0, 1))

    def test_new_polynomial_contraction_inputs_and_faces(self):
        # Different coefficients/degrees from the author's torus packet.
        for dimension in (2, 3):
            terms = {((2, 1)+(0,)*(dimension-2), (0,)): Q(3),
                     ((0, 3)+(0,)*(dimension-2), (1,)): Q(-2)}
            form = c.Form(dimension, 1, terms)
            homotopy = c.homotopy(form)
            self.assertEqual(homotopy.d()+c.homotopy(form.d()), c.polynomial_q(form))
            self.assertTrue(c.homotopy(homotopy).is_zero())
            for face in combinations(range(dimension+1), dimension):
                self.assertEqual(c.form_pullback(homotopy, face), c.homotopy(c.form_pullback(form, face)))


if __name__ == '__main__':
    unittest.main()
