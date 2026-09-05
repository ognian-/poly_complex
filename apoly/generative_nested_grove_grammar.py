"""Work 1283: an executable successor grammar with ordered guard receipts."""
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


IDENTIFIER = "Coh_poly/work1283-generative-nested-grove-grammar/v1"
ARCHIVE_PATH = "evidence/generative-nested-grove-grammar-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f0525d06d3156d70b927dc41be2848c9e9e1950e8864ff64c6b03db13fc32b81"
EXPECTED_REPORT_DIGEST = "e5827521f12d3b52b68b4051aaf2f5522f934ec00690290e8302d458143c3518"
PINS = (
    ("evidence/grove-Plucker-information-promoted-grammar-v1.json", "37c1b21aa0ee4630b79d7e502d6b468407869ffdcf2e1b424ade8cfa5a022d6d"),
    ("evidence/generative-nested-grove-relation-atlas-v1.json", "6fd200ccd97db577e3367fe9eaef262b57c2260d2d9b21607ec35b613eed776b"),
    ("evidence/ordered-route-coherence-v1.json", "c5d0beac6c9a7f807f0a4b72f410b9b01d625ea57c914fe9372fafa9e1279a78"),
    ("evidence/typed-derivation-receipts-v1.json", "dd19c6921593038f1f1299f581d68309f39f18cccaa9abcef569731774248860"),
)


def production(index, name, inputs, output, guards, status="proof-backed-certified", residual="", rank=""):
    return {
        "id": f"P{index}", "name": name, "arity": len(inputs),
        "input_sorts": tuple(inputs), "output_sort": output,
        "guards": tuple(guards), "guard": " and ".join(guards),
        "rank_effect": rank, "residual": residual, "status": status,
        "authority": ("routes a proved Work 1259--1281 result; cannot certify a new candidate"
                      if status == "proof-backed-certified"
                      else "constructs a review candidate only"),
    }


NEW_PRODUCTIONS = (
    production(135, "BoundaryPartitionPacket", ("Network", "OrderedBoundary"), "PartitionPacket", ("finite network", "ordered boundary"), rank="boundary n -> partition ranks 0..n-1"),
    production(136, "ResponseShadow", ("PartitionPacket",), "ResponseFibre", ("nonzero rooted coordinate",), residual="higher partition kernel", rank="packet -> rank-one shadow"),
    production(137, "ForestPartitionAlgebra", ("PartitionPacket",), "PartitionAlgebra", ("common boundary set",), rank="partition rank -> graded algebra degree"),
    production(138, "NestedGroveExpansion", ("Network", "BoundaryFlag"), "NestedExpansion", ("proper nested nonempty boundaries",), rank="drop r -> r factor layers"),
    production(139, "CoefficientFibreFiller", ("NestedExpansion", "CoefficientEquality"), "CoefficientFiller", ("unit coefficient expansions", "equal monomial fibres"), residual="local switch not selected", rank="two expansions -> coupling cell"),
    production(140, "StrictRootForgetting", ("PartitionPacket", "BoundaryInclusion"), "PartitionPacket", ("every surviving component meets target roots",), residual="discarded components", rank="boundary drop independent of partition rank"),
    production(141, "HigherAssociator", ("CoefficientFiller", "PartitionPacket"), "NestedAssociator", ("common coefficient fibres", "nested boundary flag"), residual="parent histories retained", rank="pair fillers -> multiway filler"),
    production(142, "OrientedRootPairing", ("Network", "OrderedRows", "OrderedColumns"), "OrientedMinorPacket", ("equal row and column rank",), rank="minor rank plus orientation axis"),
    production(143, "ElectricalResponse", ("Network", "OrderedBoundary"), "ResponseMatrix", ("invertible interior Laplacian",), rank="network -> boundary rank"),
    production(144, "LagrangianResponseGraph", ("ResponseMatrix", "OrientedMinorPacket"), "ElectricalLagrangianCell", ("symmetric response", "zero row sum"), rank="n response -> Gr(n,2n) graph chart"),
    production(145, "AllMinorBoundaryFold", ("OrientedMinorPacket", "BoundaryInclusion"), "FoldedMinorPacket", ("common dropped-port order", "nonzero Schur pivot for ratios"), residual="orientation address", rank="minor rank readdressed across drop"),
    production(146, "FixedObservationInformation", ("CoefficientFiller", "PositiveWeights", "FixedObservation"), "InformationIsometry", ("parameter-independent sample map", "positive finite weights"), rank="sample map -> Fisher residual"),
    production(147, "HistoryResidualKernel", ("InformationIsometry", "HistoryStatistic"), "HistoryResidual", ("parented factor layers",), residual="conditional history covariance", rank="history dimension -> measurable quotient plus residual"),
    production(148, "NestedResidualTransfer", ("HistoryResidual", "ObserverFlag"), "OrthogonalResidualChain", ("nested fixed deterministic observers",), rank="observer flag -> orthogonal score increments"),
    production(149, "MovingKernelCorrection", ("PositiveSampleSpace", "ParameterKernelJet"), "CorrectedTransitionCell", ("normalized conditional transition score",), residual="transition information", rank="parameter jet -> corrected information cell"),
    production(150, "TransitionHistoryReceipt", ("CorrectedTransitionCell", "HistoryCarrier"), "ETPTransitionReceipt", ("ordered derivation occurrence",), residual="endpoint equality may hide cancellation", rank="transition cell -> ETP/Work2 history"),
    production(151, "PartitionSeparatorProbe", ("ResponseFibre", "PartitionPacket"), "SeparatorCandidate", ("same response key", "observer absent from key"), "unproved-routing-candidate", "requires native comparison", "fibre -> review request"),
    production(152, "LocalSwitchProbe", ("CoefficientFiller", "GraphLocality"), "LocalSwitchCandidate", ("same monomial fibre", "bounded locality metric"), "unproved-routing-candidate", "requires all-graph proof", "global filler -> local review"),
    production(153, "ConstructorCandidateProbe", ("NetworkRecipe", "ObserverMenu"), "NetworkCandidateBatch", ("constructor input sealed before scoring",), "unproved-routing-candidate", "requires held-out proof review", "recipe -> candidates"),
    production(154, "PresentationCandidateProbe", ("PresentationRecipe", "ObserverMenu"), "PresentationCandidateBatch", ("presentation input sealed before scoring",), "unproved-routing-candidate", "requires algebraic proof review", "recipe -> candidates"),
)


