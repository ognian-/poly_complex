"""Exact receiver-local residual producer checks; advisory evidence only."""
import hashlib
import json
from pathlib import Path
from sage.all import QQ, PolynomialRing, matrix

ROOT=Path('/home/ogi-agent/github/poly_complex')
OUT=Path('/tmp/theory356-cubic')
receiver_path=ROOT/'theory329-scroll-receiver.json'
raw=receiver_path.read_bytes()
EXPECTED_RECEIVER_SHA256='52136f8d117b00f4398deafb2b879514986c0532301fab64cec8e523fe8aebaf'
assert hashlib.sha256(raw).hexdigest()==EXPECTED_RECEIVER_SHA256
d=json.loads(raw)
P=PolynomialRing(QQ,names=tuple('x'+str(i) for i in range(6)),order='degrevlex')
x=P.gens()
q1=x[0]*x[2]-x[1]**2
q2=x[0]*x[4]-x[1]*x[3]
q3=x[1]*x[4]-x[2]*x[3]
Ls=[sum(QQ(c)*v for c,v in zip(row,x)) for row in d['linear_coefficients']]
Q=sum(QQ(c)*x[i]*x[j] for i,j,c in d['quadratic_coefficients'])
F=P(d['integral_cubic'])
assert F==Ls[0]*q1+Ls[1]*q2+Ls[2]*q3+x[5]*Q

# Ls here have x5=0, because all constructed surfaces lie in that hyperplane.
l1,l2,l3=[p.subs({x[5]:0}) for p in Ls]
F0=F.subs({x[5]:0})
A=x[0]*l2+x[1]*l3
B=x[1]*l2+x[2]*l3
I_S=P.ideal(x[5],q1,q2,q3)
I_R=P.ideal(x[5],q1,A,B)
I_Y=P.ideal(x[5],q1,F)

# Literal certificates for inclusion in X. The relation with Ls uses x5=0.
assert F0==l1*q1+x[4]*A-x[3]*B
assert F==l1*q1+x[4]*A-x[3]*B+x[5]*(q1+2*q2-q3+Q)
assert x[0]*q3-x[1]*q2==-x[3]*q1
assert x[1]*q3-x[2]*q2==-x[4]*q1
assert x[1]*A-x[0]*B==-l3*q1
assert x[2]*A-x[1]*B==l2*q1
assert I_R.reduce(F)==0

# Equality of schemes and exact residual, including coefficient-1 components.
I_inter=I_S.intersection(I_R)
I_colon=I_Y.quotient(I_S)
assert I_inter==I_Y
assert I_colon==I_R
assert I_Y.quotient(I_R)==I_S
assert I_S.dimension()==I_R.dimension()==I_Y.dimension()==3
def degree(I): return 2*I.hilbert_polynomial().leading_coefficient()
assert degree(I_S)==degree(I_R)==3
assert degree(I_Y)==6

# An invertible P4 coordinate change identifies R with the same standard scroll.
T=matrix(QQ,[
  [1,0,0,0,0],
  [0,1,0,0,0],
  [0,0,1,0,0],
  [-1,2,-2,2,-1],
  [0,-1,-2,1,-2],
])
assert T.det()==-3
y=[x[0],x[1],x[2],-l3,l2]
assert q1==y[0]*y[2]-y[1]**2
assert A==y[0]*y[4]-y[1]*y[3]
assert B==y[1]*y[4]-y[2]*y[3]

# Explicit Q parametrization of R, with the same F1 weights as the original S.
U=PolynomialRing(QQ,names=('u','v','lam','mu'))
u,v,lam,mu=U.gens()
standard=[v*lam**2,v*lam*mu,v*mu**2,u*lam,u*mu]
values=list(T.inverse()*matrix(U,5,1,standard).column(0))+[U(0)]
for p in (q1,A,B,F):
  assert p(*values)==0

# On the original scroll, the intersection is the anticanonical divisor e+C.
s_values=[v*lam**2,v*lam*mu,v*mu**2,u*lam,u*mu,U(0)]
D=u*(lam**2-4*lam*mu+mu**2)+2*v*mu**2*(mu-2*lam)
assert A(*s_values)==v*lam*D
assert B(*s_values)==v*mu*D
W=PolynomialRing(QQ,'z'); z=W.gen()
assert (z**2-4*z+1).resultant(2-4*z)==-12


# Points show that the two prime surfaces are distinct and proper.
r_point=[3,0,0,2,1,0]
s_point=[0,0,1,0,0,0]
sign_point=[1,1,1,0,-2,0]
assert all(p(*r_point)==0 for p in I_R.gens())
assert q2(*r_point)==3
assert all(p(*s_point)==0 for p in I_S.gens())
assert B(*s_point)==2
assert all(p(*sign_point)==0 for p in I_R.gens())
assert (x[0]*l2-x[1]*l3)(*sign_point)==2
assert (F+x[0]**3)(*r_point)==27

