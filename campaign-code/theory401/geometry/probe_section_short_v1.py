from sage.all import *
import json,pathlib
P=pathlib.Path(__file__).parent;R=PolynomialRing(QQ,names=('a','b','c','d','e','f','g'),order='lex');a,b,c,d,e,f,g=R.gens();L=[R(s)for s in json.load(open(P/'section-lex-v2.json'))['basis']];T=PolynomialRing(QQ,'w');w=T.gen();h=T(L[-1](0,0,0,0,0,0,w));out=[]
for q,n in h.factor():
 dct={}
 for x in [a,b,d,e,f]:
  poly=next(p for p in L if p.degree(x)==1)-x
  # eliminate c factors, only one c for a,b
  ce=int(poly.degree(c)); cp=T((-poly)(0,0,1,0,0,0,w))%q
  dct[str(x)]={'c_power':ce,'g_polynomial':str(cp)}
 out.append({'g_polynomial':str(q),'g_degree':int(q.degree()),'coordinates':dct})
(P/'section-short-fields-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out[0],indent=2))