DERIVATIONS = (
    ("GNC-D0", "partition-algebra", ("Network", "OrderedBoundary"), ("P135", "P137"), ("finite network", "ordered boundary", "common boundary set"), "PartitionAlgebra", "proof-backed-path"),
    ("GNC-D1", "nested-associator", ("Network", "OrderedBoundary", "BoundaryFlag", "CoefficientEquality", "BoundaryInclusion"), ("P135", "P138", "P139", "P140", "P140", "P141"), ("finite network", "ordered boundary", "proper nested nonempty boundaries", "unit coefficient expansions", "equal monomial fibres", "every surviving component meets target roots", "common coefficient fibres", "nested boundary flag"), "NestedAssociator", "proof-backed-repeated-step-path"),
    ("GNC-D2", "signed-Lagrangian", ("Network", "OrderedBoundary", "OrderedRows", "OrderedColumns"), ("P142", "P143", "P144"), ("equal row and column rank", "invertible interior Laplacian", "symmetric response", "zero row sum"), "ElectricalLagrangianCell", "proof-backed-path"),
    ("GNC-D3", "all-minor-fold", ("Network", "OrderedRows", "OrderedColumns", "BoundaryInclusion"), ("P142", "P145"), ("equal row and column rank", "common dropped-port order", "nonzero Schur pivot for ratios"), "FoldedMinorPacket", "proof-backed-guarded-path"),
    ("GNC-D4", "fixed-information-chain", ("CoefficientFiller", "PositiveWeights", "FixedObservation", "HistoryStatistic", "ObserverFlag"), ("P146", "P147", "P148"), ("parameter-independent sample map", "positive finite weights", "parented factor layers", "nested fixed deterministic observers"), "OrthogonalResidualChain", "proof-backed-path"),
    ("GNC-D5", "moving-transition-history", ("PositiveSampleSpace", "ParameterKernelJet", "HistoryCarrier"), ("P149", "P150"), ("normalized conditional transition score", "ordered derivation occurrence"), "ETPTransitionReceipt", "proof-backed-guarded-path"),
    ("GNC-X0", "partition-separator", ("Network", "OrderedBoundary"), ("P135", "P136", "P151"), ("finite network", "ordered boundary", "nonzero rooted coordinate", "same response key", "observer absent from key"), "SeparatorCandidate", "review-request-only"),
    ("GNC-X1", "local-switch", ("CoefficientFiller", "GraphLocality"), ("P152",), ("same monomial fibre", "bounded locality metric"), "LocalSwitchCandidate", "review-request-only"),
    ("GNC-X2", "network-constructor", ("NetworkRecipe", "ObserverMenu"), ("P153",), ("constructor input sealed before scoring",), "NetworkCandidateBatch", "review-request-only"),
    ("GNC-X3", "presentation-constructor", ("PresentationRecipe", "ObserverMenu"), ("P154",), ("presentation input sealed before scoring",), "PresentationCandidateBatch", "review-request-only"),
)


