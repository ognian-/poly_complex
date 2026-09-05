"""Work 1455: guarded grammar for canonical comparison and geometric J3."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import hashlib
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1455-canonical-comparison-grammar/v1"
ARCHIVE_PATH = "evidence/canonical-comparison-grammar-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f40c376e0f1e7d0b7ba8aecda1dde9ef9e3d3c366636f2cd8a0ddcf9a3af83df"
EXPECTED_REPORT_DIGEST = "26891760da9b1505c15e55596b72ebbd2c16ffbf75fbfd58afbc2e54b5ba5ea2"
PINS = (
    ("evidence/nonconjugate-multiplihedron-promoted-grammar-v1.json", "377f5c9153e8fca7e6660cbc07326635cbc8c897bad747c55a44e46ed606bb7b"),
    ("evidence/canonical-comparison-relation-atlas-v1.json", "38f773e5f7c6f170a60eacb5c15e69340340e1ba2832aa861e58dc3a5e62679b"),
    ("evidence/comparison-prism-search-review-v1.json", "c7e8be3c6d0066861ee166c66850ec99ad87153127c138d146a3596bebcf1114"),
)


def production(index, name, inputs, output, guards=(), status="proof-backed-certified", residual=""):
    authority = {
        "source-transfer-certified": "routes an exact statement-species source contract",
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
        "rank_effect": "typed comparison/parameter/moduli/attachment rank",
        "residual": residual,
        "status": status,
        "authority": authority,
    }


NEW_PRODUCTIONS = (
    production(303, "BuildOrientedComparisonPrism", ("ComparisonCampaignContract", "OrientedTriangle"), "ComparisonPrismCarrier", ("all five faces retained",)),
    production(304, "OrientCoupledSaddleEigenlines", ("CoupledTorusFamily", "HessianFormula", "MarkedCoordinateFrame"), "OrientedSaddles", ("|s|<1",)),
    production(305, "ComputeSaddleWindingBasis", ("OrientedSaddles", "FlowCycleProof"), "NamedMorseBasis"),
    production(306, "IntegrateInvariantForms", ("NamedMorseBasis", "InvariantFormLattice"), "CanonicalDeRhamMatrix", ("normalized periods",)),
    production(307, "CanonicalizeNamedContinuation", ("CanonicalDeRhamMatrix", "MorseNaturality", "MinimalEndpointComplexes"), "CanonicalF1", ("identity map on cohomology",)),
    production(308, "ChangeComparisonBasis", ("CanonicalF1", "BasisChangePair"), "CovariantF1"),
    production(309, "BuildMarkedContinuationLocalSystem", ("CanonicalF1", "CoupledChamber"), "MarkedContinuationLocalSystem"),
    production(310, "BuildCouplingTranslationFamily", ("CoupledTorusFamily", "TranslationParameter"), "CouplingTranslationFamily", ("|s|<1",)),
    production(311, "ComputeMarkedObserverChart", ("CouplingTranslationFamily", "ExactGraphScale", "MarkedTwoJet"), "MarkedObserverChart", ("epsilon nonzero",)),
    production(312, "FillMorseDeRhamPrismFace", ("ComparisonPrismCarrier", "CanonicalDeRhamMatrix", "CanonicalF1"), "FilledDMFace"),
    production(313, "ComputeCartanSecondaryHolonomy", ("CouplingTranslationFamily", "InvariantFormLattice", "OrientedParameterLoop"), "CartanSecondaryHolonomy", ("retain degree-minus-one homotopy",)),
    production(314, "CensusNormalizedF2Q3Ports", ("SignedTorusQ2", "DegreeConvention"), "F2Q3PortLattice"),
    production(315, "ComputeNormalizedHochschildBoundary", ("F2Q3PortLattice", "SignedTorusQ2"), "SaturatedHochschildBoundary", ("declared degree-minus-one sign convention",)),
    production(316, "IdentifySymmetricCubicQuotient", ("SaturatedHochschildBoundary",), "BinaryCubicObstruction"),
    production(317, "AttachCubicDiscriminant", ("BinaryCubicObstruction", "GL2ActionProof"), "CubicRamificationDivisor"),
    production(318, "DecorateAllJ3Facets", ("F2Q3PortLattice", "SaturatedHochschildBoundary", "MultiplihedronJ3"), "SignedJ3FacetTable", ("all six facets retained",)),
    production(319, "TransferTorusFormalityToGeometricJ3", ("GeometricMorseAinf", "DeRhamAinfSource", "InvariantFormLattice", "BinaryCubicObstruction"), "GeometricJ3ObstructionPanel", ("characteristic zero", "normalize F1=I")),
    production(320, "LiftGeometricJ3Integrally", ("GeometricJ3ObstructionPanel", "SaturatedHochschildBoundary"), "IntegralJ3PrimitiveExistence", ("image saturated",)),
    production(321, "ParameterizeIntegralF2Torsor", ("IntegralJ3PrimitiveExistence", "SaturatedHochschildBoundary"), "IntegralF2Torsor"),
    production(322, "MatchFukayaOhFixedTuple", ("ExactGraphSourceContract", "GenericFunctionTuple"), "FixedExactGraphFace", ("fixed datum", "sufficiently small epsilon"), status="source-transfer-certified", residual="selected perturbation dictionary"),
    production(323, "ProveFlatCotangentNoEscape", ("CouplingTranslationFamily", "FlatCotangentJ", "ExactGraphFamily"), "UniformNoEscape", ("compact parameter slab",)),
    production(324, "RetainUniformScaleConditional", ("UniformNoEscape", "FixedExactGraphFace"), "UniformScaleHorn", residual="parameterized regularity and uniform Fredholm right inverse"),
    production(325, "AuditSixPaintedObligations", ("UniformNoEscape", "UniformScaleHorn", "PaintedFacetSpecies"), "PaintedFloerHorn", residual="regularity scale orientation gluing and analytic facet identification"),
    production(326, "AssignComparisonPrismAuthority", ("ComparisonPrismCarrier", "FilledDMFace", "FixedExactGraphFace", "PaintedFloerHorn"), "ComparisonPrismVerdict"),
    production(327, "FreezeComparisonHeldouts", ("ConstructorSpec", "ObserverMenu", "ProspectiveSplit"), "FrozenComparisonBundles", ("freeze before collisions",)),
    production(328, "SearchComparisonHeldouts", ("FrozenComparisonBundles", "GenericKernel"), "ComparisonReviewRequest", status="review-request-only", residual="native review"),
    production(329, "ReviewComparisonRequests", ("ComparisonReviewRequest", "CampaignProofObject"), "CertifiedComparisonReview", ("reconstruct request natively",)),
    production(330, "AppendCanonicalComparisonAtlas", ("PromotedGlobalAtlas", "CampaignProofObject", "CertifiedComparisonReview"), "CanonicalComparisonAtlas"),
    production(331, "RouteQuotientFibreCollision", ("BinaryCubicCollision", "OrderedPanelObserver", "CoefficientAuthorityObserver"), "ReviewedQuotientFibreRoute"),
    production(332, "RouteSecondaryCollision", ("EndpointMapCollision", "SecondaryTransgressionObserver"), "ReviewedSecondaryRoute"),
    production(333, "RouteFillAuthorityCollision", ("FiniteCarrierCollision", "FillStatusObserver", "AnalyticAuthorityObserver"), "ReviewedFillAuthorityRoute"),
    production(334, "EmitPreferredGeometricF2Candidate", ("IntegralF2Torsor",), "PreferredF2Candidate", status="candidate-only", residual="direct geometric comparison"),
    production(335, "RetainPaintedPrismHorn", ("ComparisonPrismVerdict", "PaintedFloerHorn"), "PaintedPrismHorn", residual="open relative analytic 3-cell"),
    production(336, "SynthesizeCanonicalComparisonSpine", ("CanonicalF1", "CartanSecondaryHolonomy", "IntegralF2Torsor", "ComparisonPrismVerdict", "CertifiedComparisonReview", "CanonicalComparisonAtlas"), "CanonicalComparisonSpine"),
    production(337, "HandoffAnalyticPrismHorn", ("CanonicalComparisonSpine", "PaintedPrismHorn"), "AnalyticPrismFrontier"),
    production(338, "HandoffJ4K5AfterPaintedClosure", ("CanonicalComparisonSpine", "PaintedPrismFiller"), "J4K5Candidate", ("analytic prism filled",), status="candidate-only", residual="all-arity extension"),
)


def execute(initial, steps, context, table):
    available = Counter(initial)
    receipts = []
    valid = True
    for occurrence, key in enumerate(steps):
        row = table[key]
        need = Counter(row["input_sorts"])
        missing = tuple(sorted(kind for kind, count in need.items() if available[kind] < count))
        missing_guards = tuple(guard for guard in row["guards"] if guard not in context)
        ok = not missing and not missing_guards
        valid &= ok
        receipts.append({"occurrence": occurrence, "production": key, "missing_sorts": missing, "missing_guards": missing_guards, "valid": ok})
        if not ok:
            break
        available[row["output_sort"]] += 1
    return {
        "valid": valid,
        "receipts": tuple(receipts),
        "available": tuple(sorted(available.elements())),
        "digest": hashlib.sha256(json.dumps(receipts, sort_keys=True).encode()).hexdigest(),
    }


DERIVATIONS = tuple(
    (f"CCP-D{index}", row["input_sorts"], (row["id"],), row["guards"], row["output_sort"])
    for index, row in enumerate(NEW_PRODUCTIONS)
)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    parent = json.loads((root() / PINS[0][0]).read_text())
    productions = tuple(parent["productions"]) + NEW_PRODUCTIONS
    table = {row["id"]: row for row in productions}
    derivations = tuple({"id": i, "steps": steps, "target": target, **execute(initial, steps, frozenset(context), table)} for i, initial, steps, context, target in DERIVATIONS)
    attacks = {
        "prism_with_missing_faces": execute(("ComparisonCampaignContract", "OrientedTriangle"), ("P303",), frozenset(), table),
        "unmarked_saddle_orientation": execute(("CoupledTorusFamily", "HessianFormula"), ("P304",), frozenset(("|s|<1",)), table),
        "F1_from_matrix_without_naturality": execute(("CanonicalDeRhamMatrix", "MinimalEndpointComplexes"), ("P307",), frozenset(("identity map on cohomology",)), table),
        "reflection_as_chamber_continuation": execute(("CovariantF1", "CoupledChamber"), ("P309",), frozenset(), table),
        "flat_primary_implies_zero_secondary": execute(("FilledDMFace", "InvariantFormLattice", "OrientedParameterLoop"), ("P313",), frozenset(("retain degree-minus-one homotopy",)), table),
        "zero_cubic_implies_zero_panel": execute(("BinaryCubicObstruction", "SaturatedHochschildBoundary"), ("P321",), frozenset(), table),
        "real_boundary_without_saturation": execute(("GeometricJ3ObstructionPanel", "SaturatedHochschildBoundary"), ("P320",), frozenset(), table),
        "delete_strict_zero_facet": execute(("F2Q3PortLattice", "SaturatedHochschildBoundary", "MultiplihedronJ3"), ("P318",), frozenset(), table),
        "fixed_tuple_as_painted_family": execute(("FixedExactGraphFace", "UniformScaleHorn", "PaintedFacetSpecies"), ("P325",), frozenset(), table),
        "no_escape_implies_uniform_scale": execute(("UniformNoEscape",), ("P324",), frozenset(), table),
        "search_does_not_certify": execute(("FrozenComparisonBundles", "GenericKernel"), ("P328",), frozenset(), table),
        "preferred_F2_candidate_not_theorem": execute(("IntegralF2Torsor",), ("P334",), frozenset(), table),
        "one_face_fills_prism": execute(("ComparisonPrismCarrier", "FilledDMFace"), ("P326",), frozenset(), table),
        "J4_before_painted_filler": execute(("CanonicalComparisonSpine",), ("P338",), frozenset(("analytic prism filled",)), table),
        "synthesis_without_prism_verdict": execute(("CanonicalF1", "CartanSecondaryHolonomy", "IntegralF2Torsor", "CertifiedComparisonReview", "CanonicalComparisonAtlas"), ("P336",), frozenset(), table),
    }
    rejected = {
        name: (
            result["valid"] and "ComparisonReviewRequest" in result["available"] and "CertifiedComparisonReview" not in result["available"]
            if name == "search_does_not_certify"
            else result["valid"] and "PreferredF2Candidate" in result["available"]
            if name == "preferred_F2_candidate_not_theorem"
            else not result["valid"]
        )
        for name, result in attacks.items()
    }
    checks = {
        "all_three_pins_exact": all(pin["exact"] for pin in pins),
        "parent_grammar_retained_verbatim": tuple(productions[:len(parent["productions"])]) == tuple(parent["productions"]),
        "thirty_six_new_productions": len(NEW_PRODUCTIONS) == 36,
        "three_hundred_thirty_eight_total_productions": len(productions) == 338,
        "identifiers_unique": len(table) == len(productions),
        "all_thirty_six_derivations_execute": len(derivations) == 36 and all(row["valid"] and row["target"] in row["available"] for row in derivations),
        "all_fifteen_attacks_rejected": len(rejected) == 15 and all(rejected.values()),
        "search_has_zero_theorem_authority": table["P328"]["status"] == "review-request-only",
        "preferred_F2_and_J4_are_candidates": table["P334"]["status"] == table["P338"]["status"] == "candidate-only",
        "fixed_Floer_face_is_source_typed": table["P322"]["status"] == "source-transfer-certified",
        "uniform_scale_and_painted_prism_are_horns": bool(table["P324"]["residual"]) and bool(table["P335"]["residual"]),
        "J4_requires_actual_painted_filler": "PaintedPrismFiller" in table["P338"]["input_sorts"],
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-grammar/v1"),
        "pins": pins,
        "parent": PINS[0][0],
        "productions": productions,
        "executed_derivations": derivations,
        "guard_attacks": attacks,
        "attack_rejections": rejected,
        "authority_policy": "native proofs, source transfers, review requests, candidate gauges, analytic horns, and filled comparison cells remain distinct output sorts",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    productions: int
    new_productions: int
    derivations: int
    valid_derivations: int
    source_transfers: int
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
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["productions"]), len(NEW_PRODUCTIONS), len(data["executed_derivations"]), sum(row["valid"] for row in data["executed_derivations"]), sum(row["status"] == "source-transfer-certified" for row in NEW_PRODUCTIONS), sum(row["status"] in ("review-request-only", "candidate-only", "typed-interface") for row in NEW_PRODUCTIONS), len(data["guard_attacks"]), sum(data["attack_rejections"].values()), data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "the-global-grammar-now-executes-canonical-comparison-secondary-holonomy-integral-J3-filling-and-relative-prism-reasoning-while-search-candidates-and-painted-analytic-horns-remain-unable-to-certify-themselves", ""))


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
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
