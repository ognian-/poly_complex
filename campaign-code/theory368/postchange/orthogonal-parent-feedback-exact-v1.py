"""Independent finite polynomial controls; imports only SymPy and standard library."""
import hashlib
import itertools
import json
from pathlib import Path
import sympy as S

OWN = Path(__file__).resolve().parent
ROOT = OWN.parents[2]
GOAL = OWN / 'orthogonal-parent-feedback-expected-v1.json'
OUT = OWN / 'orthogonal-parent-feedback-exact-receipt-v1.json'


def zero(expr):
    return S.expand(expr) == 0


def hmul(g, h):
    x, y, c = g
    X, Y, C = h
    return (x+X, y+Y, c+C+x*Y)


def phi(g):
    x, y, c = g
    return (x, x+y, c+x*(x+1)/2)


def invphi(g):
    x, y, c = g
    return (x, y-x, c-x*(x+1)/2)


x,y,c,X,Y,C = S.symbols('x y c X Y C')
g,h = (x,y,c),(X,Y,C)
assert all(zero(a-b) for a,b in zip(phi(hmul(g,h)),hmul(phi(g),phi(h))))
assert all(zero(a-b) for a,b in zip(invphi(phi(g)),g))
assert all(zero(a-b) for a,b in zip(phi(invphi(g)),g))
J=S.Matrix(phi(g)).jacobian(g)
assert J.det()==1
alpha=S.Matrix([[0,-x,1]])
pulled=S.Matrix([[0,-phi(g)[0],1]])*J
assert pulled-alpha==S.Matrix([[S.Rational(1,2),0,0]])
ell,a=S.symbols('ell a',positive=True)
frame=S.Matrix([[1,0,0],[0,1,0],[0,-x,1]])
target_frame=S.Matrix([[1,0,0],[0,1,0],[0,-phi(g)[0],1]])
metric=target_frame.T*S.diag(a*ell**2,a/ell**2,4/a)*target_frame
pulled_metric=S.simplify(J.T*metric*J)
assert S.simplify(pulled_metric.det())==4*a
#The fixed-time Ricci metric has determinant4a; a=1 gives determinant4.
assert pulled_metric.subs(a,1).det().simplify()==4

v1,v2,a1,a2,b1,b2=S.symbols('v1 v2 a1 a2 b1 b2')
variables=(v1,v2,a1,a2,b1,b2)
weights=(1,1,2,2,3,3)
exps=[e for e in itertools.product(range(6),repeat=6) if sum(p*w for p,w in zip(e,weights))==5]
monomials=[S.prod(z**p for z,p in zip(variables,e)) for e in exps]
assert len(monomials)==30


def dbeta(f):
    return v1*S.diff(f,a1)+v2*S.diff(f,a2)+3*a1*S.diff(f,b1)+3*a2*S.diff(f,b2)


def dgamma(f):
    return v1*S.diff(f,b1)+v2*S.diff(f,b2)


def matrix_for(fs):
    images=[[S.Poly(S.expand(d(f)),variables) for f in fs] for d in (dbeta,dgamma)]
    rows=[]
    for arm in images:
        terms=sorted(set(t for p in arm for t,_ in p.terms()))
        rows.extend([[p.coeff_monomial(t) for p in arm] for t in terms])
    return S.Matrix(rows)


M=matrix_for(monomials)
lower=[f for f,e in zip(monomials,exps) if e[4]+e[5]==0]
ML=matrix_for(lower)
assert len(monomials)-M.rank()==11
assert len(lower)-ML.rank()==9
W=v1*a2-v2*a1
F=S.Matrix([v1*(v1*b2-v2*b1)-3*a1*W,v2*(v1*b2-v2*b1)-3*a2*W])
assert all(zero(dbeta(f)) and zero(dgamma(f)) for f in F)
sigma=S.Matrix([v1*(v1*b2-v2*b1),v2*(v1*b2-v2*b1)])
j11,j12,j21,j22=S.symbols('j11 j12 j21 j22')
J2=S.Matrix([[j11,j12],[j21,j22]])
JV,JB=J2*S.Matrix([v1,v2]),J2*S.Matrix([b1,b2])
assert all(zero(t) for t in JV*S.det(S.Matrix.hstack(JV,JB))-J2.det()*J2*sigma)
nonlinear={a2:a2+2*v1**2,b2:b2+6*v1*a1}
diff=S.Matrix([S.expand(f.subs(nonlinear,simultaneous=True)-f) for f in F])
assert diff[0]==0 and zero(diff[1]+12*v1**2*W+12*v1**5)
assert diff[1].subs({v1:1,v2:0,a1:0,a2:0})==-12

#Independent explicit structure constants for free rank2 nilpotency-class3.
z=S.zeros(5,1)
e=[S.eye(5)[:,i] for i in range(5)]
table={(0,1):e[2],(0,2):e[3],(1,2):e[4]}


def bracket(A,B):
    result=S.zeros(5,1)
    for (i,j),v in table.items():
        result+=(A[i]*B[j]-A[j]*B[i])*v
    return result


assert all(bracket(A,bracket(B,D))+bracket(B,bracket(D,A))+bracket(D,bracket(A,B))==z
           for A,B,D in itertools.product(e,repeat=3))
p,q,r,s,t,u=S.symbols('p q r s t u')
liftx=e[0]+p*e[3]+q*e[4]
lifty=e[1]+r*e[3]+s*e[4]
liftz=e[2]+t*e[3]+u*e[4]
assert bracket(liftx,liftz)==e[3] and bracket(lifty,liftz)==e[4]

def pin(path):
    b=path.read_bytes();return {'path':str(path.relative_to(ROOT)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}

receipt=dict(schema='Theory368LaterOrthogonalExactProbeReceipt-v1',status='PASS',
 automatic_promotions=0,Source_instances=0,native_constructor_calls=0,root_adjudication=False,
 goals=pin(GOAL),code=pin(Path(__file__).resolve()),sympy_version=S.__version__,
 actual_checks={'Heisenberg_polynomial_group_map':True,'inverse_both_directions':True,
 'Jacobian':1,'connection_pullback_difference':'dx/2','fixed_Ricci_metric_determinant':'4a',
 'weight5_monomials':30,'all_invariant_kernel_dimension':11,'lower_b_kernel_dimension':9,
 'top_quotient_dimension':2,'two_explicit_weight5_generators':True,
 'generic_GL2_symbol_transition':True,'unit_Jacobian_nonlinear_lower_jet_difference':'-12v1^2W-12v1^5',
 'class3_Lie_Jacobi_basis_triples':125,'all_section_lifts_centrality_obstruction':'u and v coefficients remain1'},
 analytic_Gamma_or_heat_claim_computationally_proved=False,
 no_all_weights_or_dimensions_generator_completeness_claim=True,
 current_atlas_publication=False,whole_source_theorems_imported=False)
with OUT.open('x') as f:
    json.dump(receipt,f,sort_keys=True,indent=2);f.write('\n')
print(json.dumps({'status':'PASS','receipt':pin(OUT)}))
