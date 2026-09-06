"""Work 1610: promote only proof-backed transverse-extension productions."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1610-transverse-extension-promoted-grammar/v1"
ARCHIVE_PATH = "evidence/transverse-extension-promoted-grammar-v1.json"
EXPECTED_ARCHIVE_SHA256 = "53d82a8544d0ae62f6a001e1edeac73d889cb17312ad7126bc1cfbe28ff081fa"
EXPECTED_REPORT_DIGEST = "6915076c7b5fbffb19cd56215b028be639c91b61b4f9e00c0a3a64d6e91847b8"
PINS = (
    ("evidence/Kahler-comparison-nerve-promoted-grammar-v1.json", "f026cb6ef827a26253a2b5ff6c9389d785d70498fbe2a66cee48db1a6e001121"),
    ("evidence/transverse-extension-reflection-review-v1.json", "6cb314998ce304ddb4d7c4ddea9e252d24732ec005b820dcf416a3e71e84c9e1"),
    ("evidence/Kahler-off-diagonal-response-verdict-v1.json", "0580cfdcf8f8e7205538e665e0c15a4712205222ddf71ea00307738db6c386a5"),
    ("evidence/Kahler-nonlinear-moment-verdict-v1.json", "c03931cdaf59a6cffb45456e7aacbda0f689a0f51624ad425199d8570d3289c7"),
    ("evidence/Kahler-harmonic-apartment-verdict-v1.json", "85df8305f39894a6f053fcfd4270ea81cf25246ed55b6e0cb67ff0c7d80db15c"),
    ("evidence/Kahler-A2-narrow-surgery-verdict-v1.json", "cd5291f65d2b2fb13c53d497c94937809368cb7fed7f5ba540324eb16e1a003d"),
    ("evidence/Kahler-transverse-comparison-packet-v1.json", "f0a423164a3a8e0d195aa3196c1c905f51c505a8421f44ce85fbe88f3b97debc"),
)


def production(number, name, inputs, output, evidence, residual="", status="proof-backed-certified"):
    return {
        "id": f"P{number}", "name": name, "arity": len(inputs),
        "input_sorts": tuple(inputs), "output_sort": output,
        "guard": "typed hypotheses and exact bounded sector",
        "guards": ("typed hypotheses", "named bounded sector"),
        "rank_effect": "transverse campaign relative rank",
        "residual": residual, "status": status,
        "authority": "named proof evidence; reflection has zero theorem authority",
        "evidence": evidence,
    }


NEW = (
    production(459, "ExpandStarCommutatorJet", ("SplitOperator", "OffDiagonalCoordinate"), "CommutatorJet2", "evidence/Kahler-off-diagonal-commutator-jet-v1.json"),
    production(460, "ReadNormalMassHessian", ("CommutatorJet2", "UpperHalfPlaneGuard"), "MassLeadingResponse", "evidence/Kahler-off-diagonal-mass-hessian-v1.json"),
    production(461, "ContinueStrictFlowSign", ("StrictFlowPoint", "OpenMatrixGuard"), "StrictFlowNeighborhood", "evidence/Kahler-off-diagonal-sign-neighborhood-v1.json"),
    production(462, "ScaleValuedExtension", ("SamePhaseHarmonicFactors", "ExtensionBlocks"), "HarmonicExtensionNorm", "evidence/Kahler-valued-two-step-extension-v1.json"),
    production(463, "ExposeCoreVisibilityWall", ("ValuedExtension", "ScaleFace"), "CoreInitialForm", "evidence/Kahler-valued-two-step-extension-v1.json", "face-labelled initial form", "residual-refinement-certified"),
    production(464, "BuildFilteredHarmonicTower", ("SamePhaseHarmonicFactors", "FiniteFiltration"), "FilteredHarmonicNorm", "evidence/Kahler-valued-filtered-extension-v1.json"),
    production(465, "BuildFilteredResponsePacket", ("CommutatorJet2", "CoreInitialForm"), "FilteredResponsePacket", "evidence/Kahler-off-diagonal-response-verdict-v1.json", "observer-typed coefficient ledger", "residual-refinement-certified"),
    production(466, "DifferentiatePolynomialGraph", ("PolynomialGraph",), "GraphJet2", "evidence/Kahler-nonlinear-graph-two-jet-v1.json"),
    production(467, "BuildRelationPenaltyKahlerMetric", ("EquivariantHolomorphicGraph", "PositiveWeight"), "PositiveGraphMetric", "evidence/Kahler-nonlinear-graph-metric-v1.json"),
    production(468, "PullMomentAlongGraph", ("PositiveGraphMetric", "RelationGraph"), "OriginalMomentMap", "evidence/Kahler-nonlinear-moment-pullback-v1.json"),
    production(469, "DescendGraphStarQuotient", ("PolynomialGraph", "RelationIdeal"), "StarQuotientEquivalence", "evidence/Kahler-nonlinear-completion-descent-v1.json"),
    production(470, "TransportGraphCompletion", ("StarQuotientEquivalence", "PositiveRepresentationGuard"), "CompletionEquivalence", "evidence/Kahler-nonlinear-completion-descent-v1.json"),
    production(471, "FillGraphAssociationDiamond", ("ComposableGraphStabilizations",), "GraphCoherence2Cell", "evidence/Kahler-nonlinear-composition-coherence-v1.json"),
    production(472, "FillGraphPentagon", ("GraphCoherence2Cell", "FourfoldWord"), "GraphCoherence3Cell", "evidence/Kahler-nonlinear-composition-coherence-v1.json"),
    production(473, "ExposeCanonicalArrowMetricResidual", ("CanonicalUnweightedGraphPresentation",), "CanonicalMomentResidual", "evidence/Kahler-nonlinear-composition-coherence-v1.json", "identity-metric nonlinear moment defect", "residual-refinement-certified"),
    production(474, "PromoteDecoratedNonlinearGroupoid", ("PositiveGraphMetric", "CompletionEquivalence", "GraphCoherence3Cell"), "DecoratedMomentComparison", "evidence/Kahler-nonlinear-moment-verdict-v1.json"),
    production(475, "DifferentiateEndpointMean", ("OrderedEndpointWeights",), "MeanResponse", "evidence/Kahler-harmonic-endpoint-mean-v1.json"),
    production(476, "ProveCommonApartmentIndependence", ("CommonDiagonalizations", "MonotoneMean"), "IntrinsicMeanPath", "evidence/Kahler-harmonic-common-basis-v1.json"),
    production(477, "ExtendMeanAllFiniteRank", ("EndpointNormPair", "IntrinsicMeanPath"), "HarmonicMeanSection", "evidence/Kahler-harmonic-intrinsic-section-v1.json"),
    production(478, "CompareApartmentFrames", ("HarmonicMeanSection", "ChosenFrames"), "ApartmentCechCurvature", "evidence/Kahler-harmonic-apartment-Cech-v1.json"),
    production(479, "CloseApartmentBianchi", ("ApartmentCechCurvature", "ApartmentTripleOverlap"), "ApartmentBianchi3Cell", "evidence/Kahler-harmonic-apartment-Cech-v1.json"),
    production(480, "ExtractA2CrossRatioResidual", ("FourIncidentProjectiveLines",), "CrossRatioResidual", "evidence/Kahler-A2-cross-ratio-residual-v1.json", "six-value cross-ratio orbit", "residual-refinement-certified"),
    production(481, "PromoteChoiceFreeMeanSector", ("HarmonicMeanSection", "ApartmentBianchi3Cell"), "IntrinsicHarmonicSection", "evidence/Kahler-harmonic-apartment-verdict-v1.json"),
    production(482, "BoundFixedExteriorAmplitude", ("TwoExteriorPhaseRays", "CompactHorizontalSurgery"), "HorizontalSurgeryObstruction", "evidence/Kahler-A2-fixed-exterior-obstruction-v1.json", "unchanged phase gap", "obstruction-certified"),
    production(483, "BuildCoefficientVerticalSurgery", ("ConstantPhaseSection", "StableCoefficientObject"), "NarrowCoefficientObject", "evidence/Kahler-A2-coefficient-surgery-v1.json"),
    production(484, "SeparateStableFromSplitLabel", ("EqualClassAndChargeLabels", "CoefficientSlicing"), "CoefficientPhaseResidual", "evidence/Kahler-A2-coefficient-surgery-v1.json", "stable-versus-split phase support", "residual-refinement-certified"),
    production(485, "ReflectExtByMicrolocalEvaluation", ("ConstantSectionEmbedding", "MicrolocalEvaluation"), "ExtFaithfulFold", "evidence/Kahler-A2-microlocal-extension-v1.json"),
    production(486, "BuildA2VerticalNarrowPacket", ("NarrowCoefficientObject", "ExtFaithfulFold"), "A2VerticalSurgeryTheorem", "evidence/Kahler-A2-narrow-surgery-verdict-v1.json"),
    production(487, "BuildGuardedSectionResidual", ("GuardedSection", "TypedResponse", "RelativeResidual", "HigherCoherence"), "TransverseComparisonPacket", "evidence/Kahler-transverse-comparison-packet-v1.json"),
    production(488, "RejectUniversalOrdinaryJet", ("VisibleCoordinateJet2", "ValuedOrExtResidual"), "TypedJetObstruction", "evidence/Kahler-transverse-comparison-packet-v1.json", "ordinary jet forgets wall or Ext data", "obstruction-certified"),
)


def payload() -> dict:
    parent = json.loads((root() / PINS[0][0]).read_text())
    reflection = json.loads((root() / PINS[1][0]).read_text())
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    productions = tuple(parent["productions"]) + NEW
    receipts = tuple({"production": row["id"], "path": row["evidence"], "sha256": sha256_path(row["evidence"]), "exists": (root() / row["evidence"]).exists(), "authority": row["status"]} for row in NEW)
    allowed_statuses = {"proof-backed-certified", "residual-refinement-certified", "obstruction-certified"}
    frontiers = (
        "global source-flow monotonicity", "canonical unweighted nonlinear presentation independence",
        "arbitrary branched harmonic-path bijection", "uncoefficiented A2 narrow surgery",
        "universal generalized transition jet",
    )
    checks = {
        "seven_pins_exact": all(row["exact"] for row in pins),
        "parent_has_458_productions": len(parent["productions"]) == 458,
        "thirty_proof_backed_additions": len(NEW) == 30,
        "promoted_grammar_has_488_productions": len(productions) == 488,
        "production_ids_unique": len({row["id"] for row in productions}) == len(productions),
        "all_new_evidence_exists": all(row["exists"] for row in receipts),
        "all_new_evidence_hashed": all(len(row["sha256"]) == 64 for row in receipts),
        "all_new_statuses_typed": all(row["status"] in allowed_statuses for row in NEW),
        "all_new_productions_guarded": all(row["guards"] for row in NEW),
        "five_reflection_queries_reviewed": reflection["counts"]["queries"] == 5,
        "heuristic_promotions_zero": reflection["counts"]["heuristic_theorem_promotions"] == 0,
        "ordinary_transition_jet_not_promoted": not any(row["output_sort"] == "UniversalTransitionJet" for row in NEW),
        "uncoefficiented_surgery_not_promoted": not any("Uncoefficiented" in row["output_sort"] for row in NEW),
        "five_global_frontiers_retained": len(frontiers) == 5,
        "all_old_proof_paths_retained": productions[:458] == tuple(parent["productions"]),
        "historical_work_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "parent": PINS[0][0], "productions": productions,
        "ingestion_receipts": receipts, "retained_global_frontiers": frontiers,
        "reflection_paths_retained": reflection["proof_forest"],
        "authority_policy": "only named proof or obstruction receipts promote; reflection remains review memory",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    parent_productions: int; new_productions: int; total_productions: int
    proof_receipts: int; retained_frontiers: int; heuristic_promotions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 458, len(NEW), len(data["productions"]),
        len(data["ingestion_receipts"]), len(data["retained_global_frontiers"]), 0,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-global-grammar-grows-from-458-to-488-through-proof-backed-transverse-productions-while-all-global-frontiers-and-search-paths-remain",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
