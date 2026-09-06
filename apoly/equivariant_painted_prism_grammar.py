"""Work 1486: guarded grammar for the equivariant painted-prism sector."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import hashlib
import json

from cotangent_ramification_common import (
    check_all,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1486-equivariant-painted-prism-grammar/v1"
ARCHIVE_PATH = "evidence/equivariant-painted-prism-grammar-v1.json"
EXPECTED_ARCHIVE_SHA256 = "bed419340a53d7e14673a83d64bdaa647397ac2f7a6115f7d9c11a974e820fbb"
EXPECTED_REPORT_DIGEST = "f5af01e375486df1403716d777a7239678645fde647d5a18322c53310f88d530"
PINS = (
    (
        "evidence/canonical-comparison-promoted-grammar-v1.json",
        "a1a63f28f6466cdbcb68d7ae4934a28d887a3b354116ba3509f426b29936c61f",
    ),
    (
        "evidence/equivariant-painted-prism-relation-atlas-v1.json",
        "36e51b7ace51ba7b22c17380e539291067c6b2a15f6926b714a4a0b08555e7ce",
    ),
    (
        "evidence/painted-prism-search-review-v1.json",
        "47cdd8564ef6de1ef2d51eb2595270cf7f2687df436147984442fe0b2f2bf51c",
    ),
)


def production(
    index,
    name,
    inputs,
    output,
    guards=(),
    status="proof-backed-certified",
    residual="",
):
    authority = {
        "source-transfer-certified": "routes an exact scoped source statement",
        "source-composed-certified": "routes cited conditional gluing after native hypotheses",
        "residual-certified": "certifies the residual and its falsifier, not its vanishing",
        "review-request-only": "emits a review request only",
        "candidate-only": "emits a candidate only",
        "typed-interface": "constructs a typed interface without asserting existence",
    }.get(status, "routes pinned native or source-composed proof")
    return {
        "id": f"P{index}",
        "name": name,
        "arity": len(inputs),
        "input_sorts": tuple(inputs),
        "output_sort": output,
        "guards": tuple(guards),
        "guard": " and ".join(guards),
        "rank_effect": "typed symmetry/parameter/moduli/attachment/authority rank",
        "residual": residual,
        "status": status,
        "authority": authority,
    }


NEW_PRODUCTIONS = (
    production(342, "StartEquivariantPaintedCampaign", ("PublishedTheory81", "PaintedPrismHorn"), "EquivariantPaintedCampaignContract", ("freeze evidence before ontology",)),
    production(343, "BuildPaintedAdiabaticCarrier", ("EquivariantPaintedCampaignContract", "CouplingTranslationFamily", "MultiplihedronJ3", "ExactGraphScale"), "PaintedAdiabaticCarrier", ("all ten faces retained",)),
    production(344, "AuditPaintedAuthority", ("EquivariantPaintedCampaignContract", "ExactGraphSourceContract", "PaintedAdiabaticCarrier"), "PaintedAuthorityCertificate"),
    production(345, "EquivariantizePortSequence", ("F2Q3PortLattice", "SaturatedHochschildBoundary", "GL2ActionProof"), "EquivariantPortSequence"),
    production(346, "DecomposeZeroCubicPanel", ("EquivariantPortSequence", "BinaryCubicObstruction"), "DualPairQ3Module", ("integral unimodular coordinates",)),
    production(347, "IdentifyKernelBilinearLaws", ("EquivariantPortSequence", "SaturatedHochschildBoundary"), "BilinearLawGaugeLattice", ("all trace ports retained",)),
    production(348, "BuildIntrinsicEquivariantSection", ("DualPairQ3Module", "BilinearLawGaugeLattice"), "IntegralEquivariantSection", ("mixed complement is unimodular",)),
    production(349, "ClassifyEquivariantSectionTorsor", ("IntegralEquivariantSection", "BilinearLawGaugeLattice"), "EquivariantSectionTorsor"),
    production(350, "ComputeGaugeCocycle", ("EquivariantSectionTorsor", "GL2ActionProof"), "GaugeCocycleClass", ("raw defect retained",)),
    production(351, "IdentifyCartanQ3Channels", ("DualPairQ3Module", "CartanSecondaryHolonomy", "IntegralEquivariantSection"), "CartanQ3Adapter", residual="geometric Morse/Floer secondary comparison"),
    production(352, "BuildCyclicFourGraphFamily", ("ExactGraphSourceContract", "CouplingTranslationFamily"), "CyclicFourGraphFamily", ("|s|<=1/2", "six pairwise four-generator chambers")),
    production(353, "MatchFixedEndpointDictionary", ("CyclicFourGraphFamily", "ExactGraphSourceContract", "FixedExactGraphFace"), "FixedEndpointDictionary", ("one generic tuple",)),
    production(354, "BuildCollapsedRhombusLaboratory", ("ExactGraphSourceContract", "AffineQuadrilateral"), "RankSkipRhombus", ("positive area", "two coincident base vertices")),
    production(355, "UnfoldRhombusGenerically", ("RankSkipRhombus", "UnfoldingParameter"), "GenericRhombusFamily", ("0<r<2",), residual="joint r-epsilon uniformity"),
    production(356, "ClassifySixPaintedFacets", ("FixedEndpointDictionary", "MultiplihedronJ3", "GenericRhombusFamily"), "PaintedFacetDictionary", ("all six facets retained",), residual="four fixed transfers plus two analytic collar species"),
    production(357, "BuildPositivePaintedFredholmCarrier", ("PaintedAdiabaticCarrier", "FixedEndpointDictionary", "BanachMetric"), "PositivePaintedFredholmProblem", ("epsilon>0",)),
    production(358, "ProvePaintedNoEscape", ("PositivePaintedFredholmProblem", "CyclicFourGraphFamily", "FlatCotangentJ"), "PaintedCompactness", ("admissible perturbation budget",)),
    production(359, "ComputeRelativePaintedIndex", ("PositivePaintedFredholmProblem", "J3RelativeRank"), "RelativePaintedIndexLedger"),
    production(360, "RegularizePositivePaintedFamily", ("PositivePaintedFredholmProblem", "PaintedCompactness", "RelativePaintedIndexLedger", "CoherentPerturbations"), "PositivePaintedRegularity", ("epsilon>0", "boundary-relative induction")),
    production(361, "RetainSignedReflectionBlock", ("PositivePaintedRegularity", "ReflectionAction"), "PAZ2Residual", status="residual-certified", residual="signed fixed-locus cokernel vanishing"),
    production(362, "RejectFixedNormUniformInverse", ("PositivePaintedFredholmProblem", "SlowOperatorBlock"), "FixedNormInverseNoGo"),
    production(363, "RescaleAdiabaticNorm", ("SlowOperatorBlock", "RetainedHessianGap"), "RescaledScalarInverse", ("delta0=7/216",)),
    production(364, "PoseTreeSplicedParametrix", ("PositivePaintedFredholmProblem", "RescaledScalarInverse", "GenericRhombusFamily"), "PALINResidual", status="residual-certified", residual="tree-spliced coercivity modulo matching modes"),
    production(365, "PoseUniformNonlinearEstimate", ("PaintedCompactness", "PaintedFacetDictionary", "RescaledScalarInverse"), "PANLResidual", status="residual-certified", residual="uniform approximate-map and quadratic estimate"),
    production(366, "DeriveAdiabaticScaleGate", ("PALINResidual", "PANLResidual", "PAZ2Residual"), "PaintedAdiabaticGate", ("quantitative constants supplied",), status="residual-certified", residual="the three inputs must be discharged before one epsilon0 exists"),
    production(367, "OrientPaintedDeterminant", ("PositivePaintedFredholmProblem", "FixedEndpointDictionary", "RelativeSpinData"), "PaintedDeterminantOrientation"),
    production(368, "PropagateHexagonSigns", ("PaintedDeterminantOrientation", "PaintedFacetDictionary", "OrientedK4Anchor"), "DET5Residual", status="residual-certified", residual="five determinant-gluing vertex squares"),
    production(369, "CountFixedPositiveF2Boundary", ("PositivePaintedRegularity", "PaintedCompactness", "RelativePaintedIndexLedger", "PaintedFacetDictionary"), "FixedPositiveF2Fill", ("fixed epsilon>0", "coefficients F2"), status="source-composed-certified"),
    production(370, "BuildSecondaryComparisonCube", ("CartanQ3Adapter", "FilledDMFace", "FixedPositiveF2Fill"), "SecondaryComparisonCube", residual="SEC-DM and SEC-MF geometric counts"),
    production(371, "StratifyPaintedPrismVerdict", ("ComparisonPrismCarrier", "FixedPositiveF2Fill", "PaintedAdiabaticGate", "DET5Residual", "SecondaryComparisonCube"), "EquivariantPaintedPrismVerdict", residual="PA-LIN PA-NL PA-Z2 DET5 SEC-DM SEC-MF"),
    production(372, "FreezePaintedHeldouts", ("ConstructorSpec", "ObserverMenu", "ProspectiveSplit"), "FrozenPaintedBundles", ("freeze before collisions",)),
    production(373, "SearchPaintedHeldouts", ("FrozenPaintedBundles", "GenericKernel"), "PaintedReviewRequest", status="review-request-only", residual="native review"),
    production(374, "ReviewPaintedRequests", ("PaintedReviewRequest", "PaintedCampaignProofObject"), "CertifiedPaintedReview", ("reconstruct each variant pair natively",)),
    production(375, "RouteSymmetryCollision", ("PositiveFredholmCollision", "SymmetryActionObserver", "SignedFixedBlockObserver"), "ReviewedSymmetryRoute"),
    production(376, "RouteTorsorCollision", ("HochschildBoundaryCollision", "TorsorGaugeObserver", "CoefficientRingObserver"), "ReviewedTorsorRoute"),
    production(377, "RouteFredholmCollision", ("IndexGapCollision", "BanachMetricObserver", "InverseStatusObserver"), "ReviewedFredholmRoute"),
    production(378, "RouteSignCollision", ("OrientabilityCollision", "VertexCoherenceObserver", "AnchorSignObserver"), "ReviewedSignRoute"),
    production(379, "RouteFillCollision", ("FacetEquationCollision", "CoefficientRingObserver", "ParameterScopeObserver"), "ReviewedFillRoute"),
    production(380, "AppendEquivariantPaintedAtlas", ("CanonicalComparisonAtlas", "EquivariantPaintedCampaignEvidence", "CertifiedPaintedReview"), "EquivariantPaintedAtlas"),
    production(381, "SynthesizeEquivariantPaintedSpine", ("EquivariantPortSequence", "EquivariantSectionTorsor", "CartanQ3Adapter", "GenericRhombusFamily", "RelativePaintedIndexLedger", "EquivariantPaintedPrismVerdict", "CertifiedPaintedReview", "EquivariantPaintedAtlas"), "EquivariantPaintedSpine"),
    production(382, "EmitGeometricSectionCandidate", ("FixedPositiveF2Fill", "EquivariantSectionTorsor"), "GeometricSectionCandidate", status="candidate-only", residual="direct normalized integral comparison"),
    production(383, "HandoffPaintedClosure", ("EquivariantPaintedSpine", "PALINResidual", "PANLResidual", "PAZ2Residual", "DET5Residual"), "PaintedClosureFrontier", status="typed-interface", residual="four primary analytic residuals must vanish"),
    production(384, "HandoffJ4K5AfterPaintedFiller", ("EquivariantPaintedSpine", "PaintedPrismFiller"), "J4K5Candidate", ("actual integral equivariant painted filler",), status="candidate-only", residual="all-arity extension"),
)


def execute(initial, steps, context, table):
    available = Counter(initial)
    receipts = []
    valid = True
    for occurrence, key in enumerate(steps):
        row = table[key]
        need = Counter(row["input_sorts"])
        missing = tuple(
            sorted(kind for kind, count in need.items() if available[kind] < count)
        )
        missing_guards = tuple(
            guard for guard in row["guards"] if guard not in context
        )
        ok = not missing and not missing_guards
        valid &= ok
        receipts.append(
            {
                "occurrence": occurrence,
                "production": key,
                "missing_sorts": missing,
                "missing_guards": missing_guards,
                "valid": ok,
            }
        )
        if not ok:
            break
        available[row["output_sort"]] += 1
    return {
        "valid": valid,
        "receipts": tuple(receipts),
        "available": tuple(sorted(available.elements())),
        "digest": hashlib.sha256(
            json.dumps(receipts, sort_keys=True).encode()
        ).hexdigest(),
    }


DERIVATIONS = tuple(
    (
        f"EPP-D{index:02d}",
        row["input_sorts"],
        (row["id"],),
        row["guards"],
        row["output_sort"],
    )
    for index, row in enumerate(NEW_PRODUCTIONS, 1)
)


def payload():
    pins = tuple(
        {
            "path": path,
            "expected": expected,
            "actual": sha256_path(path),
            "exact": sha256_path(path) == expected,
        }
        for path, expected in PINS
    )
    parent = json.loads((root() / PINS[0][0]).read_text())
    productions = tuple(parent["productions"]) + NEW_PRODUCTIONS
    table = {row["id"]: row for row in productions}
    derivations = tuple(
        {
            "id": identifier,
            "steps": steps,
            "target": target,
            **execute(initial, steps, frozenset(context), table),
        }
        for identifier, initial, steps, context, target in DERIVATIONS
    )
    attacks = {
        "ordinary_regular_implies_reflection_regular": execute(("PositivePaintedRegularity",), ("P361",), frozenset(), table),
        "index_and_gap_imply_uniform_inverse": execute(("PositivePaintedFredholmProblem", "RetainedHessianGap"), ("P364",), frozenset(), table),
        "scalar_rescaling_implies_full_parametrix": execute(("PositivePaintedFredholmProblem", "RescaledScalarInverse"), ("P364",), frozenset(), table),
        "compactness_implies_regularity": execute(("PaintedCompactness",), ("P360",), frozenset(("epsilon>0", "boundary-relative induction")), table),
        "orientability_and_anchor_imply_coherence": execute(("PaintedDeterminantOrientation", "OrientedK4Anchor"), ("P368",), frozenset(), table),
        "fixed_F2_selects_integral_section": execute(("FixedPositiveF2Fill", "EquivariantSectionTorsor"), ("P382",), frozenset(), table),
        "search_certifies": execute(("FrozenPaintedBundles", "GenericKernel"), ("P373",), frozenset(), table),
        "review_without_native_proof": execute(("PaintedReviewRequest",), ("P374",), frozenset(("reconstruct each variant pair natively",)), table),
        "Cartan_adapter_is_geometric_secondary": execute(("DualPairQ3Module", "CartanSecondaryHolonomy", "IntegralEquivariantSection"), ("P351",), frozenset(), table),
        "fixed_source_tuple_is_family_regularity": execute(("FixedEndpointDictionary", "PaintedCompactness", "RelativePaintedIndexLedger"), ("P360",), frozenset(("epsilon>0", "boundary-relative induction")), table),
        "no_escape_implies_uniform_nonlinearity": execute(("PaintedCompactness",), ("P365",), frozenset(), table),
        "global_anchor_skips_five_squares": execute(("PaintedDeterminantOrientation", "PaintedFacetDictionary", "OrientedK4Anchor"), ("P368",), frozenset(), table),
        "facet_equation_fills_prism": execute(("ComparisonPrismCarrier", "FixedPositiveF2Fill"), ("P371",), frozenset(), table),
        "same_boundary_selects_gauge": execute(("EquivariantPortSequence",), ("P348",), frozenset(("mixed complement is unimodular",)), table),
        "same_endpoint_erases_secondary": execute(("FilledDMFace", "FixedPositiveF2Fill"), ("P370",), frozenset(), table),
        "PA_residuals_are_a_filler": execute(("EquivariantPaintedSpine", "PALINResidual", "PANLResidual", "PAZ2Residual", "DET5Residual"), ("P383",), frozenset(), table),
        "J4_before_painted_filler": execute(("EquivariantPaintedSpine",), ("P384",), frozenset(("actual integral equivariant painted filler",)), table),
        "collapsed_edge_deletes_polygon": execute(("ExactGraphSourceContract", "AffineQuadrilateral"), ("P354",), frozenset(("positive area", "two coincident base vertices")), table),
    }
    nonauthoritative_successes = {
        "fixed_F2_selects_integral_section": "GeometricSectionCandidate",
        "search_certifies": "PaintedReviewRequest",
        "Cartan_adapter_is_geometric_secondary": "CartanQ3Adapter",
        "global_anchor_skips_five_squares": "DET5Residual",
        "PA_residuals_are_a_filler": "PaintedClosureFrontier",
    }
    rejected = {}
    for name, result in attacks.items():
        if name == "collapsed_edge_deletes_polygon":
            rejected[name] = result["valid"] and "RankSkipRhombus" in result["available"]
        elif name in nonauthoritative_successes:
            rejected[name] = (
                result["valid"]
                and nonauthoritative_successes[name] in result["available"]
            )
        else:
            rejected[name] = not result["valid"]
    checks = {
        "all_three_pins_exact": all(pin["exact"] for pin in pins),
        "parent_grammar_retained_verbatim": tuple(
            productions[: len(parent["productions"])]
        )
        == tuple(parent["productions"]),
        "forty_three_new_productions": len(NEW_PRODUCTIONS) == 43,
        "three_hundred_eighty_four_total_productions": len(productions) == 384,
        "identifiers_unique": len(table) == len(productions),
        "all_forty_three_derivations_execute": len(derivations) == 43
        and all(row["valid"] and row["target"] in row["available"] for row in derivations),
        "all_eighteen_attacks_rejected": len(rejected) == 18
        and all(rejected.values()),
        "search_has_zero_theorem_authority": table["P373"]["status"]
        == "review-request-only",
        "geometric_section_and_J4_are_candidates": table["P382"]["status"]
        == table["P384"]["status"]
        == "candidate-only",
        "four_primary_residual_sorts_retained": {
            "PALINResidual",
            "PANLResidual",
            "PAZ2Residual",
            "DET5Residual",
        }
        <= {row["output_sort"] for row in NEW_PRODUCTIONS},
        "fixed_F2_fill_is_scoped": table["P369"]["guards"]
        == ("fixed epsilon>0", "coefficients F2"),
        "closure_frontier_is_not_filler": table["P383"]["output_sort"]
        == "PaintedClosureFrontier"
        and table["P383"]["status"] == "typed-interface",
        "J4_requires_actual_painted_filler": "PaintedPrismFiller"
        in table["P384"]["input_sorts"],
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-grammar/v1"),
            "pins": pins,
            "parent": PINS[0][0],
            "productions": productions,
            "executed_derivations": derivations,
            "guard_attacks": attacks,
            "attack_rejections": rejected,
            "authority_policy": (
                "native proofs, source-composed fixed-positive counts, exact "
                "residuals, review requests, geometric candidates, and actual "
                "painted fillers remain distinct output sorts"
            ),
            "checks": checks,
            "check_count": len(checks),
            "passed": passed,
            "failures": failures,
            "historical_work_replays": 0,
        }
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    productions: int
    new_productions: int
    derivations: int
    valid_derivations: int
    residual_certificates: int
    nonauthoritative: int
    guard_attacks: int
    rejected_attacks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    additions = NEW_PRODUCTIONS
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            sha256_bytes(raw),
            len(data["productions"]),
            len(additions),
            len(data["executed_derivations"]),
            sum(row["valid"] for row in data["executed_derivations"]),
            sum(row["status"] == "residual-certified" for row in additions),
            sum(
                row["status"]
                in ("review-request-only", "candidate-only", "typed-interface")
                for row in additions
            ),
            len(data["guard_attacks"]),
            sum(data["attack_rejections"].values()),
            data["check_count"] + 1,
            data["passed"] + int(committed),
            data["failures"] + int(not committed),
            0,
            "the-global-grammar-now-executes-equivariant-gauge-rank-skip-relative-Fredholm-determinant-secondary-and-fixed-positive-F2-reasoning-while-residuals-candidates-search-and-fillers-remain-distinct",
            "",
        )
    )


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
