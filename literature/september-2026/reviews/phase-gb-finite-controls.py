"""Finite guard fixtures only; no Bliss-Moser theorem certification."""
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
from math import exp, log

rows = []
def check(name, predicate, detail):
    assert predicate, name
    rows.append({"name": name, "passed": True, "detail": detail})

# Endpoint trace forces a derivative-error lower bound by Cauchy-Schwarz.
check("one-endpoint-class-rejects-two-endpoint-approximation",
      F(1)**2 == 1,
      "u=t and v(0)=v(1)=0 give integral(w')=1, hence integral|w'|²>=1. This is a trace argument, not a numerical approximation.")

for eps in [F(1,100), F(1,10), F(1,2), F(1)]:
    ratio=(1+eps/2)/(1+eps)
    asserted=1-eps/2
    check("Moser-exponent-"+str(eps), ratio>asserted and ratio<1,
          {"actual":str(ratio),"incorrect_bound":str(asserted),"weaker_below_one":True})

for a in [F(1,5),F(1,3),F(2,3)]:
    for r in [10,100]:
        e=1+a/r
        reciprocal=1-a/r
        wrong=1+a/r
        check("normalization-inverse-"+str(a)+"-"+str(r),
              e*reciprocal==1-a*a/(r*r) and e*wrong==1+2*a/r+a*a/(r*r),
              "Formal first-order reciprocal has opposite sign; the numerical a is a fixture, not the source's log coefficient.")

# No logarithmic inequality is established merely from these samples.
for t in [4.,16.,256.]:
    p=t+log(t)
    check("retained-gap-"+str(t),
          0<t/p<1 and abs(1-t/p-log(t)/p)<1e-14,
          "Numerical sanity check of exact identity T/p=1-logT/p; not a uniform analytic bound.")

check("negative-c-finiteness-hostile", exp(-1*0.0)>exp(-1),
      "u(0)=0 already invalidates exp(cu²)<=exp(c) when c<0.")
check("negative-coefficient-rescaling-hostile",
      exp(-2*F(1,2))<exp(-2*F(1,4)),
      "Increasing u² need not increase exp((beta+c)u²) where beta+c<0.")

# Exact finite lower-bound arithmetic for a divergent transformed integrand:
# for 0<delta<1 and t>=5, t^(1-delta)>=1, so each unit interval
# supplies at least e>1. No numerical quadrature or fake finite cutoff.
for n in [10,20,100]:
    lower=n-5
    check("printed-majorant-divergence-prefix-"+str(n),
          lower>F(1,2),
          {"transformed_integrand":"e*t^(1-delta)","cutoff_t":n,
           "exact_coarse_lower":lower,"claimed_upper":"1/2",
           "claim_scope":"Each prefix already contradicts half bound; unbounded prefixes imply divergence by the displayed symbolic inequality."})

# A_delta gives no energy bound through rho0 when delta<rho0.
check("energy-domain-hostile", F(1,1000)<F(1,50),
      "An energy bound through delta is not a bound through a larger rho0; extending the interval needs an input.")

receipt={
 "schema":"SeptemberFiniteGuardControls-v1","phase":"PhaseGB",
 "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 "checks":rows,"automatic_promotions":0,"native_checker_calls":0,
 "scope":"Exact rational fixtures, displayed elementary trace/divergence arguments, and labelled numerical sanity checks only. No paper theorem, uniform concentration bound, global nonattainment or threshold certified."
}
print(json.dumps(receipt,indent=2))

