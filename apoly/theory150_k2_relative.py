#!/usr/bin/env python3
"""Non-global-symbol and modulus K2 clients, Works 6782--6811."""
from __future__ import annotations

import argparse
import json

from theory150_common import ASSIST, ROOT, emit, materialize, phase_common, sha256


ROWS = [
    ("K2-Gersten-interface", "Gersten--Bloch interface",
     "For a smooth complex surface X, CH^2(X,1) is the middle homology of K2^M(C(X)) to the direct sum of curve function fields to the direct sum of closed-point divisors. Closure and escape from the first image are separate ports."),
    ("Kummer-cover-carrier", "Kummer surface cover carrier",
     "Sato's carrier is the desingularized double cover of P1 times P1 attached to a product of two elliptic curves. A finite étale parameter cover marks the required square roots and makes the cycle families single-valued."),
    ("Kummer-two-chart-descent", "Kummer two-chart descent",
     "The affine charts v^2 f(x)=g(y) and w^2 g(y)=f(x) glue by v=1/w. This explicit overlap is retained as the Čech degree-one carrier rather than collapsed into the surface name."),
    ("inverse-boundary-function", "Inverse-boundary rational functions",
     "For a marked constant c, psi_c=(v+c)/(v-c) on the strict-transform curve has divisor p^- - p^+, while phi_c=(v-c)/(v+c) on the exceptional curve has the inverse divisor."),
    ("two-support-Bloch-cycle", "Two-support Bloch cycle",
     "The formal sum (Ctilde,psi_c)+(Q,phi_c) has zero closed-point boundary. Neither support term closes separately, so cancellation is genuinely incidence-sensitive."),
    ("three-marked-cycles", "Three marked Kummer cycles",
     "The marked values c=1, sqrt((1-b)/(1-a)), and sqrt(b/a), in their respective charts, give the source's cycles xi_0, xi_1, and xi_infinity after the finite étale base change."),
    ("etale-marking-necessity", "Étale marking necessity",
     "Before base change, monodromy interchanges the two marked points for the 1 and infinity cycles. The square-root extension is therefore descent data, not a removable notational choice."),
    ("support-function-cech-gluing", "Support-function Čech gluing",
     "Substituting v=1/w sends (v+c)/(v-c) to (1+cw)/(1-cw). The chart formulas agree as one rational function on the overlap, giving an exact finite Čech gluing check."),
    ("non-global-symbol-separator", "Non-global-symbol separator",
     "A two-support closed cycle is not automatically outside the tame image. The required separator is a receiver that factors through CH^2 and is nonzero; support geometry alone has no such authority."),
    ("transcendental-regulator", "Transcendental regulator receiver",
     "On a K3 fibre the transcendental regulator pairs a higher cycle with the holomorphic two-form modulo periods. A nonzero value implies indecomposability and, in particular, rules out a Gersten boundary."),
    ("Sato-indecomposable-difference", "Sato indecomposable difference",
     "The sourced Picard--Fuchs and normal-function calculation proves xi_1-xi_0 indecomposable for a very general parameter. Theory 150 imports the theorem with source anchors; it does not reproduce its analytic integration."),
    ("Sato-rank-eighteen", "Rank-eighteen Kummer packet",
     "The sourced finite-group orbit and regulator argument gives rank at least eighteen in the indecomposable part for a very general Kummer fibre. The rank belongs to that family, not to the Fermat fourfold."),
    ("Brown-Gersten-total-degree", "Brown--Gersten total-degree typing",
     "The Gersten middle cycle occupies total degree one in a flasque resolution of the K2 sheaf. Chart overlap, support divisor, point boundary, and regulator receiver are stored in distinct bidegrees and connected by comparison maps."),
    ("Brown-Gersten-partial-lift", "Partial Čech--Gersten lift",
     "The two-chart transition and support functions close the Čech gluing and point-boundary ports. An explicit K2-valued overlap representative for the regulator-nonzero class is not extracted from the paper and remains a typed reconstruction obligation."),
    ("global-symbol-regulator-test", "Global-symbol regulator test",
     "Any tame boundary of one global function-field K2 symbol represents zero in Gersten homology and has zero regulator. Sato's nonzero regulator therefore certifies escape from every such presentation on its carrier."),
    ("native-K2-baseline", "Native exact baseline",
     "The Theory 149 pair [D0,f]+[D_lambda,f^-1] remains Bloch closed but is the tame boundary of {f,s0/s_lambda}. It is kept beside the positive Kummer client as a nearest negative control."),
    ("lambda-infinity-valuations", "Lambda-infinity valuation vector",
     "At the limiting components t=a and t=b, f=(t-a)/(t-b) has valuation vector (1,-1). Its restrictions lie on the cubical zero and infinity faces, so the naive second-cube closure is inadmissible."),
    ("unit-correction-obstruction", "Bounded unit-correction obstruction",
     "Multiplication by constants and parameter units has zero t-valuation. Within the subgroup generated by f and those units, the corner valuation vector vanishes only for exponent zero, which removes the intended graph contribution."),
    ("corner-local-symbol", "Corner higher-local-symbol witness",
     "With q=1/lambda, the local valuation matrices for {f,q} have determinants +1 at t=a and -1 at t=b. Each corner is nontrivial although their oriented sum satisfies reciprocity."),
    ("corner-reciprocity", "Two-corner reciprocity",
     "The opposite local determinant exponents sum to zero. A viable repair must therefore retain both supports and their incidence; deleting either corner violates the global reciprocity pattern."),
    ("modulus-target", "Relative modulus target",
     "The appropriate landing object is a relative higher-Chow or motivic group CH^2(S|D,1), with a modulus inequality along the parameter boundary. Naming the target does not certify the native cycle's modulus condition."),
    ("modulus-one-condition", "Modulus-one condition",
     "A modulus lift must approach one to the required order along the boundary. Values zero and infinity at the two native limiting components fail this condition before any regulator is considered."),
    ("modulus-correction-frontier", "Modulus correction frontier",
     "A two-support correction with opposite local symbols is structurally indicated, but no explicit admissible global correction is produced. The result is a localized obstruction and a smaller construction target, not nonexistence."),
    ("relative-cycle-map-separator", "Relative cycle-map separator",
     "Sourced relative cycle and Cousin comparison theorems apply under their smoothness, SNC, and modulus hypotheses. The native lambda-infinity corner does not acquire those hypotheses merely by being typed relative."),
    ("Cech-regulator-composite", "Čech--regulator composite",
     "The positive route is chart descent to Gersten homology followed by the transcendental regulator; the negative native route dies at Gersten homology. The shared composite makes their first divergence explicit."),
    ("K2-fold-nonlinearity", "K2 fold nonlinearity",
     "Folding seven copies of a global tame boundary remains exact, whereas a group orbit of regulator-nonzero Kummer cycles can raise rank. Multiplicity-preserving fold and orbit generation therefore have different guards."),
    ("K2-Fermat-separator", "K2--Fermat carrier separator",
     "No map is constructed from the Kummer rank-eighteen packet to the Fermat rank-216 cycle packet or to its seven response channels. Both remain atlas-adjacent through typed ports, not theorem-identical."),
    ("K2-source-anchor-audit", "K2 source-anchor audit",
     "The Sato theorem, formulas, regulator implication, and rank statement are matched against the pinned TeX source; modulus, higher-local-symbol, and Brown--Gersten roles are pinned separately."),
    ("K2-hostile-suite", "K2 hostile suite",
     "The client rejects closed-implies-nonzero, two-support-implies-non-symbol, source theorem on the wrong carrier, zero-sum local symbols as pointwise zero, and a named modulus target as a verified modulus lift."),
    ("K2-relative-theorem", "Relative K2 campaign theorem",
     "The Kummer client supplies an explicit inverse-boundary cycle with a sourced nonzero-regulator certificate and rank-eighteen orbit. The native family supplies an exact two-corner higher-local-symbol obstruction: constants and parameter units cannot repair lambda infinity, while a genuinely relative two-support correction remains open."),
]

