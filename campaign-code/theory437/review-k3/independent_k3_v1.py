#!/usr/bin/env python3
"""Independent algebra reconstructed from Piroddi and the actual surface.
No producer/checker module imports. Written geometry is outside this program.
"""
import hashlib,json
from pathlib import Path
from itertools import product,combinations
from math import gcd
import sympy as s
from sympy.matrices.normalforms import hermite_normal_form,smith_normal_form
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]

def lattice(C):
 d=s.ilcm(*[z.q for z in C]); return hermite_normal_form((C*d).applyfunc(s.Integer))/d

def matrix(A):return [[str(x) for x in A.row(i)] for i in range(A.rows)]

t,u,a,V=s.symbols('t u a V');P=t*(t*t-1)*(t*t-a*a)
F=V*V-P+u**6
act={t:-t,u:s.I*u,V:-s.I*V}
assert s.expand(F.subs(act,simultaneous=True)+F)==0
r=t*t;x=t*t*P/u**2;y=t**3*P*V/u**3
for f in (r,x,y):assert s.simplify(f.subs(act,simultaneous=True)-f)==0
relation=s.factor(y*y-x**3+r**4*(r-1)**2*(r-a*a)**2)
assert s.simplify(relation/F-t**6*P**2/u**6)==0
poly_disc=s.factor(s.discriminant(P,t))
assert s.factor(poly_disc/(16*a**6*(a-1)**4*(a+1)**4))==1

# Source formulas read in the original, in the invariant coordinate module.
e=[s.eye(8)[:,j] for j in range(8)]
I=lattice(s.Matrix.hstack(*e,(e[1]+e[3])/2,(e[4]+e[6]+e[7])/2,(e[0]+e[3]+e[5]+e[6]+e[7])/2))
bar=e[:4]+[2*e[4],4*e[5],4*e[6],4*e[7]]
e1,e2,e3,e4,A,R,W1,W2=bar
alpha=R/4+e1+(e2+e4)/2;chi=R/2
zeta=e1+(e2+e4+A+W1)/2;eta=e1+(e2+e4+A+W2)/2
core=bar+[alpha,chi,zeta,eta]
yclasses=[(e1+e4+zeta+eta)/2+(A+chi)/4,(A+zeta+3*eta)/4,(e1+e4+alpha+chi+zeta)/2,A/2]
G=lattice(s.Matrix.hstack(*(core+yclasses)))
assert G==I
index_core=abs(lattice(s.Matrix.hstack(*core)).det()/I.det());assert index_core==64
omitted_indices=[]
for j in range(4):
 J=lattice(s.Matrix.hstack(*(core+[v for i,v in enumerate(yclasses) if i!=j])))
 omitted_indices.append(int(abs(J.det()/I.det())))

# Reconstruct E6 and A2 discriminant coefficients from inverse Cartan matrices.
E6=-2*s.eye(6)
for i,j in [(0,1),(1,2),(2,3),(3,4),(2,5)]:E6[i,j]=E6[j,i]=1
A2=s.Matrix([[-2,1],[1,-2]]);U=s.Matrix([[0,1],[1,0]])
assert abs(E6.det())==3 and E6.inv()[0,0]==-s.Rational(4,3)
assert A2.inv()[0,0]==-s.Rational(2,3)
R=s.diag(U,E6,E6,A2,A2)
v=s.zeros(18,1)
for off,block in [(2,E6),(8,E6),(14,A2),(16,A2)]:v[off:off+block.rows,0]=block.inv()[:,0]
B=lattice(s.eye(18).row_join(v));NS=B.T*R*B
assert all(z.q==1 for z in NS) and all(z%2==0 for z in NS.diagonal())
ns_smith=[abs(int(z)) for z in smith_normal_form(NS).diagonal()]
assert abs(NS.det())==9 and ns_smith[-2:]==[3,3]
weights=[-4,-4,-2,-2]
b=lambda v,w:s.Rational(sum(c*x*y for c,x,y in zip(weights,v,w)),3)%1
q=lambda v:s.Rational(sum(c*x*x for c,x in zip(weights,v)),3)%2
h=(1,1,1,1);vp=(0,1,0,1);wp=(0,2,2,0)
assert q(h)==0 and b(vp,h)==b(wp,h)==0 and q(vp)==q(wp)==0 and b(vp,wp)==s.Rational(1,3)
H=[tuple(k for _ in range(4)) for k in range(3)]
canon=lambda v:min(tuple((x+y)%3 for x,y in zip(v,hv)) for hv in H)
Hp={v for v in product(range(3),repeat=4) if b(v,h)==0}
assert len(Hp)==27 and len({canon(v) for v in Hp})==9
assert len({canon(tuple((i*x+j*y)%3 for x,y in zip(vp,wp))) for i,j in product(range(3),repeat=2)})==9

Q=s.diag(U,3*U);S=4*Q
ambient=s.diag(U,U,U)
emb=s.Matrix([[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,3],[0,0,0,1],[0,0,0,0]])
comp=s.Matrix([[0,0],[0,0],[1,0],[0,0],[0,1],[-3,0]])
assert emb.T*ambient*emb==Q and emb.T*ambient*comp==s.zeros(4,2)
assert comp.T*ambient*comp==-3*U
primitive_gcd=gcd(*[int(emb[list(rows),:].det()) for rows in combinations(range(6),4)])
assert primitive_gcd==1
ss=[abs(int(z)) for z in smith_normal_form(S).diagonal()]
hs=[abs(int(z)) for z in smith_normal_form(S/2).diagonal()]
assert ss==[4,4,12,12] and hs==[2,2,6,6]

# Finite controls that would invalidate the intended inference.
assert (2*Q).det()!=S.det()
assert q((1,1,1,0))!=0 # an omitted fibre component is not isotropic
assert s.Matrix([[0,3],[3,0]]).det()==-9
out={'schema':'Theory437IndependentK3Algebra-v1','status':'PASS',
 'imports_producer':False,'automatic_promotions':0,
 'quotient_relation_factor':str(s.factor(relation/F)),
 'branch_discriminant':str(poly_disc),
 'source_pullback_image_equals_invariants':True,'index_without_all_ambient_gluing':int(index_core),
 'indices_omitting_individual_y_classes':omitted_indices,
 'root_discriminant_coefficients':['-4/3','-4/3','-2/3','-2/3'],
 'NS_gram':matrix(NS),'NS_smith':ns_smith,'NS_determinant':int(NS.det()),
 'finite_quadratic_hyperbolic_pair':[vp,wp],'finite_quotient_order':9,
 'T_Q_gram':matrix(Q),'T_S_gram':matrix(S),'T_S_determinant':int(S.det()),
 'T_S_smith':ss,'half_T_S_smith':hs,'primitive_embedding_minor_gcd':primitive_gcd,
 'abelian_complement_gram':matrix(comp.T*ambient*comp),
 'proof_limit':'Finite algebra only: cohomological source identification, local splitting, lattice uniqueness, and Shioda-Inose existence are written/source-reviewed arguments.'}
(HERE/'independent-algebra-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('NS_gram','T_Q_gram','T_S_gram')},indent=2))
