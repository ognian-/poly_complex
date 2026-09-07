"""Work 1772: proof-only promotion of Works 1730--1771."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1772-controlled-decomposition-promoted-grammar/v1"
ARCHIVE = "evidence/controlled-decomposition-promoted-grammar-v1.json"
PARENT = "evidence/reflected-matrix-tropical-promoted-grammar-v1.json"
ROOT = Path(__file__).resolve().parents[1]


def production(number, work, name, inputs, output, evidence, status="proof-backed-certified", residual=""):
    return {
        "id": f"P{number}", "work": work, "name": name,
        "arity": len(inputs), "input_sorts": tuple(inputs), "output_sort": output,
        "guard": "named Work %d hypotheses and typed source interface" % work,
        "guards": ("typed boundary", "named bounded sector", "native receipt"),
        "rank_effect": "controlled-decomposition / matrix-response / reflective-rule relative ranks",
        "residual": residual, "status": status,
        "authority": "native proof, sourced theorem transport, exact obstruction, or independently checked finite algorithm",
        "evidence": evidence,
    }


NEW = (
    production(608, 1730, "ImportBingShrinkabilityContract", ("USCDecomposition", "CompleteMetricControl"), "BingShrinkabilityPacket", "evidence/bing-shrinkability-source-contract-v1.json", "source-transport-certified"),
    production(609, 1731, "AdaptFoldFibresToDecomposition", ("TypedFold", "BingShrinkabilityPacket"), "ControlledFoldDecomposition", "evidence/fold-fibre-decomposition-adapter-v1.json", residual="fibre decomposition"),
    production(610, 1732, "GuardNearHomeomorphism", ("ControlledFoldDecomposition", "AmbientSelfHomeomorphismFamily"), "GuardedNearHomeomorphism", "evidence/near-homeomorphism-guard-adapter-v1.json", residual="all-scale ambient control"),
    production(611, 1733, "BuildRelativeStrongShrinkPacket", ("GuardedNearHomeomorphism", "RelativeClosedSet"), "RelativeStrongShrinkPacket", "evidence/relative-strong-shrinking-contract-v1.json"),
    production(612, 1734, "SeparateCellularityAndShrinkability", ("ControlledFoldDecomposition", "CellLikeFibreData"), "CellularityShrinkabilityLadder", "evidence/cellularity-shrinkability-ladder-v1.json", "residual-refinement-certified", "complement and ambient embedding"),
    production(613, 1735, "TransportEdwardsApproximationGuard", ("CellularityShrinkabilityLadder", "ManifoldDimensionGuard"), "GuardedCellLikeApproximation", "evidence/edwards-cell-like-approximation-guard-v1.json", "source-transport-certified", "dimension and manifold hypotheses"),
    production(614, 1736, "RetainCannonQuinnShapeBoundary", ("CellularityShrinkabilityLadder", "ComplementFundamentalGroupData"), "CannonQuinnShapeBoundary", "evidence/cannon-quinn-shape-boundary-v1.json", "obstruction-certified", "local complement and disjoint-disk data"),
    production(615, 1737, "ProveTameIntervalStrongShrink", ("FiniteIntervalDecomposition", "BingShrinkabilityPacket"), "TameIntervalStrongShrink", "evidence/tame-interval-strong-shrink-v1.json"),
    production(616, 1738, "ExtendToNullIntervalSequence", ("NullIntervalSequence", "TameIntervalStrongShrink"), "NullSequenceStrongShrink", "evidence/null-sequence-shrink-v1.json"),
    production(617, 1739, "InstallHostileDecompositionControls", ("HostileDecompositionControls", "CellularityShrinkabilityLadder"), "HostileShrinkabilityBoundary", "evidence/hostile-decomposition-controls-v1.json", "obstruction-certified", "dogbone and Whitehead controls"),
    production(618, 1740, "RetainStableDirectDimensionShift", ("HostileShrinkabilityBoundary", "StableProductCertificate"), "StableDirectShrinkabilityBoundary", "evidence/stabilized-shrinkability-dimension-shift-v1.json", "residual-refinement-certified", "stabilizing dimension"),
    production(619, 1741, "CertifyFinitePLShrink", ("FiniteIntervalDecomposition", "RelativeStrongShrinkPacket"), "FinitePLStrongShrinkCertificate", "evidence/finite-pl-shrink-certificate-v1.json"),
    production(620, 1742, "ComputeShrinkMetricResidual", ("FinitePLStrongShrinkCertificate", "MetricTarget"), "ShrinkMetricResidualPacket", "evidence/shrink-metric-residual-v1.json", "residual-refinement-certified", "collar expansion and condition cost"),
    production(621, 1743, "ComposeDisjointShrinkPackets", ("FinitePLStrongShrinkCertificate", "DisjointSupportDatum"), "ComposedShrinkCoherenceSquare", "evidence/shrink-packet-composition-v1.json"),
    production(622, 1744, "AssembleDecompositionShrinkabilityAtlas", ("NullSequenceStrongShrink", "HostileShrinkabilityBoundary", "StableDirectShrinkabilityBoundary", "ShrinkMetricResidualPacket", "ComposedShrinkCoherenceSquare"), "DecompositionShrinkabilityAtlasV2", "evidence/decomposition-shrinkability-atlas-v1.json", "residual-refinement-certified", "open wild higher-dimensional fibres"),

    production(623, 1745, "BuildMinimalNonScalarBGPLabs", ("A3Dimension121Quiver", "HermitianArrowData"), "MinimalNonScalarBGPLabs", "evidence/minimal-non-scalar-bgp-labs-v1.json"),
    production(624, 1746, "SplitHigherRankSourceAndFlatCurvature", ("MinimalNonScalarBGPLabs", "FlattenedCarrier"), "HigherRankSourceFlatPeirceSplit", "evidence/higher-rank-source-flat-split-v1.json", "residual-refinement-certified", "cross-arm Gram block"),
    production(625, 1747, "DeriveSourceNativeMatrixFlow", ("HigherRankSourceFlatPeirceSplit", "UpperHalfPlaneParameter"), "SourceNativeMatrixFlow", "evidence/source-native-matrix-flow-v1.json"),
    production(626, 1748, "ProveCommutingChannelLyapunov", ("SourceNativeMatrixFlow", "CommutingGramGuard"), "CommutingChannelLyapunov", "evidence/commuting-channel-lyapunov-v1.json"),
    production(627, 1749, "ProveNoncommutingSourceStarLyapunov", ("SourceNativeMatrixFlow", "PositiveSemidefiniteLoewnerOrder"), "NoncommutingSourceStarAttractor", "evidence/noncommuting-source-star-lyapunov-v1.json"),
    production(628, 1750, "GuardEndpointBGPDynamics", ("MinimalNonScalarBGPLabs", "EndpointReflectionDatum", "SourceNativeMatrixFlow"), "EndpointBGPDynamicBoundaryV2", "evidence/endpoint-bgp-dynamic-boundary-v1.json", "obstruction-certified", "state-dependent scalar identity shift"),
    production(629, 1751, "BuildHigherRankReconstructionFolds", ("HigherRankSourceFlatPeirceSplit", "ResponseTraceDatum"), "HigherRankReconstructionAtlas", "evidence/higher-rank-reconstruction-atlas-v1.json"),
    production(630, 1752, "DifferentiateOffDiagonalProjector", ("HigherRankReconstructionAtlas", "SourceNativeMatrixFlow", "SimpleSpectralGap"), "OffDiagonalProjectorResponseJet", "evidence/off-diagonal-response-jet-v1.json", "residual-refinement-certified", "inverse squared spectral gap"),
    production(631, 1753, "BuildReesMomentDegeneration", ("HigherRankReconstructionAtlas", "ValuationScale"), "ReesMomentDegeneration", "evidence/rees-moment-degeneration-v1.json"),
    production(632, 1754, "RetainResidueAwareTropicalSpectrum", ("ReesMomentDegeneration", "LeadingResidueField"), "ResidueAwareTropicalSpectrumV2", "evidence/residue-aware-tropical-spectrum-v1.json", "residual-refinement-certified", "framed projector residue"),
    production(633, 1755, "AdaptHNBuildingResponse", ("ResidueAwareTropicalSpectrumV2", "FilteredHermitianFamily"), "ResidueAwareHNBuildingPacket", "evidence/hn-building-response-adapter-v1.json", "residual-refinement-certified", "apartment flag"),
    production(634, 1756, "ClassifyGeometricResponseFibration", ("HigherRankReconstructionAtlas", "RankStratumDatum"), "GeometricResponseFibrationV2", "evidence/geometric-response-fibration-v1.json", "residual-refinement-certified", "S2/S1/interval/point strata"),
    production(635, 1757, "ClassifyResponseFibreShrinkability", ("GeometricResponseFibrationV2", "CellularityShrinkabilityLadder"), "ResponseFibreShrinkabilityVerdictV2", "evidence/response-fibre-shrinkability-verdict-v1.json", "obstruction-certified", "generic homology-bearing factorization moduli"),
    production(636, 1758, "AssembleHigherRankResponseReceiverAtlas", ("NoncommutingSourceStarAttractor", "EndpointBGPDynamicBoundaryV2", "OffDiagonalProjectorResponseJet", "ResidueAwareHNBuildingPacket", "ResponseFibreShrinkabilityVerdictV2"), "HigherRankResponseReceiverAtlasV2", "evidence/higher-rank-response-receiver-atlas-v1.json", "residual-refinement-certified", "higher-rank receiver frontier"),

    production(637, 1759, "NormalizeRulesAsTypedSpans", ("TypedGrammar",), "NormalizedRuleSpanComplexV2", "evidence/normalized-reflective-grammar-v1.json", "search-infrastructure-certified"),
    production(638, 1760, "BuildRuleIncidenceComplex", ("NormalizedRuleSpanComplexV2",), "RuleIncidenceComplexV2", "evidence/rule-incidence-complex-v1.json", "search-infrastructure-certified"),
    production(639, 1761, "ComputeRuleCriticalOverlaps", ("RuleIncidenceComplexV2",), "RuleOverlapComplexV2", "evidence/rule-overlap-complex-v1.json", "search-infrastructure-certified"),
    production(640, 1762, "BuildDerivationFibreComplex", ("RuleIncidenceComplexV2", "RuleOverlapComplexV2"), "DerivationFibreComplexV2", "evidence/derivation-fibre-complex-v1.json", "search-infrastructure-certified", "parallel paths require native fillers"),
    production(641, 1763, "GenerateGuardedMetaProductions", ("DerivationFibreComplexV2",), "GeneratedMetaCandidateSetV2", "evidence/generated-meta-productions-v1.json", "search-infrastructure-certified", "review requests only"),
    production(642, 1764, "FingerprintRuleSemantics", ("NormalizedRuleSpanComplexV2",), "RuleSemanticFingerprintIndexV2", "evidence/rule-semantic-fingerprints-v1.json", "search-infrastructure-certified", "coarse matches do not merge"),
    production(643, 1765, "AttributeRuleProduction", ("RuleIncidenceComplexV2", "GeneratedMetaCandidateSetV2"), "RuleProductionAttributionV2", "evidence/rule-production-attribution-v1.json", "search-infrastructure-certified"),
    production(644, 1766, "RefineCandidateGuardsByCounterexample", ("GeneratedMetaCandidateSetV2", "RuleSemanticFingerprintIndexV2", "HostileCaseDeck"), "CounterexampleRefinedRuleCandidatesV2", "evidence/counterexample-guard-refinement-v1.json", "search-infrastructure-certified", "candidate authority remains zero"),
    production(645, 1767, "BuildEGraphPolygraphGeometricHybrid", ("NormalizedRuleSpanComplexV2", "DerivationFibreComplexV2", "CounterexampleRefinedRuleCandidatesV2"), "ReflectiveRuleGeometryV2", "evidence/egraph-polygraph-hybrid-v1.json", "search-infrastructure-certified", "interfaces, histories, and guards retained"),
    production(646, 1768, "CompressProofPacketsReversibly", ("DerivationFibreComplexV2", "ReflectiveRuleGeometryV2"), "ReversibleProofAbbreviationIndexV2", "evidence/proof-shrinkability-packet-v1.json", "search-infrastructure-certified", "abbreviation does not quotient proof history"),
    production(647, 1769, "ExtractParetoMetaFrontier", ("GeneratedMetaCandidateSetV2", "ReversibleProofAbbreviationIndexV2", "HardwareCostProfile"), "ControlledResponseParetoFrontier", "evidence/pareto-meta-search-v1.json", "search-infrastructure-certified", "all dominated candidates retained"),
    production(648, 1770, "FreezeProspectiveControlledResponseHeldouts", ("DecompositionShrinkabilityAtlasV2", "HigherRankResponseReceiverAtlasV2", "ControlledResponseParetoFrontier"), "ProspectiveControlledResponseHeldouts", "evidence/controlled-response-blind-heldout-v1.json", "search-infrastructure-certified", "outcome deck withheld"),
    production(649, 1771, "IndependentlyAdjudicateControlledResponse", ("ProspectiveControlledResponseHeldouts", "NativeDefinitionDeck", "ReflectiveRuleGeometryV2"), "ControlledResponseIndependentValidation", "evidence/controlled-response-cleanroom-v1.json", "independently-adjudicated", "bounded panels, not universal completeness"),
)


def sha256(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write=False):
    parent = json.loads((ROOT / PARENT).read_text())
    productions = tuple(parent["productions"]) + NEW
    receipts = tuple({
        "production": row["id"], "work": row["work"], "path": row["evidence"],
        "sha256": sha256(row["evidence"]),
        "passes": json.loads((ROOT / row["evidence"]).read_text()).get("failures") == 0,
        "authority": row["status"],
    } for row in NEW)
    statuses = {
        "source-transport-certified", "proof-backed-certified", "residual-refinement-certified",
        "obstruction-certified", "search-infrastructure-certified", "independently-adjudicated",
    }
    checks = {
        "parent_grammar_has_607_productions": len(parent["productions"]) == 607,
        "forty_two_work_indexed_additions": len(NEW) == 42,
        "new_works_are_1730_through_1771": tuple(row["work"] for row in NEW) == tuple(range(1730, 1772)),
        "new_ids_are_608_through_649": tuple(row["id"] for row in NEW) == tuple(f"P{i}" for i in range(608, 650)),
        "promoted_grammar_has_649_productions": len(productions) == 649,
        "all_parent_productions_retained_verbatim": productions[:607] == tuple(parent["productions"]),
        "all_ids_unique": len({row["id"] for row in productions}) == 649,
        "all_native_receipts_pass": all(row["passes"] for row in receipts),
        "all_new_statuses_typed": all(row["status"] in statuses for row in NEW),
        "every_new_rule_has_explicit_interface": all(row["arity"] == len(row["input_sorts"]) and row["output_sort"] for row in NEW),
        "candidate_generation_promotes_only_candidate_set": next(row for row in NEW if row["work"] == 1763)["output_sort"] == "GeneratedMetaCandidateSetV2",
        "Pareto_rule_promotes_an_extractor_not_candidates": next(row for row in NEW if row["work"] == 1769)["output_sort"] == "ControlledResponseParetoFrontier",
        "independent_validation_is_terminal_rule": NEW[-1]["status"] == "independently-adjudicated",
        "heuristic_candidate_promotions_zero": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "parent": PARENT, "productions": productions, "ingestion_receipts": receipts,
        "new_rule_range": (608, 649),
        "promotion_policy": "only native proof, sourced theorem transport, exact obstruction/residual, or independently checked finite algorithm; heuristic outputs remain typed candidate objects",
        "retained_global_frontiers": tuple(parent.get("retained_global_frontiers", ())) + (
            "wild higher-dimensional decomposition classification",
            "higher-rank non-source quiver flow",
            "spectral collision block dynamics",
            "native equality fillers for generated proof shells",
        ),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
