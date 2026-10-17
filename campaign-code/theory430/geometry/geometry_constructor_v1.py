"""Separately callable actual430 constructors; no atlas mutation or native grammar claim.
Invocation: bash campaign-code/theory361/run-python.sh FILE --request FILE.json
"""
from sage.all import *
from pathlib import Path
import argparse,json,hashlib,sys
D=Path(__file__).resolve().parent

def strict(p):
 b=Path(p).read_bytes()
 if len(b)>16384:raise ValueError('request byte bound')
 def pairs(xs):
  d={}
  for k,v in xs:
   if k in d:raise ValueError('duplicate key')
   d[k]=v
  return d
 return json.loads(b,object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in()).throw(ValueError('nonfinite')))
def rational(s):
 if not isinstance(s,str):raise ValueError('canonical rational string required')
 q=QQ(s)
 if str(q)!=s or abs(q.numerator())>64 or q.denominator()>64:raise ValueError('noncanonical or bounded rational')
 return q
def construct(r):
 for dep in json.load(open(D/'constructor-dependencies-v1.json'))['dependencies']:
  data=Path(dep['path']).read_bytes()
  if len(data)!=dep['bytes'] or hashlib.sha256(data).hexdigest()!=dep['sha256']:raise ValueError('dependency digest')
 if r.get('schema')!='Theory430GeometryConstructorRequest-v1':raise ValueError('schema')
 if r.get('mode')=='octic-CM-surface':
  if set(r)!={'schema','mode','receiver','k','l','e','f'}or r['receiver']!='native-octic430':raise ValueError('receiver or fields')
  k,l=map(rational,[r['k'],r['l']]);ee,ff=r['e'],r['f']
  if type(ee)is not int or type(ff)is not int or ee not in[-1,1]or ff not in[-1,1]or not k or not l:raise ValueError('smooth quotient/branch guard')
  s,t=2*ee-k**4,2*ff-l**4
  if s in[-2,2]or t in[-2,2]:raise ValueError('singular parameter')
  S=PolynomialRing(QQ,6,'x');x0,x1,x2,x3,x4,x5=S.gens();A=x0*x1;B=x3*x4;U=x0**4+ee*x1**4;V=x3**4+ff*x4**4;C=x2**4;DD=x5**4;K=k*k*A*A;L=l*l*B*B
  qs=[k*A*x5*x5-l*B*x2*x2,K*U-C*V,K*K-V*V+L*L];F=U*U-K*K+V*V-L*L-C*C-DD*DD;sat=S.ideal(qs).saturation(S.ideal(prod(S.gens())))[0];hp=sat.hilbert_polynomial()
  if sat.dimension()!=3 or sat.reduce(F):raise ValueError('receiver-local containment or dimension failed')
  return dict(status='constructed',s=str(s),t=str(t),native_equations=list(map(str,sat.gens())),original_three_equations=list(map(str,qs)),saturation_by=str(prod(S.gens())),projective_dimension=2,degree=int(2*hp[2]),Hilbert_polynomial=str(hp),old_four_CM_marking_completed=False,guard='Actualnative surfaces; no originalfourCMcoefficientmatrix orChow/fielddescent claim')
 if r.get('mode')=='theta-factor-products':
  if set(r)!={'schema','mode','receiver','degree'}or r['receiver']!='actual-Gprime-degree9-quotient430':raise ValueError('receiver or fields')
  n=r['degree']
  if type(n)is not int or n not in[9,18]:raise ValueError('sectiondegree guard')
  data=json.load(open(D/'theta-pic0-output-v1.json'));P=PolynomialRing(QQ,'y');NF=NumberField(P(data['coefficient_field']),'a');a4,a6=map(NF,data['eta_curve'][-2:]);S=PolynomialRing(NF,names=('x','y'));x,y=S.gens();rel=S.ideal(y*y-x**3-a4*x-a6)
  def basis(m):return [x**j for j in range(m//2+1)]+[x**j*y for j in range((m-3)//2+1)]
  b,c=basis(n),basis(2*n);assert len(b)==n and len(c)==2*n;products=[];rows=[]
  for i,bi in enumerate(b):
   for j,bj in enumerate(b):
    raw=bi*bj;ax,by=next(iter(raw.dict()));v=x**ax*(y**by if by<2 else x**3+a4*x+a6);assert (raw-v)in rel;coeff=[v.monomial_coefficient(m)for m in c];assert sum(q*m for q,m in zip(coeff,c))==v;rows.append(coeff);products.append(dict(left=i,right=j,coordinates=[[h,str(q)]for h,q in enumerate(coeff)if q]))
  rank=matrix(NF,rows).rank();assert rank==2*n
  return dict(status='constructed',curve=data['eta_curve'],coefficient_field=data['coefficient_field'],degree=n,sections=list(map(str,b)),square_sections=list(map(str,c)),products=products,multiplication_rank=int(rank),final_cyclic9_invariant_sections_completed=False,guard='Actualfirstquotientellipticfactor multiplication; finalnineinvariantsectionsandtheir81products areseparate')
 raise ValueError('mode')
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--request',required=True);args=ap.parse_args()
 try:
  result=construct(strict(args.request));result.update(schema='Theory430GeometryConstructorResult-v1',automatic_promotions=0,native_composable=False,authority='separately-callable-checked-instance-pending-root-adoption');print(json.dumps(result,sort_keys=True))
 except (ValueError,KeyError,TypeError)as e:print(json.dumps(dict(status='refused',reason=str(e),automatic_promotions=0)));sys.exit(2)
