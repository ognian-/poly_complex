"""Complete weight10 integer Lyndon saturation, consuming rational weight10 gate."""
from pathlib import Path
from itertools import product
import json,gzip
from sage.all import matrix,ZZ,QQ,lcm
D=Path(__file__).resolve().parent
s=Path('campaign-code/theory382/integral-history/heisenberg_weight9_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('ws=[w for w in words(9)')],ns)
basis,words,lyndon,sub,faces,add,br,var,dec=[ns[k]for k in('basis','words','lyndon','sub','faces','add','br','var','dec')];old=ns['old'];p8=json.load(open('campaign-code/theory381/integral-history/heisenberg-weight8-v1.json'));p9=json.load(open('campaign-code/theory382/integral-history/heisenberg-weight9-v1.json'));p10=json.load(open('campaign-code/theory383/integral-history/lie-weight10-after-gate-v1.json'))
ws=sorted(w for w in words(10)if lyndon(w));ix={w:i for i,w in enumerate(ws)}
def coord(z):
 z=z.copy();c={}
 while z:
  w=min(z);v=z[w];assert w in ix;c[ix[w]]=v;z=add(z,basis(w),-v)
 return c
known=[br(br(br(dec(z),var(x)),var(y)),var(t))for z in old['cycles']for x,y,t in product('xy',repeat=3)]+[br(br(dec(z),var(x)),var(y))for z in p8['new_filler_cycles']for x,y in product('xy',repeat=2)]+[br(dec(z),var(x))for z in p9['new_filler_cycles']for x in'xy'];new=[dec(z)for z in p10['new_filler_cycles']];cs=[coord(z)for z in known+new];dens=[lcm([QQ(c).denominator()for c in z.values()])for z in cs];assert all(not sub(z,f)for z in known+new for f in faces)
M=matrix(ZZ,len(ws),len(cs),{(i,j):ZZ(c*dens[j])for j,z in enumerate(cs)for i,c in z.items()});print('weight10 integer matrix',M.dimensions(),flush=True)
S=M.smith_form()[0];sm=[abs(int(S[i,i]))for i in range(min(S.dimensions()))if S[i,i]];print('smith',len(sm),set(sm),flush=True)
out=dict(schema='Theory384Weight10Integral-v1',Lie_dimension=len(ws),boundary_columns=len(known),retained_fillers=len(new),column_denominators=list(map(int,dens)),rank=len(sm),smith=sm,quotient_torsion=[v for v in sm if v>1],saturated_in_Lyndon=all(v==1 for v in sm),rational_joint_face_kernel_dimension=p10['joint_face_kernel'],exhausts_integer_kernel=len(sm)==300 and all(v==1 for v in sm),all_integer_lyndon_coordinates=True,all_actual_faces_zero=True,matrix=[list(r)for r in M.rows()],all_weight_resolution=False,automatic_promotions=0)
(D/'lie-weight10-integral-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,default=int).encode(),mtime=0))
