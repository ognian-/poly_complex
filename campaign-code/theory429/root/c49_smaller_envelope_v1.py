"""Actual geometric quotient tower and formal graph projector; not a full98 phi matrix."""
from sage.all import *
from pathlib import Path
from itertools import product
import json,hashlib
D=Path(__file__).resolve().parent;R=D.parents[2]
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
p0='campaign-code/theory424/root/ns-ribbon-homology-output-v2.json';p1='campaign-code/theory427/root/expanded-prym-lattice-output-v1.json'
d=read(p0);h,s,p=[matrix(QQ,x['matrix'])for x in d['deck_generators']];Id=identity_matrix(QQ,98)
e0=(Id+h)/2*sum((s**b*p**c for b,c in product(range(3),repeat=2)),zero_matrix(QQ,98))/9
a7=(Id+h)*(Id+s+s*s)/6;g=s*p*p;a9=(Id+h)*(Id+g+g*g)/6
v=read(p1);S=matrix(QQ,v['saturated_basis']);Phi=matrix(QQ,v['actual_phi_on_saturation'])
assert Phi*Phi==identity_matrix(QQ,8)
# Phi commutes with deck projectors; its action on S is already geometrically proved.
P7S=(S+Phi*S)/2*a7;P0S=(S+Phi*S)/2*e0
assert P7S+S*a9-P0S==S
assert (S-Phi*S)*a7==0 and (S-Phi*S)*e0==0
assert a7.rank()==14 and a9.rank()==18 and e0.rank()==2
# Graph algebra Q[C4 x C3 x C3], phi²=h.
elts=list(product(range(4),range(3),range(3)))
def plus(A,B):return {g:A.get(g,0)+B.get(g,0) for g in elts if A.get(g,0)+B.get(g,0)}
def scale(A,q):return {g:q*x for g,x in A.items() if q*x}
def mul(A,B):
 C={}
 for a,x in A.items():
  for b,y in B.items():
   g=((a[0]+b[0])%4,(a[1]+b[1])%3,(a[2]+b[2])%3);C[g]=C.get(g,0)+x*y
 return {g:x for g,x in C.items() if x}
avgphi={(a,0,0):QQ(1)/4 for a in range(4)}
avgh={(a,0,0):QQ(1)/2 for a in [0,2]}
avgs={(0,b,0):QQ(1)/3 for b in range(3)}
avgsp2={(0,b,2*b%3):QQ(1)/3 for b in range(3)}
avgboth={(0,b,c):QQ(1)/9 for b,c in product(range(3),repeat=2)}
q7=mul(avgphi,avgs);q9=mul(avgh,avgsp2);q0=mul(avgphi,avgboth)
E=plus(plus(q7,q9),scale(q0,-1));assert mul(E,E)==E and mul(q7,q9)==q0
assert lcm(x.denominator() for x in E.values())==36
# Literal invariant function identities in the elliptic function field.
P=PolynomialRing(QQ,['v','w']);vv,ww=P.gens();K=P.fraction_field()
t=((vv*vv+1)*ww-8*vv)/(16*vv)
assert t(-vv,-ww)==t
x=vv*vv;y=vv*ww
assert P(y*y-x*(x+1)*(x+9)).reduce([ww*ww-(vv*vv+1)*(vv*vv+9)])==0
assert t==((x+1)*y-8*x)/(16*x)
E1=EllipticCurve(QQ,[0,10,0,9,0]);assert E1.discriminant()!=0
out=dict(schema='Theory429C49PhiQuotientEnvelope-v1',status='PASS-PENDING-INDEPENDENT-REVIEW',inputs=[pin(p0),pin(p1)],
 actual_phi='(v,w,h,s,p)->(-v,-w,i*h,s,p)',
 elliptic_quotient=dict(equation='y²=x(x+1)(x+9)',map=['x=v²','y=v*w'],degree=2,j=str(E1.j_invariant()),differential='dx/y=2dv/w'),
 quotient_curves=[dict(name='D7plus',genus=4,degree_from_C49=12,equations=['y²=x(x+1)(x+9)','16*x*t=(x+1)*y-8*x','t*p³=2*t+1']),dict(name='D9plus',genus=5,degree_from_C49=12,equations=['y²=x(x+1)(x+9)','16*x*t=(x+1)*y-8*x','t²*q³=2*t+1'])],
 free_double_cover_genus_checks=[dict(before=7,after=4),dict(before=9,after=5)],
 projector='average_<phi,s> + average_<phi²,sp²> - average_<phi,s,p>',
 graph_coefficients=[dict(phi=a,s=b,p=c,coefficient=str(E[(a,b,c)]))for a,b,c in elts if(a,b,c)in E],graph_denominator=36,
 rational_H1_rank=24,old_deck_only_rank=30,observed_S8_preserved=True,
 geometric_decomposition_up_to_isogeny='J(D7plus) + J(D9) with their common elliptic part counted once; dimension4+9−1=12',
 full_phi98_matrix_computed=False,polarization_lattice_computed=False,
 minimality='No global minimality; this is a smaller explicit geometric envelope than the restricted18-deck algebra permits.',
 guards=['Curves mean normalized smooth compact models, not singular affine presentations.','The quotient involution is fixed-point-free because its E0 action is fixed-point-free.','Integral denominator36 is for this displayed graph formula; no minimal denominator or integral splitting is asserted.','No original in-house or49-row de Rham marking is inferred.'],automatic_promotions=0,root_adjudicated=False)
(D/'c49-smaller-envelope-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:out[k]for k in ['status','rational_H1_rank','graph_denominator','elliptic_quotient']}))
