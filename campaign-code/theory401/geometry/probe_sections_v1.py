from sage.all import *
import json,time,pathlib
R=PolynomialRing(QQ,names=('a','b','c','d','e','f','g'),order='degrevlex');a,b,c,d,e,f,g=R.gens()
P=[d*d-a*a*a,2*d*e-3*a*a*b-1,e*e+2*d*f-3*a*a*c-3*a*b*b,2*d*g+2*e*f-b*b*b-6*a*b*c+5,f*f+2*e*g-3*a*c*c-3*b*b*c,2*f*g-3*b*c*c-4,g*g-c*c*c]
I=R.ideal(P);t=time.time();print('start',flush=True)
G=I.groebner_basis();print('basis',len(G),'time',time.time()-t,flush=True)
print('dimension',I.dimension(),'degree',I.vector_space_dimension(),flush=True)
pathlib.Path('campaign-code/theory401/geometry/section-groebner-v1.json').write_text(json.dumps({'generators':list(map(str,P)),'basis':list(map(str,G)),'dimension':int(I.dimension()),'length':int(I.vector_space_dimension())},indent=2)+'\n')
