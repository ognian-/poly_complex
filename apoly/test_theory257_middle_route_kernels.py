import copy,gzip,json,unittest
from pathlib import Path
from theory257_middle_route_kernels import MiddleRouteKernels

class MiddleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root=Path(__file__).resolve().parents[1];cls.k=MiddleRouteKernels(root);cls.rows=[json.loads(x) for x in gzip.open(root/'adjudication/theory257/selected-records-v1.jsonl.gz','rt')]
    def row(self,prefix):return next(r for r in self.rows if r['record_id'].startswith(prefix))
    def test_all196(self):
        out=[self.k.adjudicate(r) for r in self.rows if self.k.matches(r)]
        self.assertEqual(len(out),196);self.assertTrue(all(r['record_role_verified'] for r in out));self.assertFalse(any(r['mathematical_claim_verified'] for r in out))
    def test_missing_feature_not_hidden(self):
        p=copy.deepcopy(self.row('T145-RELAXED-')['payload']);p['route'][0]='not-an-input'
        with self.assertRaises(ValueError):self.k.feature(145,p)
    def test_prospective_parity_not_success(self):
        r=self.k.adjudicate(self.row('T147-PROSPECTIVE-'));self.assertIn('alternating',r['retained_claim']['operative_scope'])
    def test_hostile_declaration_not_execution(self):
        r=self.k.adjudicate(self.row('T149-HOSTILE-'));self.assertIn('not a fresh receiver test',r['retained_claim']['operative_scope'])
    def test_formal_exact_one_declaration(self):
        r=self.k.adjudicate(self.row('T149-FORMAL-004'));self.assertEqual(r['retained_claim']['declaration'].count('theorem '),1);self.assertIn('36 * 4',r['retained_claim']['declaration'])

if __name__=='__main__':unittest.main()
