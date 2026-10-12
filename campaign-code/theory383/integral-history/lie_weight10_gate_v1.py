"""Changed next-weight matching after the full integral weight9 gate."""
from pathlib import Path
from functools import lru_cache
from itertools import product
import json,time
from sage.all import matrix,QQ,ZZ
D=Path(__file__).resolve().parent;gate=json.load(open(D/'lie-weight9-full-integral-v1.json'));assert gate['displayed_U_V_W_boundaries_exhaust_integer_cycle_kernel']
s=Path('campaign-code/theory382/integral-history/heisenberg_weight9_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('ws=[w for w in words(9)')],ns)
basis,words,lyndon,sub,faces,add,br,var,dec=[ns[k]for k in('basis','words','lyndon','sub','faces','add','br','var','dec')];old=ns['old'];p8=json.load(open('campaign-code/theory381/integral-history/heisenberg-weight8-v1.json'));p9=json.load(open('campaign-code/theory382/integral-history/heisenberg-weight9-v1.json'))
ws=sorted(w for w in words(10)if lyndon(w));bs=[basis(w)for w in ws];ix={w:i for i,w in enumerate(ws)};print('weight10dimension',len(ws),flush=True)
def coord(z):
 z=z.copy();c={}
 while z:
  w=min(z);v=z[w];assert w in ix;c[ix[w]]=v;z=add(z,basis(w),-v)
 return c
ims=[[sub(z,f)for f in faces]for z in bs];labels=sorted({(i,w)for im in ims for i,z in enumerate(im)for w in z});idx={a:i for i,a in enumerate(labels)};M=matrix(QQ,len(labels),len(ws),{(idx[i,w],j):c for j,im in enumerate(ims)for i,z in enumerate(im)for w,c in z.items()},sparse=True);K=M.right_kernel().basis_matrix().transpose();print('weight10kernel',K.ncols(),flush=True)
known=[br(br(br(dec(z),var(x)),var(y)),var(t))for z in old['cycles']for x,y,t in product('xy',repeat=3)]+[br(br(dec(z),var(x)),var(y))for z in p8['new_filler_cycles']for x,y in product('xy',repeat=2)]+[br(dec(z),var(x))for z in p9['new_filler_cycles']for x in'xy']
B=matrix(QQ,len(ws),len(known),{(i,j):c for j,z in enumerate(known)for i,c in coord(z).items()});assert M*B==0
pivots=B.augment(K).pivots();new_indices=[j-B.ncols()for j in pivots if j>=B.ncols()];new=[K.column(i)for i in new_indices];assert len(pivots)==K.ncols();rank=B.rank();print('knownrank',rank,'new',len(new),flush=True)
def enc(z):return[dict(word=list(w),coefficient=str(c))for w,c in sorted(z.items())]
cycles=[]
for v in new:
 z={}
 for c,b in zip(v,bs):z=add(z,b,c)
 assert all(not sub(z,f)for f in faces);cycles.append(enc(z))
out=dict(schema='Theory383Weight10AfterIntegralGate-v1',coefficient_ring='Q',weight9_gate_file='lie-weight9-full-integral-v1.json',weight9_gate_consumed=True,Lie_dimension=len(ws),joint_face_kernel=K.ncols(),known_U_V_W_boundary_columns=B.ncols(),known_boundary_rank=rank,new_complement_count=len(cycles),new_filler_cycles=cycles,new_degree3_faces='face0 equals namedcycle;allotherfaces0',new_degree3_cylinder_labels=['0000','0001','0011','0111','1111'],integral_weight10_saturation=False,all_weight_resolution=False,automatic_promotions=0)
(D/'lie-weight10-after-gate-v1.json').write_text(json.dumps(out,indent=2,default=int))
