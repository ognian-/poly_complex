"""Inactive integration review: isolated verification override, never activation."""
from pathlib import Path
from copy import deepcopy
from unittest.mock import patch
import json,hashlib
import theory359_services as service
import theory359_interfaces as interfaces
import theory359_receivers as receivers
import theory359_adjudication as adjudication
import theory359_live_search_current as live
from theory261_search import ObjectRegistry,SearchEngine
from theory258_constructors import GuardError

D=Path(__file__).resolve().parent
ROOT=D.parents[3]
freeze=json.loads((D/'final-draft-freeze.json').read_text())
codepins={r['path']:r['sha256'] for r in freeze['files'] if r['path'].startswith('apoly/')}
codepins.update({r['path']:r['sha256'] for r in json.loads((D/'live-source-refreeze.json').read_text())['files']})
runtime_modules={'theory359_services','theory359_interfaces','theory359_receivers',
                 'theory359_adjudication','theory359_binding_search',
                 'theory359_live_search_current','theory359_search','theory359_work2',
                 'theory359_metric','theory359_periods','theory359_periods_checked',
                 'theory359_field_measure','theory359_hermitian_descent'}
codepins={p:s for p,s in codepins.items() if Path(p).stem in runtime_modules}
service_sha=codepins['apoly/theory359_services.py']
assert service.DEPENDENCY_SHA=='PENDING'
pending=[]
for family in service.OUTPUTS:
    try:getattr(service,family)({})
    except ValueError as exc:
        assert 'unreviewed dependency boundary' in str(exc)
        pending.append(family)
    else:raise AssertionError('Physical PENDING accepted '+family)

rows,m=adjudication.records()
new=[r for r in rows if r['id'].startswith('t359-binding-')]
assert len(rows)==59 and len(new)==13 and len(interfaces.SPECS)==10
parent=json.loads((ROOT/m['parent_manifest']['path']).read_text())
inherited=[json.loads(s) for s in (ROOT/parent['records']['path']).read_text().splitlines()]
assert rows[:46]==inherited and len(inherited)==46
profiles=[];given=[]
for row in new:
    b=row['native_binding'];inputs=json.loads((ROOT/b['input_path']).read_text())
    goal=json.loads((ROOT/b['goal_path']).read_text())
    request=json.loads((ROOT/b['request_path']).read_text())
    assert len(inputs)==1 and inputs[0]['type']==b['input_sort']
    assert type(inputs[0]['value']['automatic_promotions']) is int and inputs[0]['value']['automatic_promotions']==0
    assert goal['output_type']==b['output_sort']
    assert request['interface']==b['interface'] and request['inputs']==[inputs[0]['id']]
    assert row['source_card_cast'] is False and row['universal_benchmark_discharge'] is False
    given+=inputs;profiles.append((row,inputs[0],goal,request))

checks=0
def inactive_review_verify():
    global checks
    for path,sha in codepins.items():
        assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==sha,'Changed draft '+path
    checks+=1
    assert service.DEPENDENCY_SHA=='PENDING'

gate_sorts=['GlobalAlgebraicCycleRealization','NativeCategoricalKahlerComparison',
            'EquivariantGlobalization','PerfectoidComparisonNerve',
            'CycleClassMap','AlgebraicCycleFamily','FilteredPeriodComparison',
            'OffDiagonalResponse','GeometricMorphism','SameObjectComparison',
            'NonlinearMomentCorrespondence','EquivariantChainMap','MeasurableBoundaryMap',
            'GlobalBuildingMorphism','RigidityRealization','FiniteFreeCondensedComparison',
            'SolidBaseChange','TensorLimitExchange','PerfectoidRealization']
