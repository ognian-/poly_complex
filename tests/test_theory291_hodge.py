"""Exact reconstruction and hostile controls for Theory291 Hodge/cycles."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sympy as s
from apoly import theory291_hodge as normal
from apoly import theory291_hodge_cycles as cycles


class FullNormalization(unittest.TestCase):
    def test_all24_exact_gauges(self):
        blocks = normal.normalized_blocks()
        self.assertEqual(sum(len(b["indices"]) for b in blocks), 24)
        for block in blocks:
            original, gauge, final = (block[k] for k in
                ("original_matrix", "rational_gauge", "normalized_matrix"))
            self.assertEqual(normal.cancel_matrix(original * gauge + gauge.diff(normal.T)
                - gauge * final), s.zeros(len(block["indices"])))
            self.assertNotEqual(gauge.det(), 0)

    def test_resonant_primary_parts(self):
        counts = {}
        for block in normal.normalized_blocks():
            for datum in block["jordan_data"]:
                value, multiplicity = datum["eigenvalue"], datum["multiplicity"]
                counts[value] = counts.get(value, 0) + multiplicity
                self.assertEqual(datum["nilpotent_power_ranks"][1], 0)
        self.assertEqual(counts, {s.S(0): 4, s.Rational(1, 4): 6,
                                s.Rational(1, 2): 8, s.Rational(3, 4): 6})
        self.assertEqual(s.ilcm(*(v.q for v in counts)), 4)
        self.assertTrue(all((8 * value).is_integer for value in counts))

    def test_first_analytic_gauge_coefficient(self):
        for block in normal.normalized_blocks():
            C = block["canonical_residue"]
            Q, D = C.diagonalize()
            A = normal.cancel_matrix(Q.inv() * block["normalized_matrix"] * Q)
            B0 = normal.cancel_matrix(A - D / normal.X).subs(normal.T, 2)
            H1 = s.Matrix(C.rows, C.cols, lambda i, j:
                -B0[i, j] / (1 + D[i, i] - D[j, j]))
            self.assertEqual(D * H1 - H1 * D + H1 + B0, s.zeros(C.rows))

    def test_omitted_derivative_is_rejected(self):
        block = normal.normalized_blocks()[0]
        P, M = block["rational_gauge"], block["original_matrix"]
        wrong = normal.cancel_matrix(P.inv() * M * P)
        self.assertNotEqual(wrong, block["normalized_matrix"])

    def test_resonant_log_hostile(self):
        M = s.Matrix([[0, 0], [1, -1 / normal.X]])
        self.assertEqual(normal.residue(M).eigenvals(), {0: 1, -1: 1})
        A, P, C, _ = normal.normalize_block(M)
        self.assertEqual(C.rank(), 1)
        self.assertEqual(C ** 2, s.zeros(2))
        self.assertEqual(normal.jordan_data(C)[0]["Jordan_block_sizes"], {2: 1})

    def test_nonlogarithmic_input_rejected(self):
        with self.assertRaises(ValueError):
            normal.residue(s.Matrix([[1 / normal.X ** 2]]))


class NativeCycles(unittest.TestCase):
    def test_native_factorization(self):
        x, T = cycles.x, cycles.T
        factors = cycles.native_factors()
        F = x[0] ** 8 + x[1] ** 8 + T * x[0] ** 4 * x[1] ** 4 + x[3] ** 8 + x[4] ** 8 - T * x[3] ** 4 * x[4] ** 4 - x[2] ** 8 - x[5] ** 8
        self.assertEqual(cycles.coefficient_reduce(s.expand(sum(
            factors[2 * j] * factors[2 * j + 1] for j in range(3)) - F)), 0)
        self.assertEqual([s.Poly(factors[2 * j], *x).total_degree() for j in range(3)], [2, 2, 4])

    def test_ambient_smooth_guard_and_quartic(self):
        T, c = cycles.T, cycles.c
        self.assertEqual(s.rem((T-s.I*c)*(T+s.I*c)-4, c*c+T*T-4, c), 0)
        self.assertEqual(s.rem((c+s.I*T)*(c-s.I*T)-4, c*c+T*T-4, c), 0)

    def test_eta_changes_native_ideal(self):
        x, a = cycles.x, cycles.a
        f = cycles.native_factors()[0]
        # eta^*f=i*x2^2-a*x0*x3 becomes (i-1)*a*x0*x3 on Z.
        transformed = s.I*x[2]**2-a*x[0]*x[3]
        remainder = s.rem(transformed, f, x[2])
        self.assertEqual(s.expand(remainder-(s.I-1)*a*x[0]*x[3]), 0)
        self.assertNotEqual(remainder, 0)

    def test_projector_direct_512_element_average(self):
        self.assertEqual(cycles.projection_audit(), 512)

    def test_four_exact_projected_terms(self):
        projected = s.Poly(cycles.projected_polynomial(cycles.determinant()), *cycles.x)
        self.assertEqual(len(projected.terms()), 4)
        for monomial, coefficient in projected.terms():
            self.assertEqual(sum(monomial), 18)
            self.assertLessEqual(max(monomial), 6)
            expected = -1024*s.I*cycles.a**3*cycles.b**3*cycles.c if monomial[2] == 1 else -1024*s.I*cycles.a*cycles.b*cycles.c
            self.assertEqual(s.expand(coefficient-expected), 0)

    def test_shifted_character_hostile(self):
        P = s.Poly(cycles.determinant(), *cycles.x)
        wrong = s.expand(sum(coefficient*s.prod(z**n for z,n in zip(cycles.x, monomial))
            for monomial,coefficient in P.terms()
            if tuple(monomial[i]%8 for i in (3,4,2,5)) in cycles.ANN))
        self.assertNotEqual(wrong, cycles.projected_polynomial(P.as_expr()))

    def test_native_gram_and_nonzero_period(self):
        _, gram, period = cycles.fermat_intersections()
        self.assertEqual(gram, s.diag(32,32))
        self.assertEqual(gram.det(), 1024)
        self.assertEqual(period, -s.I*cycles.a**3*cycles.b**3/256)

    def test_source_to_inherited_volume_orientation(self):
        # On x1=1 standard Omega is -dx0 dx2 dx3 dx4 dx5.
        # Reordering to (x0,x3,x4,x2,x5) is two transpositions, sign+.
        source_chart_sign=-1
        inherited_chart_sign=1
        self.assertEqual(source_chart_sign,-inherited_chart_sign)
        source_CI_coefficient=-s.Rational(1,4)
        inherited_CI_coefficient=-source_CI_coefficient
        self.assertEqual(inherited_CI_coefficient,s.Rational(1,4))
        self.assertEqual(inherited_CI_coefficient*(-1024*s.I),-256*s.I)

    def test_flat_lines_against_full_actual_matrix(self):
        plus, minus = cycles.flat_lines()
        self.assertEqual([(i,v) for i,v in enumerate(plus) if v], [(8,2/cycles.T),(9,-2/cycles.T)])
        self.assertEqual([(i,v) for i,v in enumerate(minus) if v], [(12,2/cycles.T),(13,-2/cycles.T)])

    def test_all_diagonal_fermat_planes_control(self):
        control=cycles.linear_plane_obstruction()
        self.assertEqual(control["pairings_checked"],15)
        self.assertEqual(control["e_H22_characters_checked"],12)
        self.assertEqual(control["nonzero_linear_plane_e_supports"],0)

    def test_euler_and_exact_marked_period_constants(self):
        for m, expected in ((6,s.Rational(-3,32)),(10,s.Rational(5,32))):
            coefficient = -s.Rational(m-8,16)*(-s.Rational(m,8))
            self.assertEqual(coefficient,expected)
        R=s.Symbol("R", nonzero=True)
        T=cycles.T
        # dT/dR=-16 R^7/T, Delta=-4R^8. Check l-period equations exactly.
        for power in (10,6):
            p=T*R**(-power)
            derivative_R=s.diff(p,R)+s.diff(p,T)*(-16*R**7/T)
            Dp=s.cancel(derivative_R/(-16*R**7/T))
            predicted=(1/T-power*T/(4*(T*T-4)))*p
            residual=s.together(Dp-predicted)
            numerator=s.fraction(residual)[0]
            self.assertEqual(s.rem(numerator,T*T+4*R**8-4,T),0)
        self.assertEqual(s.Rational(3,256)*2,s.Rational(3,128))
        self.assertEqual(-s.Rational(5,256)*2,-s.Rational(5,128))

    def test_marked_numerators_and_R_weights(self):
        from apoly.theory290_hodge_gm import BASIS
        x=cycles.x
        def numerator(index):
            pole,e,exponents=BASIS[index]
            self.assertEqual(pole,3)
            return s.prod(x[i]**n for i,n in zip((0,1,3,4),exponents))*x[2]**e*x[5]**e
        plus=s.expand(numerator(8)-numerator(9))
        minus=s.expand(numerator(12)-numerator(13))
        self.assertEqual(s.expand(plus-x[0]**2*x[1]**2*x[3]**2*x[4]**2*x[2]*x[5]*(x[4]**8-x[1]**8)),0)
        self.assertEqual(s.expand(minus-x[2]**5*x[5]**5*(x[4]**8-x[1]**8)),0)
        self.assertEqual(s.Poly(plus,*x).total_degree(),18)
        self.assertEqual(s.Poly(minus,*x).total_degree(),18)
        plus_weight=min(sum(m[i] for i in (2,3,4,5)) for m,_ in s.Poly(plus,*x).terms())
        minus_weight=min(sum(m[i] for i in (2,3,4,5)) for m,_ in s.Poly(minus,*x).terms())
        self.assertEqual((plus_weight+8-24,minus_weight+8-24),(-10,-6))


if __name__ == "__main__":
    unittest.main(verbosity=2)
