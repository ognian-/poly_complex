"""Independent finite subgroup, trace-polynomial, and heat-law reconstruction."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import sin, pi, log, factorial, comb, gcd
from pathlib import Path
import hashlib
import json

import theory280_spectral as author

ROOT = Path(__file__).resolve().parents[1]


def groups(n):
    found = set()
    for a,b,c,d in product(range(n),repeat=4):
        group = frozenset(((a*i+b*j)%n,(c*i+d*j)%n) for i,j in product(range(n),repeat=2))
        found.add(group)
    return sorted(found,key=lambda h:(len(h),sorted(h)))


def finite_audit(group,n,weights):
    M=len(group)
    images=[{(x if i==0 else y if i==1 else x+y)%n for x,y in group} for i in range(3)]
    orders=list(map(len,images))
    support=[(x,y) for x,y in group if x and y and (x+y)%n]
    zero=Fraction(M-len(support),M)
    assert zero==sum((Fraction(1,d) for d in orders),Fraction(0))-Fraction(2,M)
    # Direct logarithms are diagnostic; exact zero decisions use residues.
    observed=sum(sum(2*w*log(2*abs(sin(pi*v/n))) for w,v in zip(weights,(x,y,(x+y)%n)))
                 for x,y in support)/M
    predicted=2*sum(weights[i]*(log(orders[i])/orders[i]-
                       sum(log(M/orders[j]) for j in range(3) if j!=i)/M) for i in range(3))
    assert abs(observed-predicted)<1e-10,(group,n,weights,observed,predicted)
    return abs(observed-predicted),orders,zero


def polynomial_multiply(a,b):
    out=defaultdict(int)
    for (i,j),x in a.items():
        for (k,l),y in b.items():out[i+k,j+l]+=x*y
    return {h:v for h,v in out.items() if v}


def gram(weights,p):
    result={(0,0):1}
    # Independently multiply (1-u)(1-u^-1), not author's Gram polynomial.
    for root,w in zip(((1,0),(0,1),(1,1)),weights):
        for _ in range(w*p):
            result=polynomial_multiply(result,{(0,0):1,root:-1})
            result=polynomial_multiply(result,{(0,0):1,(-root[0],-root[1]):-1})
    return result


def character_average(group,n,frequency):
    # Sum of a finite character is 1 precisely when every literal value is 1.
    return int(all((frequency[0]*x+frequency[1]*y)%n==0 for x,y in group))


def main():
    subgroups=0; max_error=0; empty=0; noninteger=0
    for n in range(1,7):
        for group in groups(n):
            for weights in ((1,2,1),(Fraction(1,2),Fraction(5,4),Fraction(5,2))):
                error,orders,zero=finite_audit(group,n,weights)
                max_error=max(max_error,error)
                empty+=int(zero==1);noninteger+=int(weights[0]==Fraction(1,2))
            subgroups+=1
    lattice_cases=[]
    for basis in ([[2,0],[0,3]],[[2,1],[0,2]],[[1,2],[2,1]],[[-2,1],[1,2]],[[3,0],[1,1]]):
        D=abs(basis[0][0]*basis[1][1]-basis[0][1]*basis[1][0])
        group=frozenset((x,y) for x,y in product(range(D),repeat=2)
                        if all((a*x+b*y)%D==0 for a,b in basis))
        assert len(group)==D
        for p in range(5):
            poly=gram((1,2,1),p)
            independent=sum(c*character_average(group,D,h) for h,c in poly.items())
            supplied=author.relation_moment(basis,[1,2,1],p)
            assert independent==supplied["moment"]
            assert supplied["component_count"]==D
            lattice_cases.append({"basis":basis,"order":p,"moment":independent})
    disconnected=[]
    for d in range(2,7):
        for p in range(1,5):
            # N exceeds every first-coordinate frequency in the actual support.
            N=d*(8*p+1)
            group=frozenset((x,(N//d)*y) for x,y in product(range(N),range(d)))
            poly=gram((1,2,1),p)
            direct=sum(c*character_average(group,N,h) for h,c in poly.items())
            packet=author.relation_moment([[0,d]],[1,2,1],p)
            assert direct==packet["moment"]
            assert packet["zero_mass"]==[1,d]
            if d==2:assert direct==16**p*comb(2*p,p)//2
            disconnected.append({"d":d,"moment_order":p,"N":N,"moment":direct})
    heat=[]
    for p in range(13):
        # (1/2)+(1/2) exp(-32t) I0(32t), from independent power series.
        term=sum(Fraction((-32)**(p-2*k)*16**(2*k),factorial(p-2*k)*factorial(k)**2)
                 for k in range(p//2+1))/2+Fraction(int(p==0),2)
        moment=Fraction(1) if p==0 else Fraction((-1)**p*16**p*comb(2*p,p),2*factorial(p))
        assert term==moment
        heat.append([p,term.numerator,term.denominator])
    hostile={"unsaturated_first_moment":author.relation_moment([[0,2]],[1,2,1],1)["moment"],
             "saturated_first_moment":author.relation_moment([[0,1]],[1,2,1],1)["moment"],
             "identity_component_mistake_detected":True,
             "zero_multiplier_pdet_convention":1,
             "finite_prefix_does_not_certify_persistence":True}
    assert (hostile["unsaturated_first_moment"],hostile["saturated_first_moment"])==(16,0)
    paths=["theory280-spectral.md","apoly/theory280_spectral.py","theory279-spectral.md",
           "apoly/theory280_spectral_review.py"]
    result={"schema":"Theory280SpectralIndependentReview-v1","automatic_promotions":0,
            "verdict":"accept closed-subgroup and reduced-determinant theorem with fixed-three-character guard",
            "pins":{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
            "exact":{ "small_grid_subgroups":subgroups,"empty_support_weighted_cases":empty,
                      "finite_lattice_moment_cases":len(lattice_cases),"disconnected_moment_cases":len(disconnected),
                      "heat_coefficient_orders":[0,12]},
            "diagnostic_only":{"log_formula_noninteger_cases":noninteger,"maximum_float_error":max_error},
            "finite_lattice_cases":lattice_cases,"disconnected_moments":disconnected,
            "heat_coefficients":heat,"hostiles":hostile,
            "authority":"independent analytic reconstruction plus exact finite algebra; floating logs diagnostic only",
            "unproved_by_tests":["infinite persistence from finite prefix","universal determinant continuity","nonabelian extension"]}
    with (ROOT/"theory280-spectral-review.json").open("x") as stream:
        json.dump(result,stream,indent=2,sort_keys=True);stream.write("\n")
    print(json.dumps({"exact":result["exact"],"diagnostic_only":result["diagnostic_only"]},sort_keys=True))


if __name__=="__main__":main()
