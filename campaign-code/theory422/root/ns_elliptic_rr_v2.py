"""Exact candidate NS elliptic presentation and finite pole-space construction.

Computations support the accompanying compact-curve argument; they are not a
proof of original Betti marking or an automatic atlas admission.
"""
from sage.all import QQ, PolynomialRing, FunctionField, matrix, ceil
from pathlib import Path
from hashlib import sha256
import json

R = PolynomialRing(QQ, 'v')
v = R.gen()
Q = v**4 + 6*v**2 - 3
P = (v**2+1)*(v**2+9)
assert Q**2 + 64*v**2 == (v**2+1)**3*(v**2+9)
assert P.gcd(P.derivative()) == 1
assert Q.gcd(Q.derivative()) == 1
assert Q.gcd(v*P) == 1
F = FunctionField(QQ, 'v')
vf = F.gen()
S = PolynomialRing(F, 'W')
E = F.extension(S.gen()**2 - F(P), 'w')
w = E.gen()
ve = E(vf)
qe = E(F(Q))
t = ((ve**2+1)*w - 8*ve)/(16*ve)
q = (t+1)/ve
rr = -qe/(16*ve*t)
yy = ve/(t*rr)
bb = 1/(t*(t+1))
assert t*(t+1) == qe**2/(256*ve**2)
assert rr**2 == 1+1/t
assert yy**4 + 6*bb*yy**2 + 16*bb*yy - 3*bb**2 == 0
assert rr/yy == q
assert rr*yy*t == ve

# B is the reduced four-point divisor Q=0,t=0. Hensel-lift its
# w=+8v/(v^2+1) branch modulo Q^m, so higher vanishing is checked exactly.
def branch_lift(m):
    assert m >= 1
    mod = Q**m
    u = (8*v*(v**2+1).inverse_mod(Q)) % Q
    for _ in range(m+1):
        u = (u - (u*u-P)*(2*u).inverse_mod(mod)) % mod
    assert (u*u-P) % mod == 0
    assert ((v**2+1)*u-8*v) % Q == 0
    return u

# Base elliptic divisor data. Multiplicity is the number of geometric points.
# d=ord(q)/2; nt=ord(t); nu=ord(2t+1). e is the C3^2 ramification index.
places = [
    dict(name='A: Q=0,t=-1', multiplicity=4, d=1, nt=0, nu=0, e=1),
    dict(name='B: Q=0,t=0', multiplicity=4, d=0, nt=2, nu=0, e=3),
    dict(name='P: v=0,w=+/-3', multiplicity=2, d=-1, nt=-1, nu=-1, e=3),
    dict(name='I: both infinity points', multiplicity=2, d=-1, nt=-3, nu=-3, e=1),
    dict(name='J1: v=+/-i,w=0', multiplicity=2, d=0, nt=0, nu=3, e=1),
    dict(name='J3: v=+/-3i,w=0', multiplicity=2, d=0, nt=0, nu=1, e=3),
]

def lower_order(row, eps, j, k):
    e = row['e']
    # ord(p)=e*(nu-nt)/3; ord(s)=-e*nt/3. Pullback dv/w has order e-1.
    return int(ceil(QQ(((j+k)*row['nt']-k*row['nu'], 3)) - QQ((e-1,e)))) - eps*row['d']

