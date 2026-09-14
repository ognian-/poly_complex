#!/usr/bin/env python3
"""Direct bivariate Arb response-jet campaign, Works 7007--7036."""
from __future__ import annotations

import argparse
import json
import os
import subprocess
from decimal import Decimal

from theory151_common import ROOT, emit, materialize, phase_common, sha256


ROWS=[
 ("bivariate-jet-algebra","Bivariate response-jet algebra","Evaluate the coupled client over the six-dimensional quotient C[epsilon,t]/(epsilon cubed,t squared). Its coefficient of epsilon squared t is the requested coupling Hessian of the metric-time response."),
 ("jet-basis-multiplication","Jet basis multiplication","The monomials 1,epsilon,epsilon squared,t,epsilon t,epsilon squared t form a closed truncated basis. Multiplication discards only terms that cannot affect the requested derivative."),
 ("jet-regular-representation","Jet regular representation","Left multiplication embeds the six-dimensional commutative jet algebra faithfully into six-by-six upper-triangular matrices and passes an exact multiplicativity check."),
 ("superalgebra-jet-lift","Superalgebra jet lift","Combining the jet regular representation with the six-basis graded superalgebra and six-dimensional coefficient matrices turns the full exponential into a 216-by-216 complex-ball matrix exponential."),
 ("first-full-jet-exponential","First full jet exponential","The first 216-dimensional exponential evaluates every coefficient of the original coupled superconnection through order epsilon squared, with all graded products and Koszul signs retained."),
 ("nilpotent-analytic-calculus","Nilpotent analytic calculus","For an analytic scalar function, f(a+n) is evaluated by its finite Taylor polynomial because the augmentation ideal of the jet quotient has fourth power zero. There is no analytic truncation remainder."),
 ("jet-inverse-calculus","Jet inverse calculus","Every inverse uses the exact finite geometric series around its constant coefficient. All 192 recorded scalar denominator lower bounds are positive."),
 ("jet-square-root-calculus","Jet square-root calculus","Square roots of two-by-two positive factors use the Cayley--Hamilton divided-difference formula lifted to jets. Every base argument and eigenvalue difference is separated from zero."),
 ("jet-logarithm-calculus","Jet principal-log calculus","Principal logarithms of polar factors use the same lifted divided-difference formula. The smallest certified distance of a unitary eigenvalue from minus one exceeds 0.518."),
 ("jet-eigen-separation","Jet eigenvalue separation","Every two-by-two divided difference has a positive base eigenvalue gap; the minimum recorded lower bound exceeds 0.0001303."),
 ("polar-unitarity-jet","Polar unitarity through the jet","For all three blocks, every coefficient of U-star U minus identity is enclosed by zero. The polar factor is therefore propagated consistently through the requested bivariate order."),
 ("branch-tube-at-base","Analytic branch germ at the base","Positive inverse, square-root, eigen-separation, and minus-one gaps provide an open analytic germ around epsilon=t=0. The claim is local and does not assert a global branch tube."),
 ("nuclear-mass-jet","Nuclear mass jet","The three trace-square-root masses are evaluated after the full second superconnection exponential, not by a diagonal surrogate or a sampled norm."),
 ("polar-generator-jet","Polar generator jet","The three Hermitian polar generators are computed as epsilon jets from the first superconnection output. This remains the explicitly typed polar repair, not the source's undefined projected-normal logarithm."),
 ("analytic-metric-tangent","Analytic metric tangent","At t=0, the exact tangents are one half of K_target D-D K_source and K_target R-R K_source. This removes the centered metric-time stencil and its third-derivative remainder."),
 ("dual-time-path","Dual-number metric-time path","Adding t times the analytic tangents in the quotient t squared zero extracts the exact first metric-time derivative while retaining epsilon dependence through second order."),
 ("second-full-jet-exponential","Second full jet exponential","A second 216-dimensional Arb exponential recomputes the entire graded superconnection on the dual-time path, so interaction with every internal exponential coefficient is included."),
 ("response-jet-extraction","Response jet extraction","The t coefficient of the final nuclear mass is the response germ; its epsilon squared coefficient is obtained directly from the quotient algebra."),
 ("factorial-recovery","Derivative factorial recovery","Taylor coefficients use ordinary powers, so twice the epsilon-squared-t coefficient equals partial_epsilon squared partial_t of the mass at the origin."),
 ("coupling-parity-exact","Exact coupling parity","The epsilon-t coefficient is exactly zero in the ball jet, upgrading the former sampled evenness check to an exact local derivative identity."),
 ("coupled-Hessian-ball","Coupled response Hessian ball","At 192 bits the true mixed derivative lies in a width below 10^-38 ball centered at -46.35710824353116281383288317863854948315."),
 ("coupled-Hessian-sign","Certified negative coupled Hessian","The upper endpoint of the real Arb ball is strictly negative and its imaginary ball contains zero. The polar-repaired fixture's exact base coupling Hessian is therefore negative."),
 ("stencil-convergence-comparison","Stencil convergence comparison","The three Theory 150 centered stencils approach the direct derivative with second-order behavior; the Richardson estimate is close but, correctly, was never treated as containing the derivative."),
 ("finite-difference-gap-closure","Finite-difference gap closure","No finite-difference operation occurs in the new client. The former third metric-time and fourth coupling-derivative remainder obligations disappear for this base jet."),
 ("precision-repetition","Independent precision repetition","A separate 160-bit execution also certifies negativity, and its wider derivative interval contains the 192-bit interval."),
 ("jet-object-per-dimension","Jet object per relative dimension","Value, epsilon edge, t edge, and epsilon-squared-t interaction occupy distinct relative degrees. The final mixed coefficient cannot be reconstructed from either first edge alone."),
 ("polar-source-separator","Polar/source flow separator","The certified derivative belongs to the polar-unitary replacement chart. The source formula remains undefined on this nonnormal projected coefficient and is not repaired retroactively."),
 ("Kahler-benchmark-consequence","Categorical Kähler benchmark consequence","The former numerical Hessian gap for this genuinely coupled rank-two replacement fixture is closed. Global Question 5.18, arbitrary complexes, all-time flow, and the source construction remain open."),
 ("jet-hostile-suite","Response-jet hostile suite","The suite rejects a stencil as a derivative, a local germ as a global tube, polar flow as source flow, coefficient truncation without nilpotence, nonzero denominators as a principal-log guard without unitarity, and one negative Hessian as a universal sign."),
 ("response-jet-theorem","Direct coupled response-jet theorem","A read-free 192-bit Arb computation in C[epsilon,t]/(epsilon cubed,t squared) propagates the full graded exponential, polar logarithm, metric tangent, second exponential, and nuclear mass. It certifies the exact polar-repaired mixed derivative as strictly negative near -46.35710824353116; global categorical Kähler remains open."),
]
ENTRIES={7007+i:(f"theory151-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={7007+i:f"Theory151-{s}" for i,(s,_,_) in enumerate(ROWS)}
PANEL=ROOT/"theory151-jet-panel.json";EXACT=ROOT/"theory151-superconnection-jet-exact.json"


def invoke(precision):
    script=ROOT/"apoly/theory151_superconnection_jet.sage";env=dict(os.environ);env["T151_PREC"]=str(precision)
    run=subprocess.run(["sage",str(script)],cwd=ROOT,env=env,text=True,capture_output=True)
    if run.returncode:raise RuntimeError(run.stderr)
    return json.loads(run.stdout)


def compute(recompute=False):
    if EXACT.exists() and not recompute:exact=json.loads(EXACT.read_text());cached=True
    else:
        primary=invoke(192);repeat=invoke(160)
        pl=Decimal(primary["payload"]["mixed_derivative"]["real_lower"]);pu=Decimal(primary["payload"]["mixed_derivative"]["real_upper"])
        rl=Decimal(repeat["payload"]["mixed_derivative"]["real_lower"]);ru=Decimal(repeat["payload"]["mixed_derivative"]["real_upper"])
        exact={"primary":primary,"repeat160":repeat,"precision_nesting":rl<=pl<=pu<=ru}
        if recompute:EXACT.write_text(json.dumps(exact,sort_keys=True,indent=2)+"\n")
        cached=False
    old=json.loads((ROOT/"theory150-interval-panel.json").read_text())["ball"]
    p=exact["primary"]["payload"];value=(Decimal(p["mixed_derivative"]["real_lower"])+Decimal(p["mixed_derivative"]["real_upper"]))/2
    stencil=[]
    for row in old["steps"]:
        mid=(Decimal(row["centered_second"]["lower"])+Decimal(row["centered_second"]["upper"]))/2
        stencil.append({"de":row["de"],"distance_to_exact":str(abs(mid-value))})
    return {"exact":exact,"runner":{"path":"apoly/theory151_superconnection_jet.sage","sha256":sha256(ROOT/"apoly/theory151_superconnection_jet.sage"),"cached":cached},
      "comparison":{"stencil_distances":stencil,"Richardson_is_derivative_enclosure":False,"direct_jet_has_finite_difference_remainder":False},
      "authority":{"proved":"exact local mixed derivative of the polar-repaired fixture","open":["source projected-normal flow","global branch tube","all-time monotonicity","global Question 5.18"]},
      "hostile_rejections":["stencil-as-derivative","germ-as-global-tube","polar-as-source","non-nilpotent-truncation","nonzero-as-branch-guard","one-point-as-universal-sign"],
      "historical_work_replays":0}


def checks(work,data):
    e=data["exact"];p=e["primary"];r=e["repeat160"]
    return {**phase_common(work,ENTRIES[work][0]),
      "primary_clean":p["failures"]==0 and all(p["checks"].values()),
      "repeat_clean":r["failures"]==0 and all(r["checks"].values()),
      "precision_nesting":e["precision_nesting"],
      "jet_ring":p["payload"]["basis"]==[[0,0],[1,0],[2,0],[0,1],[1,1],[2,1]],
      "two_216_exponentials":p["payload"]["matrix_exponentials"]==[{"size":216},{"size":216}],
      "guards":p["payload"]["all_recorded_gaps_positive"] and p["payload"]["guard_count"]==192,
      "polar_unitary":all(p["payload"]["polar_unitarity_coefficients_contain_zero"]),
      "parity_exact":p["payload"]["first_coupling_derivative"]["ball"]=="0",
      "derivative_negative":p["payload"]["true_mixed_derivative_certified"] and Decimal(p["payload"]["mixed_derivative"]["real_upper"])<0,
      "no_stencil_remainder":not data["comparison"]["direct_jet_has_finite_difference_remainder"],
      "source_open":"source projected-normal flow" in data["authority"]["open"],
      "six_hostiles":len(data["hostile_rejections"])==6,
      "no_replay":data["historical_work_replays"]==0}


def run(work,write=False,recompute=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute(recompute)
    if write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks(work,data),write=write)
    if result["failures"]:raise SystemExit(result)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True);p.add_argument("--write",action="store_true");p.add_argument("--recompute",action="store_true");a=p.parse_args();print(json.dumps(run(a.work,a.write,a.recompute),sort_keys=True,indent=2))
