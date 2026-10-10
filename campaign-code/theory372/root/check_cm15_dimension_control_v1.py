"""Independent finite Hodge-label control, required by new full-lattice proof.

This checks the inherited actual CM15 label/CM-type presentation; it does not
produce an algebraic cycle or independently establish the period marking.
"""
from pathlib import Path
from hashlib import sha256
from itertools import combinations
import json

R=Path(__file__).resolve().parents[3]
U=[1,2,4,7,8,11,13,14]
rows=[]
for degree in [2,4]:
    coords=list(combinations(range(1,15),degree))
    balanced=[a for a in coords if all(sum(1<=(u*x)%15<=7 for x in a)==degree//2 for u in U)]
    rotation_fixed=[a for a in coords if sum(a)%15==0]
    products=[a for a in balanced if all(15-x in a for x in a)]
    exceptional=[a for a in balanced if a not in products]
    assert len(balanced)=={2:7,4:33}[degree]
    assert all(a in rotation_fixed for a in balanced)
    if degree==4: assert len(products)==21 and len(exceptional)==12
    rows.append(dict(degree=degree,ambient_coordinates=len(coords),
        balanced_character_subsets=[list(a)for a in balanced],
        balanced_count=len(balanced),rotation_fixed_count=len(rotation_fixed),
        divisor_pair_count=len(products),exceptional_count=len(exceptional),
        rotation_fixed_nonhodge_controls=[list(a)for a in rotation_fixed if a not in balanced]))
source=R/'campaign-code/theory371/geometry/CM15-complete-exceptional-lattice-v1.json'
b=source.read_bytes()
out=dict(schema='Theory372IndependentCM15HodgeDimensionControl-v1',
    status='PASS',rows=rows,unit_group=U,holomorphic_labels=list(range(1,8)),
    necessary_inherited_marking=dict(path=str(source.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest()),
    proof_scope='Enumerates all1001 four-label subsets and checks every cyclotomic Galois unit. Separate opposite-pair products21 and mixed exceptional12. Rotation invariance alone is not asserted to certify Hodge type.',
    authority='Exact finite combinatorial control conditional on inherited actual H1 eigenspace/CM-type marking.',
    integral_saturation_independently_checked=False,cycle_algebraicity_supplied=False,
    automatic_promotions=0)
p=R/'campaign-code/theory372/root/independent-cm15-dimension-control-v1.json'
p.open('x').write(json.dumps(out,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status='PASS',balanced_H2=7,balanced_H4=33,divisor_pair_labels=21,exceptional_labels=12,
    rotation_fixed_H4=rows[1]['rotation_fixed_count'],rotation_alone_not_hodge=len(rows[1]['rotation_fixed_nonhodge_controls']))))
