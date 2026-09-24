import copy,unittest
from theory257_adjudication import selected
from theory257_last_native_routes import LastNativeRoutes

class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.k=LastNativeRoutes();ids=set(cls.k.s.data('adjudication/theory257/incidence-tail-allocation-v1.json')['record_ids']);cls.rows=[r for r in selected() if r['record_id'] in ids and r['record_id'].startswith(('RWT-','SBG-','EAG-'))]
    def test_all76(self):
        out=[self.k.adjudicate(r) for r in self.rows];self.assertEqual(len(out),76);self.assertTrue(all(x['record_role_verified'] for x in out));self.assertEqual(sum(x['mathematical_claim_verified'] for x in out),22)
    def test_bad_forest_witness(self):
        p=copy.deepcopy(next(r['payload'] for r in self.rows if r['payload']['role']=='Bott_words'));p['witness']=[]
        with self.assertRaises(ValueError):self.k.sbg(p)
    def test_literal_review_not_proof(self):
        r=next(r for r in self.rows if r['record_id']=='SBG-RECON-SC02');o=self.k.adjudicate(r);self.assertFalse(o['mathematical_claim_verified']);self.assertIn('literally',o['retained_claim']['operative_scope'])
    def test_old_zero_deck_overlap_not_new_error(self):
        out=[self.k.adjudicate(r) for r in self.rows if r['record_id'].startswith('RWT-EML-OVERLAP')];self.assertEqual(len(out),2);self.assertTrue(all(x['retained_claim']['native_witness']['selected_zero_deck_transition_unaffected'] for x in out))
    def test_schemas_do_not_promote(self):
        out=[self.k.adjudicate(r) for r in self.rows if r['record_id'].startswith('EAG-CANDIDATE')];self.assertEqual(len(out),13);self.assertTrue(all(not x['mathematical_claim_verified'] for x in out))

if __name__=='__main__':unittest.main()
