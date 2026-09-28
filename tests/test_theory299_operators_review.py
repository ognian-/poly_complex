"""Independent reconstruction of Theory299 operator/metric proof kernels.

No submitted Theory299 implementation is imported. These tests certify
finite identities only, not source-global constructibility claims.
"""
import unittest

import sympy as s


class Theory299OperatorReview(unittest.TestCase):
    def test_triangle_from_actual_affine_gradient(self):
        p, h = s.symbols("p h", real=True, positive=True)
        apex, left, right = s.symbols("fa fl fr", real=True)
        gx = right-left
        gy = (apex-left-p*gx)/h
        energy = s.expand(h*(gx*gx+gy*gy)/2)
        nodes = s.Matrix([apex, left, right])
        gram = s.hessian(energy, nodes)/2
        normal, tangent = s.Matrix([1, p-1, -p]), s.Matrix([0, -1, 1])
        expected = normal*normal.T/(2*h)+h*tangent*tangent.T/2
        self.assertEqual(s.simplify(gram-expected), s.zeros(3))
        self.assertEqual(gram*s.ones(3, 1), s.zeros(3, 1))
        self.assertEqual(s.factor(gram[:2, :2].det()), s.Rational(1, 4))

    def test_glued_static_square_completion(self):
        p, q = s.symbols("p q", real=True)
        h, k = s.symbols("h k", positive=True)
        a, b, left, right = s.symbols("a b l r", real=True)
        energy = ((a-(1-p)*left-p*right)**2/(2*h)
                  +(b-(1-q)*left-q*right)**2/(2*k)
                  +(h+k)*(right-left)**2/2)
        minimizing = {a: (1-p)*left+p*right, b: (1-q)*left+q*right}
        self.assertEqual(s.expand(energy.subs(minimizing)-(h+k)*(right-left)**2/2), 0)
        self.assertEqual(s.diff(energy, a, b), 0)

    def test_frequency_residue_recovers_addressed_single_apex(self):
        p = s.symbols("p", real=True)
        h = s.symbols("h", positive=True)
        A = 1/(2*h)
        B = -A*s.Matrix([[1-p, p]])
        residue = B.T*B
        recovered_B = -(residue*s.ones(2, 1)).T/A
        self.assertEqual(s.simplify(recovered_B-B), s.zeros(1, 2))
        self.assertEqual(s.simplify(-recovered_B[1]/A-p), 0)
        self.assertEqual(s.simplify((s.ones(1, 2)*residue*s.ones(2, 1))[0]-A*A), 0)
        # Nonzero residue precludes pole cancellation on h>0.
        self.assertTrue(A.is_positive)

    def test_native_cellular_weights_are_addressed_constant_terms(self):
        # Independent boundary construction on the actual 012/123 complex.
        edges = ((0, 1), (0, 2), (1, 2), (1, 3), (2, 3))
        d1 = s.zeros(4, 5)
        for j, (a, b) in enumerate(edges):
            d1[a, j], d1[b, j] = -1, 1
        d2 = s.Matrix([[1, 0], [-1, 0], [1, 1], [0, -1], [0, 1]])
        self.assertEqual(d1*d2, s.zeros(4, 2))
        w1, w2 = s.symbols("w1 w2", positive=True)
        laplacian = d1.T*d1+d2*s.diag(w1, w2)*d2.T
        kept = laplacian.extract([0, 3, 4], [0, 3, 4])
        self.assertEqual(kept[0, 0], 2+w1)
        self.assertEqual(kept[1, 1], 2+w2)

    def test_image_invariance_does_not_imply_original_equivariance(self):
        X, Z = s.Matrix([[0, 1], [1, 0]]), s.diag(1, -1)
        identity = s.eye(2)
        conjugate = lambda a: Z*a*Z
        # Endpoint frame T(a)=Xa fills the entire first matrix block.
        self.assertEqual(conjugate(X*identity), -X)
        self.assertEqual(X*conjugate(identity), X)
        self.assertNotEqual(conjugate(X*identity), X*conjugate(identity))
        a = s.diag(1, 0)
        self.assertEqual(a*a.T-a.T*a, s.zeros(2))
        self.assertEqual(X*a*a.T*X-a.T*a, s.diag(-1, 1))

    def test_interior_frame_fails_full_image_invariance(self):
        X, Z = s.Matrix([[0, 1], [1, 0]]), s.diag(1, -1)
        c, d = s.Rational(3, 5)*X, s.Rational(4, 5)*Z
        self.assertEqual(c.T*c+d.T*d, s.eye(2))
        # Image coordinates after simultaneous Z conjugation would force
        # two incompatible preimages, so failure is constructive.
        self.assertEqual(c.inv()*(Z*c*Z), -s.eye(2))
        self.assertEqual(d.inv()*(Z*d*Z), s.eye(2))
        self.assertNotEqual(c*d.T, s.trace(c*d.T)*s.eye(2)/2)

    def test_moving_projection_transport_identity(self):
        t = s.symbols("t", real=True)
        T = s.Matrix([(1-t*t)/(1+t*t), 2*t/(1+t*t)])
        P = T*T.T
        dP = P.diff(t)
        K = dP*P-P*dP
        self.assertEqual(s.simplify(T.T*T), s.ones(1, 1))
        self.assertEqual(s.simplify(K+K.T), s.zeros(2))
        self.assertEqual(s.simplify(K*P-P*K-dP), s.zeros(2))

    def test_stop_jacobian_after_elimination_not_arbitrary_pose(self):
        # Independent low-complexity generic specialization retains s and
        # demonstrates the necessary off-stop derivative correction.
        t, X, Y = s.symbols("t X Y", real=True)
        R, rho, a, b = s.Rational(2, 3), s.Rational(3, 2), s.Rational(1, 7), -s.Rational(2, 5)
        u, v = t-s.Rational(1, 2), t+s.Rational(1, 2)
        q = u*v+R*R
        A, B = u*u+R*R+a, v*v+R*R+b
        F = s.Matrix([A-2*rho*(u*X-R*Y), B-2*rho*(R*X+v*Y), X*X+Y*Y-1])
        xi, yi = (v*A+R*B)/(2*rho*q), (-R*A+u*B)/(2*rho*q)
        phi = s.expand((A*A*(v*v+R*R)+B*B*(u*u+R*R)+2*R*A*B-4*rho*rho*q*q)/2)
        actual = F.jacobian([X, Y, t]).det().subs({X: xi, Y: yi})
        expected = 2*s.diff(phi, t)/q-4*phi*s.diff(q, t)/(q*q)
        self.assertEqual(s.factor(actual-expected), 0)
        self.assertNotEqual(s.factor(actual-2*s.diff(phi, t)/q), 0)
        self.assertEqual(s.factor(xi*xi+yi*yi-1-phi/(2*rho*rho*q*q)), 0)

    def test_original_circle_constraints_have_same_stop_rank(self):
        u, v, R, rho, a, b, X, Y = s.symbols("u v R rho a b X Y", real=True)
        F3 = X*X+Y*Y-1
        first = (u*X-R*Y-rho)**2+(u*Y+R*X)**2-(rho*rho-a)
        second = (v*X-R*Y)**2+(v*Y+R*X-rho)**2-(rho*rho-b)
        F1 = u*u+R*R+a-2*rho*(u*X-R*Y)
        F2 = v*v+R*R+b-2*rho*(R*X+v*Y)
        self.assertEqual(s.expand(first-F1-(u*u+R*R)*F3), 0)
        self.assertEqual(s.expand(second-F2-(v*v+R*R)*F3), 0)

    def test_singular_chart_has_both_real_and_extraneous_roots(self):
        X, Y = s.symbols("X Y", real=True)
        self.assertEqual(s.solve([X+Y+1, X*X+Y*Y-1], [X, Y]), [(-1, 0), (0, -1)])
        self.assertGreater(s.Rational(37, 25)**2/2, 1)
        self.assertEqual(s.Rational(1, 4)-s.Rational(6, 25), s.Rational(1, 100))
        self.assertEqual(s.Rational(1, 4)+s.Rational(31, 25), s.Rational(149, 100))

    def test_isolated_collision_has_quartic_energy_along_zero_mode(self):
        t, X, Y, epsilon = s.symbols("t X Y epsilon", real=True)
        u, v, R = t-s.Rational(1, 2), t+s.Rational(1, 2), s.Rational(1, 2)
        F = s.Matrix([u*u+R*R+s.Rational(1, 2)-2*(u*X-R*Y),
                      v*v+R*R-s.Rational(3, 2)-2*(R*X+v*Y), X*X+Y*Y-1])
        J = F.jacobian([X, Y, t]).subs({X: 1, Y: 0, t: 1})
        self.assertEqual(J.rank(), 2)
        self.assertEqual(J*s.Matrix([0, 1, 1]), s.zeros(3, 1))
        along = F.subs({X: 1, Y: epsilon, t: 1+epsilon}).applyfunc(s.expand)
        self.assertEqual(along, s.Matrix([epsilon**2, -epsilon**2, epsilon**2]))
        self.assertEqual(s.expand((along.T*along)[0]/2), 3*epsilon**4/2)

    def test_quintic_preparation_cubic_from_newton_sums(self):
        p, q, r, c, sigma = s.symbols("p q r c sigma")
        sums = {0: 5, 1: 0, 2: -2*p, 3: -3*q, 4: 2*p*p-4*r,
                5: 5*p*q-5*c, 6: -2*p**3+6*p*r+3*q*q}
        x = s.symbols("x")
        transform_cube = s.Poly((x*x+sigma*x+2*p/5)**3, x)
        trace = s.expand(sum(transform_cube.nth(k)*sums[k] for k in range(7)))
        proposed = (25*q*sigma**3+(100*r-30*p*p)*sigma*sigma
                    +(125*c-65*p*q)*sigma+2*p**3-10*p*r-25*q*q)
        self.assertEqual(s.expand(trace+3*proposed/25), 0)
        self.assertEqual(s.discriminant(proposed.subs({p: 1, q: 0, r: s.Rational(1, 4), c: s.Rational(1, 100)}), sigma), -s.Rational(135, 16))

    def test_quintic_sample_eliminated_directly_from_circles(self):
        z, h = s.symbols("z h", real=True)
        R, U, V, X0 = s.Rational(1, 2), s.Rational(1, 2), -s.Rational(1, 4), -s.Rational(16, 25)
        n = s.Matrix([-2*z, 1-z*z])/(1+z*z)
        v = s.Matrix([1-z*z, 2*z])/(1+z*z)
        self.assertEqual(s.factor(v.dot(v)-1), 0)
        first_mark, second_mark = R*n+h*v, R*n+(h+1)*v
        first_center, second_center = s.Matrix([X0+U, -R]), s.Matrix([X0+1+V, -R])
        first = s.factor((first_mark-first_center).dot(first_mark-first_center)-U*U-4*R*R)
        second = s.factor((second_mark-second_center).dot(second_mark-second_center)-V*V-4*R*R)
        difference = s.factor(second-first)
        root_h = s.factor(-difference.subs(h, 0)/s.diff(difference, h))
        self.assertEqual(s.factor(root_h+(70*z*z+125*z+48)/(25*(5*z*z+3))), 0)
        residual = s.factor(first.subs(h, root_h))
        numerator = s.fraction(residual)[0]
        poly = s.Poly(s.cancel(numerator/z), z).monic().as_expr()
        expected = z**5+s.Rational(1199, 475)*z**3+s.Rational(7484, 11875)*z-s.Rational(24, 475)
        self.assertEqual(s.expand(poly-expected), 0)


if __name__ == "__main__":
    unittest.main()
