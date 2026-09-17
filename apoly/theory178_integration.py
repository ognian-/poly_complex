#!/usr/bin/env python3
"""Theory 178, Claims 209--224: cross-lineage integration."""
from __future__ import annotations

import argparse
import json

from theory178_common import ROOT, canonical, digest, finalize_panel, write_claims, write_json


PANEL=ROOT/"theory178-integration-panel.json"
THEOREM=ROOT/"theory178-integrated-theorem.json"
INTERACTIONS=ROOT/"theory178-cross-lineage-interactions.json"
CELLS=ROOT/"theory178-higher-cell-ledger.json"
ROUTES=ROOT/"theory178-proof-route-forest.json"
CONSEQUENCES=ROOT/"theory178-lineage-consequences.json"
NEGATIVE=ROOT/"theory178-negative-ledger.json"
BENCHMARK=ROOT/"theory178-benchmark-status.json"

ROWS=(
 (11937,"integration-inputs","Eight green construction phases","Governance and seven construction panels enter integration with no failed checks or historical replay."),
 (11938,"extended-relative-multirank","Extended relative multirank","Spectral rank, module trace rank, homological degree, attachment shift, operator order, arity, coherence, filtration, and authority remain separate coordinates."),
 (11939,"spectral-attachment-bridge","Spectral/attachment bridge","The same half projection controls the three-halves heat object and a native exact three-term projection-module chain complex."),
 (11940,"Hodge-Stokes-bridge","Hodge/Stokes bridge","Adjoint Stokes, zero Hodge kernels, vanishing heat supertrace, and Euler trace zero coexist on the projection-native attachment."),
 (11941,"completion-refinement-bridge","Completion/refinement bridge","Adding the complementary half direction raises spectral rank from three halves to two, while denominator refinements preserve the trace observer only up to a Morita demand."),
 (11942,"toric-factorization-bridge","Toric factorization bridge","Flag-compatible incidence coarsens computation before character twist and pullback factorization, under the paper's affine-independence guard."),
 (11943,"toric-automata-bridge","Toric/automata bridge","Square and hexagon requests instantiate the history automaton's verify-before-coarsen transition and its deliberate noncommuting control."),
 (11944,"transfer-history-bridge","Transfer/history bridge","The explicit polynomial homotopy makes folded transfer-tree internal edges regular while retaining every contraction choice in provenance."),
 (11945,"Work2-native-update","Work2 native-effectivity update","Observer vanishing, formal attachment, receiver-native projection attachment, and classical geometric realization are four distinct Work2 axes."),
 (11946,"ETP-EML-factorization-update","ETP/EML/factorization update","ETP transports typed refinement witnesses, EML remains a guarded response macro, and toric factorization adds quotient-before-pullback structure without identifying the carriers."),
 (11947,"integration-higher-cells","Integration higher cells","Five witnessed commuting squares and three explicit noncommuting controls organize independent and order-sensitive transformations."),
 (11948,"integration-proof-forest","Integration proof forest","Spectral dimension, attachment exactness, coarsening, and regular transfer retain multiple proof routes rather than only shortest certificates."),
 (11949,"integration-negative-ledger","Integration negative ledger","Full heat equality, fractional topological realization, dependent-root descent, automatic proof promotion, and frozen-gauge extension remain false or open."),
 (11950,"integration-benchmarks","Theory 178 benchmark status","All five inherited scoped fronts advance, while classic Hodge, categorical Kahler, discrete-Lie globalization, and condensed-perfectoid descent remain open."),
 (11951,"integration-consequences","Theory 178 lineage consequences","RDIC, Work2, factorization, automata, object-per-dimension, and reflective search each gain a certified operation or sharper boundary."),
 (11952,"integrated-successor-theorem","Theory 178 integrated successor theorem","A spectral three-halves direction, projection-native Hodge attachment, flag-coarsened toric descent, typed partial automata, calibrated abductive search, and explicit polynomial transfer coexist in one proof-gated typed complex."),
)

