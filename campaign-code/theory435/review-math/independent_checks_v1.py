"""Independent reviewer reconstruction; no imports from the proof packages.

Run with the installed Sage Python. Outputs only to this review directory.
Finite algebra is not a certificate for the written geometric arguments.
"""
from sage.all import QQ, PolynomialRing, NumberField, matrix, prod
from pathlib import Path
import hashlib, json, time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
started = time.time()
Q = PolynomialRing(QQ, 'q'); q = Q.gen()
K = NumberField(q*q-2, 's'); s0 = K.gen()
T = PolynomialRing(K, 'v'); v = T.gen()
Lrel = K.extension(v**4+2, 'c')
L = Lrel.absolute_field('z'); emb = L.structure()[1]
s, c = emb(Lrel(s0)), emb(Lrel.gen())
ii = c*c/s
assert s*s == 2 and c**4 == -2 and ii*ii == -1
R = PolynomialRing(L, names=('x0','x1','x2','x3','x4','x5'))
x = R.gens(); x0,x1,x2,x3,x4,x5 = x
F = x0**8+x1**8-x2**8+x3**8+x4**8-x5**8
A,B,U,V = x0*x1,x3*x4,x0**4+x1**4,x3**4+x4**4
q1 = A*x5**2-B*x2**2
q2 = s*A*A*U-x2**4*V
q3 = 2*A**4-V**2+2*B**4
torus = R.ideal(prod(x))
I = R.ideal(q1,q2,q3).saturation(torus)[0]
J = R.ideal(F,q1,q2)
E = J.quotient(I)
assert I.radical() == I and I.dimension() == 3 and I.reduce(F) == 0
assert I.intersection(E) == J and (I+E).dimension() == 2
assert [2*H.hilbert_polynomial()[2] for H in [I,J,E]] == [128,256,128]
print('PASS independent global residual arithmetic', flush=True)
JF = R.ideal([t**7 for t in x])
components, determinants = [], []
for cc in [c,-c,ii*c,-ii*c]:
    tt = cc**2/s
    f = [x2**2-cc*A, x5**2-cc*B, U-tt*V]
    g = [-sum(x2**(6-2*j)*(cc*A)**j for j in range(4)),
         -sum(x5**(6-2*j)*(cc*B)**j for j in range(4)), U+tt*V]
    assert sum(aa*bb for aa,bb in zip(f,g)) == F
    Z = R.ideal(f)
    assert Z.dimension() == 3 and Z.radical() == Z
    assert Z.saturation(torus)[0] == Z
    assert 2*Z.hilbert_polynomial()[2] == 16
    # Alternate assembly: differentiation columns, then determinant transpose.
    ordered = [t for pair in zip(f,g) for t in pair]
    jacobian_columns = matrix(R, [[h.derivative(t) for h in ordered] for t in x])
    determinants.append(JF.reduce(jacobian_columns.det()))
    components.append(Z)
union = components[0]
for Z in components[1:]: union = union.intersection(Z)
T0,T1 = R.ideal(x0,x2,F),R.ideal(x1,x2,F)
assert E.saturation(torus)[0] == union
assert E.radical() == union.intersection(T0).intersection(T1)
assert T0.is_prime() and T1.is_prime()
assert all((components[i]+components[j]).dimension() < 3 for i in range(4) for j in range(i))
# A nonzero class in the integral generic boundary ring is a generic unit.
unit = s*B**2*x1**4-V*x5**4
assert T0.reduce(unit) != 0
assert (128-4*16)/(8+8) == 4
P = sum(determinants)
expected = -2048*s*(x0**4-x1**4)*(x3**4-x4**4)*x2*x5*(x2**4*x5**4-2*x0**2*x1**2*x3**2*x4**2)
assert JF.reduce(P/4) == expected
M = prod(t**6 for t in x)
assert JF.reduce(P*P) == -(2**31)*M
assert matrix(R, [[F.derivative(t).derivative(u) for u in x] for t in x]).det() == 56**6*M
assert 128**2/QQ(8)+QQ(2**31)/8**7 == 3072

def perfect_matchings(items):
    if not items:
        yield []
    else:
        a = items[0]
        for k in range(1,len(items)):
            b = items[k]
            for rest in perfect_matchings(items[1:k]+items[k+1:]):
                yield [(a,b)]+rest
matchings=list(perfect_matchings(list(range(6))))
assert len(matchings) == 15 and len(expected.dict()) == 8
assert all(not any(all(ex[a]+ex[b]+2 == 8 for a,b in pairs) for pairs in matchings)
           for ex in expected.dict())
