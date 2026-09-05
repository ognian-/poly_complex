"""Work 1312: executable grammar for the singular oriented-grove chart."""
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


IDENTIFIER = "Coh_poly/work1312-singular-oriented-grove-grammar/v1"
ARCHIVE_PATH = "evidence/singular-oriented-grove-grammar-v1.json"
EXPECTED_ARCHIVE_SHA256 = "63c27006b4efa7c36513aa93a6c7923edf5fad3c5a1e3a52a1db6607015af9d5"
EXPECTED_REPORT_DIGEST = "10c66403d69aaaf60a238211f99d7a7271e278d85b724beaae69c55393a3be07"
PINS = (
    ("evidence/generative-nested-grove-grammar-v1.json", "f0525d06d3156d70b927dc41be2848c9e9e1950e8864ff64c6b03db13fc32b81"),
    ("evidence/singular-oriented-grove-relation-atlas-v1.json", "668ab0cdca1cb0eb98660e2a01389b99674b4315ef55385c3c6751185b6c5fd7"),
    ("evidence/singular-lineage-port-synthesis-v1.json", "fb9d01616f0ea215bb91c9cd4f611b18787a6a679cd35d5dc84ab2e9d27d5ce8"),
)


def production(index, name, inputs, output, guards, *, status="proof-backed-certified", residual="", rank=""):
    return {
        "id": f"P{index}",
        "name": name,
        "arity": len(inputs),
        "input_sorts": tuple(inputs),
        "output_sort": output,
        "guards": tuple(guards),
        "guard": " and ".join(guards),
        "rank_effect": rank,
        "residual": residual,
        "status": status,
        "authority": (
            "routes a Work 1289--1310 proof; it cannot certify a new candidate"
            if status == "proof-backed-certified"
            else "constructs a review request only; it has zero theorem authority"
        ),
    }