constructed=[];typed_rejections=0
with patch.object(service,'verify',inactive_review_verify):
    engine=SearchEngine(ObjectRegistry(given,extra_raw_types=interfaces.RAW_TYPES),
                        extra_rules=interfaces.RULES,extra_interfaces=interfaces.INTERFACES,pins=codepins)
    for row,obj,goal,request in profiles:
        bound=engine.translate(request)
        assert bound['status']=='bound' and bound['goal']['output_type']==goal['output_type']
        result=engine.search(goal,reviewer='inactive integration reviewer',
                             evidence='frozen13 literal profiles; isolated in-memory review verification, not activation',checker_budget=1)
        assert result['status']=='constructed' and result['checker_calls']==1
        normalized=result['result']
        actual=normalized['analysis']['result']
        assert normalized['accepted'] is True and type(normalized['automatic_promotions']) is int and normalized['automatic_promotions']==0
        assert actual['accepted'] is True and actual['output_sort']==row['native_binding']['output_sort']
        assert type(actual['automatic_promotions']) is int and actual['automatic_promotions']==0
        constructed.append({'profile':row['native_binding']['profile'],'interface':request['interface'],'output_sort':actual['output_sort'],'status':'constructed','authority':'inactive integration probe only'})
        print('inactive profile',row['native_binding']['profile'],'constructed',flush=True)
        for target in gate_sorts:
            bad=deepcopy(goal);bad['output_type']=target
            try:engine.plan(bad)
            except GuardError:typed_rejections+=1
            else:raise AssertionError('Standing-sort cast '+target)
    families={fn.__name__:obj['value'] for row,obj,goal,request in profiles for name,ins,outs,fn in interfaces.SPECS if name==request['interface']}
    source_card={'schema':'SourceCard','source_paper':'2602.16599v1','automatic_promotions':0,'source_card_cast':True}
    source_rejections=[]
    for family,packet in families.items():
        for label,bad in [('SourceCard',source_card),('wrong schema',dict(packet,schema='SourceCard')),('bool promotions',dict(packet,automatic_promotions=False))]:
            try:getattr(service,family)(deepcopy(bad))
            except (ValueError,TypeError,KeyError):source_rejections.append({'family':family,'control':label})
            else:raise AssertionError('Input cast accepted '+family+' '+label)
    output_rejections=[]
    for family,sort in service.OUTPUTS.items():
        for label,bad in [('nonliteralaccepted',{'accepted':1,'output_sort':sort,'automatic_promotions':0}),
                          ('source output',{'accepted':True,'output_sort':'SourceCard','automatic_promotions':0}),
                          ('boolzero',{'accepted':True,'output_sort':sort,'automatic_promotions':False}),
                          ('promotion',{'accepted':True,'output_sort':sort,'automatic_promotions':1})]:
            with patch.object(receivers,family,return_value=bad):
                try:getattr(service,family)({})
                except ValueError:output_rejections.append({'family':family,'control':label})
                else:raise AssertionError('Output cast accepted '+family+' '+label)
    proper=json.loads((D/'proper-galois-input.json').read_text())
    changed=service.galois_norm(proper)['analysis']['result']
    assert changed['basis_gram_determinant']==16 and changed['fixed_mod_norm_order']==4 and changed['anti_mod_difference_order']==2
    assert changed['fixed_mod_norm_smith']==[1]*10+[2,2]
    gram=deepcopy(families['hermitian']);gram.update(planes=proper['planes'],mode='gram',thickness=None)
    changed_gram=service.hermitian(gram)['analysis']['result']
    assert changed_gram['determinant']==16 and changed_gram['possible_integral_overlattice_index_upper']==4
    gram.update(mode='finite-thickness',thickness=3)
    try:service.hermitian(gram)
    except ValueError:unsupported_thickness=True
    else:raise AssertionError('Wrong Smith finite thickness accepted')

assert service.DEPENDENCY_SHA=='PENDING'
for family in service.OUTPUTS:
    try:getattr(service,family)({})
    except ValueError as exc:assert 'unreviewed dependency boundary' in str(exc)
    else:raise AssertionError('Override leaked '+family)
assert hashlib.sha256((ROOT/'apoly/theory359_services.py').read_bytes()).hexdigest()==service_sha

# Advisory visibility and source federation do not invoke native constructors.
visibility=[]
for row,obj,goal,request in profiles:
    b=row['native_binding'];q='interface '+b['interface']+' '+b['profile']
    hit=adjudication.query(q,limit=16)
    assert row['id'] in [r['id'] for r in hit['matches']]
    assert hit['query_executes_constructors'] is False and hit['native_checker_calls']==0
    assert hit['source_card_cast'] is False and hit['native_input_inferred_from_question'] is False
    assert all(r['native_binding']['interface']==b['interface'] for r in hit['matches'])
    visibility.append({'profile':b['profile'],'declared_interface_visible':True,'checker_calls':0})
