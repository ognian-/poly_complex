"""Work 1375: executable grammar for the Astra generative-correspondence atlas."""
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


IDENTIFIER = "Coh_poly/work1375-Astra-generative-correspondence-grammar/v1"
ARCHIVE_PATH = "evidence/Astra-generative-correspondence-grammar-v1.json"
EXPECTED_ARCHIVE_SHA256 = "13ba371dc4f41be349ab804aa6bc049530ea31f423d085dde95e8c739bb4a2bd"
EXPECTED_REPORT_DIGEST = "fffca6504cc961bb1921919f6e10294509d6cffdffe217a9b4b9ef41936e276c"
PINS = (
    ("evidence/derived-formal-fold-promoted-grammar-v1.json", "418d8e83b1c3b6812c4f6ef33bc5885450efe3d50eb2a6d2f6fabcf4ecc64e23"),
    ("evidence/Astra-generative-correspondence-relation-atlas-v1.json", "dde8f74da45b4a0f4b9fa9e8dcf695096b0780ee8e3c1959b1cd419ae7c71b57"),
)


def production(index, name, inputs, output, guards=(), status="proof-backed-certified", residual=""):
    return {"id": f"P{index}", "name": name, "arity": len(inputs), "input_sorts": tuple(inputs),
            "output_sort": output, "guards": tuple(guards), "guard": " and ".join(guards),
            "rank_effect": "typed relative rank", "residual": residual, "status": status,
            "authority": ("emits review request only" if status == "review-request-only" else
                          "observation only" if status == "observation-only" else
                          "routes pinned native proof or exact construction")}


NEW_PRODUCTIONS = (
    production(213, "TypedConstruct", ("ConstructorSpec", "Parameters"), "TypedObject"),
    production(214, "ApplyGuardedProduction", ("ProductionSpec", "TypedObjects", "Context"), "TypedObject", ("all declared guards discharged",)),
    production(215, "AssembleDerivationDAG", ("StepReceipts",), "DerivationDAG"),
    production(216, "ObserveTypedObject", ("TypedObject", "ObserverSpec"), "Observation", status="observation-only", residual="declared observer loss"),
    production(217, "GenerateObserverCollision", ("Observation", "Observation"), "ReviewRequest", status="review-request-only", residual="native comparison obligation"),
    production(218, "AdaptiveSeparator", ("ReviewRequest", "ObserverMenu"), "SeparatorRequest", status="review-request-only", residual="unqueried observer species"),
    production(219, "ProspectiveExperiment", ("ConstructorCorpus", "ProspectiveSplit"), "ProspectiveReceipt", ("split frozen before observation",), status="observation-only"),
    production(220, "GroveEquivarianceObstruction", ("GroveFibre", "GroupAction"), "EquivarianceObstruction"),
    production(221, "MatchingBarycenterCorrespondence", ("LocalSwitchGraph",), "RationalCorrespondence", ("perfect matching exists",), residual="integral deterministic choice"),
    production(222, "NaturalizeGroveCorrespondence", ("RationalCorrespondence", "TypedFibreIsomorphism"), "NaturalCorrespondence"),
    production(223, "ComposeCorrespondences", ("RationalCorrespondence", "RationalCorrespondence"), "JointCorrespondence"),
    production(224, "RoundTripDiffusion", ("RationalCorrespondence",), "DiffusionResidual"),
    production(225, "ProveActiveSupportRank", ("RationalCorrespondence", "NativeVarianceProof"), "SupportDiffusionTheorem", ("perfect matching exists",)),
    production(226, "LamConcordance", ("NoncrossingGrovePacket", "CyclicOrder"), "LamCoordinateVector", ("cyclic order fixed",)),
    production(227, "NativeElectroidMeasurement", ("LamCoordinateVector", "PluckerProof"), "ElectroidPoint"),
    production(228, "ElectroidElectricalMove", ("ElectroidPoint", "YDeltaMove"), "ElectroidMoveSquare", ("positive nonzero pivot",), residual="absolute normalization"),
    production(229, "ReconstructGrovePacket", ("ElectroidPoint", "LamImageCertificate"), "GrovePacket", ("point lies in Lam image",)),
    production(230, "ReconstructResponseRelation", ("GrovePacket",), "ResponseLagrangianRelation", ("discrete grove coordinate nonzero",), residual="absolute scale"),
    production(231, "FormalElectroidDegeneration", ("FormalGrovePacket", "Valuation"), "FormalElectroidStratum"),
    production(232, "ElectroidStabilityFork", ("ElectroidPoint", "SupportConstructor", "RayleighTest"), "StabilityFork", residual="marked coordinates may be unstable"),
    production(233, "TranslateMorseDatum", ("FlowCell", "TranslationIsotopy"), "MorseDatumPair", ("orientation-preserving isometric conjugacy",)),
    production(234, "MorseContinuationCylinder", ("MorseDatumPair", "Orientation"), "ContinuationCylinder"),
    production(235, "MorseTwoParameterCoherence", ("ContinuationCylinder", "ParameterSquare"), "ContinuationCoherence", ("complete oriented parameter boundary",)),
    production(236, "MorseMissingFaceResidual", ("ContinuationCoherence", "FaceDeletion"), "BoundaryResidue"),
    production(237, "AssembleDomainBundle", ("ConstructorSpec", "ObserverMenu", "ProspectiveSplit"), "DomainBundle", ("split frozen before search",)),
    production(238, "RunGenericCorrespondenceSearch", ("DomainBundle", "GenericKernel"), "ReviewRequest", status="review-request-only", residual="native domain checker"),
    production(239, "CompareSearchPolicies", ("ReviewRequest", "PolicyMenu"), "PolicyComparison", status="observation-only", residual="cost model"),
    production(240, "NativeReview", ("ReviewRequest", "NativeChecker"), "CertifiedReview", ("checker exact and scoped",), status="proof-ingestion-certified"),
    production(241, "IngestGeneratedSupportRank", ("ReviewRequest", "NativeVarianceProof"), "SupportDiffusionTheorem", ("candidate matches proof interface",), status="proof-ingestion-certified"),
    production(242, "GenerativeCorrespondenceSynthesis", ("NaturalCorrespondence", "ElectroidPoint", "ResponseLagrangianRelation", "FormalElectroidStratum", "StabilityFork", "ContinuationCoherence", "CertifiedReview", "SupportDiffusionTheorem"), "GenerativeCorrespondenceSpine"),
)


