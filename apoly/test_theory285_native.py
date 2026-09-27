import copy
import json
from pathlib import Path
import unittest
from theory258_constructors import GuardError
from theory285_native import engine,gamma
from theory285_mellin import normalize
from theory285_spectral import response,decode

ROOT=Path(__file__).resolve().parents[1]

class NativeTests(unittest.TestCase):
    def setUp(self):
        self.given=json.loads((ROOT/'search-examples/t285-gamma-inputs.json').read_text())
        self.data=self.given[0]['value']
    def test_exact_cancellation(self):
        v=normalize(self.data)
        self.assertEqual([r['signed_pole_order'] for r in v['orders']],[1,0,1,1])
        self.assertEqual(len(v['occurrences']),4)
        self.assertEqual(v['linear_factors'],[{'root':[1,1],'power':1}])
        self.assertFalse(v['contour_certified'])
    def test_repeated_occurrences(self):
        d=copy.deepcopy(self.data)
        d['factors']+= [{**f,'id':f['id']+'2'} for f in d['factors']]
        v=normalize(d)
        self.assertEqual([r['signed_pole_order'] for r in v['orders']],[2,0,2,2])
        self.assertEqual(len(v['occurrences']),8)
    def test_nonintegral_relative_shift(self):
        d=copy.deepcopy(self.data);d['factors']=d['factors'][:1]+[d['factors'][-1]]
        d['factors'][-1]['shift']=[-1,3]
        self.assertEqual(len(normalize(d)['gamma_bases']),2)
    def test_hard_guards(self):
        for field,val in [('coefficient','C'),('points',[[True,1]]),('factors',[])]:
            d=copy.deepcopy(self.data);d[field]=val
            with self.assertRaises(GuardError):gamma([d])
        d=copy.deepcopy(self.data);d['factors'][0]['direction']=2
        with self.assertRaises(GuardError):gamma([d])
        d=copy.deepcopy(self.data);d['extra']=0
        with self.assertRaises(GuardError):gamma([d])
    def test_native_execution_and_inheritance(self):
        e=engine(self.given)
        self.assertEqual((len(e._rules),len(e._interfaces)),(88,94))
        goal=json.loads((ROOT/'search-examples/t285-gamma-goal.json').read_text())
        plan=e.plan(goal)
        result=e.execute(plan,goal=goal,reviewer='root-test',evidence='literal reviewed quotient',checker_budget=1)
        self.assertEqual(result['status'],'constructed')
        self.assertIn('framed-first-response-exact',e._rules)
    def test_word_order_and_labels(self):
        a=(1,2,-1,-2);b=(2,1,-2,-1)
        self.assertNotEqual(response(a),response(b))
        self.assertEqual(sorted(response(a).values()),sorted(response(b).values()))
        self.assertEqual(decode(response(a,2,-1),2),(a,-1))

if __name__=='__main__':unittest.main()
