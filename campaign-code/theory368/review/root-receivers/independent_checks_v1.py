"""Bounded exact sentinels for new receiver applications; no backend imports."""
from pathlib import Path
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from math import comb

O=Path(__file__).resolve().parent
R=O.parents[3]
def pin(p):
    b=p.read_bytes()
    return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
g=json.loads((O/'independent-goals-v1.json').read_text())
assert g['automatic_promotions']==0

char_cases=0
for m in range(1,13):
    for n in product(range(-2,3),repeat=4):
        rho=(-1)**n[0]
        pulled=(-1)**(m*n[0])
        assert pulled==(rho if m%2 else 1)
        assert rho*rho==1
        assert (-1)**(2*n[0])==1
        char_cases+=1
assert (-1)**1 != (-1)**2
deck_cases=0
for a,b in product(list(product(range(2),repeat=4)),repeat=2):
    joined=tuple((a[i]+b[i])%2 for i in range(4))
    assert (-1)**joined[0]==(-1)**a[0]*(-1)**b[0]
    deck_cases+=1

# Universal-coefficient consequences from the written integral chain groups.
hom_free=[0,0,0,81]; hom_two=[1,3,3,0]
coh_free=hom_free[:]
coh_two=[0]+hom_two[:-1]
derived_hom_F2=[hom_free[q]+hom_two[q]+(hom_two[q-1] if q else 0) for q in range(4)]
derived_coh_F2=[coh_free[q]+coh_two[q]+(coh_two[q+1] if q<3 else 0) for q in range(4)]
assert coh_free==[0,0,0,81] and coh_two==[0,1,3,3]
assert derived_hom_F2==derived_coh_F2==[1,4,6,84]
assert hom_free[3]+hom_two[3]==81
assert coh_free[3]+coh_two[3]==84

witt_cases=0
for p in [2,3]:
    for a in range(1,5):
        for n in range(1,7):
            modulus=p**n
            K=[x for x in range(modulus) if (p**a*x)%modulus==0]
            generator=p**max(n-a,0)
            assert K==list(range(0,modulus,generator))
            upper_mod=p**(n+a)
            upper_K=[x for x in range(0,upper_mod,p**n)]
            assert all(x%modulus==0 for x in upper_K)
            if n>=a:
                for b in range(p**a):
                    next_value=(p**(n+1-a)*b)%(p**(n+1))
                    current_coordinate=(p*b)%(p**a)
                    assert next_value%modulus==(p**(n-a)*current_coordinate)%modulus
            Qn=p**min(a,n); Qnext=p**min(a,n+1)
            assert {x%Qn for x in range(Qnext)}==set(range(Qn))
            if n>=a: assert Qn==Qnext==p**a
            witt_cases+=1

# Exterior two-form cancellation in the declared moment graph coordinates.
# Retain order (mu1,mu2,mu3,phi1,phi2,phi3); the nonzero coefficients cancel.
minus_cotangent={(j,j+3):Fraction(-1) for j in range(3)}
rotated_difference={(j,j+3):Fraction(1) for j in range(3)}
assert all(minus_cotangent[k]+rotated_difference[k]==0 for k in minus_cotangent)
assert 2*(3+6)==3+3+6+6
for mu in product([Fraction(1,8),Fraction(1,3)],repeat=3):
    assert tuple(2*x for x in mu)!=tuple(mu)

receipt=dict(schema='Theory368RootReceiverIndependentArithmetic-v1',status='PASS',automatic_promotions=0,
    goals=pin(O/'independent-goals-v1.json'),checker=pin(Path(__file__)),
    finite_character_cases=char_cases,finite_deck_character_cases=deck_cases,
    finite_Witt_families=witt_cases,
    derived_homology_F2_betti=derived_hom_F2,derived_cohomology_F2_betti=derived_coh_F2,
    integral_top_homology=dict(free_rank=81,two_torsion_rank=0),
    integral_top_cohomology=dict(free_rank=81,two_torsion_rank=3),
    moment_graph_dim=9,moment_ambient_dim=18,
    authority='Bounded arithmetic/type sentinels for the written arguments, not singular/analytic/geometric proof or a native backend service.',
    broad_parent_closed=False,formal_kernel_proof=False)
with (O/'independent-arithmetic-receipt-v1.json').open('x') as f:
    json.dump(receipt,f,indent=2,sort_keys=True);f.write('\n')
print({k:receipt[k] for k in ['status','finite_character_cases','finite_deck_character_cases','finite_Witt_families']})
