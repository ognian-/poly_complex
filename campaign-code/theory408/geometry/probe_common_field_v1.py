from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();m=json.load(open('campaign-code/theory401/geometry/section-short-fields-v1.json'));R=PolynomialRing(QQ,'x');x=R.gen();fs=[R(a['g_polynomial'].replace('w','x'))for a in m[:2]]
print('PARI compositum start',flush=True);co=pari(fs[0]).polcompositum(pari(fs[1]),1);print('components',len(co),flush=True)
rows=[]
for j,rr in enumerate(co):
 f=R(rr[0]);A=R(rr[1].lift());B=R(rr[2].lift());
 assert fs[0](A)%f==0 and fs[1](B)%f==0
 F=GF(4177);RF=PolynomialRing(F,'x');red=RF(f);roots=red.roots(multiplicities=False);matching=[int(r)for r in roots if F(A(ZZ(r)))==382 and F(B(ZZ(r)))==3]
 row={'component':j,'degree':int(f.degree()),'polynomial':str(f),'first_g':str(A),'second_g':str(B),'simple_mod4177_roots':len(roots),'matching_g382_g3_roots':matching,'seconds':time.time()-start};rows.append(row)
 print(j,f.degree(),matching,flush=True)
(D/'common-field-output-v1.json').write_text(json.dumps({'schema':'Theory408ExactCommonCoefficientAlgebra-v1','rows':rows,'automatic_promotions':0,'remaining':'Add specified cube-root factors and allorderedlabels, selectonecomplexembedding matchingonecommon4177prime; separate embeddings not declared identical.'},indent=2)+'\n')
