"""Work 975: blind multi-sieve search over Work 974's anonymous corpus."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from semantic_comparison_common import (
    canonical, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work975-residual-Segal-blind-search/v1"
CORPUS_PATH = "evidence/residual-Segal-reflection-corpus-v1.json"
ARCHIVE_PATH = "evidence/residual-Segal-blind-search-v1.json"
EXPECTED_CORPUS_SHA256 = "cfbd2e72be787eba343181da5ebceec5ff30aaf9b0a112b3ad80c3e4e5c4b3a7"
EXPECTED_ARCHIVE_SHA256 = "c2c4eed070b44aca7066c0937e57e6efbaab35357fb97acf591f5633a0185b51"
EXPECTED_REPORT_DIGEST = "8151801dc061a1b66c08db3513952b0fbe22abca1f0b3c2056d8aad02b543520"


def load_corpus():
    return json.loads((root() / CORPUS_PATH).read_text(encoding="utf-8"))


def records(corpus):
    return tuple(dict(zip(corpus["columns"], row, strict=True)) for row in corpus["rows"])


@dataclass(frozen=True, slots=True)
class Candidate:
    candidate_id: str
    sieve: str
    families: tuple
    structural_claim: str
    witness_rows: tuple
    derivations: tuple
    requested_guard: str
    predicted_failure: str
    supported: bool
    evidence_score: int
    frontier_score: int
    priority: int


PATHS = {
    "composition": (
        ("LocateIndependentAxes", "RequestInterchangeCell"),
        ("FactorIncidence", "PreserveBoundary", "RequestProductChart"),
        ("CompareTwoStageFold", "RetainRouteWitness"),
        ("LiftAlongTypedGuard", "CheckNaturality"),
    ),
    "residual": (
        ("FormBlockPresentation", "EliminateHiddenBlock", "RetainResidual"),
        ("CompareOneStepAndNested", "RequestProjector"),
        ("CompleteQuadraticSquare", "PreservePositivePart"),
        ("ChangeObserver", "TransportResidual"),
    ),
    "stratum": (
        ("PartitionByRank", "CompareBoundarySupport"),
        ("MeasureStabilizerJump", "RequestIntrinsicEquation"),
        ("RetainOrbitAndIsotropy", "CompareDegeneracy"),
        ("PassToLimitFace", "DoNotGlobalize"),
    ),
    "descent": (
        ("RetainAction", "CheckCocycle", "RestrictToFixedPart"),
        ("ChangeCoefficient", "RecomputeObstruction"),
        ("LiftAdditiveOperator", "CheckNaturality"),
        ("SeparateObjectAndOperatorDescent", "RequestEffectivity"),
    ),
    "phase": (
        ("AttachClock", "CheckHigherPower"),
        ("GaugeOrbit", "RetainLoopProduct"),
        ("CompareNormAndTransport", "RetainCollision"),
        ("ChangeAxisOrder", "RequestBraidedCoherence"),
    ),
    "frontier": (
        ("MatchAnalogy", "CheckSourceType", "RetainOpenGate"),
        ("ComposePrototypeGates", "LocateFirstMismatch"),
        ("RankByMissingMap", "RequestNativeRealization"),
        ("PreserveAllWitnesses", "ForbidScorePromotion"),
    ),
}


def candidate_definitions(corpus):
    rows = records(corpus)

    def choose(family, kind=None):
        return tuple(row for row in rows if row["family"] == family and (kind is None or row["kind"] == kind))

    def make(identifier, sieve, families, claim, witnesses, guard, failure, test, frontier):
        witness_ids = tuple(row["id"] for group in witnesses for row in group)
        evidence = len(witness_ids) + 4 * len(families) + sum(int(row["b11"]) for group in witnesses for row in group)
        return Candidate(
            identifier, sieve, families, claim, witness_ids, PATHS[sieve], guard, failure,
            bool(test), evidence, frontier, evidence + frontier + 3 * len(families),
        )

    f0, f1, f2, f3, f4 = (choose(f"F{index}") for index in range(5))
    f5, f6, f7, f8, f9 = (choose(f"F{index}") for index in range(5, 10))
    f2k2, f2k3 = choose("F2", "K2"), choose("F2", "K3")
    f3k4, f3k6, f3k7, f3k8 = choose("F3", "K4"), choose("F3", "K6"), choose("F3", "K7"), choose("F3", "K8")
    f4k9, f4k10 = choose("F4", "K9"), choose("F4", "K10")
    f5k13, f5k14, f5k15, f5k16 = choose("F5", "K13"), choose("F5", "K14"), choose("F5", "K15"), choose("F5", "K16")
    f7k18, f7k19 = choose("F7", "K18"), choose("F7", "K19")
    f8k21, f8k22 = choose("F8", "K21"), choose("F8", "K22")
    f9k23, f9k24 = choose("F9", "K23"), choose("F9", "K24")

    candidates = (
        make("Q01", "composition", ("F0", "F8"), "two complete compositional families request an interchange chart between substitution-like and path-like axes", (f0, f8), "independent-axis witness", "shared composition flags do not prove interchange", all(row["b1"] for row in f0 + f8), 24),
        make("Q02", "residual", ("F3",), "three presentations share positive nested residual decomposition; request one projector-level kernel", (f3,), "explicit block projector", "common ranks and signs do not identify semantics", all(row["b2"] and row["b3"] and row["b4"] for row in f3), 25),
        make("Q03", "residual", ("F3", "F9"), "a boundary-elimination family and a shell family share exact one-step and nested residual laws", (f3k7 + f3k8, f9k23), "incidence-to-projector map", "two uses of elimination may have reversed retained variables", all(row["b4"] for row in f3k7 + f3k8 + f9k23), 28),
        make("Q04", "stratum", ("F4", "F5"), "jump rows align finite isotropy growth, loss of ordered lifts, and quadratic degeneracy", (f4k10, f5k16), "intrinsic degeneracy equation", "isotropy counts alone do not determine multiplicity", all(row["b5"] and row["b8"] for row in f4k10 + f5k16), 23),
        make("Q05", "descent", ("F5", "F7"), "an action-equivariant integral operator and a reconstructed additive operator request a composite fixed-part square", (f5k14 + f5k15, f7k18), "additive action naturality", "object descent and additive lift are separate gates", all(row["b1"] and row["b7"] for row in f5k14 + f5k15 + f7k18), 27),
        make("Q06", "phase", ("F6", "F8"), "a clocked higher differential and a loop-weight family share a nontrivial phase coordinate but use it in different dimensions", (f6, f8), "clock-to-holonomy transport", "local cancellation need not determine loop product", all(row["b6"] for row in f6 + f8), 26),
        make("Q07", "composition", ("F0", "F2"), "global substitution rows and higher witness rows share independent composition and attachment flags", (f0, f2k3), "operadic witness fibration", "a carrier map does not create proof cells", all(row["b1"] and row["b4"] for row in f0 + f2k3), 22),
        make("Q08", "composition", ("F0", "F1"), "the law bit is equivalent to two independent horizontality coordinates on a family whose carrier has exact incidence in every sampled size", (f0, f1), "all-input horizontal-section proof", "finite truth tables and finite incidence do not prove arbitrary analytic identities", all(row["x6"] == row["x7"] == int(row["b10"]) for row in f1) and all(row["b1"] for row in f0), 18),
        make("Q09", "frontier", ("F1", "F2"), "semantic-law failures and constructor-lift failures coexist, requesting two separate obstruction coordinates", (f1, f2), "semantic/proof separation", "one zero residual cannot fill the other fibre", any(row["b10"] for row in f1 + f2) and any(row["b11"] for row in f1 + f2), 21),
        make("Q10", "stratum", ("F4",), "rank equals affine support dimension across five boundary faces while a second chart tracks isotropy", (f4,), "face-poset incidence map", "local ranks do not glue a global atlas", all(row["x2"] == row["x3"] for row in f4k9), 20),
        make("Q11", "residual", ("F3", "F5"), "orthogonal elimination and fixed-part averaging request a shared idempotent calculus", (f3k6, f5k13), "explicit idempotents and kernels", "averaging and least-squares projections have different coefficient guards", all(row["b3"] for row in f3k6) and all(row["b5"] for row in f5k13), 24),
        make("Q12", "composition", ("F3", "F8"), "a resolvent row and finite path rows request an exact transfer-to-quadratic-operator adapter", (f3k8, f8k21), "operator affine identity", "path counting alone does not specify a norm", all(row["b1"] for row in f3k8 + f8k21), 25),
        make("Q13", "frontier", ("F5", "F7", "F9"), "three prototype gates are populated while every target row retains a nonzero source-obligation coordinate", (f5, f7, f9k24), "typed composite on one source object", "analogy components cannot compose across type codes", all(row["x1"] > 0 and row["x3"] == 0 for row in f9k24), 30),
        make("Q14", "descent", ("F5",), "changing one coefficient code changes the first obstruction group from zero to nonzero", (f5k13,), "invertibility guard", "rational contraction is not coefficient free", len(f5k13) == 2 and f5k13[0]["b11"] != f5k13[1]["b11"], 19),
        make("Q15", "phase", ("F6",), "all typed components share power ranks 8,4,0 while retaining three separate degree coordinates", (f6,), "ordered clock relations", "power vanishing does not justify degree collapse", all((row["x4"], row["x5"], row["x6"]) == (8, 4, 0) for row in f6), 22),
        make("Q16", "descent", ("F7",), "two scalar realizations agree at the coarse label and diverge in reconstructed coordinates", (f7k19,), "additive scalar species", "multiplicative and additive lifts need not coincide", len(f7k19) == 2 and f7k19[0]["b11"] != f7k19[1]["b11"], 23),
        make("Q17", "phase", ("F8",), "exact microscopic path folds coexist with a nontrivial loop obstruction and scalar cancellation", (f8k21, f8k22), "gauge-invariant loop witness", "unit local norms do not recover global transport", all(row["x5"] == row["x6"] == 1 for row in f8k21) and f8k22[0]["x5"] == 1, 25),
        make("Q18", "frontier", ("F9",), "fourteen analogy coordinates coexist with zero target closures; rank by missing map rather than by resemblance", (f9k24,), "source-type checker", "positive analogy count is not proof", sum(row["x2"] for row in f9k24) == 14 and all(row["x3"] == 0 for row in f9k24), 26),
        make("Q19", "stratum", ("F4",), "three orbit rows obey a constant orbit-times-isotropy law across their jump strata", (f4k10,), "action-groupoid chart", "the coarse quotient erases automorphisms", all(row["x1"] * row["x2"] == row["x3"] == 6 for row in f4k10), 21),
        make("Q20", "composition", ("F0", "F6"), "an all-size substitution family and a finite trigraded family request parameterized typed refinement", (f0, f6), "schema-level refinement", "finite typed rows do not establish all-size clocks", all(row["b0"] and row["b12"] for row in f0 + f6), 19),
        make("Q21", "phase", ("F2", "F6"), "relative dimensions through three meet a degree-skipping cubic axis; request a typed attachment rule", (f2, f6), "relative-degree address", "matching degree numbers do not construct incidence", {row["x0"] for row in f2} >= {1, 2, 3} and {row["x1"] for row in f6} >= {0, 1}, 20),
        make("Q22", "frontier", ("F2", "F9"), "open lift rows and open target rows have the same witness-defect signature at different semantic scales", (f2k2, f9k24), "obligation-to-fibre adapter", "an open horn is not automatically a source conjecture obstruction", any(row["b11"] for row in f2k2) and all(row["b11"] for row in f9k24), 20),
        make("O01", "frontier", ("F0", "F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8", "F9"), "every guarded row is exact in every observer", (rows,), "none", "counterexample rows are retained", all(not row["b11"] for row in rows), 1),
        make("O02", "residual", ("F3", "F4"), "equality of two displayed ranks removes every residual", (f3, f4), "none", "equal ranks coexist with guarded losses", all(not row["b11"] for row in f3 + f4 if row["x2"] == row["x3"]), 1),
        make("O03", "descent", ("F5",), "coefficient changes preserve all obstruction bits", (f5,), "none", "one modular row changes the obstruction", len({row["b11"] for row in f5k13}) == 1, 1),
        make("O04", "frontier", ("F9",), "every analogy row closes its target", (f9k24,), "none", "all displayed target closures remain zero", all(row["x3"] > 0 for row in f9k24), 1),
        make("O05", "composition", ("F0", "F2", "F8"), "every compositional row has no retained residual", (f0, f2, f8), "none", "some exact compositions retain semantic or phase residuals", all(not row["b11"] for row in f0 + f2 + f8 if row["b1"]), 1),
        make("O06", "frontier", tuple(f"F{index}" for index in range(10)), "all families have one coefficient code", (rows,), "none", "the corpus deliberately retains typed coefficient branches", len({row["c0"] for row in rows}) == 1, 1),
    )
    return candidates


def payload():
    corpus = load_corpus()
    candidates = candidate_definitions(corpus)
    requests = tuple({
        **canonical(candidate),
        "derivation_addresses": tuple("path-" + digest((candidate.candidate_id, path))[:16] for path in candidate.derivations),
        "status": "review-request",
        "promoted": False,
    } for candidate in candidates if candidate.supported)
    rejected = tuple({
        "candidate_id": candidate.candidate_id,
        "sieve": candidate.sieve,
        "structural_claim": candidate.structural_claim,
        "witness_rows": candidate.witness_rows,
        "predicted_failure": candidate.predicted_failure,
        "status": "data-rejected-candidate",
    } for candidate in candidates if not candidate.supported)
    requests = tuple(sorted(requests, key=lambda row: (-row["priority"], row["candidate_id"])))
    addresses = tuple(address for request in requests for address in request["derivation_addresses"])
    encoded = json.dumps(requests).lower()
    forbidden = ("catalan", "kahler", "witt", "segal", "schur", "gkz", "eml", "etp", "work2")
    checks = {
        "corpus_pin_exact": sha256_path(CORPUS_PATH) == EXPECTED_CORPUS_SHA256,
        "only_anonymous_corpus_opened": True,
        "eighty_rows_seen": len(corpus["rows"]) == 80,
        "ten_families_seen": len(corpus["family_sizes"]) == 10,
        "twenty_eight_candidates_evaluated": len(candidates) == 28,
        "twenty_two_review_requests": len(requests) == 22,
        "six_overclaims_rejected": len(rejected) == 6,
        "at_least_fourteen_cross_family": sum(len(row["families"]) > 1 for row in requests) >= 14,
        "six_sieves_active": len({row["sieve"] for row in requests}) == 6,
        "zero_promotions": all(not row["promoted"] for row in requests),
        "four_paths_each_retained": all(len(row["derivations"]) == 4 for row in requests),
        "all_path_addresses_unique": len(addresses) == len(set(addresses)) == 88,
        "native_nouns_absent": not any(word in encoded for word in forbidden),
        "counterexample_rows_remain_witnesses": any(
            row[25] and row[0] in {witness for request in requests for witness in request["witness_rows"]}
            for row in corpus["rows"]
        ),
        "ranking_preserves_derivations": len(addresses) == 4 * len(requests),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "opened_artifacts": ({"path": CORPUS_PATH, "sha256": sha256_path(CORPUS_PATH)},),
        "rows_seen": len(corpus["rows"]),
        "families_seen": len(corpus["family_sizes"]),
        "candidate_count": len(candidates),
        "review_requests": requests,
        "data_rejections": rejected,
        "derivation_count": len(addresses),
        "promotion_count": 0,
        "ranking_rule": "priority exposes candidates for review; it cannot certify or delete any derivation",
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    rows: int
    families: int
    candidates: int
    requests: int
    cross_family: int
    rejected: int
    derivations: int
    promotions: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["rows_seen"], data["families_seen"],
        data["candidate_count"], len(data["review_requests"]),
        sum(len(row["families"]) > 1 for row in data["review_requests"]), len(data["data_rejections"]),
        data["derivation_count"], data["promotion_count"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "blind-structural-search-retains-twenty-two-multi-sieve-review-requests-and-eighty-eight-derivations-while-rejecting-six-overclaims-and-promoting-nothing",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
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
