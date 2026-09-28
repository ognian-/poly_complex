import json,unittest
from theory257_adjudication import ROOT,file_sha
from theory304_lattice import unpack_matrix
class ResidualTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.p=json.loads((ROOT/'theory311-residual.json').read_text())
    def test_pins_and_disjoint_counts(self):
        for p in self.p['inputs']+[self.p['producer']]:self.assertEqual(file_sha(ROOT/p['path']),p['sha256'])
        words=[r['full_parity_hex'] for o in self.p['orbits'] for r in o['orbit']]
        self.assertEqual(len(words),84);self.assertEqual(len(set(words)),84)
        old=json.loads((ROOT/'theory310-residual.json').read_text())['minimum_six']['orbit']
        self.assertFalse(set(words)&{r['full_parity_hex'] for r in old})
    def test_full_witnesses_and_addresses(self):
        finite=json.loads((ROOT/'theory305-integral.json').read_text());native=json.loads((ROOT/'theory306-integral.json').read_text())
        Q=[[-x for x in r] for r in unpack_matrix(finite['reduced_gram'])]
        L=unpack_matrix(native['twice_half_vector_lifts_reduced_coordinates'])
        for o in self.p['orbits']:
            for row in o['orbit']:
                v=row['twice_half_vector'];a=int(row['native_123_address_hex'],16)
                self.assertEqual(a%4096,0);self.assertEqual(v[127:],[0]*48)
                self.assertEqual(sum(v[i]*sum(x*y for x,y in zip(Q[i],v)) for i in range(175)),4*row['minimum'])
                self.assertEqual(sum((x%2)<<i for i,x in enumerate(v)),int(row['full_parity_hex'],16))
                self.assertEqual([sum(x*((a>>j)&1) for j,x in enumerate(r))%2 for r in L],[x%2 for x in v])
    def test_complete_exclusions_not_budget_stops(self):
        self.assertEqual(sorted(o['exact_lower_exclusion']['nodes'] for o in self.p['orbits']),[4479,4520,51244,51479,55143])
        for o in self.p['orbits']:
            e=o['exact_lower_exclusion'];self.assertTrue(e['complete']);self.assertTrue(e['negative_answer_certified'])
            self.assertEqual(e['vectors_twice'],[]);self.assertEqual(int(e['bound']),o['minimum']-2)
        exploration=json.loads((ROOT/'theory311-residual-exploration.json').read_text())
        self.assertEqual(sum(not c['lower_enumeration']['complete'] for c in exploration['candidates'] if c['norm']==10),3)
if __name__=='__main__':unittest.main()
