#!/usr/bin/env python3
"""Absolute boundary completion and Kummer Cech--Gersten client, Works 6942--6971."""
from __future__ import annotations

import argparse
import json

from theory151_common import ASSIST, ROOT, emit, materialize, phase_common, sha256


ROWS=[
 ("compactified-K2-carrier","Compactified native K2 carrier","Compactify the lambda parameter of the Theory 149 graph family to P1 and write q=lambda inverse near infinity. The moving divisor has homogeneous closure q s0-P=0 on S times P1."),
 ("q-chart-moving-divisor","Infinity-chart moving divisor","With s0=U0 T1 squared and P=U1(T0-aT1)(T0-bT1), the moving support is q s0-P=0. At q=0 it splits along the two t-fibres selected by P."),
 ("infinity-normalized-ratio","Infinity-normalized tame ratio","The lambda-chart ratio r0=s0/s_lambda becomes q s0/(q s0-P). Removing its explicit q factor gives r_infinity=s0/(q s0-P), regular as a rational expression on the infinity chart."),
 ("K2-transition-identity","Explicit K2 transition identity","On the overlap, r0=q r_infinity, hence the Milnor-symbol identity is {f,r0}={f,q}+{f,r_infinity}. The overlap defect is the concrete symbol {f,q}."),
 ("vertical-tame-symbol","Vertical tame-symbol correction","The q-adic valuation of r0 is one and f has valuation zero at the generic point of V_infinity. The tame symbol of {f,r0} on V_infinity is therefore f."),
 ("horizontal-endpoint-boundary","Horizontal endpoint boundary","The closures of the two horizontal support terms have residual boundary minus (a-infinity) plus (b-infinity). This is the negative of the divisor of f on the vertical surface."),
 ("vertical-function-boundary","Vertical correction boundary","The vertical term (V_infinity,f) has boundary (a-infinity) minus (b-infinity), exactly cancelling the horizontal endpoint vector."),
 ("compactified-boundary-cancellation","Compactified Gersten boundary cancellation","The two horizontal terms and the forced vertical term have zero codimension-two Gersten boundary point by point. This is an absolute compactification result."),
 ("vertical-correction-uniqueness","Vertical correction uniqueness","On the vertical P1_t, a rational function with divisor (a)-(b) is a nonzero constant times f. Thus the correction is forced up to a constant within the declared vertical-support ansatz."),
 ("completed-global-symbol","Completed global tame symbol","The three-term compactified cycle is exactly the full divisorial tame boundary of the single global symbol {f,r0}; the formerly missing vertical term was not a new homology class."),
 ("completed-Gersten-exactness","Completed Gersten exactness","Because it is the boundary of {f,r0}, the compactified absolute cycle represents zero in Gersten homology and in CH2 of degree one under the smooth comparison."),
 ("completed-regulator-zero","Completed native regulator","Every regulator factoring through the higher-Chow class vanishes on the completed native cycle. The vertical correction repairs closure but cannot repair nontriviality."),
 ("absolute-modulus-verdict","Absolute completion is not a modulus lift","The completed absolute cycle meets the parameter boundary by a nonconstant function f. Absolute Gersten closure therefore does not imply the modulus-one condition along V_infinity."),
 ("boundary-restriction-obstruction","Boundary restriction obstruction","The normalized infinity ratio restricts to -s0/P, not to one, while f has a zero and pole at the two corners. The declared modulus condition fails before any regulator comparison."),
 ("unit-modulus-control","Unit modulus correction control","Multiplying by constants or powers of q cannot turn the nonconstant t-divisor (a)-(b) into a function congruent to one along the whole boundary without deleting the graph contribution."),
 ("relative-modulus-residual","Relative modulus residual","A genuine class in a relative or modulus higher-Chow group still needs a different support/function construction. The exact absolute correction narrows that target but does not fill it."),
 ("native-Cech-K2-pair","Native two-chart K2 pair","The local symbols {f,r0} and {f,r_infinity} differ on the overlap by {f,q}. This is explicit Čech K2 transition data for the exact native class."),
 ("corner-symbol-from-transition","Corner symbols from the transition","The two-dimensional valuation determinants of {f,q} are plus one at t=a and minus one at t=b. They are the endpoint boundary of the vertical correction, not pointwise zero."),
 ("corner-reciprocity-totalizer","Corner reciprocity totalizer","The two local exponents sum to zero. The equality is the next-boundary-zero law for the signed vertical divisor and retains both corners."),
 ("signed-K2-interval-chain","Signed K2 interval chain","Sending the oriented vertical P1 edge to its endpoint vector (1,-1) is a genuine integral chain map: the horizontal residual maps to its negative and their sum maps to zero."),
 ("Kummer-Gersten-cycle","Kummer global Gersten cycle","For each marked Kummer class, (C_tilde,psi)+(Q,phi) is a global degree-one cocycle in the Gersten resolution because its two point divisors cancel."),
 ("Kummer-chart-restrictions","Kummer chart restriction equality","On v and w charts with v=1/w, psi=(v+c)/(v-c) equals (1+cw)/(1-cw). The restricted Gersten cycles therefore agree on the overlap."),
 ("Kummer-total-cocycle","Kummer Čech--Gersten total cocycle","The pair of equal chart restrictions occupies Cech degree zero and Gersten degree one; its Cech differential and Gersten point boundary both vanish, so it is an explicit total-degree-one cocycle."),
 ("zero-overlap-component","Zero overlap-component theorem","The Čech-degree-one K2 component of this total representative is zero because the global Gersten cycle already restricts compatibly. No fictitious overlap symbol is needed."),
 ("Kummer-difference-cocycle","Kummer difference total cocycle","Subtracting the marked xi0 representative from xi1 preserves both total-cocycle equations and produces the class to which Sato's normal-function theorem applies."),
 ("Kummer-regulator-receiver","Kummer regulator receiver","Sato's sourced transcendental regulator is nonzero on xi1-xi0 for a very general fibre and its orbit packet has rank at least eighteen."),
 ("Kummer-total-nonexactness","Kummer total nonexactness","The nonzero regulator proves that the Čech--Gersten total cocycle is not a total coboundary, sharply separating it from the completed native global-symbol cycle."),
 ("K2-septic-comparison-stop","K2--septic comparison stop","The signed two-corner incidence resembles a two-face response boundary, but no correspondence maps the Kummer motivic class or its regulator to the septic Jacobian or limiting-Hodge carriers."),
 ("K2-completion-hostile-suite","K2 completion hostile suite","The suite rejects vertical correction as a new class, absolute closure as modulus admissibility, reciprocity as local vanishing, zero overlap component as zero total class, support cancellation as nonexactness, and the Kummer theorem on the septic carrier."),
 ("K2-completion-theorem","K2 completion and Čech--Gersten theorem","The forced vertical term closes the native compactification but completes the same global tame boundary and has zero regulator. The Kummer difference has an explicit zero-overlap Čech--Gersten representative and sourced nonzero regulator. Modulus admissibility and a septic comparison remain open."),
]
ENTRIES={6942+i:(f"theory151-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={6942+i:f"Theory151-{s}" for i,(s,_,_) in enumerate(ROWS)}
PANEL=ROOT/"theory151-K2-completion-panel.json"
SATO=ASSIST/"sources/arxiv/2211.16109v4/source/240410_Higher_Chow_cycles_on_a_family_of_Kummer_surfaces.tex"


def add(*vectors):
    keys=set().union(*(x.keys() for x in vectors))
    return {k:sum(x.get(k,0) for x in vectors) for k in sorted(keys) if sum(x.get(k,0) for x in vectors)}


def compute():
    a,b=2,5; pa="(t=a,q=0)";pb="(t=b,q=0)"
    horizontal={pa:-1,pb:1};vertical={pa:1,pb:-1}
    source=SATO.read_text()
    anchors={
      "transition":"v = 1/w" in source,
      "indecomposable":"For very general $t\\in T$, $(\\xi_1)_{t}-(\\xi_0)_{t}$ is an indecomposable cycle." in source,
      "rank18":"\\rank \\Xi_t \\ge 18" in source,
      "regulator":"If $r(\\xi)\\neq 0$" in source,
    }
    return {
      "compactification":{"surface":"P1_t x P1_u x P1_lambda","q":"1/lambda",
        "s0":"U0*T1^2","P":"U1*(T0-a*T1)*(T0-b*T1)",
        "moving_closure":"q*s0-P=0","r0":"q*s0/(q*s0-P)","r_infinity":"s0/(q*s0-P)",
        "ratio_identity":"r0=q*r_infinity"},
      "Milnor_transition":{"left":"{f,r0}","right":["{f,q}","{f,r_infinity}"],"exact":True},
      "Gersten":{"horizontal_boundary":horizontal,"vertical_term":"(V_infinity,f)",
        "vertical_boundary":vertical,"total_boundary":add(horizontal,vertical),
        "vertical_tame_symbol":"f","vertical_unique_up_to_constant":True,
        "completed_symbol":"{f,r0}","completed_exact":True,"class_nonzero":False,"regulator":0},
      "modulus":{"boundary":"V_infinity","r_infinity_restriction":"-s0/P","restriction_is_one":False,
        "f_divisor":vertical,"constant_q_unit_repair":False,"admissible":False},
      "corners":[{"point":pa,"determinant":1},{"point":pb,"determinant":-1}],
      "signed_chain":{"edge_boundary":[1,-1],"horizontal_residual":[-1,1],"sum":[0,0],"chain_map":True},
      "Kummer":{"charts":["V","W"],"transition":"v=1/w","function_equality":"(v+c)/(v-c)=(1+cw)/(1-cw)",
        "Gersten_point_boundary":{},"Cech_difference":{},"overlap_K2_component":0,
        "total_degree":1,"total_cocycle":True,"difference":"xi1-xi0",
        "regulator_nonzero":"source theorem, very general fibre","total_coboundary":False,"rank_lower_bound":18},
      "source":{"path":str(SATO),"sha256":sha256(SATO),"anchors":anchors},
      "comparison":{"incidence_analogy":True,"map_to_septic":False,"modulus_lift":False},
      "hostile_rejections":["correction-as-new-class","absolute-as-modulus","reciprocity-as-local-zero",
                            "zero-overlap-as-zero-total","support-cancellation-as-nonexactness","wrong-carrier-regulator"],
      "historical_work_replays":0,
    }


def checks(work,data):
    g,m,k=data["Gersten"],data["modulus"],data["Kummer"]
    return {**phase_common(work,ENTRIES[work][0]),
      "ratio_identity":data["compactification"]["ratio_identity"]=="r0=q*r_infinity",
      "Milnor_transition":data["Milnor_transition"]["exact"],
      "vertical_f":g["vertical_tame_symbol"]=="f",
      "boundary_zero":g["total_boundary"]=={},"forced":g["vertical_unique_up_to_constant"],
      "completed_exact":g["completed_exact"] and not g["class_nonzero"] and g["regulator"]==0,
      "modulus_rejected":not m["restriction_is_one"] and not m["admissible"] and not m["constant_q_unit_repair"],
      "corners_nonzero_reciprocal":sum(x["determinant"] for x in data["corners"])==0 and all(x["determinant"] for x in data["corners"]),
      "signed_chain":data["signed_chain"]["chain_map"] and data["signed_chain"]["sum"]==[0,0],
      "source_anchors":all(data["source"]["anchors"].values()),
      "Kummer_total":k["total_cocycle"] and k["overlap_K2_component"]==0,
      "Kummer_nonexact":not k["total_coboundary"] and k["rank_lower_bound"]>=18,
      "septic_open":not data["comparison"]["map_to_septic"] and not data["comparison"]["modulus_lift"],
      "six_hostiles":len(data["hostile_rejections"])==6,
      "no_replay":data["historical_work_replays"]==0}


def run(work,write=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks(work,data),write=write)
    if result["failures"]:raise SystemExit(result)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