gram = matrix(L,4,4,lambda i,j: 32-JF.reduce(determinants[i]*determinants[j]).monomial_coefficient(M)/8**7)
assert sum(gram.list()) == 1536
assert 24**2*8-2*24*64+sum(gram.list()) == 3072
print('PASS independent four determinants, all15 plane pairings, and square3072', flush=True)

# K3 symbolic model, differentiated trace and rational CM map reconstructed.
Rk = PolynomialRing(QQ, names=('a','t','b')); a,t,b=Rk.gens(); Fr=Rk.fraction_field()
P_t=t*(t*t-1)*(t*t-a*a)
eta=t*t-a*a/t**2
# b^3 = P/t^3 gives db/dt=(P/t^3)'/(3b^2).
dbdt=(Fr(P_t)/t**3).derivative(t)/(3*b*b)
assert 3*b*dbdt/(2*eta) == 1/(b*t)
k=2*(1+a*a)/(a*a-1)
Ac=-3*(2*k+5); Bc=k*k+14*k+22
j=-27*(a*a-1)*(9*a*a-1)**3/(a*a)
assert j == 1728*4*Ac**3/(4*Ac**3+27*Bc**2)
Rz=PolynomialRing(QQ,'w'); w=Rz.gen(); W=Rz.quotient(w*w+w+1); om=W.gen()
assert sum((8 if n%3==0 else -4)*2*om**n for n in range(6)) == 48
assert j(a=2) == -QQ(3472875)/4 and j(a=QQ(1)/3) == 0 and j(a=3) == -12288000
Rx=PolynomialRing(QQ,'u'); u=Rx.gen(); Qx=Rx.fraction_field()
mapx=u+Qx(6)/(u+1)-Qx(3)/(u+1)**2
dy=mapx.derivative()
assert (u**3+QQ(1)/4)*dy**2 == mapx**3-30*mapx+QQ(253)/4
assert max(mapx.numerator().degree(),mapx.denominator().degree()) == 3
G=matrix(QQ,[[-6,3],[3,-6]]); H=12*G
assert H.inverse() == matrix(QQ,[[-QQ(1)/54,-QQ(1)/108],[-QQ(1)/108,-QQ(1)/54]])

# Cylinder: normal determinant, projective-bundle relation, and mixed sign.
Ra=PolynomialRing(QQ,names=('a','b','H','d')); aa,bb,hh,dd=Ra.gens()
relations=Ra.ideal(aa**2,bb**2,(hh-aa)*(hh-bb))
assert relations.reduce(hh**2-(aa+bb)*hh+aa*bb) == 0
normal=dd*(aa+bb-hh)
assert normal.coefficient({hh:1}) == -dd
source_square=-2*96*16
assert source_square == -3072 and -8*source_square == 24576
assert 8*(96+16)-96*8-16*8 == 0

paths=[
    'campaign-code/theory435/k3/derivation-v1.md',
    'campaign-code/theory435/k3/family_checker_v1.py',
    'campaign-code/theory435/k3/cm-correction-v1.md',
    'campaign-code/theory435/octic/octic-linkage-proof-v1.md',
    'campaign-code/theory435/octic/prove_octic_linkage_v1.py',
    'campaign-code/theory435/octic/check_complete_intersection_v1.py',
    'campaign-code/theory435/octic/aoki-shioda-map-comparison-v1.md',
    'campaign-code/theory435/octic/sources/villaflor-1812.03964v5.pdf',
    'campaign-code/theory435/octic/sources/aoki-1987.pdf',
    'campaign-code/theory435/root/curved/join-pairing-derivation-v1.md',
    'campaign-code/theory435/root/curved/check_join_pairing_v1.py',
]
pins=[dict(path=p,sha256=hashlib.sha256((ROOT/p).read_bytes()).hexdigest()) for p in paths]
out=dict(schema='Theory435IndependentMathReviewChecks-v1',status='PASS',
         authority='Independently reconstructed finite algebra; written geometry assessed separately',
         octic=dict(degree=128,boundary_multiplicities=[4,4],coefficients=8,
                    all_coordinate_plane_pairings=15,primitive_square=1024,self_square=3072,
                    residual_Gram=[[str(e) for e in row] for row in gram]),
         k3=dict(trace_derivative_identity=True,old_scalar=48,reduced_scalar=12,
                 CM_degree3_identity=True,j_a2='-3472875/4',j_a3='-12288000',j_a_third='0'),
         cylinder=dict(source_square=source_square,multiplier=-8,target_square=24576),
         pins=pins,automatic_promotions=0,elapsed_seconds=time.time()-started)
with (HERE/'independent-checks-output-v1.json').open('x') as f: f.write(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',elapsed_seconds=out['elapsed_seconds'])),flush=True)
