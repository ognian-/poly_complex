#!/usr/bin/env python3
"""Bounded analytic certificates; no atlas, grammar or source mutation."""
from pathlib import Path
from itertools import product
import json
from sage.all import QQ, RealIntervalField, ComplexIntervalField

HERE = Path(__file__).resolve().parent
RF = RealIntervalField(160)
CF = ComplexIntervalField(160)


def enclosure(x):
    return {"lower_rational": str(x.lower().exact_rational()),
            "upper_rational": str(x.upper().exact_rational()),
            "display": str(x), "precision_bits": 160}


def monotone_psi(s, radius, count):
    s, radius = QQ(s), QQ(radius)
    if s < 0 or radius <= 0 or type(count) is not int or count < 1:
        raise ValueError("positive receiver s/R and integer count required")
    if s == 0:
        return RF(0), {"exact_zero": True}
    b2 = 3*s/4
    step = radius/count
    interior = RF(0)
    def h(x):
        if x == 0:
            return RF(1)
        y=RF(x)
        return (1-(-y).exp())/y * RF(b2)/(y*y+RF(b2))
    for j in range(1,count):
        interior += h(j*step)
    lower = RF(step)*(interior+h(radius))
    upper = RF(step)*(interior+1)+RF(b2/(2*radius**2))
    answer=RF(lower.lower(),upper.upper())
    return answer, {"s":str(s),"R":str(radius),"N":count,
                    "exact_tail_bound":str(b2/(2*radius**2)),
                    "exact_quadrature_width_bound":str(step),
                    "no_first_clock_moment":True,
                    "all_endpoints_covered":True}


def graph_global(r, divisions):
    r=QQ(r)
    if not 0 < 3*r < 1 or type(divisions) is not int or divisions < 1:
        raise ValueError("actual graph r and exhaustive positive grid required")
    sums=[RF(0) for _ in range(5)]
    rows=[]
    pi=RF.pi()
    volume=QQ(1)/divisions**3
    for address in product(range(divisions), repeat=3):
        theta=[RF(QQ(k)/divisions,QQ(k+1)/divisions) for k in address]
        phases=[CF((6*pi*t).cos(),(6*pi*t).sin()) for t in theta]
        h=CF(1)+sum((RF(r)*e for e in phases),CF(0))
        c=[RF(r)*e/h for e in phases]
        a=[x.real() for x in c];b=[x.imag() for x in c]
        det=1+sum(x*x for x in a)+sum(x*x for x in b)
        det+=sum((a[i]*b[j]-a[j]*b[i])**2 for i in range(3) for j in range(i+1,3))
        # True analytic sum-of-squares lower bound is explicitly retained.
        det=det.intersection(RF(1,det.upper()))
        mu=det.sqrt()
        cofactor=1+a[1]**2+a[2]**2+b[1]**2+b[2]**2+(a[1]*b[2]-a[2]*b[1])**2
        marked=cofactor/mu
        cos=(6*pi*theta[0]).cos();sin=(6*pi*theta[0]).sin()
        vals=[mu,marked,mu*cos,mu*cos*cos,9*marked*sin*sin]
        sums=[x+RF(volume)*y for x,y in zip(sums,vals)]
        rows.append({"cell":list(address),"Z":enclosure(mu),"J":enclosure(marked)})
    Z,J,B,B2,E3=sums
    variance=B2-B*B/Z
    C2=3*r*r/(1-3*r)**2
    delta=r*r/((1+3*r)**2*(1+C2))
    ratio=J/Z
    result={"r":str(r),"divisions":divisions,"terminal_boxes":len(rows),
            "complete_box_cover":len(rows)==divisions**3,
            "Z":enclosure(Z),"J":enclosure(J),
            "first_harmonic_geometric_rayleigh_raw":enclosure(ratio),
            "independent_analytic_strict_upper":str(1-delta),
            "delta_r":str(delta),"weighted_third_mean_numerator":enclosure(B),
            "weighted_third_variance_numerator":enclosure(variance),
            "weighted_third_energy_numerator":enclosure(E3),
            "eigenvalue_claim":False,"optimum_claim":False}
    if variance.lower()>0:
        result["third_harmonic_rayleigh_raw"]=enclosure(E3/variance)
    (HERE/"global-metric-cell-coverage-v1.json").write_text(json.dumps(rows,indent=2)+"\n")
    return result


