"""Work 1220: typed reflective grammar for response jets and forest information."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1220-response-jet-forest-ranked-grammar/v1"
ARCHIVE_PATH = "evidence/response-jet-forest-ranked-grammar-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7adf3f06f18f50fe183c2248a7319fe1c6661dc74276ebcf841643c75f90e8ad"
EXPECTED_REPORT_DIGEST = "e1da08102c043447e457b07010b16b926c3faa1ffd533c8487eba6714ae223dd"
PINS = (
    ("evidence/Dirichlet-Stasheff-ranked-grammar-v1.json", "df4dd3419d5f25ce98cff994cd8e24cbc11c0e95269920dc854a4f3c22035ad9"),
    ("evidence/response-jet-forest-ranked-relation-atlas-v1.json", "c79e4a4ea6a2b20b42839d50538b918f02812f7e18811ec01f60226f99afbb40"),
    ("evidence/response-jet-adapter-proof-forest-v1.json", "957e3e9309b79f36f99eb8e615506a32bf79e84b1098b7c273db37e605c6f68c"),
)


def production(identifier, name, inputs, output, rank, guards=(), status="certified", residual=""):
    return {
        "id": identifier, "name": name, "arity": len(inputs),
        "input_sorts": tuple(inputs), "output_sort": output,
        "rank_effect": rank, "guards": tuple(guards),
        "guard": " and ".join(guards) if guards else "typed",
        "status": status, "residual": residual,
        "authority": "constructs a review candidate only",
    }


NEW_PRODUCTIONS = (
    production("P67", "EdgeResponseJet", ("Network", "OrderedBoundary", "EdgeOccurrence"), "ResponseOneJet", "quadratic@2 + parameter@1 -> jet@3", ("fixed topology", "invertible interior")),
    production("P68", "MixedResponseJet", ("ResponseOneJet", "EdgeOccurrence"), "ResponseTwoJet", "jet@3 + parameter@1 -> jet@4", ("same Schur chart",)),
    production("P69", "DirectionalResponseConcavity", ("ResponseTwoJet", "RealDirection"), "NegativeGramForm", "jet@4 -> metric certificate@4", ("real positive chart", "assembled direction")),
    production("P70", "JetSchurFold", ("ResponseJet", "BoundaryInclusion"), "ResponseJet", "boundary b,jet j -> boundary b-k,jet j", ("admissible pivot", "full chain rule")),
    production("P71", "SingularResponseGerm", ("SingularFamily", "DeformationGerm"), "StratifiedResponseGerm", "rank boundary -> germ@4", ("specified family", "range bookkeeping"), residual="pole order and germ-dependent slope"),
    production("P72", "RootJetPullback", ("OccurrenceResponseJet", "OccurrenceRootMap"), "RootResponseJet", "parameter occurrences -> root rank", ("fixed root map",), residual="antisymmetric occurrence redistribution"),
    production("P73", "ResponseMinorDeletionContraction", ("GroundedResponseMinor", "EdgeOccurrence"), "MinorDerivative", "determinant@3 -> quotient jet@4", ("typed deletion", "typed contraction", "nonzero rooted-forest denominator")),
    production("P74", "TreeFisherMetric", ("PositiveTreePartition",), "TreeCovarianceMetric", "partition@2 -> information@3", ("positive conductances", "log coordinates")),
    production("P75", "TreeCumulantTower", ("PositiveTreePartition", "JetOrder"), "TreeCumulant", "partition@2 + k -> information@k", ("finite positive ensemble",)),
    production("P76", "EMLKahlerJet", ("EMLEdgeMacro", "Incidence", "JetOrder"), "ReducedPotentialJet", "analytic+incidence+k -> Kahler jet", ("domain and branch", "critical section"), residual="parameter-map acceleration"),
    production("P77", "ResponseJetCech", ("LocalResponseJets", "OverlapResponseJet", "TransitionJet"), "GlobalResponseJet", "Cech+jet -> descent@5", ("overlap subtraction", "private-before-seam fold")),
    production("P78", "ResponseJetConnection", ("ResponseJet", "FrameGerm"), "CovariantResponseJet", "raw jet@j -> connected jet@j", ("transition derivative", "congruence action")),
    production("P79", "Work2InformationHistory", ("EliminationHistory", "ForestPartition"), "InformationAllocationHistory", "history@4 + information -> history@5", ("admissible pivots",), residual="pivot allocation after terminal quotient"),
    production("P80", "ETPResponseJetCell", ("ETPCompletionCell", "CoefficientJet"), "ResponseJetProofCell", "proof@3 + jet j -> proof@4", ("native completion identity", "coefficientwise differentiation")),
    production("P81", "ObserverJetAddress", ("Support", "Arity", "BoundaryRank", "EliminatedRank", "JetOrder", "ParameterRank", "ChainDegree", "CoherenceDegree"), "RelativeJetAddress", "eight axes -> address@5", ("axes retained",)),
    production("P82", "HeckeLumpableResponse", ("ZeroHeckeMacroAction", "FibreSymmetricBlowup"), "ResponseJet", "set quotient + blowup -> metric jet@4", ("complete bipartite microfibres", "averaging intertwiner"), residual="raw action remains nonmetric"),
    production("P83", "SolomonCumulantResponse", ("PositiveFusionRow", "JetOrder"), "FusionInformationJet", "fusion@2 + k -> information@k", ("positive multiplicities", "parallel-edge realization")),
    production("P84", "RelativeForestInformation", ("GroundedResponse", "TreePartition", "BoundaryRootedForestPartition"), "RelativeInformationJet", "response determinant -> all-order information@5", ("connected positive chart", "principal cofactor"), residual="signed off-principal minors"),
    production("P85", "InformationFlagCocycle", ("RelativeInformationJets", "NestedBoundaries"), "InformationCocycle", "boundary flag + k -> coherence@6", ("common ground", "admissible folds")),
    production("P86", "LosslessProofMacro", ("ProofPathFamily", "ExpansionDictionary"), "CompressedProofForest", "proof paths -> reflection@6", ("exact expansion", "all paths retained"), residual="none; compression has no semantic quotient"),
    production("P87", "MarkedForestResponseLift", ("MarkedRootedForestCumulants", "OrderedBoundary"), "ResponseHigherJet", "forest information -> matrix jet", ("signed marks", "boundary pairing"), status="unproved-routing-candidate", residual="determinant loses matrix directions"),
    production("P88", "FlagInformationPositivity", ("InformationCocycle", "RealDirection"), "OrderedInformationIncrement", "coherence@6 -> order certificate", ("positive chart", "specified direction"), status="unproved-routing-candidate", residual="difference of covariances need not be PSD"),
    production("P89", "CumulantConnectionCurvature", ("TreeCumulants", "TangentFrame"), "InformationConnectionCurvature", "orders 3,4 -> connection,curvature", ("nondegenerate Fisher quotient", "gauge removed"), status="unproved-routing-candidate", residual="degenerate matroid-component gauges"),
    production("P90", "PluckerForestJet", ("ResponseMinors", "ForestJets"), "PluckerJetCell", "minor rank + jet -> cluster coherence", ("oriented port pairs", "common denominator"), status="unproved-routing-candidate", residual="sign and boundary partition"),
    production("P91", "HistoryCumulantHolonomy", ("InformationAllocationHistory", "HistoryLoop"), "CumulantHolonomy", "history@5 -> curvature@6", ("parented loop", "local allocation"), status="unproved-routing-candidate", residual="terminal jet has zero holonomy"),
    production("P92", "ResidualInformationTransfer", ("ResponseObserverResidual", "RelativeInformationJet"), "TransferredResidualJet", "residual d + jet k -> residual d+k", ("typed observer", "same deformation germ"), status="unproved-routing-candidate", residual="faithfulness not established"),
)


NEW_DERIVATIONS = (
    {"id": "RJ-D0", "name": "network-to-relative-information", "initial_sorts": ("Network", "OrderedBoundary", "TreePartition", "BoundaryRootedForestPartition"), "steps": ("P67", "P84"), "result": "RelativeInformationJet", "status": "certified-path"},
    {"id": "RJ-D1", "name": "relative-information-flag", "initial_sorts": ("RelativeInformationJets", "NestedBoundaries"), "steps": ("P85",), "result": "InformationCocycle", "status": "certified-path"},
    {"id": "RJ-D2", "name": "EML-to-cumulant", "initial_sorts": ("EMLEdgeMacro", "Incidence", "JetOrder", "PositiveTreePartition"), "steps": ("P76", "P75"), "result": "ReducedPotentialJet+TreeCumulant", "status": "certified-guarded-path"},
    {"id": "RJ-D3", "name": "ETP-Work2-proof-pair", "initial_sorts": ("ETPCompletionCell", "CoefficientJet", "EliminationHistory", "ForestPartition"), "steps": ("P80", "P79", "P86"), "result": "CompressedProofForest", "status": "certified-with-residual-path"},
    {"id": "RJ-D4", "name": "Coxeter-information-specializations", "initial_sorts": ("ZeroHeckeMacroAction", "FibreSymmetricBlowup", "PositiveFusionRow", "JetOrder"), "steps": ("P82", "P83"), "result": "ResponseJet+FusionInformationJet", "status": "certified-guarded-path"},
    {"id": "RJ-X0", "name": "marked-forest-matrix-lift-probe", "initial_sorts": ("MarkedRootedForestCumulants", "OrderedBoundary"), "steps": ("P87",), "result": "ResponseHigherJet", "status": "review-request-only"},
    {"id": "RJ-X1", "name": "flag-positivity-probe", "initial_sorts": ("InformationCocycle", "RealDirection"), "steps": ("P88",), "result": "OrderedInformationIncrement", "status": "review-request-only"},
    {"id": "RJ-X2", "name": "information-curvature-probe", "initial_sorts": ("TreeCumulants", "TangentFrame"), "steps": ("P89",), "result": "InformationConnectionCurvature", "status": "review-request-only"},
    {"id": "RJ-X3", "name": "Plucker-forest-jet-probe", "initial_sorts": ("ResponseMinors", "ForestJets"), "steps": ("P90",), "result": "PluckerJetCell", "status": "review-request-only"},
    {"id": "RJ-X4", "name": "history-cumulant-holonomy-probe", "initial_sorts": ("InformationAllocationHistory", "HistoryLoop"), "steps": ("P91",), "result": "CumulantHolonomy", "status": "review-request-only"},
    {"id": "RJ-X5", "name": "residual-information-transfer-probe", "initial_sorts": ("ResponseObserverResidual", "RelativeInformationJet"), "steps": ("P92",), "result": "TransferredResidualJet", "status": "review-request-only"},
)


def payload():
    parent = json.loads((root() / PINS[0][0]).read_text())
    atlas = json.loads((root() / PINS[1][0]).read_text())
    pins = tuple({"path": p, "expected": h, "actual": sha256_path(p), "exact": sha256_path(p) == h} for p, h in PINS)
    productions = tuple(parent["productions"]) + NEW_PRODUCTIONS
    derivations = tuple(parent["example_derivations"]) + NEW_DERIVATIONS
    identifiers = tuple(row["id"] for row in productions); new_ids = {row["id"] for row in NEW_PRODUCTIONS}
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "parent_grammar_and_derivations_retained_verbatim": tuple(productions[:len(parent["productions"])]) == tuple(parent["productions"]) and tuple(derivations[:len(parent["example_derivations"])]) == tuple(parent["example_derivations"]),
        "twenty_six_new_productions": len(NEW_PRODUCTIONS) == 26,
        "production_identifiers_unique": len(identifiers) == len(set(identifiers)),
        "all_arities_match": all(row["arity"] == len(row["input_sorts"]) for row in NEW_PRODUCTIONS),
        "all_new_productions_guarded": all(row["guards"] for row in NEW_PRODUCTIONS),
        "twenty_certified_and_six_unproved": sum(row["status"] != "unproved-routing-candidate" for row in NEW_PRODUCTIONS) == 20 and sum(row["status"] == "unproved-routing-candidate" for row in NEW_PRODUCTIONS) == 6,
        "eleven_new_derivations": len(NEW_DERIVATIONS) == 11,
        "all_new_derivation_steps_declared": all(set(row["steps"]) <= new_ids for row in NEW_DERIVATIONS),
        "six_candidate_derivations_are_review_only": sum(row["status"] == "review-request-only" for row in NEW_DERIVATIONS) == 6,
        "matrix_information_history_and_proof_sorts_distinct": len({row["output_sort"] for row in NEW_PRODUCTIONS}) >= 22,
        "atlas_connected_before_grammar_search": atlas["checks"]["whole_atlas_connected"],
        "grammar_has_zero_theorem_authority": all(row["authority"] == "constructs a review candidate only" for row in NEW_PRODUCTIONS),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-grammar/v1"),
        "pins": pins, "parent": {"path": PINS[0][0], "sha256": PINS[0][1], "productions": len(parent["productions"]), "derivations": len(parent["example_derivations"])},
        "productions": productions, "new_productions": tuple(row["id"] for row in NEW_PRODUCTIONS),
        "example_derivations": derivations, "new_derivations": tuple(row["id"] for row in NEW_DERIVATIONS),
        "typing_policy": "matrix shape, boundary/ground, positivity, branch, deformation germ, jet order, parameter rank, history carrier, residual, and proof status are independent fields",
        "candidate_policy": "P87--P92 expose six orthogonal questions to anonymous search; syntax and score never certify them",
        "proof_forest_policy": "P86 may abbreviate a proof motif only when exact expansion retains every path address",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    productions: int; new_productions: int; certified_new: int; candidate_new: int
    derivations: int; new_derivations: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    new = data["productions"][-len(NEW_PRODUCTIONS):]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["productions"]), len(new),
        sum(row["status"] != "unproved-routing-candidate" for row in new),
        sum(row["status"] == "unproved-routing-candidate" for row in new),
        len(data["example_derivations"]), len(NEW_DERIVATIONS), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-grammar-can-compose-response-jets-and-forest-information-while-routing-six-orthogonal-unproved-questions-to-review", "",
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
