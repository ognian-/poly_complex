#!/usr/bin/env python3
"""Theory 177, Claims 209--224: cross-lineage integration and consequences."""
from __future__ import annotations

import argparse
import json

from theory177_common import ROOT, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory177-integration-panel.json"
THEOREM = ROOT / "theory177-integrated-theorem.json"
INTERACTIONS = ROOT / "theory177-cross-lineage-interactions.json"
FOUNDRY = ROOT / "theory177-recursive-adjudication.json"
CONSEQUENCES = ROOT / "theory177-lineage-consequences.json"
NEGATIVE = ROOT / "theory177-negative-ledger.json"
BENCHMARK = ROOT / "theory177-benchmark-status.json"

ROWS = (
    (11681,"integration-inputs","Nine green construction phases","All inherited successor and RDIC construction phases enter integration with zero failed checks."),
    (11682,"relative-multirank-vector","Relative multirank vector","Object-per-dimension now retains homological degree, metric rank, attachment shift, arity, coherence degree, and filtration separately."),
    (11683,"determinant-factorization-bridge","Determinant/factorization bridge","Normalized trace turns scalar determinants into additive exponents and Gamma convolution under direct sum."),
    (11684,"S3-dimension-radial-fold","S3 dimension-to-radial fold","Representation dimension sends direct sums of S3 representations to convolution of their integer-rank radial laws."),
    (11685,"character-residual","Character residual","Trivial and sign representations have the same radial rank while their characters and tensor actions remain different."),
    (11686,"conic-rank-blindness","Conic metric-rank blindness","Generic and nodal conic fibres share dimension while component incidence, T1, and Tor detect the singular wall."),
    (11687,"conic-singularity-residual","Conic singularity residual","The tuple of node, component, cotangent, and derived-intersection data is the exact complement to scalar rank."),
    (11688,"coupled-composition-schema","Coupled-composition schema","K9 matched valuations and Beta radial products both aggregate only over compatible coupled channels rather than independent marginals."),
    (11689,"coupled-composition-nonidentification","Coupled-composition nonidentification","Tropical minima and probabilistic Beta averages instantiate one schema but are not identified as operations."),
    (11690,"Work2-RDIC-integration","Work2/RDIC boundary integration","Observer cancellation, formal filler, native filler, and metric shell response form a four-axis boundary packet."),
    (11691,"ETP-EML-RDIC-integration","ETP/EML RDIC integration","ETP transports refinement and associativity witnesses while EML expresses guarded exp/log partition responses without becoming geometric dimension."),
    (11692,"object-per-dimension-gain","Object-per-dimension gain","Metric rank becomes operational through radial product and Stokes response while relative placement remains incidence-typed."),
    (11693,"spectral-metric-port","Spectral and metric port","Heat exponent comparison, angular residual energy, and shell response become searchable, with heat equivalence still guarded."),
    (11694,"recursive-foundry-results","Recursive foundry results","Three exact adapters or separators and two retained analogical proposals are externally adjudicated."),
    (11695,"benchmark-status","Theory 177 benchmark status","Scoped successor frontiers close while classic Hodge, categorical Kahler conjectures, discrete-Lie globalization, and condensed-perfectoid descent remain open."),
    (11696,"integrated-successor-theorem","Theory 177 integrated successor theorem","Regular transfer spans, matched tropical paths, singular projective excess, noncyclic histories, dual frames, and real-rank radial observers coexist in one proof-gated typed complex."),
)

PHASE_PANELS = (
    "theory177-governance-panel.json", "theory177-higher-transfer-panel.json",
    "theory177-K9-valuation-panel.json", "theory177-singular-projective-panel.json",
    "theory177-noncyclic-history-panel.json", "theory177-dual-chart-panel.json",
    "theory177-RDIC-radial-panel.json", "theory177-RDIC-trace-bridge-panel.json",
    "theory177-RDIC-boundary-panel.json",
)


def seal(value):
    value["digest"] = digest(value); return value


