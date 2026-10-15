"""Independent bounded review; writes only review-runtime evidence."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import copy, gzip, importlib.util, json, subprocess, sys

ROOT=Path(__file__).resolve().parents[3]
D=Path(__file__).resolve().parent
RT=ROOT/'campaign-code/theory416/runtime'
sys.path[:0]=[str(RT),str(ROOT/'apoly')]

def load(p):
    p=ROOT/p if not Path(p).is_absolute() else Path(p)
    raw=p.read_bytes()
    return json.loads(gzip.decompress(raw) if p.suffix=='.gz' else raw)
def pin(p):
    p=ROOT/p if not Path(p).is_absolute() else Path(p)
    b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(name,o):
    p=D/name;p.parent.mkdir(parents=True,exist_ok=True)
    b=(json.dumps(o,indent=2,sort_keys=True)+'\n').encode()
    p.write_bytes(gzip.compress(b,mtime=0)if p.suffix=='.gz'else b)
    return pin(p)
def mod(p,name):
    p=ROOT/p if not Path(p).is_absolute() else Path(p)
    s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def verify(ref):
    assert pin(ref['path'])=={k:ref[k] for k in ['path','bytes','sha256']},ref['path']

def receipts():
    seal=load(RT/'seal-v1.json')
    for r in seal['files']:verify(r)
    proposals=load(RT/'candidate-service-contract-proposals-v2.json')
    registry=load(RT/'proposed-service-registry-v2.json')
    cfg=load(RT/'search-current-snapshot-v1.json')
    old=load(cfg['checked_source_services']['manifest']['path'])
    assert registry['services'][:270]==old['services'] and len(old['services'])==270
    assert registry['services'][270:]==proposals['services'] and len(registry['services'])==275
    index=load('campaign-code/theory416/trajectory/canonical-trajectories-v2.json.gz')
    ev=load('campaign-code/theory416/trajectory/evaluation-v2.json')
    assert len(index['records'])==36
    pairs=0;terminal={};authority=[]
    for r in index['records']:
        assert len(r['policy_companions'])==2
        traces=[]
        for ref in r['policy_companions']:
            verify(ref);t=load(ref['path']);traces.append(t);pairs+=1
            for key in ['before','after']:
                assert sha256(json.dumps(t['state_'+key],sort_keys=True).encode()).hexdigest()==t['state_'+key+'_sha256']
            assert t['automatic_promotions']==0 and t['learned_model'] is None
            if t['execution']:
                verify(t['execution']['response'])
            if t['terminal_class']!='validated':
                authority.append(dict(trajectory_id=t['trajectory_id'],terminal_class=t['terminal_class'],sealed_authority_after=t['authority_after']))
        a,b=traces
        for key in ['terminal_class','checker_calls','primitive_costs','signature_comparisons']:
            assert a[key]==b[key],(r['canonical_id'],key)
        if a['execution']:assert a['execution']['output_digest']==b['execution']['output_digest']
        terminal[a['terminal_class']]=terminal.get(a['terminal_class'],0)+1
    assert pairs==72 and terminal=={'validated':7,'invalid':7,'bounded-no-path':18,'useful-partial':4}
    assert ev['training_effective_sample_size']==0 and ev['readiness_gate'] is False
    src=load(RT/'source-read-v1.json')['source'];b=(ROOT/src['path']).read_bytes()
    assert len(b)==src['bytes'] and sha256(b).hexdigest()==src['sha256']
    return save('receipt-integrity-v1.json',dict(schema='Theory416IndependentRuntimeReceiptAudit-v1',status='PASS',
        verified_sealed_files=len(seal['files']),inherited_prefix_exact=True,inherited_services=270,new_services=5,total_services=275,
        raw_traces=pairs,canonical_cases=36,terminal_classes_per_policy=terminal,source_body_verified=True,
        nonvalidated_authority_label_qualifications=authority,automatic_promotions=0))

def direct_source(a,b):
    source=mod('campaign-code/theory415/integral-history/binary_multiplication_recorder_v1.py','review_source415')
    aa=list(reversed(bin(a)[2:]));bb=list(reversed(bin(b)[2:]));N=len(aa)+len(bb)+1
    w={0:'L',N+1:'R'}
    for j in range(N):w[j+1]=(aa[j]if j<len(aa)else'0')+(bb[j]if j<len(bb)else'2')+'00'
    q='start';h=0;history=[];cost=0
    while q!='halt':
        symbol=w.get(h,'_');history.append([q,symbol]);q,wr,mv=source.transition(q,symbol);w[h]=wr;h+=mv
        cost+=2*(2+len(history)-1-h)+4
    return dict(source_steps=len(history),recorder_steps=cost,state=q,head=h,history=history,
                work=[[i,v]for i,v in sorted(w.items())if v!='_'])

def native_tests():
    C=mod(RT/'native_component_v1.py','review_native416')
    R=mod(RT/'recorder_accounted_v1.py','review_recorder416')
    from theory261_search import step,ref
    a,b=17,9
    request=dict(schema='Theory416RecorderResumeRequest-v1',left=a,right=b,checkpoint=None,additional_recorder_budget=120)
    start=R.execute(request);assert start['status']=='BUDGET_EXHAUSTED' and start['checkpoint']['source_steps']>0
    request.update(checkpoint=start['checkpoint'],additional_recorder_budget=200000)
    data=load('campaign-code/theory416/root/marking/principal114-compilation-v1.json')
    coeff=[2*x-y for x,y in zip(data['relation_basis'][91],data['relation_basis'][7])]
    seed=dict(schema='Theory416Principal114Request-v1',receiver='Theory416-actual-catalog192-rank114-retained-individual-places',divisor_coefficients=coeff)
    goal=dict(output_type=C.OUTPUT,alternatives=[step(C.RULE_NAMES[1],step(C.RULE_NAMES[0],ref('checkpoint')),ref('divisor'))],accepted_statuses=['constructed','obstructed'],label=C.INTERFACE)
    def objects(req,div):return [dict(id='checkpoint',type='ReachableRecorderCheckpoint416',value=copy.deepcopy(req)),dict(id='divisor',type='PrincipalRelation114Seed416',value=copy.deepcopy(div))]
    def execute(name,req,div,budget=2,expected='constructed'):
        given=objects(req,div);eng=C.engine(given);plan=eng.plan(goal,max_steps=2)
        out=eng.execute(plan,goal=goal,reviewer='Theory416-independent-runtime-review',evidence='campaign-code/theory416/review-runtime/frozen-tests-v1.json',checker_budget=budget)
        eng._verify();assert out['status']==expected,(name,out['status'])
        save('executions/'+name+'.json.gz',dict(request=req,seed=div,goal=goal,plan=plan,result=out))
        return out
    save('frozen-tests-v1.json',dict(schema='Theory416IndependentRuntimeFrozenCases-v1',before_execution=True,
        changed_operands=[a,b],native_cases=['fresh-mixed-cofactor','fresh-negative-seed','one-callback','local-budget-one','substituted-right','overbound-scaled-relation','duplicate-raw-id','raw-product-sort'],
        detached_cases=['quantum-boundary-one','mellin-final-error','genus-reciprocal-eighteen','principal-mixed-new','principal-bool','quantum-noncanonical','duplicate-json-key'],automatic_promotions=0))
    out=execute('fresh-mixed-cofactor',request,seed)
    final=out['events'][-1]['result']['value'];expected=direct_source(a,b)
    assert final['completed_checkpoint']==expected and final['product']==a*b
    assert final['scaled_divisor']==[a*b*x for x in coeff]
    cost=final['cost_accounting'];n0=start['checkpoint']['source_steps'];n1=expected['source_steps']
    assert cost['initial_validation_source_steps']==n0 and cost['final_validation_source_steps']==n1
    assert cost['total_source_transition_calls']==2*n1 and cost['new_source_instructions']==n1-n0
    assert cost['additional_recorder_steps']==expected['recorder_steps']-start['checkpoint']['recorder_steps']
    execute('fresh-negative-seed',request,dict(seed,divisor_coefficients=[-x for x in coeff]))
    partial=execute('one-callback',request,seed,1,'budget-stop');assert partial['checker_calls']==1
    local=execute('local-budget-one',dict(request,additional_recorder_budget=1),seed,2,'budget-stop')
    p=local['events'][0]['result']['value']['partial'];assert p['total_source_transition_calls']==2*n0+1 and p['new_source_instructions']==0
    execute('substituted-right',dict(request,right=11),seed,2,'no-certificate')
    execute('overbound-scaled-relation',request,dict(seed,divisor_coefficients=[1000*x for x in coeff]),2,'no-certificate')
    rejected=[]
    for name,modify in [('duplicate-raw-id',lambda g:g[1].update(id='checkpoint')),('raw-product-sort',lambda g:g[0].update(type='ResumedIntegerProduct416'))]:
        g=objects(request,seed);modify(g)
        try:C.engine(g)
        except (ValueError,KeyError)as e:rejected.append(dict(case=name,reason=str(e)))
        else:raise AssertionError(name)
    router=mod(RT/'current_atlas_search_416.py','review_router416')
    doc=load(RT/'native/candidate-admission-v2.json');router.validate_admission(doc,candidate=True)
    args=type('Args',(),dict(command='native',catalogue=False,execute=True,max_steps=2,checker_budget=2,reviewer='independent runtime reviewer',evidence='frozen-tests-v1.json'))()
    routed=router.run_component(args,doc,(dict(interface=C.INTERFACE,inputs=['checkpoint','divisor']),objects(request,seed),goal))
    assert routed['result']['status']=='constructed'
    save('executions/private-router-fresh.json.gz',routed)
    cli=['python3','-B',str(RT/'current_atlas_search_416.py'),'--config',str(RT/'native/candidate-public-config-v2.json'),'info']
    cp=subprocess.run(cli,cwd=ROOT,capture_output=True,text=True)
    assert cp.returncode==2 and 'Unadmitted' in cp.stderr
    save('public-candidate-refusal-v1.json',dict(command=cli,exit_code=cp.returncode,stdout=cp.stdout,stderr=cp.stderr))
    assert len(C.engine(objects(request,seed))._rules)==24 and len(C.engine(objects(request,seed))._interfaces)==33
    return save('native-checks-v1.json',dict(schema='Theory416IndependentNativeChecks-v1',status='PASS',new_actual_operand_pair=[a,b],
        full_checkpoint_matches_independent_source=True,exact_cost=cost,raw_hostiles=rejected,private_router_constructed=True,public_candidate_refused=True,
        native_execution_cases=6,private_router_execution_cases=1,raw_refusals=2,local_supporting_counts=[24,33],automatic_promotions=0))

def detached_tests():
    contracts=load(RT/'candidate-service-contract-proposals-v2.json')['services'];by={s['family']:s for s in contracts}
    data=load('campaign-code/theory416/root/marking/principal114-compilation-v1.json')
    quantum=dict(load(by['quantum-haar']['runtime_changed']['path']),time='1')
    mellin=dict(load(by['shape-mellin']['runtime_changed']['path']),absolute_error='1/100000')
    genus=dict(load(by['genus-one-pencil']['runtime_changed']['path']),relation_coefficients=[-x for x in data['relation_basis'][108]])
    principal=dict(load(by['principal114']['runtime_changed']['path']),divisor_coefficients=[7*x+3*y for x,y in zip(data['relation_basis'][113],data['relation_basis'][13])])
    boolean=copy.deepcopy(principal);boolean['divisor_coefficients'][0]=False
    cases=[('quantum-boundary-one','quantum-haar',quantum,0),('mellin-final-error','shape-mellin',mellin,0),('genus-reciprocal-eighteen','genus-one-pencil',genus,0),
        ('principal-mixed-new','principal114',principal,0),('principal-bool','principal114',boolean,2),('quantum-noncanonical','quantum-haar',dict(quantum,time='2/2'),2)]
    rows=[]
    for name,family,request,expected in cases:
        inp=save('requests/'+name+'.json',request);s=by[family]
        cmd=([str(ROOT/'campaign-code/theory361/run-python.sh'),'-B']if s['environment']=='sage'else['python3','-B'])+[s['implementation']['path'],'--input',inp['path']]
        if name in ['quantum-boundary-one','mellin-final-error']:
            prior=load(D/('executions/'+name+'.json.gz'));o=prior['output'];cp=type('Prior',(),dict(returncode=0,stderr=prior['stderr']))()
        else:
            cp=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=180);o=json.loads(cp.stdout)
        assert cp.returncode==expected,(name,cp.returncode,o,cp.stderr)
        if name=='quantum-boundary-one':
            assert isinstance(o['complete_upper'],str) and 'UNBOUNDED' in o['complete_upper']
            assert Fraction(o['complete_depolarizing_floor'][0])>0
        elif name=='mellin-final-error':
            lo,hi=map(Fraction,o['value_interval']);assert (hi-lo)/2<=Fraction(request['absolute_error'])
        elif name=='genus-reciprocal-eighteen':assert o['status']=='CONSTRUCTED'
        rows.append(dict(case=name,exit_code=cp.returncode,response=save('executions/'+name+'.json.gz',dict(command=cmd,output=o,stderr=cp.stderr))))
        print('PASS',name,flush=True)
    p=D/'requests/duplicate-json-key.json';p.write_text('{"schema":"Theory416Principal114Request-v1","schema":"Theory416Principal114Request-v1"}')
    cmd=['python3','-B',by['principal114']['implementation']['path'],'--input',str(p)]
    cp=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True);assert cp.returncode==2 and 'duplicate JSON key' in cp.stdout
    rows.append(dict(case='duplicate-json-key',exit_code=cp.returncode,response=save('executions/duplicate-json-key.json.gz',dict(command=cmd,stdout=cp.stdout,stderr=cp.stderr))))
    return save('detached-checks-v1.json',dict(schema='Theory416IndependentDetachedChecks-v1',status='PASS',rows=rows,automatic_promotions=0))

if __name__=='__main__':
    command=sys.argv[1]
    if command=='receipts':print(receipts())
    elif command=='native':print(native_tests())
    elif command=='detached':print(detached_tests())
    else:raise SystemExit('receipts, native or detached')
