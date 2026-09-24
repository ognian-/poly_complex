import unittest
from theory257_search_evaluation import intended_candidates


class EvaluationTests(unittest.TestCase):
    def test_no_positive_target_cannot_match_missing_key(self):
        self.assertEqual(intended_candidates([{'family':'generic'},{'contract_id':None}],None),[])

    def test_exact_recovery(self):
        row={'contract_id':'actual'}
        self.assertEqual(intended_candidates([{'family':'generic'},row],'actual'),[row])


if __name__=='__main__': unittest.main()
