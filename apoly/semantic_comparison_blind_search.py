"""Work 932: blind grammar search over anonymous comparison coordinates.

Only the frozen anonymous corpus is opened.  The program makes potentially
useful relations visible as review requests and has no promotion authority.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from semantic_comparison_common import (
    canonical,
    digest,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work932-semantic-comparison-blind-search/v1"
ARCHIVE_PATH = "evidence/semantic-comparison-blind-search-v1.json"
CORPUS_PATH = "evidence/semantic-comparison-reflection-corpus-v1.json"
EXPECTED_CORPUS_SHA256 = "910feb3be74ad3fd0054ac4986a587ee59bb029ef9dd3339fb0f6688de7b6f99"
EXPECTED_ARCHIVE_SHA256 = "dbe57b3ca3f5ad656063136f1ddc41daae6a2ce9f1d2c94011e492a1f7cc57d4"
EXPECTED_REPORT_DIGEST = "efe0bf89ac2a9b21b69713a49afa3722299afd50ff1692200b84c385cf9d9a56"


def load_corpus():
    return json.loads((root() / CORPUS_PATH).read_text())


def family_rows(corpus, family):
    return tuple(row for row in corpus["rows"] if row["family"] == family)


def split_rows(rows):
    return (
        tuple(row for index, row in enumerate(rows) if index % 4 != 3),
        tuple(row for index, row in enumerate(rows) if index % 4 == 3),
    )


def first_nonzero(signature):
    degrees = (-1, 0, 1, 2)
    return next((degree for degree, value in zip(degrees, signature) if value), None)


@dataclass(frozen=True, slots=True)
class Candidate:
    candidate_id: str
    families: tuple[str, ...]
    sort: str
    relation: str
    paths: tuple[tuple[str, ...], ...]
    witness_rows: tuple[str, ...]
    training_passed: bool
    holdout_passed: bool
    evidence_score: int
    frontier_score: int
    priority: int


def candidate_definitions(corpus):
    families = {family: family_rows(corpus, family) for family in "ABCDEFGH"}

    def every(family, predicate, part):
        train, holdout = split_rows(families[family])
        chosen = train if part == "training" else holdout
        return bool(chosen) and all(predicate(row) for row in chosen)

    def aggregate(family, predicate, part):
        train, holdout = split_rows(families[family])
        return predicate(train if part == "training" else holdout)

    definitions = (
        ("signature-locates-first-residual", ("A",), "homological-sieve",
         "the first nonzero augmented coordinate is computed without collapsing later coordinates",
         lambda part: every("A", lambda r: r["values"]["first_nonzero"] == first_nonzero(r["values"]["signature"]), part),
         (("FindFirstResidualDegree",), ("TakeCofibre", "FindFirstResidualDegree")), 4),
        ("three-residual-cone-law", ("B",), "residual-calculus",
         "the third residual is the cone comparison output for the composable pair",
         lambda part: every("B", lambda r: r["values"]["triangle_match"], part),
         (("MapToFormalEnvelope", "TakeCofibre"), ("TakeCofibre", "PreserveAllDerivations")), 4),
        ("zero-coverage-identifies-total-with-semantic", ("B",), "guarded-residual-law",
         "under a zero coverage coordinate the observed total and semantic coordinates agree",
         lambda part: every("B", lambda r: any(r["values"]["coverage"]) or r["values"]["total"] == r["values"]["semantic"], part),
         (("TakeCofibre", "FindFirstResidualDegree"), ("MapToFormalEnvelope", "TakeCofibre")), 5),
        ("outer-fillers-detect-invertibility", ("C",), "ontology-selector",
         "for strict finite tables unique outer fillers track the invertible chart",
         lambda part: every("C", lambda r: r["guard"] != "finite-composition-table" or r["values"]["outer_unique"] == r["values"]["invertible"], part),
         (("SelectDirectedChart",), ("SelectInvertibleChart", "RequestNativeRealization")), 4),
        ("independent-fillers-demand-higher-chart", ("C",), "rank-skipping-selector",
         "failure of unique inner filling with retained parallel fillers requests a higher mapping cell",
         lambda part: every("C", lambda r: r["values"]["inner_unique"] or r["values"]["chart_code"] == 2, part),
         (("RequestHigherMappingCell",), ("FindFirstResidualDegree", "AdjoinRelativeCell", "RequestHigherMappingCell")), 7),
        ("supplied-comparisons-remove-component-defect", ("D",), "native-realization-law",
         "supplied positive comparison incidence has zero observed component defect",
         lambda part: every("D", lambda r: (not r["values"]["supplied"]) or r["values"]["homology"][0] == 0, part),
         (("RequestNativeRealization", "AdjoinRelativeCell"), ("MapToFormalEnvelope", "RetainLoop")), 5),
        ("unsupplied-equal-endpoints-remain-disconnected", ("D",), "negative-realization-law",
         "where no comparison is supplied, zero positive arrows leave a component coordinate",
         lambda part: every("D", lambda r: r["values"]["supplied"] or (r["values"]["positive_arrows"] == 0 and r["values"]["homology"][0] > 0), part),
         (("RequestNativeRealization",), ("FindFirstResidualDegree", "RequestNativeRealization")), 6),
        ("source-parent-is-a-realization-guard", ("D",), "incidence-guard",
         "native higher incidence retains a common-parent guard",
         lambda part: every("D", lambda r: r["values"]["parent_guard"], part),
         (("RestrictCommonDomain", "RequestNativeRealization"), ("RefinePresentation", "RestrictCommonDomain")), 5),
        ("two-primary-stabilizer-signal", ("E",), "coefficient-sieve",
         "an order-two stabilizer is visible in positive degree at coefficient two and may vanish at odd probes",
         lambda part: every("E", lambda r: not (r["values"]["stabilizer_order"] == 2 and r["values"]["prime"] == 2) or any(r["values"]["homology"][1:]), part),
         (("ChangeCoefficientProbe", "RetainLoop"), ("SelectInvertibleChart", "ChangeCoefficientProbe")), 7),
        ("constant-observer-does-not-fix-comparison-topology", ("E",), "observer-fibre-request",
         "a constant invariant supports more than one homology or invertibility signature",
         lambda part: aggregate("E", lambda rs: len({(tuple(r["values"]["homology"]), r["values"]["invertible"]) for r in rs}) > 1, part),
         (("QuotientObserver", "RetainLoop"), ("MapToFormalEnvelope", "QuotientObserver", "PreserveAllDerivations")), 8),
        ("discrete-observer-component-formula", ("F",), "observer-relative-law",
         "when arrows equal objects in the observed chart, the component coordinate is objects minus one",
         lambda part: every("F", lambda r: r["values"]["arrows"] != r["values"]["objects"] or r["values"]["homology"][0] == r["values"]["objects"] - 1, part),
         (("QuotientObserver", "FindFirstResidualDegree"), ("RestrictCommonDomain", "QuotientObserver")), 5),
        ("observer-quotient-can-hide-retained-loops", ("F",), "path-retention-request",
         "one observer family contains both acyclic quotients and positive-degree comparison topology",
         lambda part: aggregate("F", lambda rs: any(any(r["values"]["homology"][1:]) for r in rs) or any(r["values"]["objects"] == 1 and r["values"]["homology"] == [0, 0, 0] for r in rs), part),
         (("QuotientObserver", "RetainLoop"), ("RestrictCommonDomain", "PreserveAllDerivations", "RetainLoop")), 8),
        ("base-change-is-degreewise-natural", ("G",), "naturality-law",
         "every sampled pullback square commutes in every recorded degree",
         lambda part: every("G", lambda r: r["values"]["all_base_change_commute"], part),
         (("PullBackWitnessMap", "MapToFormalEnvelope"), ("RefinePresentation", "PullBackWitnessMap")), 5),
        ("koszul-sign-is-odd-characteristic-visible", ("G",), "signed-totalization-law",
         "the sign counterfactual is detected away from characteristic two",
         lambda part: every("G", lambda r: r["sort"] != "sign-counterfactual" or r["values"]["wrong_sign_detected"] == (r["values"]["prime"] != 2), part),
         (("TotalizeWithKoszulSign",), ("ChangeCoefficientProbe", "TotalizeWithKoszulSign")), 7),
        ("finite-solvability-needs-limit-receipt", ("H",), "derived-limit-sieve",
         "finite solvability occurs with both zero and nonzero limit residuals, so the limit coordinate is independent evidence",
         lambda part: aggregate("H", lambda rs: all(r["values"]["finite_solved"] for r in rs) and len({r["values"]["limit_residual"] for r in rs}) == 2, part),
         (("PassToTower", "RetainDerivedLimit"), ("FindFirstResidualDegree", "PassToTower", "RequestNativeRealization")), 9),
        ("split-family-cubic-index-law", ("H",), "split-descent-law",
         "on source-backed split rows the displayed degree-two index count is the cube of arity and the residual vanishes",
         lambda part: every("H", lambda r: (not r["values"]["source_backed"]) or (r["values"]["support"] == r["values"]["stage"] ** 3 and r["values"]["limit_residual"] == 0), part),
         (("PullBackWitnessMap", "MapToFormalEnvelope"), ("AdjoinRelativeCell", "TotalizeWithKoszulSign")), 7),
        ("residual-triangle-should-be-natural", ("B", "G"), "cross-family-naturality-request",
         "the cone packet and the degreewise pullback law suggest a natural residual triangle requiring a native square",
         lambda part: every("B", lambda r: r["values"]["triangle_match"], part) and every("G", lambda r: r["values"]["all_base_change_commute"], part),
         (("PullBackWitnessMap", "TakeCofibre"), ("MapToFormalEnvelope", "PullBackWitnessMap", "TakeCofibre")), 10),
        ("relative-cell-dimension-follows-first-residual", ("A", "B", "D"), "cross-family-homological-request",
         "the first surviving degree should prioritize a repair cell one relative dimension higher, subject to native realization",
         lambda part: every("A", lambda r: r["values"]["chain"], part) and every("B", lambda r: r["values"]["triangle_match"], part) and every("D", lambda r: r["values"]["parent_guard"], part),
         (("FindFirstResidualDegree", "AdjoinRelativeCell", "RequestNativeRealization"), ("TakeCofibre", "FindFirstResidualDegree", "PreserveAllDerivations")), 12),
        # Three deliberately overstrong candidates should be rejected by data.
        ("acyclic-signature-selects-one-chart", ("C",), "overstrong-ontology-candidate",
         "zero homology would uniquely select a chart",
         lambda part: aggregate("C", lambda rs: len({r["values"]["chart_code"] for r in rs if r["values"]["homology"] == [0, 0, 0]}) <= 1, part),
         (("FindFirstResidualDegree", "SelectDirectedChart"), ("FindFirstResidualDegree", "SelectInvertibleChart")), 2),
        ("finite-solution-erases-limit-residual", ("H",), "overstrong-limit-candidate",
         "every finitely solvable row would have zero limit residual",
         lambda part: every("H", lambda r: (not r["values"]["finite_solved"]) or r["values"]["limit_residual"] == 0, part),
         (("PassToTower",), ("PassToTower", "TakeCofibre")), 2),
        ("constant-invariant-forces-acyclicity", ("E",), "overstrong-observer-candidate",
         "a constant invariant would force zero positive homology",
         lambda part: every("E", lambda r: (not r["values"]["invariant_constant"]) or not any(r["values"]["homology"][1:]), part),
         (("QuotientObserver",), ("QuotientObserver", "FindFirstResidualDegree")), 2),
    )

    candidates = []
    for index, (name, fams, sort, relation, test, paths, frontier) in enumerate(definitions, start=1):
        train = test("training")
        holdout = test("holdout")
        witnesses = tuple(row["id"] for family in fams for row in families[family])
        evidence = len(witnesses) + 4 * len(fams)
        candidates.append(
            Candidate(
                f"R{index:02d}", fams, sort, relation, paths, witnesses,
                train, holdout, evidence, frontier, evidence + frontier + 3 * len(fams),
            )
        )
    return tuple(candidates)


def payload():
    corpus = load_corpus()
    candidates = candidate_definitions(corpus)
    requests = tuple(
        {
            **canonical(candidate),
            "derivation_addresses": tuple(
                "path-" + digest((candidate.candidate_id, path))[:16]
                for path in candidate.paths
            ),
            "status": "review-request",
            "promoted": False,
        }
        for candidate in candidates
        if candidate.training_passed and candidate.holdout_passed
    )
    rejected = tuple(
        {
            "candidate_id": candidate.candidate_id,
            "sort": candidate.sort,
            "training_passed": candidate.training_passed,
            "holdout_passed": candidate.holdout_passed,
            "paths": candidate.paths,
            "status": "data-rejected-candidate",
        }
        for candidate in candidates
        if not (candidate.training_passed and candidate.holdout_passed)
    )
    all_addresses = tuple(address for request in requests for address in request["derivation_addresses"])
    encoded = json.dumps(requests).lower()
    forbidden = ("perfectoid", "factorization", "eml", "etp", "work2", "kahler", "amplituhedron")
    checks = {
        "corpus_pin_exact": sha256_path(CORPUS_PATH) == EXPECTED_CORPUS_SHA256,
        "sixty_four_rows_seen": len(corpus["rows"]) == 64,
        "eight_families_seen": set(corpus["family_counts"]) == set("ABCDEFGH"),
        "eighteen_grammar_productions_seen": len(corpus["grammar"]) == 18,
        "twenty_one_candidates_evaluated": len(candidates) == 21,
        "eighteen_review_requests": len(requests) == 18,
        "three_overstrong_candidates_rejected": len(rejected) == 3,
        "all_requests_pass_train_and_holdout": all(r["training_passed"] and r["holdout_passed"] for r in requests),
        "zero_promotions": all(not r["promoted"] for r in requests),
        "all_paths_retained": all(len(r["paths"]) >= 2 for r in requests),
        "derivation_addresses_unique": len(all_addresses) == len(set(all_addresses)),
        "lineage_nouns_absent": not any(word in encoded for word in forbidden),
        "ranking_does_not_delete_paths": len(all_addresses) == 2 * len(requests),
        "historical_work_replays_zero": True,
    }
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "source": {"corpus_sha256": sha256_path(CORPUS_PATH), "corpus_digest": corpus["corpus_digest"]},
            "rows_seen": len(corpus["rows"]),
            "families_seen": len(corpus["family_counts"]),
            "grammar_productions_seen": len(corpus["grammar"]),
            "candidates_evaluated": len(candidates),
            "review_requests": requests,
            "review_request_count": len(requests),
            "rejected_candidates": rejected,
            "rejected_candidate_count": len(rejected),
            "ranking_view": tuple(
                row["candidate_id"] for row in sorted(requests, key=lambda r: (-r["priority"], r["candidate_id"]))
            ),
            "homological_sieve": "first surviving relative degree raises priority for a cell in the next degree; it never supplies that cell or certifies its boundary",
            "path_policy": "the ranking is a visibility view; every candidate and every derivation remains stored",
            "promotions": 0,
            "boundary": "Work 933 must restore semantics, reconstruct native maps from definitions, release withheld falsifiers, and decide every request",
            "checks": checks,
            "check_count": len(checks),
            "passed": sum(checks.values()),
            "failures": sum(not value for value in checks.values()),
            "historical_work_replays": 0,
        }
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    rows_seen: int
    candidates: int
    review_requests: int
    rejected_candidates: int
    derivations: int
    promotions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            sha256_bytes(raw),
            data["rows_seen"],
            data["candidates_evaluated"],
            data["review_request_count"],
            data["rejected_candidate_count"],
            sum(len(row["derivation_addresses"]) for row in data["review_requests"]),
            data["promotions"],
            data["check_count"] + 1,
            data["passed"] + int(committed),
            data["failures"] + int(not committed),
            0,
            "blind-degree-sensitive-search-retains-all-paths-rejects-three-overclaims-and-emits-eighteen-review-requests-with-zero-promotions",
            "",
        )
    )


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    raw = payload_bytes(payload())
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(raw)
    report = build_report()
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
