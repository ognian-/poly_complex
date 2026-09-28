"""Independent T299 constructor, guard, and inherited-contract checks."""
import copy
import hashlib
import json
from pathlib import Path
import unittest
import sympy as S
import theory298_interfaces as parent
from theory299_interfaces import engine, stop_service, triangle_service, gauge_service
from theory299_probe import fixtures, hostiles
from theory299_transport import triangle, glue, schur

ROOT=Path(__file__).resolve().parents[1]


def reviewed_execution():
    cases=[];given=[]
    by_function={stop_service:fixtures()[0],triangle_service:fixtures()[1],gauge_service:fixtures()[2]}
    for tag,rule,raw,out,value in fixtures():
        disk=json.loads((ROOT/f'search-examples/t299-{tag}-inputs.json').read_text())
        assert disk==[{'id':'input','type':raw,'value':value}]
        given.append({'id':tag,'type':raw,'value':value})
        cases.append((tag,rule,out,True))
    for label,fn,value in hostiles():
        tag,rule,raw,out,_=by_function[fn]
        given.append({'id':label,'type':raw,'value':value})
        cases.append((label,rule,out,False))
    inherited=json.loads((ROOT/'search-examples/t298-nested-inputs.json').read_text())[0]
    inherited['id']='inherited-nested';given.append(inherited)
    cases.append(('inherited-nested','nested-coisometry-exact','NestedCoisometryCertificate',True))
    e=engine(given);events=[]
    for label,rule,out,accept in cases:
        request={'interface':rule,'inputs':[label]}
        goal=e.translate(request)['goal']
        assert goal['output_type']==out
        result=e.execute(e.plan(goal),goal=goal,reviewer='Theory299 independent search reviewer',
          evidence='literal input/receiver reconstruction and hostile guard audit',checker_budget=1)
        assert result['checker_calls']==1
        assert (result['status']=='constructed')==accept,(label,result)
        if not accept:
            assert result['certificate'] is None
            assert result['events'][0]['result']['status']=='rejected'
        events.append({'label':label,'expected_constructed':accept,'execution':result})
    p=parent.engine([])
    for name,r in p._rules.items():
        nr=e._rules[name]
        assert (r.name,r.inputs,r.output,r.contract_id)==(nr.name,nr.inputs,nr.output,nr.contract_id)
    assert all(e._interfaces[name]==value for name,value in p._interfaces.items())
    assert len(e._rules)-len(p._rules)==3
    assert len(e._interfaces)-len(p._interfaces)==3
    return {'events':events,'rules':len(e._rules),'interfaces':len(e._interfaces),
      'inherited_rules':len(p._rules),'inherited_interfaces':len(p._interfaces),
      'all_parent_declarations_retained':True,'source_pins':dict(e._pins)}


class SearchReviewTests(unittest.TestCase):
    def test_actual_wrapped_execution_and_retention(self):
        data=reviewed_execution()
        self.assertEqual(len(data['events']),18)
        self.assertTrue(data['all_parent_declarations_retained'])

    def test_gauge_quantifiers(self):
        base={'receiver':'finite-square-coefficient-frame','coefficient':'Q'}
        swap=gauge_service({**base,'blocks':[[[0,1],[1,0]]]})
        self.assertTrue(swap['full_conjugation_image_invariant'])
        self.assertFalse(swap['original_conjugation_equivariant'])
        scalar=gauge_service({**base,'blocks':[[['3/5',0],[0,'3/5']],[['4/5',0],[0,'4/5']]]})
        self.assertTrue(scalar['original_conjugation_equivariant'])
        separated=gauge_service({**base,'blocks':[[[1,0],[0,0]],[[0,0],[0,1]]]})
        self.assertFalse(separated['full_conjugation_image_invariant'])
        self.assertFalse(separated['full_kahler_conjecture_inferred'])

    def test_strict_literal_scalar_boundary(self):
        value=fixtures()[1][4]
        for bad in (True,0.5,'0.5','1e-3','sqrt(2)','1000001','1/1000001'):
            with self.subTest(bad=bad),self.assertRaises(ValueError):
                triangle_service({**value,'p':bad})
        for key in ('p','h','q','k'):
            with self.assertRaises(ValueError):
                triangle_service({**value,key:S.Rational(1,2)})

    def test_triangle_addresses_and_fibre(self):
        value=fixtures()[1][4];r=triangle_service(value)
        L=S.Matrix(r['full_energy']);E=S.Matrix(r['interface_energy'])
        self.assertEqual(L*S.ones(4,1),S.zeros(4,1))
        self.assertEqual(L.rank(),3)
        self.assertEqual(E,S.Rational(5,8)*S.Matrix([[1,-1],[-1,1]]))
        self.assertEqual(schur(schur(L,[0]),[0]),E)
        self.assertNotEqual(triangle(S.Rational(1,3),S.Rational(1,2)),
                            triangle(S.Rational(2,3),S.Rational(1,2)))
        self.assertFalse(r['arbitrary_native_complex_inferred'])


if __name__=='__main__': unittest.main()
