"""Fresh object-bound native controls and measured primitive accounting."""
from pathlib import Path
from hashlib import sha256
from dataclasses import replace
from types import SimpleNamespace
import sys,json,gzip,copy,importlib.util
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'));sys.path.insert(0,str(D))
import current_atlas_search_415 as router
from theory261_search import step,ref,digest
from theory258_constructors import GuardError

def pin(p):
    p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def put(name,obj):
    p=D/name;p.parent.mkdir(parents=True,exist_ok=True);raw=(json.dumps(obj,sort_keys=True,indent=2)+'\n').encode()
    p.write_bytes(gzip.compress(raw,mtime=0) if p.suffix=='.gz' else raw);return pin(p)
spec=importlib.util.spec_from_file_location('admitted_recorder_principal415',ROOT/router.COMPONENT);C=importlib.util.module_from_spec(spec);spec.loader.exec_module(C)
seed=json.loads((ROOT/'campaign-code/theory415/root/marking/sixty-quartic-principal-request-v1.json').read_text())
def given(a=7,b=11,budget=20000000,relation=None):
    return [dict(id='raw_product',type=router.RAWS[0],value=dict(schema='Theory415BinaryMultiplicationRecorderRequest-v1',left=a,right=b,recorder_step_budget=budget)),dict(id='raw_divisor',type=router.RAWS[1],value=copy.deepcopy(seed if relation is None else relation))]
def goal():
    return dict(output_type=router.OUTPUT,alternatives=[step(router.RULES[1],step(router.RULES[0],ref('raw_product')),ref('raw_divisor'))],accepted_statuses=['constructed','obstructed'],label=router.INTERFACE)

eng=C.engine(given());dependencies=[pin(p) for p in sorted(eng._pins)]
for p in ['campaign-code/theory415/runtime/current_atlas_search_415.py','apoly/current_atlas_search_389.py','apoly/theory368_search.py','apoly/reviewed_frontier_qualified.py','campaign-code/theory415/runtime/policy_bound_search_415.py','AGENTS.md','discovery-frontier/policy-history/before-paper-execution-v1/AGENTS.md']:
    if p not in {x['path'] for x in dependencies}:dependencies.append(pin(p))
doc=dict(schema='Theory415NativeCompositionAdmission-v1',status='CANDIDATE-NATIVE-COMPOSITION',root_adjudicated=False,automatic_promotions=0,component='RecorderPrincipal415',entrypoint='apoly/current_atlas_search_415.py',component_entrypoint=router.COMPONENT,rules=router.RULES,interfaces=[router.INTERFACE],raw_types=router.RAWS,dependencies=dependencies,evidence=[pin('campaign-code/theory415/root/native-composition/derivation-v1.md'),pin('campaign-code/theory415/root/native-composition/prospective-v1.json')],mathematical_review=None,runtime_review=None,public_router_review=None)
doc['engine_contract_digest']=eng._rules_digest
candidate=put('native/candidate-admission-v1.json',doc);router.validate_admission(doc,candidate=True)
try:router.validate_admission(doc)
except ValueError:public_candidate_rejected=True
else:raise AssertionError('candidate received public admission')
cfg=json.loads((D/'search-current-snapshot-v1.json').read_text());cfg[router.CONFIG_KEY]=dict(component='RecorderPrincipal415',admission=candidate,automatic_promotions=0)
put('native/candidate-public-config-v1.json',cfg)
negseed=copy.deepcopy(seed);negseed['divisor_coefficients']=[-2*x for x in seed['divisor_coefficients']]
badseed=copy.deepcopy(seed);badseed['divisor_coefficients']=[1]+[0]*59
wrongseed=copy.deepcopy(seed);wrongseed['receiver']='substituted-K3'
cases=[('fresh-positive',given(),2,2,'constructed'),('fresh-negative-seed',given(19,23,relation=negseed),2,2,'constructed'),('fresh-zero',given(0,31),2,2,'constructed'),('global-zero',given(),0,2,'budget-stop'),('global-one',given(),1,2,'budget-stop'),('local-recorder-stop',given(19,23,10),2,2,'budget-stop'),('planner-one',given(),2,1,'budget-stop'),('scaled-bound',given(511,509),2,2,'no-certificate'),('nonrelation-even-at-zero',given(0,11,relation=badseed),2,2,'no-certificate'),('wrong-receiver',given(relation=wrongseed),2,2,'no-certificate'),('boolean-operand',given(True,11),2,2,'no-certificate')]
put('native/frozen-independent-cases-v1.json',dict(schema='Theory415FrozenIndependentNativeCases-v1',before_execution=True,cases=[dict(name=n,given=g,checker_budget=b,max_steps=m,expected_status=s) for n,g,b,m,s in cases],explicit_goal=goal(),automatic_promotions=0))
rows=[]
for name,objects,budget,maxsteps,expected in cases:
    counters=dict(recorder_invocations=0,principal_constructor_attempts=0)
    original_r,original_p=C.recorder.execute,C.principal.construct
    def measured_r(z):counters['recorder_invocations']+=1;return original_r(z)
    def measured_p(z):counters['principal_constructor_attempts']+=1;return original_p(z)
    C.recorder.execute=measured_r;C.principal.construct=measured_p
    try:
        eng=C.engine(objects);plan=eng.plan(goal(),max_steps=maxsteps)
        result=eng.execute(plan,goal=goal(),reviewer='Theory415-independent-runtime-review',evidence='runtime/native/frozen-independent-cases-v1.json',checker_budget=budget);eng._verify()
    finally:C.recorder.execute=original_r;C.principal.construct=original_p
    assert result['status']==expected,(name,result['status'])
    source_steps=recorder_steps=0
    for event in result['events']:
        value=event['result']['value']
        if value.get('sort')=='RecordedIntegerProduct415':
            execution=value['execution'];source_steps=execution['source_steps'];recorder_steps=execution['recorder_steps']
            assert source_steps==len(execution['source_macro_history'])
            assert recorder_steps==sum(2*(2+i-row['next_head'])+4 for i,row in enumerate(execution['source_macro_history']))==sum(execution['rule_counts'])
        elif value.get('sort')=='RecorderPartial415':source_steps=value['partial']['source_steps'];recorder_steps=value['partial']['recorder_steps']
    counters.update(source_steps=source_steps,recorder_steps=recorder_steps)
    if expected=='constructed':
        ans=result['result'];n=objects[0]['value']['left']*objects[0]['value']['right']
        assert ans['scaled_divisor']==[n*x for x in objects[1]['value']['divisor_coefficients']]
        data=json.loads((ROOT/C.principal.DATA).read_text());exps=[0]*len(data['generator_functions'])
        for f in ans['rational_function']['factors']:exps[f['index']]=f['exponent']
        assert C.principal.rowmul(exps,data['function_divisors'])==ans['scaled_divisor']
        assert sum(e*w for e,w in zip(exps,data['homogeneous_weights']))==0
        assert counters['principal_constructor_attempts']==2
    if name in ['global-zero','planner-one']:assert sum(counters.values())==0
    if name=='global-one':assert counters['recorder_invocations']==1 and counters['principal_constructor_attempts']==0 and len(result['partial_constructions'])==1
    if name=='local-recorder-stop':assert counters['principal_constructor_attempts']==0 and not result['partial_constructions']
    payload=put('native/'+name+'-execution-v1.json.gz',dict(given=objects,goal=goal(),plan=plan,execution=result,measured_primitive_costs=counters,instrumentation='Transparent in-process counters delegate to the unmodified mathematical callable; primary source bytes unchanged.'))
    rows.append(dict(case=name,status=result['status'],checker_calls=result['checker_calls'],partial_constructions=len(result['partial_constructions']),primitive_costs=counters,receipt=payload))

