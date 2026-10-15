"""The chosen square-E realization is not the unprovided original marking."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent
E=EllipticCurve([0,0,0,-1,0]);assert E.j_invariant()==1728
data=json.load(open(D/'ciani-quotients-output-v1.json'))
rows=[]
for name,value in data['named_j_invariants'].items():
    j=QQ(value)
    if j==0:continue
    ps=[p for p in j.denominator().prime_divisors() if j.valuation(p)<0]
    assert ps
    p=ps[0]
    rows.append(dict(target=name,prime=int(p),square_j_valuation=int(QQ(1728).valuation(p)),target_j_valuation=int(j.valuation(p)),nonisogenous=True))
assert QuadraticField(-3,'z').polynomial()!=QuadraticField(-1,'i').polynomial()
# Isomorphism Q(i)->Q(sqrt(-3)) would provide a square root of-1 there.
K=QuadraticField(-3,'z');R=PolynomialRing(K,'x');x=R.gen();assert not (x*x+1).roots()
def pin(p):
    p=Path(p);p=p.relative_to(Path.cwd()) if p.is_absolute() else p
    b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory415ChosenSquareEllipticReceiverSeparation-v1',status='PASS',automatic_promotions=0,
    chosen_receiver='Characteristic-zero square E:y^2=x^3-x with chosen comparison to the Theory398 prime5 model; this is not an identification of an unspecified original Work2 elliptic marking.',
    input_pins=[pin('campaign-code/theory398/integral-history/derivations-v1.md'),pin('campaign-code/theory398/integral-history/prime5-translated-coset-marking-v1.json'),pin(D/'ciani-quotients-output-v1.json'),pin(__file__)],
    square_j=1728,valuation_separators=rows,
    Eomega_obstruction='The two complex elliptic endomorphism algebras are Q(i) and Q(sqrt(-3)); they cannot be conjugate by an isogeny, as x^2+1 has no root in Q(sqrt(-3)).',
    conclusion='Hom(E_square^2,Eplus x Eomega)=0 as complex abelian varieties, and likewise to the four new nonintegral-j quartic factors.',
    nonclaims=['No obstruction to arbitrary topological, cochain, tensor or higher-cycle constructions.',
        'No obstruction asserted for an unspecified original Work2 E before the actual curve/period marking is supplied.',
        'A Hermitian-compatible graph metric does not change these isogeny invariants.'])
(D/'chosen-square-receiver-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS chosen square-E receiver: five valuation separators and distinct CM algebra for Eomega; original marking remains guarded')