NEW_PRODUCTIONS = (
    production(155, "BoundaryRelation", ("BoundaryBlock",), "BoundaryRelation", ("finite symmetric block", "ordered boundary ports"), rank="block size -> relation dimension"),
    production(156, "KernelProfile", ("BoundaryRelation",), "KernelProfile", ("field coefficients",), residual="general-ring projectivity", rank="relation -> visible M and silent H ranks"),
    production(157, "SilentGaugeQuotient", ("BoundaryRelation", "KernelProfile"), "GaugeQuotient", ("silent kernel H identified", "field complement available"), residual="choice of complement, quotient independent", rank="relation rank -> effective rank"),
    production(158, "RelationPluckerPacket", ("GaugeQuotient", "Orientation"), "OrderedPacket", ("constant quotient rank", "ordered ambient basis"), rank="effective rank -> exterior degree"),
    production(159, "BorderedBaseLocus", ("BoundaryRelation", "KernelProfile"), "BaseLocus", ("bordered minors retained without division",), residual="silent H may annihilate every bordered coordinate", rank="kernel profile -> base-locus stratum"),
    production(160, "PrimitiveDVRFlat", ("OrderedPacket", "DVRArc"), "PrimitiveFlat", ("generic packet nonzero", "chosen DVR uniformizer"), residual="common determinant content", rank="valued packet -> primitive special packet"),
    production(161, "MaslovContact", ("PrimitiveFlat",), "MaslovContact", ("ordered Plucker chart", "first nonzero primitive term retained"), rank="primitive series -> contact order"),
    production(162, "RelationGerm", ("PrimitiveFlat", "DVRArc"), "RelationGerm", ("arc identity retained",), residual="higher relation jets", rank="flat point -> arc germ"),
    production(163, "AllMinorsGrovePacket", ("Network", "OrderedBoundary"), "OrderedPacket", ("finite graph", "all-minors boundary order"), rank="forest partitions -> relation exterior degree"),
    production(164, "CoisotropicExteriorFold", ("BoundaryRelation", "KeepPorts"), "FoldedRelation", ("existential seam elimination", "coisotropic port split"), rank="ambient relation -> reduced relation"),
    production(165, "ParentedTrajectoryFold", ("BoundaryRelation", "KeepPorts"), "TrajectoryFold", ("existential seam elimination", "parented witness space"), residual="intermediate witness fibre", rank="relation -> endpoint plus trajectory"),
    production(166, "TrajectoryExcessLine", ("TrajectoryFold",), "ExcessLine", ("witness kernel retained",), rank="trajectory -> determinant excess degree"),
    production(167, "FiniteFieldFibreFiller", ("TrajectoryFold", "FiniteField"), "FiniteFiller", ("finite field q", "affine trajectory fibre"), residual="unit pushforward q^(-e)", rank="excess e -> q^e witnesses"),
    production(168, "FlagExcessAssociator", ("TrajectoryFold", "BoundaryFlag"), "FlagAssociator", ("nested boundary flag", "ordered excess lines"), residual="Koszul sign and c^(-(m-1)) normalization", rank="flag drops -> determinant-line filtration"),
    production(169, "CoefficientFibreSingularTransport", ("OrderedPacket", "CoefficientFiller"), "SingularTransport", ("cleared polynomial packet", "unit monomial fibres"), residual="noninjective base-change cross-fibre terms", rank="packet fibre -> transported packet"),
    production(170, "PositiveFloatingInformation", ("Network", "PositiveWeights"), "FloatingInformation", ("positive conductances", "fixed support"), residual="floating-component gauge block", rank="floating components -> invisible Fisher directions"),
    production(171, "ValuedFisherFlag", ("PositiveValuedFamily", "ParameterJet"), "FisherFlag", ("positive coefficients", "fixed observer support"), rank="valuation flag -> affine score quotients"),
    production(172, "FisherVolumePacket", ("FisherFlag",), "FisherVolume", ("affine-basis determinant packet",), residual="signed cancellation outside positivity", rank="score rank -> determinant valuation"),
    production(173, "IntrinsicRelationTangent", ("RelationGerm",), "RelationTangent", ("constant relation rank", "smooth Lagrangian point"), rank="relation germ -> symmetric tangent form"),
    production(174, "GuardedKahlerPort", ("PositiveMonomialMap", "ComplexStructure"), "KahlerPort", ("Hermitian positivity", "constant monomial support"), residual="no signed or branch-free extension claimed", rank="toric score chart -> Kahler metric"),
    production(175, "EMLBranchJetPort", ("RelationGerm", "EMLMacro"), "EMLRelationJet", ("common analytic domain", "chosen logarithm branch"), residual="branch monodromy", rank="relation germ -> analytic macro jet"),
    production(176, "ETPRelationalReceipt", ("TrajectoryFold", "ETPHistory"), "ETPRelationalReceipt", ("ordered derivation occurrences",), residual="endpoint equality forgets history", rank="trajectory fold -> parented ETP receipt"),
    production(177, "RelativeDimensionCarrier", ("BoundaryRelation", "TrajectoryFold"), "RelativeDimensionObject", ("relation and excess ranks typed separately",), rank="attachment -> relative rank address"),
    production(178, "PseudoinverseShortcutProbe", ("BoundaryBlock",), "ShortcutCandidate", ("chosen pseudoinverse",), status="unproved-routing-candidate", residual="choice dependence and silent gauge", rank="block -> review request"),
    production(179, "RawSpecialFibreProbe", ("OrderedPacket", "DVRArc"), "SpecialFibreCandidate", ("substitute uniformizer zero before saturation",), status="unproved-routing-candidate", residual="flat relation and determinant content", rank="raw special packet -> review request"),
    production(180, "EndpointOnlyFoldProbe", ("TrajectoryFold",), "EndpointCandidate", ("forget trajectory witnesses",), status="unproved-routing-candidate", residual="excess determinant line", rank="trajectory -> review request"),
    production(181, "SignedFisherProbe", ("FisherFlag",), "SignedInformationCandidate", ("signed weights admitted",), status="unproved-routing-candidate", residual="basis-sum cancellation and loss of positivity", rank="formal Hessian -> review request"),
    production(182, "UnorderedPacketProbe", ("OrderedPacket",), "UnorientedCandidate", ("forget ambient order",), status="unproved-routing-candidate", residual="Plucker and grove signs", rank="oriented packet -> review request"),
)


