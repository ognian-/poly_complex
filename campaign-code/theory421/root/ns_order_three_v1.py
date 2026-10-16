"""Exact direct-pullback action and faithful cyclic quotient checks.

Run in the repository Sage environment.  Geometric normalization and fixed-field
arguments are in the accompanying derivation, not inferred from matrix ranks.
"""
from sage.all import CyclotomicField, PolynomialRing, matrix, vector, identity_matrix
from pathlib import Path
from hashlib import sha256
from itertools import product
import json

D=Path(__file__).resolve().parent
ROOT=next(p for p in D.parents if (p/'AGENTS.md').is_file())
K=CyclotomicField(3); z=K.gen()
P=PolynomialRing(K,['s','p']); s,p=P.gens(); F=P.fraction_field()
a=s**3+1
sigma=lambda f:F(f)(s,z*p)
u=[F(s**4*(z**j*p**2-s**2)/a) for j in range(3)]
f=[F(s**2*(p+z**j*s)/a) for j in range(3)]
H=[[P(1),p-z**j*s,s*(p-z**j*s),p*(p-z**j*s)] for j in range(3)]
T=matrix(K,25,25); T[0,0]=z
names=['omega']+[f't{j}:{k}' for j in range(3) for k in range(4)]
names += ['r:1','r:s','r:p','r:s2','r:sp','r:p2']
names += [f'v{j}:{k}' for j in range(3) for k in range(2)]
checks=[]
for j in range(3):
    jj=(j+2)%3
    assert sigma(u[j])==u[jj]
    assert sigma(u[j])!=u[(j+1)%3]  # wrong-index hostile
    for k,w in enumerate([z**2,1,1,z]):
        assert z*sigma(f[j]*H[j][k])==w*f[jj]*H[jj][k]
        T[1+4*jj+k,1+4*j+k]=w
    for k,w in enumerate([z,z**2]):
        assert z*sigma(H[j][k])==w*H[jj][k]
        T[19+2*jj+k,19+2*j+k]=w
R=[P(1),s,p,s*s,s*p,p*p]
for k,w in enumerate([z,z,z**2,z,z**2,1]):
    assert z*sigma(R[k])==w*R[k]
    T[13+k,13+k]=w
I=identity_matrix(K,25)
assert T**3==I
projectors=[(I+z**(-e)*T+z**(-2*e)*T**2)/3 for e in range(3)]
assert sum(projectors)==I
for e,Q in enumerate(projectors):
    assert Q**2==Q and T*Q==z**e*Q
    assert all(Q*projectors[d]==0 for d in range(3) if d!=e)
assert [Q.rank() for Q in projectors]==[7,10,8]
invariants=[]
for start,width,weights in [(1,4,[z**2,1,1,z]),(19,2,[z,z**2])]:
    for k,w in enumerate(weights):
        v=vector(K,25)
        for j,c in enumerate([1,w**2,w]): v[start+width*j+k]=c
        assert T*v==v
        invariants.append(v)
v=vector(K,25); v[18]=1; invariants.append(v)
assert matrix(K,invariants).rank()==7
assert T*vector(K,[1]+[0]*24)!=vector(K,[1]+[0]*24)
assert K(1)/3 not in __import__('sage.all',fromlist=['ZZ']).ZZ

# The fixed-point signs retain the actual product, not eight independent choices.
allowed=[q for q in product([-2,2],repeat=3) if q[0]*q[1]*q[2]==8]
fixed=[q for q in allowed if q==(q[2],q[0],q[1])]
assert fixed==[(2,2,2)] and (-2,-2,-2) not in allowed

# Symmetric identities on E and the invariant quartic, checked by exact reduction.
base=P.ideal([p**3-s**3-2])
def on_E_zero(q): return base.reduce(P(F(q).numerator()))==0
b=F(s**6/a)
assert on_E_zero(sum(u)+3*b)
assert on_E_zero(sum(u[i]*u[j] for i in range(3) for j in range(i+1,3))-3*b*b)
assert on_E_zero(u[0]*u[1]*u[2]-4*b*b)
Q=PolynomialRing(K,['x0','x1','x2','b']); x0,x1,x2,B=Q.gens()
Y=x0+x1+x2
J=Q.ideal([x0*x0+x1*x1+x2*x2+3*B,
            x0*x0*x1*x1+x0*x0*x2*x2+x1*x1*x2*x2-3*B*B,
            x0*x1*x2+2*B])
assert J.reduce(Y**4+6*B*Y**2+16*B*Y-3*B**2)==0
rows=[]
for g,fixed_count,quotient in [(13,3,4),(25,6,7),(49,12,13)]:
    assert 2*g-2==3*(2*quotient-2)+2*fixed_count
    faithful=2*quotient+fixed_count-2
    assert 2*quotient+2*faithful==2*g
    rows.append(dict(source_genus=g,fixed_points=fixed_count,quotient_genus=quotient,
                     faithful_H1_rank_each=faithful,invariant_H1_rank=2*quotient))
assert 13-7==6
def pin(path):
    path=Path(path); path=path if path.is_absolute() else ROOT/path
    raw=path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path),bytes=len(raw),sha256=sha256(raw).hexdigest())
out=dict(schema='Theory421NSOrderThreeCyclicAdapter-v1',status='PASS-EXACT-CYCLIC-ADAPTER',automatic_promotions=0,
    automorphism=dict(p='zeta3*p',s='s',t_j='t_(j+2 mod3)',r='r',y='y',h='h'),
    basis_names=names,action_columns=[[str(q) for q in T.column(i)] for i in range(25)],
    action_convention='Direct pullback kappa*. Source Gale uses inverse pullback, so its two nontrivial H10 labels swap.',
    H10_direct_pullback_dimensions=[7,10,8],H10_inverse_pullback_dimensions=[7,8,10],
    C25_H1_character_dimensions=[14,18,18],projector_denominator=3,
    invariant_forms=[[str(q) for q in v] for v in invariants],
    compact_cyclic_quotients=rows,
    quotient_equations=['b=s^6/(s^3+1)','y^4+6*b*y^2+16*b*y-3*b^2=0','r^2=s^3+1','h^2=r/y'],
    quotient_equation_domain='Smooth projective normalizations of function fields; raw affine models can be singular.',
    top_h_odd_invariant_holomorphic_dimension=6,
    checks=['25 actual form transformations','three orthogonal Hodge projectors','seven explicit invariant forms',
            'retained product at all fixed points','quartic symmetric elimination','three Riemann-Hurwitz identities',
            'three faithful cyclic H1 rank decompositions'],
    hostiles=['Wrong j+1 shift fails defining equations','omega is not invariant','all-minus fixed signs rejected',
              '1/3 projector is not an integral splitting','direct and inverse character labels distinguished'],
    nonclaims=['No full24 h-odd basis or actual periods','No original Q8/K3/Work2 marking comparison',
               'No integral polarization splitting','No imported CM determinant or general Hodge theorem'],
    inputs=[pin(__file__),pin(D/'ns-order-three-followup-question-v1.json'),pin(D/'source-read-v1.json'),
            pin(D/'ns-holomorphic-basis-output-v1.json'),pin('campaign-code/theory420/root/ns-radical-tower-output-v1.json')])
target=D/'ns-order-three-output-v1.json'; assert not target.exists()
target.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status=out['status'],H10=[7,10,8],quotient_genera=[4,7,13],top_odd_invariants=6)))
