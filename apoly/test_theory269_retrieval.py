"""Synthetic contracts and exposed known controls, not fresh retrieval queries."""
import unittest
import theory269_retrieval as r


class GuardedSourcePortfolioTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.packet, cls.annotations = r.load_annotations()

    def card(self, rid):
        return {'id': rid, 'source': self.annotations[rid]['source']}

    def test_all_annotations_are_source_bound_proposals(self):
        self.assertEqual(len(self.annotations), 52)
        self.assertEqual(len({a['semantic_obligation'] for a in self.annotations.values()}), 39)
        self.assertTrue(all(not a['query_instance_supplied'] for a in self.annotations.values()))

    def test_exposed_calibration(self):
        for _, rid, receiver, wanted, expected in r.CALIBRATION:
            result = r.assess(self.card(rid), self.annotations, receiver, wanted)
            self.assertEqual(result['status'], expected)
            self.assertFalse(result['mathematical_rejection'])
            self.assertFalse(result['executable'])

    def test_unknown_is_debt_not_mismatch(self):
        result = r.assess({'id': 'new-unread', 'source': {}}, self.annotations, 'anything')
        self.assertEqual(result['status'], 'source-review-debt')
        self.assertFalse(result['mathematical_rejection'])

    def test_missing_witness_cannot_fill_positive_slot(self):
        pool = [self.card('T136-WORK-4601')]
        q = {'receiver_scope': 'higher-chow-localization', 'polarities': ['supplied-witness']}
        self.assertEqual(r.choose(pool, q, self.annotations)['selected'], [])
        q['polarities'] = ['missing-witness']
        self.assertEqual(r.choose(pool, q, self.annotations)['selected'][0]['proposal_role'], 'missing-witness')

    def test_semantic_obligation_dedup_not_path_dedup(self):
        ids = ['T159-NEGATIVE-006', 'T159-NEG-006-HodgeLaplacianIsNotCombinatorialLaplacianWithoutInnerProduct']
        self.assertNotEqual(self.card(ids[0])['source']['path'], self.card(ids[1])['source']['path'])
        out = r.choose([self.card(i) for i in ids], {'receiver_scope': 'weighted-finite-graph-laplacian',
                       'polarities': ['separator', 'separator']}, self.annotations)
        self.assertEqual([x['id'] for x in out['selected']], ids[:1])

    def test_bad_top1_is_not_protected_and_unknown_audit_is_bounded(self):
        pool = [self.card('T239-SCHEMA-MOVECYCLEINLOCALCHART'),
                {'id': 'unknown-a', 'source': {}}, {'id': 'unknown-b', 'source': {}}]
        out = r.choose(pool, {'receiver_scope': 'ordinary-AC-ordered-relators',
                       'polarities': ['supplied-witness', 'condition', 'separator', 'missing-witness']}, self.annotations)
        self.assertEqual([x['id'] for x in out['selected']], ['unknown-a'])
        self.assertEqual(out['unfilled_review_slots'], 3)

    def test_source_binding_mutation_and_oversized_pool_reject(self):
        card = self.card('P3452')
        card['source'] = {**card['source'], 'sha256': 'forged'}
        with self.assertRaises(ValueError):
            r.assess(card, self.annotations, 'finite-group-module-comparison')
        with self.assertRaises(ValueError):
            r.choose([{'id': str(i)} for i in range(65)], r.QUESTIONS[0], self.annotations)


if __name__ == '__main__':
    unittest.main()
