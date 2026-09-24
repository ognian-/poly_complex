import copy,unittest
from theory257_adjudication import selected
from theory257_canonical_route_scopes import CanonicalRouteScopes

class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.k=CanonicalRouteScopes();ids=set(cls.k.s.data('adjudication/theory257/incidence-tail-allocation-v1.json')['record_ids']);cls.rows=[r for r in selected() if r['record_id'] in ids and cls.k.matches(r)]
    def test_all155(self):
        out=[self.k.adjudicate(r) for r in self.rows];self.assertEqual(len(out),155);self.assertTrue(all(x['record_role_verified'] for x in out));self.assertEqual(sum(x['mathematical_claim_verified'] for x in out),1)
    def test_wrong_theorem_name(self):
        r=copy.deepcopy(next(x for x in self.rows if '-LEAN-' in x['record_id']));r['payload']['theorem']='not_the_claim';self.assertFalse(self.k.adjudicate(r)['record_role_verified'])
    def test_search_never_proves(self):
        out=[self.k.adjudicate(r) for r in self.rows if r['record_id'].startswith('RPD-SEARCH-')];self.assertEqual(len(out),30);self.assertTrue(all(not x['mathematical_claim_verified'] for x in out))
    def test_source_type_not_name(self):
        r=next(x for x in self.rows if x['record_id']=='NCD-LEAN-09');out=self.k.adjudicate(r);self.assertIn('Fintype.card (ZMod 5 × ZMod 5) = 25',out['retained_claim']['declaration']);self.assertFalse(out['mathematical_claim_verified'])

if __name__=='__main__':unittest.main()
