import unittest
from theory269_search import engine,discover,endpoint,roos,oriented
from theory258_constructors import GuardError

class NativeTests(unittest.TestCase):
    def test_missing_sort_debt(self):
        r=discover(engine([]),'EndpointChartCertificate')
        self.assertFalse(r['requests']);self.assertEqual(r['holes'][0]['missing'][0]['sort'],'EndpointChartInput')
    def test_unknown_output_not_synthesized(self):
        self.assertFalse(discover(engine([]),'HodgeConjectureProof')['matched_interfaces'])
    def test_discovery_not_validation(self):
        e=engine([{'id':'bad','type':'EndpointChartInput','value':{'block':'wrong','chart':'slope'}}])
        r=discover(e,'EndpointChartCertificate');self.assertEqual(len(r['requests']),1)
        self.assertFalse(r['requests'][0]['payload_guards_checked'])
        with self.assertRaises(GuardError):endpoint([e.registry.get('bad')['value']])
    def test_cap_and_distinct_occurrences(self):
        e=engine([{'id':str(i),'type':'EndpointChartInput','value':{'block':'first','chart':'slope'}} for i in range(3)])
        r=discover(e,'EndpointChartCertificate',2)
        self.assertEqual(r['sort_matching_combinations_before_cap'],3);self.assertTrue(r['truncated'])
        with self.assertRaises(GuardError):discover(e,'EndpointChartCertificate',True)
    def test_finite_receiver_hostile(self):
        r=roos([{'size':2,'period':2}])['value'];self.assertTrue(r['nilpotent_shadow']['fiber_vanishes'])
        self.assertFalse(r['identity_hostile']['fiber_vanishes']);self.assertFalse(r['infinite_claim_inferred'])
    def test_AC_budget_is_not_infeasibility(self):
        p={'source':[[-1],[1,2]],'target':[[1],[2]],'atoms':3,'peak':5,'work':20,'budget':0}
        self.assertEqual(oriented([p])['status'],'budget-stop')
        self.assertEqual(oriented([{**p,'atoms':0}])['status'],'obstructed')
    def test_no_raw_certificate_forgery(self):
        with self.assertRaises(GuardError):engine([{'id':'forged','type':'EndpointChartCertificate','value':{}}])
    def test_extra_fields_reject(self):
        with self.assertRaises(GuardError):endpoint([{'block':'first','chart':'slope','proved':True}])

if __name__=='__main__':unittest.main()
