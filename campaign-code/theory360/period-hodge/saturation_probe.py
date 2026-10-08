from sage.all import *
from itertools import permutations,product
import json
import theory348_integral as n
import theory359_periods as p
import theory358_periods as t
x=json.load(open('campaign-code/theory360/period-hodge/generic-phase-probe.json'));coeff={tuple(i['origin']):i['coefficient'] for i in x['attachment_coefficients']}
labels=n.top_labels(); seen={}
for perm in permutations(range(5)):
 for sh in product(range(3),repeat=4):
  transformed={}
  for k,c in coeff.items():
   v=p.transform_origin(tuple((k[j]+sh[j])%3 for j in range(4)),perm)
   transformed[v]=transformed.get(v,0)+c*p.permutation_sign(perm)
  vv=tuple(transformed.get(n.VERTICES[a],0)-transformed.get(n.VERTICES[n.DEFAULT_ROOT],0) for a in range(81) if a!=n.DEFAULT_ROOT)+(0,0,0,0)
  seen.setdefault(vv,{'permutation':list(perm),'sheet':list(sh)})
old=[t.top_coordinates(I,k) for I in t.TRIPLES for k in range(3)]+[p.elliptic_tube_coordinates(*z) for z in p.family()]
oldrows=[tuple(c.get(l,0) for l in labels) for c in old]
G=matrix(ZZ,list(seen)); H=matrix(ZZ,oldrows+list(seen));print('unique',len(seen),flush=True)
gb=G.row_module().basis_matrix();hb=H.row_module().basis_matrix();print('hnf done',flush=True)
def smith(M):
 d,u,v=M.smith_form();assert u*M*v==d
 return {'rank':int(M.rank()),'smith':[int(d[i,i]) for i in range(min(d.dimensions())) if d[i,i]],'index_if_full_rank':int(abs(M.det()))if M.is_square()else None}
x={'unique_whole_family':len(seen),'whole_commutator_lattice':smith(gb),'whole_commutator_plus_old':smith(hb),'whole_family_hnf':[[int(c)for c in row]for row in hb.rows()],'full_integral_weight_or_deck_split':False,'automatic_promotions':0}
open('campaign-code/theory360/period-hodge/whole-family-saturation-probe.json','w').write(json.dumps(x,indent=2)+'\n')
print(json.dumps({k:v for k,v in x.items()if k!='whole_family_hnf'},indent=2))
