"""Full marked weight-nine integral Lie cycle and displayed boundary lattices."""
from pathlib import Path
from functools import lru_cache
import json
from sage.all import matrix,ZZ,QQ
D=Path(__file__).resolve().parent
# Reconstruct changed integral matrices, consume preceding rational attachments as inputs.
s=Path('campaign-code/theory382/integral-history/heisenberg_weight9_v1.py').read_text();prefix=s[:s.index('ws=[w for w in words(9)')];ns={"__file__":__file__};exec(prefix,ns)
basis,words,lyndon,sub,faces,add,br,var,dec=[ns[k]for k in('basis','words','lyndon','sub','faces','add','br','var','dec')]
r=json.loads(Path('campaign-code/theory382/integral-history/heisenberg-weight9-v1.json').read_text());old=ns['old'];prior=json.loads(Path('campaign-code/theory381/integral-history/heisenberg-weight8-v1.json').read_text())
ws=sorted(w for w in words(9)if lyndon(w));ix={w:i for i,w in enumerate(ws)}
def coordinates(z):
 z=z.copy();out={}
 while z:
  w=min(z);c=z[w];assert w in ix and c in ZZ,(w,c);out[ix[w]]=ZZ(c);z=add(z,basis(w),-c)
 return out
cycles=[dec(z)for z in r['full_cycle_basis']];known=[br(br(dec(z),var(x)),var(y))for z in old['cycles']for x in['x','y']for y in['x','y']]+[br(dec(z),var(x))for z in prior['new_filler_cycles']for x in['x','y']];new=[dec(z)for z in r['new_filler_cycles']]
for z in cycles+known+new:assert all(not sub(z,f)for f in faces)
def mat(zs):return matrix(ZZ,len(ws),len(zs),{(i,j):c for j,z in enumerate(zs)for i,c in coordinates(z).items()})
C,B=mat(cycles),mat(known+new)
def smith(M):
 S=M.smith_form()[0];return[abs(int(S[i,i]))for i in range(min(S.dimensions()))if S[i,i]]
csm,bsm=smith(C),smith(B)
assert C.rank()==B.rank()==88 and all(x==1 for x in csm)
# The inherited rational joint kernel has rank88; the complete integer coordinates are saturated.
coords=C.solve_right(B);assert all(x in ZZ for x in coords.list());rels=smith(matrix(ZZ,coords))
assert bsm==rels
out=dict(schema='Theory383FullWeight9Integral-v1',coefficient_ring='Z',lie_lyndon_dimension=len(ws),cycle_rank=C.rank(),displayed_boundary_columns=B.ncols(),displayed_boundary_rank=B.rank(),cycle_smith=csm,boundary_smith=bsm,cycle_to_boundary_quotient_torsion=[x for x in rels if x>1],all88_cycles_and_all88_boundary_generators_integral_Lyndon_coordinates=True,complete_joint_face_kernel_saturated=True,displayed_U_V_W_boundaries_exhaust_integer_cycle_kernel=all(x==1 for x in rels),coordinate_matrices=dict(cycle=[list(v)for v in C.rows()],boundary=[list(v)for v in B.rows()]),weight10_not_attempted_before_integral_gate=True,full_integral_resolution=False,automatic_promotions=0)
def norm(x):
 if isinstance(x,dict):return{k:norm(v)for k,v in x.items()}
 if isinstance(x,list):return[norm(v)for v in x]
 try:return int(x)
 except:return x
(D/'lie-weight9-full-integral-v1.json').write_text(json.dumps(norm(out),indent=2));print('full weight9',len(ws),C.rank(),B.rank(),'torsion',out['cycle_to_boundary_quotient_torsion'],flush=True)
