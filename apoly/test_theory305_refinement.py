import unittest
import sympy as s
from theory305_refinement import metric_refine, schur, load_k7, k7_client, positive_definite


class MetricRefinementTests(unittest.TestCase):
    def test_actual_incidence_not_unsigned(self):
        A, B, _ = load_k7()
        self.assertEqual(A*B, s.zeros(120, 1))
        self.assertNotEqual(A.applyfunc(abs)*B, s.zeros(120, 1))

    def test_boundary_harmonic_metric(self):
        result = k7_client(False, False, False)
        self.assertEqual(result['Betti4'], 1)
        self.assertEqual(result['pulled_back_metric'], [['20']])
        self.assertEqual(result['dimensions']['retained'], 1)

    def test_native_filler_weight(self):
        result = k7_client(True, False, False)
        self.assertEqual(result['Betti4'], 0)
        self.assertEqual(result['retained_generalized_trace'], '20')
        self.assertNotEqual(result['original_generalized_trace'], '20')

    def test_nonuniform_weight(self):
        self.assertEqual(k7_client(True, True, False)['retained_generalized_trace'], '210')

    def test_genuine_coupling(self):
        result = k7_client(False, False, True)
        self.assertGreater(result['coupling_rank'], 0)

    def test_arbitrary_small_chain_reconstruction(self):
        A = s.Matrix([[1, 1, 0], [0, 0, 0]])
        B = s.Matrix([[-1], [1], [0]])
        packet = metric_refine(A, B, s.diag(2, 3, 5), s.diag(3, 4), s.Matrix([[7]]), [0], [0])
        self.assertTrue(positive_definite(packet['Ge']))
        self.assertEqual(packet['E']*packet['reduction']['reduced_up'], B)
        self.assertEqual(packet['K'].rank(), 2)

    def test_eliminated_pencil_root_need_not_be_full_eigenvalue(self):
        A=s.Matrix([[1,1,0],[0,1,1]])
        B=s.Matrix([[1],[-1],[1]])
        G=s.Matrix([[2,1,0],[1,3,0],[0,0,4]])
        packet=metric_refine(A,B,G,s.diag(2,3),s.Matrix([[5]]),[0],[0])
        x=s.Symbol('x')
        D=packet['Ktt']+x*packet['Gt']
        self.assertEqual(D,s.Matrix([[52*x/5+s.Rational(539,25)]]))
        pole=-s.Rational(539,260)
        self.assertEqual(D.subs(x,pole).det(),0)
        self.assertEqual((packet['K']+pole*G).det(),s.Rational(3920,2197))
        effective=(packet['Kee']+x*packet['Ge']
                   -packet['Ket']*D.inv()*packet['Ket'].T)
        identity=((packet['K']+x*G).det()*packet['F'].det()**2
                  -D.det()*effective.det())
        self.assertEqual(s.cancel(identity),0)
        # Only the cleared identity extends to the representation pole;
        # the eliminated inverse itself is undefined there.
        for z in (s.Rational(1,7),s.Rational(5,3)):
            se,d=schur(packet,z)
            load=s.Matrix([[2],[-3]])
            xe=se.inv()*load
            xt=-d.inv()*packet['Ket'].T*xe
            self.assertEqual((packet['K']+z*G)*(packet['E']*xe+packet['T']*xt),
                             packet['F'].T.inv()*load.col_join(s.zeros(1,1)))

    def test_metric_and_chain_guards(self):
        A = s.Matrix([[1, 0]])
        B = s.zeros(2, 0)
        for G in (s.diag(1, 0), s.diag(1, -1), s.Matrix([[1, 1], [0, 1]])):
            with self.assertRaises(ValueError):
                metric_refine(A, B, G, s.eye(1), s.eye(0), [], [])
        with self.assertRaises(ValueError):
            metric_refine(A, s.Matrix([[1], [0]]), s.eye(2), s.eye(1), s.eye(1), [], [])

    def test_resolvent_scope(self):
        packet = metric_refine(s.Matrix([[1, 0]]), s.zeros(2, 0), s.eye(2), s.eye(1), s.eye(0), [], [])
        with self.assertRaises(ValueError):
            schur(packet, -1)
        for bad in (True, 0.5):
            with self.assertRaises(ValueError):
                schur(packet, bad)
        with self.assertRaises(ValueError):
            k7_client(1, False, False)


if __name__ == '__main__':
    unittest.main()
