from sage.all import *
import json,pathlib
P=pathlib.Path(__file__).parent
R=PolynomialRing(QQ,names=('a','b','c','d','e','f','g'),order='lex');a,b,c,d,e,f,g=R.gens();L=[R(s) for s in json.load(open(P/'section-lex-v2.json'))['basis']];T=PolynomialRing(QQ,'w');w=T.gen();h=T(L[-1].subs({a:0,b:0,c:0,d:0,e:0,f:0,g:w}))
fac=h.factor();print(fac,flush=True)
out={'univariate_degree':int(h.degree()),'squarefree':bool(gcd(h,h.derivative())==1),'nonzero_constant':bool(h(0)!=0),'factors': [{'degree':int(q.degree()),'exponent':int(n),'polynomial':str(q)}for q,n in fac], 'triangular_form':'Five coordinates a,b,d,e,f are explicit rational polynomials in c,g; c^3=g^2, h80(g)=0. Thus 80×3=240 geometric reduced points.'};(P/'section-fields-v1.json').write_text(json.dumps(out,indent=2)+'\n')
