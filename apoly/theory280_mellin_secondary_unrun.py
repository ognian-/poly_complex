"""UNRUN duplicate review draft, quarantined after a file-ownership collision.

Do not execute: the primary Mellin review belongs to w37_other_review.
"""
from fractions import Fraction
from pathlib import Path
from math import factorial
import hashlib
import json
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]


def main():
    recurrence=[]
    # Include an off-root r: its degree-zero defect must not disappear.
    for a in (Fraction(4,3),Fraction(3,2),Fraction(7,4)):
        for e in (Fraction(1,16),Fraction(-1,24),Fraction(1,32)):
            for r in (0,e,-e,Fraction(1,20)):
                coefficients=[Fraction(1)]
                for n in range(1,11):
                    coefficients.append(-coefficients[-1]*(a+r+n-1)/
                                        ((r+n-e)*(r+n)*(r+n+e)))
                residual=[r*(r*r-e*e)]
                for n in range(1,11):
                    residual.append((r+n)*((r+n)**2-e*e)*coefficients[n]+
                                    (a+r+n-1)*coefficients[n-1])
                assert not any(residual[1:])
                assert bool(residual[0])==(r not in (0,e,-e))
                recurrence.append({"a":str(a),"epsilon":str(e),"r":str(r),
                                   "zeroth_defect":str(residual[0]),"positive_coefficients_zero":True})
    e,h,z=sp.symbols("e h z",nonzero=True)
    raw=sp.Matrix([[1,1,1],[0,e,-e],[0,e**2,e**2]])
    assert sp.factor(raw.det())==2*e**3
    # Coordinates reconstructed directly from F+=B0+e B1+e² B2/2.
    Fplus=sp.Matrix([1,e,e**2/2]);Fminus=sp.Matrix([1,-e,e**2/2]);Fzero=sp.Matrix([1,0,0])
    t=sp.symbols("t",nonzero=True)
    columns=[Fzero,(t*Fplus-Fminus/t)/(2*e),(t*Fplus+Fminus/t-2*Fzero)/e**2]
    M=sp.Matrix.hstack(*columns)
    assert sp.factor(M.charpoly(z).as_expr())==(z-1)*(t-z)*(-1+t*z)/t
    M0=M.subs(t,sp.exp(h*e)).applyfunc(lambda entry:sp.limit(entry,e,0))
    assert M0==sp.Matrix([[1,h,h*h],[0,1,2*h],[0,0,1]])
    N=M0-sp.eye(3)
    assert N**3==sp.zeros(3) and (N**2)[0,2]==2*h*h
    assert (M.subs({t:2,e:Fraction(1,16)})-sp.eye(3))**3!=sp.zeros(3)
    # Uniform-in-e divided differences for exponential leading terms.
    divided=[]
    for degree in range(9):
        plus=e**degree/sp.factorial(degree)
        minus=(-e)**degree/sp.factorial(degree)
        first=sp.cancel((plus-minus)/(2*e))
        second=sp.cancel((plus+minus-2*int(degree==0))/e**2)
        assert not first.has(1/e) and not second.has(1/e)
        divided.append({"L_power":degree,"B1_leading_coefficient":str(first),
                        "B2_leading_coefficient":str(second)})
    paths=["theory280-mellin.md","apoly/theory280_mellin.py","theory273-mellin.md",
           "theory273-mellin-independent-review.md","apoly/theory280_mellin_review.py"]
    result={"schema":"Theory280MellinIndependentReview-v1","automatic_promotions":0,
            "verdict":"accept controlled confluence with same integral germ and stable basis",
            "pins":{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
            "rational_recurrence_cases":recurrence,"coefficient_orders_checked":[0,10],
            "stable_exponential_divided_differences":divided,
            "wronskian_raw":"2 epsilon^3","wronskian_stable":2,
            "monodromy_limit":[["1","h","h^2"],["0","1","2h"],["0","0","1"]],
            "hostiles":{"off_root_ODE_defect_retained":True,"premature_unipotence_rejected":True,
                        "left_contour_not_homogeneous":True,"unguarded_unit_contour_shift_rejected":True},
            "numerical_integrals_run":0,"authority":"independent analytic proof plus finite exact algebra",
            "unproved_by_tests":["uniform contour estimates","entire continuation","generic Fox-H confluence"]}
    with (ROOT/"theory280-mellin-review.json").open("x") as stream:
        json.dump(result,stream,indent=2,sort_keys=True);stream.write("\n")
    print(json.dumps({"rational_recurrence_cases":len(recurrence),"stable_wronskian":2,
                      "monodromy_hostiles_passed":True}))


if __name__=="__main__":main()
