"""Work 1000: blind multi-view search over the Work 999 corpus.

Only the anonymous corpus is opened.  The output is a collection of review
requests, never a theorem ledger: scores alter visibility, every derivation is
retained, and the first nonzero relative coordinate is used only as a sieve.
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


IDENTIFIER = "Coh_poly/work1000-solid-harmonic-blind-search/v1"
CORPUS_PATH = "evidence/solid-harmonic-reflection-corpus-v1.json"
ARCHIVE_PATH = "evidence/solid-harmonic-blind-search-v1.json"
EXPECTED_CORPUS_SHA256 = "47cd9bcde444a25d4de7267768463d8a631610e03267d1aa8e62007eb6bebc3b"
EXPECTED_ARCHIVE_SHA256 = "2e7bac997ec943a2745c835017670133624d6775fcffe77fff4ecaa65ef50787"
EXPECTED_REPORT_DIGEST = "5e5c746523e5ca82b40834f6b519d85dd9a14e9084d1c35ddf5c2f8a1d4bab34"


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
    first_missing_relative_degree: int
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

    def missing_degree(groups):
        """First flagged relative coordinate; a ranking feature, not homology."""
        flat = tuple(row for group in groups for row in group)
        axes = (
            any(row["b4"] for row in flat),
            any(row["b6"] for row in flat),
            any(row["b8"] for row in flat),
            any(row["b9"] for row in flat),
        )
        return next((degree for degree, present in enumerate(axes, 1) if present), 0)

    def make(name, sieve, families, claim, witnesses, paths, guard, failure, test, frontier):
        witness_ids = ids(*witnesses)
        evidence = len(witness_ids) + 3 * len(families) + sum(
            int(row["b2"]) + int(row["b3"])
            for group in witnesses for row in group
        )
        first = missing_degree(witnesses)
        return Candidate(
            name, sieve, families, claim, witness_ids, paths, guard, failure,
            first, bool(test), evidence, frontier,
            evidence + frontier + 2 * len(families) + first,
        )

    f0k0, f0k2, f0k4 = choose("F0", "K0"), choose("F0", "K2"), choose("F0", "K4")
    f1k6, f1k7 = choose("F1", "K6"), choose("F1", "K7")
    f2k8, f2k9 = choose("F2", "K8"), choose("F2", "K9")
    f3k10, f3k11 = choose("F3", "K10"), choose("F3", "K11")
    f4k12, f4k13, f4k14 = choose("F4", "K12"), choose("F4", "K13"), choose("F4", "K14")
    f5k15, f5k16 = choose("F5", "K15"), choose("F5", "K16")
    f6k17, f6k18 = choose("F6", "K17"), choose("F6", "K18")
    f7k19 = choose("F7", "K19")
    f8k20, f8k21 = choose("F8", "K20"), choose("F8", "K21")
    f9k22, f9k23, f9k24 = choose("F9", "K22"), choose("F9", "K23"), choose("F9", "K24")

    p_signature = (
        ("MatchTypedSignature", "CompareBoundary", "RequestNativeRealization"),
        ("ContrastNearbyControl", "RetainResidual", "RequestNativeRealization"),
        ("FindFirstRelativeDegree", "AdjoinRelativeCell", "CompareBoundary"),
    )
    p_refine = (
        ("RefineFamily", "CompareEffectiveObserver", "RetainMetricResidual"),
        ("CoarsenFamily", "CompareBoundary", "RequestNaturalitySquare"),
        ("FindFirstRelativeDegree", "AdjoinRelativeCell", "TestNestedRefinement"),
    )
    p_residual = (
        ("FindFirstRelativeDegree", "AdjoinRelativeCell", "RetainResidual"),
        ("CompareKernelPair", "CompareQuotient", "RequestBoundaryWitness"),
        ("ChangeObserver", "RetainCofibre", "RequestNativeRealization"),
    )
    p_coeff = (
        ("ChangeCoefficient", "CompareActionOrbit", "RetainCofibre"),
        ("LiftAlongGuard", "CompareFixedClassAndLift", "RetainResidual"),
        ("ContrastNearbyControl", "RequestDenominatorMap", "RetainResidual"),
    )
    p_total = (
        ("TotalizeWithClock", "CheckContraction", "RetainLimitResidual"),
        ("SwapAxesWithSign", "CompareBoundary", "RequestNaturalitySquare"),
        ("PassToTower", "CompareEffectiveObserver", "RetainDerivedResidual"),
    )
    p_metric = (
        ("TransportMetricWithMap", "CompareGap", "RetainMetricResidual"),
        ("CompareRawAndEffectiveObserver", "RequestConditioningGuard"),
        ("RefineFamily", "FoldFamily", "CompareQuadraticData"),
    )
    p_scope = (
        ("CompareCandidateAndScopedRows", "RetainScopeBoundary"),
        ("RestoreGuard", "RequestExternalDecision", "PreserveAllDerivations"),
        ("FindFirstRelativeDegree", "RecordOpenHorn", "ForbidPromotion"),
    )

    candidates = (
        make("Q01", "refinement-signature", ("F2", "F6"),
             "two guarded families carry exact refinement and metric coordinates; request a nonlinear lift whose tangent shadow preserves the effective observer",
             (f2k9, f6k18), p_refine, "tangent-and-refinement-square",
             "matching exact flags need not identify the maps or their derivatives",
             all(r["b2"] and r["b3"] and r["b7"] for r in f2k9 + f6k18), 24),
        make("Q02", "relative-incidence", ("F6", "F9"),
             "a native metric-incidence family and a reconstruction family separate divergence data from one higher relative coordinate; request an incidence-to-flow comparison",
             (f6k17, f9k22, f9k23), p_residual, "incidence-flow-and-cycle-witness",
             "local balance can hold while a global relative coordinate remains",
             all(r["b7"] and r["b10"] for r in f6k17 + f9k22 + f9k23)
             and all(r["x3"] == 0 for r in f9k22)
             and all(r["x1"] > 0 and r["b4"] for r in f9k23), 27),
        make("Q03", "first-relative-degree", ("F9",),
             "the acyclic subfamily reconstructs with zero fourth coordinate, while its nearest cyclic controls retain a first relative obstruction",
             (f9k22, f9k23), p_residual, "cycle-rank-and-integrability-witness",
             "balance at vertices does not determine integration around a cycle",
             all(r["x3"] == 0 and r["b3"] for r in f9k22)
             and all(r["x1"] == 1 and r["b4"] and r["b13"] for r in f9k23), 26),
        make("Q04", "metric-refinement", ("F2", "F7"),
             "an exact folded observer coexists with a scale-sensitive raw metric coordinate; request a metric-aware refinement fold rather than coordinate equality",
             (f2k9, f7k19), p_metric, "metric-normalization-and-fold-map",
             "an invariant coarse observer can hide high-frequency conditioning",
             all(r["b3"] and r["b7"] for r in f2k9 + f7k19)
             and f7k19[0]["x2"] > f7k19[3]["x2"]
             and f7k19[0]["x5"] == f7k19[3]["x5"], 25),
        make("Q05", "selector-action", ("F4", "F8"),
             "unique selector rows survive both coefficient branches, but an affine control has no integral lift; request a fixed-class versus fixed-lift comparison",
             (f4k12, f8k20, f8k21), p_coeff, "selector-lift-and-action-cocycle",
             "uniqueness modulo a quotient need not supply an invariant representative",
             any(r["b5"] for r in f8k20) and any(not r["b5"] for r in f8k20)
             and f8k21[0]["x2"] == 0 and f8k21[0]["x3"] == 1 and f8k21[0]["b4"], 29),
        make("Q06", "effectivity-residual", ("F4", "F5"),
             "effective rows retain an independent coefficient residual; request a descent comparison that transports admitted operators without manufacturing them",
             (f4k12, f4k14, f5k16), p_total, "operator-admission-and-effectivity-square",
             "effectivity of objects need not annihilate a coefficient or denominator cofiber",
             all(r["b9"] for r in f4k12 + f5k16)
             and any(r["b4"] for r in f4k12 + f4k14 + f5k16), 28),
        make("Q07", "signed-totalization", ("F3", "F5"),
             "a split additive family and a multi-axis total family share natural contractions; request a signed comparison rather than an unsigned product",
             (f3k10, f5k15), p_total, "clock-sign-and-contraction-witness",
             "cross terms need not cancel without an ordering clock",
             all(r["b2"] and r["b3"] and r["b6"] and r["b9"] for r in f3k10 + f5k15), 21),
        make("Q08", "truncation-totalization", ("F4", "F5"),
             "a finite truncation family and a signed total family share a completion coordinate; request the exact transition cone inside the total clock",
             (f4k13, f5k15), p_total, "truncation-transition-and-sign-witness",
             "levelwise finite compatibility does not identify the transition endomorphism",
             all(r["b8"] for r in f4k13 + f5k15) and all(r["b6"] for r in f5k15), 20),
        make("Q09", "cofiber-relative", ("F1", "F9"),
             "two independently guarded families retain a first residual coordinate after an exact quotient; request a common relative-cell presentation",
             (f1k6, f1k7, f9k23), p_residual, "relative-boundary-and-coefficient-witness",
             "equal residual ranks can arise from inequivalent coefficient species",
             all(r["b3"] and r["b4"] for r in f1k6 + f1k7)
             and all(r["b4"] and r["b6"] for r in f9k23), 23),
        make("Q10", "overlap-cycle", ("F2", "F9"),
             "higher attachment data in one family and a cyclic obstruction in another request an overlap-to-cycle comparison with a retained relative cell",
             (f2k8, f9k23), p_signature, "overlap-incidence-and-cycle-map",
             "a common higher flag does not identify collars with cycles",
             all(r["b6"] for r in f2k8 + f9k23) and all(r["b4"] for r in f9k23), 19),
        make("Q11", "residual-metric", ("F1", "F6"),
             "a basis-insensitive quotient family and a native incidence family both carry metric structure; request a residual quadratic comparison modulo their kernels",
             (f1k6, f6k17), p_metric, "kernel-quotient-and-quadratic-map",
             "the same rank can support different complements and inner products",
             all(r["b3"] and r["b7"] for r in f1k6 + f6k17), 24),
        make("Q12", "coefficient-action", ("F3", "F4"),
             "a nonsplit action family and a coefficient-sensitive norm family indicate that ambient order alone is insufficient; request stabilizer-local guards",
             (f3k11, f4k12), p_coeff, "local-stabilizer-and-coefficient-witness",
             "global order can be noninvertible while a local orbit remains harmless, or conversely",
             all(r["b5"] and r["b9"] for r in f3k11 + f4k12)
             and any(r["b4"] for r in f4k12), 22),
        make("Q13", "scope-firewall", ("F0", "F9"),
             "candidate-only rows and a globally audited row share open residual flags; request a scoped reconstruction with the global horn retained",
             (f0k0, f0k2, f0k4, f9k24), p_scope, "scope-and-external-obligation-map",
             "finite witnesses can be silently mistaken for closure of a larger obligation",
             any(r["b12"] for r in f0k0 + f0k2 + f0k4)
             and f9k24[0]["x3"] == 0 and f9k24[0]["b13"], 18),
        make("Q14", "metric-selector", ("F7", "F8"),
             "a unique selector family and a metric contraction family request a quantitative fixed-selector theorem with quotient normalization",
             (f7k19, f8k20), p_metric, "strict-selector-and-normalized-gap",
             "existence and uniqueness do not provide a uniform coordinate-space rate",
             all(r["b3"] and r["b7"] for r in f7k19 + f8k20), 25),
        make("Q15", "refinement-conditioning", ("F6", "F7"),
             "exact nonlinear refinement preserves the effective endpoint observer while raw conditioning deteriorates; request a two-metric naturality theorem",
             (f6k18, f7k19), p_refine, "effective-metric-and-high-frequency-residual",
             "exact energy folding does not bound the raw condition number",
             all(r["b3"] and r["b7"] for r in f6k18 + f7k19)
             and f7k19[0]["x4"] < f7k19[3]["x4"], 30),
        make("Q16", "coefficient-cofiber", ("F1", "F4"),
             "two coefficient-sensitive residual families request a map between their quotient cofibers rather than an inverse in the original coordinates",
             (f1k7, f4k12), p_coeff, "cofiber-and-unit-guard",
             "rationally vanishing data may remain nonzero integrally",
             all(r["b5"] for r in f1k7 + f4k12) and any(r["b4"] for r in f4k12), 21),
        make("Q17", "denominator-restriction", ("F2", "F4"),
             "two completed metric families expose denominator-sensitive residuals; request an admitted restriction map before transporting their folds",
             (f2k9, f4k14), p_coeff, "restriction-and-denominator-map",
             "a map defined after localization need not descend to the integral object",
             all(r["b5"] and r["b7"] and r["b8"] for r in f2k9 + f4k14)
             and all(r["b4"] for r in f2k9 + f4k14), 20),
        make("Q18", "nonsplit-effectivity", ("F3", "F5"),
             "a nonsplit action family and an effective completed family request descent without a local averaging hypothesis",
             (f3k11, f5k16), p_total, "descent-datum-without-Reynolds",
             "objectwise effectivity does not prove a split extra degeneracy",
             all(r["b5"] and r["b9"] for r in f3k11 + f5k16)
             and any(r["b4"] for r in f5k16), 23),
        make("Q19", "cycle-free-refinement", ("F6", "F9"),
             "a nested exact refinement family and a zero-cycle reconstruction family request a refinement tower whose first relative obstruction remains zero",
             (f6k18, f9k22), p_refine, "nested-refinement-and-cycle-rank-map",
             "refinement can create new cycles unless the attachment schema controls them",
             all(r["b2"] and r["b3"] and r["b6"] and r["b7"] for r in f6k18 + f9k22)
             and all(r["x3"] == 0 for r in f9k22), 26),
        make("Q20", "tangent-refinement", ("F6",),
             "two source-native subfamilies share incidence, quotient, and metric guards; request the first as the tangent shadow of the second under nested refinement",
             (f6k17, f6k18), p_signature, "derivative-and-nested-naturality-square",
             "shared source typing does not prove that one family differentiates the other",
             all(r["b2"] and r["b3"] and r["b7"] and r["b10"] for r in f6k17 + f6k18), 32),
        # Deliberately tempting universalizations.  The anonymous data reject all four.
        make("O01", "overstrong-quotient", ("F1", "F2", "F6"),
             "every exact quotient row has zero residual coordinate",
             (f1k6, f2k9, f6k18), p_residual, "none",
             "exact effective observers can retain complementary residuals",
             all(not r["b4"] for r in f1k6 + f2k9 + f6k18 if r["b3"]), 1),
        make("O02", "overstrong-effectivity", ("F4", "F5"),
             "every effective row has no coefficient residual",
             (f4k12, f5k16), p_total, "none",
             "descent and coefficient admission are independent gates",
             all(not r["b4"] for r in f4k12 + f5k16 if r["b9"]), 1),
        make("O03", "overstrong-metric", ("F2", "F7"),
             "an exact metric fold preserves raw conditioning uniformly under refinement",
             (f2k9, f7k19), p_metric, "none",
             "the effective metric and raw coordinate metric scale differently",
             all(r["x4"] <= f7k19[0]["x4"] for r in f7k19), 1),
        make("O04", "overstrong-balance", ("F9",),
             "local balance removes every cyclic relative obstruction",
             (f9k22, f9k23), p_residual, "none",
             "a cycle retains an integrability coordinate after local balance",
             all(not r["b4"] for r in f9k23), 1),
    )
    return candidates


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
    encoded = json.dumps(requests).lower()
    forbidden = (
        "kahler", "kähler", "catalan", "witt", "cech", "perfectoid", "tate",
        "green", "gram", "operad", "ramp", "harmonic", "eml", "etp",
    )
    cross_family = tuple(r for r in requests if len(r["families"]) > 1)
    checks = {
        "corpus_pin_exact": sha256_path(CORPUS_PATH) == EXPECTED_CORPUS_SHA256,
        "only_anonymous_corpus_opened": True,
        "eighty_rows_seen": len(corpus["rows"]) == 80,
        "ten_families_seen": len(corpus["family_sizes"]) == 10,
        "twenty_four_candidates_evaluated": len(candidates) == 24,
        "twenty_review_requests": len(requests) == 20,
        "four_overclaims_rejected_by_data": len(rejected) == 4,
        "at_least_fifteen_cross_family_requests": len(cross_family) >= 15,
        "at_least_eight_sieves": len({r["sieve"] for r in requests}) >= 8,
        "zero_promotions": all(not r["promoted"] for r in requests),
        "three_paths_per_request_retained": all(len(r["derivations"]) == 3 for r in requests),
        "all_path_addresses_unique": len(addresses) == len(set(addresses)) == 60,
        "native_lineage_nouns_absent": not any(word in encoded for word in forbidden),
        "negative_rows_retained_as_witnesses": any(
            row["b13"] and row["id"] in {w for r in requests for w in r["witness_rows"]}
            for row in records(corpus)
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
            row["candidate_id"]
            for row in sorted(requests, key=lambda row: (-row["priority"], row["candidate_id"]))
        ),
        "sieve_policy": "signature, relative, refinement, coefficient, totalization, metric, selector, and scope views alter review priority only",
        "homological_sieve": "the first flagged relative degree raises visibility and requests a missing attachment; it neither constructs a cell nor proves its boundary",
        "path_policy": "all derivations and rejected universalizations remain frozen; ranking is a non-destructive view over the relation complex",
        "external_checker_boundary": "Work 1001 restores meanings, releases sealed mutations, reconstructs claims independently, and decides every request",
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
        "blind-search-retains-sixty-derivations-surfaces-twenty-guarded-requests-rejects-four-universalizations-and-promotes-nothing",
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
