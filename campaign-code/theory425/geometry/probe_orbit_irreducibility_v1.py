from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;g=json.load(open('campaign-code/theory408/root/marking/integral-gluing-output-v1.json'));s=json.load(open('campaign-code/theory408/root/marking/short-divisor-output-v1.json'));cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'));orb=json.load(open('campaign-code/theory422/geometry/catalog-orbit-class-producers-v1.json'))
N=matrix(QQ,g['primitive_NS_original22']);G=matrix(QQ,g['primitive_NS_Gram']);assert G==matrix(QQ,cat['primitive_NS_Gram'])
h=vector(QQ,[0]*20+[1,1]);lines=list(matrix(QQ,g['branch_lines_original22']).rows())+[vector(QQ,[0]*20+[1,0])];lines+=[h-x for x in list(lines)];ln=[N.solve_left(x)for x in lines]
reducible={tuple(a+b)for i,a in enumerate(ln)for b in ln[i+1:]if a*G*b==1};assert len(reducible)==30
census={tuple(map(QQ,r['NScoords']))for r in s['rows']if r['degree']=='2'}-reducible;assert len(census)==1620
rows=[]
for i,x in enumerate(orb['new_class_rows']):
 v=tuple(map(QQ,x['class_vector']));rows.append(dict(index=i,irreducible_census_member=v in census,reducible_line_pair=v in reducible))
assert len(rows)==132 and all(r['irreducible_census_member']for r in rows)
out=dict(schema='Theory425OrbitIrreducibleSupportExistence-v1',status='PASS',rows=rows,proof='Actual NS coordinate Gram identification is checked, and all132 changed target vectors are in the1620 irreducible census and outside all30 effective degree2 line-pair classes. K3 Riemann-Roch with positive ample degree gives effectivity. A reducible divisor of degree2 must consist of two degree1 components, already enumerated among12 lines, or twice a line (square-8), so these square-2 classes have unique irreducible degree2 supports. This is existence and uniqueness, not their equations or marked transport functions.',new_frontier='132 supports exist irreducibly outside the old174 positive cone; exact equation/field-place/root and geometric word action producers remain missing.',completed_input_qualification='Theory424 record24 completed literal174 rational functions and312 fixed352-product relation witnesses. Only moving supports, composition, full144 geometric actions and original marked comparison remain; their fixed-catalog existence is not reopened.',guard='Theory425 root order4 field map acts on the C49 normalization and its49 forms. It does not automatically act on the K3 conic NS receiver or supply any missing144 K3 geometric actions. No original134/18/84 or Chow comparison is inferred.',root_adjudicated=False,automatic_promotions=0)
(D/'orbit-irreducibility-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS all132 unique irreducible supports; equations still missing')
