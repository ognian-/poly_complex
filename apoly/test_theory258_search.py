import unittest
from theory258_search import TextIndex

class TextIndexTests(unittest.TestCase):
    def test_unknown_abstains_and_rows_nonexecuting(self):
        index=TextIndex([{'id':'x','text':'finite signed kernel chain'}, {'id':'y','text':'positive Hall transport'}])
        self.assertTrue(index.search('green parrot')['abstained'])
        result=index.search('signed chain kernel')
        self.assertEqual([r['id'] for r in result['portfolio']],['x'])
        self.assertFalse(result['portfolio'][0]['executable'])

    def test_one_generic_contact_not_enough(self):
        index=TextIndex([{'id':'x','text':'chain kernel'}])
        self.assertTrue(index.search('chain')['abstained'])

    def test_duplicate_record_rejected(self):
        with self.assertRaises(ValueError):TextIndex([{'id':'x','text':'a'},{'id':'x','text':'b'}])

if __name__=='__main__':unittest.main()
