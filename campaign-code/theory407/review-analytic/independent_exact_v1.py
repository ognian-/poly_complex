"""Independent exact reconstructions and hostile reviewed-service controls."""
from pathlib import Path
from fractions import Fraction as Q
from math import factorial, comb
import hashlib, importlib.util, json, subprocess, sys, tempfile

D=Path(__file__).resolve().parent
ROOT=D.parents[2]
LANE=ROOT/'campaign-code/theory407/analytic'
def pin(p):
    b=p.read_bytes(); return {'path':str(p.relative_to(ROOT)), 'bytes':len(b), 'sha256':hashlib.sha256(b).hexdigest()}
seal=json.loads((LANE/'seal-v1.json').read_text())
for row in seal['files']:
    assert pin(ROOT/row['path']) == row
for row in json.loads((LANE/'source-pins-v1.json').read_text()):
    assert hashlib.sha256((ROOT/row['path']).read_bytes()).hexdigest()==row['sha256']

# Spectral splitting into constants and mean-zero vectors, independently of
# the candidate's denominator recurrence implementation.
af=[]
for n in [1,2,5,17,100]:
    d=4*3**(n-1); eps=Q(1,n+5); eps_next=Q(1,n+6)
    a=Q(4,5)/(1-eps); b=(1-a)/d
    A=(1-eps)/(1-eps_next); c=(1-A)/d
    assert a==Q(4*(n+5),5*(n+4)) and b==Q(n,5*(n+4)*d)
    assert A==Q((n+4)*(n+6),(n+5)**2) and c==Q(1,(n+5)**2*d)
    assert A+d*c==1 and min(a,b,A,c)>0
    # A source coordinate occurs A+c in one parent row, c in d-1 others.
    assert (A+c)+(d-1)*c==1
    af.append({'n':n,'C_mean_zero_eigenvalue':str(a),'B_mean_zero_coefficient':str(A),'fixed_child_expectation':'1/3'})

# Independently materialize the 162-state generator at and above threshold.
L=[[Q(x)for x in row]for row in json.loads((ROOT/'campaign-code/theory398/root/marked-flux-metric-v1.json').read_text())['boundary_capacitance']]
maximum=max(L[i][i]for i in range(81)); assert maximum==Q(61,5)
jump=[]
for k in [maximum,Q(13),Q(103,7)]:
    A=[[L[i//2][j//2]/2 + (k*((1 if i==j else 0)-Q(1,2)) if i//2==j//2 else 0) for j in range(162)]for i in range(162)]
    assert all(sum(row)==0 for row in A)
    assert all(A[i][j]==A[j][i] and (i==j or A[i][j]<=0)for i in range(162)for j in range(162))
    # Constants in each pair see precisely L81. The complementary pair sees k.
    assert all(A[2*i][2*j]+A[2*i][2*j+1]==L[i][j]for i in range(81)for j in range(81))
    assert all(A[2*i][2*j]-A[2*i][2*j+1]==(k if i==j else 0)for i in range(81)for j in range(81))
    jump.append({'kappa':str(k),'full162_matrix_entries_checked':162**2,'Markov_and_symmetry':True,'coarse_and_detail_blocks':True})
i=next(i for i in range(81)if L[i][i]==maximum)
hostile_k=maximum-Q(1,5)
assert L[i][i]/2-hostile_k/2>0

# The independent factorial coefficient is compared against digit presentation;
# carry and no-carry cases are both retained, including beyond the lane's bound.
def ds(n):
    out=[]
    while n: out.append(n%3);n//=3
    return out or [0]
def digit_unit(n):
    ans=1
    for digit in ds(n): ans=ans*pow(factorial(digit),-1,3)%3
    return ans
pd=0
for m in range(101):
    for n in range(101):
        x,y=ds(m),ds(n)
        carries=any((x[i]if i<len(x)else 0)+(y[i]if i<len(y)else 0)>=3 for i in range(max(len(x),len(y))))
        left=0 if carries else digit_unit(m)*digit_unit(n)%3
        right=comb(m+n,m)*digit_unit(m+n)%3
        assert left==right;pd+=1
units=[]
for n in [1,2,7,13,28,82,100]:
    ratio=factorial(3*n)//factorial(n);v=0
    while ratio%3==0:ratio//=3;v+=1
    assert v==n
    units.append({'n':n,'valuation':v,'unit_mod3':ratio%3})

spec=importlib.util.spec_from_file_location('reviewed',D/'jump_encoding_reviewed_v1.py');service=importlib.util.module_from_spec(spec);spec.loader.exec_module(service)
tests=[]
def cli(name, raw, good):
    p=D/(name+'-request-v1.json');p.write_text(raw)
    cp=subprocess.run([sys.executable,str(D/'jump_encoding_reviewed_v1.py'),'--input',str(p)],capture_output=True,text=True)
    out=json.loads(cp.stdout)
    assert (out['status']=='checked-instance')==good and cp.returncode==(0 if good else 2)
    o=D/(name+'-response-v1.json');o.write_text(cp.stdout)
    tests.append({'name':name,'command':[sys.executable,str((D/'jump_encoding_reviewed_v1.py').relative_to(ROOT)),'--input',str(p.relative_to(ROOT))],'returncode':cp.returncode,'request':pin(p),'response':pin(o)})
base=json.loads((LANE/'jump-positive-input-v1.json').read_text())
cli('positive',json.dumps(base),True)
cli('changed',(LANE/'jump-changed-input-v1.json').read_text(),True)
for name,value in [('below-threshold','12'),('float',13.0),('bool',True),('unreduced','26/2'),('leading-zero','013'),('negative-zero','-0'),('oversized','1000000000001')]:
    req=dict(base,kappa=value);cli(name,json.dumps(req),False)
cli('duplicate',json.dumps(base)[:-1]+',"kappa":"13"}',False)
cli('nonfinite',json.dumps(base).replace('"kappa": "61/5"','"kappa": NaN'),False)
cli('unknown-field',json.dumps(dict(base,extra=0)),False)
cli('wrong-receiver',json.dumps(dict(base,receiver='another-matrix')),False)
req=dict(base);req['values']=req['values'][:-1];cli('wrong-shape',json.dumps(req),False)
cli('too-large-request',' '*65537,False)
with tempfile.TemporaryDirectory() as tmp:
    changed=Path(tmp)/'changed.json';changed.write_text((service.DEPENDENCY.read_text())+'\n')
    service.DEPENDENCY=changed
    response=service.check(base)
    assert response['status']=='rejected' and 'digest mismatch' in response['guard']

out={'schema':'Theory407IndependentAnalyticExactReview-v1','automatic_promotions':0,'seal_files_verified':len(seal['files']),'mirror_source_hashes_verified':6,'AF_changed_stages':af,'jump_matrix_checks':jump,'jump_below_threshold_positive_offdiagonal':str((maximum-hostile_k)/2),'PD_changed_products':pd,'changed_divided_Frobenius_valuations':units,'service_cli_tests':tests,'changed_dependency_digest_rejected':True,'native_ports':0}
(D/'independent-exact-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS independent AF, 3 full162 jump matrices, 10201 PD products, 15 strict service CLI controls')