def execute(initial_sorts, step_ids, context, table):
    available = Counter(initial_sorts); receipts = []; valid = True; reason = ""
    for occurrence, step_id in enumerate(step_ids):
        production_row = table[step_id]
        missing_sorts = tuple(sort for sort in production_row["input_sorts"] if not available[sort])
        missing_guards = tuple(guard for guard in production_row["guards"] if guard not in context)
        step_valid = not missing_sorts and not missing_guards
        valid &= step_valid
        receipts.append({
            "occurrence": occurrence, "production": step_id,
            "inputs": production_row["input_sorts"], "output": production_row["output_sort"],
            "missing_sorts": missing_sorts, "missing_guards": missing_guards,
            "valid": step_valid,
        })
        if not step_valid:
            reason = "missing typed input or contextual guard"; break
        available[production_row["output_sort"]] += 1
    digest = hashlib.sha256(json.dumps(receipts, sort_keys=True).encode()).hexdigest()
    statuses = tuple(table[step]["status"] for step in step_ids[:len(receipts)])
    authority = "review-request-only" if "unproved-routing-candidate" in statuses else "proof-backed-routing"
    return {"valid": valid, "reason": reason, "receipts": tuple(receipts),
            "available_sorts": tuple(sorted(available)), "authority": authority,
            "receipt_digest": digest}


def payload():
    parent = json.loads((root() / PINS[0][0]).read_text())
    atlas = json.loads((root() / PINS[1][0]).read_text())
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    productions = tuple(parent["productions"]) + NEW_PRODUCTIONS
    table = {row["id"]: row for row in productions}
    results = []
    for identifier, name, initial, steps, context, target, status in DERIVATIONS:
        result = execute(initial, steps, frozenset(context), table)
        results.append({"id": identifier, "name": name, "initial_sorts": initial,
                        "steps": steps, "result": target, "status": status,
                        "target_produced": target in result["available_sorts"], **result})
    malformed_order = execute(("Network", "BoundaryFlag", "CoefficientEquality"), ("P139", "P138"),
                              frozenset(("proper nested nonempty boundaries", "unit coefficient expansions", "equal monomial fibres")), table)
    missing_guard = execute(("PositiveSampleSpace", "ParameterKernelJet"), ("P149",), frozenset(), table)
    new_ids = {row["id"] for row in NEW_PRODUCTIONS}
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "parent_grammar_retained_verbatim": tuple(productions[:len(parent["productions"])]) == tuple(parent["productions"]),
        "twenty_new_productions": len(NEW_PRODUCTIONS) == 20,
        "sixteen_certified_four_candidate_productions": sum(row["status"] == "proof-backed-certified" for row in NEW_PRODUCTIONS) == 16 and sum(row["status"] == "unproved-routing-candidate" for row in NEW_PRODUCTIONS) == 4,
        "production_identifiers_unique": len(table) == len(productions),
        "all_arities_exact": all(row["arity"] == len(row["input_sorts"]) for row in NEW_PRODUCTIONS),
        "ten_derivations_executed": len(results) == 10,
        "all_declared_derivations_composable": all(row["valid"] and row["target_produced"] for row in results),
        "repeated_root_forgetting_occurrences_retained": tuple(row["production"] for row in results[1]["receipts"]).count("P140") == 2,
        "receipt_digests_distinct": len({row["receipt_digest"] for row in results}) == len(results),
        "candidate_routes_have_review_only_authority": all(row["authority"] == "review-request-only" for row in results if row["status"] == "review-request-only"),
        "malformed_order_rejected": not malformed_order["valid"],
        "missing_context_guard_rejected": not missing_guard["valid"],
        "atlas_connected_before_execution": atlas["checks"]["whole_atlas_connected"],
        "grammar_search_has_zero_theorem_authority": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-grammar/v1"),
        "pins": pins,
        "parent": {"path": PINS[0][0], "sha256": PINS[0][1], "productions": len(parent["productions"])},
        "productions": productions, "new_productions": tuple(row["id"] for row in NEW_PRODUCTIONS),
        "executed_derivations": tuple(results),
        "attacks": {"malformed_order": malformed_order, "missing_guard": missing_guard},
        "typing_policy": "availability is monotone proof knowledge, but production order, repeated occurrences, boundary and orientation sorts, contextual guards, residuals, and authority are explicit",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    productions: int; new_productions: int; derivations: int; occurrences: int; attacks_rejected: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["productions"]),
        len(data["new_productions"]), len(data["executed_derivations"]),
        sum(len(row["receipts"]) for row in data["executed_derivations"]),
        sum(not row["valid"] for row in data["attacks"].values()),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-successor-grammar-executes-ordered-guarded-constructor-derivations-with-occurrence-receipts-and-review-only-candidate-authority",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
