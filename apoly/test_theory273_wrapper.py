"""Changed facade boundaries without a whole-atlas index build."""
import unittest
from theory272_live_search_current import CURRENT as PARENT
from theory273_live_search_current import AtlasObjectBoundSearch,CURRENT

class CurrentWrapperTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.live=AtlasObjectBoundSearch(config=PARENT,use_catalogue=False)
    @classmethod
    def tearDownClass(cls):cls.live.close()
    def test_current_names_and_unchanged_registry(self):
        self.assertEqual(CURRENT['registry'],PARENT['registry'])
        self.assertIn('theory273',CURRENT['atlas'])
    def test_new_library_without_source_materialization(self):
        self.assertEqual(len(self.live.reading.cards),87)
        self.assertEqual(len(self.live.reading.aliases),72)
        self.assertFalse(self.live.source_materialized)
    def test_bad_requests_fail_before_source_materialization(self):
        for q,s,n,p in [('x',[],8,None),('x','solid-module-comparison',8,{}),
                        ('x','unreviewed',8,None),('', 'solid-module-comparison',8,None),
                        ('x','solid-module-comparison',True,None)]:
            with self.assertRaises(ValueError):self.live.source_proposals(q,s,n,p)
        self.assertFalse(self.live.source_materialized)
    def test_changed_facade_and_library_are_pinned(self):
        self.assertIn('apoly/theory273_live_search_current.py',self.live._pins)
        self.assertIn('apoly/theory273_retrieval.py',self.live._pins)
        self.assertIn('theory273-reading-library-v1.json',self.live._pins)
        self.live.verify()

if __name__=='__main__':unittest.main()
