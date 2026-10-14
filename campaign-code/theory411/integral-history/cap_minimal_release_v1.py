from sage.all import *
from pathlib import Path
from itertools import combinations
import json
D=Path(__file__).parent;s=Path('campaign-code/theory410/integral-history/cap_alternative_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('try:')],ns)
S,boundary,caps,old,plus,neg,T,forbidden,B3,B4,F3,A4,M,r=[ns[k]for k in ['S','boundary','caps','old','plus','neg','T','forbidden','B3','B4','F3','A4','M','r']]
F4=[q for q in B4 if forbidden(q)];C=matrix(ZZ,len(F3),len(F4));ix={q:i for i,q in enumerate(F3)}
for j,q in enumerate(F4):
 for rr,v in boundary({q:1}).items():
  if rr in ix:C[ix[rr],j]=v
L=M.left_kernel_matrix();R=L*C;b=L*r;print('quotient obstruction shape',R.dimensions(),'forbidden',len(F4),flush=True)
sol=None;tested=[]
for k in range(len(F4)+1):
 count=0
 for ss in combinations(range(len(F4)),k):
  A=R.matrix_from_columns(ss);count+=1
  if A.rank()!=A.augment(b).rank():continue
  full=M.augment(C.matrix_from_columns(ss))
  try:v=full.solve_right(r)
  except ValueError:continue
  if any(x.denominator()!=1 for x in v):continue
  sol=(ss,v);break
 tested.append({'released_columns':k,'subsets_checked':count})
 if sol:break
assert sol;ss,v=sol;cols=A4+[F4[i]for i in ss];H4={q:int(x)for q,x in zip(cols,v)if x};W=plus(boundary(H4),plus(old,neg(caps)));assert all(not forbidden(q)for q in W);assert boundary(H4)==plus(caps,plus(W,neg(old)))
out={'schema':'Theory411MinimalCapSupportRelease-v1','actual_cap_vertices':[[0,1,2,12],[9,10,11,13]],'minimum_number_released_forbidden_degree4_columns':len(ss),'exact_search':tested,'released_terms':[list(F4[i])for i in ss],'H4':[[*q,v]for q,v in sorted(H4.items())],'weak_H3_correction':[[*q,v]for q,v in sorted(W.items())],'new_comparison':'The degree3 correction remains weakly supported. Allowing the displayed minimal number of formerly forbidden degree4 coordinates produces an integral comparison dH4=caps+W-old. Exhaustive lower-cardinality rank failures prove minimality within this fixed basis support convention.','hostile':'Removing all released terms restores the old forbidden-coordinate annihilator; arbitrary new support is not declared original Heisenberg data.','remaining':'Original Heisenberg3-cell attaching map and diagonal,175 based wedge addresses and original geometric comparison still required.','automatic_promotions':0};(D/'cap-minimal-release-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS minimal release',len(ss),'termsH4',len(H4),'W',len(W),flush=True)
