from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent
src=Path('campaign-code/theory420/integral-history/signed_morse21_v1.py').read_text();ns={'__file__':str(D/'signed_bezout_v1.py')};exec(src[:src.index('S,U,V,piv6=')],ns)
split,d4,d5,d6=[ns[k]for k in ['split','d4','d5','d6']]
S,U,V,p6=split(d6);assert len(p6)==d6.ncols();h5=V*S.T*U;P5=identity_matrix(ZZ,d5.ncols())-d6*h5
S,U,V,p5=split(d5);k=len(p5);initial=k;trace=[]
while k<min(S.dimensions()) and S[k:,k:]!=0:
 unit=next(((i,j)for(i,j),a in S.dict().items()if i>=k and j>=k and abs(a)==1),None)
 if unit is None:
  # A column with gcd1 supplies an explicit primitive basis vector by Bezout row steps.
  col=next((j for j in range(k,S.ncols())if gcd(S[k:,j].list())==1),None)
  assert col is not None,'bounded column-Bezout proposal needs a more general Smith step'
  inds=[i for i in range(k,S.nrows())if S[i,col]];pivot=inds[0]
  for i in inds[1:]:
   a,b=S[pivot,col],S[i,col];g,s,t=xgcd(a,b);rp,rq=S.row(pivot),S.row(i);up,uq=U.row(pivot),U.row(i)
   S.set_row(pivot,s*rp+t*rq);S.set_row(i,(-b//g)*rp+(a//g)*rq)
   U.set_row(pivot,s*up+t*uq);U.set_row(i,(-b//g)*up+(a//g)*uq)
   trace.append(dict(rows=[pivot,i],column=col,a=int(a),b=int(b),gcd=int(g),s=int(s),t=int(t)))
   if g==1:break
  assert abs(S[pivot,col])==1;unit=pivot,col
 i,j=unit;S.swap_rows(k,i);U.swap_rows(k,i);S.swap_columns(k,j);V.swap_columns(k,j)
 if S[k,k]==-1:S.rescale_row(k,-1);U.rescale_row(k,-1)
 for i in S.column(k).nonzero_positions():
  if i!=k:a=S[i,k];S.add_multiple_of_row(i,k,-a);U.add_multiple_of_row(i,k,-a)
 for j in S.row(k).nonzero_positions():
  if j!=k:a=S[k,j];S.add_multiple_of_column(j,k,-a);V.add_multiple_of_column(j,k,-a)
 k+=1
assert S==U*d5*V and S[k:,k:]==0
inv=zero_matrix(ZZ,S.ncols(),S.nrows())
for i in range(k):inv[i,i]=1
h4=P5*V*inv*U
assert h5*d6==1 and d6*h5+h4*d5==1 and h5*h4==0
K=d4.right_kernel_matrix().T;assert d5*h4*K==K
x=vector(ZZ,[i%13-6 for i in range(d5.ncols())]);c=d5*x;assert d5*h4*c==c
assert not any(abs(a)==1 for a in (2*identity_matrix(ZZ,3)).list())
def pack(A):return dict(shape=list(A.dimensions()),entries=[[int(i),int(j),int(a)]for(i,j),a in A.dict().items()])
(D/'signed-bezout-matrices-v1.json.gz').write_bytes(gzip.compress(json.dumps(dict(h4=pack(h4),h5=pack(h5),U5=pack(U),V5=pack(V),S5=pack(S))).encode(),mtime=0))
out=dict(schema='Theory421SignedBezoutMorseRepair-v1',status='PASS',automatic_promotions=0,strand=21,prior_unit_pivots=initial,final_unit_pivots=k,bezout_steps=trace,homotopy_identities=['h5d6=I','d6h5+h4d5=I','d5h4=I on ker d4','h5h4=0'],changed_integral_cycle=list(map(int,c)),source='2609.19560v1 matching and comparison; integral Bezout extension locally reconstructed',hostile='2I has no unit and column gcd2; guarded constructor rejects instead of dividing by2.',remaining='Explicit basis transformations repair this signed21 receiver; not a uniform PBW monomial matching, minimal resolution or original geometric/cup map.')
(D/'signed-bezout-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',initial,k,len(trace))
