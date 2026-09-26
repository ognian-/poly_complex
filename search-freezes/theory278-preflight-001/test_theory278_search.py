"""Focused contract/exposure controls; not a replay of historical campaigns."""
import copy
import unittest
from theory278_search import (REGISTRY, read, validate_registry, select_contracts,
                              source_exposed, all_returned, detector_check)


class MechanismTests(unittest.TestCase):
    def setUp(self):
        self.cards = read(REGISTRY)['cards']
        self.unknown = {'kind': 'parent-candidate', 'ids': ['unreviewed'],
                        'semantic_status': 'unknown', 'execution_authority': False}
        self.known = {'kind': 'parent-candidate', 'ids': ['t277-native'],
                      'semantic_status': 'reviewed-alias-contact', 'execution_authority': False}

    def test_separate_fields(self):
        self.assertEqual(len(validate_registry(self.cards)), 6)
        bad = copy.deepcopy(self.cards); del bad[0]['semantic_denial']
        with self.assertRaises(ValueError): validate_registry(bad)

    def test_missing_producer_not_checker(self):
        for card in self.cards[3:]:
            self.assertIsNone(card['input_contract'])
            self.assertEqual(card['capability'], 'research-recipe')
        bad = copy.deepcopy(self.cards); bad[3]['input_contract'] = {'sort': 'Invented'}
        with self.assertRaises(ValueError): validate_registry(bad)

    def test_unknown_preserved_and_no_authority(self):
        rows = select_contracts({'receiver':'finite-weighted-root'}, [self.known, self.unknown], self.cards)
        self.assertEqual(rows[1], self.unknown)
        self.assertTrue(all(not r['execution_authority'] for r in rows))

    def test_receiver_mismatch_no_contract(self):
        rows = select_contracts({'receiver':'new-unreviewed-receiver'}, [self.unknown], self.cards)
        self.assertEqual(rows, [self.unknown])

    def test_exposure_is_pointed_alias_not_keyword(self):
        self.assertFalse(source_exposed([self.unknown], self.cards[0]))
        self.assertTrue(source_exposed([self.known], self.cards[0]))
        lexical = {'ids':['weighted-root-sounding-residual']}
        self.assertFalse(source_exposed([lexical], self.cards[0]))

    def test_cap_literal(self):
        with self.assertRaises(ValueError):
            select_contracts({'receiver':'finite-weighted-root'}, [], self.cards, cap=True)

    def test_denial_retained_as_separate_debt(self):
        rows = select_contracts({'receiver':'finite-Taylor-contraction-base-change'}, [self.unknown], self.cards)
        card = rows[0]['mechanism']
        self.assertIn('denial of inference', card['semantic_denial'])
        self.assertIsNone(card['input_contract'])
        self.assertEqual(rows[1], self.unknown)

    def test_all_sections_and_prebeam_contact(self):
        sections, contacts = all_returned({'strict':[{'ids':['below']}], 'portfolio':[],
                                          'join_trace':{'attempted':[{'ids':['prebeam']}]}})
        self.assertEqual(contacts, {'below','prebeam'})
        self.assertEqual(sections['portfolio'], [])

    def test_new_same_rank_detector_inputs(self):
        values = [{'coefficient':'Q','ranks':[3,1],'boundaries':[b]}
                  for b in ([[1],[1],[0]], [[1],[0],[1]])]
        self.assertEqual([detector_check(v,[1,-1,0])['descends'] for v in values], [True,False])


if __name__ == '__main__': unittest.main(verbosity=2)
