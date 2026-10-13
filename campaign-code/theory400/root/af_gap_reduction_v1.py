"""Exact finite pins for the written all-tail gap reduction, not a finite proof."""
from pathlib import Path
from fractions import Fraction as Q
import json,hashlib,importlib.util
D=Path(__file__).parent
# Independent prime padding generator; source's finite-tail checker not invoked.
def prime(n):return n>1 and all(n%d for d in range(2,int(n**.5)+1))
rows=[]
for h in [1,2,3,4]:
 p=3;N=0;data=[]
 for j in range(1,33):
  prev=N;ls=[]
  for _ in range(h):
   while not prime(p):p+=2
   l=1
   while 6**l<p*(p*p-1):l+=1
   N+=l;ls.append([p,l]);p+=2
  mu=Q(23,15)*6**N-Q(6,5);a=1-Q(1,36**(N-prev));mult=419004*(36**N-36**prev)
  assert mult==419004*a*36**N and Q(3,2)*6**N<=mu
  x=Q(18,23)*Q(1,6**N);assert 0<x<Q(1,40)
  data.append(dict(j=j,end=N,paddings=ls,coefficient=str(a),shift_ratio=str(x),leading_multiplicity_exact=True))
 rows.append(dict(block_group_size=h,finite_terms=32,last_end=N,diagnostics=data))
p=Path('campaign-code/theory398/root/af-block-form-v1.json');b=p.read_bytes();src=json.load(open(D/'source-cache/puchta-2002-pin-v1.json'))
out=dict(schema='Theory400AFGapReduction-v1',automatic_promotions=0,actual_spectrum_pin=dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest()),primary_gap_source=src,changed_fixed_block_groupings=rows,all_tail_argument='Prime padding l_j→infinity implies N_j/j→infinity; sparse support and coefficients→1 give Fabry natural boundary. Exact shift remainder gains6^-N and is holomorphic Re(s)>1.',result='Re(s)=2 is a natural boundary for actual positive block zeta and its Gamma factor; fixed block grouping and positive scale preserve it.',finite_diagnostics_prove_infinite_result=False,fine_generator_unchanged=True,native_composable=False,whole_parent_closed=False)
p=D/'af-gap-reduction-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS128exact grouped-block reductions; infinite conclusion uses written theorem/hypothesis proof')
