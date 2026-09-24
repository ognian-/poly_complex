import copy,unittest
from theory257_adjudication import selected
from theory257_wave_one_kernels import WaveOneKernels,check_syzygy

class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.k=WaveOneKernels();ids=set(cls.k.s.data('adjudication/theory257/incidence-tail-allocation-v1.json')['record_ids']);cls.rows=[r for r in selected() if r['record_id'] in ids and r['record_id'].startswith('RWO-')]
    def test_selected95(self):
        out=[self.k.adjudicate(r) for r in self.rows];self.assertEqual(len(out),95);self.assertTrue(all(r['record_role_verified'] for r in out));self.assertEqual(sum(r['mathematical_claim_verified'] for r in out),50)
    def test_changed_coefficient_rejected(self):
        cell=copy.deepcopy(self.k.data('matrix-Schubert-ETP-syzygy-cells')['cells'][0]);cell['coefficient_vector'][0][0]['coefficient'][0]+=1
        with self.assertRaises(ValueError):check_syzygy(cell)
    def test_changed_occurrence_rejected(self):
        r=copy.deepcopy(self.rows[0]);r['payload']['witness']='not-the-native-digest';self.assertFalse(self.k.adjudicate(r)['record_role_verified'])
    def test_encoded_zero_boundary_rejected(self):
        cell=copy.deepcopy(self.k.data('matrix-Schubert-ETP-syzygy-cells')['cells'][0])
        for coefficients in cell['coefficient_vector']:
            for term in coefficients:term['coefficient'][0]=0
        with self.assertRaises(ValueError):check_syzygy(cell)
    def test_endpoint_is_not_filler(self):
        out=[self.k.adjudicate(r) for r in self.rows if r['payload']['role'].startswith('Work2-')];self.assertEqual(len(out),34);self.assertTrue(all(not r['mathematical_claim_verified'] for r in out));self.assertTrue(all('3-filler' in r['retained_claim']['operative_scope'] for r in out))

if __name__=='__main__':unittest.main()
