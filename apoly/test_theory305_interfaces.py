"""Independent literal-service and inherited-routing review controls.

These tests do not write the campaign's frozen probe or publication files.
"""
from copy import deepcopy
from fractions import Fraction
import unittest
from unittest.mock import patch

import sympy as s
import theory304_interfaces as previous
import theory305_interfaces as current
from theory305_probe import fixtures, hostiles
from theory303_probe import example_payloads
from theory261_search import ObjectRegistry, SearchEngine
from theory258_constructors import GuardError
from theory304_live_search_current import AtlasObjectBoundSearch as PreviousFacade
from theory305_live_search_current import AtlasObjectBoundSearch as CurrentFacade


SERVICES=(current.noisy_service,current.laurent_service,
          current.k7_service,current.massey_service)


def changed(value,path,replacement):
    value=deepcopy(value)
    target=value
    for key in path[:-1]:
        target=target[key]
    target[path[-1]]=replacement
    return value


class LiteralInterfaceTests(unittest.TestCase):
    def test_four_supplied_receivers_and_authority(self):
        expected=('Theory305NoisySampleEnclosure-v1','Theory305NativeLaurentJet-v1',
                  'Theory305Work2MetricRefinement-v1','Theory305OrderedMasseyEvaluation-v1')
        outputs=[]
        for row,service,schema in zip(fixtures(),SERVICES,expected):
            with self.subTest(service=row[0]):
                result=service(row[4])
                self.assertEqual(result['schema'],schema)
                self.assertEqual(result['automatic_promotions'],0)
                outputs.append(result)
        self.assertFalse(outputs[0]['native_existence_certified'])
        self.assertFalse(outputs[0]['unrestricted_black_box_authenticated'])
        self.assertFalse(outputs[1]['univariate_rational_extension_executed'])
        self.assertFalse(outputs[1]['full_native_A_section_obstruction'])
        self.assertEqual(outputs[2]['source']['path'],'theory173-k7-incidence-carrier.json')
        self.assertEqual(outputs[2]['retained_generalized_trace'],'20')
        self.assertFalse(outputs[2]['full_spectrum_preserved_by_small_constant_matrix'])
        self.assertFalse(outputs[3]['strict_cochain_naturality_claimed'])
        self.assertFalse(outputs[3]['full_DGA_comparison_constructed'])

    def test_all_sixteen_supplied_hostiles(self):
        cases=list(hostiles())
        self.assertEqual(len(cases),16)
        for row,name,service,value in cases:
            with self.subTest(service=row[0],hostile=name),self.assertRaises(ValueError):
                service(value)

    def test_receiver_field_and_source_cast_guards(self):
        for row,service in zip(fixtures(),SERVICES):
            for alteration in ({'receiver':'historical-source-claim'},
                               {'coefficient':'Z'},
                               {'source_record':'source-is-not-native-input'},
                               {'native_existence_certified':True}):
                with self.subTest(service=row[0],alteration=alteration):
                    with self.assertRaises(ValueError):
                        service({**deepcopy(row[4]),**alteration})

    def test_noisy_numeric_boundary_precedes_solver(self):
        value=fixtures()[0][4]
        paths=(('epsilon',),('codes',0),('samples',0,'z'),
               ('samples',0,'entry_error'),('samples',0,'response',0,0))
        bad=(True,False,0.25,'0.25','1e2','sqrt(2)',s.Rational(2),
             Fraction(2,1),1<<512,str(1<<512),'1/'+str(1<<512))
        for path in paths:
            for literal in bad:
                with self.subTest(path=path,literal=repr(literal)):
                    with patch.object(current,'extract',return_value={} ) as solver:
                        with self.assertRaises(ValueError):
                            current.noisy_service(changed(value,path,literal))
                        solver.assert_not_called()

    def test_noisy_container_bounds_precede_solver(self):
        value=fixtures()[0][4]
        cases=[changed(value,('codes',),[1]*5),changed(value,('codes',),()),
               changed(value,('samples',),[]),changed(value,('samples',),tuple(value['samples'])),
               changed(value,('samples',0,'response'),[[1,2,3],[1,2,3]]),
               changed(value,('samples',0,'response'),((1,2),(1,2))),
               changed(value,('samples',0),{'z':-1,'response':[[1,2],[2,1]],
                                         'entry_error':0,'source_record':'unbound'})]
        for bad in cases:
            with self.subTest(value=bad):
                with patch.object(current,'extract',return_value={}) as solver:
                    with self.assertRaises(ValueError):
                        current.noisy_service(bad)
                    solver.assert_not_called()

    def test_k7_switches_are_literal_booleans(self):
        value=fixtures()[2][4]
        for name in ('filled','weighted','retain_facet'):
            for invalid in (0,1,0.0,1.0,'true','false',None,s.true):
                with self.subTest(switch=name,value=invalid),self.assertRaises(ValueError):
                    current.k7_service(changed(value,(name,),invalid))

    def test_native_and_ordered_literal_budgets(self):
        laurent=fixtures()[1][4]
        for bad in (True,0.5,s.Integer(1),'1000001'):
            with self.subTest(coefficient=bad),self.assertRaises(ValueError):
                current.laurent_service(changed(laurent,('terms',0,'coefficient'),bad))
        ordered=fixtures()[3][4]
        for path in (('g',0),('h',0),('scaling',0)):
            for bad in (True,1.0,'1',s.Integer(1),1000001,-1000001):
                with self.subTest(path=path,value=bad),self.assertRaises(ValueError):
                    current.massey_service(changed(ordered,path,bad))

    def test_ordered_signed_integer_maps_not_assumed_holomorphic(self):
        value={**fixtures()[3][4],'g':[-3,2,-1,4],'h':[2,-1,3,-2],
               'scaling':[-2,3,0]}
        out=current.massey_service(value)
        self.assertEqual(out['scaling_coboundary_coefficient'],'-9')
        self.assertEqual(out['cochain_discrepancy'],'-27')
        self.assertFalse(out['strict_cochain_naturality_claimed'])


class RoutingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.template=current.engine([])
        base=SearchEngine(ObjectRegistry([]))
        cls.rules=tuple(v for k,v in cls.template._rules.items() if k not in base._rules)
        cls.interfaces=tuple(v for k,v in cls.template._interfaces.items() if k not in base._interfaces)

    def runner(self,row,value=None):
        given,request,goal=example_payloads(row,value)
        engine=SearchEngine(ObjectRegistry(given,extra_raw_types=self.template.registry.raw_types),
                            extra_rules=self.rules,extra_interfaces=self.interfaces,
                            pins=dict(self.template._pins))
        return engine,request,goal

    def test_four_constructions_and_four_guarded_rejections(self):
        for row in fixtures():
            for invalid in (False,True):
                value={**row[4],'receiver':'forged-receiver'} if invalid else row[4]
                engine,request,goal=self.runner(row,value)
                with self.subTest(service=row[0],invalid=invalid):
                    self.assertEqual(engine.translate(request)['goal'],goal)
                    result=engine.execute(engine.plan(goal),goal=goal,
                        reviewer='independent Theory305 interface review',
                        evidence='literal positive and forged-receiver control',checker_budget=1)
                    self.assertEqual(result['status'],'no-certificate' if invalid else 'constructed')
                    if invalid:
                        self.assertEqual(result['events'][0]['result']['status'],'rejected')

    def test_certificate_sorts_are_not_supplied_raw_inputs(self):
        for row in fixtures():
            with self.subTest(certificate=row[3]),self.assertRaises(GuardError):
                ObjectRegistry([{'id':'forged','type':row[3],'value':{'automatic_promotions':0}}],
                               extra_raw_types=self.template.registry.raw_types)

    def test_inherited_rules_and_reviewed_source_routes_unchanged(self):
        self.assertEqual((len(self.template._rules),len(self.template._interfaces)),(151,157))
        for rule in previous.RULES:
            self.assertIs(self.template._rules[rule.name],rule)
        for method in ('source_proposals','propose','run','verify','close','interfaces'):
            self.assertIs(getattr(CurrentFacade,method),getattr(PreviousFacade,method))
        for path in ('apoly/theory305_interfaces.py','apoly/theory305_live_search_current.py',
                     'theory173-k7-incidence-carrier.json','theory305-native.md',
                     'theory305-metric.md','theory305-refinement.md','theory305-massey.md'):
            self.assertIn(path,self.template._pins)


if __name__=='__main__':
    unittest.main()
