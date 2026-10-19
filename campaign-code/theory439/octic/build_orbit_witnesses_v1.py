from pathlib import Path
import json
from sage.all import ZZ,matrix
P=Path(__file__).resolve().parent
d=json.loads((P/'orbit-descent-output-v2.json').read_text());out=[]
for r in d['subgroup_receipts']:
 A=matrix(ZZ,r['orbit_cycles_in_fixed_basis'])
 H,U=A.hermite_form(transformation=True,include_zero_rows=False)
 assert U*A==H and H==matrix(ZZ,r['orbit_image_Hermite_basis'])
 out.append(dict(subgroup=r['subgroup'],Hermite_basis=[[int(v)for v in row]for row in H.rows()],
                 Hermite_basis_in_orbit_cycles=[[int(v)for v in row]for row in U.rows()]))
(P/'orbit-image-witnesses-v1.json').write_text(json.dumps(dict(schema='Theory439OrbitImageWitnesses-v1',subgroups=out,automatic_promotions=0),indent=2)+'\n')
print('Ten exact Hermite expression identities passed.')
