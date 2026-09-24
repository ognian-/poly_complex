"""Keep final publication authority no stronger than its actual receiver API."""
import unittest
from theory258_lowering import NATIVE_FORMS
from theory258_publication import contract_metadata,native_api

class PublicationContractTests(unittest.TestCase):
    def test_all_native_guards_are_retained(self):
        for kind,form in NATIVE_FORMS.items():
            c=contract_metadata(kind,kind)
            self.assertTrue(set(form['guards'])<=set(c['guards']))
            self.assertIn('supplied-input-finite',c['status'])

    def test_composite_requires_actual_signed_fold(self):
        c=contract_metadata('fold-section-correction','rational_fold_retraction')
        self.assertTrue(set(NATIVE_FORMS['signed_chain_fold']['guards'])<=set(c['guards']))
        self.assertTrue(any('acyclic' in g for g in c['guards']))

    def test_requests_do_not_advertise_native_implementation(self):
        for slug in ('question-interpretation','ordinary-tower','derived-limit-obstruction',
                     'block-incidence','DPO-interface','trace-action-chains','generalization-fragment'):
            c=contract_metadata(slug,None)
            self.assertIn('request',c['status'])
            self.assertIn('no supplied native API',c['residual'])

    def test_composite_does_not_claim_dispatcher_registration(self):
        api=native_api('rational_fold_retraction')
        self.assertFalse(api['dispatcher_registered'])
        self.assertEqual(api['invocation'],'rational_fold_retraction(payload)')
        self.assertIsNone(native_api(None))
        self.assertEqual(native_api('signed_chain_fold')['entrypoint'],'construct')

if __name__=='__main__':unittest.main()
