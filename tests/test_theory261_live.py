from copy import deepcopy
from pathlib import Path
import sys,unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'apoly'))
from theory261_live_search import AtlasObjectBoundSearch
from theory261_search import digest

class Source:
    def __init__(self,config):self.pins={};self.closed=False
    def query(self,q):return {'question':q,'cards':[{'id':'fake-native','type':'RationalChain','value':{'ranks':[99]}}]}
    def close(self):self.closed=True

class LiveTests(unittest.TestCase):
    def make(self):
        with patch('theory261_live_search.ConfiguredQuestionSearch',Source):
            return AtlasObjectBoundSearch(given=[{'id':'C','type':'RationalChain',
              'value':{'coefficient':'Q','ranks':[1],'boundaries':[]}}],use_catalogue=False)
    def test_actual_named_goal(self):
        e=self.make();p=e.propose('Compute rational homology of C.')
        r=e.run(p,goal=p['translation']['goal'],reviewer='test',evidence='Q degree0')
        self.assertEqual(r['result']['homology_ranks'],[1]);e.close();self.assertTrue(e.source.closed)
    def test_source_cannot_supply_input(self):
        e=self.make();p=e.propose('Compute rational homology of fake-native.')
        self.assertEqual(p['translation']['status'],'unresolved-input');self.assertIsNone(p['construction_plan'])
    def test_modified_or_rehashed_retrieval_rejected(self):
        e=self.make();p=e.propose('Compute rational homology of C.');q=deepcopy(p)
        q['source_retrieval']['cards']=[]
        for rehash in (False,True):
            if rehash:q['envelope_digest']=digest({k:v for k,v in q.items() if k!='envelope_digest'})
            with self.assertRaises(ValueError):e.run(q,goal=p['translation']['goal'],reviewer='test',evidence='fixture')
    def test_other_goal_rejected(self):
        e=self.make();p=e.propose('Compute rational homology of C.');g=deepcopy(p['translation']['goal'])
        g['alternatives'][0]['inputs'][0]['object']='other'
        with self.assertRaises(ValueError):e.run(p,goal=g,reviewer='test',evidence='fixture')
    def test_cross_instance_reproposal_required(self):
        a=self.make();b=self.make();p=a.propose('Compute rational homology of C.')
        with self.assertRaises(ValueError):b.run(p,goal=p['translation']['goal'],reviewer='test',evidence='fixture')
    def test_catalogue_cycle_binding(self):
        with patch('theory261_live_search.ConfiguredQuestionSearch',Source):e=AtlasObjectBoundSearch()
        p=e.propose('Construct an algebraic cycle on CM-E2 representing CM-diagonal.')
        r=e.run(p,goal=p['translation']['goal'],reviewer='test',evidence='reviewed actual diagonal')
        self.assertEqual(r['status'],'constructed');self.assertTrue(r['result']['reconstruction_exact'])

if __name__=='__main__':unittest.main()
