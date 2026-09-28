"""Independent public literal-boundary and engine-routing review controls."""
from copy import deepcopy
from fractions import Fraction
import unittest
from unittest.mock import patch
import sympy as s
import theory305_interfaces as previous
import theory306_interfaces as current
from theory305_metric import fixture as noisy_fixture
from theory306_construction import fixture as construction_fixture
from theory303_probe import example_payloads
from theory261_search import ObjectRegistry, SearchEngine
from theory258_constructors import GuardError
from theory305_live_search_current import AtlasObjectBoundSearch as PreviousFacade
from theory306_live_search_current import AtlasObjectBoundSearch as CurrentFacade


def fixtures():
    noise, geometry=noisy_fixture(perturb=True)
    payloads=[
        ('native-marked-ruler-deformation',{'R':'1/2','rho':1,'a':'1/2','b':'-3/2',
                                          'point':[1,0,1],'direction':[0,1,1]}),
        ('finite-matrix-module-deformation',{'matrix_size':2,'projection_rank':1}),
        ('singular-marked-ruler-permitted-operations',construction_fixture()),
        ('native-separate-rational-Ore-jet',{'precision':3,'terms':[
            {'coefficient':1,'word':['s',{'inverse':[1,0,1]}]},
            {'coefficient':-1,'word':[{'inverse':[1,0,1]},'s']}]}),
        ('ordered-Heisenberg-swap',{'elements':[[3,-2,1,4],[-1,2,5,0],[2,1,-3,1]],'scales':[-2,3,1]}),
        ('shared-noisy-native-triangle-witness',{**noise,'geometry':[[str(v) for v in row] for row in geometry]}),
        ('rational-dual-load-observed-pencil',{'K':[[2,0,0],[0,2,0],[0,0,5]],'G':[[1,0,0],[0,1,0],[0,0,1]],'C':[[1],[0],[0]]})]
    return [(name,name,ins,out,{'coefficient':'Q','receiver':receiver,**payload})
            for (name,ins,out,_),(receiver,payload) in zip(current.SPECS,payloads)]


def changed(value,path,replacement):
    result=deepcopy(value);target=result
    for key in path[:-1]:target=target[key]
    target[path[-1]]=replacement
    return result


class PublicLiteralTests(unittest.TestCase):
    def test_all_seven_successful_services_and_authority(self):
        expected=['Theory306MarkedRulerDeformation-v1','Theory306FiniteModuleDeformation-v1',
                  'Theory306PermittedSingularConstruction-v1','Theory306NativeRationalPrefixJet-v1',
                  'Theory306OrderedSwapCertificate-v1','Theory306CorrelatedNativeWitness-v1',
                  'Theory306ObservedPencilCertificate-v1']
        outputs=[]
        for row,spec,schema in zip(fixtures(),current.SPECS,expected):
            with self.subTest(service=row[0]):
                value=spec[3](row[4]);outputs.append(value)
                self.assertEqual(value['schema'],schema)
                self.assertEqual(value['automatic_promotions'],0)
        self.assertFalse(outputs[0]['actual_motion_inferred'])
        self.assertFalse(outputs[1]['nonlinear_module_polynomial_lift_constructed'])
        self.assertFalse(outputs[2]['physical_continuous_motion_constructed'])
        self.assertFalse(outputs[3]['mixed_denominator_inverses_admitted'])
        self.assertFalse(outputs[4]['holomorphic_swap_claimed'])
        self.assertTrue(outputs[5]['native_existence_certified'])
        self.assertFalse(outputs[5]['unrestricted_black_box_authenticated'])
        self.assertFalse(outputs[6]['native_cellular_reduction_claimed'])
        self.assertEqual(outputs[6]['data']['minimal_observed_dimension'],1)

    def test_each_service_exact_fields_coefficient_receiver_and_source_cast(self):
        for row,spec in zip(fixtures(),current.SPECS):
            for change in ({'receiver':'historical-record'}, {'coefficient':'Z'},
                           {'source_record':'unbound-history'}, {'automatic_promotions':1}):
                with self.subTest(service=row[0],change=change),self.assertRaises(ValueError):
                    spec[3]({**row[4],**change})

    def test_one_mathematical_hostile_per_service(self):
        changes=[(('direction',),[1,0,0]),(('projection_rank',),3),
                 (('allowed',),['rational','add','mul','div']),
                 (('terms',0,'word'),[{'mixed_inverse':[1,-1]}]),
                 (('scales',0),True),(('geometry',0,1),0),
                 (('G',),[[1,0,0],[0,0,0],[0,0,1]])]
        for row,spec,(path,value) in zip(fixtures(),current.SPECS,changes):
            with self.subTest(service=row[0]),self.assertRaises(ValueError):
                spec[3](changed(row[4],path,value))

    def test_public_witness_literal_boundary_precedes_checker(self):
        value=fixtures()[5][4]
        paths=[('epsilon',),('codes',0),('geometry',0,0),('geometry',0,1),
               ('samples',0,'z'),('samples',0,'entry_error'),('samples',0,'response',0,0)]
        for path in paths:
            for bad in (True,False,0.25,'0.25','1e2','sqrt(2)',s.Integer(1),Fraction(1,2),
                        1<<512,str(1<<512),'1/'+str(1<<512)):
                with self.subTest(path=path,bad=repr(bad)):
                    with patch.object(current,'certify_witness',return_value={}) as checker:
                        with self.assertRaises(ValueError):current.witness_service(changed(value,path,bad))
                        checker.assert_not_called()

    def test_witness_container_bounds_precede_checker(self):
        value=fixtures()[5][4]
        changes=[(('codes',),[1,2,3]),(('samples',),[]),
                 (('geometry',),[[0,1]]),(('geometry',0),{'position':0,'height':1}),
                 (('samples',0,'response'),[[1,2,3],[1,2,3]])]
        for path,bad in changes:
            with patch.object(current,'certify_witness',return_value={}) as checker:
                with self.assertRaises(ValueError):current.witness_service(changed(value,path,bad))
                checker.assert_not_called()

    def test_literal_guards_on_other_numeric_services(self):
        paths=[('R',),('matrix_size',),('R',),('terms',0,'coefficient'),('elements',0,0),None,('K',0,0)]
        for row,spec,path in zip(fixtures(),current.SPECS,paths):
            if path is None:continue
            for bad in (True,0.5,s.Integer(1),'sqrt(2)'):
                with self.subTest(service=row[0],bad=repr(bad)),self.assertRaises(ValueError):
                    spec[3](changed(row[4],path,bad))

    def test_pencil_observer_shape_and_symmetry_guards(self):
        row=fixtures()[6][4]
        for change in ({'K':[[1,1,0],[0,1,0],[0,0,1]]}, {'C':[[1,0,0,0,0]]*3},
                       {'G':[[1,0,0],[0,-1,0],[0,0,1]]},
                       {'G':[[1],[0,1],[0,0,1]]}, {'C':[[1],[0]]}):
            with self.assertRaises(ValueError):current.pencil_service({**row,**change})


class RoutingReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.template=current.engine([])
        base=SearchEngine(ObjectRegistry([]))
        cls.rules=tuple(v for k,v in cls.template._rules.items() if k not in base._rules)
        cls.interfaces=tuple(v for k,v in cls.template._interfaces.items() if k not in base._interfaces)

    def test_seven_engine_successes_and_guarded_rejections(self):
        for row in fixtures():
            for invalid in (False,True):
                value={**row[4],'receiver':'forged'} if invalid else row[4]
                given,request,goal=example_payloads(row,value)
                engine=SearchEngine(ObjectRegistry(given,extra_raw_types=self.template.registry.raw_types),
                    extra_rules=self.rules,extra_interfaces=self.interfaces,pins=dict(self.template._pins))
                with self.subTest(service=row[0],invalid=invalid):
                    self.assertEqual(engine.translate(request)['goal'],goal)
                    result=engine.execute(engine.plan(goal),goal=goal,reviewer='independent Theory306 interface review',
                        evidence='explicit literals and forged receiver hostile',checker_budget=1)
                    self.assertEqual(result['status'],'no-certificate' if invalid else 'constructed')
                    if invalid:self.assertEqual(result['events'][0]['result']['status'],'rejected')

    def test_certificate_sorts_cannot_be_supplied_raw(self):
        for rule in current.RULES:
            with self.subTest(sort=rule.output),self.assertRaises(GuardError):
                ObjectRegistry([{'id':'forged','type':rule.output,'value':{}}],extra_raw_types=self.template.registry.raw_types)

    def test_rule_counts_inherited_identity_and_pin_closure(self):
        self.assertEqual((len(self.template._rules),len(self.template._interfaces)),(158,164))
        for rule in previous.RULES:self.assertIs(self.template._rules[rule.name],rule)
        for name in ('source_proposals','propose','run','verify','close','interfaces'):
            self.assertIs(getattr(CurrentFacade,name),getattr(PreviousFacade,name))
        for path in ('apoly/theory306_interfaces.py','apoly/theory306_native.py','apoly/theory306_ordered.py',
                     'apoly/theory306_metric.py','apoly/theory306_refinement.py','apoly/theory306_deformation.py',
                     'apoly/theory306_construction.py','apoly/theory306_module.py',
                     'apoly/theory305_metric.py','apoly/theory304_metric.py','theory173-k7-incidence-carrier.json',
                     'theory306-native.md','theory306-ordered.md','theory306-metric.md','theory306-refinement.md'):
            self.assertIn(path,self.template._pins)


if __name__=='__main__':unittest.main()
