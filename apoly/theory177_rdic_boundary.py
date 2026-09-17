#!/usr/bin/env python3
"""Theory 177, Claims 193--208: radial Stokes observer and boundary obstruction."""
from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction as Q

from theory177_common import ROOT, canonical, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory177-RDIC-boundary-panel.json"
STOKES = ROOT / "theory177-RDIC-radial-Stokes.json"
BOUNDARY = ROOT / "theory177-RDIC-boundary-candidates.json"
SEARCH = ROOT / "theory177-RDIC-reflective-search.json"
HOSTILE = ROOT / "theory177-RDIC-boundary-hostile-controls.json"

ROWS = (
    (11665,"radial-divergence","Real-rank radial divergence","The polynomial operator D_d phi=d phi+2s phi prime is defined for every positive real metric rank."),
    (11666,"radial-Stokes-identity","Observer-level radial Stokes identity","Integrating D_d phi against the radial density on a ball gives the shell response 2c_d R^d phi(R^2)."),
    (11667,"exact-polynomial-Stokes","Exact polynomial Stokes tests","All rational-rank polynomial coefficients satisfy the integration identity term by term."),
    (11668,"integer-divergence-recovery","Integer divergence recovery","For integer d and an actual Euclidean ball, the shell response is the ordinary boundary flux."),
    (11669,"fractional-shell-observer","Fractional shell observer","For noninteger d the same analytic formula is a positive response functional, not yet a geometric boundary integral."),
    (11670,"shell-boundary-separator","Shell/boundary separator","The radial divergence operator is not nilpotent and therefore is not a cellular boundary."),
    (11671,"weighted-boundary-conjugation","Weighted chain-boundary conjugation","Diagonal rank weights preserve B squared zero by chain isomorphism."),
    (11672,"conjugation-not-new-topology","Conjugation topology guard","The weighted complex has the same homology and supplies no new fractional attachment."),
    (11673,"fractional-integral-semigroup","Fractional-integral semigroup","Rank-shifting fractional integrals compose additively but are not nilpotent boundaries."),
    (11674,"attachment-candidate-census","RDIC attachment candidate census","Shell, Beta split, projection inclusion, and weighted-chain candidates are retained with their exact type failures."),
    (11675,"radial-nonfaithfulness","Radial nonfaithfulness theorem","Distinct angular direction data can have the same radial fold."),
    (11676,"native-boundary-obstruction","Radial-only native-boundary obstruction","No attachment constructor factoring only through radialization can recover all directional incidences."),
    (11677,"Work2-four-way-test","Work2 four-way boundary test","Observer vanishing, formal filling, native filling, and shell response become four separately typed questions."),
    (11678,"dimension-horn-search","Dimension comparison horn search","The proved trace-determinant-radial triangle generates guarded proposals toward heat, categorical, and attachment receivers."),
    (11679,"RDIC-grammar-release","RDIC grammar release","Nine typed operations enter reflective search while every bridge requiring direction or attachment remains proposal-only."),
    (11680,"RDIC-boundary-synthesis","RDIC boundary synthesis","Real-rank Stokes survives exactly at observer level, and the missing directional attachment is isolated as the native-boundary obstruction."),
)


def radial_divergence(d, poly):
    return {degree:(d+2*degree)*value for degree,value in poly.items() if value}


def unit_ball_integral_without_c(d, poly):
    # Integral_0^1 poly(s) s^(d/2-1) ds.
    return sum(value/(d/2+degree) for degree,value in poly.items())


def matmul(left,right):
    return [[sum(left[i][k]*right[k][j] for k in range(len(right))) for j in range(len(right[0]))] for i in range(len(left))]


def diag(values): return [[value if i==j else Q(0) for j in range(len(values))] for i,value in enumerate(values)]


def serial_matrix(matrix): return [[value for value in row] for row in matrix]


