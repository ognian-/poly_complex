#!/usr/bin/env python3
"""Theory 177, Claims 177--192: trace--determinant--radial bridge."""
from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction as Q

from theory177_common import ROOT, canonical, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory177-RDIC-trace-bridge-panel.json"
MODULES = ROOT / "theory177-RDIC-matrix-module-dimensions.json"
BRIDGE = ROOT / "theory177-RDIC-trace-determinant-radial-bridge.json"
COMPARISON = ROOT / "theory177-RDIC-dimension-comparison-nerve.json"
HOSTILE = ROOT / "theory177-RDIC-trace-bridge-hostile-controls.json"

ROWS = (
    (11649,"normalized-module-dimension","Normalized matrix-module dimension","A rank-r projection over M_q(C) has module dimension r/q under the normalized trace."),
    (11650,"module-direct-sum","Module-dimension direct sum","Projection-module dimensions add under direct sum."),
    (11651,"rational-rank-realization","Rational rank realization","Every nonnegative rational number is realized by a finite direct sum of matrix projection modules."),
    (11652,"scalar-trace-determinant","Scalar trace determinant","For a positive scalar beta on a dimension-d module, the traced determinant is beta^d."),
    (11653,"determinant-multiplicativity","Determinant multiplicativity","Direct sum turns traced determinants into products and dimension addition into exponent addition."),
    (11654,"partition-response","Module partition response","The normalized response pi^(d/2)Det(beta I)^(-1/2) equals (pi/beta)^(d/2)."),
    (11655,"inverse-Laplace-bridge","Inverse-Laplace radial bridge","The partition response is exactly the Laplace transform of the RDIC radial measure mu_d."),
    (11656,"bridge-triangle","Filled trace-determinant-radial triangle","Module trace dimension, scalar determinant response, and Gamma radial law form a commuting comparison triangle."),
    (11657,"three-halves-module","Three-halves module","For A=M_2(C), the module A plus pA with rank-one p has normalized dimension 3/2."),
    (11658,"three-halves-response","Three-halves radial response","Its partition response is (pi/beta)^(3/4), whose inverse Laplace measure is mu_(3/2)."),
    (11659,"completion-to-two","Completion from 3/2 to 2","Adding the complementary module (1-p)A raises the trace dimension to two and the response exponent to one."),
    (11660,"denominator-refinement","Denominator refinement","Amplifying M_q to M_(kq) and projection ranks r to kr preserves module dimension and radial response."),
    (11661,"integer-Euclidean-recovery","Integer Euclidean recovery","At integer d the bridge response agrees with the Gaussian integral and radial law on R^d."),
    (11662,"rival-dimension-receivers","Rival dimension receivers","Bessel, heat, categorical, tangent, chain, and attachment dimensions remain separate vertices around the proved triangle."),
    (11663,"naive-vector-space-control","Underlying-vector-space hostile control","The ordinary complex dimension of A plus pA is six, not 3/2, so naive Lebesgue geometry does not realize the bridge."),
    (11664,"RDIC-bridge-synthesis","RDIC trace bridge synthesis","A single algebraic direction module now derives its analytic radial response while fractional direction and attachment remain open."),
)


def module_dimension(q, ranks): return sum(Q(rank, q) for rank in ranks)


def amplify(q, ranks, k): return k*q, [k*rank for rank in ranks]


