"""Exact support for the original NS field comparison and quotient projectors."""
from sage.all import QQ, ZZ, PolynomialRing, EllipticCurve, GF
from pathlib import Path
from hashlib import sha256
import json

R = PolynomialRing(QQ, names=('x0','x1','x2'))
x = R.gens()
y = sum(x)
U = sum(z*z for z in x)
T = x[0]*x[1]*x[2]
identities = []
for j in range(3):
    others = [i for i in range(3) if i != j]
    denominator = y*y + 2*x[j]*x[j] - U
    numerator = 2*y*x[j]*x[j] + 2*T
    assert x[j]*denominator == numerator
    assert denominator == 2*(x[j]+x[others[0]])*(x[j]+x[others[1]])
    identities.append(dict(j=j,identity=True,denominator_factorization=str(denominator.factor())))

group = [(a,b) for a in range(3) for b in range(3)]
zero = (0,0)
def plus(x,y): return ((x[0]+y[0])%3,(x[1]+y[1])%3)
def mul(A,B):
    C = {g:QQ.zero() for g in group}
    for x,a in A.items():
        for y,b in B.items(): C[plus(x,y)] += a*b
    return C
base = {g: QQ(1)/9 for g in group}
quotients = []
primitive = []
for a,b in [(1,0),(0,1),(1,1),(1,2)]:
    H = [g for g in group if (a*g[0]+b*g[1])%3==0]
    norm = {g: QQ(1)/3 if g in H else QQ.zero() for g in group}
    e = {g: norm[g]-base[g] for g in group}
    assert mul(e,e)==e
    assert mul(e,base)=={g:QQ.zero() for g in group}
    for f in primitive: assert mul(e,f)=={g:QQ.zero() for g in group}
    primitive.append(e)
    branch_on_E0 = 4*int((a+b)%3 != 0)+2*int(a%3 != 0)+2*int(b%3 != 0)
    genus = 1+2*branch_on_E0
    quotients.append(dict(direction=[a,b],function=f's^{a}*p^{b}',
        cube=f'(2*t+1)^{b}/t^{a+b}',kernel=[list(g) for g in H],
        branch_points_on_Eprime=2*branch_on_E0,genus=genus,
        prym_dimension=genus-1,projector_coefficients=[str(e[g]) for g in group]))
assert all(base[g]+sum(e[g] for e in primitive)==int(g==zero) for g in group)
assert [q['genus'] for q in quotients]==[13,13,17,9]
assert 1+sum(q['prym_dimension'] for q in quotients)==49

lam = QQ(1)/4
E0leg = EllipticCurve(QQ,[0,-(1+lam),0,lam,0])
Eplus = EllipticCurve(QQ,[0,QQ(27)/4,0,-QQ(9)/2,QQ(3)/4])
Eomega = EllipticCurve(QQ,[0,0,0,0,-1])
assert E0leg.j_invariant()==QQ(35152)/9
counts = []
for label,E in [('E0_Legendre',E0leg),('original_Eplus',Eplus),('original_Eomega',Eomega)]:
    assert E.discriminant().valuation(5)==0
    count = E.change_ring(GF(5)).cardinality()
    trace = 6-count
    counts.append(dict(label=label,j=str(E.j_invariant()),prime=5,
        points=int(count),trace=int(trace),ordinary=bool(trace%5)))
assert [c['trace'] for c in counts]==[-2,0,0]

out = dict(schema='Theory422NSFieldAndQuotients-v1',automatic_promotions=0,
    root_adjudicated=False,original_radical_reconstruction=identities,
    nonzero_denominator_guard='u_j-u_l is a nonzero rational function, so t_j+t_l is not identically zero. Rational inverse extends uniquely on smooth projective normalizations.',
    quotient_maps=quotients,group_basis=[list(g) for g in group],
    rational_orthogonal_projector_identity=True,jacobian_dimension=49,
    elliptic_comparisons=counts,
    distinction='E0 is geometrically isomorphic to the lambda=1/4 Legendre curve. At5 it is ordinary, whereas both original Eplus and Eomega are supersingular; hence no complex isogeny connects E0 to either original factor, using extension of an isogeny to good reduction.',
    guards=['Original compact98-cycle period matrix is not constructed.',
      'Rational projector identity does not determine integral gluing or polarization.',
      'A genus-one curve Eprime overQ need not have a Q-point; Jacobian and chosen complex origins are distinguished.',
      'No general Hodge theorem or identification of the NS cover Jacobian with the K3 source Jacobian.'])
path=Path('campaign-code/theory422/root/ns-field-quotients-output-v1.json')
raw=(json.dumps(out,indent=2,sort_keys=True)+'\n').encode()
if path.exists(): assert path.read_bytes()==raw
else: path.write_bytes(raw)
print(json.dumps(dict(path=str(path),bytes=len(raw),sha256=sha256(raw).hexdigest(),genera=[q['genus'] for q in quotients],traces=[c['trace'] for c in counts])))
