"""Run under the audited Python/Sage environment; finite quadratic guards."""
import json
import unittest
from sage.all import ZZ, QQ, matrix, vector
from theory257_adjudication import ROOT
from theory304_lattice import unpack_matrix
from theory305_lattice import even_overlattice


class DiscriminantTests(unittest.TestCase):
    def test_rank_one_short_and_nonshort(self):
        self.assertEqual(even_overlattice([[-24]], [1])['half_vector_square'], '-6')
        self.assertEqual(even_overlattice([[-56]], [1])['half_vector_square'], '-14')

    def test_nonisotropic_and_trivial_rejected(self):
        for B,v in (([[-12]], [1]), ([[-2]], [1]), ([[-24]], [2]), ([[2,1],[1,2]], [1,0])):
            with self.assertRaises(ValueError):
                even_overlattice(B,v)

    def test_full_exact_dual_form(self):
        old = json.loads((ROOT/'theory304-integral-lattice.json').read_text())
        new = json.loads((ROOT/'theory305-integral.json').read_text())
        B = matrix(ZZ, unpack_matrix(old['primitive_full_curve_lattice']['basis_gram']))
        C = matrix(ZZ, unpack_matrix(new['dual_form_numerator']))
        self.assertEqual(B*C, 64*matrix.identity(ZZ,175))
        U = matrix(ZZ, unpack_matrix(new['LLL_integral_change_of_basis']))
        R = matrix(ZZ, unpack_matrix(new['reduced_gram']))
        self.assertEqual(abs(U.det()), 1)
        self.assertEqual(U.transpose()*B*U, R)
        V = matrix(ZZ, unpack_matrix(new['two_torsion_half_vector_basis']))
        self.assertTrue(all(x%2 == 0 for x in (R*V.transpose()).list()))
        self.assertEqual(V*R*V.transpose(), matrix(ZZ,unpack_matrix(new['four_times_half_vector_pairing'])))

    def test_selected_overlattice_and_geometric_separator(self):
        old = json.loads((ROOT/'theory304-integral-lattice.json').read_text())
        new = json.loads((ROOT/'theory305-integral.json').read_text())
        B = matrix(ZZ, unpack_matrix(old['primitive_full_curve_lattice']['basis_gram']))
        row = new['selected_extension']
        v = vector(ZZ, row['twice_new_vector_original_coordinates'])
        self.assertTrue(any(x%2 for x in v))
        self.assertEqual(v*B*v, -32)
        Q = matrix(QQ, unpack_matrix(row['basis_numerator_over_two']))/2
        G = matrix(ZZ, unpack_matrix(row['gram']))
        self.assertEqual(Q*B*Q.transpose(), G)
        self.assertEqual(abs(G.det()), ZZ(2)**421)
        self.assertFalse(row['ambient_algebraic_realization'])

    def test_quadratic_representative_invariance(self):
        B = matrix(ZZ, [[-8,2],[2,-12]])
        D = B.inverse()
        for a in range(-2,3):
            x = vector(ZZ,[a,1]);z = vector(ZZ,[2,a])
            changed=x+B*z
            self.assertEqual((changed*D*changed-x*D*x)%2, 0)

    def test_bounded_not_exhaustive(self):
        new = json.loads((ROOT/'theory305-integral.json').read_text())
        self.assertEqual(new['bounded_search']['signed_lifts_examined'], 15129)
        for key in ('eight_saturation_proved','integral_NS_generation_proved','new_algebraic_cycle_constructed'):
            self.assertFalse(new[key])
        self.assertFalse(new['bounded_search']['all_isotropic_classes_enumerated'])


if __name__ == '__main__':
    unittest.main()