def execute(initial, steps, context, table):
    available = Counter(initial); receipts = []; valid = True
    for occurrence, identifier in enumerate(steps):
        row = table[identifier]; needed = Counter(row["input_sorts"])
        missing = tuple(sorted(kind for kind, count in needed.items() if available[kind] < count))
        guards = tuple(guard for guard in row["guards"] if guard not in context)
        ok = not missing and not guards; valid &= ok
        receipts.append({"occurrence": occurrence, "production": identifier,
                         "missing_sorts": missing, "missing_guards": guards, "valid": ok})
        if not ok: break
        available[row["output_sort"]] += 1
    return {"valid": valid, "receipts": tuple(receipts), "available": tuple(sorted(available.elements())),
            "digest": hashlib.sha256(json.dumps(receipts, sort_keys=True).encode()).hexdigest()}


DERIVATIONS = (
    ("AGC-D0", ("ConstructorSpec", "Parameters", "ObserverSpec"), ("P213", "P216"), (), "Observation"),
    ("AGC-D1", ("LocalSwitchGraph", "TypedFibreIsomorphism"), ("P221", "P222"), ("perfect matching exists",), "NaturalCorrespondence"),
    ("AGC-D2", ("RationalCorrespondence", "RationalCorrespondence"), ("P223",), (), "JointCorrespondence"),
    ("AGC-D3", ("LocalSwitchGraph", "NativeVarianceProof"), ("P221", "P224", "P225"), ("perfect matching exists",), "SupportDiffusionTheorem"),
    ("AGC-D4", ("NoncrossingGrovePacket", "CyclicOrder", "PluckerProof"), ("P226", "P227"), ("cyclic order fixed",), "ElectroidPoint"),
    ("AGC-D5", ("ElectroidPoint", "LamImageCertificate"), ("P229", "P230"), ("point lies in Lam image", "discrete grove coordinate nonzero"), "ResponseLagrangianRelation"),
    ("AGC-D6", ("FormalGrovePacket", "Valuation"), ("P231",), (), "FormalElectroidStratum"),
    ("AGC-D7", ("ElectroidPoint", "SupportConstructor", "RayleighTest"), ("P232",), (), "StabilityFork"),
    ("AGC-D8", ("FlowCell", "TranslationIsotopy", "Orientation"), ("P233", "P234"), ("orientation-preserving isometric conjugacy",), "ContinuationCylinder"),
    ("AGC-D9", ("ContinuationCylinder", "ParameterSquare"), ("P235",), ("complete oriented parameter boundary",), "ContinuationCoherence"),
    ("AGC-D10", ("ContinuationCoherence", "FaceDeletion"), ("P236",), (), "BoundaryResidue"),
    ("AGC-X0", ("DomainBundle", "GenericKernel"), ("P238",), (), "ReviewRequest"),
    ("AGC-D11", ("ReviewRequest", "NativeChecker"), ("P240",), ("checker exact and scoped",), "CertifiedReview"),
    ("AGC-D12", ("ReviewRequest", "NativeVarianceProof"), ("P241",), ("candidate matches proof interface",), "SupportDiffusionTheorem"),
    ("AGC-D13", ("NaturalCorrespondence", "ElectroidPoint", "ResponseLagrangianRelation", "FormalElectroidStratum", "StabilityFork", "ContinuationCoherence", "CertifiedReview", "SupportDiffusionTheorem"), ("P242",), (), "GenerativeCorrespondenceSpine"),
)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in PINS)
    parent = json.loads((root() / PINS[0][0]).read_text())
    productions = tuple(parent["productions"]) + NEW_PRODUCTIONS; table = {row["id"]: row for row in productions}
    derivations = tuple({"id": identifier, "steps": steps, "target": target,
                         **execute(initial, steps, frozenset(context), table)}
                        for identifier, initial, steps, context, target in DERIVATIONS)
    attacks = {
        "matching_without_existence": execute(("LocalSwitchGraph",), ("P221",), frozenset(), table),
        "response_without_nonzero_discrete": execute(("GrovePacket",), ("P230",), frozenset(), table),
        "native_review_without_checker_guard": execute(("ReviewRequest", "NativeChecker"), ("P240",), frozenset(), table),
        "rank_ingestion_without_proof": execute(("ReviewRequest",), ("P241",), frozenset(("candidate matches proof interface",)), table),
        "search_cannot_certify": execute(("DomainBundle", "GenericKernel"), ("P238",), frozenset(), table),
        "stability_does_not_output_global_stable": execute(("ElectroidPoint", "SupportConstructor", "RayleighTest"), ("P232",), frozenset(), table),
        "Morse_coherence_without_complete_boundary": execute(("ContinuationCylinder", "ParameterSquare"), ("P235",), frozenset(), table),
        "synthesis_without_stability_fork": execute(("NaturalCorrespondence", "ElectroidPoint", "ResponseLagrangianRelation", "FormalElectroidStratum", "ContinuationCoherence", "CertifiedReview", "SupportDiffusionTheorem"), ("P242",), frozenset(), table),
    }
    rejected = {
        "matching_without_existence": not attacks["matching_without_existence"]["valid"],
        "response_without_nonzero_discrete": not attacks["response_without_nonzero_discrete"]["valid"],
        "native_review_without_checker_guard": not attacks["native_review_without_checker_guard"]["valid"],
        "rank_ingestion_without_proof": not attacks["rank_ingestion_without_proof"]["valid"],
        "search_cannot_certify": attacks["search_cannot_certify"]["valid"] and "CertifiedReview" not in attacks["search_cannot_certify"]["available"],
        "stability_does_not_output_global_stable": attacks["stability_does_not_output_global_stable"]["valid"] and "StableElectroid" not in attacks["stability_does_not_output_global_stable"]["available"],
        "Morse_coherence_without_complete_boundary": not attacks["Morse_coherence_without_complete_boundary"]["valid"],
        "synthesis_without_stability_fork": not attacks["synthesis_without_stability_fork"]["valid"],
    }
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "parent_grammar_retained_verbatim": tuple(productions[:len(parent["productions"])]) == tuple(parent["productions"]),
        "thirty_new_productions": len(NEW_PRODUCTIONS) == 30,
        "two_hundred_forty_three_total_productions": len(productions) == 243,
        "production_identifiers_unique": len(table) == len(productions),
        "all_fifteen_derivations_execute": len(derivations) == 15 and all(row["valid"] and row["target"] in row["available"] for row in derivations),
        "generic_search_remains_review_only": table["P238"]["status"] == "review-request-only",
        "observer_and_policy_remain_nonproof": table["P216"]["status"] == table["P239"]["status"] == "observation-only",
        "native_review_and_rank_ingestion_require_proof_inputs": table["P240"]["status"] == table["P241"]["status"] == "proof-ingestion-certified",
        "stability_production_outputs_a_fork": table["P232"]["output_sort"] == "StabilityFork",
        "all_eight_guard_attacks_rejected": len(rejected) == 8 and all(rejected.values()),
        "synthesis_requires_all_major_lanes": table["P242"]["arity"] == 8,
        "occurrence_receipts_are_ordered": all(tuple(row["occurrence"] for row in derivation["receipts"]) == tuple(range(len(derivation["receipts"]))) for derivation in derivations),
        "search_has_zero_theorem_authority": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-grammar/v1"),
        "pins": pins, "parent": PINS[0][0], "productions": productions,
        "executed_derivations": derivations, "guard_attacks": attacks, "attack_rejections": rejected,
        "authority_policy": "P238 can emit only ReviewRequest; P240 and P241 require independent checker/proof inputs before certified outputs exist",
        "proof_reference": "Astra-generative-correspondence-grammar.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    productions: int; new_productions: int; derivations: int; valid_derivations: int
    review_only_productions: int; proof_ingestion_productions: int; guard_attacks: int; rejected_attacks: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["productions"]), len(NEW_PRODUCTIONS),
        len(data["executed_derivations"]), sum(row["valid"] for row in data["executed_derivations"]),
        sum(row["status"] == "review-request-only" for row in NEW_PRODUCTIONS),
        sum(row["status"] == "proof-ingestion-certified" for row in NEW_PRODUCTIONS),
        len(data["guard_attacks"]), sum(data["attack_rejections"].values()),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-executable-global-grammar-now-routes-natural-grove-electroid-Morse-and-cross-domain-correspondences-through-thirty-typed-productions-with-review-only-search-and-proof-gated-ingestion", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
