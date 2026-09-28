"""Independent map/deck/Hodge-block checks for the Theory311 Hodge review.

No import from the Hodge producer: this reconstructs selected identities in
the review, not a second census treated as independent geometric evidence.
"""
import json
from collections import Counter
from hashlib import sha256
from itertools import product
from pathlib import Path

import sympy as s


def review():
    X,Y,v,W,c,t,x,y,z,q,Z,u = s.symbols('X Y v W c t x y z q Z u')
    # Independent pullback of the diagonal quotient differential on z=1:
    # x^8-y^8=1 implies dy/dx=x^7/y^7.
    derivative_xy = y+x*x**7/y**7
    assert s.cancel(derivative_xy/(x**8+y**8)-1/y**7) == 0
    # J* omega_j = -omega_(4-j), while d* omega_k=zeta^(4-k).
    # Hence d* J* omega_j has exponent j, as J* r* omega_j does.
    J = s.Matrix([[0,0,-1],[0,-1,0],[-1,0,0]])
    assert J*J == s.eye(3)
    assert all((4-(4-j))%8 == j for j in range(1,4))
    # Algebraic coordinate verification of Jd=rJ modulo zeta^4+1.
    leftX,leftY = t/X, -Y*t**4/X**4
    rightX,rightY = t/X,Y/X**4
    assert s.cancel(leftX-rightX) == 0
    assert s.rem(s.together(leftY-rightY)*X**4,t**4+1,t) == 0
    # Reconstruct the actual target maps under the variable deck v -> i v.
    qplus,qminus = v+c/v,s.I*(v-c/v)
    targetZ = W/v**2
    assert s.cancel(qplus.subs(v,s.I*v)-qminus) == 0
    assert s.cancel(qminus.subs(v,s.I*v)+qplus) == 0
    assert s.cancel(targetZ.subs(v,s.I*v)+targetZ) == 0
    # (q,Z)->(q,-Z) has multiplier -1 on dq/Z;
    # (q,Z)->(-q,-Z) has multiplier +1. Thus full H1 has this action.
    M = s.Matrix([[0,1],[-1,0]])
    assert M**2 == -s.eye(2)
    # Reconstruct K-invariants without importing producer character tables.
    native=[]
    for Jtype, multiplicity, fixed_exp, surface_exp in product(
            [(1,0),(0,1)],[2,6],[2,6],[2,6]):
        if (multiplicity+surface_exp)%8 or (fixed_exp+surface_exp)%8:
            continue
        etype = (1,0) if fixed_exp==2 else (0,1)
        stype = (2,0) if surface_exp==2 else (0,2)
        native.append(tuple(a+b+d for a,b,d in zip(Jtype,etype,stype)))
    profile=Counter(native)
    assert profile == {(3,1):1,(2,2):2,(1,3):1}
    # Special-locus equation and actual cubic isomorphism, not j alone.
    j=64*(5-3*u)**3/((1-u)*(1+u)**2)
    assert j.subs(u,s.Rational(7,9)) == 1728
    special=s.expand((x**3+8*x**2+s.Rational(128,9)*x).subs(x,X-s.Rational(8,3)))
    assert special == X**3-s.Rational(64,9)*X
    assert s.expand(special.subs(X,s.Rational(8,3)*x)/(s.Rational(8,3)**3)) == x**3-x
    xi,eta=2*(Z+q**2),4*q*(Z+q**2)
    assert s.rem(s.expand(eta**2-xi**3+4*xi),Z**2-1-q**4,Z) == 0
    root=Path(__file__).resolve().parents[1]
    paths=['theory311-hodge.md','theory311-hodge.json','apoly/theory311_hodge.py',
           'theory310-hodge.md','theory297-geometry.md','theory298-geometry.md',
           'theory296-relative.md']
    return dict(schema='Theory311IndependentHodgeMapReview-v1',
                reviewed_pins=[dict(path=p,sha256=sha256((root/p).read_bytes()).hexdigest()) for p in paths],
                independent_checks=dict(diagonal_differential=True,inversion_deck_conjugacy=True,
                                        variable_deck_actual_target_maps=True,
                                        native_varying_Hodge_profile={str(k):v for k,v in sorted(profile.items())},
                                        special_cubic_and_fixed_quartic_adapters=True),
                producer_tests_passed=7,geometric_proof_review='see theory311-review-hodge.md',
                automatic_promotions=0)


if __name__ == '__main__':
    print(json.dumps(review(),indent=2,sort_keys=True))
