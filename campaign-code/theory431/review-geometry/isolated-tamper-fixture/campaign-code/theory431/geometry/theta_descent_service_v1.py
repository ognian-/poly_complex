"""Actual central divisor theta powers and one exact product; advisory standalone CLI."""
from sage.all import *
from pathlib import Path
import json,hashlib,sys
ROOT=Path(__file__).resolve().parents[3]
PINS={'campaign-code/theory431/root/opening-completion-v1.json':None,'campaign-code/theory431/geometry/theta-actual-descent-output-v1.json':None}
# Pin actual operands, never accept a changed receiver by matching dimensions.
MANIFEST=Path(__file__).with_name('theta-service-dependencies-v1.json')
def digest(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def pairs(x):
 d={}
 for k,v in x:
  if k in d:raise ValueError('duplicate key '+k)
  d[k]=v
 return d
def execute(r):
 deps=json.loads(MANIFEST.read_text());before={p:digest(p)for p in deps};assert before==deps,'changed pinned dependency'
 if set(r)!={'receiver','tensor_power','left','right'}:raise ValueError('exact request keys required')
 if r['receiver']!='central-graph-divisor-h2-canonical-cyclic9':raise ValueError('wrong actual receiver')
 n=r['tensor_power']
 if type(n)is not int or not 1<=n<=4:raise ValueError('tensor_power integer1..4 required')
 for key in ['left','right']:
  v=r[key]
  if not isinstance(v,list)or len(v)!=2 or any(type(x)is not int for x in v)or not(0<=v[0]<9*n and 0<=v[1]<n):raise ValueError('section index outside actual invariant basis')
 deg=9*n;odd=n%2;K=CyclotomicField(2*deg);z=K.gen();z9=z**(2*n);R=PolynomialRing(K,['g'+str(j)for j in range(deg+1)]+['f'+str(j)for j in range(deg+1)]);gens=R.gens()
 def kap(j,which):
  j=int(j)%(2*deg);j=min(j,2*deg-j);return gens[j+(deg+1)*which]
 def mul(a,c,which):
  return [(int(a+c+odd+deg*e)%(2*deg),z**(odd*(a+c+odd+deg*e))*kap(a-c+deg*e,which))for e in [0,1]]
 a,b=r['left'];c,d=r['right'];poly={}
 for h in range(9):
  for k in range(9):
   coeff=z9**(h*(a+4*odd)+k*(c+4*odd));bb=(b+2*n*h)%deg;dd=(d+2*n*k)%deg
   for A,ca in mul(a,c,0):
    for B,cb in mul(bb,dd,1):poly[A,B]=poly.get((A,B),R(0))+coeff*ca*cb
 poly={k:v for k,v in poly.items()if v};trans={}
 for(A,B),v in poly.items():key=A,(B+4*n)%(2*deg);trans[key]=trans.get(key,R(0))+z9**A*v
 trans={k:v for k,v in trans.items()if v};assert trans==poly,'product equivariance failed'
 coeffs=[];rebuilt={}
 for A in range(2*deg):
  for B in range(2*n):
   val=poly.get((A,B),R(0))
   if val:
    coeffs.append(dict(target_section=[A,B],coefficient=str(val)))
    for h in range(9):rebuilt[A,(B+4*n*h)%(2*deg)]=z9**(h*A)*val
 assert {k:v for k,v in rebuilt.items()if v}==poly
 assert {p:digest(p)for p in deps}==before,'dependency mutated during request'
 return dict(schema='Theory431CanonicalThetaProductService-v1',status='PASS',request=r,dependencies=deps,degree_per_elliptic_factor=deg,source_invariant_dimension=9*n*n,target_invariant_dimension=36*n*n,canonical_clock_offset=4*odd,source_basis='S_(a,b)=sum_r zeta9^(r*(a+offset))*e_(a,b+2n*r), b0..n-1',target_basis='U_(A,B)=sum_r zeta9^(r*A)*e2D_(A,B+4n*r), B0..2n-1',theta_constants='g_j/f_j=theta[j/(18n);0](0,18n*tauGprime/tauF), kappa_-j=kappa_j',coefficients=coeffs,exact_product_equivariance=True,authority='exact analytic theta multiplication on the actual pinned central cover and divisor; not algebraic field descent',native_composable=False,automatic_promotions=0,root_adjudicated=False)
def main():
 try:
  r=json.loads(Path(sys.argv[1]).read_text(),object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in()).throw(ValueError('nonfiniteJSON')));out=execute(r);code=0
 except Exception as e:out=dict(schema='Theory431CanonicalThetaProductService-v1',status='REJECTED',reason=str(e),automatic_promotions=0);code=2
 print(json.dumps(out,indent=2));return code
if __name__=='__main__':sys.exit(main())
