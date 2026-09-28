import unittest
import theory299_native as n


class Native299Tests(unittest.TestCase):
    def test_actual_moved_product(self):
        for m in (1,2):
            for k in (1,2):
                self.assertTrue(n.staircase_face_audit(m,k)['admissible'])
        self.assertFalse(n.staircase_face_audit(stretch=1)['admissible'])
        self.assertFalse(n.staircase_face_audit(scale=2,stretch=1)['admissible'])

    def test_second_native_layer(self):
        data=n.second_conormal(3)
        self.assertEqual([r['lambda_degree'] for r in data['rows']],[2,3,4,5])
        self.assertFalse(data['whole_second_layer_spanned'])

    def test_higher_product_receiver(self):
        data=n.heisenberg_checks()
        self.assertEqual(data['differential_ranks'],[0,1,0])
        self.assertEqual(data['period_on_y_zero_xz_torus'],2)
        self.assertEqual(data['indeterminacy_in_invariant_model'],0)

    def test_bounds(self):
        for value in (0,-1,True,1.5):
            with self.assertRaises(ValueError): n.second_conormal(value)
            with self.assertRaises(ValueError): n.staircase_face_audit(value)


if __name__=='__main__': unittest.main()
