from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
import json,gzip,subprocess,copy,sys
D=Path(__file__).resolve().parent;R=D.parents[2]
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def mul(A,B):return [[sum(x*y for x,y in zip(a,b))for b in zip(*B)]for a in A]
cs=read(str((D/'candidate-service-contract-proposals-v1.json').relative_to(R)))['services'];rows=[]
x=read('campaign-code/theory414/root/marking/tau-norm-functions-output-v1.json');assert mul(x['relation_function_exponents'],x['function_divisors'])==x['relation_basis'];assert all(sum(a*b for a,b in zip(es,x['homogeneous_weights']))==0 for es in x['relation_function_exponents']);rows.append(dict(case='principal-all30-recipe-divisor-identities',status='PASS',rank=30,geometric_support_proof_reconstructed=False))
x=read('campaign-code/theory414/root/marking/tau-family-monodromy-output-v1.json');A=x['positive_loop_plus1'];B=x['positive_loop_minus1'];I=[[int(i==j)for j in range(10)]for i in range(10)];assert mul(mul(A,A),A)==I and mul(mul(B,B),B)==I and mul(A,B)==mul(B,A);vals={json.dumps(mul(mul(I if a==0 else A if a==1 else mul(A,A),I if b==0 else B if b==1 else mul(B,B)),I))for a in range(3)for b in range(3)};assert len(vals)==9;rows.append(dict(case='actual-rank10-deck-group',status='PASS',order=9,full_NS18_claim=False))
for m in [1,2,3,7,40]:
 d=lambda n:sum(1 for b in range(3)for a in range(n//3+1)if 3*a+5*b<=n)
 e=lambda n:sum(1 for b in range(2)for a in range(n//2+1)if 2*a+3*b<=n)
 count=d(9*m)*e(m)+d(9*m-3)*e(m-1);assert count==(10 if m==1 else 18*m*(m-1)+6)
rows.append(dict(case='canonical-Hilbert-dimensions',status='PASS',m_values=[1,2,3,7,40],global_normalization_proof_reconstructed=False))
partial=[]
for s in cs:
 if 'bounded_partial'not in s:continue
 cmd=['python','-B',s['implementation']['path'],'--input',s['bounded_partial']['path']];p=subprocess.run(cmd,cwd=R,capture_output=True,check=True);out=json.loads(p.stdout);assert out['schema']==s['output_schema'];assert out['status'] in ['BUDGET_EXHAUSTED','NEEDS_MORE_BITS'];partial.append(dict(family=s['family'],command=cmd,output=out,finite_partial_only=True,complete_mathematical_output=False))
# Candidate config cannot be mistaken for a root admission.
sys.path.insert(0,str(R/'apoly'));import checked_source_service_qualified as q
cfg=read('theory413-search-current-v1.json');cfg['checked_source_services']['manifest']=pin(D/'proposed-service-registry-v1.json');cp=D/'candidate-config-rejection-v1.json';cp.write_text(json.dumps(cfg,sort_keys=True)+'\n')
try:q.load(cp)
except ValueError as err:guard=str(err)
else:raise AssertionError('Candidate registry accepted without admission')
assert 'mismatched service identity'in guard
out=dict(schema='Theory414DirectMathControls-v1',status='PASS',automatic_promotions=0,independent_reviewer=False,rows=rows,bounded_partials=partial,candidate_loader_rejection=guard,scope='Alternative finite reconstruction by runtime author. Actual geometric/support/analytic proofs require independent mathematics/root review; no native promotion.')
(D/'direct-math-controls-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS',len(rows),'finite controls',len(partial),'actual partials')
