import copy,gzip,json,unittest
from pathlib import Path
from theory257_registration_kernels import RegistrationKernels

class RegistrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root=Path(__file__).resolve().parents[1];cls.k=RegistrationKernels(root)
        cls.rows={r['record_id']:r for r in map(json.loads,gzip.open(root/'adjudication/theory257/selected-records-v1.jsonl.gz','rt'))}
    def test_all_registered(self):
        out=[self.k.adjudicate(r) for r in self.rows.values() if self.k.matches(r)]
        self.assertEqual(len(out),438);self.assertTrue(all(r['record_role_verified'] for r in out))
        self.assertFalse(any(r['mathematical_claim_verified'] for r in out))
    def test_rule_relation_witness_is_label(self):
        r=self.k.adjudicate(self.rows['t149-h-interaction-01'])
        self.assertTrue(r['record_role_verified']);self.assertIn('endpoint names only',r['retained_claim']['specific_source_scope']['scope'])
        self.assertTrue(self.k.adjudicate(self.rows['t149-h-interaction-01'])['record_role_verified'])
    def test_reflective_native_attack_not_proof(self):
        r=self.k.adjudicate(self.rows['t143-h-reflect-T143-C-02'])
        self.assertTrue(r['record_role_verified']);self.assertIn('not completed native proof',r['retained_claim']['specific_source_scope']['scope'])
    def test_selected_payload_mutation_rejects(self):
        r=copy.deepcopy(self.rows['t149-h-interaction-01']);r['payload']['witness']='a checked theorem'
        self.assertFalse(self.k.adjudicate(r)['record_role_verified'])
    def test_wrong_work_binding_rejects(self):
        row=next(r for r in self.rows.values() if self.k.matches(r) and r['collection']=='proof_routes');p=copy.deepcopy(row['payload']);n=self.k.theory(row);p['id']=f'T{n}-WORK-999999'
        with self.assertRaises(ValueError):self.k.work(n,p)

if __name__=='__main__':unittest.main()
