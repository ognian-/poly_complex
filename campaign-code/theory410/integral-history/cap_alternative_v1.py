from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
s=Path('campaign-code/theory408/integral-history/cap_coherence_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out={')],ns)
S,boundary,caps,old=[ns[k]for k in ['S','boundary','caps','old']];plus=ns['plus'];neg=ns['neg'];capsets=[{0,1,2,12},{9,10,11,13}]
T=lambda k:[(a,i,b,j)for a in range(3)for b in range(3)if a+b==k for i in range(len(S[a]))for j in range(len(S[b]))]
forbidden=lambda q:any(set(S[q[0]][q[1]])<=c and set(S[q[2]][q[3]])<=c for c in capsets)
B3=T(3);B4=T(4);F3=[q for q in B3 if forbidden(q)];A4=[q for q in B4 if not forbidden(q)];ix={q:i for i,q in enumerate(F3)};M=matrix(ZZ,len(F3),len(A4));r=vector(ZZ,[caps.get(q,0)-old.get(q,0)for q in F3])
for j,q in enumerate(A4):
 for rr,v in boundary({q:1}).items():
  if rr in ix:M[ix[rr],j]=v
try:
 v=M.change_ring(QQ).solve_right(r);assert all(x.denominator()==1 for x in v);H4={q:int(x)for q,x in zip(A4,v)if x};W=plus(boundary(H4),plus(old,neg(caps)));assert all(not forbidden(q)for q in W);assert boundary(W)==plus(boundary(old),neg(boundary(caps)));new=plus(caps,W);assert boundary(H4)==plus(new,neg(old));out={'status':'CONSTRUCTED_ALTERNATIVE_WEAK_H3_AND_H4','H4':[[*q,v]for q,v in sorted(H4.items())],'weak_H3_correction':[[*q,v]for q,v in sorted(W.items())],'H3_terms':len(W),'H4_terms':len(H4)}
except ValueError:
 K=M.left_kernel_matrix();k=next(q for q in K.rows()if q*r);assert k*M==0;out={'status':'OBSTRUCTION_FOR_ALL_WEAK_CHOICES','separator':[[list(q),str(x)]for q,x in zip(F3,k)if x],'residual_pairing':str(k*r),'proof':'If any allowedW and allowedH4 satisfy dH4=caps+W-old, the forbidden degree3 projection must satisfy M H4=r. The displayed annihilator prevents it.'}
out.update(schema='Theory410AllWeakCapAlternatives-v1',allowed_H4_columns=len(A4),forbidden_H3_rows=len(F3),full_H3_generator_count=len(B3),actual_cap_vertices=list(map(sorted,capsets)),guard='Same-cap-square support only; no stronger/either-factor claim reopened. Original prescribed Heisenberg3cell attaching map and diagonal,175based addresses and all16characters still require actual data.',automatic_promotions=0)
(D/'cap-alternative-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',out['status'],out.get('H3_terms'),out.get('H4_terms'))
