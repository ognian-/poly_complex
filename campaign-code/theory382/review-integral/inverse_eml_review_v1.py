"""Independent finite Hensel and affine-residue controls for the new full EML proof."""
from pathlib import Path
from itertools import product
import json
O=Path('campaign-code/theory382/review-integral');rows=[]
for k in range(1,8):
    modulus=3**k;f=[(x*x*x+x+1)%modulus for x in range(modulus)]
    assert len(set(f))==modulus
    inverse=[0]*modulus
    for x,y in enumerate(f):inverse[y]=x
    assert all(inverse[y]%3==(2*y+1)%3 for y in range(modulus))
    assert all(f[x]%3==(2*x+1)%3 for x in range(modulus))
    if k>1:
        lower=modulus//3
        assert all(sum((z*z*z+z+1-b)%modulus==0 for z in range(inverse[b]%lower,modulus,lower))==1 for b in range(modulus))
    rows.append(dict(exponent=k,modulus=modulus,bijective=True,forward_and_inverse_affine_residue=True))
points=list(product(range(3),repeat=2))
affine={tuple((c+a*x+b*y)%3 for x,y in points) for c,a,b in product(range(3),repeat=3)}
assert len(affine)==27 and tuple(x*y%3 for x,y in points) not in affine
for z in affine:assert tuple((2*x+1)%3 for x in z) in affine
assert all((z[0]+z[4]-z[3]-z[1])%3==0 for z in affine)
out=dict(schema='Theory382IndependentInverseEML-v1',status='PASS_WRITTEN_PROOF_WITH_FINITE_CONTROLS',Hensel_controls=rows,binary_affine_functions=27,xy_absent=True,common_field_branch_argument=True,automatic_promotions=0,formal_field_embedding_proof=False,guard='One fixed signature {1,+,-, f=t^3+t+1, unique real f^-1}; no arbitrary real constants, arbitrary constructed-macro inverse, division-by-3 primitive, or unrestricted compiler impossibility.')
(O/'inverse-eml-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS full inverse EML independent finite controls')