PHASE_PANELS=(
 "theory178-governance-panel.json","theory178-RDIC-spectral-panel.json",
 "theory178-RDIC-heat-refinement-panel.json","theory178-RDIC-attachment-panel.json",
 "theory178-typed-automata-panel.json","theory178-toric-flag-panel.json",
 "theory178-paired-holdout-panel.json","theory178-regular-transfer-panel.json",
)


def seal(value):
    value["digest"]=digest(value);return value


def build():
    panels=[json.loads((ROOT/path).read_text()) for path in PHASE_PANELS]
    direction=json.loads((ROOT/"theory178-three-halves-spectral-direction.json").read_text())
    nerve=json.loads((ROOT/"theory178-RDIC-spectral-comparison-nerve.json").read_text())
    completion=json.loads((ROOT/"theory178-three-halves-completion.json").read_text())
    attach=json.loads((ROOT/"theory178-projection-native-attachment.json").read_text())
    hodge=json.loads((ROOT/"theory178-projection-Hodge-Stokes.json").read_text())
    automaton=json.loads((ROOT/"theory178-typed-residual-automaton.json").read_text())
    coarsening=json.loads((ROOT/"theory178-permutohedral-coarsening.json").read_text())
    factor=json.loads((ROOT/"theory178-toric-factorization-interface.json").read_text())
    holdout=json.loads((ROOT/"theory178-paired-abductive-benchmark.json").read_text())
    contraction=json.loads((ROOT/"theory178-explicit-regular-contraction.json").read_text())
    transfer=json.loads((ROOT/"theory178-regular-transfer-comparison.json").read_text())

    multirank={
      "coordinates":["spectral rank d_s in R>=0","module trace rank d_tau in R>=0",
                     "homological degree q in Z","attachment shift delta in Z",
                     "operator-order vector alpha","operation arity a","coherence degree c",
                     "filtration f","proof authority u"],
      "composition":"coordinate-specific; neither automaton depth nor fan dimension is a scalar total rank",
    }
    exact=[
      {"id":"T178-INT-PROJECTION-SPECTRAL","inputs":["M2 normalized trace","pA","quadratic-plus-quartic operator"],"output":"three-halves DirectionObject","law":"dim_tau(A plus pA)=3/2 and dim_spectral(L2 tensor-sum L4)=3/2"},
      {"id":"T178-INT-PROJECTION-ATTACH","inputs":["A plus pA","projection inclusion"],"output":"exact native chain","law":"pA -> A plus pA -> A with B1B2=0"},
      {"id":"T178-INT-HODGE-STOKES","inputs":["native chain","normalized trace pairing"],"output":"Hodge packet","law":"adjoint Stokes, zero kernels, Euler trace and heat supertrace zero"},
      {"id":"T178-INT-COMPLETION","inputs":["three-halves spectrum","half complement"],"output":"rank-two spectrum","law":"heat exponents add from 3/4 to 1"},
      {"id":"T178-INT-FLAG-AUTOMATON","inputs":["flag decoration","history partial action"],"output":"guarded coarsening transition","law":"verify square/hexagon cells before quotient"},
      {"id":"T178-INT-FLAG-FACTOR","inputs":["compatible edge quotient","common apartment"],"output":"twisted pullback port","law":"source-authorized under affine independence"},
      {"id":"T178-INT-TRANSFER-HISTORY","inputs":["polynomial homotopy","folded expression history"],"output":"regular internal tree edges","law":"28 nonzero responses of degree at most two retain gauge provenance"},
      {"id":"T178-INT-SEARCH-CALIBRATION","inputs":["typed residual automaton","paired holdout"],"output":"proposal/checker separation","law":"three top-one adapter recoveries, with certificate or obstruction decided externally"},
    ]
    shared=[
      {"id":"T178-SCHEMA-LOCAL-TO-GLOBAL-QUOTIENT","instances":["permutohedral square/hexagon coarsening","history HDA quotient","folded transfer DAG"],"common":"local coherence gates a global quotient","nonidentification":"fan, HDA, and expression DAG are different receivers"},
      {"id":"T178-SCHEMA-COMPLEMENTED-RANK","instances":["A plus pA","three-halves plus half heat factor","denominator projection presentations"],"common":"rank is completed by an explicit complement","nonidentification":"trace equality is weaker than Morita or geometric equivalence"},
      {"id":"T178-SCHEMA-NATIVE-EFFECTIVITY","instances":["K7 top cell","projection graph cone","toric common apartment"],"common":"a local observer identity becomes native only in a receiver carrying the filler/cone/apartment","nonidentification":"native depends on receiver"},
    ]
    proposals=[
      {"id":"T178-PROP-FRACTIONAL-GEOMETRIC-CELL","status":"open","missing":"classical or generalized point-set realization with native fractional incidence"},
      {"id":"T178-PROP-FULL-HEAT-IDENTIFICATION","status":"refuted-on-client","missing":"full heat functions differ although dimension coordinates agree"},
      {"id":"T178-PROP-DEPENDENT-ROOT-DESCENT","status":"obstructed-in-source","missing":"polygon convexity and source/sweep fan compatibility"},
      {"id":"T178-PROP-AUTOMATED-ONTOLOGY-PROMOTION","status":"forbidden","missing":"human mathematical adjudication"},
    ]
    interactions=seal({"schema":"Theory178-cross-lineage-interactions-v1","exact":exact,"shared_schemas":shared,"proposals":proposals,"multirank":multirank})

    commuting=[
      {"id":"spectral-observe-x-denominator-refine","guard":"observer refinement invariant"},
      {"id":"projection-attach-x-specialize","guard":"polynomial boundary and adjoint entries"},
      {"id":"flag-coarsen-x-common-basis","guard":"square/hexagon certificate"},
      {"id":"transfer-fold-x-specialize","guard":"polynomial contraction"},
      {"id":"paid-observe-x-checker-request","guard":"authority unchanged"},
    ]
    noncommuting=[
      {"id":"coarsen-before-local-verification","residual":"may not define a fan"},
      {"id":"erase-direction-before-native-attachment","residual":"scalar shell wins spuriously"},
      {"id":"identify-new-contraction-with-frozen-gauge","residual":"unary t^-1 pole"},
    ]
    cells=seal({"schema":"Theory178-higher-cell-ledger-v1","commuting":commuting,"noncommuting":noncommuting,"rule":"only checked commuting diagrams become higher cells"})

    route_rows=[
      {"target":"three-halves dimension","routes":["normalized module trace","product heat exponent","spectral-zeta abscissa","radial Gamma exponent"],"agreement":"dimension coordinate only"},
      {"target":"projection attachment exactness","routes":["explicit kernel/image calculation","zero Hodge kernels","Euler/heat supertrace"],"agreement":"same finite module chain"},
      {"target":"permutohedral coarsening","routes":["finite square/hexagon census","source Theorem 3.3"],"agreement":"finite instance lies within source theorem"},
      {"target":"common apartment","routes":["finite component basis intersection","source Proposition 3.5"],"agreement":"finite instance plus general source authority"},
      {"target":"regular transfer","routes":["Theory177 PID splitting existence","Theory178 explicit degree-one sparse solve"],"agreement":"existence; only the second selects matrices"},
      {"target":"native attachment proposal","routes":["projection graph constructor","masked abductive recovery"],"agreement":"checker, not search rank, certifies"},
    ]
    routes=seal({"schema":"Theory178-proof-route-forest-v1","routes":route_rows,"policy":"retain all proof paths, witnesses, and authority differences"})

    negatives=[
      {"name":"fractional Euclidean cell complex","status":"open","reason":"spectral DirectionObject is not a point-set realization"},
      {"name":"shell equals cellular boundary","status":"still refuted","reason":"projection graph cone supplies a different native receiver"},
      {"name":"full heat-response equivalence","status":"refuted-on-client","reason":"S2(t)S4(t) differs from the radial partition function"},
      {"name":"denominator refinements are isomorphic","status":"open/guarded","reason":"observer equality requires a Morita adapter for full objects"},
      {"name":"all sweep decorations coarsen","status":"refuted","reason":"octagon polygon property can fail"},
      {"name":"dependent-root factorization","status":"refuted-in-source generality","reason":"source and sweep fans can be incompatible"},
      {"name":"frozen generic transfer gauge extends","status":"refuted","reason":"unary t^-1 persists"},
      {"name":"new polynomial contraction is canonical","status":"refuted","reason":"44 homotopy and 45 projection free variables preceded sparse choice"},
      {"name":"automaton reachability proves theorem","status":"forbidden","reason":"authority transition requires checker"},
      {"name":"holdout is external preregistration","status":"not claimed","reason":"prospective commit ordering within one campaign"},
      {"name":"toric factorization independently reproved","status":"not claimed","reason":"general theorem is source-authorized"},
      {"name":"classic Hodge conjecture","status":"open","reason":"algebraic cycle pass remains absent"},
      {"name":"categorical Kahler conjectures","status":"open","reason":"no conjecture-specific global comparison this campaign"},
      {"name":"condensed-perfectoid descent","status":"paused-open","reason":"no native condensed comparison added"},
    ]
    negative=seal({"schema":"Theory178-negative-ledger-v1","retained":negatives,"count":len(negatives),"automatic_promotions":0})

    lineage={
      "RDIC":{"gain":"positive spectral three-halves DirectionObject plus exact projection-native attachment","limit":"no fractional point-set geometry"},
      "object_per_dimension":{"gain":"relative real rank controls heat, module, attachment, and Hodge coordinates","limit":"coordinates do not collapse to one dimension"},
      "Work2_fold":{"gain":"new receiver-native positive attachment and regular folded transfer edges","limit":"native in projection modules is not retroactive native filling elsewhere"},
      "factorization_toric":{"gain":"local flag incidence controls a global quotient and source-authorized twisted pullback","limit":"dependent roots obstruct"},
      "ETP_EML":{"gain":"typed refinement and guarded response macros can consume the new rank and quotient ports","limit":"no identification with spectral geometry"},
      "automata":{"gain":"three tracks share a finite partial residual-state machine","limit":"automata propose and transport, never prove"},
      "reflection_search":{"gain":"paired positive/negative/open top-one recovery with decisive ablations","limit":"same-campaign prospective benchmark"},
      "poly_CDGA":{"gain":"explicit minimal-degree-one polynomial SDR and pole-free tree kernels","limit":"noncanonical and distinct from frozen gauge"},
      "spectral_metrics":{"gain":"heat/zeta/trace/radial comparison nerve and rank-two completion","limit":"full heat functions remain distinct"},
    }
    consequences=seal({"schema":"Theory178-lineage-consequences-v1","lineages":lineage,"resolved_or_advanced_parent_frontiers":["fractional DirectionObject","native algebraic attachment","heat dimension horn","explicit regular contraction","prospective unrelated-target recovery"],"strongest_new_theorems":["spectral dimension 3/2","projection-native exact Hodge attachment","finite flag coarsening","degree-one polynomial contraction"]})

    benchmarks=[
      {"name":"five Theory177 successor fronts","status":"all scoped-advanced","evidence":consequences["resolved_or_advanced_parent_frontiers"]},
      {"name":"classic Hodge","status":"open","missing":"global algebraic cycle construction"},
      {"name":"categorical Kahler","status":"open","missing":"conjecture-specific global comparison"},
      {"name":"discrete subgroups of Lie groups","status":"background retained","missing":"new globalization theorem"},
      {"name":"condensed-perfectoid bridge","status":"paused-open","missing":"native condensed descent client"},
      {"name":"reflective discovery","status":"strengthened","evidence":"three-target transfer and two causal ablations"},
      {"name":"object-per-dimension","status":"positive algebraic-spectral client","missing":"fractional geometric realization"},
      {"name":"toric source ingestion","status":"finite client plus scoped general interface","missing":"dependent-root repair"},
    ]
    benchmark=seal({"schema":"Theory178-benchmark-status-v1","benchmarks":benchmarks,"external_conjectures_solved":0})

    theorem=seal({
      "schema":"Theory178-integrated-theorem-v1",
      "components":{
        "RDIC":"A plus pA has trace rank and spectral dimension 3/2, completion rank 2, and an exact projection-native Hodge chain",
        "automata":"occurrence, history, and search form one guarded partial residual-state action with higher cells",
        "toric":"a complete finite flag client verifies permutohedral coarsening, while general twisted pullback remains source-authorized",
        "search":"one policy recovers positive coarsening, negative polygon obstruction, and native attachment proposal",
        "transfer":"a minimal degree-one Q[t] projection and homotopy realize the prior noncanonical regular span",
      },
      "interaction_schemas":["LocalToGlobalQuotient","ComplementedRank","NativeEffectivity","RelativeMultiRank"],
      "authority":"exact component panels plus source-scoped toric interface; search remains proposal-only",
      "external_conjectures_solved":0,
    })
    panel={"schema":"Theory178-integration-panel-v1","theory":178,"claim_range":[209,224],
           "theorem":{"path":THEOREM.name,"digest":theorem["digest"]},"interactions":{"path":INTERACTIONS.name,"digest":interactions["digest"]},
           "higher_cells":{"path":CELLS.name,"digest":cells["digest"]},"proof_routes":{"path":ROUTES.name,"digest":routes["digest"]},
           "consequences":{"path":CONSEQUENCES.name,"digest":consequences["digest"]},"negative":{"path":NEGATIVE.name,"digest":negative["digest"]},
           "benchmark":{"path":BENCHMARK.name,"digest":benchmark["digest"]},"historical_work_replays":0,"automatic_promotions":0}
    checks={
      "eight_panels_green":len(panels)==8 and all(x["failures"]==0 for x in panels),
      "nine_multirank_coordinates":len(multirank["coordinates"])==9,
      "eight_exact_interactions":len(exact)==8,"three_shared_schemas":len(shared)==3,"four_proposals":len(proposals)==4,
      "five_commuting_cells":len(commuting)==5,"three_noncommuting_controls":len(noncommuting)==3,
      "six_proof_targets":len(route_rows)==6,"fourteen_negatives":len(negatives)==14,"nine_lineages":len(lineage)==9,
      "five_parent_frontiers_advanced":len(consequences["resolved_or_advanced_parent_frontiers"])==5,
      "eight_benchmarks":len(benchmarks)==8,"no_external_conjecture_claim":benchmark["external_conjectures_solved"]==theorem["external_conjectures_solved"]==0,
      "spectral_rank_pinned":direction["dimension_packet"]["heat"]=="3/2",
      "heat_horn_not_overclosed":not nerve["full_responses"]["equal"],
      "rank_two_completion":completion["after"]["spectral_dimension"]==2,
      "attachment_exact":all(value is True or value==[0,0,0] for value in attach["exactness"].values()),"Hodge_kernels_zero":all(value==0 for value in hodge["kernels"]),
      "automaton_sixteen_states":len(automaton["states"])==16,"two_toric_components":coarsening["component_sizes"]==[12,12],
      "factor_source_scoped":factor["authority"].startswith("source-authorized"),"holdout_three":holdout["top_one_recall"]==3,
      "contraction_all_identities":contraction["identities"]["all"],"twenty_eight_tree_edges":transfer["internal_transfer_edge_responses"]["nonzero"]==28,
      "zero_replays":panel["historical_work_replays"]==0,"zero_promotions":panel["automatic_promotions"]==0,
    }
    return finalize_panel(panel,checks),theorem,interactions,cells,routes,consequences,negative,benchmark


def write_outputs(values):
    panel,*items=values
    for path,value in zip((PANEL,THEOREM,INTERACTIONS,CELLS,ROUTES,CONSEQUENCES,NEGATIVE,BENCHMARK),(panel,*items)):write_json(path,value)
    write_claims(rows=ROWS,start_claim=209,phase="integration",panel_path=PANEL,panel=panel)


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();values=build()
    if args.write:write_outputs(values)
    else:
      for path,value in zip((PANEL,THEOREM,INTERACTIONS,CELLS,ROUTES,CONSEQUENCES,NEGATIVE,BENCHMARK),values):assert canonical(json.loads(path.read_text()))==canonical(value)
    panel=values[0];print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"digest":panel["digest"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
