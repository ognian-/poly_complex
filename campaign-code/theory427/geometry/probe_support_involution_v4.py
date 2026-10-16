from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))['generators'];R=PolynomialRing(QQ,names=('g','c','ii','rt2','zz3','t','z','u','V','zeta3','r','i','cube_root_3','k'));g,c,ii,rt2,zz3,t,z,u,V,zeta3,r,i,cube_root_3,k=R.gens();lookup={};polys=[]
for i,r in enumerate(cat):
 pp=tuple(R.fraction_field()(s)for s in r['ideal_generators']);polys.append(pp);key=(json.dumps(r['coefficient_field'],sort_keys=True),pp);lookup[key]=i
pairs=[]
for i,r in enumerate(cat):
 pp=tuple(f.subs({u:-u})for f in polys[i]);key=(json.dumps(r['coefficient_field'],sort_keys=True),pp)
 if key in lookup:pairs.append((i,lookup[key]))
gl=json.load(open('campaign-code/theory408/root/marking/integral-gluing-output-v1.json'));NN=matrix(QQ,gl['primitive_NS_original22']);hh=vector(QQ,[0]*20+[1,1]);ll=list(matrix(QQ,gl['branch_lines_original22']).rows())+[vector(QQ,[0]*20+[1,0])];lines=[NN.solve_left(x)for x in ll];hl=NN.solve_left(hh)
A=matrix(QQ,[list(map(QQ,cat[i]['NS_coordinates']))for i,j in pairs]+lines);B=matrix(QQ,[list(map(QQ,cat[j]['NS_coordinates']))for i,j in pairs]+[hl-v for v in lines]);print('pairsrank',len(pairs),A.rank(),flush=True)
assert A.rank()==18;M=A.solve_right(B);assert A*M==B and M*M==1
G=matrix(QQ,json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))['primitive_NS_Gram']);assert M*G*M.T==G
orb=json.load(open('campaign-code/theory422/geometry/catalog-orbit-class-producers-v1.json'))['new_class_rows'];rows=[]
for i,r in enumerate(orb):
 v=vector(QQ,r['class_vector']);iv=v*M;fixed=iv==v
 rows.append(dict(index=i,class_vector=list(map(str,v)),involuted_class=list(map(str,iv)),fixed_support=fixed,exact_equation_constraint='u-even Q and B moduloQ; normalizedQ=u²+q2(t,z), B=b3(t,z), hence b3²=G6+q2³'if fixed else 'Support must move to its distinct involutedNS class; cannot use an invariant ideal.',existing_words=r['generator_word']))
out=dict(schema='Theory427SupportActualInvolutionConstraints-v1',status='PASS',map='(t,z,u,V)→(t,z,−u,V)',actual_catalog_pairs=pairs,additional_branch_pairs='six actual lines t/z=0,infinity,±1,±1/3 withV=±iu³ are exchanged byu→−u; branch classes from408',NS_action=[list(map(str,x))for x in M],NS_fixed_rank=18-(M-1).rank(),rows=rows,fixed_new_supports=sum(r['fixed_support']for r in rows),proof='The displayed ambient involution preserves the literal sextic. Exact polynomial substitution matches the recorded ideals at identical coefficient places. Their18 independentNS classes determine its actual action. Unique irreducible support for every132 class then implies actual ideal invariance precisely when class is fixed. For an invariant irreducible conic its quadratic equation is u-even (an odd quadratic would factoru); itsu² coefficient must be nonzero (otherwise binaryQ factors). NormalizeQ=u²+q2. Invariance ofV=B gives an even representativeB moduloQ, reducible to a binary cubic. Substituting u²=−q2 yields b3²=G6+q2³.',guard='New exact equations/NS constraints on all132; no particular missing support coefficients solved. Nonfixedclasses need equivariant paired ideals, not this invariant ansatz.',remaining='Solve a specified coefficient system and select its exact complex place andNS intersection vector; full144 moving action and original134/18/84/Picard0/Brauer comparisons',automatic_promotions=0,root_adjudicated=False)
(D/'support-involution-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS support parity',out['fixed_new_supports'])
