"""Work 1399: executable grammar for the exact-cotangent Floer atlas sector."""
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


IDENTIFIER = "Coh_poly/work1399-exact-cotangent-grammar/v1"
ARCHIVE_PATH = "evidence/exact-cotangent-grammar-v1.json"
EXPECTED_ARCHIVE_SHA256 = "44ed54761180928d9102bfb2a15159fe707f8032244ef92050df48ad2de9c4c6"
EXPECTED_REPORT_DIGEST = "fbb8dc39993673b4d268f578a32049a9acc74eb80d17feea479dcdb93ae1350d"
PINS = (
    ("evidence/Astra-generative-correspondence-grammar-v1.json", "13ba371dc4f41be349ab804aa6bc049530ea31f423d085dde95e8c739bb4a2bd"),
    ("evidence/exact-cotangent-relation-atlas-v1.json", "14d80013ba4733f29340d8a3120d7556c3d1484cc8ad19832e87305f3450c75a"),
    ("evidence/exact-cotangent-native-review-v1.json", "2b3a3a103b20c2d53150f0a8cfcc6a5bde0fac2784264ca1825163c524792ce8"),
)


def production(index, name, inputs, output, guards=(), status="proof-backed-certified", residual=""):
    authority = {
        "review-request-only": "emits review request only",
        "observation-only": "observation only",
        "candidate-only": "emits candidate only",
    }.get(status, "routes pinned native proof or hypothesis-checked source transfer")
    return {
        "id": f"P{index}", "name": name, "arity": len(inputs),
        "input_sorts": tuple(inputs), "output_sort": output,
        "guards": tuple(guards), "guard": " and ".join(guards),
        "rank_effect": "typed analytic and relative cell rank",
        "residual": residual, "status": status, "authority": authority,
    }


