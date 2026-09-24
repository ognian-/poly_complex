import unittest
from copy import deepcopy
from theory257_adjudication import selected
from theory257_noncanonical_higher import LaterHigher

class LaterHigherTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.k=LaterHigher()
        packet=cls.k.s.data('adjudication/theory257/noncanonical-higher-v2.json')
        cls.ids={r['record_id'] for r in packet['records']}
        cls.rows=[r for r in selected() if r['record_id'] in cls.ids]
        cls.out=[cls.k.adjudicate(r) for r in cls.rows]

    def test_all_allocated(self):
        self.assertEqual(len(self.out),93)
        self.assertTrue(all(r['review_complete'] and r['record_role_verified'] for r in self.out))
        self.assertTrue(all(not r['mathematical_claim_verified'] and r['automatic_promotions']==0 for r in self.out))

    def test_descriptors_are_not_maps(self):
        rows=[r for r in self.out if r['record_id'].startswith(('t180-','t181-'))]
        self.assertTrue(rows)
        for r in rows:
            self.assertIn('descriptor',r['retained_claim']['operative_scope'])
            self.assertTrue(all(not b['local_occurrences'] for b in r['retained_claim']['boundary_roles']))

    def test_source_payload_mutation_rejected(self):
        row=deepcopy(self.rows[0]); row['payload']['name']='not the native declaration'
        with self.assertRaises(ValueError):self.k.adjudicate(row)

    def test_changed_coordinate_target_rejected(self):
        from pathlib import Path
        row=next(r for r in self.rows if r['record_id']=='t199-cell-stabilizer-to-chain-rank')
        p=row['payload'];r=deepcopy(next(x for x in self.k.s.data('theory199-coordinate-morphisms.json')['morphisms'] if x['operation']==p['name']))
        r['target']='coord-FORGED-target'
        with self.assertRaises(ValueError):self.k.morphism_binding(199,p,r,Path(row['source_address']['path']).parent)

if __name__=='__main__':unittest.main()
