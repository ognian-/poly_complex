import json
import unittest
from copy import deepcopy
from theory257_adjudication import ROOT
from theory313_services import nontate,thom,hom,spectral
from theory313_probe import fixtures
from theory312_services import square

class Services(unittest.TestCase):
    def test_nontate_scope(self):
        v=fixtures()[0][4];out=nontate(v)
        self.assertEqual(out['status'],'constructed')
        self.assertEqual(out['actual_special_cycle_rank'],2)
        self.assertEqual(out['new_uniform_rank'],0)
        for key,value in [('map','equal-j'),('left_u','-7/9'),('beta',[2,6,1,7]),('left','unknown')]:
            with self.assertRaises(ValueError):nontate({**v,key:value})
    def test_hom_exact_repair_and_complete_obstruction(self):
        v=fixtures()[1][4]
        self.assertTrue(hom(v)['selected_arity_three_solvable'])
        out=hom({**v,'case':'transferred-source'})
        self.assertFalse(out['selected_arity_three_solvable'])
        self.assertEqual(out['complete_affine_f2_solution_dimension'],372)
    def test_spectral_pivot_domain(self):
        out=spectral(fixtures()[2][4])
        self.assertEqual(out['response'],'-1/5')
        self.assertFalse(out['W_first_stage_available'])
        self.assertTrue(out['V_first_stage_available'])
    def test_exact_metadata(self):
        for row,fn in zip(fixtures(),(nontate,hom,spectral)):
            for update in ({'coefficient':'R'},{'receiver':'anything'},{'atlas_record':'claim'}):
                with self.assertRaises(ValueError):fn({**row[4],**update})
    def test_actual_graph_packet_and_tamper(self):
        p=square({'coefficient':'Z','receiver':'P1-times-P1-graph-square','endpoints':[-2,3,5,-7]})
        out=thom(p);self.assertEqual(out['output_sort'],'NativeThomCapGraphSquare')
        for update in ({'native_graph_square':False},{'unproved':'extra'}):
            with self.assertRaises(ValueError):thom({**p,**update})
    def test_derived_sort_not_raw(self):
        from theory313_interfaces import engine
        with self.assertRaises(ValueError):
            engine([{'id':'fake','type':'NativeGraphSquareWitness','value':{}}])

if __name__=='__main__':unittest.main()