try:ObjectRegistry([{'id':'card','type':'SourceCard','value':source_card}],extra_raw_types=interfaces.RAW_TYPES)
except GuardError:unregistered_source_rejected=True
else:raise AssertionError('SourceCard registered as native input')

class Parent:
    def __init__(self):self.calls=0
    def query(self,question,limit=4):
        self.calls+=1
        return {'source_cards':[{'id':'oldcard','authority':'source-scoped'}],
                'disagreements':['retained disagreement'],'warnings':['retained warning']}
parent=Parent();verifications=[]
source=live.Source(parent,lambda:verifications.append('verify'))
out=source.query('interface actual-hermitian-galois-norm hermitian-galois-norm',limit=4)
assert parent.calls==1 and len(verifications)==2
assert out['disagreements']==['retained disagreement'] and out['warnings']==['retained warning']
assert out['source_cards']==[{'id':'oldcard','authority':'source-scoped'}]
before=parent.calls
try:source.query('test',invalid_intent='bogus')
except TypeError:pass
else:raise AssertionError('Unknown intent accepted')
assert parent.calls==before
for question,intent in [('input ActualHermitianFourfoldInput359 input ActualInseparableMilnorInput359',{}),('test',{'output_sort':'UnregisteredNativeSort'})]:
    old_calls,old_verify=parent.calls,len(verifications)
    try:source.query(question,**intent)
    except ValueError:pass
    else:raise AssertionError('Conflicting/unknown typed intent accepted')
    assert parent.calls==old_calls and len(verifications)==old_verify
contexts=json.loads((ROOT/'theory359-question-context.json').read_text())
assert len(contexts['rows'])==63
for row in contexts['rows']:
    answer=live.question_context(row['question'])
    assert row in answer['rows'] and answer['automatic_promotions']==0
assert live.question_context('not a registered original question')['rows']==[]

receipt={'schema':'Theory359InactiveIntegrationReviewProbe-v1','automatic_promotions':0,
 'activation_performed':False,'physical_dependency_sha_literal':'PENDING',
 'verification_override':'isolated process: service.verify checks frozen current359 code pins; no physicalactivation or inheritedservice override',
 'unactivated_service_sha256':service_sha,'review_verification_calls':checks,
 'physical_pending_rejections_before':pending,'physical_pending_rejections_after':pending,
 'registry_record_count':59,'inherited_records_identical':46,'new_interfaces':10,'new_profiles':13,
 'constructed_profiles':constructed,'standing_global_and_hardgate_sorts':gate_sorts,
 'typed_standing_sort_rejections':typed_rejections,'source_input_rejections':source_rejections,
 'constructor_output_rejections':output_rejections,
 'proper_galois_basis_dynamic_invariants':{'gram_determinant':16,'norm_quotient':'(Z/2)^2','difference_quotient':'Z/2'},
 'proper_hermitian_basis_dynamic_invariants':{'gram_determinant':16,'possible_integral_overlattice_index_upper':4,'unsupported_finite_thickness_rejected':unsupported_thickness},
 'advisory_visibility':visibility,'unregistered_SourceCard_rejected':unregistered_source_rejected,
 'source_federation_cards_disagreements_warnings_preserved':True,
 'unknown_intent_rejected_before_federation':True,'verify_before_and_after_federation':True,
 'conflicting_or_unknown_sort_intent_zero_federation_and_verify_work':True,
 'exact_original_question_context_count':63,'no_context_inferred_for_unknown_question':True,
 'nonclaims':['No activation','No complete livebackend execution before dependency closure','No new mathematical proof replay beyond integration inputs','No standinggate discharge']}
(D/'inactive-probe-receipt.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print('PASS13 inactive profiles,247 standing-sort casts,30 input/40output guardcontrols, properbasis invariants,59registry/63context; physicalPENDING remains rejected',flush=True)
