"""Integral signed norms from the actual fourfold A7 tensor target.

The target is retained in its512 orbit coordinates. This does not identify
projective fourfold integral cohomology with the Milnor invariant lattice.
"""
from sage.all import *
from itertools import product
from pathlib import Path
from hashlib import sha256
import json

D=Path(__file__).resolve().parent
ROOT=D.parents[2]
p=ROOT/'campaign-code/theory425/root/octic-target-integral-output-v1.json'
j=json.loads(p.read_text())
C=matrix(ZZ,256,512,{(i,k):v for i,k,v in j['constraints']['sparse']})
K=matrix(ZZ,300,512,{(i,k):v for i,k,v in j['kernel']['basis_sparse']})
indices=list(product(range(7),repeat=4))
entries={}
for row,ix in enumerate(indices):
    # Basis is tensor_j(e_ix[j]-e_7). In the signed norm, evaluating the
    # first coordinate at0 uniquely selects shift=-first_index mod8.
    for bits in product(range(2),repeat=4):
        point=[ix[a] if bits[a]==0 else 7 for a in range(4)]
        shift=(-point[0])%8
        triple=[(point[a]+shift)%8 for a in [1,2,3]]
        col=64*triple[0]+8*triple[1]+triple[2]
        key=(row,col)
        entries[key]=entries.get(key,0)+(-1)**(sum(bits)+shift)
N=matrix(ZZ,len(indices),512,entries).dense_matrix()
assert N*C.transpose()==0
print('norm target constraints passed',flush=True)
H,U=N.hermite_form(transformation=True,include_zero_rows=False)
assert H==U*N and H.nrows()==300
assert H.row_module()==K.row_module()
# Convert the exact Hermite lifts to the retained literal kernel basis.
piv=H.pivots()
change=K.matrix_from_columns(piv)*H.matrix_from_columns(piv).inverse()
assert change*H==K and all(c in ZZ for c in change.list())
lifts=matrix(ZZ,change)*U
assert lifts*N==K
controls=[]
for coeffs in [vector(ZZ,[int(i==0)for i in range(300)]),
               vector(ZZ,[int(i==1)+3*int(i==123)-2*int(i==299)for i in range(300)])]:
    pre=coeffs*lifts
    assert pre*N==coeffs*K
    controls.append(dict(target_coefficients=[[i,int(a)]for i,a in enumerate(coeffs)if a],
                         preimage_tensor_coefficients=[[i,int(a)]for i,a in enumerate(pre)if a]))
# A literal full4096 norm, independent of the orbit-coordinate shortcut,
# validates the sign and the first tensor generator and supplies a hostile.
fullminus=vector(ZZ,4096)
fullplus=vector(ZZ,4096)
ix=indices[0]
for bits in product(range(2),repeat=4):
    point=[ix[a] if bits[a]==0 else 7 for a in range(4)]
    for shift in range(8):
        pt=[(v+shift)%8 for v in point]
        pos=512*pt[0]+64*pt[1]+8*pt[2]+pt[3]
        fullminus[pos]+=(-1)**(sum(bits)+shift)
        fullplus[pos]+=(-1)**sum(bits)
for ix in product(range(8),repeat=4):
    i,a,b,c=ix
    pos=512*i+64*a+8*b+c
    assert fullminus[pos]==(-1)**i*N[0,64*((a-i)%8)+8*((b-i)%8)+(c-i)%8]
assert fullminus!=fullplus and fullminus!=0
out=dict(schema='Theory427IntegralSignedTargetNorm-v1',status='PASS-PENDING-REVIEW',
    receiver='Actual augmentation ideal A7 tensor fourth power with diagonal C8 action; retained minus-character rank300 lattice',
    tensor_basis='Lexicographic (e_a-e_7) tensor(e_b-e_7) tensor(e_c-e_7) tensor(e_d-e_7), a,b,c,d=0..6',
    target_basis='Theory425 kernel rows in512 orbit coordinates',
    norm='sum_(j=0)^7 (-1)^j g^j',norm_rows=2401,norm_columns=512,
    norm_sparse=[[int(i),int(k),int(v)]for(i,k),v in sorted(N.dict().items())if v],
    lifts_shape=[300,2401],lifts_sparse=[[int(i),int(k),int(v)]for(i,k),v in sorted(lifts.dict().items())if v],
    exact_full_identity='lifts * signed_norm = retained K',integral_surjective=True,
    norm_cokernel_order=1,changed_controls=controls,unsigned_norm_hostile_rejected=True,
    source_mechanism='Milne CFT4.03 II.3: induced-module acyclicity, augmentation dimension shifting and cyclic periodicity',
    target_input=dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size,sha256=sha256(p.read_bytes()).hexdigest()),
    guards=['A signed norm on this target, not a primitive average or an idempotent integral projector.',
            'The mod2 nonliftable kernel direction remains: it is not a vector of the integral target K.',
            'No full fourfold integral cover/Gysin comparison, Smith factors or original24/Pham basis.'],
    root_adjudicated=False,automatic_promotions=0)
(D/'octic-signed-norm-output-v1.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
print(json.dumps(dict(status=out['status'],integral_surjective=True,lift_nonzeros=len(out['lifts_sparse']))),flush=True)
