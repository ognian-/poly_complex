from sage.all import *
from itertools import permutations,product
import json
import theory348_integral as n
import theory359_periods as p
import theory358_periods as t
x=json.load(open('campaign-code/theory360/period-hodge/generic-phase-probe.json'))
coeff={tuple(i['origin']):i['coefficient'] for i in x['attachment_coefficients']}
labels=n.top_labels()
def cv(c):return vector(ZZ,[c.get(k,0) for k in labels])
base=matrix(ZZ,[cv(t.top_coordinates(I,k)) for I in t.TRIPLES for k in range(3)]+[cv(p.elliptic_tube_coordinates(*z)) for z in p.family()]).transpose()
seen={};selected=[];M=base
for perm in permutations(range(5)):
 for sh in product(range(3),repeat=4):
  transformed={}
  for k,c in coeff.items():
   v=p.transform_origin(tuple((k[j]+sh[j])%3 for j in range(4)),perm)
   transformed[v]=transformed.get(v,0)+c*p.permutation_sign(perm)
  # Quotient the all81 sum relation explicitly by subtracting root coeff.
  vv=tuple(transformed.get(n.VERTICES[a],0)-transformed.get(n.VERTICES[n.DEFAULT_ROOT],0) for a in range(81) if a!=n.DEFAULT_ROOT)+(0,0,0,0)
  if vv in seen:continue
  seen[vv]={'permutation':list(perm),'sheet':list(sh)}
  col=matrix(ZZ,84,1,vv)
  if M.augment(col).rank()>M.rank():
   M=M.augment(col);selected.append(seen[vv]|{'rank_after':int(M.rank())})
  if M.rank()==84:break
 if M.rank()==84:break
allM=matrix(ZZ,list(seen.keys())).transpose()
d,u,v=M.smith_form();assert u*M*v==d
out={'unique_tested_chain_columns':len(seen),'rank':int(M.rank()),'selected_new_independent_producers':selected,'smith_selected_plus_old':[int(d[i,i]) for i in range(min(d.dimensions())) if d[i,i]],'old_rank':44,'all_seen_rank':int(allM.rank()),'all_seen_nonzero_torus':False}
open('campaign-code/theory360/period-hodge/projective-permutation-probe.json','w').write(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
