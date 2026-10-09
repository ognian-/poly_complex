from sage.all import *
from pathlib import Path
import json
D=Path('campaign-code/theory361/period-frontier')
f=json.load(open(D/'graph-product-projective.json'));G=matrix(ZZ,f['family_hnf'])
d=json.load(open(D/'graph-family-defect-comparison.json'));R=matrix(ZZ,d['producer_quotient_native_matrix'])
j=json.load(open(D/'integral-compactification-maps.json'));J=matrix(ZZ,j['marked_jpush_homology_matrix'])
xx=next(identity_matrix(ZZ,84).row(i) for i in range(84) if gcd((identity_matrix(ZZ,84).row(i)*R)[4],9)==1)
M=G*J.transpose();S,U,V=M.smith_form();assert U*M*V==S
target=3*xx*J.transpose();tv=target*V
dd=vector(ZZ,84)
for i in range(10):
    assert tv[i]%S[i,i]==0
    dd[i]=tv[i]//S[i,i]
cc=dd*U;assert cc*M==target
yy=3*xx-cc*G
assert J*yy==0
rx=xx*R;ry=yy*R
mods=[3,3,3,3,9]
assert any(int(v%m) for v,m in zip(ry,mods))
assert all(int((3*v)%m)==0 for v,m in zip(ry,mods))
assert gcd(rx[4],9)==1
out={'schema':'Theory361ProducerCompactBoundaryNontrivialExtension-v1','automatic_promotions':0,
     'exact_sequence':'0→Z/3(boundarykerneldefect)→Z/9⊕(Z/3)^4(fullproducerdefect)→(Z/3)^5(compactimage defect)→0',
     'sequence_nonsplit':True,'reason':'fullproducerquotient has exponent9, while both outsidegroups have exponent3',
     'native_requested_primitive_direction':list(map(int,xx)),
     'native_direction_residual':[int(v%m) for v,m in zip(rx,mods)],
     'existing_graph_lattice_combination':list(map(int,cc)),
     'boundary_kernel_direction':list(map(int,yy)),
     'boundary_kernel_residual':[int(v%m) for v,m in zip(ry,mods)],
     'exact_identity':'boundarydirection=3*nativerequest-existinggraphlatticecombination; J(boundarydirection)=0',
     'geometric_cycle_claim':False,
     'authority':'exactnative obstructioncoordinates and comparison maps, no physicalprimitivecycle from saturation'}
(D/'producer-compact-boundary-extension.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('native_requested_primitive_direction','existing_graph_lattice_combination','boundary_kernel_direction')},indent=2))