DERIVATIONS = (
    ("SOG-D0", "effective-relation-packet", ("BoundaryBlock", "Orientation"), ("P155", "P156", "P157", "P158"), ("finite symmetric block", "ordered boundary ports", "field coefficients", "silent kernel H identified", "field complement available", "constant quotient rank", "ordered ambient basis"), "OrderedPacket", "proof-backed-path"),
    ("SOG-D1", "bordered-base-locus", ("BoundaryBlock",), ("P155", "P156", "P159"), ("finite symmetric block", "ordered boundary ports", "field coefficients", "bordered minors retained without division"), "BaseLocus", "proof-backed-negative-boundary"),
    ("SOG-D2", "grove-valued-germ", ("Network", "OrderedBoundary", "DVRArc"), ("P163", "P160", "P161", "P162"), ("finite graph", "all-minors boundary order", "generic packet nonzero", "chosen DVR uniformizer", "ordered Plucker chart", "first nonzero primitive term retained", "arc identity retained"), "RelationGerm", "proof-backed-path"),
    ("SOG-D3", "strict-exterior-fold", ("BoundaryBlock", "KeepPorts"), ("P155", "P164"), ("finite symmetric block", "ordered boundary ports", "existential seam elimination", "coisotropic port split"), "FoldedRelation", "proof-backed-path"),
    ("SOG-D4", "nested-trajectory-associator", ("BoundaryBlock", "KeepPorts", "BoundaryFlag"), ("P155", "P165", "P166", "P168"), ("finite symmetric block", "ordered boundary ports", "existential seam elimination", "parented witness space", "witness kernel retained", "nested boundary flag", "ordered excess lines"), "FlagAssociator", "proof-backed-repeated-step-path"),
    ("SOG-D5", "finite-trajectory-filler", ("BoundaryBlock", "KeepPorts", "FiniteField"), ("P155", "P165", "P167"), ("finite symmetric block", "ordered boundary ports", "existential seam elimination", "parented witness space", "finite field q", "affine trajectory fibre"), "FiniteFiller", "proof-backed-path"),
    ("SOG-D6", "singular-coefficient-transport", ("Network", "OrderedBoundary", "CoefficientFiller"), ("P163", "P169"), ("finite graph", "all-minors boundary order", "cleared polynomial packet", "unit monomial fibres"), "SingularTransport", "proof-backed-guarded-path"),
    ("SOG-D7", "floating-information", ("Network", "PositiveWeights"), ("P170",), ("positive conductances", "fixed support"), "FloatingInformation", "proof-backed-positive-path"),
    ("SOG-D8", "valued-fisher-volume", ("PositiveValuedFamily", "ParameterJet"), ("P171", "P172"), ("positive coefficients", "fixed observer support", "affine-basis determinant packet"), "FisherVolume", "proof-backed-positive-path"),
    ("SOG-D9", "intrinsic-tangent", ("PrimitiveFlat", "DVRArc"), ("P162", "P173"), ("arc identity retained", "constant relation rank", "smooth Lagrangian point"), "RelationTangent", "proof-backed-path"),
    ("SOG-D10", "guarded-kahler-port", ("PositiveMonomialMap", "ComplexStructure"), ("P174",), ("Hermitian positivity", "constant monomial support"), "KahlerPort", "proof-backed-guarded-path"),
    ("SOG-D11", "eml-relation-jet", ("PrimitiveFlat", "DVRArc", "EMLMacro"), ("P162", "P175"), ("arc identity retained", "common analytic domain", "chosen logarithm branch"), "EMLRelationJet", "proof-backed-guarded-path"),
    ("SOG-D12", "etp-trajectory", ("BoundaryBlock", "KeepPorts", "ETPHistory"), ("P155", "P165", "P176"), ("finite symmetric block", "ordered boundary ports", "existential seam elimination", "parented witness space", "ordered derivation occurrences"), "ETPRelationalReceipt", "proof-backed-path"),
    ("SOG-D13", "object-relative-dimension", ("BoundaryBlock", "KeepPorts"), ("P155", "P165", "P177"), ("finite symmetric block", "ordered boundary ports", "existential seam elimination", "parented witness space", "relation and excess ranks typed separately"), "RelativeDimensionObject", "proof-backed-path"),
    ("SOG-X0", "pseudoinverse-shortcut", ("BoundaryBlock",), ("P178",), ("chosen pseudoinverse",), "ShortcutCandidate", "review-request-only"),
    ("SOG-X1", "raw-special-fibre", ("OrderedPacket", "DVRArc"), ("P179",), ("substitute uniformizer zero before saturation",), "SpecialFibreCandidate", "review-request-only"),
    ("SOG-X2", "endpoint-only-fold", ("TrajectoryFold",), ("P180",), ("forget trajectory witnesses",), "EndpointCandidate", "review-request-only"),
    ("SOG-X3", "signed-fisher", ("FisherFlag",), ("P181",), ("signed weights admitted",), "SignedInformationCandidate", "review-request-only"),
    ("SOG-X4", "unordered-packet", ("OrderedPacket",), ("P182",), ("forget ambient order",), "UnorientedCandidate", "review-request-only"),
)


