"""Pure hostile controls: no opening fixtures, ledger writes or authority claims."""
from pathlib import Path
import copy,json,sys,ast
D=Path(__file__).resolve().parent;R=D.parents[2]
sys.path.append(str(R/'campaign-code/theory417/publication-engineering'))
from opening_count_partition_v1 import derive
from predecessor_invariants_v1 import verify_native,NATIVE_KEYS
from prepare_baseline_advisory_v1 import validate_goal_transition
from discussion_guards_v1 import validate_supplement,validate_registration
from hashlib import sha256
controls=[]
def reject(name,f):
    try:f()
    except (ValueError,AssertionError,KeyError,TypeError):controls.append(name)
    else:raise AssertionError('Hostile accepted: '+name)

def main():
    contexts=[dict(commitment_id='p',facet_id='a'),dict(commitment_id='p',facet_id='b')]
    view=dict(all_historical_pairs=[['p','a'],['p','b']],operative_pairs=[['p','a']],completed_local_pairs=[['p','b']])
    assert derive(contexts,view)['active_contexts']==1
    for name,change in [('overlapping-partition',lambda v:v['completed_local_pairs'].append(['p','a'])),('duplicate-pending',lambda v:v['operative_pairs'].append(['p','a'])),('lost-completed',lambda v:v.update(completed_local_pairs=[])),('extra-facet',lambda v:v['all_historical_pairs'].append(['p','c']))]:
        v=copy.deepcopy(view);change(v);reject(name,lambda:derive(contexts,v))
    goal=dict(status='active',createdAt=2,objective='Campaigns418–422');prior=dict(status='complete',createdAt=1,objective='Campaigns414–417')
    assert validate_goal_transition(goal,prior)
    for name,key,val in [('goal-already-complete','status','complete'),('same-creation','createdAt',1),('same-objective','objective',prior['objective']),('wrong-batch','objective','Campaign419')]:
        v=copy.deepcopy(goal);v[key]=val;reject(name,lambda:validate_goal_transition(v,prior))
    badprior=dict(prior,status='active');reject('predecessor-goal-still-active',lambda:validate_goal_transition(goal,badprior))
    cfg=json.loads((R/'theory417-search-current-v1.json').read_bytes())
    route=cfg['policy_bound_native_search'];pins={r['path']:r for r in route.values() if type(r)is dict and set(r)=={'path','bytes','sha256'}}
    roles=dict(native_composition_admission=cfg[NATIVE_KEYS[0]]['admission'],native_recorder_principal_admission=cfg[NATIVE_KEYS[1]]['admission'],native_recorder_continuation_admission=cfg[NATIVE_KEYS[2]]['admission'],native_principal_product_admission=cfg[NATIVE_KEYS[3]]['admission'])
    cap=dict(native_installation=dict(entrypoint=cfg['entrypoint'],policy_bound_native_search=route,extensions={k:cfg[k] for k in NATIVE_KEYS},current_entrypoint_rule_union=436,current_entrypoint_interface_union=443),roles=roles)
    verify_native(cfg,cap,lambda ref:None,lambda path:pins[path])
    for name,change in [('missing-PrincipalProduct417',lambda c:c.pop(NATIVE_KEYS[3])),('native-count-treated-as-Source',lambda c:c['runtime_revision'].update(native_rules=436)),('drop-RecorderContinuation416',lambda c:c.pop(NATIVE_KEYS[2])),('change-product-contract',lambda c:c[NATIVE_KEYS[3]].update(engine_contract_digest='0'*64)),('wrong-native-owner',lambda c:c[NATIVE_KEYS[3]].update(replaces_source_owner=True)),('allow-cross-component-cast',lambda c:c[NATIVE_KEYS[3]].update(cross_component_casts=1)),('old-frontend',lambda c:c.update(entrypoint='apoly/current_atlas_search_416.py'))]:
        c=copy.deepcopy(cfg);change(c);reject(name,lambda:verify_native(c,cap,lambda ref:None,lambda path:pins[path]))
    s=dict(schema='Theory418DiscussionSupplement-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,predecessor_scope={'test':'scope'},commitments=[dict(id='q',persistent_question_id='persistent-q',question='What is the producer?',success_predicate='Exact receiver comparison',consumer_test_ordinals=[1],parent_bindings=[dict(commitment_id='p',facet_id='a')],guards=['Specified receiver only'],source_refs=[{'test':'pin'}])])
    validate_supplement(s,{'test':'scope'},view,[dict(ordinal=1)],lambda ref:True)
    for name,change in [('unadjudicated-supplement',lambda v:v.update(root_adjudicated=False)),('unknown-parent',lambda v:v['commitments'][0]['parent_bindings'][0].update(facet_id='c')),('lost-consumer',lambda v:v['commitments'][0].update(consumer_test_ordinals=[])),('duplicate-question',lambda v:v['commitments'].append(dict(v['commitments'][0],id='other'))),('duplicate-row-id',lambda v:v['commitments'].append(dict(v['commitments'][0],persistent_question_id='other'))),('wrong-ordinal',lambda v:v['commitments'][0].update(consumer_test_ordinals=[2])),('no-guards',lambda v:v['commitments'][0].update(guards=[]))]:
        v=copy.deepcopy(s);change(v);reject(name,lambda:validate_supplement(v,{'test':'scope'},view,[dict(ordinal=1)],lambda ref:True))
    reject('changed-source-pin',lambda:validate_supplement(s,{'test':'scope'},view,[dict(ordinal=1)],lambda ref:False))
    before=b'{"sequence":1}\n';suppref=dict(path='fixture-supplement',bytes=1,sha256='fixture')
    event=dict(schema='ResearchCommitmentEvent-v1',sequence=2,event='change',automatic_promotions=0,evidence=[suppref],changes=dict(commitment_ids=['p']))
    raw=before+(json.dumps(event)+'\n').encode();pre=dict(path='fixture-ledger',bytes=len(before),sha256=sha256(before).hexdigest(),events=1)
    reg=dict(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,supplement=suppref,ledger_before=pre,ledger_after=dict(path='fixture-ledger',bytes=len(raw),sha256=sha256(raw).hexdigest(),events=2),event_sequences=[2])
    assert validate_registration(reg,suppref,pre,raw,lambda ref:s)==raw
    for name,change in [('registration-unadjudicated',lambda v:v.update(root_adjudicated=False)),('registration-wrong-hash',lambda v:v['ledger_after'].update(sha256='0'*64)),('registration-wrong-sequence',lambda v:v.update(event_sequences=[3])),('registration-wrong-boundary',lambda v:v['ledger_after'].update(events=3)),('registration-wrong-supplement',lambda v:v.update(supplement={}))]:
        v=copy.deepcopy(reg);change(v);reject(name,lambda:validate_registration(v,suppref,pre,raw,lambda ref:s))
    wrong=copy.deepcopy(event);wrong.update(event='register');wrongraw=before+(json.dumps(wrong)+'\n').encode();v=copy.deepcopy(reg);v['ledger_after'].update(bytes=len(wrongraw),sha256=sha256(wrongraw).hexdigest())
    reject('registration-invents-broad-parent',lambda:validate_registration(v,suppref,pre,wrongraw,lambda ref:s))
    for p in D.glob('*.py'):ast.parse(p.read_text())
    return dict(schema='Theory418PureOpeningGuardValidation-v1',status='PASS-ADVISORY',hostile_controls=controls,hostile_controls_passed=len(controls),actual_opening_performed=False,root_inputs_fabricated=False,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0)
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
