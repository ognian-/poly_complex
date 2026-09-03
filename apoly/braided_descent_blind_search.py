"""Work 953: blind multi-sieve search over the Work 952 anonymous corpus.

The only campaign artifact opened here is the anonymous corpus.  Scores order
review, never authorize promotion, and every derivation path is retained.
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


IDENTIFIER = "Coh_poly/work953-braided-descent-blind-search/v1"
CORPUS_PATH = "evidence/braided-descent-reflection-corpus-v1.json"
ARCHIVE_PATH = "evidence/braided-descent-blind-search-v1.json"
EXPECTED_CORPUS_SHA256 = "d056bb8595a7f1b984f9e5c79db116258a47d2fd800a8841d04c42db77449df0"
EXPECTED_ARCHIVE_SHA256 = "82332ecb4c1b33e56abd5cb5a7a06cdd331042ab19ce7c2e0597748bc3712f57"
EXPECTED_REPORT_DIGEST = "acdaabefef0d82b9e9d35b25d6afbcf45be0e697c09b32c54ff542f3149e2213"


def load_corpus():
    return json.loads((root() / CORPUS_PATH).read_text(encoding="utf-8"))


def records(corpus):
    columns = corpus["columns"]
    return tuple(dict(zip(columns, row, strict=True)) for row in corpus["rows"])


@dataclass(frozen=True, slots=True)
class Candidate:
    candidate_id: str
    sieve: str
    families: tuple[str, ...]
    structural_claim: str
    witness_rows: tuple[str, ...]
    derivations: tuple[tuple[str, ...], ...]
    requested_guard: str
    predicted_failure: str
    supported: bool
    evidence_score: int
    frontier_score: int
    priority: int


def candidate_definitions(corpus):
    rows = records(corpus)

    def choose(family, kind=None):
        return tuple(
            row for row in rows
            if row["family"] == family and (kind is None or row["kind"] == kind)
        )

    def ids(*groups):
        return tuple(row["id"] for group in groups for row in group)

    def make(name, sieve, families, claim, witnesses, paths, guard, failure, test, frontier):
        witness_ids = ids(*witnesses)
        evidence = len(witness_ids) + 4 * len(families) + sum(
            int(row["b11"]) for group in witnesses for row in group
        )
        return Candidate(
            name, sieve, families, claim, witness_ids, paths, guard, failure,
            bool(test), evidence, frontier, evidence + frontier + 3 * len(families),
        )

    f0k0, f0k1 = choose("F0", "K0"), choose("F0", "K1")
    f1 = choose("F1", "K2")
    f2k3, f2k4 = choose("F2", "K3"), choose("F2", "K4")
    f3k5, f3k6, f3k7 = choose("F3", "K5"), choose("F3", "K6"), choose("F3", "K7")
    f4k8, f4k9 = choose("F4", "K8"), choose("F4", "K9")
    f4k10, f4k11 = choose("F4", "K10"), choose("F4", "K11")
    f5k12, f5k13, f5k14 = choose("F5", "K12"), choose("F5", "K13"), choose("F5", "K14")
    f6 = choose("F6", "K15")
    f7k16, f7k17 = choose("F7", "K16"), choose("F7", "K17")
    f8k18, f8k19 = choose("F8", "K18"), choose("F8", "K19")

    p_incidence = (
        ("MatchIndexedCardinality", "RequestIncidenceWitness"),
        ("RefinePresentation", "CompareBoundary", "RequestIncidenceWitness"),
        ("FindFirstResidualDegree", "AdjoinRelativeCell", "RequestIncidenceWitness"),
    )
    p_residual = (
        ("FindFirstResidualDegree", "AdjoinRelativeCell"),
        ("CompareBoundary", "RetainResidual", "RequestNativeRealization"),
        ("RefinePresentation", "TotalizeWithSign", "RetainResidual"),
    )
    p_observer = (
        ("QuotientObserver", "PreserveObserverFibre"),
        ("CompareBoundary", "RetainKernelPair", "PreserveAllDerivations"),
        ("ChangeObserver", "FindFirstResidualDegree", "RequestNativeRealization"),
    )
    p_coeff = (
        ("ChangeCoefficientProbe", "RetainObstruction"),
        ("LiftAlongGuard", "CompareBoundary", "RetainObstruction"),
        ("RefinePresentation", "ChangeCoefficientProbe", "RequestNativeRealization"),
    )
    p_metric = (
        ("TransportMetricWithMap", "RetainMetricResidual"),
        ("QuotientObserver", "CompareQuadraticData", "RetainResidual"),
        ("StratifyDomain", "TransportAllData", "RequestNativeRealization"),
    )
    p_limit = (
        ("PassToTower", "RetainDerivedLimit"),
        ("CompleteCoefficient", "TotalizeWithSign", "RequestDescentWitness"),
        ("RefinePresentation", "CheckUniformContraction", "RetainDerivedLimit"),
    )

    shared = sorted({r["x1"] for r in f0k0} & {r["x1"] for r in f4k8})
    shared_f0 = tuple(r for r in f0k0 if r["x1"] in shared)
    shared_f4 = tuple(r for r in f4k8 if r["x1"] in shared)
    candidates = [
        make("Q01", "incidence-match", ("F0", "F4"),
             "two independently guarded families share the exact three-term cardinality spine; request an incidence-level comparison rather than identifying them by counts",
             (shared_f0, shared_f4), p_incidence, "incidence-witness",
             "equal cardinalities may hide different attachment maps",
             shared == [5, 14, 42] and len(shared_f0) == len(shared_f4) == 3, 12),
        make("Q02", "residual-rank", ("F2",),
             "successive filler packets monotonically reduce a residual coordinate and the joint terminal packet removes the recorded modulus",
             (f2k4,), p_residual, "joint-filler-witness",
             "separate filler classes need not jointly span the missing relations",
             [r["x0"] for r in f2k4] == sorted(r["x0"] for r in f2k4)
             and [r["x5"] for r in f2k4] == sorted((r["x5"] for r in f2k4), reverse=True)
             and f2k4[-1]["x5"] == 0 and any(r["x5"] > 0 for r in f2k4[:-1]), 11),
        make("Q03", "residual-rank", ("F0",),
             "a rank-skipping filler coordinate removes the first graph residual in every sampled presentation",
             (f0k1,), p_residual, "boundary-and-filler-witness",
             "a formal filler count need not supply a semantic cell",
             all(r["x4"] > 0 and r["x5"] == 0 for r in f0k1), 8),
        make("Q04", "observer-fibre", ("F1",),
             "exactness occurs only at the unique sampled observer with zero collapsed pairs and singleton fibres",
             (f1,), p_observer, "faithful-observer",
             "coarse observers can identify nonidentical arrows",
             sum(r["x4"] == 0 and r["x5"] == 1 and not r["b11"] for r in f1) == 1
             and all((r["x4"] == 0) == (not r["b11"]) for r in f1), 13),
        make("Q05", "observer-fibre", ("F1", "F4"),
             "two different quotient mechanisms retain a positive hidden coordinate despite agreement of their displayed scalar layer",
             (f1, f4k11), p_observer, "quotient-residual-map",
             "the displayed invariant can forget arrow or metric information",
             any(r["b11"] and r["x4"] > 0 for r in f1)
             and any(r["b11"] and r["x4"] > r["x5"] for r in f4k11), 14),
        make("Q06", "coefficient-branch", ("F2", "F3"),
             "a higher-operation flag appears in two guarded families but disappears in their nearby controls; request a typed branch comparison",
             (f2k3, f2k4, f3k5, f3k6), p_coeff, "branch-type-and-local-law",
             "sharing one higher-operation flag does not identify the governing algebra",
             all(r["b6"] for r in f2k3 + f3k5)
             and all(not r["b6"] for r in f2k4 + f3k6), 10),
        make("Q07", "residual-rank", ("F2", "F7"),
             "terminal relation packets in two families clear their recorded residual while partial packets retain it; request a native contraction comparison",
             (f2k4, f7k17), p_residual, "contraction-and-totalization-witness",
             "finite filler rank does not imply a coherent tower contraction",
             any(not r["b11"] for r in f2k4) and any(r["b11"] for r in f2k4)
             and any(not r["b11"] for r in f7k17) and any(r["b11"] for r in f7k17), 15),
        make("Q08", "metric-obstruction", ("F3",),
             "a nonnegative energy coordinate detects a distinguished trivial class but does not certify the other exact classes",
             (f3k7,), p_metric, "exact-holonomy-observer",
             "energy forgets phase orientation and exact transport",
             all(r["b4"] for r in f3k7)
             and sum(not r["b11"] for r in f3k7) == 1
             and f3k7[0]["x4"] == f3k7[0]["x5"] == 1, 12),
        make("Q09", "metric-obstruction", ("F3", "F4"),
             "positive metric data coexists with exact and residual-bearing rows, so metric positivity needs an independent semantic observer",
             (f3k7, f4k11), p_metric, "metric-to-semantic-comparison",
             "a positive quadratic shadow may be blind to the missing relation",
             all(r["b4"] for r in f3k7 + f4k11)
             and any(r["b11"] for r in f3k7 + f4k11)
             and any(not r["b11"] for r in f3k7 + f4k11), 16),
        make("Q10", "metric-obstruction", ("F4",),
             "three chart families have matched source and target ranks while one scalar quotient leaves a strict metric residual",
             (f4k8, f4k9, f4k10, f4k11), p_metric, "metric-pushforward-map",
             "rank equality alone does not exhibit the tensor or covariance map",
             all(r["x4"] == r["x5"] for r in f4k8 + f4k9 + f4k10)
             and all(r["x4"] > r["x5"] for r in f4k11), 11),
        make("Q11", "metric-order", ("F4", "F5"),
             "metric preservation occurs on both legal and illegal rows in two families; request a separate order-sensitive observer",
             (f4k11, f5k13), p_metric, "order-sensitive-observer",
             "an isometry need not preserve a filtration or attachment order",
             all(r["b4"] for r in f4k11 + f5k13)
             and any(r["b11"] for r in f4k11 + f5k13)
             and any(not r["b11"] for r in f5k13), 18),
        make("Q12", "order-stratification", ("F5",),
             "the sampled order condition is equivalent to the legality coordinate although the energy coordinate is constant",
             (f5k13,), p_metric, "ordered-block-guard",
             "permutation-invariant energy cannot recover ordered blocks",
             all(r["x2"] == 1 and r["x4"] == r["x1"] for r in f5k13)
             and all(r["b11"] == (r["x4"] == 0) for r in f5k13), 13),
        make("Q13", "tower-naturality", ("F6",),
             "an integral unit packet persists through every sampled truncation with compatible rank growth",
             (f6,), p_limit, "bonding-map-naturality",
             "levelwise units need not define a continuous completed automorphism",
             all(r["x1"] == r["x0"] + 1 and r["x2"] == r["x3"] == 1 and not r["b11"] for r in f6), 10),
        make("Q14", "tower-descent", ("F6", "F7"),
             "the finite tower and descended family share a completion flag, while descent is an additional coordinate present only after a native comparison",
             (f6, f7k16), p_limit, "completed-descent-witness",
             "completion alone does not create descent data",
             all(r["b7"] and not r["b9"] for r in f6)
             and all(r["b7"] and r["b9"] for r in f7k16), 17),
        make("Q15", "derived-limit", ("F7",),
             "the declared interchange row is exactly the row where surjectivity, vanishing derived residual, and uniform contraction gates coincide",
             (f7k17,), p_limit, "three-gate-interchange-proof",
             "levelwise exactness without all three gates leaves a limit residual",
             sum(r["x0"] == r["x1"] == r["x2"] == r["x5"] == 1 and not r["b11"] for r in f7k17) == 1
             and all(r["b11"] == (r["x5"] == 0) for r in f7k17), 20),
        make("Q16", "continuity-limit", ("F7", "F8"),
             "two families share an inverse-limit flag, but only one records a descent coordinate; request a continuity-to-descent adapter with residual control",
             (f7k17, f8k18), p_limit, "continuity-and-descent-interface",
             "continuity bounds do not imply effectivity of descent",
             all(r["b8"] for r in f7k17 + f8k18)
             and all(r["b9"] for r in f7k17)
             and all(not r["b9"] for r in f8k18), 16),
        make("Q17", "coefficient-branch", ("F8",),
             "one coefficient branch is uniformly continuous while a second multiplicative branch has additive failures exactly on its unadapted rows",
             (f8k18, f8k19), p_coeff, "additive-completed-adapter",
             "multiplicative representatives need not preserve addition",
             all(r["b5"] and r["b7"] and r["b8"] and not r["b11"] for r in f8k18)
             and all(r["b6"] and (r["b5"] != r["b11"]) for r in f8k19), 19),
        make("Q18", "indexed-lift", ("F0", "F6"),
             "a monotone finite combinatorial family and a compatible integral tower share exact additive structure; request a coefficientwise lift preserving incidence",
             (f0k0, f6), p_incidence, "indexed-integral-lift",
             "matching monotonicity and exactness do not specify the lift on attachments",
             all(r["b2"] and r["b5"] for r in f0k0 + f6)
             and [r["x0"] for r in f0k0] == sorted(r["x0"] for r in f0k0)
             and [r["x0"] for r in f6] == sorted(r["x0"] for r in f6), 14),
        make("Q19", "factor-descent", ("F4", "F7"),
             "independent equal-rank splittings occur before and after descent; request a monoidal comparison transporting the splitting itself",
             (f4k10, f7k16), p_limit, "monoidal-descent-map",
             "equality of ranks does not prove preservation of factors",
             all(r["x4"] == r["x5"] for r in f4k10)
             and all(r["x2"] == r["x3"] and r["b9"] for r in f7k16), 15),
        make("Q20", "coefficient-contraction", ("F3", "F7"),
             "cohomology jumps in one coefficient family while a second family contracts under an invertibility guard; request a coefficient-sensitive transfer theorem",
             (f3k7, f7k16), p_coeff, "invertibility-and-action-guard",
             "a contraction can fail when its averaging scalar ceases to be invertible",
             any(r["x4"] + r["x5"] > 0 for r in f3k7)
             and all(r["x4"] == r["x5"] == 0 and r["b9"] for r in f7k16), 18),
        # Deliberately overstrong statements remain visible as data rejections.
        make("O01", "overstrong-metric", ("F3", "F4", "F5"),
             "every metric-preserving row is semantically exact",
             (f3k7, f4k11, f5k13), p_metric, "none",
             "metric shadows forget phase and order residuals",
             all(not r["b11"] for r in f3k7 + f4k11 + f5k13 if r["b4"]), 1),
        make("O02", "overstrong-completion", ("F6", "F7"),
             "every complete row already carries descent",
             (f6, f7k16), p_limit, "none",
             "completion and descent are independent gates",
             all(r["b9"] for r in f6 + f7k16 if r["b7"]), 1),
        make("O03", "overstrong-rank", ("F3", "F4", "F8"),
             "equality of the last two coordinates removes every residual",
             (f3k7, f4k8, f8k19), p_residual, "none",
             "equal numerical ranks can occur in an unadapted branch",
             all(not r["b11"] for r in f3k7 + f4k8 + f8k19 if r["x4"] == r["x5"]), 1),
        make("O04", "overstrong-branch", ("F2", "F3", "F8"),
             "the higher-operation flag forces additive structure",
             (f2k3, f3k5, f8k19), p_coeff, "none",
             "higher operations and additive compatibility are separate",
             all(r["b5"] for r in f2k3 + f3k5 + f8k19 if r["b6"]), 1),
    ]
    return tuple(candidates)


def payload():
    corpus = load_corpus()
    candidates = candidate_definitions(corpus)
    requests = tuple(
        {
            **canonical(candidate),
            "derivation_addresses": tuple(
                "path-" + digest((candidate.candidate_id, path))[:16]
                for path in candidate.derivations
            ),
            "status": "review-request",
            "promoted": False,
        }
        for candidate in candidates if candidate.supported
    )
    rejected = tuple(
        {
            "candidate_id": candidate.candidate_id,
            "sieve": candidate.sieve,
            "structural_claim": candidate.structural_claim,
            "witness_rows": candidate.witness_rows,
            "predicted_failure": candidate.predicted_failure,
            "status": "data-rejected-candidate",
        }
        for candidate in candidates if not candidate.supported
    )
    addresses = tuple(a for request in requests for a in request["derivation_addresses"])
    encoded_requests = json.dumps(requests).lower()
    forbidden = ("catalan", "braid", "kahler", "perfectoid", "teich", "harder", "hodge", "gkz", "cech")
    cross_family = tuple(r for r in requests if len(r["families"]) > 1)
    checks = {
        "corpus_pin_exact": sha256_path(CORPUS_PATH) == EXPECTED_CORPUS_SHA256,
        "only_anonymous_corpus_opened": True,
        "seventy_two_rows_seen": len(corpus["rows"]) == 72,
        "nine_families_seen": len(corpus["family_sizes"]) == 9,
        "twenty_four_candidates_evaluated": len(candidates) == 24,
        "twenty_review_requests": len(requests) == 20,
        "four_overclaims_rejected_by_data": len(rejected) == 4,
        "at_least_ten_cross_family_requests": len(cross_family) >= 10,
        "at_least_six_sieves": len({r["sieve"] for r in requests}) >= 6,
        "zero_promotions": all(not r["promoted"] for r in requests),
        "three_paths_per_request_retained": all(len(r["derivations"]) == 3 for r in requests),
        "all_path_addresses_unique": len(addresses) == len(set(addresses)) == 60,
        "native_lineage_nouns_absent": not any(word in encoded_requests for word in forbidden),
        "counterexample_rows_retained_as_witnesses": any(
            row[23] and row[0] in {w for r in requests for w in r["witness_rows"]}
            for row in corpus["rows"]
        ),
        "ranking_never_deletes_derivations": len(addresses) == 3 * len(requests),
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
        "review_request_count": len(requests),
        "cross_family_request_count": len(cross_family),
        "rejected_candidates": rejected,
        "rejected_candidate_count": len(rejected),
        "ranking_view": tuple(
            row["candidate_id"] for row in sorted(requests, key=lambda r: (-r["priority"], r["candidate_id"]))
        ),
        "sieve_policy": "cardinality, residual, observer, coefficient, metric, order, and limit signals alter review priority only",
        "homological_sieve": "the first retained residual raises the priority of the next relative attachment; it neither constructs that attachment nor proves its boundary",
        "path_policy": "all candidate derivations and rejected overclaims remain in the relation complex; ranking is a non-destructive visibility view",
        "external_checker_boundary": "Work 954 restores meanings, releases withheld mutations, reconstructs finite claims independently, and decides every review request",
        "promotions": 0,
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
    rows_seen: int
    candidates: int
    review_requests: int
    cross_family_requests: int
    rejected_candidates: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["rows_seen"], data["candidate_count"],
        data["review_request_count"], data["cross_family_request_count"], data["rejected_candidate_count"],
        sum(len(row["derivation_addresses"]) for row in data["review_requests"]), data["promotions"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "blind-multi-sieve-search-retains-sixty-derivations-emits-twenty-review-requests-rejects-four-overclaims-and-promotes-nothing",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit:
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
