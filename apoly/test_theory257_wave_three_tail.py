import copy,unittest
from theory257_adjudication import selected
from theory257_wave_three_tail import WaveThreeTail

class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.k=WaveThreeTail();ids=set(cls.k.s.data('adjudication/theory257/incidence-tail-allocation-v1.json')['record_ids']);cls.rows=[r for r in selected() if r['record_id'] in ids and r['record_id'].startswith('RW3-')]
    def test_all67(self):
        out=[self.k.adjudicate(r) for r in self.rows];self.assertEqual(len(out),67);self.assertTrue(all(x['record_role_verified'] for x in out));self.assertEqual(sum(x['mathematical_claim_verified'] for x in out),49)
    def test_bad_panel_index(self):
        r=copy.deepcopy(next(x for x in self.rows if x['payload']['role']=='cluster-geometry'));r['payload']['witness']['index']+=1;self.assertFalse(self.k.adjudicate(r)['record_role_verified'])
    def test_tangent_not_germ_certificate(self):
        out=[self.k.adjudicate(r) for r in self.rows if r['payload']['role']=='tangent-carrier'];self.assertEqual(len(out),2);self.assertTrue(all(x['computational_binding_verified'] and not x['mathematical_claim_verified'] for x in out))
    def test_source_review_not_global(self):
        out=[self.k.adjudicate(r) for r in self.rows if r['payload']['role']=='independent-review'];self.assertEqual(len(out),6);self.assertTrue(all(not x['mathematical_claim_verified'] for x in out))

if __name__=='__main__':unittest.main()
