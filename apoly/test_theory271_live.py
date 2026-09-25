import json,unittest
from theory257_adjudication import ROOT
from theory270_live_search import CURRENT as PARENT
from theory271_live_search import AtlasObjectBoundSearch

class LazyReviewedSource(unittest.TestCase):
    def test_native_stays_lazy(self):
        def read(p):return json.loads((ROOT/p).read_text())
        x=AtlasObjectBoundSearch(config=PARENT,use_catalogue=False,
          given=read('search-examples/t270-Mellin-family-inputs.json'))
        try:
            self.assertFalse(x.source_materialized)
            request=read('search-examples/t270-Mellin-family-request.json')
            p=x.propose(request)
            out=x.run(p,goal=read('search-examples/t270-Mellin-family-goal.json'),
              reviewer='Theory271 explicit local regression',evidence='same actual real-branch common family',checker_budget=1)
            self.assertEqual(out['status'],'constructed')
            self.assertFalse(x.source_materialized)
            self.assertIn('apoly/theory271_retrieval.py',x._pins)
        finally:x.close()
    def test_unknown_scope_before_global_index(self):
        x=AtlasObjectBoundSearch(config=PARENT,use_catalogue=False)
        try:
            with self.assertRaises(ValueError):x.source_proposals('x','invented')
            self.assertFalse(x.source_materialized)
        finally:x.close()
    def test_closed_instance_rejected(self):
        x=AtlasObjectBoundSearch(config=PARENT,use_catalogue=False);x.close()
        with self.assertRaises(ValueError):x.verify()

if __name__=='__main__':unittest.main()
