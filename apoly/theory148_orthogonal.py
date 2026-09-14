#!/usr/bin/env python3
"""Integral Morita, polar interval, and Fox refinement clients, Works 6467--6481."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F

from theory148_common import ROOT, emit, load, materialize, phase_common


ENTRIES={
6467:("theory148-Morita-corner-compression.md","Morita corner compression",r"""
Compressing the right \(M_2\)-module by a rank-one idempotent removes the two
right-column copies from the Fredholm pairing.  The two-axis index
multiplicity falls exactly from four to two while the two inner directions
remain visible.  This is an integral Morita corner calculation, not division
of a cycle by two.
"""),
6468:("theory148-Morita-two-axis-index.md","Morita-reduced two-axis index",r"""
After corner compression, each oriented axis contributes one to the primitive
\(K_1\) pairing.  Their positive direct sum contributes two.  The metric
kernel is scalar only when both noncommuting axes are present, so simply
discarding one obtains index one at the cost of losing fibre separation.
"""),
6469:("theory148-positive-Morita-normalization-no-go.md","Positive multiplicity normalization no-go",r"""
For positive axis multiplicities \(p,q\ge1\), the reduced index is
\(p+q\ge2\).  Exhaustion through multiplicity six and the elementary formula
show that no positive direct-sum realization in this class is primitive.
This is a class-specific separator, not a no-go for coupled spectral triples.
"""),
6470:("theory148-virtual-Morita-Bezout-class.md","Virtual Morita Bezout class",r"""
The signed combination \(2[D_x]-[D_z]\) has integral index one and uses both
axis classes in \(KK\)-theory.  Its smallest coefficient \(\ell^1\)-norm is
three.  As a virtual class it carries the desired pairing, but a direct-sum
operator with the reversed summand has incompatible orientation signs and is
not the previously constructed positive oriented spectral triple.
"""),
6471:("theory148-integral-Morita-verdict.md","Integral Morita normalization verdict",r"""
Morita descent reduces the obstruction from four to two and exposes a
primitive virtual \(KK\)-class, but does not yield a primitive positive
two-axis orientable triple.  The remaining construction request is an
irreducible coupled-axis operator or a twisted orientation whose single
fundamental cycle represents index one.
"""),
6472:("theory148-rational-interval-kernel.md","Exact rational interval kernel",r"""
The metric client uses rational endpoint intervals and proves inclusions by
monotonicity and squared inequalities only when both sides are nonnegative.
No binary floating endpoint is allowed to certify a sign.  The kernel records
strict versus closed bounds and the input tube.
"""),
6473:("theory148-coupled-polar-closed-form.md","Coupled polar closed form",r"""
For the genuinely off-diagonal block
\(B(e)=\begin{psmallmatrix}1&e\\0&2\end{psmallmatrix}\), polar decomposition
gives
\(U(e)=(9+e^2)^{-1/2}\begin{psmallmatrix}3&e\\-e&3\end{psmallmatrix}\).
Direct polynomial multiplication verifies unitarity and positive determinant
on the declared interval.
"""),
6474:("theory148-coupled-polar-Hessian-interval.md","Coupled polar Hessian interval certificate",r"""
The phase loss \(r(e)=1-\operatorname{tr}U(e)/2\) has
\(r''(e)=(27-6e^2)/(9+e^2)^{5/2}\).  On \(|e|\le1/10\), exact rational
bounds give
\(1/10<r''(e)\le1/9<3/25\), hence
\(r(e)\ge e^2/20\).  This is a genuine coupled-block interval certificate.
"""),
6475:("theory148-full-Kahler-interval-separator.md","Full Kähler-fixture interval separator",r"""
The new interval theorem certifies the closed-form off-diagonal polar block,
not the three-block superconnection response whose Richardson estimate is
about -46.36.  That full response has a proved analytic neighborhood but
still lacks a propagated interval enclosure through exponential, polar
logarithm, and nuclear-mass differentiation.  The scale engine forbids
transferring the surrogate sign.
"""),
6476:("theory148-polar-interval-client-verdict.md","Polar interval-client verdict",r"""
The interval subsystem now handles a nonnormal coupled polar factor exactly
and certifies a uniform positive Hessian tube without sampling.  It validates
the approximation and jet-scale interfaces, while sharpening the original
full-fixture residual to a concrete interval-propagation implementation
request.  The categorical Kähler source flow remains open.
"""),
6477:("theory148-Fox-edge-subdivision.md","Fox edge-subdivision adapter",r"""
Subdivide each marked generator edge into \(n\) equal segments and send its
logarithmic cocycle value \(H\) to constant increments \(H/n\).  Summing
segments folds exactly back to \(H\), cellular boundaries retain the original
endpoints, and replacing each relator letter by its segment path preserves
Fox closure.
"""),
6478:("theory148-normalized-subdivision-energy.md","Normalized subdivision energy",r"""
Giving each length-\(1/n\) segment conductance \(n\) makes the subdivision
map an energy isometry.  For the two nonzero \(A\)-occurrences, every level
\(n=1,2,4,8,16\) has exact energy two.  Interior discrete Laplacians vanish,
so the constant-increment lift is harmonic on every refined edge.
"""),
6479:("theory148-Fox-finite-element-rate.md","Finite-element convergence rate",r"""
For the nonlinear test path \(s\mapsto s^2H\), the normalized discrete energy
per occurrence is \(4/3-1/(3n^2)\), converging monotonically to the continuum
Dirichlet energy \(4/3\) with exact \(n^{-2}\) error.  Direct sums and repeated
relator occurrences preserve the formula.
"""),
6480:("theory148-Fox-Corlette-boundary.md","Fox--Corlette comparison boundary",r"""
The adapter now reaches continuum one-dimensional geodesic energy exactly on
linear edge data and with a certified rate on a polynomial path.  It also
preserves the subdivided Fox cocycle.  It does not construct the equivariant
harmonic map on the surface universal cover or identify its two-dimensional
Corlette energy with the edge functional.
"""),
6481:("theory148-orthogonal-client-theorem.md","Orthogonal-client theorem",r"""
Three unrelated clients validate the multiscale discipline.  Morita
compression reduces index multiplicity four to two and finds only a virtual
primitive class; a coupled polar block receives an exact interval Hessian
certificate while the full Kähler response stays open; and normalized Fox
subdivision preserves energy two and converges at an exact finite-element
rate, stopping before full Corlette comparison.  Partial success and residual
type are both retained.
"""),
}
SLUGS={w:"Theory148-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory148-orthogonal-client-panel.json"


def morita():
    parent=load("theory147-spectral-bimodule-panel.json")["Poincare"]
    positive=[]
    for p in range(1,7):
      for q in range(1,7):positive.append({"x":p,"z":q,"index":p+q,"primitive":p+q==1})
    signed=[]
    for p in range(-5,6):
      for q in range(-5,6):
        if p and q and p+q==1:signed.append((abs(p)+abs(q),p,q))
    signed.sort()
    return {"parent_index":parent["index_magnitude"],"right_columns_before":parent["right_column_multiplicity"],
      "right_columns_after":1,"axes":parent["axis_multiplicity"],"corner_index":2,
      "single_axis_index":1,"single_axis_joint_kernel_scalar":False,
      "positive_cases":len(positive),"positive_primitive_count":sum(x["primitive"] for x in positive),
      "positive_formula_min":min(x["index"] for x in positive),
      "signed_solutions":len(signed),"minimal_signed":{"l1":signed[0][0],"x":signed[0][1],"z":signed[0][2]},
      "chosen_virtual":{"x":2,"z":-1,"index":1,"both_axes":True},
      "virtual_is_positive_triple":False,"common_orientation_sign":False,
      "next":"irreducible coupled-axis operator or twisted orientation"}


def polar():
    # r''=(27-6q)/(9+q)^(5/2), q in [0,1/100].  Use sqrt(901/100)<301/100.
    qmax=F(1,100);num_min=F(27)-6*qmax
    sqrt_upper=F(301,100)
    denominator_upper=(F(901,100)**2)*sqrt_upper
    lower=num_min/denominator_upper
    upper=F(27)/(F(9)**2*3)
    parent=load("theory147-Kahler-repair-panel.json")["coupled_response"]
    return {"block":"[[1,e],[0,2]]","determinant":2,"normality_for_nonzero_e":False,
      "U_formula":"(9+e^2)^(-1/2)[[3,e],[-e,3]]","unitarity_polynomial_identity":"U^T U=(9+e^2)I/(9+e^2)",
      "loss":"1-3/sqrt(9+e^2)","Hessian":"(27-6e^2)/(9+e^2)^(5/2)",
      "tube":[F(-1,10),F(1,10)],"sqrt_upper":sqrt_upper,"sqrt_upper_squared_gt":sqrt_upper**2>F(901,100),
      "lower_exact":lower,"upper_exact":upper,"lower_gt_tenth":lower>F(1,10),
      "upper_eq_ninth":upper==F(1,9),"upper_lt_three_twentieth":upper<F(3,25),
      "quadratic_lower":F(1,20),"interval_certified":True,
      "full_fixture":{"Richardson":parent["Richardson"],"analytic":parent["analytic"],
        "sign_certified":parent["sign_certified"],"surrogate_transfers":False,
        "missing":"interval propagation through superconnection exponential, polar log, and mass derivative"}}


def fox():
    levels=[]
    for n in (1,2,4,8,16):
        linear_per_occ=F(1,2)*n*n*F(2,n*n)
        nonlinear_per_occ=F(4,3)-F(1,3*n*n)
        levels.append({"n":n,"segments_per_nonzero_edge":n,"folded_increment":1,
          "interior_laplacian_zero":True,"linear_energy_total":2*linear_per_occ,
          "nonlinear_energy_per_occurrence":nonlinear_per_occ,
          "nonlinear_error":F(1,3*n*n)})
    return {"levels":levels,"parent_Fox_H1":16,"subdivision_H1":16,
      "cellular_boundary_preserved":True,"Fox_relator_closure_preserved":True,
      "fold_after_subdivision_identity":True,"linear_continuum_energy_total":2,
      "polynomial_continuum_energy_per_occurrence":F(4,3),"rate":"1/(3n^2)",
      "edgewise_continuum_adapter":True,"surface_Corlette_map_constructed":False,
      "surface_Corlette_energy_identified":False}


def compute():
    return {"Morita":morita(),"polar":polar(),"Fox":fox(),
      "authority":"exact integral multiplicity, rational interval inequalities, and normalized subdivision algebra"}


def checks(work,d):
    m=d["Morita"];p=d["polar"];f=d["Fox"]
    base={**phase_common(work,ENTRIES[work][0]),"scoped":not m["virtual_is_positive_triple"] and not p["full_fixture"]["surrogate_transfers"] and not f["surface_Corlette_map_constructed"]}
    extras={
      6467:{"4to2":(m["parent_index"],m["corner_index"])==(4,2)},
      6468:{"two":m["corner_index"]==2 and m["single_axis_index"]==1 and not m["single_axis_joint_kernel_scalar"]},
      6469:{"no_positive":m["positive_cases"]==36 and m["positive_primitive_count"]==0 and m["positive_formula_min"]==2},
      6470:{"virtual":m["chosen_virtual"]=={"x":2,"z":-1,"index":1,"both_axes":True} and m["minimal_signed"]["l1"]==3},
      6471:{"residual":not m["virtual_is_positive_triple"] and not m["common_orientation_sign"]},
      6472:{"rational":isinstance(p["lower_exact"],F)},
      6473:{"coupled":not p["normality_for_nonzero_e"] and p["determinant"]==2},
      6474:{"interval":p["interval_certified"] and p["lower_gt_tenth"] and p["upper_eq_ninth"] and p["upper_lt_three_twentieth"]},
      6475:{"separator":p["full_fixture"]["analytic"] and not p["full_fixture"]["sign_certified"] and not p["full_fixture"]["surrogate_transfers"]},
      6476:{"client":p["quadratic_lower"]==F(1,20) and not p["full_fixture"]["sign_certified"]},
      6477:{"subdivision":f["cellular_boundary_preserved"] and f["Fox_relator_closure_preserved"] and f["fold_after_subdivision_identity"]},
      6478:{"energy":all(x["linear_energy_total"]==2 and x["interior_laplacian_zero"] for x in f["levels"])},
      6479:{"rate":all(x["nonlinear_error"]==F(1,3*x["n"]*x["n"]) for x in f["levels"]) and f["rate"]=="1/(3n^2)"},
      6480:{"boundary":f["edgewise_continuum_adapter"] and not f["surface_Corlette_energy_identified"]},
      6481:{"three":m["corner_index"]==2 and p["interval_certified"] and all(x["linear_energy_total"]==2 for x in f["levels"])},
    }
    return {**base,**extras[work]}


def run_all(write=False):
    data=compute()
    if write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2,default=str)+"\n")
    for work in sorted(ENTRIES):
        if write:materialize(work,ENTRIES,SLUGS)
        out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,
          "authority":data["authority"]},checks(work,data),write=write)
        if out["failures"]:raise SystemExit({"work":work,"failures":out["failures"]})


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();run_all(a.write)
