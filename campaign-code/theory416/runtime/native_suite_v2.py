"""Fresh actual continuation, hostile checkpoint and native object-bound controls."""
from common_v1 import *
import sys, copy, gzip
sys.path.insert(0,str(ROOT/'apoly'))
C=module(pin(D/'native_component_v1.py'),'theory416_native_continuation')
from theory261_search import step, ref

def goal():
    return dict(output_type=C.OUTPUT, alternatives=[step(C.RULE_NAMES[1],step(C.RULE_NAMES[0],ref('checkpoint')),ref('divisor'))],
                accepted_statuses=['constructed','obstructed'], label=C.INTERFACE)

def given(request=None, seed=None):
    return [dict(id='checkpoint',type='ReachableRecorderCheckpoint416',value=copy.deepcopy(request or read(D/'requests/recorder-resume-changed-v1.json'))),
            dict(id='divisor',type='PrincipalRelation114Seed416',value=copy.deepcopy(seed or read(D/'requests/principal114-changed-v1.json')))]

def execute(objects, budget=2, max_steps=2):
    eng=C.engine(objects)
    plan=eng.plan(goal(),max_steps=max_steps)
    attempts=[0]
    original=C.producers
    def measured_producers():
        rec, principal=original()
        construct=principal.construct
        def measured(z):
            attempts[0]+=1
            return construct(z)
        principal.construct=measured
        return rec, principal
    C.producers=measured_producers
    try:
        result=eng.execute(plan,goal=goal(),reviewer='Theory416-runtime-self-check',evidence='campaign-code/theory416/runtime/native/frozen-cases-v2.json',checker_budget=budget)
    finally:
        C.producers=original
    eng._verify()
    costs={k:0 for k in ['initial_validation_source_steps','final_validation_source_steps','total_validation_source_steps','new_source_instructions',
                       'source_transition_probes','speculative_budget_probe_count','total_source_transition_calls','additional_recorder_steps','principal_constructor_calls']}
    for e in result['events']:
        v=e['result']['value']
        if v.get('sort') in ['ResumedIntegerProduct416','RecorderContinuationPartial416']:
            run=v.get('execution',v.get('partial'))
            for k in costs:
                costs[k]+=run.get(k,0)
        elif v.get('sort')==C.OUTPUT:
            costs['principal_constructor_calls']+=v['exact_constructor_calls']
    costs['principal_constructor_calls']=attempts[0]
    return dict(plan=plan,result=result,primitive_costs=costs)

def main():
    req=read(D/'requests/recorder-resume-changed-v1.json');seed=read(D/'requests/principal114-changed-v1.json')
    neg=dict(seed,divisor_coefficients=[-x for x in seed['divisor_coefficients']])
    bad=copy.deepcopy(req);bad['checkpoint']['history'][2][1]='R'
    substituted=dict(req,left=61)
    boolean=copy.deepcopy(req);boolean['checkpoint']['head']=True
    extra=copy.deepcopy(req);extra['checkpoint']['oracle_product']=1357
    zero=read(D/'requests/recorder-zero-complete-v1.json')
    cases=[('zero-product-nonrelation',given(zero,dict(seed,divisor_coefficients=[1]+[0]*191)),2,2,'no-certificate'),('sealed-continuation',given(),2,2,'constructed'),('negative-cofactor-seed',given(seed=neg),2,2,'constructed'),
           ('callback-zero',given(),0,2,'budget-stop'),('callback-one',given(),1,2,'budget-stop'),
           ('local-one',given(dict(req,additional_recorder_budget=1)),2,2,'budget-stop'),
           ('planner-one',given(),2,1,'budget-stop'),('history-tamper',given(bad),2,2,'no-certificate'),
           ('input-substitution',given(substituted),2,2,'no-certificate'),('boolean-head',given(boolean),2,2,'no-certificate'),
           ('unknown-checkpoint-field',given(extra),2,2,'no-certificate'),
           ('wrong-principal-receiver',given(seed=dict(seed,receiver='other-K3')),2,2,'no-certificate'),
           ('nonrelation-seed',given(seed=dict(seed,divisor_coefficients=[1]+[0]*191)),2,2,'no-certificate')]
    freeze=put('native/frozen-cases-v2.json',dict(schema='Theory416FrozenNativeCases-v1',before_execution=True,goal=goal(),
        cases=[dict(name=n,given=g,checker_budget=b,max_steps=m,expected_status=s) for n,g,b,m,s in cases],automatic_promotions=0))
    rows=[]
    for n,g,b,m,s in cases:
        out=execute(g,b,m)
        assert out['result']['status']==s,(n,out['result']['status'],s)
        artifact=put('native/'+n+'-execution-v2.json.gz',out)
        rows.append(dict(name=n,status=s,checker_calls=out['result']['checker_calls'],primitive_costs=out['primitive_costs'],execution=artifact))
    eng=C.engine(given())
    assert len(eng._rules) == 24 and len(eng._interfaces) == 33
    put('native-review-v2.json',dict(schema='Theory416NativeSelfReview-v1',status='PASS',cases=rows,frozen_cases=freeze,automatic_promotions=0,
        source_transfer=pin(D/'source-read-v1.json'), local_supporting_engine_rules=24,local_supporting_engine_interfaces=33,
        inherited_Source_rules=427,inherited_Source_interfaces=439,inherited_Euler389_rules=3,inherited_Euler389_interfaces=1,
        inherited_Recorder415_rules=2,inherited_Recorder415_interfaces=1,inherited_current_rule_union=432,inherited_current_interface_union=441,
        candidate_additional_rules=2,candidate_additional_interfaces=1,proposed_current_rule_union=434,proposed_current_interface_union=442,
        admitted_new_native_ports=0,cross_component_casts=0,engine_contract_digest=eng._rules_digest,dependencies=[pin(p) for p in sorted(eng._pins)],
        remaining='Explicit two-step lowering only; no general AST interpreter, arbitrary program dispatcher, atomic dependency snapshot or ABA mutation-history certification.'))
    print('PASS',len(rows),'native controls; inherited public union432/441 unchanged, candidate union434/442')

if __name__=='__main__':main()
