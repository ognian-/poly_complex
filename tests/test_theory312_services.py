import sys
from pathlib import Path
import unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'apoly'))
import theory312_services as s
from theory312_probe import fixtures

class Services(unittest.TestCase):
    def test_supplied_constructions(self):
        for fn,row in zip((s.square,s.interchange,s.fold,s.graph,s.integral),fixtures()):
            self.assertEqual(fn(row[4])['status'],'constructed')

    def test_receiver_and_coefficients(self):
        for fn,row in zip((s.square,s.interchange,s.fold,s.graph,s.integral),fixtures()):
            for key,value in [('receiver','wrong'),('coefficient','R')]:
                with self.assertRaises(ValueError): fn({**row[4],key:value})

    def test_no_strictness_from_associative_cohomology_alone(self):
        r=s.fold({**fixtures()[2][4],'case':'Heisenberg-times-circle'})
        self.assertFalse(r['all_higher_transfer_vanish_by_proved_criterion'])
        self.assertFalse(r['full_ternary_obstruction']['zero_in_full_affine_obstruction_set'])

    def test_geometric_hypotheses(self):
        with self.assertRaises(ValueError):s.square({**fixtures()[0][4],'endpoints':[1,1,2,3]})
        with self.assertRaises(ValueError):s.graph({**fixtures()[3][4],'map':'same-j'})
        with self.assertRaises(ValueError):s.graph({**fixtures()[3][4],'beta':[2,2,2,2]})

    def test_declared_parameters_not_arbitrary_inputs(self):
        with self.assertRaises(ValueError):s.fold({**fixtures()[2][4],'case':'arbitrary-DGA'})
        with self.assertRaises(ValueError):s.integral({**fixtures()[4][4],'matrix':[[1]]})
        with self.assertRaises(ValueError):s.interchange({**fixtures()[1][4],'unit':False})

    def test_warm_dependency_attack(self):
        s.verify();real=s.file_sha
        with patch.object(s,'file_sha',side_effect=lambda p:'tampered' if str(p).endswith('theory312_rank_laws.py') else real(p)):
            with self.assertRaises(ValueError):s.verify()

if __name__=='__main__':unittest.main()
