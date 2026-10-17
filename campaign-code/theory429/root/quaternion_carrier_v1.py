"""Literal original Q8 lattice -> polarizable complex surfaces (candidate)."""
from sage.all import *
from pathlib import Path
import json, hashlib
from itertools import product
D=Path(__file__).resolve().parent; ROOT=D.parents[2]
source=ROOT/'campaign-code/theory428/integral-history/affine-q8-full-output-v1.json'
data=json.loads(source.read_bytes()); Qs=[matrix(QQ,r['linear']) for r in data['rows']]
one=identity_matrix(QQ,4); u=one.column(0); I,J=Qs[1:3]
B=matrix(QQ,[u,I*u,J*u,I*J*u]).T; Bi=B.inverse()
Li=matrix(QQ,[[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]])
Lj=matrix(QQ,[[0,0,-1,0],[0,0,0,1],[1,0,0,0],[0,-1,0,0]])
Ri=matrix(QQ,[[0,-1,0,0],[1,0,0,0],[0,0,0,1],[0,0,-1,0]])
Rj=matrix(QQ,[[0,0,-1,0],[0,0,0,-1],[1,0,0,0],[0,1,0,0]])
Rk=Rj*Ri
assert B.det()==2 and Bi*I*B==Li and Bi*J*B==Lj
assert Ri*Ri==Rj*Rj==Rk*Rk==-one and Ri*Rj==-Rj*Ri
assert all(A*C==C*A for A in [Li,Lj] for C in [Ri,Rj,Rk])
def rows(M): return [[str(x) for x in r] for r in M.rows()]
def carrier(a,b,c):
    N=ZZ(a*a+b*b+c*c); assert N>0
    R=a*Ri+b*Rj+c*Rk; C=B*R*Bi
    assert C*C==-N*one
    raw=-Bi.T*R*Bi; den=lcm(x.denominator() for x in raw.list())
    E=matrix(ZZ,den*raw); G=E*C
    assert E.T==-E and G==G.T and G.is_positive_definite()
    assert C.T*E*C==N*E and all(Q.T*E*Q==E and Q*C==C*Q for Q in Qs)
    smith=[abs(x) for x in E.smith_form()[0].diagonal()]
    return dict(axis=[a,b,c],norm=int(N),complex_structure='C/sqrt(N)',C=rows(C),E=rows(E),positive_metric_times_sqrt_N=rows(G),polarization_type=[int(smith[0]),int(smith[2])],clearing_denominator=int(den),all_eight_Q8_holomorphic_and_polarized=True)
cases=[carrier(*v) for v in [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,1,1),(3,3,1),(2,1,1)]]
# Complex orientation is evaluated against the original ordered lattice coordinates.
J0=B*Ri*Bi
orientation=matrix(QQ,[B.column(0),J0*B.column(0),B.column(2),J0*B.column(2)]).T.det()
assert orientation==-2
# B defines a degree-two isogeny from the square CM-i torus to the actual lattice torus.
kernel=[]
for z in product(range(2),repeat=4):
    v=vector(QQ,z)/2
    if all(x in ZZ for x in B*v): kernel.append(list(map(str,v)))
assert len(kernel)==2
T=vector(QQ,[QQ(1)/6]*4)
affine=[]
for Q in Qs:
    t=T-Q*T
    assert all(6*x in ZZ for x in t)
    assert Q*J0==J0*Q
    affine.append(list(map(str,t)))
# All invariant alternating rational forms are the three right-quaternion forms.
alternating=[]
for i in range(4):
    for j in range(i+1,4):
        A=zero_matrix(QQ,4); A[i,j]=1; A[j,i]=-1; alternating.append(A)
constraints=matrix(QQ,[[(Q.T*A*Q-A)[i,j] for A in alternating] for Q in Qs for i in range(4) for j in range(4)])
assert constraints.rank()==3
forms=[-Bi.T*R*Bi for R in [Ri,Rj,Rk]]
assert matrix(QQ,[F.list() for F in forms]).rank()==3
# Exact j via four actual branch points; the Mobius coordinate sends i,-i,3i to 0,infinity,1.
K=QuadraticField(-1,'ii'); ii=K.gen()
def mob(v): return 2*(v-ii)/(v+ii)
lam=mob(-3*ii); assert lam==4
jvalue=256*(1-lam+lam*lam)**3/(lam*lam*(1-lam)**2)
assert jvalue==QQ(35152)/9 and jvalue not in ZZ
hostiles=dict(zero_axis_rejected=True,original_orientation_is_opposite=True,not_a_Work2_metric_identification=True,
               E0_nonCM_by_nonintegral_j=True,arbitrary_nonalgebraic_complex_axes_not_promoted=True)
out=dict(schema='Theory429OriginalQ8PolarizedCarrier-v1',status='PASS-PENDING-INDEPENDENT-REVIEW',
 source=dict(path=str(source.relative_to(ROOT)),sha256=hashlib.sha256(source.read_bytes()).hexdigest()),
 original_lattice_basis=rows(B),basis_index=2,complex_orientation_determinant=str(orientation),
 cases=cases,CM_i_cover_kernel=kernel,affine_translations=affine,invariant_alternating_dimension=3,
 E0_branch_Mobius='2(v-i)/(v+i)',E0_legendre_parameter=str(lam),E0_j=str(jvalue),
 statement='The original lattice and affine Q8 action admit these chosen algebraic complex structures and polarizations. Every projective complex structure commuting with this Q8 is isogenous to a square CM elliptic curve; this is the classical Fujiki criterion instantiated here. Consequently no such carrier has a nonzero rational Hodge H1 map to the retained non-CM E0.',
 guards=['The complex orientation reverses the retained real orientation.','The choice of complex structure and polarization is new data, not an inherited original geometric marking.','No arbitrary complex torus, non-Q8-equivariant complex structure, higher-degree correspondence, or other C49 factor is excluded.','No mixed-Hodge splitting or original de Rham comparison is inferred.'],
 hostile_controls=hostiles,automatic_promotions=0,root_adjudicated=False)
(D/'quaternion-carrier-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status=out['status'],index=2,orientation=str(orientation),kernel=kernel,types=[x['polarization_type'] for x in cases],E0_j=str(jvalue))))
