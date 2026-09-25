import json,unittest
from unittest.mock import patch
from copy import deepcopy
from theory257_adjudication import ROOT
from theory269_live_search import CURRENT as PARENT
from theory270_live_search import AtlasObjectBoundSearch

class LazyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.given=json.loads((ROOT/'search-examples/t269-endpoint-inputs.json').read_text())
        cls.req=json.loads((ROOT/'search-examples/t269-endpoint-request.json').read_text())
        cls.goal=json.loads((ROOT/'search-examples/t269-endpoint-goal.json').read_text())
    def make(self):return AtlasObjectBoundSearch(given=self.given,use_catalogue=False,config=PARENT)
    def test_no_eager_for_plan_and_execute(self):
        with patch('theory270_live_search.Eager',side_effect=AssertionError('source index forbidden')):
            x=self.make()
            try:
                d=x.interfaces('EndpointChartCertificate');self.assertEqual(d['checker_calls'],0)
                p=x.propose(self.req);self.assertEqual(p['source_retrieval']['status'],'not-requested')
                r=x.run(p,goal=self.goal,reviewer='focused test',evidence='known local chart control',checker_budget=1)
                self.assertEqual(r['status'],'constructed');self.assertFalse(x.source_materialized)
            finally:x.close()
    def test_forged_envelope(self):
        x=self.make()
        try:
            p=x.propose(self.req);p['source_retrieval']['status']='invented'
            with self.assertRaises(ValueError):x.run(p,goal=self.goal,reviewer='test',evidence='test',checker_budget=1)
        finally:x.close()
    def test_independent_goal(self):
        x=self.make()
        try:
            p=x.propose(self.req);g=deepcopy(self.goal);g['output_type']='Wrong'
            with self.assertRaises(ValueError):x.run(p,goal=g,reviewer='test',evidence='test',checker_budget=1)
        finally:x.close()
    def test_closed_refuses(self):
        x=self.make();x.close()
        with self.assertRaises(ValueError):x.interfaces('EndpointChartCertificate')
    def test_missing_input_not_payload(self):
        x=AtlasObjectBoundSearch(given=[],use_catalogue=False,config=PARENT)
        try:
            d=x.interfaces('EndpointChartCertificate');self.assertFalse(d['requests']);self.assertTrue(d['holes'])
        finally:x.close()
    def test_guard_zero_budget(self):
        x=self.make()
        try:
            p=x.propose(self.req);r=x.run(p,goal=self.goal,reviewer='test',evidence='test',checker_budget=0)
            self.assertEqual(r['status'],'budget-stop')
        finally:x.close()
if __name__=='__main__':unittest.main()
