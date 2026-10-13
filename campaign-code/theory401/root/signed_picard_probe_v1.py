"""Six actual hyperelliptic factors realize the signed adjoint orbit.

Use inverse pullback for a left action on Picard classes. Ordinary pullback
is contravariant. All cycles here are finite-field torsion classes.
"""
from pathlib import Path
import json, gzip, hashlib
from sage.all import GF, QQ, PolynomialRing, HyperellipticCurve, matrix, vector

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).parent
F = GF(5)
G = [matrix(F, [[a,b],[c,d]]) for a in F for b in F for c in F for d in F
     if a*d-b*c == 1]
basis = [matrix(F, [[1,0],[0,-1]]), matrix(F, [[0,1],[0,0]]), matrix(F, [[0,0],[1,0]])]
def coords(x):
    assert x.trace() == 0
    return vector(F, [x[0,0],x[0,1],x[1,0]])
def ad(g):
    return matrix(F,3,3,lambda i,j:coords(g*basis[j]*g.inverse())[i])
def key(v): return tuple(map(int,v))
def canon(v): return min(key(v), key(-v))
orb = sorted({key(vector(F,[0,1,0])*ad(g)) for g in G})
reps = sorted({canon(vector(F,r)) for r in orb})
assert len(orb) == 12 and len(reps) == 6
T = matrix(F,reps)
assert T.rank() == 3
Ps = []
for g in G:
    P = matrix(QQ,6)
    for i,r in enumerate(reps):
        v = vector(F,r)*ad(g)
        j = reps.index(canon(v))
        P[i,j] = 1 if key(v)==reps[j] else -1
    assert P*P.T == matrix.identity(QQ,6)
    assert P.change_ring(F)*T == T*ad(g)
    Ps.append(P)
gindex = {tuple(g.list()):i for i,g in enumerate(G)}
for i,g in enumerate(G):
    for j,h in enumerate(G):
        assert Ps[i]*Ps[j] == Ps[gindex[tuple((g*h).list())]]
kernel = [key(g.list()) for g,P in zip(G,Ps) if P==matrix.identity(QQ,6)]
assert len(kernel)==2
K=GF(9,'i'); ii=K.gen(); R=PolynomialRing(K,'x'); x=R.gen()
J=HyperellipticCurve(x**11-1).jacobian()(K)
D=11792*J([x-2*ii,R(ii)])
assert D != 0 and 5*D == 0
# h(x,y)=(x,-y), with infinity fixed, induces inverse on Pic0.
hD = J([D[0],-D[1]])
assert hD == -D
sigma = J([R([c**3 for c in u.list()]) for u in D])
assert sigma == -D and D+sigma == 0
assert len({key(T*v) for v in F**3}) == 125
src=ROOT/'campaign-code/theory400/integral-history/outer-fox-and-relation-disks-v1.json.gz'
packet=json.load(gzip.open(src,'rt'))
ms=[matrix(QQ,2,2,z) for z in packet['actual_original_generators']]
C=matrix(F,3,22)
for j,m in enumerate(ms): C[:,j]=coords(((m-matrix.identity(QQ,2))/5).change_ring(F))
assert C.rank()==3
for row in packet['outer_actions']:
    g=matrix(F,2,2,row['quotient_matrix']); A=matrix(F,22,22)
    for j,w in enumerate(row['outer22words']):
        if isinstance(w,dict): w=w['word']
        for k in w: A[abs(k)-1,j]+=1 if k>0 else -1
    P=Ps[gindex[tuple(g.list())]].change_ring(F)
    assert T*C*A == P*T*C
out=dict(schema='Theory401SignedSixFactorPicard-v1', automatic_promotions=0,
    input=dict(path=str(src.relative_to(ROOT)),bytes=src.stat().st_size,
               sha256=hashlib.sha256(src.read_bytes()).hexdigest()),
    actual_curve='C11: y^2=x^11-1 over F9', receiver='Pic0(C11^6/F9)[5]',
    divisor=dict(Mumford=[str(u) for u in D],exact_order=5,hyperelliptic_action=-1,Frobenius=-1),
    covectors=reps, embedding_rank=3, distinct_images=125,
    signed_matrices=[[[int(a) for a in r] for r in P.rows()] for P in Ps],
    group_order=120, action_kernel=kernel, all_group_pair_compositions=14400,
    all_original_outer_generator_squares=2640,
    geometric_action='F_g(x)_i=h^(negative sign of P_g[i,perm_i])(x_perm_i)',
    left_Picard_action='(F_g^-1)^*; ordinary F_g^* has matrix P_g^T',
    embedding='v -> sum_i (ell_i v) pr_i^*D; restrictions to factor basepoint sections prove injectivity',
    original_group_map='n -> ((n-I)/5 mod5) -> six-factor Picard class',
    guards=['Finite-field torsion only; F3 norm is zero and rational cycle class is zero.',
            'The action factors through PSL2(F5); it is not a faithful SL2(F5) action.',
            'No original single-J11, 85-mark state/cup/clock or native realization follows.',
            'No higher arithmetic chain coherence follows from the additive congruence quotient.'],
    native_composable=False,whole_parent_closed=False)
p=OUT/'signed-picard-output-v1.json'; assert not p.exists()
p.write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
print('PASS six actual factors, rank3/order125, inverse-pullback convention,14400 products,2640 original word squares')