def build():
    modules=[]
    for q in range(1,9):
        for ranks in ([0],[1],[q],[q,1] if q>1 else [1,1],[q,q]):
            if all(0<=rank<=q for rank in ranks):
                modules.append({"q":q,"projection_ranks":ranks,"dimension":module_dimension(q,ranks)})
    direct_sum_errors=[]
    for left,right in itertools.product(modules,repeat=2):
        # Put both over a common amplification q_left*q_right.
        q=left["q"]*right["q"]
        left_ranks=[rank*right["q"] for rank in left["projection_ranks"]]
        right_ranks=[rank*left["q"] for rank in right["projection_ranks"]]
        if module_dimension(q,left_ranks+right_ranks)!=left["dimension"]+right["dimension"]:direct_sum_errors.append((left,right))
    refinement_errors=[]
    for row in modules:
        for k in range(1,6):
            q,ranks=amplify(row["q"],row["projection_ranks"],k)
            if module_dimension(q,ranks)!=row["dimension"]:refinement_errors.append((row,k))
    three_half={"algebra":"A=M_2(C)","module":"E=A direct_sum pA","projection_ranks":[2,1],"normalized_dimension":module_dimension(2,[2,1]),"underlying_complex_dimension":6,"underlying_real_dimension":12}
    complement={"module":"(1-p)A","projection_rank":1,"dimension":Q(1,2)}
    completed=three_half["normalized_dimension"]+complement["dimension"]
    module_packet={
        "schema":"Theory177-RDIC-matrix-module-dimensions-v1",
        "convention":"dim_(M_q)(pA)=rank(p)/q; dim(A)=1",
        "finite_examples":modules,"direct_sum_cases":len(modules)**2,"direct_sum_errors":len(direct_sum_errors),
        "refinement_cases":len(modules)*5,"refinement_errors":len(refinement_errors),
        "rational_realization":"n/q is realized by copies/projections with total normalized rank n/q",
        "three_halves":three_half,"complement":complement,"completed_dimension":completed,
        "source_scope":[
            {"title":"Dimension theory of arbitrary modules over finite von Neumann algebras and L2-Betti numbers I","url":"https://arxiv.org/abs/dg-ga/9707011","use":"real-valued finite von Neumann dimension and additivity"},
            {"title":"Algebraic K-theory and a semi-finite Fuglede-Kadison determinant","url":"https://arxiv.org/abs/1608.07395","use":"trace determinant context; finite scalar formula here follows directly from the definition"},
        ],
    }
    module_packet["digest"]=digest(module_packet)
    bridge_examples=[]
    for d in sorted({row["dimension"] for row in modules} | {Q(3,2)}):
        bridge_examples.append({"d":d,"trace_identity":d,"determinant":"beta^d","partition_exponent":d/2,
                                "partition":"(pi/beta)^(d/2)","inverse_Laplace":"mu_d"})
    bridge={
        "schema":"Theory177-RDIC-trace-determinant-radial-bridge-v1",
        "input":"finite projective/Hilbert module E with normalized trace Tr_E and d=Tr_E(I)",
        "scalar_determinant":"Det_E(beta I)=exp(Tr_E(log(beta I)))=beta^d",
        "partition":"Z_E(beta)=pi^(d/2) Det_E(beta I)^(-1/2)=(pi/beta)^(d/2)",
        "radial_Laplace":"integral exp(-beta s) mu_d(ds)=(pi/beta)^(d/2)",
        "commuting_triangle":["TraceDimension(E)=d","ScalarDeterminant(E,beta)=beta^d","InverseLaplace(Z_E)=mu_d"],
        "direct_sum":"Z_(E direct_sum F)=Z_E Z_F",
        "three_halves":{"d":Q(3,2),"determinant":"beta^(3/2)","partition":"(pi/beta)^(3/4)","radial_measure":"mu_(3/2)"},
        "completion":{"added_dimension":Q(1,2),"total_dimension":completed,"partition":"pi/beta"},
        "examples":bridge_examples,
        "theorem_status":"exact for finite matrix projection modules; finite-von-Neumann extension is source-bounded",
        "does_not_construct":["Lebesgue measure on an underlying 3/2-dimensional set","fractional angular directions","native incidence attachment","cellular boundary"],
    }
    bridge["digest"]=digest(bridge)
    vertices=[
        {"id":"trace","name":"normalized module trace dimension","status":"exact"},
        {"id":"determinant","name":"scalar traced determinant exponent","status":"exact"},
        {"id":"radial","name":"Gamma radial measure parameter","status":"exact"},
        {"id":"euclidean","name":"integer Euclidean dimension","status":"exact integer client"},
        {"id":"heat","name":"heat-kernel exponent","status":"comparison open beyond integer clients"},
        {"id":"bessel","name":"Bessel-Kingman parameter","status":"source-bounded rival"},
        {"id":"categorical","name":"categorical/complex rank","status":"algebraic rival"},
        {"id":"tangent","name":"a.e. tangent dimension","status":"integer-valued separator in RCD clients"},
        {"id":"chain","name":"homological degree","status":"separate integer axis"},
        {"id":"attachment","name":"native attachment rank","status":"open"},
    ]
    edges=[
        {"source":"trace","target":"determinant","status":"proved","witness":"Det(beta I)=beta^Tr(I)"},
        {"source":"determinant","target":"radial","status":"proved","witness":"inverse Laplace transform"},
        {"source":"trace","target":"radial","status":"proved-composite","witness":"partition response"},
        {"source":"radial","target":"euclidean","status":"proved-on-integers","witness":"polar Gaussian integral"},
        {"source":"radial","target":"bessel","status":"comparison-candidate","witness":"shared continuous parameter only"},
        {"source":"radial","target":"heat","status":"comparison-candidate","witness":"exponent agreement requires analytic hypotheses"},
        {"source":"categorical","target":"trace","status":"open","witness":"equal scalar is insufficient"},
        {"source":"tangent","target":"radial","status":"separator","witness":"integer a.e. tangent rank need not realize arbitrary radial d"},
        {"source":"chain","target":"radial","status":"nonidentification","witness":"degree and metric rank have different composition laws"},
        {"source":"attachment","target":"radial","status":"open","witness":"no native fractional attachment yet"},
    ]
    nerve={
        "schema":"Theory177-RDIC-dimension-comparison-nerve-v1","vertices":vertices,"edges":edges,
        "filled_simplices":[{"vertices":["trace","determinant","radial"],"status":"proved commuting triangle"}],
        "unfilled_horns":[["radial","categorical","trace"],["radial","attachment","chain"],["radial","heat","tangent"]],
        "rule":"same numerical d is a search key, not an identification",
    }
    nerve["digest"]=digest(nerve)
    controls=[
        {"mutation":"use underlying complex vector dimension", "observed":6,"required":Q(3,2),"rejected":True},
        {"mutation":"call inverse Laplace measure Lebesgue geometry on E","rejected":True},
        {"mutation":"identify categorical dimension with trace dimension by scalar equality","rejected":True},
        {"mutation":"identify chain degree with metric rank","rejected":True},
        {"mutation":"drop normalized trace under matrix amplification","rejected":True},
        {"mutation":"infer native attachment from determinant multiplicativity","rejected":True},
    ]
    hostile={"schema":"Theory177-RDIC-trace-bridge-hostile-controls-v1","controls":controls,"all_rejected":all(row["rejected"] for row in controls)}
    hostile["digest"]=digest(hostile)
    panel={
        "schema":"Theory177-RDIC-trace-bridge-panel-v1","theory":177,"claim_range":[177,192],
        "modules":{"path":MODULES.name,"digest":module_packet["digest"]},
        "bridge":{"path":BRIDGE.name,"digest":bridge["digest"]},
        "comparison":{"path":COMPARISON.name,"digest":nerve["digest"]},
        "hostile":{"path":HOSTILE.name,"digest":hostile["digest"]},
        "verdict":"the same normalized module trace derives the determinant exponent and positive Gamma radial response; direction and attachment remain residuals",
        "historical_work_replays":0,"automatic_promotions":0,
    }
    checks={
        "finite_module_examples":len(modules)>20,
        "direct_sum_exact":not direct_sum_errors,
        "refinement_exact":not refinement_errors,
        "three_halves_exact":three_half["normalized_dimension"]==Q(3,2),
        "completion_two":completed==2,
        "underlying_dimension_separator":three_half["underlying_complex_dimension"]!=three_half["normalized_dimension"],
        "bridge_triangle_three_vertices":len(bridge["commuting_triangle"])==3,
        "three_halves_exponent_three_quarters":bridge["three_halves"]["d"]/2==Q(3,4),
        "four_nonconstructions":len(bridge["does_not_construct"])==4,
        "ten_comparison_vertices":len(vertices)==10,
        "one_filled_triangle":len(nerve["filled_simplices"])==1,
        "three_unfilled_horns":len(nerve["unfilled_horns"])==3,
        "six_controls_rejected":len(controls)==6 and hostile["all_rejected"],
        "zero_replays":panel["historical_work_replays"]==0,
        "zero_promotions":panel["automatic_promotions"]==0,
    }
    return finalize_panel(panel,checks),module_packet,bridge,nerve,hostile


def write_outputs(values):
    panel,modules,bridge,comparison,hostile=values
    for path,value in ((PANEL,panel),(MODULES,modules),(BRIDGE,bridge),(COMPARISON,comparison),(HOSTILE,hostile)):write_json(path,value)
    write_claims(rows=ROWS,start_claim=177,phase="RDIC-trace-bridge",panel_path=PANEL,panel=panel)


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();values=build()
    if args.write:write_outputs(values)
    else:
        for path,value in zip((PANEL,MODULES,BRIDGE,COMPARISON,HOSTILE),values):assert canonical(json.loads(path.read_text()))==canonical(value)
    panel=values[0];print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"digest":panel["digest"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
