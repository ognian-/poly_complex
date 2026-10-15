"""Prospective two-step typed native execution on changed actual inputs."""
from pathlib import Path
from hashlib import sha256
import sys,json,gzip,copy
ROOT=Path(__file__).resolve().parents[4];D=Path(__file__).parent
sys.path.insert(0,str(ROOT/'apoly'));sys.path.insert(0,str(D))
import component_v1 as C
from theory258_constructors import GuardError
seed=json.load(open(ROOT/'campaign-code/theory415/root/marking/sixty-quartic-principal-request-v1.json'))
def given(a,b,budget=20000000,relation=None):
    return [dict(id='multiplication',type='BinaryProductRequest415',value=dict(schema='Theory415BinaryMultiplicationRecorderRequest-v1',left=a,right=b,recorder_step_budget=budget)),
        dict(id='principal_seed',type='PrincipalRelation60Seed415',value=copy.deepcopy(seed if relation is None else relation))]
def run(name,objects,budget,expected,product=None):
    eng=C.engine(objects);goal=eng.bind('Recorded-principal-power415',['multiplication','principal_seed']);plan=eng.plan(goal,max_steps=2)
    out=eng.execute(plan,goal=goal,reviewer='Theory415-root-private-prospective-probe',evidence='prospective-v1.json and actual changed raw inputs',checker_budget=budget)
    eng._verify();assert out['status']==expected,(name,out['status'])
    if product is not None:
        assert out['result']['product']==product and out['result']['scaled_divisor']==[product*x for x in seed['divisor_coefficients']]
        assert out['result']['factor_power_identity']
    if budget==0:assert out['checker_calls']==0 and out['partial_constructions']=={}
    if budget==1:assert out['checker_calls']==1 and len(out['partial_constructions'])==1 and out['certificate'] is None
    raw=json.dumps(dict(given=objects,goal=goal.to_dict(),plan=plan,execution=out),indent=2).encode()
    p=D/(name+'-v1.json.gz');p.write_bytes(gzip.compress(raw,mtime=0))
    return dict(case=name,status=out['status'],checker_calls=out['checker_calls'],partial_constructions=len(out['partial_constructions']),output=dict(path=str(p.relative_to(ROOT)) if p.is_absolute() else str(p),bytes=p.stat().st_size,sha256=sha256(p.read_bytes()).hexdigest()))
rows=[run('positive',given(3,5),2,'constructed',15),run('changed',given(127,127),2,'constructed',16129),
    run('zero-product',given(0,17),2,'constructed',0),run('zero-checker-budget',given(3,5),0,'budget-stop'),
    run('one-checker-budget',given(3,5),1,'budget-stop'),run('recorder-budget',given(3,5,1),2,'budget-stop'),
    run('scaled-bound',given(65535,65535),2,'no-certificate')]
assert rows[-1]['partial_constructions']==1 and rows[-1]['checker_calls']==2
badseed=copy.deepcopy(seed);badseed['divisor_coefficients']=[1]+[0]*59
rows.append(run('nonrelation-seed',given(3,5,relation=badseed),2,'no-certificate'))
rows.append(run('boolean-source',given(True,5),2,'no-certificate'))
badseed=copy.deepcopy(seed);badseed['receiver']='arbitrary-K3'
rows.append(run('wrong-geometric-receiver',given(3,5,relation=badseed),2,'no-certificate'))
for sortname in ['RecordedIntegerProduct415','Source','PrincipalPower60_415']:
    try:C.engine([dict(id='forged',type=sortname,value=dict(product=15))])
    except GuardError as e:rows.append(dict(case='forged-raw-'+sortname,status='GUARD-REJECTED',reason=str(e),checker_calls=0))
    else:raise AssertionError('forged raw certificate accepted')
# Changed prospective dependency digest is rejected before execution, with no
# mutation of any actual producer file.
old=C.RECORDER_SHA
try:
    C.RECORDER_SHA='0'*64
    try:C.engine(given(3,5))
    except GuardError as e:rows.append(dict(case='changed-expected-recorder-pin',status='GUARD-REJECTED',reason=str(e),checker_calls=0))
    else:raise AssertionError('changed dependency expectation accepted')
finally:C.RECORDER_SHA=old
def pin(p):
    p=Path(p);p=p.relative_to(ROOT) if p.is_absolute() else p;b=(ROOT/p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory415PrivateNativeCompositionProbe-v1',status='PASS',automatic_promotions=0,
    private_candidate_only=True,public_native_admission=False,component=pin(D/'component_v1.py'),prospective=pin(D/'prospective-v1.json'),
    checks=rows,rules=[r.name for r in C.RULES],interfaces=[i.name for i in C.INTERFACES],raw_types=sorted(C.RAW_TYPES),
    source_pins=C.source_pins(),
    conclusion='Actual two-step SearchEngine execution constructs the recorder product and consumes it in a geometry-checked principal power. Local/global budget stops and postproduct guard failures retain distinct partials.',
    cost_guard='Two SearchEngine callbacks are not two seven-rule primitive steps; actual source/recorder counts and two geometric constructor calls are reported separately.',
    nonclaims=['No public admission yet.','No arbitrary construction AST, resumable machine, source-card conversion or new relation direction.'])
(D/'probe-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',checks=len(rows),private_native_rules=2,public_native_admission=False)))
