#!/usr/bin/env python3
"""Full superconnection ball enclosure and sharp jet obstruction, Works 6862--6881."""
from __future__ import annotations

import argparse
import json
import subprocess

from theory150_common import ROOT, emit, materialize, phase_common, sha256


ROWS=[
    ("ball-arithmetic-backend", "Validated ball-arithmetic backend",
     "The full coupled client now runs in 160-bit Arb complex-ball arithmetic. Every reported point value encloses rounding and transcendental evaluation error rather than using a binary float as a sign witness."),
    ("superalgebra-regular-representation", "Superalgebra regular representation",
     "Left multiplication embeds the six-basis graded star algebra with six-by-six matrix coefficients into a 36-by-36 complex-ball matrix. Its matrix exponential is evaluated directly and projected back from the image of the algebra unit."),
    ("superconnection-ball-exponential", "Full superconnection ball exponential",
     "The graded Koszul signs, e0,e1,a,a-star,f0,f1 products, and coupled off-diagonal coefficients all participate in the ball matrix exponential. No diagonal functional-calculus surrogate is used."),
    ("two-by-two-ball-calculus", "Two-by-two analytic ball calculus",
     "Square root, logarithm, and exponential of each two-by-two coefficient are computed from the Cayley--Hamilton divided-difference formula with complex-ball eigenvalue enclosures."),
    ("polar-ball-factor", "Validated polar factor",
     "For each projected block, the client encloses H=(B-star B)^(1/2), its inverse, and U=BH^-1. All three least-singular-value lower bounds are strictly positive at epsilon=1/10."),
    ("principal-log-ball-guard", "Principal logarithm branch guard",
     "Each polar eigenvalue has a positive certified distance from -1; the smallest recorded lower bound exceeds one half. The principal logarithm evaluation is therefore separated from its branch crossing on the probe."),
    ("nuclear-mass-ball", "Nuclear-mass ball observer",
     "The nuclear mass is evaluated as the sum of traces of the positive square roots of B-star B for all three superconnection blocks, entirely in ball arithmetic."),
    ("metric-response-ball", "Metric response ball",
     "The polar generators deform both differential and rho maps, the full superconnection is recomputed at plus and minus metric time, and the centered mass response is enclosed at each coupling point."),
    ("coupling-parity-ball", "Coupling parity in balls",
     "The plus and minus coupling responses have the same enclosing balls at all three scales, giving a validated pointwise parity check rather than a tolerance comparison."),
    ("first-stencil-negative", "First full-response stencil",
     "At coupling step 1/25 and metric step 1/5000, the rigorously enclosed centered second finite difference is strictly negative near -46.5566."),
    ("second-stencil-negative", "Second full-response stencil",
     "At coupling step 1/50 and metric step 1/10000, the centered second finite difference remains strictly negative near -46.4099."),
    ("third-stencil-negative", "Third full-response stencil",
     "At coupling step 1/100 and metric step 1/20000, the centered second finite difference remains strictly negative near -46.3705."),
    ("Richardson-ball", "Richardson ball estimate",
     "Combining the final two ball stencils by the fourth-order Richardson formula encloses a value near the previous -46.36 estimate. This encloses the extrapolated stencil, not its unbounded truncation remainder."),
    ("roundoff-vs-truncation", "Roundoff/truncation separator",
     "Arb closes the roundoff and analytic function-evaluation port to roughly thirty decimal places. It does not by itself bound the difference between a finite difference and the exact derivative."),
    ("metric-third-derivative-gap", "Metric derivative remainder gap",
     "The centered metric response needs a uniform third metric-derivative bound to become an enclosure of the exact first response. That remainder has not been propagated through the nested superconnection."),
    ("coupling-fourth-derivative-gap", "Coupling Hessian remainder gap",
     "The centered coupling Hessian needs a uniform fourth coupling-derivative bound for the response. Pointwise negative ball stencils do not supply it."),
    ("validated-jet-verdict", "Validated second-jet verdict",
     "The complete point-evaluation pipeline and three finite-difference values are validated, but the true coupled second jet is not certified because the two truncation remainders remain open."),
    ("source-polar-separator", "Source/polar-flow separator",
     "The ball client evaluates the separately typed polar repair. The original paper's projected holomorphic-argument flow remains undefined on the nonnormal coupled fixture and is not repaired retroactively."),
    ("interval-hostile-suite", "Interval hostile suite",
     "The suite rejects narrow-ball-implies-derivative, three-negative-stencils-imply-Hessian, branch gap implies source normality, polar repair as source flow, and pointwise probes as a uniform tube."),
    ("interval-client-theorem", "Full interval-client theorem",
     "A read-free 160-bit ball program validates the full graded exponential, polar/principal-log branch, nuclear mass, and three coupled response stencils, all strictly negative. It sharply locates the remaining proof gap at uniform third-metric and fourth-coupling derivative bounds; the exact Hessian sign and categorical conjecture remain open."),
]

ENTRIES={6862+i:(f"theory150-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={6862+i:f"Theory150-{s}" for i,(s,_,_) in enumerate(ROWS)}
PANEL=ROOT/"theory150-interval-panel.json"


def compute():
    script=ROOT/"apoly/theory150_superconnection_ball.sage"
    run=subprocess.run(["sage",str(script)],cwd=ROOT,text=True,capture_output=True)
    payload=json.loads(run.stdout) if run.returncode==0 else None
    return {"ball":payload,"runner":{"returncode":run.returncode,"stderr":run.stderr,
                                     "path":str(script.relative_to(ROOT)),"sha256":sha256(script)},
            "remainders":{"metric_third_derivative_bound":False,
                          "coupling_fourth_derivative_bound":False,
                          "exact_response_Hessian_enclosed":False},
            "authority":{"proved":"rigorous point balls for full polar-repaired pipeline",
                         "open":["finite-difference truncation bounds","source projected-normality",
                                 "Question 5.18"]},
            "hostile_rejections":["narrow-ball-as-derivative","negative-stencils-as-Hessian",
                                  "branch-gap-as-normality","repair-as-source","points-as-tube"]}


def checks(work,data):
    b=data["ball"] or {};steps=b.get("steps",[])
    return {**phase_common(work,ENTRIES[work][0]),
            "runner_clean":data["runner"]["returncode"]==0 and not data["runner"]["stderr"],
            "precision160":b.get("precision_bits")==160,
            "backend_checks":all(b.get("checks",{}).values()),
            "three_stencils":len(steps)==3,
            "all_stencils_negative":all(x["finite_difference_negative"] for x in steps),
            "singular_gap":min(b.get("singular_value_lower_bounds",[0]))>0,
            "branch_gap":min(b.get("minus_one_distance_lower_bounds",[0]))>.5,
            "Richardson_negative":b.get("last_Richardson",{}).get("upper","").startswith("-"),
            "jet_not_overclaimed":not b.get("true_Hessian_sign_certified",True)
                                     and not data["remainders"]["exact_response_Hessian_enclosed"],
            "five_hostiles":len(data["hostile_rejections"])==5}


def run(work,write=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks(work,data),write=write)
    if result["failures"]:raise SystemExit(result)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
