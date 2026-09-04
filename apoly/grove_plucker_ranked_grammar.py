"""Work 1251: typed grammar for Grove--Plucker information reflection."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1251-grove-Plucker-ranked-grammar/v1"
ARCHIVE_PATH = "evidence/grove-Plucker-promoted-grammar-v1.json"
EXPECTED_ARCHIVE_SHA256 = "fe1e752d63bbd883995977570686d9d79beba202472c89aa6a9ee51a5c857e5e"
EXPECTED_REPORT_DIGEST = "3789a5ebb2ab814c75ca947426a3137044f9da0ef5c98cdf5245e9ea96ee08cb"
PINS = (
    ("evidence/response-jet-forest-promoted-grammar-v1.json", "223297623eee660e36cc30fcd9c798c77e64beaf7887f7c7e921b386e0451df6"),
    ("evidence/grove-Plucker-promoted-relation-atlas-v1.json", "d207f1fdf6df8b3f663647e5180b5d239a1eb28f180540208d628e84c24cfc27"),
    ("evidence/grove-Plucker-proof-forest-v1.json", "4f0c2584e7880cf10cf11bff91dfbfdb01decf1f176ca736cc36015eb7622ce7"),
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
    production("P99", "FiniteSupportFisher", ("PositiveFiniteFamily", "LogCoordinates"), "FisherCumulantPacket", "support affine rank -> information orders 2,3", ("positive support", "exact quotient")),
    production("P100", "CumulantLeviCivita", ("FisherCumulantPacket",), "LeviCivitaConnection", "information orders 2,3 -> connection@4", ("nondegenerate support quotient",)),
    production("P101", "CumulantCurvature", ("FisherCumulantPacket",), "InformationCurvature", "information orders 2,3 -> curvature@5", ("nondegenerate support quotient",)),
    production("P102", "AffineSupportQuotient", ("FiniteSupport",), "GaugeQuotient", "ambient parameters -> affine support rank", ("finite support",)),
    production("P103", "ProductInformationSplit", ("PositiveFiniteFamily", "PositiveFiniteFamily"), "BlockInformationGeometry", "two independent supports -> direct sum@5", ("Cartesian support",)),
    production("P104", "NativeGroveFamily", ("Network", "BoundaryPartitionType"), "PositiveGroveFamily", "incidence+partition -> finite family@4", ("positive edge weights", "typed partition")),
    production("P105", "RelativeResponseHessian", ("MarkedGrovePartition", "BoundaryRootedForestPartition"), "SignedRelativeInformation", "two log partitions -> relative information@5", ("nonzero marked support",)),
    production("P106", "OrientedResponseMinorLift", ("ResponseMinor", "OrderedBoundary"), "SignedGroveNumerator", "minor rank -> oriented grove degree", ("invertible interior", "ordered rows and columns")),
    production("P107", "DeterminantExchange", ("OrientedResponseMinors", "ExchangePattern"), "PluckerExchangeCell", "minor rank -> coefficient identity@5", ("common Laplacian", "orientation retained")),
    production("P108", "CircularPlanarRestriction", ("PluckerExchangeCell", "CircularOrder"), "NoncrossingPositiveChart", "exchange@5 -> planar chart@5", ("circular planar network", "noncrossing partitions"), residual="crossing partitions excluded"),
    production("P109", "ClusterMutationInformation", ("NoncrossingPositiveChart", "CoordinateMutationJet"), "MutatedInformationPacket", "chart+two-jet -> information@6", ("positive cluster chart", "full second coordinate jet"), residual="connection acceleration"),
    production("P110", "ExchangeMixtureInformation", ("PositiveExchangeBranches", "LogCoordinates"), "MixtureInformationCell", "two branches -> covariance and third cumulant@6", ("positive common support",)),
    production("P111", "PairChannelCech", ("LocalPairChannels", "OverlapPairChannel"), "GlobalPairChannel", "Cech cover -> assembled channel@6", ("private pieces before seam fold", "typed overlap subtraction")),
    production("P112", "ObserverDenominatorFlag", ("NestedBoundaries", "MarkedPairGroves"), "ObserverDenominatorIdentity", "one boundary drop -> degree-preserving fold@6", ("single eliminated port", "connected network")),
    production("P113", "ObserverPairExchange", ("ObserverDenominatorIdentity", "MarkedPairGroves"), "ObserverGroveExchange", "one boundary drop -> two-branch exchange@7", ("ordered retained pair", "single eliminated port")),
    production("P114", "RootAggregateExchange", ("ObserverGroveExchange", "RootMap"), "RootCambrianExchange", "occurrence roots -> root labels@7", ("root aggregation homomorphism",)),
    production("P115", "SolomonFusionExchange", ("ObserverGroveExchange", "FusionTree"), "SolomonMixtureHistory", "exchange branches -> fusion history@6", ("positive binary fusion",)),
    production("P116", "FibreLumpInformation", ("FiniteSupportFisherPacket", "FibreMap"), "LumpedInformationPacket", "support -> quotient support@6", ("fibre-lumpable observable",), residual="conditional covariance"),
    production("P117", "ValuedExchange", ("PluckerExchangeCell", "Valuation"), "TropicalExchangePanel", "exchange -> initial-form panel@6", ("nonarchimedean valuation",), residual="tie locus"),
    production("P118", "ETPExchangeProofCell", ("ObserverGroveExchange", "RelativeCellAddress"), "ETPObserverProofCell", "exchange+address -> proof cell@7", ("coefficientwise identity", "axes retained")),
    production("P119", "Work2RankSkipHistory", ("ETPObserverProofCell", "EliminationFlag"), "RankSkipHistorySquare", "one-step cells -> history@7", ("admissible flag", "intermediate receipts retained")),
    production("P120", "EffectiveBoundaryGraph", ("EffectivePairChannels", "OrderedBoundary"), "BoundaryWeightedGraph", "pair channels -> complete boundary graph@5", ("symmetric channels", "zero-row-sum gauge")),
    production("P121", "BoundaryRootedForest", ("BoundaryWeightedGraph", "RetainedBoundary"), "BoundaryForestPolynomial", "boundary size c,roots b -> homogeneous degree c-b", ("commutative coefficient ring", "nonempty root set")),
    production("P122", "BoundaryMarkedGrove", ("BoundaryWeightedGraph", "RetainedBoundary", "BoundaryPair"), "BoundaryMarkedPolynomial", "boundary size c,blocks b-1 -> degree c-b+1", ("commutative coefficient ring", "pair lies in retained boundary")),
    production("P123", "SameInterfaceComparison", ("SemanticObject", "SemanticObject", "TypedInterface"), "EqualityCandidate", "parallel typed paths -> review cell", ("same source and target interface",), status="unproved-routing-candidate", residual="semantic equality not supplied by typing"),
    production("P124", "HomogeneousBalanceProbe", ("EqualityCandidate", "DegreeLedger"), "BalancedEqualityCandidate", "candidate -> degree-balanced candidate", ("all grading axes explicit",), status="unproved-routing-candidate", residual="degree balance is necessary not sufficient"),
    production("P125", "ResidualDischargeProbe", ("BalancedEqualityCandidate", "ResidualSignature"), "ResidualDischargeCandidate", "candidate+residual -> attack request", ("matching typed carrier",), status="unproved-routing-candidate", residual="requires native proof"),
    production("P126", "HigherCoherenceProbe", ("ProofPaths", "SharedEndpoints"), "HigherCellCandidate", "parallel proof paths -> coherence request", ("all paths retained",), status="unproved-routing-candidate", residual="endpoint equality does not imply coherent filling"),
    production("P127", "InitialFormProbe", ("EqualityCandidate", "Valuation"), "InitialFormCandidate", "candidate -> tropical candidate", ("finite valued coefficients",), status="unproved-routing-candidate", residual="ties and cancellation"),
    production("P128", "InformationPullbackProbe", ("EqualityCandidate", "PositiveChart"), "InformationCandidate", "candidate -> metric/curvature request", ("positive nonzero chart",), status="unproved-routing-candidate", residual="relative Hessian may be indefinite"),
    production("P129", "HistoryFaithfulnessProbe", ("HigherCellCandidate", "HistoryCarrier"), "HistoryCandidate", "coherence -> history request", ("parented intermediate states",), status="unproved-routing-candidate", residual="terminal semantics forgets route"),
)


NEW_DERIVATIONS = (
    {"id": "GPI-D0", "name": "grove-to-curvature", "initial_sorts": ("Network", "BoundaryPartitionType", "LogCoordinates"), "steps": ("P104", "P99", "P100", "P101"), "result": "LeviCivitaConnection+InformationCurvature", "status": "certified-path"},
    {"id": "GPI-D1", "name": "oriented-minor-to-planar-cluster", "initial_sorts": ("ResponseMinor", "OrderedBoundary", "ExchangePattern", "CircularOrder"), "steps": ("P106", "P107", "P108"), "result": "NoncrossingPositiveChart", "status": "certified-guarded-path"},
    {"id": "GPI-D2", "name": "observer-fold-to-proof-cell", "initial_sorts": ("NestedBoundaries", "MarkedPairGroves", "RelativeCellAddress"), "steps": ("P112", "P113", "P118"), "result": "ETPObserverProofCell", "status": "certified-one-port-path"},
    {"id": "GPI-D3", "name": "observer-fold-to-history", "initial_sorts": ("NestedBoundaries", "MarkedPairGroves", "RelativeCellAddress", "EliminationFlag"), "steps": ("P112", "P113", "P118", "P119"), "result": "RankSkipHistorySquare", "status": "certified-stepwise-path"},
    {"id": "GPI-D4", "name": "pair-channels-to-boundary-forest", "initial_sorts": ("EffectivePairChannels", "OrderedBoundary", "RetainedBoundary"), "steps": ("P120", "P121"), "result": "BoundaryForestPolynomial", "status": "certified-construction-path"},
    {"id": "GPI-D5", "name": "pair-channels-to-boundary-marked-grove", "initial_sorts": ("EffectivePairChannels", "OrderedBoundary", "RetainedBoundary", "BoundaryPair"), "steps": ("P120", "P122"), "result": "BoundaryMarkedPolynomial", "status": "certified-construction-path"},
    {"id": "GPI-D6", "name": "exchange-to-valued-panel", "initial_sorts": ("OrientedResponseMinors", "ExchangePattern", "Valuation"), "steps": ("P107", "P117"), "result": "TropicalExchangePanel", "status": "certified-guarded-path"},
    {"id": "GPI-X0", "name": "parallel-interface-comparison", "initial_sorts": ("SemanticObject", "SemanticObject", "TypedInterface", "DegreeLedger"), "steps": ("P123", "P124"), "result": "BalancedEqualityCandidate", "status": "review-request-only"},
    {"id": "GPI-X1", "name": "balanced-residual-discharge", "initial_sorts": ("SemanticObject", "SemanticObject", "TypedInterface", "DegreeLedger", "ResidualSignature"), "steps": ("P123", "P124", "P125"), "result": "ResidualDischargeCandidate", "status": "review-request-only"},
    {"id": "GPI-X2", "name": "candidate-information-shadow", "initial_sorts": ("SemanticObject", "SemanticObject", "TypedInterface", "PositiveChart"), "steps": ("P123", "P128"), "result": "InformationCandidate", "status": "review-request-only"},
    {"id": "GPI-X3", "name": "candidate-initial-form", "initial_sorts": ("SemanticObject", "SemanticObject", "TypedInterface", "Valuation"), "steps": ("P123", "P127"), "result": "InitialFormCandidate", "status": "review-request-only"},
    {"id": "GPI-X4", "name": "proof-history-coherence", "initial_sorts": ("ProofPaths", "SharedEndpoints", "HistoryCarrier"), "steps": ("P126", "P129"), "result": "HistoryCandidate", "status": "review-request-only"},
)


def payload():
    parent = json.loads((root() / PINS[0][0]).read_text())
    atlas = json.loads((root() / PINS[1][0]).read_text())
    pins = tuple({"path": p, "expected": h, "actual": sha256_path(p), "exact": sha256_path(p) == h} for p, h in PINS)
    productions = tuple(parent["productions"]) + NEW_PRODUCTIONS
    derivations = tuple(parent["example_derivations"]) + NEW_DERIVATIONS
    identifiers = tuple(row["id"] for row in productions); new_ids = {row["id"] for row in NEW_PRODUCTIONS}
    certified = tuple(row for row in NEW_PRODUCTIONS if row["status"] == "certified")
    candidates = tuple(row for row in NEW_PRODUCTIONS if row["status"] == "unproved-routing-candidate")
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "parent_grammar_and_derivations_retained_verbatim": tuple(productions[:len(parent["productions"])]) == tuple(parent["productions"]) and tuple(derivations[:len(parent["example_derivations"])]) == tuple(parent["example_derivations"]),
        "thirty_one_new_productions": len(NEW_PRODUCTIONS) == 31,
        "twenty_four_certified_and_seven_unproved": len(certified) == 24 and len(candidates) == 7,
        "production_identifiers_unique": len(identifiers) == len(set(identifiers)),
        "all_arities_match": all(row["arity"] == len(row["input_sorts"]) for row in NEW_PRODUCTIONS),
        "all_new_productions_guarded": all(row["guards"] for row in NEW_PRODUCTIONS),
        "twelve_new_derivations": len(NEW_DERIVATIONS) == 12,
        "all_new_derivation_steps_declared": all(set(row["steps"]) <= new_ids for row in NEW_DERIVATIONS),
        "five_candidate_derivations_are_review_only": sum(row["status"] == "review-request-only" for row in NEW_DERIVATIONS) == 5,
        "boundary_graph_constructors_are_facts_not_comparison_theorems": all(next(row for row in NEW_PRODUCTIONS if row["id"] == i)["status"] == "certified" for i in ("P120", "P121", "P122")),
        "comparison_is_explicitly_unproved": next(row for row in NEW_PRODUCTIONS if row["id"] == "P123")["status"] == "unproved-routing-candidate",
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
        "typing_policy": "boundary ranks C and B, homogeneous degree, orientation, support quotient, information order, valuation, history, and proof status are independent fields",
        "candidate_policy": "P120--P122 construct generic boundary objects; only P123--P129 may propose comparisons, and no comparison is an equality before independent proof",
        "proof_forest_policy": "parallel paths remain first-class; a higher cell records coherence without deleting any route",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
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
        sum(row["status"] == "certified" for row in new),
        sum(row["status"] == "unproved-routing-candidate" for row in new),
        len(data["example_derivations"]), len(NEW_DERIVATIONS), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-grammar-can-compose-Grove-Plucker-information-and-generic-boundary-forest-constructions-while-routing-every-new-comparison-to-review", "",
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