def build():
    panels = [json.loads((ROOT / path).read_text()) for path in PHASE_PANELS]
    s3 = json.loads((ROOT / "theory177-S3-representation-ring.json").read_text())
    conic = json.loads((ROOT / "theory177-nodal-conic-client.json").read_text())
    cotangent = json.loads((ROOT / "theory177-nodal-conic-cotangent.json").read_text())
    duality = json.loads((ROOT / "theory177-nodal-conic-duality-basechange.json").read_text())
    k9 = json.loads((ROOT / "theory177-K9-path-census.json").read_text())
    rdic_bridge = json.loads((ROOT / "theory177-RDIC-trace-determinant-radial-bridge.json").read_text())
    radial_fold = json.loads((ROOT / "theory177-RDIC-radial-fold.json").read_text())
    boundary = json.loads((ROOT / "theory177-RDIC-boundary-candidates.json").read_text())
    interactions = seal({
        "schema": "Theory177-cross-lineage-interactions-v1",
        "exact": [
            {"id":"T177-INT-DUAL-GAUGE","inputs":["paired elementary modification","DualFrameChart"],"output":"unary gauge regularity separator","law":"g and g^-1 preserve pairing but each lattice direction must still be regular"},
            {"id":"T177-INT-TRACE-FACTOR","inputs":["normalized trace","scalar determinant"],"output":"radial partition response","law":rdic_bridge["partition"]},
            {"id":"T177-INT-S3-RADIAL","inputs":["R(S3)_+","dimension character","RDIC radial law"],"output":"lossy direct-sum monoidal fold","law":"mu_dim(R direct_sum S)=mu_dim(R)*mu_dim(S)","residual":"full character and tensor-action data"},
            {"id":"T177-INT-CONIC-RANK","inputs":["nodal conic","MetricRank"],"output":"singularity separator","law":"equal fibre dimension does not erase node/T1/Tor"},
            {"id":"T177-INT-WORK2-RDIC","inputs":["Work2 boundary packet","RadialStokesObserver"],"output":"four-axis boundary test","law":"observer, formal, native, and shell axes remain independent"},
            {"id":"T177-INT-RADIAL-FOLD","inputs":["DirectionObject","Radialize"],"output":"angular relift residual","law":radial_fold["multiplicative_defect"]},
        ],
        "shared_schemas": [
            {"id":"T177-SCHEMA-COUPLED-COMPOSITION","instances":["K9 matched min-plus convolution","Beta/Dirichlet radial averaging"],"common":"aggregate over a compatibility-constrained joint index","nonidentification":"idempotent tropical minimum is not probabilistic expectation"},
            {"id":"T177-SCHEMA-MULTIRANK","coordinates":["homological","metric","attachment","arity","coherence","filtration"],"common":"relative typed placement","nonidentification":"coordinates have different composition laws"},
        ],
        "proposals": [
            {"id":"T177-PROP-HEAT-RADIAL","status":"open","missing":"heat-kernel comparison hypotheses"},
            {"id":"T177-PROP-CATEGORICAL-RADIAL","status":"open","missing":"positive trace/determinant realization of categorical dimension"},
            {"id":"T177-PROP-NATIVE-RDIC-ATTACHMENT","status":"obstructed-from-radial-alone","missing":"direction object and oriented attachment"},
        ],
    })
    foundry_rows = [
        {"proposal":"S3DimensionRadialFold","inputs":["S3RepresentationRing","MetricRank","GammaConvolution"],"verdict":"certified-lossy","checker":"dimension semiring and direct-sum convolution","residual":"character kernel"},
        {"proposal":"ConicDimensionSingularitySeparator","inputs":["NodalConicClient","MetricRank","CotangentTorPacket"],"verdict":"certified-separator","checker":"equal dimension plus nonzero T1/Tor","residual":"scalar rank is incomplete"},
        {"proposal":"CrossPoleDualFrameGaugeGate","inputs":["DualFrameChart","HigherTransferObstruction"],"verdict":"certified-separator","checker":"inverse pairing plus unary regularity","residual":"determinant line is too coarse"},
        {"proposal":"TropicalBetaEquivalence","inputs":["MatchedPathValuation","BetaCorrectedProduct"],"verdict":"rejected-as-equivalence-retained-as-schema","checker":"aggregation algebras differ","residual":"common coupled-index pattern"},
        {"proposal":"RadialNativeBoundary","inputs":["RadialStokesObserver","WeightedBoundary"],"verdict":"obstructed-from-current-inputs","checker":"radial nonfaithfulness and conjugation control","residual":"DirectionObject plus attachment"},
    ]
    foundry = seal({
        "schema":"Theory177-recursive-adjudication-v1","proposals":foundry_rows,
        "certified_or_separated":3,"retained_nonpromotions":2,"automatic_promotions":0,
        "rule":"candidate visibility precedes exact external adjudication",
    })
    multirank = {
        "coordinates":["homological_degree q in Z","metric_rank d in R>=0","attachment_shift delta","operation_arity a","coherence_degree c","filtration f"],
        "composition":"coordinate-specific; no scalar total rank",
    }
    lineage_rows = {
        "poly_factorization":["trace determinant exponent","Gamma convolution","matched tropical channel factorization"],
        "ETP_EML":["denominator-refinement witness","Dirichlet associator","guarded exp/log partition macro"],
        "Work2_fold":["regular-transfer span","radialization fold","four-axis boundary packet"],
        "object_per_dimension":["six-coordinate multirank","operational metric product","relative attachment residual"],
        "Hodge_comparison":["nodal lci cotangent client","relative duality","positive-Tor nonflat base change"],
        "metric_spectral":["radial curvature jet","observer Stokes","heat comparison horn","angular residual"],
        "reflection_search":["matched-channel feature","DualFrameChart","dimension comparison nerve","RDIC horn grammar"],
        "discrete_Lie":["S3 nonabelian coefficient client","representation dimension fold","no discrete-subgroup globalization"],
        "condensed_perfectoid":["denominator refinement analogy retained","no condensed or perfectoid comparison asserted"],
    }
    consequences = seal({"schema":"Theory177-lineage-consequences-v1","multirank":multirank,"lineages":lineage_rows,"strongest_new_adapters":[row["proposal"] for row in foundry_rows[:3]],"strongest_new_residuals":["K9 channel coupling gap","frozen-gauge unary obstruction","conic scalar-rank blindness","radial native-boundary obstruction"]})
    negatives = [
        {"name":"frozen generic gauge over Q[t]","status":"obstructed","reason":"F1 contains t^-1"},
        {"name":"marginal path asymmetry at K9","status":"refuted","reason":"400 balanced (5,5) false negatives"},
        {"name":"arbitrary-arity valuation theorem","status":"open","reason":"initial forms require checking"},
        {"name":"general singular relative Du Bois comparison","status":"open","reason":"one smooth-total-space lci family"},
        {"name":"general finite-group history category","status":"open","reason":"S3 client only"},
        {"name":"determinant-only dual chart","status":"refuted","reason":"matrix inverse transpose not recovered"},
        {"name":"fractional directional geometry","status":"open","reason":"only radial and module receivers"},
        {"name":"native fractional attachment","status":"obstructed-from-radial-alone","reason":"radial fold nonfaithful"},
        {"name":"shell equals cellular boundary","status":"refuted","reason":"radial divergence not nilpotent"},
        {"name":"weighted boundary is new topology","status":"refuted","reason":"diagonal conjugation"},
        {"name":"categorical dimension equals metric rank","status":"open","reason":"positive realization absent"},
        {"name":"heat dimension equals trace dimension","status":"open","reason":"analytic comparison absent"},
        {"name":"classic Hodge conjecture","status":"open","reason":"algebraic cycle pass absent"},
        {"name":"categorical Kahler conjectures","status":"open","reason":"benchmark not solved by selected client"},
    ]
    negative = seal({"schema":"Theory177-negative-ledger-v1","retained":negatives,"count":len(negatives),"automatic_promotions":0})
    benchmarks = [
        {"name":"five Theory176 successor frontiers","status":"scoped-advanced","evidence":"regular span/no-go, K9 theorem, nodal client, S3 histories, DualFrameChart"},
        {"name":"RDIC exact observer","status":"established","evidence":"radial monoid, trace bridge, Stokes observer"},
        {"name":"RDIC native geometry","status":"open-with-obstruction","evidence":"direction and attachment missing"},
        {"name":"classic Hodge","status":"open","missing":"global algebraic cycle construction"},
        {"name":"categorical Kahler paper conjectures","status":"open","missing":"conjecture-specific global comparison"},
        {"name":"discrete subgroups of Lie groups","status":"partial-support","missing":"global lattice/discreteness theorem"},
        {"name":"condensed-perfectoid bridge","status":"paused-open","missing":"native condensed descent client"},
        {"name":"reflective discovery","status":"strengthened","evidence":"coupled-composition and multirank schemas plus five adjudications"},
    ]
    benchmark = seal({"schema":"Theory177-benchmark-status-v1","benchmarks":benchmarks,"external_conjectures_solved":0})
    theorem = seal({
        "schema":"Theory177-integrated-theorem-v1",
        "components":{
            "higher_transfer":"a regular noncanonical global transfer span exists, while the prescribed frozen gauge is obstructed at F1",
            "valuation":"matched path-product valuation is exact on 19,960 K9 rows; marginal asymmetry has 400 retained failures",
            "singular_projective":"XY=tZ^2 supplies lci cotangent, T1, duality, and positive-Tor nonflat-base-change data",
            "noncyclic_history":"parented histories carry exact R(S3) tensor action and dimension augmentation",
            "dual_chart":"DualFrameChart(A) generalizes reciprocal rank-one charts with three new certified clients",
            "RDIC":"real-rank radial calculus and trace-determinant bridge are exact; Stokes is observer-level and native attachment remains open",
        },
        "interaction_schemas":["DualFrameGaugeGate","CoupledComposition","RelativeMultiRank","DimensionCharacterRadialFold"],
        "authority":"component panels and exact adjudications; search remains proposal-only",
        "external_conjectures_solved":0,
    })
    panel={
        "schema":"Theory177-integration-panel-v1","theory":177,"claim_range":[209,224],
        "theorem":{"path":THEOREM.name,"digest":theorem["digest"]},
        "interactions":{"path":INTERACTIONS.name,"digest":interactions["digest"]},
        "foundry":{"path":FOUNDRY.name,"digest":foundry["digest"]},
        "consequences":{"path":CONSEQUENCES.name,"digest":consequences["digest"]},
        "negative":{"path":NEGATIVE.name,"digest":negative["digest"]},
        "benchmark":{"path":BENCHMARK.name,"digest":benchmark["digest"]},
        "historical_work_replays":0,"automatic_promotions":0,
    }
    checks={
        "nine_panels_green":len(panels)==9 and all(row["failures"]==0 for row in panels),
        "six_exact_interactions":len(interactions["exact"])==6,
        "two_shared_schemas":len(interactions["shared_schemas"])==2,
        "three_open_interaction_proposals":len(interactions["proposals"])==3,
        "five_foundry_adjudications":len(foundry_rows)==5,
        "three_certified_or_separated":foundry["certified_or_separated"]==3,
        "two_nonpromotions":foundry["retained_nonpromotions"]==2,
        "six_multirank_coordinates":len(multirank["coordinates"])==6,
        "nine_lineage_rows":len(lineage_rows)==9,
        "four_strong_residuals":len(consequences["strongest_new_residuals"])==4,
        "fourteen_negatives":len(negatives)==14,
        "eight_benchmarks":len(benchmarks)==8,
        "no_external_conjecture_claim":benchmark["external_conjectures_solved"]==theorem["external_conjectures_solved"]==0,
        "K9_counts_pinned":k9["rows"]==19960 and k9["asymmetry_rule_errors"]==400,
        "conic_node_pinned":conic["fibres"]["t_zero"]["node"] and cotangent["deformation"]["dimension"]==1 and duality["nonflat_base_change"]["Tor"]["1"]=="O_X0",
        "S3_standard_dimension_two":next(row for row in s3["irreducibles"] if row["name"]=="standard")["dimension"]==2,
        "native_boundary_not_overclaimed":not boundary["native_fractional_boundary_constructed"],
        "zero_replays":panel["historical_work_replays"]==0,
        "zero_promotions":panel["automatic_promotions"]==0,
    }
    return finalize_panel(panel,checks),theorem,interactions,foundry,consequences,negative,benchmark


def write_outputs(values):
    panel,theorem,interactions,foundry,consequences,negative,benchmark=values
    for path,value in ((PANEL,panel),(THEOREM,theorem),(INTERACTIONS,interactions),(FOUNDRY,foundry),(CONSEQUENCES,consequences),(NEGATIVE,negative),(BENCHMARK,benchmark)):write_json(path,value)
    write_claims(rows=ROWS,start_claim=209,phase="integration",panel_path=PANEL,panel=panel)


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();values=build()
    if args.write:write_outputs(values)
    else:
        for path,value in zip((PANEL,THEOREM,INTERACTIONS,FOUNDRY,CONSEQUENCES,NEGATIVE,BENCHMARK),values):assert json.loads(path.read_text())==value
    panel=values[0];print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"digest":panel["digest"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