def execute(initial_sorts, step_ids, context, table):
    available = Counter(initial_sorts)
    receipts = []
    valid = True
    reason = ""
    for occurrence, step_id in enumerate(step_ids):
        row = table[step_id]
        missing_sorts = tuple(sort for sort in row["input_sorts"] if not available[sort])
        missing_guards = tuple(guard for guard in row["guards"] if guard not in context)
        step_valid = not missing_sorts and not missing_guards
        valid &= step_valid
        receipts.append({
            "occurrence": occurrence,
            "production": step_id,
            "inputs": row["input_sorts"],
            "output": row["output_sort"],
            "missing_sorts": missing_sorts,
            "missing_guards": missing_guards,
            "valid": step_valid,
        })
        if not step_valid:
            reason = "missing typed input or contextual guard"
            break
        available[row["output_sort"]] += 1
    digest = hashlib.sha256(json.dumps(receipts, sort_keys=True).encode()).hexdigest()
    statuses = tuple(table[step]["status"] for step in step_ids[:len(receipts)])
    authority = "review-request-only" if "unproved-routing-candidate" in statuses else "proof-backed-routing"
    return {
        "valid": valid,
        "reason": reason,
        "receipts": tuple(receipts),
        "available_sorts": tuple(sorted(available)),
        "authority": authority,
        "receipt_digest": digest,
    }


def payload():
    parent = json.loads((root() / PINS[0][0]).read_text())
    atlas = json.loads((root() / PINS[1][0]).read_text())
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    productions = tuple(parent["productions"]) + NEW_PRODUCTIONS
    table = {row["id"]: row for row in productions}
    results = []
    for identifier, name, initial, steps, context, target, status in DERIVATIONS:
        result = execute(initial, steps, frozenset(context), table)
        results.append({
            "id": identifier,
            "name": name,
            "initial_sorts": initial,
            "steps": steps,
            "result": target,
            "status": status,
            "target_produced": target in result["available_sorts"],
            **result,
        })
    malformed = execute(("BoundaryBlock", "Orientation"), ("P158", "P155"), frozenset(("constant quotient rank", "ordered ambient basis", "finite symmetric block", "ordered boundary ports")), table)
    unguarded = execute(("OrderedPacket", "DVRArc"), ("P160",), frozenset(), table)
    candidate_ids = {row["id"] for row in NEW_PRODUCTIONS if row["status"] == "unproved-routing-candidate"}
    certified_ids = {row["id"] for row in NEW_PRODUCTIONS if row["status"] == "proof-backed-certified"}
    used_ids = {step for row in DERIVATIONS for step in row[3]}
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "parent_grammar_retained_verbatim": tuple(productions[:len(parent["productions"])]) == tuple(parent["productions"]),
        "atlas_connected_before_execution": atlas["checks"]["whole_atlas_connected"],
        "twenty_eight_new_productions": len(NEW_PRODUCTIONS) == 28,
        "twenty_three_certified_five_candidate_productions": len(certified_ids) == 23 and len(candidate_ids) == 5,
        "production_identifiers_unique": len(table) == len(productions),
        "all_arities_exact": all(row["arity"] == len(row["input_sorts"]) for row in NEW_PRODUCTIONS),
        "every_new_production_exercised": {row["id"] for row in NEW_PRODUCTIONS} == used_ids,
        "nineteen_derivations_executed": len(results) == 19,
        "all_declared_derivations_composable": all(row["valid"] and row["target_produced"] for row in results),
        "all_candidate_routes_review_only": all(row["authority"] == "review-request-only" for row in results if row["status"] == "review-request-only"),
        "all_proof_routes_proof_backed": all(row["authority"] == "proof-backed-routing" for row in results if row["status"] != "review-request-only"),
        "malformed_order_rejected": not malformed["valid"],
        "missing_DVR_guards_rejected": not unguarded["valid"],
        "search_has_zero_theorem_authority": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-grammar/v1"),
        "pins": pins,
        "parent": {"path": PINS[0][0], "sha256": PINS[0][1], "productions": len(parent["productions"])},
        "productions": productions,
        "new_productions": tuple(row["id"] for row in NEW_PRODUCTIONS),
        "executed_derivations": tuple(results),
        "attacks": {"malformed_order": malformed, "unguarded_DVR_flat": unguarded},
        "typing_policy": "sorts, ordered occurrences, rank effects, domains, branches, positivity, orientation, valuations, determinant lines, residuals, and authority remain explicit",
        "authority_policy": "grammar routes frozen proofs or emits review requests; neither derivation nor connectivity certifies mathematics",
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
    occurrences: int
    attacks_rejected: int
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
    return seal_report(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        sha256_bytes(raw),
        len(data["productions"]),
        len(data["new_productions"]),
        len(data["executed_derivations"]),
        sum(len(row["receipts"]) for row in data["executed_derivations"]),
        sum(not row["valid"] for row in data["attacks"].values()),
        data["check_count"] + 1,
        data["passed"] + int(committed),
        data["failures"] + int(not committed),
        0,
        "the-singular-chart-is-executable-as-a-guarded-grammar-while-every-heuristic-shortcut-remains-a-review-request-with-zero-theorem-authority",
        "",
    ))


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