def construct_space(eps, j, k):
    lower = {p['name']: lower_order(p,eps,j,k) for p in places}
    b_order = lower[places[1]['name']]
    p_order = lower[places[2]['name']]
    infinity_allowance = -lower[places[3]['name']]
    denominator = Q**eps * v**max(0,-p_order)
    if k:
        denominator *= (v**2+1)**((k+1)//2) * (v**2+9)
    max_a = denominator.degree() + infinity_allowance
    max_b = max_a - 2
    monomials = [(v**n,R.zero()) for n in range(max_a+1)]
    monomials += [(R.zero(),v**n) for n in range(max_b+1)]
    m = b_order + eps
    lift = branch_lift(m) if m else None
    constraints = []
    for a,b in monomials:
        c = []
        if m:
            z = (a+b*lift) % Q**m
            c += [z[n] for n in range(4*m)]
        if p_order > 0:
            c += [a[n] for n in range(p_order)]
            c += [b[n] for n in range(p_order)]
        # At a simple branch point of E/P1, a has even local orders and bw odd.
        # Denominator has order2. For allowed simple poles a must vanish there.
        if k == 1:
            z = a % (v**2+1)
            c += [z[0],z[1]]
        if k:
            z = a % (v**2+9)
            c += [z[0],z[1]]
        constraints.append(c)
    nvars = len(monomials)
    if constraints and constraints[0]:
        M = matrix(QQ, constraints).transpose()
    else:
        M = matrix(QQ, 0, nvars)
    basis = []
    for coeffs in M.right_kernel().basis():
        a = sum((c*ab[0] for c,ab in zip(coeffs,monomials)),R.zero())
        b = sum((c*ab[1] for c,ab in zip(coeffs,monomials)),R.zero())
        if m:
            assert (a+b*lift) % Q**m == 0
        if p_order > 0:
            assert a % v**p_order == b % v**p_order == 0
        if k == 1:
            assert a % (v**2+1) == 0
        if k:
            assert a % (v**2+9) == 0
        assert (not a or a.degree() <= max_a) and (not b or b.degree() <= max_b)
        basis.append(dict(a=str(a),b=str(b),denominator=str(denominator)))
    degree = -sum(p['multiplicity']*lower[p['name']] for p in places)
    expected = degree if degree > 0 else (1 if eps==j==k==0 else 0)
    assert len(basis) == expected, (eps,j,k,degree,len(basis))
    return dict(epsilon=eps,s_exponent=j,p_exponent=k,
                differential='h^epsilon*s^j*p^k*(a(v)+b(v)*w)/denominator * dv/w',
                divisor_lower_orders=lower,pole_divisor_degree=degree,
                coefficient_variables=nvars,constraint_rank=int(M.rank()),
                dimension=len(basis),basis=basis,
                authority='Exact polynomial nullspace satisfying the named compact pole bounds; geometric completeness uses genus-one Riemann-Roch and the field comparison proof.')

blocks = [construct_space(e,j,k) for e in range(2) for j in range(3) for k in range(3)]
assert sum(b['dimension'] for b in blocks if b['epsilon']==0) == 25
assert sum(b['dimension'] for b in blocks if b['epsilon']==1) == 24
assert sum(b['dimension'] for b in blocks if b['epsilon']==1 and b['p_exponent']==0) == 6
hostiles = [
    dict(case='Use f=1 in h*s^2*f*dv/w',place='B',order=-2,rejected=True),
    dict(case='Use f=v in h*s*f*dv/w',place='I',order=-1,rejected=True),
    dict(case='Treat degree-zero odd block as constants',place='P',order=-1,rejected=True),
]
assert lower_order(places[1],1,2,0)==1
assert lower_order(places[3],1,1,0)==0
assert lower_order(places[2],1,0,0)==1
out=dict(schema='Theory422NSEllipticRiemannRochComputation-v1',automatic_promotions=0,
         root_adjudicated=False,elliptic_equation='w^2=(v^2+1)*(v^2+9)',
         Q=str(Q),t='((v^2+1)*w-8*v)/(16*v)',
         original_field_reconstruction=dict(s_cubed='1/t',p_cubed='(2*t+1)/t',
           r='-Q/(16*v*t)',y='v/(t*r)',h_squared='(t+1)/v',
           t_j='(2*y*u_j-4*b)/(y^2+2*u_j+3*b)',
           obligation='Verify original t_j relations and field equality separately; this record alone does not prove that identification.'),
         exact_identities_passed=6,places=places,blocks=blocks,
         qualifies_v1='The degree-zero odd hostile order at P is -1, including ramification contribution2; v1 printed -3. Rejection and every constructed basis are unchanged.',
         totals=dict(even=25,odd=24,odd_kappa_invariant=6,total=49),
         hostile_controls=hostiles,remaining=['Independent compact divisor and field reconstruction review','Actual98 geometric-cycle periods and original markings','Full source/group descent, integral/Prym gluing and polarizations'])
path=Path('campaign-code/theory422/root/ns-elliptic-rr-output-v2.json')
raw=(json.dumps(out,indent=2,sort_keys=True)+'\n').encode()
if path.exists():
    assert path.read_bytes()==raw
else:
    path.write_bytes(raw)
print(json.dumps(dict(path=str(path),bytes=len(raw),sha256=sha256(raw).hexdigest(),
                     totals=out['totals'],block_dimensions=[b['dimension'] for b in blocks])))
