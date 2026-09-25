import unittest
from theory271_retrieval import ReceiverPortfolio

class ReadingContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.r=ReceiverPortfolio()
    def test_library(self):self.assertEqual(len(self.r.cards),63)
    def test_distinct_families_and_debts(self):
        r=self.r.select('odd boundary cycle cohomology local global support', 'higher-chow-localization',[],8)
        main=[x for x in r['portfolio']if x['channel']=='same-scope-source']
        self.assertEqual(len(main),len({x['family']for x in main}))
        self.assertTrue(all(not x['instance_supplied'] and not x['executable']for x in r['portfolio']))
    def test_unknown_kept_as_unknown(self):
        r=self.r.select('unrelated invented question','solid-module-comparison',[{'id':'UNSEEN','text':'unreviewed'}],4)
        self.assertEqual(r['portfolio'][0]['channel'],'unknown-source-review')
        self.assertFalse(r['no_path_claim'])
    def test_bad_scope(self):
        with self.assertRaises(ValueError):self.r.select('x','invented',[],8)
    def test_boolean_budget(self):
        with self.assertRaises(ValueError):self.r.select('x','solid-module-comparison',[],True)
    def test_bad_polarity(self):
        with self.assertRaises(ValueError):self.r.select('x','solid-module-comparison',[],8,'proven-compatible')
    def test_explicit_polarity_debt(self):
        r=self.r.select('solid product ordinary envelope finite compact','solid-module-comparison',[],8,'missing-witness')
        self.assertTrue(any(x['channel']=='polarity-debt'for x in r['portfolio']))
    def test_cross_receiver_separate(self):
        r=self.r.select('equivariant odd image kernel formal Chow boundary','higher-chow-localization',[],8)
        self.assertTrue(any(x['channel']=='cross-receiver-surprise'for x in r['portfolio']))

if __name__=='__main__':unittest.main()
