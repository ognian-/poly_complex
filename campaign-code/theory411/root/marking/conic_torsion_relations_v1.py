from sage.all import *
from pathlib import Path
import json,time,hashlib
D=Path(__file__).parent;t0=time.time();a=json.load(open('campaign-code/theory410/root/marking/conic-elliptic-maps-output-v1.json'))
Q0=PolynomialRing(QQ,'x');Kb=NumberField(Q0(a['field_polynomial']),'k');k=Kb.gen();S=PolynomialRing(Kb,'rr');rr=S.gen();K=S.quotient(rr**3-3,'r');r=K.gen();R=PolynomialRing(K,'x');x=R.gen();env=dict(k=K(k),r=r,x=x);P=x*(x*x-1)*(x*x-4)
# Standard odd-degree Mumford composition, exact polynomial quotients checked.
def div(f,g):
 q,r=f.quo_rem(g);assert r==0;return q
zero=(R(1),R(0))
def add(A,B):
 u,v=A;U,V=B;d,s,t=u.xgcd(U);d2,a,b=d.xgcd(v+V)
 w=div(u*U,d2*d2).monic();z=div(a*s*u*V+a*t*U*v+b*(v*V+P),d2)%w
 assert (z*z-P)%w==0
 while w.degree()>2:
  W=div(P-z*z,w).monic();z=(-z)%W;w=W
 assert (z*z-P)%w==0 and w.degree()<=2
 return w,z
pts=[];ids=[]
for row in a['maps']:
 if row['catalog_index']not in [24,27,48,51]:continue
 q=R(sage_eval(row['Q2'],locals=env)).monic();b=R(sage_eval(row['B3'],locals=env))%q;T=(q,b);assert T!=zero and add(add(T,T),T)==zero
 pts.append(T);ids.append(row['catalog_index']);print('order3',ids[-1],time.time()-t0,flush=True)
assert pts[1]not in [zero,pts[0],add(pts[0],pts[0])]
cyc=[[zero,T,add(T,T)]for T in pts[:2]];closure={}
for i in range(3):
 for j in range(3):
  A=add(cyc[0][i],cyc[1][j]);assert A not in closure;closure[A]=(i,j)
coords=[closure[T]for T in pts];assert len(closure)==9
# Check every actual changed generator addition under the independent coordinates.
for T,c in closure.items():
 for U,d in closure.items():assert closure[add(T,U)]==((c[0]+d[0])%3,(c[1]+d[1])%3)
# Compare to Sage's actual independent implementation on this receiver.
C=HyperellipticCurve(P);J=C.jacobian()(K);native=[]
for T in pts:
 p=J(list(T));assert 3*p==J(0);native.append(True)
for T in pts:
 for U in pts:assert J(list(add(T,U)))==J(list(T))+J(list(U))
source=Path('/home/ogi-agent/.local/sage-10.9/lib/python3.12/site-packages/sage/schemes/hyperelliptic_curves/jacobian_homset_generic.py');raw=source.read_bytes()
out=dict(schema='Theory411ConicTorsionRelations-v1',status='PASS',automatic_promotions=0,genus2_curve='y^2=x(x^2-1)(x^2-4)',ordered_catalog_indices=ids,coordinates_in_basis_24_27=[list(map(int,c))for c in coords],generated_group_order=9,generated_group='(Z/3)^2, maximal isotropic for inherited zero Weil pairing',all81addition_checks=True,independent_sage16addition_and4order_checks=True,source_implementation=dict(path=str(source),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()),limits=['Finite3torsion marking is not an integral Betti matrix or the full K3/abelian marking.','Four independent elliptic differential pullbacks map to a two-dimensional torsion space; this finite label forgets information.','Global braid/monodromy action and corresponding(3,3)-isogeny equations remain.'],elapsed_seconds=time.time()-t0)
(D/'conic-torsion-relations-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',coords,time.time()-t0,flush=True)
