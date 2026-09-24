from copy import deepcopy
from collections import Counter
import unittest
from unittest.mock import patch
import theory258_lowering as lowering
from theory258_lowering import QuestionLowerer,tokens,scope_debt,descriptor_library
from mechanism_discovery import digest

class LoweringTests(unittest.TestCase):
    def setUp(self):
        # Each test owns a fresh budget. Reusing one question within a test
        # still must not permit a second actual constructor execution.
        self.engine=QuestionLowerer()

    def test_null_abstains(self):
        p=self.engine.propose('Which green parrot sings the loudest at sunrise?')
        self.assertTrue(p['abstained']);self.assertEqual(p['portfolio'],[])

    def test_proposal_cannot_supply_facts_or_guards(self):
        p=self.engine.propose('positive rational Hall transport with marginal support cut')
        self.assertTrue(p['portfolio'])
        for row in p['portfolio']:
            self.assertFalse(row['execution_authorized']);self.assertEqual(row['mathematical_facts_added'],0)
            self.assertTrue(row['input_holes']);self.assertTrue(row['guard_debt'])

    def test_tamper_and_resign_rejected(self):
        p=self.engine.propose('quotient operation representative fibre descent')
        changed=deepcopy(p);changed['portfolio'][0]['guard_debt']=[]
        with self.assertRaises(ValueError):self.engine.verify_packet(changed)
        changed.pop('freeze_digest');changed['freeze_digest']=digest(changed)
        with self.assertRaises(ValueError):self.engine.verify_packet(changed)

    def test_alternatives_retained(self):
        p=self.engine.propose('quotient operation fibre kernel chain fold homology',limit=1)
        self.assertEqual(len(p['portfolio']),1);self.assertTrue(p['alternatives'])

    def test_coefficient_global_scope_debt(self):
        debt=scope_debt('Integral Chow cycles and solid unbounded completion via a global lattice map')
        self.assertEqual(len(debt),4)

    def test_retrieval_normalization_not_type_alias(self):
        self.assertIn('fibre',tokens('fibers'));self.assertIn('positive',tokens('nonnegative'))
        self.assertNotEqual(tokens('positive rational marginals'),tokens('signed integral coefficients'))

    def test_review_cap(self):
        for limit in (0,17,True):
            with self.assertRaises(ValueError):self.engine.propose('kernel fibre',limit)

    def native(self,kind,question,payload):
        p=self.engine.propose(question)
        row=next(r for r in p['portfolio'] if r['native_kind']==kind)
        return p,self.engine.instantiate(p,row['id'],payload,reviewer='test reviewer',evidence='manufactured finite fixture')

    def test_actual_fold_feedback_proposes_coefficient_guarded_next_step(self):
        from theory258_constructors import native_inputs
        payload=native_inputs()[1]['payload']
        p,a=self.native('signed_chain_fold','signed chain fold kernel boundary differential occurrence',payload)
        result=self.engine.feedback(p,a)
        self.assertEqual(result['state']['events'][0]['outcome'],'exact-positive')
        branches=result['derived_question_branches']
        self.assertEqual(branches[0]['proposed_input']['ranks'],a['result']['kernel']['ranks'])
        self.assertEqual(branches[0]['proposed_input']['coefficient'],'Q')
        self.assertFalse(branches[0]['execution_authorized'])
        self.assertFalse(result['original_question_discharged'])
        self.assertEqual(result['checker_accounting']['additional_feedback_constructor_calls'],0)

    def test_forged_reissued_receipt_rejected(self):
        from theory258_constructors import native_inputs
        p,a=self.native('rational_hall_transport','rational Hall transport marginal support cut',native_inputs()[3]['payload'])
        a['result']['flow_value']='100';a.pop('digest');a['digest']=digest(a)
        with self.assertRaises(ValueError):self.engine.feedback(p,a)

    def test_missing_inputs_are_rejected_not_certified_by_words(self):
        p,a=self.native('signed_chain_fold','signed chain fold kernel boundary differential occurrence',{'signed_chain_map':True})
        self.assertEqual(a['result']['status'],'rejected')
        r=self.engine.feedback(p,a)
        self.assertEqual(r['state']['events'][0]['outcome'],'source-mismatch')
        self.assertEqual(r['derived_question_branches'],[])

    def test_old_recipe_has_no_automatic_native_execution(self):
        p=self.engine.propose('quotient operation representative fibre descent')
        row=next(r for r in p['portfolio'] if r['native_kind'] is None)
        with self.assertRaises(ValueError):self.engine.instantiate(p,row['id'],{},reviewer='test',evidence='test')

    def test_conflicting_duplicate_source_hashes_rejected(self):
        rows=descriptor_library()
        counts=Counter(row['source']['path'] for row in rows)
        first=next(row for row in rows if counts[row['source']['path']]>1)
        first['source']['sha256']='0'*64
        with self.assertRaisesRegex(ValueError,'conflicting descriptor source digests'):
            QuestionLowerer(rows)

    def test_reserved_source_pin_cannot_hide_wrong_descriptor_digest(self):
        # Reserved checker/implementation/library pins must not overwrite a
        # descriptor's conflicting expected version after deduplication.
        for path,anchor in ((lowering.LIBRARY,'contracts'),
                            ('apoly/theory258_constructors.py','def construct'),
                            ('apoly/theory258_lowering.py','class QuestionLowerer')):
            row=deepcopy(self.engine.rows[0])
            row['source']={'path':path,'anchor':anchor,'sha256':'0'*64}
            with self.subTest(path=path):
                with self.assertRaises(ValueError):QuestionLowerer([row])

    def test_constructor_and_lowering_pinned_before_proposal(self):
        packet=self.engine.propose('rational Hall transport marginal support cut')
        for path in ('apoly/theory258_constructors.py','apoly/theory258_lowering.py'):
            self.assertEqual(packet['source_versions'][path],lowering.file_sha(lowering.ROOT/path))

    def test_code_change_rejected_before_probe_and_on_feedback(self):
        from theory258_constructors import native_inputs
        payload=native_inputs()[3]['payload']
        original_sha=lowering.file_sha
        for changed_path in ('apoly/theory258_constructors.py','apoly/theory258_lowering.py'):
            engine=QuestionLowerer()
            packet=engine.propose('rational Hall transport marginal support cut')
            card=next(c for c in packet['portfolio'] if c['native_kind']=='rational_hall_transport')
            def changed_sha(path):
                return '0'*64 if str(path)==str(lowering.ROOT/changed_path) else original_sha(path)
            with patch.object(lowering,'file_sha',side_effect=changed_sha):
                with self.assertRaisesRegex(ValueError,'source version changed'):
                    engine.instantiate(packet,card['id'],payload,reviewer='test',evidence='code-change attack')
                with self.assertRaisesRegex(ValueError,'source version changed'):
                    engine.propose('rational Hall transport marginal support cut')
            # A version-rejected call never executed the constructor or
            # consumed the single actual-probe allowance.
            adjudication=engine.instantiate(packet,card['id'],payload,reviewer='test',evidence='restored exact code')
            self.assertEqual(adjudication['checker']['sha256'],packet['source_versions']['apoly/theory258_constructors.py'])
            with patch.object(lowering,'file_sha',side_effect=changed_sha):
                with self.assertRaisesRegex(ValueError,'source version changed'):
                    engine.feedback(packet,adjudication)
            self.assertFalse(engine.feedback(packet,adjudication)['original_question_discharged'])

    def test_second_actual_probe_rejected_even_after_identical_reproposal(self):
        from theory258_constructors import native_inputs,construct
        payload=native_inputs()[3]['payload']
        question='rational Hall transport marginal support cut'
        packet=self.engine.propose(question)
        card=next(c for c in packet['portfolio'] if c['native_kind']=='rational_hall_transport')
        with patch('theory258_constructors.construct',wraps=construct) as checker:
            adjudication=self.engine.instantiate(packet,card['id'],payload,reviewer='test',evidence='first finite probe')
            reproposed=self.engine.propose(question)
            self.assertEqual(reproposed,packet)
            with self.assertRaisesRegex(ValueError,'one constructor probe'):
                self.engine.instantiate(reproposed,card['id'],payload,reviewer='test',evidence='second probe blocked')
            feedback=self.engine.feedback(packet,adjudication)
            self.assertEqual(checker.call_count,1)
            self.assertEqual(feedback['checker_accounting'],{'construction_calls':1,'additional_feedback_constructor_calls':0})

    def test_rejected_payload_still_consumes_actual_probe(self):
        from theory258_constructors import native_inputs,construct
        packet=self.engine.propose('rational Hall transport marginal support cut')
        card=next(c for c in packet['portfolio'] if c['native_kind']=='rational_hall_transport')
        with patch('theory258_constructors.construct',wraps=construct) as checker:
            adjudication=self.engine.instantiate(packet,card['id'],{},reviewer='test',evidence='malformed finite input')
            self.assertEqual(adjudication['result']['status'],'rejected')
            with self.assertRaisesRegex(ValueError,'one constructor probe'):
                self.engine.instantiate(packet,card['id'],native_inputs()[3]['payload'],reviewer='test',evidence='retry must spend new budget')
            self.assertEqual(checker.call_count,1)

    def test_internal_checker_error_is_not_free_retry(self):
        packet=self.engine.propose('rational Hall transport marginal support cut')
        card=next(c for c in packet['portfolio'] if c['native_kind']=='rational_hall_transport')
        with patch('theory258_constructors.construct',side_effect=RuntimeError('simulated internal checker failure')) as checker:
            with self.assertRaisesRegex(RuntimeError,'internal checker failure'):
                self.engine.instantiate(packet,card['id'],{},reviewer='test',evidence='explicit internal-error attack')
            with self.assertRaisesRegex(ValueError,'one constructor probe'):
                self.engine.instantiate(packet,card['id'],{},reviewer='test',evidence='second call blocked')
            self.assertEqual(checker.call_count,1)

    def test_missing_manual_review_does_not_spend_checker_budget(self):
        from theory258_constructors import native_inputs,construct
        packet=self.engine.propose('rational Hall transport marginal support cut')
        card=next(c for c in packet['portfolio'] if c['native_kind']=='rational_hall_transport')
        payload=native_inputs()[3]['payload']
        with patch('theory258_constructors.construct',wraps=construct) as checker:
            with self.assertRaisesRegex(ValueError,'manual interpretation review'):
                self.engine.instantiate(packet,card['id'],payload,reviewer='',evidence='not reviewed')
            self.assertEqual(checker.call_count,0)
            self.engine.instantiate(packet,card['id'],payload,reviewer='test',evidence='actual review')
            self.assertEqual(checker.call_count,1)

if __name__=='__main__':unittest.main()