guards=[]
for sort in ['RecordedIntegerProduct415','PrincipalPower60_415','Source','RecorderPartial415']:
    try:C.engine([dict(id='injected',type=sort,value=dict(product=77))])
    except GuardError as e:guards.append(dict(case='raw-'+sort,status='rejected',checker_calls=0,reason=str(e)))
    else:raise AssertionError('raw intermediate admitted')
for control in ['contract','dependency','expected-goal','rehashed-plan','stale-raw-digest']:
    try:
        objects=given()
        if control=='stale-raw-digest':objects[0]['digest']='0'*64
        eng=C.engine(objects);plan=eng.plan(goal(),max_steps=2);expected=goal()
        if control=='contract':eng._rules[router.RULES[1]]=replace(eng._rules[router.RULES[1]],contract_id='unreviewed-contract')
        if control=='dependency':eng._pins[C.RECORDER]='0'*64
        if control=='expected-goal':expected['label']='different-object-bound-goal'
        if control=='rehashed-plan':plan['candidates'][0]['steps'][-1]['inputs'].reverse();plan['digest']=digest({k:v for k,v in plan.items() if k!='digest'})
        eng.execute(plan,goal=expected,reviewer='review',evidence='hostile',checker_budget=2)
    except GuardError as e:guards.append(dict(case=control,status='rejected',checker_calls=0,reason=str(e)))
    else:raise AssertionError(control+' guard bypassed')

# The actual proposed router runs its private candidate path on a fresh request.
objects=given(13,17);gp=put('native/public-ready-given-v1.json',objects);qp=put('native/public-ready-request-v1.json',dict(interface=router.INTERFACE,inputs=['raw_product','raw_divisor']));ep=put('native/public-ready-goal-v1.json',goal())
args=SimpleNamespace(command='native',catalogue=False,execute=True,max_steps=2,checker_budget=2,reviewer='Theory415-private-router-review',evidence='runtime/prospective-v1.json')
rr=router.run_component(args,router.validate_admission(doc,candidate=True),(dict(interface=router.INTERFACE,inputs=['raw_product','raw_divisor']),objects,goal()))
assert rr['result']['status']=='constructed' and rr['result']['result']['product']==221
put('native/private-router-execution-v1.json.gz',rr)
out=dict(schema='Theory415IndependentNativeReview-v1',status='PASS',automatic_promotions=0,public_admission=False,candidate_admission=candidate,checks=rows,guards=guards,public_candidate_rejected=public_candidate_rejected,actual_new_rule_count=2,actual_new_interface_count=1,local_supporting_engine_rules=len(eng._rules),local_supporting_engine_interfaces=len(eng._interfaces),primitive_counter_limit='Callbacks, source transitions, recorder transitions and constructor attempts are distinct; equal callback budgets are not equal primitive cost across unrelated families.',atomic_snapshot_or_ABA_guarantee=False)
put('native-review-v1.json',out)
print('PASS fresh native composition controls and actual primitive costs')
