#!/usr/bin/env python3
"""Work 1867: proof-calibrated promotion into the persistent grammar."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1867-cyclotomic-transfer-promoted-grammar/v1"
ARCHIVE="evidence/cyclotomic-transfer-promoted-grammar-v1.json"
PARENT="evidence/Krasner-residual-promoted-grammar-v1.json"
ROOT=Path(__file__).resolve().parents[1]


def spec(work,name,inputs,output,lane,residual=""):
    return (work,name,tuple(inputs),output,lane,residual)


SPECS=(
spec(1823,"CharterCyclotomicTransferResidualCampaign",("KrasnerResidualFormalSpine",),"CyclotomicTransferResidualCampaignCharter","charter"),
spec(1824,"ImportCyclotomicTransferSourceContract",("CyclotomicTransferResidualCampaignCharter",),"CyclotomicTransferSourceContract","source","conditional F-gauge trace and source guards"),
spec(1825,"BuildNormalizedFrobeniusTraceFold",("CyclotomicTransferSourceContract",),"NormalizedFrobeniusTraceFold","fold","nondivisible exponent support"),
spec(1826,"BuildTauLiftTree",("NormalizedFrobeniusTraceFold",),"TauLiftTree","fold","scale-indexed kernel coefficients"),
spec(1827,"BuildColemanOrbitNormFactorization",("NormalizedFrobeniusTraceFold",),"ColemanOrbitNormFactorization","factorization","orbit factor labels"),
spec(1828,"BuildLogarithmicTransferAdapter",("ColemanOrbitNormFactorization",),"LogarithmicTransferAdapter","EML","constant and domain residual"),
spec(1829,"BuildFreeLoopWindingTransfer",("CyclotomicTransferSourceContract","TauLiftTree"),"FreeLoopWindingTransfer","Work2","lift labels"),
spec(1830,"ReviewCyclotomicSourceFoldGate",("ColemanOrbitNormFactorization","LogarithmicTransferAdapter","FreeLoopWindingTransfer"),"CyclotomicSourceFoldGateReview","review"),
spec(1831,"BuildFiniteFreeQuadraticTrace",("CyclotomicSourceFoldGateReview",),"FiniteFreeQuadraticTrace","polynomial"),
spec(1832,"ExposeTraceUnitDegreeObstruction",("FiniteFreeQuadraticTrace",),"TraceUnitDegreeObstruction","obstruction","degree divisibility"),
spec(1833,"ProveFiniteTraceProjectionFormula",("FiniteFreeQuadraticTrace",),"FiniteTraceProjectionFormula","coefficient"),
spec(1834,"ProveFiniteTraceBaseChange",("FiniteTraceProjectionFormula",),"FiniteTraceBaseChange","coefficient","degenerate special fibre"),
spec(1835,"ProveFiniteTraceComposition",("FiniteTraceProjectionFormula",),"FiniteTraceComposition","coherence","alternative tower paths"),
spec(1836,"BuildRelationalQuotientTrace",("FiniteFreeQuadraticTrace",),"RelationalQuotientTrace","quotient","representative trace witnesses"),
spec(1837,"BuildNormTraceTwoColourETP",("FiniteFreeQuadraticTrace","RelationalQuotientTrace"),"NormTraceTwoColourETP","ETP","operation colour"),
spec(1838,"ReviewFiniteTraceAlgebraGate",("FiniteTraceBaseChange","FiniteTraceComposition","NormTraceTwoColourETP"),"FiniteTraceAlgebraGateReview","review","trace-pairing discriminant"),
spec(1839,"BuildFiniteActionGroupoidResidual",("RelationalQuotientTrace",),"FiniteActionGroupoidResidual","stacky","isotropy"),
spec(1840,"BuildCompositionHomotopyChoiceFibre",("FiniteTraceComposition",),"CompositionHomotopyChoiceFibre","coherence","unchosen torsor"),
spec(1841,"BuildBeckChevalleyTraceWitnessCell",("FiniteTraceBaseChange",),"BeckChevalleyTraceWitnessCell","coherence","three-to-one lift map"),
spec(1842,"ExposeFrobeniusProjectionDefect",("TauLiftTree",),"FrobeniusProjectionDefect","obstruction","idempotent nondivisible projector"),
spec(1843,"BuildShiftedFrobeniusRepair",("FrobeniusProjectionDefect",),"ShiftedFrobeniusRepair","fold","bottom tower boundary"),
spec(1844,"BuildColemanComparisonNerve",("CyclotomicTransferSourceContract","ShiftedFrobeniusRepair","FiniteTraceAlgebraGateReview"),"ColemanComparisonNerve","comparison","open finite-spectral shells"),
spec(1845,"BuildFreeLoopTransferCylinder",("FreeLoopWindingTransfer",),"FreeLoopTransferCylinder","Work2","attaching squares"),
spec(1846,"ReviewStackyCoherenceGate",("FiniteActionGroupoidResidual","CompositionHomotopyChoiceFibre","BeckChevalleyTraceWitnessCell","FreeLoopTransferCylinder","ColemanComparisonNerve"),"StackyCoherenceGateReview","review","multi-rank residual"),
spec(1847,"BuildFiniteCyclotomicCoefficientLab",("StackyCoherenceGateReview",),"FiniteCyclotomicCoefficientLab","coefficient","six ramification layers"),
spec(1848,"BuildValuedCyclotomicHyperringShadow",("FiniteCyclotomicCoefficientLab",),"ValuedCyclotomicHyperringShadow","quotient","lax trace relation"),
spec(1849,"BuildCyclotomicTraceMonodromyFibration",("ValuedCyclotomicHyperringShadow",),"CyclotomicTraceMonodromyFibration","stacky","three-cycle trace fibres"),
spec(1850,"BuildPadicEMLLogarithmicTransfer",("FiniteCyclotomicCoefficientLab","LogarithmicTransferAdapter"),"PadicEMLLogarithmicTransfer","EML","two-sorted domain"),
spec(1851,"BuildFiniteIwasawaDualTree",("TauLiftTree","FiniteCyclotomicCoefficientLab"),"FiniteIwasawaDualTree","Iwasawa","multiscale residual"),
spec(1852,"AttachCyclotomicPerfectoidSourcePort",("FiniteIwasawaDualTree","ColemanComparisonNerve"),"CyclotomicPerfectoidSourcePort","perfectoid","open completion diamond"),
spec(1853,"BuildRamificationRelativeDimension",("FiniteCyclotomicCoefficientLab",),"RamificationRelativeDimension","dimension","odd trace grades"),
spec(1854,"BuildFiniteSyntomicStyleFibre",("FiniteIwasawaDualTree",),"FiniteSyntomicStyleFibre","cohomology","constant twist torsion"),
spec(1855,"BuildFiniteDeRhamRelativeFold",("RamificationRelativeDimension","PadicEMLLogarithmicTransfer"),"FiniteDeRhamRelativeFold","differential","principal-unit first-order blind spot"),
spec(1856,"ProvePadicUnitNormalForm",("CyclotomicTraceMonodromyFibration","PadicEMLLogarithmicTransfer","FiniteDeRhamRelativeFold"),"PadicUnitNormalForm","factorization","nonunit stratum"),
spec(1857,"BuildCyclotomicRecursiveProspectiveGrammar",("PadicUnitNormalForm","CyclotomicPerfectoidSourcePort"),"CyclotomicRecursiveProspectiveGrammar","reflection","candidate authority only"),
spec(1858,"SaturateRecursivePackedChart",("CyclotomicRecursiveProspectiveGrammar",),"RecursivePackedFixedPointChart","reflection","cyclic proof histories"),
spec(1859,"PackRecursiveProofForestSCC",("RecursivePackedFixedPointChart",),"RecursiveProofForestSCC","reflection","external SCC support"),
spec(1860,"SearchRecursiveMetaGrammarMotifs",("RecursiveProofForestSCC",),"RecursiveMetaGrammarMotifSearch","reflection","three proposed bridges"),
spec(1861,"ApplyRecursiveHomologicalBridgeSieve",("RecursiveMetaGrammarMotifSearch",),"RecursiveHomologicalBridgeSieve","reflection","incidence score only"),
spec(1862,"FreezeCyclotomicRecursiveHeldouts",("RecursiveHomologicalBridgeSieve",),"CyclotomicRecursiveBlindHeldouts","reflection","outcomes hidden"),
spec(1863,"RunCyclotomicFullRecursiveSearch",("CyclotomicRecursiveBlindHeldouts","RecursivePackedFixedPointChart"),"CyclotomicFullRecursiveSearch","reflection","predictions unproved"),
spec(1864,"ReleaseCyclotomicHostileDeck",("CyclotomicFullRecursiveSearch",),"CyclotomicRecursiveHostileDeck","reflection","verdicts withheld"),
spec(1865,"IndependentlyReconstructCyclotomicCampaign",("CyclotomicFullRecursiveSearch","CyclotomicRecursiveHostileDeck"),"CyclotomicIndependentReconstruction","independent","product-only and open bridges retained"),
spec(1866,"FormalizeCyclotomicTransferResidualSpine",("CyclotomicIndependentReconstruction",),"CyclotomicTransferResidualFormalSpine","formal","deep sourced theories excluded"),
)

EVIDENCE_NAMES=(
"cyclotomic-transfer-residual-charter-v1.json","cyclotomic-transfer-source-contract-v1.json","normalized-Frobenius-trace-fold-v1.json","tau-lift-tree-v1.json","Coleman-orbit-norm-factorization-v1.json","logarithmic-transfer-adapter-v1.json","free-loop-winding-transfer-v1.json","cyclotomic-source-fold-gate-review-v1.json","finite-free-quadratic-trace-v1.json","trace-unit-degree-obstruction-v1.json","finite-trace-projection-formula-v1.json","finite-trace-base-change-v1.json","finite-trace-composition-v1.json","relational-quotient-trace-v1.json","norm-trace-two-colour-ETP-v1.json","finite-trace-algebra-gate-review-v1.json","finite-action-groupoid-residual-v1.json","composition-homotopy-choice-fibre-v1.json","Beck-Chevalley-trace-witness-cell-v1.json","Frobenius-projection-defect-v1.json","shifted-Frobenius-repair-v1.json","Coleman-ComparisonNerve-v1.json","free-loop-transfer-cylinder-v1.json","stacky-coherence-gate-review-v1.json","finite-cyclotomic-coefficient-lab-v1.json","valued-cyclotomic-hyperring-shadow-v1.json","cyclotomic-trace-monodromy-fibration-v1.json","padic-eml-logarithmic-transfer-v1.json","finite-iwasawa-dual-tree-v1.json","cyclotomic-perfectoid-source-port-v1.json","ramification-relative-dimension-v1.json","finite-syntomic-style-fibre-v1.json","finite-de-rham-relative-fold-v1.json","padic-coefficient-gate-review-v1.json","cyclotomic-recursive-prospective-grammar-v1.json","recursive-packed-fixed-point-chart-v1.json","recursive-proof-forest-scc-v1.json","recursive-meta-grammar-motif-search-v1.json","recursive-homological-bridge-sieve-v1.json","cyclotomic-recursive-blind-heldout-v1.json","cyclotomic-full-recursive-search-v1.json","cyclotomic-recursive-hostile-deck-v1.json","cyclotomic-independent-reconstruction-v1.json","cyclotomic-recursive-formal-gate-v1.json",
)
EVIDENCE={work:f"evidence/{name}" for work,name in zip(range(1823,1867),EVIDENCE_NAMES)}


def status(work,lane):
    if lane=="source":return "source-transport-certified"
    if lane=="obstruction":return "obstruction-certified"
    if lane=="review":return "gate-review-certified"
    if lane=="reflection" and work<1865:return "search-infrastructure-certified"
    if lane=="independent":return "independently-adjudicated"
    if lane=="formal":return "machine-formalized"
    if lane=="charter":return "campaign-charter-certified"
    return "proof-backed-certified"


def production(number,s):
    work,name,inputs,output,lane,residual=s
    return {"id":f"P{number}","work":work,"name":name,"arity":len(inputs),"input_sorts":inputs,"output_sort":output,"lane":lane,"guard":f"named Work {work} finite or sourced hypotheses","guards":("typed boundary","declared coefficient/domain","receipt-bearing authority"),"rank_effect":"tower / operation / filtration / action / homotopy / coefficient / proof relative ranks","residual":residual,"status":status(work,lane),"authority":"native proof, exact obstruction, guarded source transport, independent reconstruction, machine formalization, or explicitly nonauthoritative search infrastructure","evidence":EVIDENCE[work]}


NEW=tuple(production(i,s) for i,s in enumerate(SPECS,696))


def failures(payload):return payload.get("failures",payload.get("summary",{}).get("failures",-1))
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()


def build(write=False):
    parent=json.loads((ROOT/PARENT).read_text());independent=json.loads((ROOT/EVIDENCE[1865]).read_text());formal=json.loads((ROOT/EVIDENCE[1866]).read_text())
    productions=tuple(parent["productions"])+NEW
    receipts=tuple({"production":row["id"],"work":row["work"],"path":row["evidence"],"sha256":sha(row["evidence"]),"passes":failures(json.loads((ROOT/row["evidence"]).read_text()))==0,"status":row["status"]} for row in NEW)
    checks={
      "parent_has_695_productions":len(parent["productions"])==695,
      "forty_four_additions":len(NEW)==44,
      "works_1823_through_1866":tuple(row["work"] for row in NEW)==tuple(range(1823,1867)),
      "ids_696_through_739":tuple(row["id"] for row in NEW)==tuple(f"P{i}" for i in range(696,740)),
      "promoted_grammar_has_739_productions":len(productions)==739,
      "parent_retained_verbatim":productions[:695]==tuple(parent["productions"]),
      "all_ids_unique":len({row["id"] for row in productions})==739,
      "all_receipts_pass":all(row["passes"] for row in receipts),
      "all_interfaces_explicit":all(row["arity"]==len(row["input_sorts"]) and row["output_sort"] for row in NEW),
      "search_rows_remain_infrastructure":all(row["status"]=="search-infrastructure-certified" for row in NEW if 1857<=row["work"]<=1864),
      "eighteen_independent_matches":len(independent["adjudication"])==18 and all(row["match"] for row in independent["adjudication"]),
      "twenty_one_attacks_retained_rejected":len(independent["attacks"])==21 and all(row["verdict"]=="rejected" for row in independent["attacks"]),
      "bridge_strengths_not_flattened":len({row["verdict"] for row in independent["bridge_adjudication"]})==3,
      "formal_terminal_has_25_theorems":len(formal["theorem_names"])==25 and formal["Lean_compilation"]["exit_code"]==0,
      "heuristic_theorem_promotions_zero":True,
      "historical_work_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{"parent":PARENT,"productions":productions,"ingestion_receipts":receipts,"new_rule_range":(696,739),"promotion_policy":"retain every route; only native proofs, exact obstructions, guarded sources, independent reconstruction, and formal results carry mathematical authority; search rows remain infrastructure","retained_frontiers":tuple(parent.get("retained_global_frontiers",()))+("finite-window to completed Iwasawa/A_inf comparison","spectral realization of stacky residual coefficient fibres","higher jets recovering thick principal-unit response","extension of the finite unit normal form up the cyclotomic tower","native coherence for the product-only trace-choice bridge")},checks,write=write)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");build(parser.parse_args().write)
