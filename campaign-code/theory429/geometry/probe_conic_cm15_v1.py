from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;data=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'));cat=data['generators'];G=matrix(ZZ,data['primitive_NS_Gram']);rows=[]
for a,b in [(49,65),(54,72),(69,80)]:
 u=vector(ZZ,list(map(ZZ,cat[a]['NS_coordinates'])));v=vector(ZZ,list(map(ZZ,cat[b]['NS_coordinates'])));w=u+v
 rows.append(dict(pair=[a,b],square=int(w*G*w),coordinate_content=int(gcd(list(w))),NS_pairing_divisibility=int(gcd(list(w*G))),catalog_section_candidates=[i for i,r in enumerate(cat)if w*G*vector(QQ,list(map(QQ,r['NS_coordinates'])))==1],class_vector=list(map(int,w))))
assert all(r['square']==0 and r['coordinate_content']==1 for r in rows)
(D/'conic-primitive-fiber-output-v1.json').write_text(json.dumps(dict(status='PASS',rows=rows,guard='Actual primitive NS lattice and inherited three phase-selected pairs. Nefness follows from distinct effective smooth rational components with intersection two. Full fourteen-coefficient equations and original period markings remain separate.',automatic_promotions=0),indent=2)+'\n')
U=[i for i in range(15)if gcd(i,15)==1];phi={1,2,4,7};stab=[i for i in U if {i*j%15 for j in phi}==phi];assert stab==[1]
(D/'cm15-current-donor-output-v1.json').write_text(json.dumps(dict(status='PASS',C15='y^2=x^15-1',quotient_maps=[dict(target='C3',x_map='x^5',degree=5,H10_pullback_indices=[5]),dict(target='C5',x_map='x^3',degree=3,H10_pullback_indices=[3,6])],primitive_H10_indices=sorted(phi),CM_type_stabilizer=stab,primitive_factor_dimension=4,comparison='The primitive CM type is primitive because its stabilizer in the abelian Galois group is trivial. Its four-dimensional abelian factor is simple. Any H1 map from a two-dimensional abelian variety, including the changed quaternionic E_i^2 donor, has zero projection to this factor.',guard='This rules out direct H1 supply to the primitive factor. It does not exclude maps to the C3/C5 factors, higher correspondences, ordered four-cup constructions, or all CM15 producers.',automatic_promotions=0),indent=2)+'\n')
print('PASS conic',[(r['NS_pairing_divisibility'],r['catalog_section_candidates'][:6])for r in rows],'CM15',stab)