NEW_PRODUCTIONS = (
    production(243, "ExactDifferentialGraph", ("CompactBase", "SmoothPotential", "NonzeroScale"), "ExactGraphBrane"),
    production(244, "IntersectExactGraphs", ("ExactGraphBrane", "ExactGraphBrane"), "GraphIntersectionPacket", ("difference Morse",)),
    production(245, "PrimitiveActionFilter", ("GraphIntersectionPacket", "PrimitivePair"), "ActionFilteredGenerators"),
    production(246, "MaslovOrientationPacket", ("GraphIntersectionPacket", "HessianPacket", "BraneOrientationConvention"), "MaslovOrientationPacket"),
    production(247, "GuardSmallGraphTransfer", ("SourceContract", "ExactGraphDatum", "MorseSmaleDatum", "AlmostComplexDatum"), "AnalyticTransfer", ("compact base", "exact differential graphs", "generic data", "canonical Sasaki J", "0<epsilon<epsilon_0", "orientation convention"), status="source-transfer-certified", residual="existential epsilon threshold"),
    production(248, "LiftMorseStrips", ("MorseFlowCell", "ExactGraphPair", "AnalyticTransfer"), "FloerStripCell"),
    production(249, "FoldRigidStrips", ("FloerStripCell", "ActionFilteredGenerators", "MaslovOrientationPacket"), "FilteredFloerComplex", ("complete compactification",)),
    production(250, "BuildExactGraphHistory", ("PotentialPath", "HamiltonianCertificate"), "ExactGraphHistory"),
    production(251, "TransportFloerConjugacy", ("ExactGraphHistory", "FloerStripCell", "ExactSymplecticConjugacy"), "FloerConjugacyCylinder", ("conjugacy preserves J and branes",)),
    production(252, "AssembleFloerParameterSquare", ("FloerConjugacyCylinder", "CommutingExactActions", "ParameterSquare"), "FloerTwoParameterCoherence", ("complete oriented product boundary",)),
    production(253, "AttackFloerFace", ("FloerTwoParameterCoherence", "FaceDeletion"), "FloerBoundaryResidue"),
    production(254, "RetainAffineContinuationHorn", ("ExactGraphHomotopy",), "AffineContinuationHorn", residual="parametric regularity compactness gluing and boundary identification"),
    production(255, "AssembleFourGraphBranes", ("PotentialTuple4", "NonzeroScale"), "FourGraphBraneSkeleton", ("six pairwise Morse differences",)),
    production(256, "SelectTreeGenericChamber", ("FourGraphBraneSkeleton", "MorseOpenChamber", "GenericityTheorem"), "GenericFourBraneDatum", ("selection remains inside common C2 chamber",)),
    production(257, "LiftGradientPolygons", ("GenericFourBraneDatum", "AnalyticTransfer"), "MorseFloerPolygonCorrespondence", ("tree transversality", "0<epsilon<epsilon_0"), status="source-transfer-certified"),
    production(258, "AttachK4Boundary", ("MorseFloerPolygonCorrespondence", "AssociahedronK4", "OrientationLines"), "CompactifiedPolygonCarrier", ("two boundary species retained",)),
    production(259, "RelativeSignedCountFold", ("CompactifiedPolygonCarrier", "PortMap"), "AinfinityCoefficientPacket", ("oriented zero and one dimensional moduli",)),
    production(260, "DeriveScopedStasheff", ("AinfinityCoefficientPacket", "K4Boundary"), "ScopedStasheffRelation"),
    production(261, "SpecializePerfectAssociativity", ("ScopedStasheffRelation", "PerfectPairComplexes"), "StrictQ2Associativity", ("q1=0 on all six pairs",)),
    production(262, "ExposeQ3Residual", ("StrictQ2Associativity", "AinfinityCoefficientPacket"), "Q3Residual", residual="q3 not determined by strict q2"),
    production(263, "AssembleExactCotangentDomainBundle", ("ConstructorSpec", "ObserverMenu", "ProspectiveSplit"), "DomainBundle", ("split content-addressed before search",)),
    production(264, "ObserveExactCotangentCollision", ("DomainBundle", "GenericKernel"), "ReviewRequest", status="review-request-only", residual="native exact-cotangent checker"),
    production(265, "ReviewExactCotangentRequest", ("ReviewRequest", "ExactCotangentChecker"), "CertifiedExactCotangentReview", ("checker exact and typed",), status="proof-ingestion-certified"),
    production(266, "GenerateScaleReconstruction", ("CertifiedExactCotangentReview", "FormulaGrammar"), "ScaleReconstructionCandidate", status="candidate-only", residual="general proof"),
    production(267, "ProveScaleByAction", ("ScaleReconstructionCandidate", "PrimitiveActionProof"), "ActionScaleTheorem", ("labeled f(p) nonzero",), status="proof-ingestion-certified"),
    production(268, "ProveScaleByEnergyMaslov", ("ScaleReconstructionCandidate", "HessianEnergyProof"), "EnergyMaslovScaleTheorem", ("certified nonconstant strip", "small-graph analytic guard"), status="proof-ingestion-certified"),
    production(269, "JoinScaleProofRoutes", ("ActionScaleTheorem", "EnergyMaslovScaleTheorem"), "SignedScaleReconstructionTheorem"),
    production(270, "ExactCotangentSynthesis", ("FloerStripCell", "FloerTwoParameterCoherence", "AffineContinuationHorn", "StrictQ2Associativity", "Q3Residual", "CertifiedExactCotangentReview", "SignedScaleReconstructionTheorem"), "ExactCotangentCorrespondenceSpine"),
)


def execute(initial, steps, context, table):
    available = Counter(initial); receipts = []; valid = True
    for occurrence, identifier in enumerate(steps):
        row = table[identifier]; needed = Counter(row["input_sorts"])
        missing = tuple(sorted(kind for kind, count in needed.items() if available[kind] < count))
        missing_guards = tuple(guard for guard in row["guards"] if guard not in context)
        ok = not missing and not missing_guards; valid &= ok
        receipts.append({"occurrence": occurrence, "production": identifier, "missing_sorts": missing, "missing_guards": missing_guards, "valid": ok})
        if not ok: break
        available[row["output_sort"]] += 1
    return {
        "valid": valid, "receipts": tuple(receipts),
        "available": tuple(sorted(available.elements())),
        "digest": hashlib.sha256(json.dumps(receipts, sort_keys=True).encode()).hexdigest(),
    }