def hp(I): return str(I.hilbert_polynomial())
gram=matrix(QQ,[[3,3],[3,7]])
coeff=matrix(QQ,1,2,[2,-1])
pairings=coeff*gram
assert pairings==matrix(QQ,1,2,[3,-1])
assert (coeff*gram*coeff.transpose())[0,0]==7
old_coordinates=matrix(QQ,[[1,0],[0,1]])
new_coordinates=matrix(QQ,[[1,0],[0,1],[2,-1]])
assert old_coordinates.rank()==new_coordinates.rank()==2
rank_delta=int(new_coordinates.rank()-old_coordinates.rank())
rank_growth_control={
  'requested_claim':'new_effective_representative_implies_rank_growth',
  'new_effective_surface':True,
  'computed_rank_before':int(old_coordinates.rank()),
  'computed_rank_after':int(new_coordinates.rank()),
  'accepted':rank_delta>0,
  'guard':'dependent_effective_representative_no_rank_growth',
}
assert not rank_growth_control['accepted']

record={
  'schema':'Theory356AdvisoryResidualScroll-v1',
  'receiver_sha256':hashlib.sha256(raw).hexdigest(),
  'repository_baseline':'9982cc20a3544dde6f7e84f5b74e48cdcbd57c6c',
  'execution_command':'sage /tmp/theory356-cubic/residual_scroll.py',
  'sage_executable':'/home/ogi-agent/.local/bin/sage',
  'sage_version':__import__('sage.env',fromlist=['SAGE_VERSION']).SAGE_VERSION,
  'singular_version':'4.4.1 (44105), as reported by current Sage backend',
  'python_version':'3.12.13, conda-forge GCC14.3.0',
  'field':'QQ, smooth geometry over C via base change',
  'authority':'exact polynomial and ideal equalities plus written scroll geometry',
  'automatic_promotions':0,
  'linear_forms':[str(l1),str(l2),str(l3)],
  'residual_ideal':[str(g) for g in I_R.gens()],
  'intersection_ideal':[str(g) for g in I_Y.gens()],
  'coordinate_change_rows':[[str(c) for c in row] for row in T.rows()],
  'coordinate_change_determinant':str(T.det()),
  'parametrization':[str(z) for z in values],
  'literal_inclusion_identity':'F = l1*q1+x4*A-x3*B+x5*(q1+2*q2-q3+Q)',
  'scheme_checks':{
    'I_S_intersection_I_R_equals_I_Y':True,
    'I_Y_colon_I_S_equals_I_R':True,
    'I_Y_colon_I_R_equals_I_S':True,
    'affine_cone_dimensions':[int(I_S.dimension()),int(I_R.dimension()),int(I_Y.dimension())],
    'degrees':[int(degree(I_S)),int(degree(I_R)),int(degree(I_Y))],
    'hilbert_polynomials':{'S':hp(I_S),'R':hp(I_R),'Y':hp(I_Y)},
    'component_multiplicities':[1,1],
    'embedded_components':'none by exact intersection of two prime scroll ideals',
  },
  'rational_points':{'R_not_S':r_point,'S_not_R':s_point},
  'class_comparison':{
    'cycle_equality':'[S]+[R]=2*h^2 in CH^2(X)',
    'coordinates_in_V':['2','-1'],
    'pairings_h2_S':['3','-1'],
    'R_square':'7',
    'span_dimension_before':2,
    'span_dimension_after':2,
    'new_effective_surface':True,
    'new_independent_class':False,
  },
  'intersection_curve':{
    'restriction_A':'v*lam*D',
    'restriction_B':'v*mu*D',
    'D':str(D),
    'directrix_e':'v=0',
    'quartic_section_C':'D=0',
    'class_on_S':'e+(e+3f)=2e+3f=-K_S',
    'degree':5,
    'arithmetic_genus':1,
    'two_e_C_intersections':'lam^2-4*lam*mu+mu^2=0, discriminant12',
    'proper_intersection':False,
    'pairing_interpretation':'S dot R=-1 is an excess intersection number, not a negative point count',
  },
  'hostile_controls':{
    'wrong_A_sign_rejected_at':sign_point,
    'wrong_A_sign_value':'2',
    'receiver_perturbation':'F+x0^3',
    'receiver_perturbation_rejected_at':r_point,
    'perturbed_F_value':'27',
    'finite_characteristic_coordinate_guard':'3 must be invertible; no char3 inference',
    'dependent_rank_growth_assertion':rank_growth_control,
  },
  'nonclaims':[
    'No third independent rational Hodge class.',
    'No rational Hodge exhaustion of this exact fibre.',
    'No generic-family rank transfer.',
    'No arbitrary-cycle bounding-chain construction.',
  ],
}
(OUT/'residual-scroll-evidence.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
