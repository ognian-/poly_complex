import unittest
from theory169_publication import build_all

class TestTheory169Publication(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.parts=build_all(False)
    def test_all_parts(self):self.assertTrue(all(x["failures"]==0 for x in self.parts))
    def test_independent(self):self.assertEqual(self.parts[0]["implementation_imports"],0)
    def test_append_only(self):self.assertTrue(self.parts[2]["checks"]["append_only"] and self.parts[3]["checks"]["append_only"])

if __name__=="__main__":unittest.main()
