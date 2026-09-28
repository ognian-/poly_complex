import unittest,json
from unittest.mock import patch
from theory257_adjudication import ROOT
from theory311_services import cycle,minimum,ports,boundary,verify
from theory311_probe import fixtures
class InterfaceTest(unittest.TestCase):
    def test_four_supplied(self):
        for f,row in zip((cycle,minimum,ports,boundary),fixtures()):self.assertEqual(f(row[4])['status'],'constructed')
    def test_receiver_coefficient(self):
        for f,row in zip((cycle,minimum,ports,boundary),fixtures()):
            for key,v in [('receiver','wrong'),('coefficient','R')]:
                with self.assertRaises(ValueError):f({**row[4],key:v})
    def test_literal_types(self):
        rows=fixtures()
        for f,i,k,v in [(cycle,0,'beta',[True,2,1,4]),(minimum,1,'parity_hex',False),(ports,2,'ports',[[0.0]*21]),(boundary,3,'root_index',True)]:
            with self.assertRaises(ValueError):f({**rows[i][4],k:v})
    def test_scope_hostiles(self):
        with self.assertRaises(ValueError):cycle({**fixtures()[0][4],'left':'f+'})
        with self.assertRaises(ValueError):minimum({**fixtures()[1][4],'parity_hex':'0x1'})
        with self.assertRaises(ValueError):boundary({**fixtures()[3][4],'root_index':5})
    def test_warm_dependency_change(self):
        import theory311_services as service
        verify();actual=service.file_sha
        with patch.object(service,'file_sha',side_effect=lambda p:'changed' if str(p).endswith('theory307_integral.py') else actual(p)):
            with self.assertRaises(ValueError):verify()
    def test_dual_ports_not_assumed_integral_states(self):
        v={**fixtures()[2][4],'case':'native_scaled_metric','ports':[[int(j==1) for j in range(21)]]}
        r=ports(v);self.assertFalse(r['ports'][0]['native_integral_state']);self.assertIsNone(r['ports'][0]['native_gluing_labels'])
    def test_nontrivial_boundary_root(self):
        r=boundary({**fixtures()[3][4],'root_index':3})
        self.assertNotIn('quartic_coefficients',r)
        self.assertEqual(r['native_quartic_coefficient_zeta_pairs'],[[1,0],[5,1],[10,2],[10,3],[5,4]])
        self.assertEqual(r['scaling_from_normalized_to_native'],{'u':'zeta*t','w':'zeta^2*v'})
        self.assertEqual(r['normalization_recipe']['v'],'2*p_b*Q')
    def test_registered_minimum_eight(self):
        p=json.loads((ROOT/'theory311-residual.json').read_text())
        row=next(x for x in p['orbits'] if x['minimum']==8)['orbit'][0]
        r=minimum({**fixtures()[1][4],'parity_hex':row['full_parity_hex']})
        self.assertEqual(r['minimum'],8)
if __name__=='__main__':unittest.main()
