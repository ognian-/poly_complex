"""Independent P4/toric-kernel reconstruction, advisory only."""
from sage.all import QQ, GF, PolynomialRing, matrix
from pathlib import Path
import json, hashlib
ROOT=Path('/home/ogi-agent/github/poly_complex')
OUT=Path('/tmp/theory356-geometry-skeptic')
raw=(ROOT/'theory329-scroll-receiver.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='52136f8d117b00f4398deafb2b879514986c0532301fab64cec8e523fe8aebaf'
r=json.loads(raw)
P=PolynomialRing(QQ,['a','b','c','d','e'],order='lex'); a,b,c,d,e=P.gens()
P6=PolynomialRing(QQ,['x0','x1','x2','x3','x4','x5']); x=P6.gens()
F=P6(r['integral_cubic'])
F0=P(F(a,b,c,d,e,0))
l1=a+2*c-e; l2=-b-2*c+d-2*e; l3=a-2*b+2*c-2*d+e
q=a*c-b*b; q2=a*e-b*d; q3=b*e-c*d
A=a*l2+b*l3; B=b*l2+c*l3
assert F0==l1*q+e*A-d*B
J=P.ideal(q,q2,q3); K=P.ideal(q,A,B); L=P.ideal(q,F0)
assert J.intersection(K)==L
assert L.quotient(J)==K and L.quotient(K)==J
sat=K.saturation(P.ideal(P.gens()))
assert sat[0]==K
T=matrix(QQ,[[1,0,0,0,0],[0,1,0,0,0],[0,0,1,0,0],[-1,2,-2,2,-1],[0,-1,-2,1,-2]])
assert T.det()==-3
ys=[a,b,c,-l3,l2]
assert [q,A,B]==[ys[0]*ys[2]-ys[1]**2,ys[0]*ys[4]-ys[1]*ys[3],ys[1]*ys[4]-ys[2]*ys[3]]
# Toric parametrization elimination independently certifies the standard ideal prime.
E=PolynomialRing(QQ,['u','v','s','t','y0','y1','y2','y3','y4'],order='lex')
u,v,s,t,y0,y1,y2,y3,y4=E.gens()
EI=E.ideal(y0-v*s*s,y1-v*s*t,y2-v*t*t,y3-u*s,y4-u*t)
ker=EI.elimination_ideal([u,v,s,t])
std=E.ideal(y0*y2-y1*y1,y0*y4-y1*y3,y1*y4-y2*y3)
assert ker==std
# Intersection is precisely anticanonical reduced nodal curve in characteristic 0.
U=PolynomialRing(QQ,['u','v','s','t']); u,v,s,t=U.gens()
sv=[v*s*s,v*s*t,v*t*t,u*s,u*t]
D=u*(s*s-4*s*t+t*t)+2*v*t*t*(t-2*s)
assert A(*sv)==v*s*D and B(*sv)==v*t*D
W=PolynomialRing(QQ,'z'); z=W.gen()
disc=(z*z-4*z+1).discriminant(); assert disc==12
# Hostile: 3 invertible is not sufficient for the curve claims.
V=PolynomialRing(GF(2),['u','v','s','t']); u,v,s,t=V.gens()
D2=u*(s*s-4*s*t+t*t)+2*v*t*t*(t-2*s)
assert D2==u*(s+t)**2
# Chow arithmetic checked independently in integer coordinates.
G=matrix(QQ,[[3,3],[3,7]]); rr=matrix(QQ,[[2,-1]])
assert list((rr*G).row(0))==[3,-1]
assert (rr*G*rr.transpose())[0,0]==7
out={'schema':'Theory356IndependentGeometryAdvisory-v1','automatic_promotions':0,
'receiver_sha256':hashlib.sha256(raw).hexdigest(),'field':'QQ then C',
'independent_backend':'Sage lex P4 ideal arithmetic and lex toric elimination',
'checks':{'literal_F0_identity':True,'intersection':True,'both_colons':True,
'explicit_saturation':True,'toric_parameter_kernel_equals_scroll_ideal':True,
'coordinate_det':str(T.det()),'ideal_dimensions':[int(I.dimension()) for I in [J,K,L]],
'hilbert_polynomials':[str(I.hilbert_polynomial()) for I in [J,K,L]],
'curve_restrictions':True,'curve_discriminant':int(disc)},
'char2_hostile':{'D_mod2':str(D2),'reduced_C_claim':False,'3_invertible_does_not_suffice':True},
'cycle_coordinates':[2,-1],'pairings':[3,-1],'self_intersection':7,
'authority':'Independent exact algebra plus separate written proof; no automatic promotion.'}
(OUT/'independent-exact-receipt.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
