"""Changed finite receivers, independent minima and hostile contract inputs."""
from pathlib import Path
from copy import deepcopy
import json
import subprocess
import sys
from sage.all import QQ,matrix,vector
from chain_optimum_service_v1 import optimize,positive_affine_minimum

HERE=Path(__file__).resolve().parent
base=dict(schema='ChainSectionOptimizationInput-v1',degrees=[0,0,1],small_degrees=[0],
    boundary=[[0,0,0],[0,0,1],[0,0,0]],small_boundary=[[0]],
    metric=[[2,1,0],[1,2,0],[0,0,3]],projection=[[1,0,0]],
    inclusion=[[1],[0],[0]],homotopy=[[0,0,0],[0,0,0],[0,1,0]])
checks=[]
def save(name,z):
    p=HERE/'chain-examples'/name;p.write_text(json.dumps(z,sort_keys=True,indent=2)+'\n');return p
def accepted(name,z,expected):
    result=optimize(z)
    assert matrix(QQ,result['optimal_chain_section'])==matrix(QQ,expected)
    checks.append(dict(name=name,status='checked',optimum=result['optimal_chain_section']))
def reject(name,z):
    try:optimize(z)
    except (ValueError,TypeError) as e:checks.append(dict(name=name,status='guard-rejected',reason=str(e)))
    else:raise AssertionError(name+' accepted')

accepted('three-generator closed degree-zero section',base,[[1],['-1/2'],[0]])
changed=deepcopy(base);changed['metric']=[[5,2,0],[2,2,0],[0,0,7]]
accepted('changed retained positive metric',changed,[[1],[-1],[0]])
save('small-positive-v1.json',base);save('small-changed-v1.json',changed)
for name,field,value in [
    ('indefinite metric','metric',[[1,2,0],[2,1,0],[0,0,1]]),
    ('metric mixes chain degrees','metric',[[2,1,1],[1,2,0],[1,0,3]]),
    ('false retained contraction','homotopy',[[0,0,0],[0,0,0],[0,0,0]]),
    ('projection is not split','projection',[[2,0,0]]),
    ('nonintegral grading label','degrees',[0,0,'1']),
    ('float matrix coefficient','metric',[[2.0,1,0],[1,2,0],[0,0,3]]),
    ('boolean matrix coefficient','metric',[[True,1,0],[1,2,0],[0,0,3]])]:
    z=deepcopy(base);z[field]=value;reject(name,z)
    if name=='false retained contraction':save('hostile-contraction-v1.json',z)

H=matrix(QQ,[[1,0],[0,2]]);A=matrix(QQ,[[1,1],[2,2]]);b=vector(QQ,[2,4])
x,cert=positive_affine_minimum(H,A,b)
assert x==vector(QQ,[QQ(4)/3,QQ(2)/3]) and cert['minimum']=='8/3'
y,_=positive_affine_minimum(H,A.matrix_from_rows([1,0]),vector(QQ,[4,2]))
assert x==y
checks.append(dict(name='independent analytic minimum and redundant-row invariance',status='checked',minimum=cert['minimum']))
for name,H0,A0,b0 in [
    ('inconsistent dependent constraints',H,A,vector(QQ,[2,5])),
    ('indefinite correction objective',matrix(QQ,[[1,0],[0,-1]]),A,b),
    ('zero rank nonzero constraint',H,matrix(QQ,1,2),vector(QQ,[1]))]:
    try:positive_affine_minimum(H0,A0,b0)
    except ValueError as e:checks.append(dict(name=name,status='guard-rejected',reason=str(e)))
    else:raise AssertionError(name+' accepted')

raw=json.dumps(base)
for name,payload in [('duplicate schema',raw[:-1]+',"schema":"ChainSectionOptimizationInput-v1"}'),
                     ('nonfinite JSON',raw.replace('[[2, 1, 0]', '[[NaN, 1, 0]'))]:
    path=HERE/'chain-examples'/('hostile-'+name.replace(' ','-')+'-v1.json')
    path.write_text(payload+'\n')
    run=subprocess.run([str(HERE.parents[2]/'campaign-code/theory361/run-python.sh'),str(HERE/'chain_optimum_service_v1.py'),'--input',str(path)],capture_output=True,text=True)
    assert run.returncode==2,run.stderr
    answer=json.loads(run.stdout);assert answer['status']=='guard-rejected'
    checks.append(dict(name=name,**answer))

out=dict(schema='Theory388ChainOptimumValidation-v1',automatic_promotions=0,
    tests=checks,passed=len(checks),failed=0,
    scope='Independent finite minima and mathematical/schema hostiles; actual cube and CM11 operands are separately checked in their experiment scripts.')
(HERE/'chain-examples/local-validation-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(passed=len(checks),failed=0)))