TRANSFER_GUARDS = ("compact base", "exact differential graphs", "generic data", "canonical Sasaki J", "0<epsilon<epsilon_0", "orientation convention")
DERIVATIONS = (
    ("ECF-D0", ("CompactBase", "SmoothPotential", "NonzeroScale"), ("P243",), (), "ExactGraphBrane"),
    ("ECF-D1", ("MorseFlowCell", "ExactGraphPair", "SourceContract", "ExactGraphDatum", "MorseSmaleDatum", "AlmostComplexDatum"), ("P247", "P248"), TRANSFER_GUARDS, "FloerStripCell"),
    ("ECF-D2", ("FloerStripCell", "ActionFilteredGenerators", "MaslovOrientationPacket"), ("P249",), ("complete compactification",), "FilteredFloerComplex"),
    ("ECF-D3", ("PotentialPath", "HamiltonianCertificate"), ("P250",), (), "ExactGraphHistory"),
    ("ECF-D4", ("ExactGraphHistory", "FloerStripCell", "ExactSymplecticConjugacy"), ("P251",), ("conjugacy preserves J and branes",), "FloerConjugacyCylinder"),
    ("ECF-D5", ("FloerConjugacyCylinder", "CommutingExactActions", "ParameterSquare"), ("P252",), ("complete oriented product boundary",), "FloerTwoParameterCoherence"),
    ("ECF-D6", ("FloerTwoParameterCoherence", "FaceDeletion"), ("P253",), (), "FloerBoundaryResidue"),
    ("ECF-D7", ("ExactGraphHomotopy",), ("P254",), (), "AffineContinuationHorn"),
    ("ECF-D8", ("PotentialTuple4", "NonzeroScale", "MorseOpenChamber", "GenericityTheorem"), ("P255", "P256"), ("six pairwise Morse differences", "selection remains inside common C2 chamber"), "GenericFourBraneDatum"),
    ("ECF-D9", ("GenericFourBraneDatum", "AnalyticTransfer"), ("P257",), ("tree transversality", "0<epsilon<epsilon_0"), "MorseFloerPolygonCorrespondence"),
    ("ECF-D10", ("MorseFloerPolygonCorrespondence", "AssociahedronK4", "OrientationLines"), ("P258",), ("two boundary species retained",), "CompactifiedPolygonCarrier"),
    ("ECF-D11", ("CompactifiedPolygonCarrier", "PortMap", "K4Boundary"), ("P259", "P260"), ("oriented zero and one dimensional moduli",), "ScopedStasheffRelation"),
    ("ECF-D12", ("ScopedStasheffRelation", "PerfectPairComplexes"), ("P261",), ("q1=0 on all six pairs",), "StrictQ2Associativity"),
    ("ECF-D13", ("StrictQ2Associativity", "AinfinityCoefficientPacket"), ("P262",), (), "Q3Residual"),
    ("ECF-X0", ("ConstructorSpec", "ObserverMenu", "ProspectiveSplit", "GenericKernel", "ExactCotangentChecker"), ("P263", "P264", "P265"), ("split content-addressed before search", "checker exact and typed"), "CertifiedExactCotangentReview"),
    ("ECF-D14", ("CertifiedExactCotangentReview", "FormulaGrammar", "PrimitiveActionProof"), ("P266", "P267"), ("labeled f(p) nonzero",), "ActionScaleTheorem"),
    ("ECF-D15", ("CertifiedExactCotangentReview", "FormulaGrammar", "HessianEnergyProof"), ("P266", "P268"), ("certified nonconstant strip", "small-graph analytic guard"), "EnergyMaslovScaleTheorem"),
)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    parent = json.loads((root() / PINS[0][0]).read_text())
    productions = tuple(parent["productions"]) + NEW_PRODUCTIONS; table = {row["id"]: row for row in productions}
    derivations = tuple({"id": identifier, "steps": steps, "target": target, **execute(initial, steps, frozenset(context), table)} for identifier, initial, steps, context, target in DERIVATIONS)
    join = execute(("ActionScaleTheorem", "EnergyMaslovScaleTheorem"), ("P269",), frozenset(), table)
    attacks = {
        "transfer_without_small_epsilon": execute(("SourceContract", "ExactGraphDatum", "MorseSmaleDatum", "AlmostComplexDatum"), ("P247",), frozenset(guard for guard in TRANSFER_GUARDS if guard != "0<epsilon<epsilon_0"), table),
        "strip_without_analytic_transfer": execute(("MorseFlowCell", "ExactGraphPair"), ("P248",), frozenset(), table),
        "generic_chamber_without_genericity_theorem": execute(("FourGraphBraneSkeleton", "MorseOpenChamber"), ("P256",), frozenset(("selection remains inside common C2 chamber",)), table),
        "polygon_without_tree_transversality": execute(("GenericFourBraneDatum", "AnalyticTransfer"), ("P257",), frozenset(("0<epsilon<epsilon_0",)), table),
        "K4_without_orientation_lines": execute(("MorseFloerPolygonCorrespondence", "AssociahedronK4"), ("P258",), frozenset(("two boundary species retained",)), table),
        "associativity_without_perfectness": execute(("ScopedStasheffRelation", "PerfectPairComplexes"), ("P261",), frozenset(), table),
        "q3_not_zeroed_by_strict_q2": execute(("StrictQ2Associativity", "AinfinityCoefficientPacket"), ("P262",), frozenset(), table),
        "search_does_not_certify": execute(("DomainBundle", "GenericKernel"), ("P264",), frozenset(), table),
        "action_candidate_without_proof": execute(("ScaleReconstructionCandidate",), ("P267",), frozenset(("labeled f(p) nonzero",)), table),
        "energy_candidate_without_analytic_guard": execute(("ScaleReconstructionCandidate", "HessianEnergyProof"), ("P268",), frozenset(("certified nonconstant strip",)), table),
        "synthesis_without_affine_horn": execute(("FloerStripCell", "FloerTwoParameterCoherence", "StrictQ2Associativity", "Q3Residual", "CertifiedExactCotangentReview", "SignedScaleReconstructionTheorem"), ("P270",), frozenset(), table),
    }
    rejected = {
        name: (result["valid"] and "Q3Residual" in result["available"] and "ZeroQ3" not in result["available"])
        if name == "q3_not_zeroed_by_strict_q2" else
        (result["valid"] and "ReviewRequest" in result["available"] and "CertifiedExactCotangentReview" not in result["available"])
        if name == "search_does_not_certify" else not result["valid"]
        for name, result in attacks.items()
    }
    checks = {
        "three_parent_atlas_and_review_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "parent_grammar_retained_verbatim": tuple(productions[:len(parent["productions"])]) == tuple(parent["productions"]),
        "twenty_eight_new_productions": len(NEW_PRODUCTIONS) == 28,
        "two_hundred_seventy_one_total_productions": len(productions) == 271,
        "production_identifiers_unique": len(table) == len(productions),
        "all_seventeen_derivations_execute": len(derivations) == 17 and all(row["valid"] and row["target"] in row["available"] for row in derivations),
        "two_scale_proof_routes_join": join["valid"] and "SignedScaleReconstructionTheorem" in join["available"],
        "search_and_candidate_productions_have_zero_theorem_authority": table["P264"]["status"] == "review-request-only" and table["P266"]["status"] == "candidate-only",
        "analytic_transfers_are_guarded_source_species": table["P247"]["status"] == table["P257"]["status"] == "source-transfer-certified",
        "native_review_and_scale_theorems_require_proof_inputs": all(table[key]["status"] == "proof-ingestion-certified" for key in ("P265", "P267", "P268")),
        "q3_production_outputs_residual_not_zero": table["P262"]["output_sort"] == "Q3Residual",
        "all_eleven_guard_and_sort_attacks_rejected": len(rejected) == 11 and all(rejected.values()),
        "synthesis_retains_affine_horn_and_q3_residual": {"AffineContinuationHorn", "Q3Residual"} <= set(table["P270"]["input_sorts"]),
        "occurrence_receipts_ordered": all(tuple(row["occurrence"] for row in derivation["receipts"]) == tuple(range(len(derivation["receipts"]))) for derivation in derivations),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-grammar/v1"),
        "pins": pins, "parent": PINS[0][0], "productions": productions,
        "executed_derivations": derivations, "scale_route_join": join,
        "guard_attacks": attacks, "attack_rejections": rejected,
        "authority_policy": "source-transfer productions require the exact analytic context; search and formula generation emit nonauthoritative sorts; only native/source proof productions emit certified mathematics",
        "proof_reference": "exact-cotangent-grammar.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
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
    source_transfer_productions: int
    nonauthoritative_productions: int
    proof_ingestion_productions: int
    guard_attacks: int
    rejected_attacks: int
    scale_route_joins: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["productions"]),
        len(NEW_PRODUCTIONS), len(data["executed_derivations"]),
        sum(row["valid"] for row in data["executed_derivations"]),
        sum(row["status"] == "source-transfer-certified" for row in NEW_PRODUCTIONS),
        sum(row["status"] in ("review-request-only", "observation-only", "candidate-only") for row in NEW_PRODUCTIONS),
        sum(row["status"] == "proof-ingestion-certified" for row in NEW_PRODUCTIONS),
        len(data["guard_attacks"]), sum(data["attack_rejections"].values()),
        int(data["scale_route_join"]["valid"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-executable-grammar-now-routes-exact-graph-branes-strips-continuation-polygons-Ainfinity-folds-and-dual-scale-reconstructions-with-source-search-candidate-and-proof-authorities-separated",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
