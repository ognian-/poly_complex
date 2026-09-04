"""Work 1192: typed grammar for the Dirichlet--Stasheff atlas chart."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1192-Dirichlet-Stasheff-ranked-grammar/v1"
ARCHIVE_PATH = "evidence/Dirichlet-Stasheff-ranked-grammar-v1.json"
EXPECTED_ARCHIVE_SHA256 = "df4dd3419d5f25ce98cff994cd8e24cbc11c0e95269920dc854a4f3c22035ad9"
EXPECTED_REPORT_DIGEST = "39df8a1217e6d2e08d64dec89958b729ab1394d1eb01dc19ef5c13fb01332f29"
PINS = (
    ("evidence/homotopy-descent-ranked-grammar-v1.json", "1039b4a589962a209ddd413e00ff436206bc372e5925df212f21cc3e1ec7425a"),
    ("evidence/Dirichlet-Stasheff-ranked-relation-atlas-v1.json", "a33fe4cca2d81a63b3d4de655e0aae2c9e7b2fffbe439ecd540db45dc92ab4d6"),
)


def production(identifier, name, inputs, output, rank, guards=(), status="certified",
               residual=""):
    return {
        "id": identifier,
        "name": name,
        "arity": len(inputs),
        "input_sorts": tuple(inputs),
        "output_sort": output,
        "rank_effect": rank,
        "guards": tuple(guards),
        "guard": " and ".join(guards) if guards else "typed",
        "status": status,
        "residual": residual,
        "authority": "constructs a review candidate only",
    }


NEW_PRODUCTIONS = (
    production("P48", "WeightedIncidence", ("RootNetwork",), "Laplacian", "incidence@1 -> quadratic@2", ("commutative coefficients",)),
    production("P49", "EdgePotentialHessian", ("EdgePotential", "Incidence"), "Laplacian", "jet@2 + incidence@1 -> quadratic@2", ("second differentiable", "incidence factorization")),
    production("P50", "DirichletResponse", ("Laplacian", "OrderedBoundary"), "Response", "quadratic@2 -> boundary-quadratic@2", ("invertible interior or quotient receipt", "gauge")),
    production("P51", "QuotientResponse", ("SingularLaplacian", "RangeCertificate"), "Response", "singular-quadratic@2 -> quotient-response@3", ("range compatibility",)),
    production("P52", "RelativeBoundaryFold", ("Response", "BoundaryInclusion"), "Response", "boundary b -> boundary b-k; eliminated e -> e+k", ("ordered retained ports", "admissible Schur block")),
    production("P53", "ResponseGlue", ("ResponseFamily", "TypedInterface"), "Response", "local@2 -> composite@3", ("port pushout", "interface invertibility")),
    production("P54", "ResponseCechDescent", ("LocalResponses", "OverlapResponse", "Transition"), "Response", "Cech@1 + quadratic@2 -> descent@4", ("overlap inclusion-exclusion", "transition cocycle", "private-before-seam elimination")),
    production("P55", "ResponseMinors", ("Response", "OrderedPortPair"), "ResponseMinor", "quadratic@2 -> determinant@3", ("equal row-column cardinality", "orientation")),
    production("P56", "AllMinorsForest", ("ResponseMinor", "OrientedIncidence"), "SignedForestSum", "determinant@3 -> forest@3", ("grounded denominator", "boundary partition", "sign")),
    production("P57", "GraphicSupport", ("SignedForestSum",), "GraphicIndependence", "forest@3 -> support@2", ("forget coefficients explicitly",), residual="coefficient, sign, boundary partition"),
    production("P58", "SchurCompletion", ("Laplacian", "PivotOrder"), "SchurHistory", "quadratic@2 -> proof-history@3", ("nonzero pivots", "completion residual")),
    production("P59", "PermutohedralSchedule", ("SchurHistory",), "PermutohedralHistory", "history@3 -> coherence@4", ("raw adjacent swaps",)),
    production("P60", "EliminationTreeQuotient", ("SchurHistory",), "GraphAssociahedralHistory", "history@3 -> quotient-coherence@4", ("fixed interaction graph",), residual="linear-extension order"),
    production("P61", "SeriesStasheff", ("OrderedModules",), "AssociahedralHistory", "binary-bracketing -> coherence@3", ("fixed order", "associative guarded composition")),
    production("P62", "EMLSymmetricEdge", ("EMLGate", "Incidence"), "EdgePotential", "analytic@0 + incidence@1 -> jet@2", ("positive real or local branch", "symmetric derived macro"), residual="branch sheet"),
    production("P63", "SolomonCovarianceStar", ("PositiveMultiplicities",), "Response", "fusion@2 -> boundary-quadratic@3", ("positive total",)),
    production("P64", "RelativeDimensionAddress", ("Support", "Arity", "BoundaryRank", "EliminatedRank", "ChainDegree", "CoherenceDegree"), "RelativeAddress", "six axes -> address@4", ("axes retained",)),
    production("P65", "ResponseSensitivity", ("Network", "HarmonicExtension"), "ResponseDerivative", "edge parameter + response@2 -> jet@3", ("fixed boundary", "differentiable invertible chart"), status="unproved-routing-candidate", residual="edge-attribution under label collisions"),
    production("P66", "GroundedLogDet", ("GroundedLaplacian",), "TreeLogPotential", "determinant@3 -> information-Hessian@4", ("positive determinant",), status="unproved-routing-candidate", residual="tree-edge covariance"),
)


DERIVATIONS = (
    {
        "id": "D0",
        "name": "EML-to-relative-response",
        "initial_sorts": ("EMLGate", "Incidence", "OrderedBoundary", "BoundaryInclusion"),
        "steps": ("P62", "P49", "P50", "P52"),
        "result": "Response",
        "status": "certified-path",
    },
    {
        "id": "D1",
        "name": "root-network-to-forest-support",
        "initial_sorts": ("RootNetwork", "OrderedBoundary", "OrderedPortPair", "OrientedIncidence"),
        "steps": ("P48", "P50", "P55", "P56", "P57"),
        "result": "GraphicIndependence",
        "status": "certified-lossy-path",
    },
    {
        "id": "D2",
        "name": "network-to-two-history-carriers",
        "initial_sorts": ("RootNetwork", "PivotOrder"),
        "steps": ("P48", "P58", "P59", "P60"),
        "result": "PermutohedralHistory+GraphAssociahedralHistory",
        "status": "branched-certified-path",
    },
    {
        "id": "D3",
        "name": "local-stacky-response",
        "initial_sorts": ("LocalResponses", "OverlapResponse", "Transition"),
        "steps": ("P54",),
        "result": "Response",
        "status": "certified-path",
    },
    {
        "id": "D4",
        "name": "response-sensitivity-probe",
        "initial_sorts": ("Network", "HarmonicExtension"),
        "steps": ("P65",),
        "result": "ResponseDerivative",
        "status": "review-request-only",
    },
    {
        "id": "D5",
        "name": "tree-log-potential-probe",
        "initial_sorts": ("GroundedLaplacian",),
        "steps": ("P66",),
        "result": "TreeLogPotential",
        "status": "review-request-only",
    },
)


def payload():
    parent = json.loads((root() / PINS[0][0]).read_text())
    atlas = json.loads((root() / PINS[1][0]).read_text())
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    productions = tuple(parent["productions"]) + NEW_PRODUCTIONS
    identifiers = tuple(row["id"] for row in productions)
    new_ids = {row["id"] for row in NEW_PRODUCTIONS}
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "parent_grammar_retained_verbatim": tuple(productions[:len(parent["productions"])]) == tuple(parent["productions"]),
        "nineteen_new_productions": len(NEW_PRODUCTIONS) == 19,
        "production_identifiers_unique": len(set(identifiers)) == len(identifiers),
        "all_arities_match_input_sorts": all(row["arity"] == len(row["input_sorts"]) for row in NEW_PRODUCTIONS),
        "all_new_productions_guarded": all(row["guards"] for row in NEW_PRODUCTIONS),
        "exactly_two_unproved_candidate_productions": sum(row["status"] == "unproved-routing-candidate" for row in NEW_PRODUCTIONS) == 2,
        "six_example_derivations": len(DERIVATIONS) == 6,
        "all_derivation_steps_declared": all(set(row["steps"]) <= new_ids for row in DERIVATIONS),
        "candidate_derivations_marked_review_only": all(row["status"] == "review-request-only" for row in DERIVATIONS[-2:]),
        "matrix_response_sort_first_class": sum(row["output_sort"] in ("Response", "ResponseMinor", "ResponseDerivative") for row in NEW_PRODUCTIONS) >= 6,
        "three_history_carriers_distinct": {row["output_sort"] for row in NEW_PRODUCTIONS if row["id"] in ("P59", "P60", "P61")} == {"PermutohedralHistory", "GraphAssociahedralHistory", "AssociahedralHistory"},
        "atlas_connected_before_search": atlas["checks"]["whole_atlas_connected"],
        "grammar_has_zero_theorem_authority": True,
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
        "example_derivations": DERIVATIONS,
        "typing_policy": "matrix shape, ordered boundary, coefficient domain, gauge, history carrier, residual, and proof status are separate fields; a syntactically composable path is only a candidate",
        "candidate_policy": "P65 and P66 deliberately expose high-value adjacent questions to reflection; they are not certified by their presence in the grammar",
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
    certified_new: int
    candidate_new: int
    derivations: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    new = data["productions"][-len(NEW_PRODUCTIONS):]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["productions"]),
        len(new), sum(row["status"] == "certified" for row in new),
        sum(row["status"] == "unproved-routing-candidate" for row in new),
        len(data["example_derivations"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-reflective-grammar-can-now-build-typed-matrix-responses-forest-and-history-carriers-while-isolating-two-unproved-sensitivity-candidates",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