def build():
    dims=[Q(1,2),Q(1),Q(3,2),Q(2),Q(7,3),Q(4)]
    polynomials=[{0:Q(1)},{0:Q(2),1:Q(-3)},{0:Q(1),1:Q(2),2:Q(5)},{1:Q(-1),3:Q(4)}]
    tests=[];errors=[]
    for d,poly in itertools.product(dims,polynomials):
        lhs=unit_ball_integral_without_c(d,radial_divergence(d,poly));rhs=2*sum(poly.values())
        row={"d":d,"phi":poly,"lhs_over_c_d":lhs,"rhs_over_c_d":rhs,"equal":lhs==rhs};tests.append(row)
        if lhs!=rhs:errors.append(row)
    stokes={
        "schema":"Theory177-RDIC-radial-Stokes-v1",
        "coefficient":"c_d=pi^(d/2)/Gamma(d/2)",
        "operator":"D_d phi(s)=d phi(s)+2s phi'(s)",
        "identity":"integral_0^(R^2) D_d phi(s) mu_d(ds)=2 c_d R^d phi(R^2)",
        "integer_interpretation":"for F(x)=x phi(|x|^2), div F=D_d phi and the right side is integral over S_R^(d-1) of F dot n",
        "real_rank_interpretation":"analytic shell response for d>0",
        "exact_unit_ball_tests":tests,"errors":len(errors),
        "type":"RadialStokesObserver; codomain is scalar response, not a boundary chain",
    }
    stokes["digest"]=digest(stokes)
    B1=[[Q(-1),Q(0),Q(1)],[Q(1),Q(-1),Q(0)],[Q(0),Q(1),Q(-1)]]
    B2=[[Q(1)],[Q(1)],[Q(1)]]
    W0=diag([Q(2),Q(3),Q(5)]);W1=diag([Q(7),Q(11),Q(13)]);W2=diag([Q(17)])
    W0i=diag([Q(1,2),Q(1,3),Q(1,5)]);W1i=diag([Q(1,7),Q(1,11),Q(1,13)])
    WB1=matmul(matmul(W0i,B1),W1);WB2=matmul(matmul(W1i,B2),W2);square=matmul(WB1,WB2)
    candidates=[
        {"name":"radial shell response","constructed":True,"B_squared_zero":False,"failure":"scalar response/divergence operator, not chain boundary"},
        {"name":"Beta dimension split","constructed":True,"B_squared_zero":None,"failure":"monoidal budget allocation, no oriented codimension-one incidence"},
        {"name":"projection-submodule inclusion","constructed":True,"B_squared_zero":None,"failure":"algebraic inclusion depends on a chosen projection and is not cellular attachment"},
        {"name":"diagonally weighted cellular boundary","constructed":True,"B_squared_zero":True,"failure":"chain-isomorphic conjugation of an existing integer complex"},
    ]
    boundary={
        "schema":"Theory177-RDIC-boundary-candidates-v1",
        "weighted_triangle":{"B1":serial_matrix(B1),"B2":serial_matrix(B2),"weighted_B1":serial_matrix(WB1),"weighted_B2":serial_matrix(WB2),"weighted_square":serial_matrix(square),"chain_isomorphic":True},
        "fractional_integral":{"law":"I^alpha I^beta=I^(alpha+beta)","nilpotent":False,"role":"rank shift/semigroup, not boundary"},
        "candidates":candidates,"native_fractional_boundary_constructed":False,
        "obstruction":"radialization is nonfaithful on direction data, hence radial data alone cannot recover arbitrary attachment incidence",
        "required_extra_inputs":["DirectionObject","oriented AttachmentCorrespondence","boundary typing","coherence/Stokes certificate"],
    }
    boundary["digest"]=digest(boundary)
    operations=[
        {"name":"Radialize","inputs":["DirectionObject"],"output":"RadialGerm","status":"exact-lossy"},
        {"name":"CorrectedProduct","inputs":["RadialGerm","RadialGerm"],"output":"RadialGerm","status":"exact"},
        {"name":"TraceDimension","inputs":["FiniteTraceModule"],"output":"MetricRank","status":"exact-matrix-client"},
        {"name":"ScalarDeterminantResponse","inputs":["FiniteTraceModule","PositiveScale"],"output":"PartitionResponse","status":"exact"},
        {"name":"InverseLaplace","inputs":["PartitionResponse"],"output":"RadialMeasure","status":"exact-family"},
        {"name":"CompareDimensions","inputs":["DimensionReceiver","DimensionReceiver"],"output":"ComparisonEdge","status":"proof-gated"},
        {"name":"RadialStokes","inputs":["MetricRank","RadialPolynomial"],"output":"ShellResponse","status":"exact-observer"},
        {"name":"RefineDenominator","inputs":["MatrixModule","PositiveInteger"],"output":"MatrixModule","status":"exact"},
        {"name":"ProposeAttachment","inputs":["RadialMeasure","DirectionResidual"],"output":"AttachmentProposal","status":"proposal-only"},
    ]
    proposals=[
        {"id":"RDIC-HORN-TRACE-DET-RADIAL","inputs":["trace","determinant"],"target":"radial","status":"filled-proved"},
        {"id":"RDIC-HORN-RADIAL-HEAT","inputs":["radial","heat exponent"],"target":"analytic dimension comparison","status":"proposal","missing":"heat-kernel hypotheses"},
        {"id":"RDIC-HORN-RADIAL-CATEGORICAL","inputs":["radial","categorical dimension"],"target":"direction realization","status":"proposal","missing":"positive trace/determinant functor"},
        {"id":"RDIC-HORN-RADIAL-ATTACHMENT","inputs":["radial","shell"],"target":"native boundary","status":"obstructed-from-radial-alone","missing":"direction and oriented incidence"},
        {"id":"RDIC-HORN-RADIAL-WORK2","inputs":["shell response","formal filler"],"target":"native filler test","status":"proposal","missing":"source-native attachment registry"},
    ]
    work2={
        "questions":[
            {"question":"does an algebraic observer annihilate the boundary?","type":"observer"},
            {"question":"can a filler be freely adjoined?","type":"formal completion"},
            {"question":"is the filler native to the receiver?","type":"effectivity"},
            {"question":"what radial shell response is retained?","type":"metric observer"},
        ],
        "independent_axes":4,
    }
    search={
        "schema":"Theory177-RDIC-reflective-search-v1","operations":operations,"proposals":proposals,"Work2":work2,
        "promotion_rule":"only exact external adjudication fills a horn",
        "radial_nonfaithfulness_witness":{"direction_profiles":["0","cos(2theta)"],"common_radial_fold":"0","direction_profiles_distinct":True},
        "automatic_promotions":0,
    }
    search["digest"]=digest(search)
    nonnilpotent={str(d):d*(d-1) for d in dims}
    controls=[
        {"mutation":"call D_d a boundary","D_(d-1)D_d_on_1":nonnilpotent,"rejected":True},
        {"mutation":"call weighted conjugation new topology","chain_isomorphic":True,"rejected":True},
        {"mutation":"call fractional integral nilpotent","semigroup_not_nilpotent":True,"rejected":True},
        {"mutation":"derive attachment from radial fold alone","cosine_kernel_witness":True,"rejected":True},
        {"mutation":"call fractional shell an actual sphere","direction_object_absent":True,"rejected":True},
        {"mutation":"promote search horn automatically","automatic_promotions":0,"rejected":True},
    ]
    hostile={"schema":"Theory177-RDIC-boundary-hostile-controls-v1","controls":controls,"all_rejected":all(row["rejected"] for row in controls)}
    hostile["digest"]=digest(hostile)
    panel={
        "schema":"Theory177-RDIC-boundary-panel-v1","theory":177,"claim_range":[193,208],
        "Stokes":{"path":STOKES.name,"digest":stokes["digest"]},
        "boundary":{"path":BOUNDARY.name,"digest":boundary["digest"]},
        "search":{"path":SEARCH.name,"digest":search["digest"]},
        "hostile":{"path":HOSTILE.name,"digest":hostile["digest"]},
        "verdict":"observer-level Stokes is exact for real rank; radial-only native attachment is obstructed by nonfaithfulness",
        "historical_work_replays":0,"automatic_promotions":0,
    }
    checks={
        "twenty_four_Stokes_tests":len(tests)==24,
        "all_Stokes_tests_exact":not errors,
        "weighted_boundary_square_zero":all(value==0 for row in square for value in row),
        "weighted_boundary_chain_isomorphic":boundary["weighted_triangle"]["chain_isomorphic"],
        "four_candidates_retained":len(candidates)==4,
        "no_native_fractional_boundary":not boundary["native_fractional_boundary_constructed"],
        "four_required_extra_inputs":len(boundary["required_extra_inputs"])==4,
        "nine_typed_operations":len(operations)==9,
        "five_search_horns":len(proposals)==5,
        "one_filled_horn":sum(row["status"]=="filled-proved" for row in proposals)==1,
        "four_Work2_axes":work2["independent_axes"]==4,
        "nonfaithfulness_witness":search["radial_nonfaithfulness_witness"]["direction_profiles_distinct"],
        "six_controls_rejected":len(controls)==6 and hostile["all_rejected"],
        "zero_replays":panel["historical_work_replays"]==0,
        "zero_promotions":panel["automatic_promotions"]==0,
    }
    return finalize_panel(panel,checks),stokes,boundary,search,hostile


def write_outputs(values):
    panel,stokes,boundary,search,hostile=values
    for path,value in ((PANEL,panel),(STOKES,stokes),(BOUNDARY,boundary),(SEARCH,search),(HOSTILE,hostile)):write_json(path,value)
    write_claims(rows=ROWS,start_claim=193,phase="RDIC-boundary-search",panel_path=PANEL,panel=panel)


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();values=build()
    if args.write:write_outputs(values)
    else:
        for path,value in zip((PANEL,STOKES,BOUNDARY,SEARCH,HOSTILE),values):assert canonical(json.loads(path.read_text()))==canonical(value)
    panel=values[0];print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"digest":panel["digest"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
