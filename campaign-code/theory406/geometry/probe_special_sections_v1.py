from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();R=PolynomialRing(QQ,names=('a','b','c','d','e','f','g'),order='degrevlex');a,b,c,d,e,f,g=R.gens();k=QQ(1)/9
ps=[d*d-a**3,2*d*e-3*a*a*b-1,e*e+2*d*f-3*a*a*c-3*a*b*b,2*d*g+2*e*f-b**3-6*a*b*c+(1+k),f*f+2*e*g-3*a*c*c-3*b*b*c,2*f*g-3*b*c*c-k,g*g-c**3]
I=R.ideal(ps);G=I.groebner_basis();print('G',len(G),'dim',I.dimension(),'length',I.vector_space_dimension(),flush=True)
J=I+R.ideal(b*b-4*a*c);JG=J.groebner_basis();deg=0 if R(1)in J else J.vector_space_dimension();print('degenerateconics',deg,flush=True)
Jac=matrix(R,7,7,lambda i,j:ps[i].derivative(R.gen(j))).det();bad=I+R.ideal(Jac);isreduced=R(1)in bad;print('etale',isreduced,flush=True)
out={'schema':'Theory406SpecialSectionCoefficientCover-v1','parameter':'a_family=1/3','coefficient_ideal':list(map(str,ps)),'groebner_basis':list(map(str,G)),'dimension':int(I.dimension()),'length':int(I.vector_space_dimension()),'finite_etale':isreduced,'degenerate_conic_length':int(deg),'degenerate_ideal_basis':list(map(str,JG)),'universal_projective_conic_ideal':['u²+a t²+b tz+c z²','V−d t³−e t²z−f tz²−g z³'],'surface_equation':'V²=t z(t²−z²)(t²−z²/9)−u6','guards':['Coefficient cover is new special cover, not a=2 substitution.','Individual ordered eight root labels and monodromy lifting still require a comparison path.','All84 expanded marked product ideals are not inferred from this240-section cover.'],'automatic_promotions':0,'seconds':time.time()-start}
(D/'special-section-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
