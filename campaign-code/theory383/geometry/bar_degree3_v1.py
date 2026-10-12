"""Integral normalized binomial cobar in total degree at most three."""
import argparse,json,itertools,math,sys
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
SCHEMA='Theory383BinomialBar3Input-v1'
def run(x):
 if set(x)!={'schema','rank','scale','quotient','requested_comparison'}or x['schema']!=SCHEMA:raise ValueError('exact schema fields required')
 n=x['rank'];m=x['scale']
 if type(n)!=int or not 1<=n<=10 or type(m)!=int or not 2<=m<=5:raise ValueError('rank1..10, scale2..5 required')
 if x['quotient']!='none' or x['requested_comparison']!='graded-integral-cohomology':raise ValueError('linear-cocycle quotient is not an algebra quotient; strict Frobenius DGA projection is not supplied')
 blocks=[];ranks=[0,0,0];dr=[0,0]
 for deg in [1,2,3]:
  for I in itertools.combinations_with_replacement(range(n),deg):
   a=tuple(I.count(i)for i in range(n));parts=[p for p in itertools.product(*[range(v+1)for v in a])if any(p)]
   bases=[]
   for k in [1,2,3]:bases.append([ps for ps in itertools.product(parts,repeat=k)if tuple(map(sum,zip(*ps)))==a])
   ds=[]
   for k in [1,2]:
    source,target=bases[k-1],bases[k];M=sp.zeros(len(target),len(source));loc={p:i for i,p in enumerate(target)}
    for j,p in enumerate(source):
     for slot,v in enumerate(p):
      for b in itertools.product(*[range(w+1)for w in v]):
       c=tuple(w-u for w,u in zip(v,b))
       if not any(b)or not any(c):continue
       M[loc[p[:slot]+(b,c)+p[slot+1:]],j]+=(-1)**(slot+1)
    ds.append(M)
   assert ds[1]*ds[0]==sp.zeros(len(bases[2]),len(bases[0]))
   sf=[]
   for M in ds:
    T=smith_normal_form(M,domain=ZZ);s=[abs(int(T[i,i]))for i in range(min(T.shape))if T[i,i]];assert all(v==1 for v in s);sf.append(s)
   h=[len(bases[0])-len(sf[0]),len(bases[1])-len(sf[0])-len(sf[1]),len(bases[2])-len(sf[1])]
   for j in range(3):ranks[j]+=len(bases[j])
   for j in range(2):dr[j]+=len(sf[j])
   blocks.append(dict(multidegree=a,cochain_ranks=list(map(len,bases)),differential_smith=sf,cohomology=h))
 assert [ranks[0]-dr[0],ranks[1]-dr[0]-dr[1],ranks[2]-dr[1]]==[n,math.comb(n,2),math.comb(n,3)]
 X=sp.Symbol('X');g=[X,X*(X-1)/2,X*(X-1)*(X-2)/6];A=sp.zeros(3)
 for j,v in enumerate(g):
  p=sp.Poly(v.subs(X,m*X),X);v3=p.nth(3)*6;v2=(p.nth(2)+v3/2)*2;v1=p.nth(1)+v2/2-v3/3;A[:,j]=sp.Matrix([v1,v2,v3])
 assert all(sp.expand(sum(A[i,j]*g[i]for i in range(3))-g[j].subs(X,m*X))==0 for j in range(3))
 return dict(schema='Theory383BinomialBar3Output-v1',status='checked',rank=n,scale=m,cochain_ranks=ranks,differential_ranks=dr,cohomology_ranks=[n,math.comb(n,2),math.comb(n,3)],blocks=blocks,scalar_pullback=[[str(v)for v in A.row(i)]for i in range(3)],cubic_weight_eigenvector=['1/6','1','1'],integral_cubic_weight_split_at_2_or_3=False,linear_quotient_is_DGA=False,strict_Frobenius_DGA_comparison=False,native_ports=0,automatic_promotions=0)
def unique_fields(pairs):
 out={}
 for k,v in pairs:
  if k in out:raise ValueError('duplicate JSON field: '+k)
  out[k]=v
 return out
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--input',required=True);a=a.parse_args()
 try:
  raw=open(a.input,'rb').read(100001)
  if len(raw)>100000:raise ValueError('input exceeds100000 bytes')
  out=run(json.loads(raw,object_pairs_hook=unique_fields));code=0
 except(ValueError,TypeError,KeyError)as e:out=dict(status='guard-rejected',reason=str(e),automatic_promotions=0);code=2
 print(json.dumps(out,indent=2));sys.exit(code)
