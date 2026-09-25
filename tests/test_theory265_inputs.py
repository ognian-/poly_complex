import sys
from pathlib import Path
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'apoly'))
from theory265_inputs import make_sufficient_statistic,check_restricted_fold

def fixture():
    c={'carrier_id':'square','support_ids':['00','01','10','11']}
    return ({**c,'masses':[1,2,3,6],'features':[[0,0],[0,1],[1,0],[1,1]]},
            {**c,'columns':[[1,0]]})

class InputTests(unittest.TestCase):
    def test_constructs_missing_partition(self):
        m,c=fixture();r=make_sufficient_statistic(m,c)
        self.assertEqual(r['statistic']['labels'],['feature-class:0']*2+['feature-class:1']*2)
        self.assertTrue(check_restricted_fold(m,r['statistic'],c)['lossless'])
        self.assertEqual(check_restricted_fold(m,r['statistic'],c)['ambient_loss_rank'],1)
    def test_identity_parameter(self):
        m,c=fixture();c['columns']=[[1,0],[0,1]]
        self.assertEqual(make_sufficient_statistic(m,c)['class_count'],4)
    def test_zero_parameter(self):
        m,c=fixture();c['columns']=[[0,0]]
        self.assertEqual(make_sufficient_statistic(m,c)['class_count'],1)
    def test_nonminimal_given_statistic(self):
        m,c=fixture();s={k:m[k] for k in ('carrier_id','support_ids')};s['labels']=[0,1,2,3]
        self.assertTrue(check_restricted_fold(m,s,c)['lossless'])
    def test_coarser_loses_information(self):
        m,c=fixture();s={k:m[k] for k in ('carrier_id','support_ids')};s['labels']=[0]*4
        self.assertFalse(check_restricted_fold(m,s,c)['lossless'])
    def test_guards(self):
        for kind in ('order','carrier','mass','float','dimension'):
            m,c=fixture()
            if kind=='order':c['support_ids']=list(reversed(c['support_ids']))
            if kind=='carrier':c['carrier_id']='foreign'
            if kind=='mass':m['masses'][0]=0
            if kind=='float':c['columns']=[[0.5,0]]
            if kind=='dimension':c['columns']=[[1]]
            with self.assertRaises(ValueError):make_sufficient_statistic(m,c)

if __name__=='__main__':unittest.main()
