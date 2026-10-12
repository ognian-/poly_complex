"""Real CLI calls and independent checking of the proposed finite-prefix service."""
from fractions import Fraction as F
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
SOURCE=ROOT/'campaign-code/theory385/root/prismatic'
spec=importlib.util.spec_from_file_location('review_checked_dispatcher',ROOT/'apoly/checked_source_service.py')
dispatcher=importlib.util.module_from_spec(spec)
spec.loader.exec_module(dispatcher)
execute=dispatcher.execute
contract=json.loads((SOURCE/'candidate-service-v2.json').read_text())

def dump(name,value):
    p=OUT/name
    p.write_text(json.dumps(value,indent=2,sort_keys=True)+'\n')
    return str(p.relative_to(ROOT))

def poly(raw):
    pairs=[(F(e),c) for e,c in raw]
    assert len(dict(pairs))==len(pairs)
    assert all(type(c) is int and c in (1,2) for _,c in pairs)
    return dict(pairs)

def in_ball(a,b,beta):
    diffs=[e for e in a.keys()|b.keys() if (a.get(e,0)-b.get(e,0))%3]
    return not diffs or min(diffs)>=beta

def verify(q,out):
    assert out['status']=='finite-prefix-checked'
    assert out['schema']==contract['output_schema']
    assert out['native_ports']==0 and out['automatic_promotions']==0
    assert out['infinite_nonvanishing_certified'] is False
    assert out['actual_C3_enumeration_executed'] is False
    r,j,n=q['r'],q['row'],q['depth']
    assert out['request']==dict(r=r,row=j,depth=n)
    # Closed sums by parity, independently of the implementation's recurrence.
    alpha=F(12*r-3-6*j,8)
    assert F(out['alpha'])==alpha
    def threshold(m):
        evens=(m+1)//2
        odds=m//2
        return F(r-j)*F(9,8)*(1-F(1,9)**evens)+F(r-(1-j))*F(3,8)*(1-F(1,9)**odds)
    thresholds=[]
    for m in range(1,2*n+5):
        t=threshold(m)
        if not thresholds or t>thresholds[-1]:thresholds.append(t)
    assert len(out['steps'])==n
    prior=[]
    old={}
    for k,row in enumerate(out['steps']):
        lo,hi=F(row['previous_threshold']),F(row['new_threshold'])
        assert (lo,hi)==tuple(thresholds[k:k+2]) and lo<hi<alpha
        center,excluded=poly(row['center']),poly(row['excluded'])
        assert in_ball(center,old,lo) and not in_ball(center,excluded,hi)
        for prior_center,prior_excluded,prior_hi in prior:
            assert in_ball(center,prior_center,prior_hi)
            assert not in_ball(center,prior_excluded,prior_hi)
        prior.append((center,excluded,hi));old=center
    return True

valid=[]
for r in range(1,7):
    for row in [0,1]:
        for depth in [1,2,11,48]:
            q=dict(schema=contract['input_schema'],r=r,row=row,depth=depth)
            envelope,code=execute(contract,q)
            assert code==0 and envelope['status']=='checked'
            verify(q,envelope['output'])
            valid.append(dict(input=q,output_sha256=sha256(json.dumps(envelope['output'],sort_keys=True).encode()).hexdigest()))

base=dict(schema=contract['input_schema'],r=2,row=1,depth=8)
cases=[('changed',dict(base,r=6,depth=48),0),('repeated-threshold-row0',dict(base,r=1,row=0),0),
       ('repeated-threshold-row1',dict(base,r=1,row=1),0),
       ('hostile-bool',dict(base,r=True),2),('hostile-float',dict(base,depth=2.0),2),
       ('hostile-string',dict(base,row='1'),2),('hostile-r0',dict(base,r=0),2),
       ('hostile-r7',dict(base,r=7),2),('hostile-depth49',dict(base,depth=49),2),
       ('hostile-row2',dict(base,row=2),2),('hostile-schema',dict(base,schema='CMReducedSolidPrefixInput-v0'),2),
       ('hostile-extra',dict(base,native_port=True),2)]
calls=[]
for name,q,expected in cases:
    inp=dump(name+'-input-v1.json',q)
    cmd=[sys.executable,str(SOURCE/'roos_public_adapter_v1.py'),str(ROOT/inp)]
    result=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True,timeout=30)
    assert result.returncode==expected,(name,result.stderr,result.stdout)
    value=json.loads(result.stdout)
    if expected==0:verify(q,value)
    else:assert value['status']=='rejected' and value['automatic_promotions']==0
    output=dump(name+'-output-v1.json',value)
    (OUT/(name+'-stderr-v1.txt')).write_text(result.stderr)
    calls.append(dict(name=name,input=inp,output=output,exit_code=result.returncode))

# Current registry is predecessor-only: the actual admission CLI must reject
# this unpublished service. Do not manufacture a root admission to test it.
cmd=[sys.executable,'apoly/checked_source_service.py','execute',contract['id'],'--input',str(OUT/'changed-input-v1.json')]
result=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True,timeout=30)
(OUT/'unadmitted-public-cli-stdout-v1.txt').write_text(result.stdout)
(OUT/'unadmitted-public-cli-stderr-v1.txt').write_text(result.stderr)
assert result.returncode==2 and 'Unknown exact checked-service identity' in result.stderr

out=dict(schema='Theory385IndependentSolidPrefixServiceReview-v1',status='PASS',
         direct_adapter_cli_calls=calls,dispatcher_execution_cases=valid,
         candidate_dispatcher_execution_tested=True,public_admission_not_fabricated=True,
         unadmitted_public_cli=dict(exit_code=result.returncode,expected='Unknown exact checked-service identity'),
         automatic_promotions=0,native_ports=0,independent_finite_family_count=1,
         authority='Finite exact prefix service only; no infinite solid or Galois execution.')
dump('service-checks-v1.json',out)
print(json.dumps(dict(status='PASS',dispatcher_cases=len(valid),CLI_cases=len(calls),public_unadmitted_rejection=True)))
