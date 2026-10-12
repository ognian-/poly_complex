"""Actual integral binomial/X3 power chain homotopy, through total weight3."""
from sage.all import *
from itertools import combinations,combinations_with_replacement,product
from pathlib import Path
import sys,json,gzip,math
sys.path.insert(0,'apoly');import theory348_integral as C
P=Path(__file__).parent
power_scope={"__file__":"campaign-code/theory384/integral-history/x3_relative_power_v1.py"};exec(Path('campaign-code/theory384/integral-history/x3_relative_power_v1.py').read_text().split('labels=C.top_labels()')[0],power_scope);power=power_scope['power']

def add(*rows):return C.add(*rows)
def image(word,m):
 I=[];v=1
 for a in word:
  inds=[i for i,x in enumerate(a)if x]
  if len(inds)!=1 or inds[0]>=4:return {}
  i=inds[0];v*=math.comb(m,a[i]);I.append(i)
 if len(set(I))!=len(I)or not v:return{}
 return {tuple(sorted(I)):v*(-1)**sum(i>j for n,i in enumerate(I)for j in I[n+1:])}
def split(word):
 out={}
 for k,a in enumerate(word):
  for b in product(*[range(v+1)for v in a]):
   c=tuple(v-u for v,u in zip(a,b))
   if any(b)and any(c):
    q=word[:k]+(b,c)+word[k+1:];out[q]=out.get(q,0)+(-1)**(k+1)
 return {q:v for q,v in out.items()if v}
def solve_int(M,b):
 if not any(b):return vector(ZZ,M.ncols())
 D,U,V=M.smith_form();y=U*vector(ZZ,b);z=vector(ZZ,M.ncols())
 for i in range(min(D.dimensions())):
  if D[i,i]:assert y[i]%D[i,i]==0;z[i]=y[i]//D[i,i]
  else:assert y[i]==0
 for i in range(min(D.dimensions()),M.nrows()):assert y[i]==0
 z=V*z;assert M*z==vector(ZZ,b);return z

def run(m):
 hs={};allwords=[];eqs=0
 for deg in (1,2,3):
  for I in combinations_with_replacement(range(10),deg):
   a=tuple(I.count(i)for i in range(10));parts=[p for p in product(*[range(v+1)for v in a])if any(p)];bs={k:[w for w in product(parts,repeat=k)if tuple(map(sum,zip(*w)))==a]for k in(1,2,3)}
   allwords+=sum(bs.values(),[])
   for k in(1,2):
    dom,ran=bs[k],bs[k+1]
    if not dom or not ran:continue
    ix={w:j for j,w in enumerate(ran)};M=matrix(ZZ,len(ran),len(dom),{(ix[t],j):v for j,w in enumerate(dom)for t,v in split(w).items()})
    for J in combinations(range(4),k):
     delta=[image(w,m).get(J,0)-m**k*image(w,1).get(J,0)for w in dom];h=solve_int(M.transpose(),delta)
     for w,v in zip(ran,h):
      if v:hs.setdefault(w,{})[J]=int(v)
    for w in dom:
     actual=add(*[(hs.get(t,{}),v)for t,v in split(w).items()]);expect=add((image(w,m),1),(image(w,1),-m**k));assert actual==expect;eqs+=1
 j={};F={};T={};targeteq=0
 for k in range(4):
  for I in combinations(range(4),k):
   label=('torus',I)if k==3 else I
   j[I]={a:v for a in range(C.CELL_COUNTS[k])if(v:=C.projection(k,{a:1}).get(label,0))}
   F[I]={a:v for a in range(C.CELL_COUNTS[k])if(v:=C.evaluate(j[I],power(k,a,m)))}
   T[I]=C.dual_contraction(k,F[I])if k else{}
   if k:assert C.delta(k-1,T[I])==add((F[I],1),(j[I],-m**k));targeteq+=C.CELL_COUNTS[k]
 def jj(e):return add(*[(j[I],v)for I,v in e.items()])
 K={w:add((jj(hs.get(w,{})),1),*( (T[I],-v)for I,v in image(w,1).items()))for w in allwords}
 checked=0
 for w in allwords:
  k=len(w);lhs=add((C.delta(k-1,K[w]),1),*[(K[t],v)for t,v in split(w).items()]);rhs=add((jj(image(w,m)),1),*[(F[I],-v)for I,v in image(w,1).items()]);assert lhs==rhs;checked+=C.CELL_COUNTS[k]
 # A strict derivation homotopy after passing to the exterior target is impossible:
 # both maps take u_i to m e_i; any degree0 H(u_i) commutes with e_i,
 # forcing H(u_i*u_i)=0, whereas d gamma2=-u_i*u_i needs -binom(m,2)e_i.
 obstruction=dict(source='d gamma2(u0)=-u0|u0',required_H_square=-math.comb(m,2),derivation_rule_H_square=0,target='exterior DGA with zero differential',strict_derivation_homotopy_impossible=m>=2,scope='Does not exclude A-infinity homotopy with additional bilinear components; target actual power also needs its cubical cup homotopy.')
 out=dict(schema='Theory384BinomialActualX3PowerHomotopy-v1',power=m,source_rank=10,total_polynomial_degree=3,actual_cellular_target=C.RETAINED,source_equations=eqs,target_cell_equations=targeteq,full_cell_equations=checked,source_basis_counts={k:sum(len(w)==k for w in allwords)for k in(1,2,3)},homotopy_nonzero_rows=sum(bool(v)for v in K.values()),chain_homotopy_equation='A [m]* - F_m* A = d K + K d',source_homotopy=[dict(word=w,value=sorted(h.items()))for w,h in hs.items()],actual_K=[dict(word=w,value=sorted(h.items()))for w,h in K.items()if h],puncture_classes_retained=80,puncture_image_of_A=0,multiplicative_obstruction=obstruction,coefficient_ring='Z',native_ports=0,automatic_promotions=0)
 (P/f'bar-power-{m}-homotopy-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,default=int,separators=(',',':')).encode(),mtime=0));print('PASS',m,checked,len(hs),out['homotopy_nonzero_rows'],flush=True)
for m in(2,3):run(m)
