import unittest
from theory260_planner import plan,execute,cat_json,prof_json,digest
from theory260_equipment import discrete_category,discrete_profunctor,companion,identity_functor
from theory258_constructors import GuardError

def given(t,v,i='x'):return {'id':i,'type':t,'value':v}
def run(p,budget=4):return execute(p,p['portfolio'][0]['id'],reviewer='test',evidence='explicit test input',checker_budget=budget)
class PlanTests(unittest.TestCase):
    def test_jet_derivative_two_steps(self):
        p=plan('differentiate', [given('PolynomialRootInput',{'coefficient':'Q','terms':[[0,2,1],[1,0,-1]],'basepoint':[1,1],'order':4})])
        r=run(p);self.assertEqual(r['checker_calls'],2);self.assertEqual(r['result']['coefficients'],['1/2','-1/4','3/16','-5/32'])
    def test_budget(self):
        p=plan('differentiate',[given('PolynomialRootInput',{'coefficient':'Q','terms':[[0,1,1],[1,0,-1]],'basepoint':[0,0],'order':2})])
        r=run(p,1);self.assertEqual(r['status'],'budget-stop');self.assertIsNone(r['result']);self.assertEqual(r['checker_calls'],1)
    def test_profile(self):
        p=plan('compare',[given('PosetPartition',{'order':[[1,0],[0,1]],'partition':[0,0]})],goal='PreservationProfile')
        r=run(p);self.assertEqual(r['checker_calls'],4);self.assertFalse(r['result']['finality']['ordinary_final'])
    def test_action_low_homology_guard(self):
        p=plan('rational homology',[given('FiniteAction',{'group':{'table':[[0,1],[1,0]],'identity':0},'action':[[0],[0]]})])
        r=run(p);self.assertEqual(r['result']['degrees'],[0,1]);self.assertEqual(r['result']['rational_homology_ranks'],[1,0]);self.assertIn('torsion',r['result']['guard'])
    def test_multiplicity_not_representable(self):
        c=discrete_category((0,));q=discrete_profunctor(c,c,{(0,0):(0,1,2,3)})
        p=plan('representable',[given('FiniteProfunctor',prof_json(q))]);self.assertEqual(run(p)['status'],'obstructed')
    def test_companion_then_representable(self):
        c=cat_json(discrete_category((0,1)))
        p=plan('representable',[given('FiniteFunctor',{'source':c,'target':c,'object_map':[0,1],'arrow_map':[0,1]})])
        self.assertEqual(run(p)['status'],'constructed');self.assertEqual(run(p)['checker_calls'],2)
    def test_null_and_missing_inputs(self):
        p=plan('What is the best cheese?',[]);self.assertEqual(p['portfolio'],[])
        q=plan('implicit root',[]);self.assertIn('PolynomialRootInput',q['missing_input_types'])
    def test_tampering_and_review(self):
        p=plan('modular',[given('ModularGraph',{'vertices':2,'edges':[[0,1]],'modulus':4})])
        with self.assertRaises(GuardError):execute(p,p['portfolio'][0]['id'],reviewer='',evidence='x')
        p['given'][0]['value']['modulus']=7
        with self.assertRaises(GuardError):run(p)
    def test_no_supplied_certificate(self):
        with self.assertRaises(GuardError):plan('differentiate',[given('FormalJet',{'status':'constructed'})])
    def test_shape_stop(self):
        p=plan('representable',[],max_nodes=1);self.assertFalse(p['portfolio'])

if __name__=='__main__':unittest.main()