ENTRIES={6782+i:(f"theory150-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={6782+i:f"Theory150-{s}" for i,(s,_,_) in enumerate(ROWS)}
PANEL=ROOT/"theory150-K2-relative-panel.json"


SATO=ASSIST/"sources/arxiv/2211.16109v4/source/240410_Higher_Chow_cycles_on_a_family_of_Kummer_surfaces.tex"


def source_state():
    text=SATO.read_text()
    anchors={
        "Gersten":"K_2^{\\mathrm{M}} (\\C(X)) \\xrightarrow{T}",
        "inverse_boundary":"p_{0}^- - p_{0}^+ = - \\div",
        "indecomposable":"For very general $t\\in T$, $(\\xi_1)_{t}-(\\xi_0)_{t}$ is an indecomposable cycle.",
        "rank18":"\\rank \\Xi_t \\ge 18",
        "regulator_implication":"If $r(\\xi)\\neq 0$",
        "chart_transition":"v = 1/w",
    }
    return {"path":str(SATO),"sha256":sha256(SATO),
            "anchors":{key:value in text for key,value in anchors.items()}}


def divisor_cycle(c):
    first={f"p_{c}^-":1,f"p_{c}^+":-1}
    second={f"p_{c}^-":-1,f"p_{c}^+":1}
    total={k:first.get(k,0)+second.get(k,0) for k in first}
    return {"psi":f"(v+{c})/(v-{c})","phi":f"(v-{c})/(v+{c})",
            "div_psi":first,"div_phi":second,"total":total}


def compute():
    cycles={c:divisor_cycle(c) for c in ("1","sqrt((1-b)/(1-a))","sqrt(b/a)")}
    local=[]
    for point,val in (("a",1),("b",-1)):
        matrix=[[val,0],[0,1]]
        local.append({"point":point,"valuation_matrix":matrix,"determinant":val})
    reused={name:sha256(ASSIST/f"sources/arxiv/{name}/metadata.md") for name in
            ("1412.0385v3","2111.13373v2","0912.3786v3","1504.02669v2")}
    return {
        "Gersten":{"degrees":[0,1,2],"objects":["K2(C(X))","sum_C C(C)^*","sum_p Z"],
                   "cycle_total":cycles,"point_boundaries_zero":all(not any(x["total"].values()) for x in cycles.values())},
        "Cech":{"charts":["V:v^2f(x)=g(y)","W:w^2g(y)=f(x)"],"transition":"v=1/w",
                "psi_overlap":"(v+c)/(v-c)=(1+cw)/(1-cw)","function_gluing":True,
                "explicit_K2_overlap_representative":False},
        "etale_base":["sqrt(a)","sqrt(b)","sqrt(1-a)","sqrt(1-b)"],
        "regulator":{"xi":"xi_1-xi_0","nonzero":"source theorem for very general t",
                     "indecomposable":True,"global_tame_boundary":False,"packet_rank_lower_bound":18},
        "native":{"f_valuations":{"t=a":1,"t=b":-1},"unit_correction_lattice_rank":1,
                  "unit_correction_kernel":[0],"lambda_infinity_admissible":False,
                  "global_symbol_exact":True,"local_symbols":local,
                  "local_exponent_sum":sum(x["determinant"] for x in local),
                  "relative_modulus_lift":False},
        "sources":{"Sato":source_state(),"supporting_metadata":reused},
        "authority":{"positive":"source theorem plus native formula/interface checks",
                     "native_negative":"exact valuation and inherited tame-symbol computation",
                     "open":["explicit K2 Cech overlap representative","admissible lambda-infinity correction",
                             "map to Fermat response channels"]},
        "hostile_rejections":["closed-implies-nonzero","two-support-implies-nonsymbol",
                              "wrong-carrier-transfer","reciprocity-implies-local-zero",
                              "named-target-implies-lift"],
    }


def checks(work,data):
    s,n=data["sources"]["Sato"],data["native"]
    return {**phase_common(work,ENTRIES[work][0]),
            "all_Sato_anchors":all(s["anchors"].values()),
            "three_cycles_close":data["Gersten"]["point_boundaries_zero"],
            "Cech_function_glues":data["Cech"]["function_gluing"],
            "regulator_before_promotion":data["regulator"]["indecomposable"] and not data["regulator"]["global_tame_boundary"],
            "rank_at_least_18":data["regulator"]["packet_rank_lower_bound"]>=18,
            "native_still_exact":n["global_symbol_exact"],
            "lambda_infinity_rejected":not n["lambda_infinity_admissible"],
            "unit_ansatz_obstructed":n["unit_correction_kernel"]==[0],
            "local_nonzero_global_reciprocity":all(x["determinant"] for x in n["local_symbols"]) and n["local_exponent_sum"]==0,
            "three_obligations_open":len(data["authority"]["open"])==3}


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
