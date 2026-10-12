from pathlib import Path
from itertools import product
import json
from sage.all import matrix,QQ,GF
D=Path('campaign-code/theory383/review-integral');P=Path('campaign-code/theory383/integral-history');s=Path('campaign-code/theory382/integral-history/heisenberg_weight9_v1.py').read_text();ns={'__file__':str(D/'lie_reconstruction_v1.py')};exec(s[:s.index('ws=[w for w in words(9)')],ns)
basis,words,lyndon,sub,faces,add,br,var,dec=[ns[k]for k in('basis','words','lyndon','sub','faces','add','br','var','dec')]
p8=json.load(open('campaign-code/theory381/integral-history/heisenberg-weight8-v1.json'));p9=json.load(open('campaign-code/theory382/integral-history/heisenberg-weight9-v1.json'));p10=json.load(open(P/'lie-weight10-after-gate-v1.json'));old=ns['old'];rows=[]
for weight in[9,10]:
 ws=sorted(w for w in words(weight)if lyndon(w));bs=[basis(w)for w in ws];ix={w:i for i,w in enumerate(ws)}
 ims=[[sub(z,f)for f in faces]for z in bs];lab=sorted({(i,w)for im in ims for i,z in enumerate(im)for w in z});li={x:i for i,x in enumerate(lab)}
 M=matrix(GF(1000003),len(lab),len(ws),{(li[i,w],j):c for j,im in enumerate(ims)for i,z in enumerate(im)for w,c in z.items()},sparse=True)
 rank=M.rank();expected=88 if weight==9 else 300;assert rank==len(ws)-expected
 if weight==9:zs=[dec(z)for z in p9['full_cycle_basis']];known_count=88
 else:
  zs=[br(br(br(dec(z),var(x)),var(y)),var(t))for z in old['cycles']for x,y,t in product('xy',repeat=3)]+[br(br(dec(z),var(x)),var(y))for z in p8['new_filler_cycles']for x,y in product('xy',repeat=2)]+[br(dec(z),var(x))for z in p9['new_filler_cycles']for x in'xy'];known_count=len(zs);assert known_count==176;zs +=[dec(z)for z in p10['new_filler_cycles']]
 coords=[]
 for z in zs:
  assert all(not sub(z,f)for f in faces);q=z.copy();c={}
  while q:
   w=min(q);a=q[w];assert w in ix;c[ix[w]]=a;q=add(q,basis(w),-a)
  coords.append(c)
 B=matrix(GF(1000003),len(ws),len(zs),{(i,j):c for j,z in enumerate(coords)for i,c in z.items()},sparse=True);brank=B.rank();assert brank==expected
 rows.append(dict(weight=weight,basis_dimension=len(ws),face_modular_rank=rank,prime=1000003,exact_zero_face_cycles=len(zs),cycle_modular_rank=brank,known_independent_columns=known_count,rational_kernel_dimension=expected,proof='Exact rational face-zero columns give lower kernel bound; finite-field face rank gives upper rational-kernel bound. Finite-field cycle rank certifies rational independence. Equal bounds decide dimension over Q; no integral saturation inferred from modular rank.'))
 print(weight,rows[-1],flush=True)
(D/'lie-reconstruction-v1.json').write_text(json.dumps(dict(schema='Theory383IndependentLieReconstruction-v1',status='PASS',rows=rows,automatic_promotions=0),indent=2))