def compact_gamma_box(alpha, z, delta, grid, sticks):
    alpha,z,delta=map(QQ,(alpha,z,delta))
    if alpha<=0 or z<=0 or not 0<delta<QQ(1)/2 or grid<1 or sticks<1:
        raise ValueError("positive actual Gamma/GEM compact receiver required")
    A=RF(alpha);Z=RF(z);gamma=A.gamma();step=(1-2*delta)/grid
    density=RF(0);derivative=RF(0)
    for address in product(range(grid), repeat=2*sticks):
        coords=[RF(delta+k*step,delta+(k+1)*step) for k in address]
        tail=RF(1);mean=RF(0)
        for j in range(sticks):
            v=1-coords[2*j]**(1/A);x=-coords[2*j+1].log()
            mean+=tail*v*RF(QQ(3)/4)/(x*x);tail*=1-v
        t=Z/mean;g=t**A*(-t).exp()/(Z*gamma)
        gp=g*(A-1-t)/Z
        density+=RF(step**(2*sticks))*g
        derivative+=RF(step**(2*sticks))*gp
    B0=A**A*(-A).exp();B1=(A+1)**(A+1)*(-(A+1)).exp()
    K0=B0/gamma;K1=(abs(A-1)*B0+B1)/gamma
    lost0=RF(4*sticks*delta)*K0/Z
    lost1=RF(4*sticks*delta)*K1/(Z*Z)
    # Density is positive; derivative has both signs.
    density=RF(density.lower(),(density+lost0).upper())
    derivative=RF((derivative-lost1).lower(),(derivative+lost1).upper())
    return {"alpha":str(alpha),"z":str(z),"sticks":sticks,"grid":grid,
            "delta":str(delta),"terminal_boxes":grid**(2*sticks),
            "finite_original_GEM_density":enclosure(density),
            "finite_original_GEM_derivative":enclosure(derivative),
            "excluded_uniform_mass_bound":str(4*sticks*delta),
            "exact_infinite_density_claim":False,
            "original_density_tail_error_must_be_added":True}


def entropy_mixture_controls():
    e=QQ(1)/7;M=QQ(9)/5
    # Bloch vectors of actual noncommuting positive normalized 2x2 states.
    xi=(QQ(0),QQ(0),QQ(3)/5)
    eta=(QQ(7)/10,QQ(0),QQ(0))
    zeta=(QQ(0),QQ(2)/5,QQ(0))
    def entropy(vector):
        norm=RF(sum(v*v for v in vector)).sqrt()
        l0=(1+norm)/2;l1=(1-norm)/2
        return l0*(2*l0).log()+l1*(2*l1).log()
    def mixture(v):return tuple((1-e)*x+e*y for x,y in zip(xi,v))
    for v in (xi,eta,zeta):
        assert sum(x*x for x in v) <= (M-1)**2
    d0=entropy(mixture(eta));d1=entropy(mixture(zeta))
    h=-RF(e)*RF(e).log()-RF(1-e)*RF(1-e).log()
    error=RF(e)*RF(M).log()+h
    assert abs(d0-d1).upper()<error.lower()
    return {"noncommuting_qubit_shadow_only":True,"e":str(e),"M":str(M),
            "actual_common_sigma":"I/2","component_order_checked_exactly":True,
            "first_entropy":enclosure(d0),"second_entropy":enclosure(d1),
            "guarded_error":enclosure(error),"general_vN_proof_separate":True,
            "unguarded_hostile_domination":"M_n >= 2^(n^2+1)/n, unbounded"}


def main():
    psi_cases=[]
    for s,R,N in [(1,32,32768),(4,64,65536),(QQ(729)/80,96,65536)]:
        value,meta=monotone_psi(s,R,N)
        meta["enclosure"]=enclosure(value);psi_cases.append(meta)
        assert value.lower()>0
    p1,_=monotone_psi(1,32,32768)
    normalizer=1-(-2*p1).exp()
    assert normalizer.lower()>0
    failures=[]
    for args in [(-1,1,4),(1,0,4),(1,1,0)]:
        try:monotone_psi(*args)
        except ValueError:failures.append(list(args))
        else:raise AssertionError("invalid Psi receiver admitted")
    report={"schema":"Theory366OperationalAnalyticCertificate-v1",
            "automatic_promotions":0,"native_analytic_theorem":False,
            "backend":"Sage10.9 RealIntervalField/ComplexIntervalField 160 bits",
            "Psi_cases":psi_cases,"a1_u2_exact_selection_normalizer":enclosure(normalizer),
            "metric":graph_global(QQ(1)/27,8),
            "finite_density":compact_gamma_box(1,1,QQ(1)/32,8,1),
            "entropy_control":entropy_mixture_controls(),
            "hard_rejected_Psi_inputs":failures}
    (HERE/"operational-certificate-v1.json").write_text(json.dumps(report,indent=2)+"\n")
    print("PASS: certified original Psi, positive exact selection normalizer, full global metric boxes, finite Gamma density/derivative and guarded noncommuting entropy shadow")


if __name__=="__main__":
    main()
