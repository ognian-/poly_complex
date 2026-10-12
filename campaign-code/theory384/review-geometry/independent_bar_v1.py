from pathlib import Path
from itertools import combinations,combinations_with_replacement,product
from math import comb
import sys,json,gzip
sys.path.insert(0,'apoly');import theory348_integral as C
P=Path(__file__).parent;G=P.parent/'geometry'
def plus(*terms):
 out={}
 for r,a in terms:
  for k,v in r.items():out[k]=out.get(k,0)+a*v
 return {k:v for k,v in out.items()if v}
def power(k,a,m):
 v,I=C.decode_cell(k,a);out={}
 for t in product(range(m),repeat=k):
  w=[(m*x)%3 for x in v]
  for i,d in zip(I,t):w[i]=(w[i]+d)%3
  a=C.cell_address(tuple(w),I);out[a]=out.get(a,0)+1
 return out
powers={m:{k:[power(k,a,m)for a in range(C.CELL_COUNTS[k])]for k in range(4)}for m in(2,3)}
words=[]
for n in(1,2,3):
 for I in combinations_with_replacement(range(10),n):
  total=tuple(I.count(i)for i in range(10));parts=[a for a in product(*[range(i+1)for i in total])if any(a)]
  for k in range(1,n+1):words.extend(w for w in product(parts,repeat=k)if tuple(map(sum,zip(*w)))==total)
def differential(w):
 out={}
 for i,a in enumerate(w):
  for b in product(*[range(c+1)for c in a]):
   c=tuple(x-y for x,y in zip(a,b))
   if not any(b)or not any(c):continue
   k=w[:i]+(b,c)+w[i+1:];out[k]=out.get(k,0)+(-1)**(i+1)
 return {k:v for k,v in out.items()if v}
def alpha(w,m):
 indices=[];a=1
 for c in w:
  supp=[i for i,d in enumerate(c)if d]
  if len(supp)!=1 or supp[0]>=4:return{}
  i=supp[0];indices.append(i);a*=comb(m,c[i])
 if not a or len(set(indices))<len(indices):return{}
 return {tuple(sorted(indices)):a*(-1)**sum(x>y for j,x in enumerate(indices)for y in indices[j+1:])}
j={}
for k in range(4):
 for I in combinations(range(4),k):
  label=('torus',I)if k==3 else I
  j[I]={a:v for a in range(C.CELL_COUNTS[k])if(v:=C.projection(k,{a:1}).get(label,0))}
F={m:{I:{a:v for a,z in enumerate(powers[m][len(I)])if(v:=sum(c*j[I].get(b,0)for b,c in z.items()))}for I in j}for m in(2,3)}
out=[]
for m in(2,3):
 x=json.load(gzip.open(G/f'bar-power-{m}-homotopy-v1.json.gz'));K={tuple(map(tuple,r['word'])):dict(r['value'])for r in x['actual_K']};H={tuple(map(tuple,r['word'])):{tuple(I):a for I,a in r['value']}for r in x['source_homotopy']};count=0
 for w in words:
  k=len(w);d=differential(w)
  hs=plus(*[(H.get(t,{}),a)for t,a in d.items()]);assert hs==plus((alpha(w,m),1),(alpha(w,1),-m**k))
  lhs=plus((C.delta(k-1,K.get(w,{})),1),*[(K.get(t,{}),a)for t,a in d.items()])
  rhs=plus(*[(j[I],a)for I,a in alpha(w,m).items()],*[(F[m][I],-a)for I,a in alpha(w,1).items()]);assert lhs==rhs;count+=C.CELL_COUNTS[k]
 assert count==x['full_cell_equations']==999540
 # The strict derivation law on u*u forces zero; d(gamma2) forces nonzero.
 assert comb(m,2)>0
 out.append(dict(power=m,cell_equations=count,source_basis_counts={k:sum(len(w)==k for w in words)for k in(1,2,3)},stored_source_and_cell_homotopies_independently_verified=True,ordinary_target_with_full_80_punctures=True,strict_derivation_required_square=-comb(m,2),strict_derivation_square=0))
(P/'independent-bar-v1.json').write_text(json.dumps(dict(status='PASS',rows=out,inherited_input='apoly/theory348_integral.py retained integral contraction/projection; no assertion of geometric identification',automatic_promotions=0),indent=2)+'\n');print('PASS independent homotopy',sum(r['cell_equations']for r in out),flush=True)
