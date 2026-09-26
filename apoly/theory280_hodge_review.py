"""Independent induced-projector and local-chart companions; no author imports."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import hashlib
import json
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
ZERO=(Fraction(0),)*4
ONE=(Fraction(1),Fraction(0),Fraction(0),Fraction(0))


def root(power):
    power%=8
    return tuple(Fraction((-1 if power>=4 else 1)*int(i==power%4)) for i in range(4))


def add(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(a,c):return tuple(c*x for x in a)
def times(a,b):
    out=ZERO
    for i,x in enumerate(a):
        for j,y in enumerate(b):out=add(out,scale(root(i+j),x*y))
    return out


def main():
    # Compute the full four-component induced action, not only its stabilizer.
    group=[g for g in product(range(8),repeat=4) if (2*(g[2]+g[3])-g[0]-g[1])%8==0]
    assert len(group)==512
    fixed=[];selected=[];idempotent_checks=0
    for n,j,k in product(range(1,8),repeat=3):
        kernel=[ZERO]*4
        for B,D,Q,H in group:
            delta=((B-D)%8)//2
            kernel[delta]=add(kernel[delta],root(n*D+j*Q+k*H))
        kernel=[scale(value,Fraction(1,512)) for value in kernel]
        # This is the circulant averaged representation on the four components.
        squared=[ZERO]*4
        for a,b in product(range(4),repeat=2):
            squared[(a+b)%4]=add(squared[(a+b)%4],times(kernel[a],kernel[b]))
        assert squared==kernel
        tau_anti=scale(add(ONE,scale(root(2*j),-1)),Fraction(1,2))
        projected=[times(tau_anti,value) for value in kernel]
        square2=[ZERO]*4
        for a,b in product(range(4),repeat=2):
            square2[(a+b)%4]=add(square2[(a+b)%4],times(projected[a],projected[b]))
        assert square2==projected
        rank=scale(kernel[0],4)
        e_rank=scale(projected[0],4)
        assert rank in (ZERO,ONE) and e_rank in (ZERO,ONE)
        if rank==ONE:fixed.append([n,j,k])
        if e_rank==ONE:selected.append([n,j,k])
        idempotent_checks+=2
    assert fixed==[[2,6,6],[4,4,4],[6,2,2]]
    assert selected==[[2,6,6],[6,2,2]]
    hodge=[]
    for n,j,k in fixed:
        spectral_sum=Fraction(1,2)+Fraction(n+j+k,8)
        if spectral_sum.denominator==1:
            p=4-int(spectral_sum);weight=4
        else:
            p=3-(spectral_sum.numerator//spectral_sum.denominator);weight=3
        q=weight-p
        hodge.append({"mode":[n,j,k],"sum":[spectral_sum.numerator,spectral_sum.denominator],
                      "ordinary_type":[p,q],"compact_dual_type":[3-p,3-q],
                      "ordinary_weight":weight,"compact_weight":6-weight})
    # Both affine etale chart identities reconstructed from the base curve.
    a,u,v,h,q,k=sp.symbols("a u v h q k")
    u8=(a+sp.I)**2/4;v8=(a-sp.I)**2/4;q8=a*a+1
    assert sp.cancel(q8*q8/(16*u8)-v8)==0
    assert sp.cancel(q8*q8/(16*v8)-u8)==0
    assert sp.expand(u8+v8-q8/2+1)==0
    assert sp.expand(sp.I*(v8-u8)-a)==0
    chart_records=[]
    z=sp.symbols("z")
    for sign in (-1,1):
        poly=z**8-(a+sign*sp.I)**2/4
        resultant=sp.factor(sp.resultant(poly,sp.diff(poly,z),z))
        assert sp.expand(resultant+1024*(a+sign*sp.I)**14)==0
        chart_records.append({"excluded_base_value":str(-sign*sp.I),"resultant":str(resultant)})
    assert u8.subs(a,sp.I)==-1 and v8.subs(a,sp.I)==0
    assert u8.subs(a,-sp.I)==0 and v8.subs(a,-sp.I)==-1
    assert sp.gcd(z**8+1,8*z**7)==1
    image_a=sp.I*(v**8-u**8)
    h8=1+(u**4+v**4)**2
    boundary=sp.expand(image_a**2+h8*(u**4-v**4)**2+4*u**4*v**4-h8+1)
    assert boundary==0
    # Explicit inverse algebra for the product torsor: R^2=u/v, Y^4=C/v^4.
    R,Y,W,H0=sp.symbols("R Y W H0")
    pu,pv=R**2*W/Y,W/Y
    assert sp.cancel((pu**4+pv**4)/pv**4-(1+R**8))==0
    assert sp.cancel((pu**4+pv**4)**2-W**8*(1+R**8)**2/Y**8)==0
    paths=["theory280-hodge.md","apoly/theory280_hodge.py","theory279-hodge.md",
           "theory279-hodge-review.md","apoly/theory280_hodge_review.py"]
    result={"schema":"Theory280HodgeIndependentReview-v1","automatic_promotions":0,
            "verdict":"accept guarded localization, proper-trace factorization, and full-center normalization",
            "pins":{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
            "full_group_order":len(group),"induced_components":4,"tested_modes":343,
            "exact_induced_projector_idempotence_checks":idempotent_checks,
            "invariant_modes":fixed,"anti_tau_modes":selected,"hodge_duality_records":hodge,
            "two_etale_chart_resultants":chart_records,
            "q_zero_fibres":{"a=i":"u^8=-1,v=0","a=-i":"u=0,v^8=-1"},
            "blowup_chart_identity":True,"product_inverse_algebra":True,
            "trace_evaluated":False,"Chow_decision":False,
            "native_geometry_or_MHS_executed":False,
            "proof_dependencies":["actual finite normalization from Theory277-279",
                "equivariant weighted Milnor/global comparison at specified strata",
                "mixed-Hodge localization and proper pullback","complex-oriented finite-cover trace"],
            "guarded_hostiles":["C-cut is not e-acyclic","p is proper into U, not asserted into X",
                "normalization is not A1 resolution","no q=0 point discarded",
                "rank4 source and rank1 product do not determine trace"]}
    with (ROOT/"theory280-hodge-review.json").open("x") as stream:
        json.dump(result,stream,indent=2,sort_keys=True);stream.write("\n")
    print(json.dumps({"modes":fixed,"selected":selected,"idempotence_checks":idempotent_checks}))


if __name__=="__main__":main()
