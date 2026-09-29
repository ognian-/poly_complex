import unittest
from theory319_hyperkahler import fixture,receive_packet,tensors

class Hyperkahler(unittest.TestCase):
    def test_actual_tensors(self):self.assertTrue(tensors()['all_quaternion_metric_and_curvature_identities'])
    def test_integrable_not_flat(self):
        r=receive_packet(fixture());self.assertTrue(r['integrable_constant_Dolbeault_operator']);self.assertFalse(r['chosen_unitary_twist_is_flat'])
    def test_obstruction(self):
        r=receive_packet({**fixture(),'V':[['0','0'],['1','0']]})
        self.assertEqual(r['commutator'],[['1','0'],['0','-1']]);self.assertFalse(r['leading_tangent_has_second_order_extension'])
    def test_positive_flat(self):
        r=receive_packet({**fixture(),'U':[['1','0'],['0','2']],'V':[['3','0'],['0','4']]});self.assertTrue(r['chosen_unitary_twist_is_flat'])
    def test_chern_fixed(self):
        for V in [[['0','0'],['0','0']],[['1','0'],['0','1']]]:
            self.assertEqual(receive_packet({**fixture(),'V':V})['fixed_chern_character_coordinates'],['2','2','-2'])
    def test_guards(self):
        for d in [{'coefficient':'R'},{'receiver':'arbitraryHK'},{'projective':True},{'U':[[True,'0'],['0','0']]},{'V':[['2/2','0'],['0','1']]}]:
            with self.assertRaises(ValueError):receive_packet({**fixture(),**d})
if __name__=='__main__':unittest.main()
