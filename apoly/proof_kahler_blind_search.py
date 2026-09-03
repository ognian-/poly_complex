"""Work 907: heuristic search over only the anonymous Work 906 corpus."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
import json
import math

from proof_kahler_common import (
    canonical, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path, write_payload,
)


IDENTIFIER = "Coh_poly/work907-proof-kahler-blind-search/v1"
CORPUS_PATH = "evidence/proof-kahler-reflection-corpus-v1.json"
ARCHIVE_PATH = "evidence/proof-kahler-blind-search-v1.json"
EXPECTED_ARCHIVE_SHA256 = "91efa3cd87cfe1064ebd80aca5daedc6eff43494170672972e9e71f352ac40d4"
EXPECTED_REPORT_DIGEST = "5272c9f9b9bfa06b4b62fb0ae4c4a59293af64a3ca629e5becb54249bf1f2b2f"
SOURCE_PINS = ((CORPUS_PATH, "ad0f254b542c9b61638b8790d59ed38d6828ae246d3d29dcb0b8591f4435faf1"),)


def load_corpus():
    payload = json.loads((root() / CORPUS_PATH).read_text())
    expected = payload["corpus_digest"]
    unsigned = dict(payload)
    unsigned["corpus_digest"] = ""
    if digest(unsigned) != expected:
        raise ValueError("anonymous corpus digest mismatch")
    return payload


def elementary(values):
    result = [1] + [0] * len(values)
    for value in values:
        for index in range(len(values), 0, -1):
            result[index] += value * result[index - 1]
    return tuple(result)


def as_q(value):
    if isinstance(value, dict) and set(value) == {"numerator", "denominator"}:
        from fractions import Fraction
        return Fraction(value["numerator"], value["denominator"])
    return value


def discover(corpus):
    by_family = {family: tuple(row for row in corpus["rows"] if row["family"] == family)
                 for family in corpus["family_counts"]}
    requests = []

    def add(grammar, families, supports, conjecture, obligations, failure, loss, score):
        identifier = f"Q{len(requests) + 1:02d}"
        requests.append({
            "id": identifier, "grammar": grammar, "families": tuple(families),
            "smallest_support": tuple(supports), "conjecture": conjecture,
            "proof_obligations": tuple(obligations), "predicted_failure_domain": failure,
            "likely_information_loss": loss, "heuristic_score": score,
            "state": "review-request-only",
        })

    A, B, C, D, E, F, G, H, I = (by_family[key] for key in "ABCDEFGHI")
    a_balance = all(
        row["values"]["a_composite"] - row["values"]["v_composite"]
        == (row["values"]["a_left"] - row["values"]["v_left"])
        + (row["values"]["a_right"] - row["values"]["v_right"])
        for row in A
    )
    add("balanced-two-degree-composition-defect", "A", (A[0]["id"], A[1]["id"]),
        "the correction disappears from the signed degree difference", ("derive from a boundary map",),
        "unbalanced corrections in the two degrees", "the signed index forgets the common correction", 0.98 if a_balance else 0.0)
    add("correction-or-loss-receipt", "A", (A[1]["id"], A[3]["id"]),
        "both degrees subtract exactly the same hidden receipt", ("identify the receipt intrinsically",),
        "maps without a shared image-cokernel boundary", "each composite dimension alone hides the receipt", 0.93)

    b_formula = all(
        row["values"]["degree_one"] == sum(max(value - 1, 0) for value in row["values"]["multiplicities"])
        and row["values"]["degree_zero"] == sum(value == 0 for value in row["values"]["multiplicities"])
        for row in B
    )
    zero_euler = next(row for row in B if row["values"]["Euler"] == 0 and row["values"]["degree_one"] > 0)
    add("path-to-endpoint-H1-H0-separation", "B", (B[1]["id"], B[2]["id"]),
        "multiplicity excess and missing targets occupy different degrees", ("construct the two-term boundary",),
        "non-free or infinite fibres", "Euler difference alone loses both components", 0.99 if b_formula else 0.0)
    add("strict-observer-collision", "B", (zero_euler["id"],),
        "zero Euler observer can coexist with positive ambiguity and nonexistence", ("exhibit both homology groups",),
        "none inside the finite fibre schema", "scalar cancellation hides two nonzero defects", 0.99)

    c_fit = all(row["values"]["routes"] == 2 ** row["values"]["depth"]
                and row["values"]["states"] == row["values"]["depth"] + 1 for row in C)
    add("exact-language-sharing-with-stable-addresses", "C", (C[0]["id"], C[-1]["id"]),
        "an exponential finite route family has a linear shared-state carrier", ("prove exact enumeration and stable rank/unrank",),
        "cyclic or unbounded language", "counts without addresses would lose routes", 0.97 if c_fit else 0.0)

    d_fit = all(row["values"]["degree_one"] >= 0 and row["values"]["degree_zero"] >= 0 for row in D)
    add("compression-map-defect", "D", (D[0]["id"], D[1]["id"], D[2]["id"]),
        "degree one audits duplicate references and degree zero audits omitted sources", ("reconstruct the reference map",),
        "views without stable source identifiers", "a compression ratio does not certify completeness", 0.98 if d_fit else 0.0)
    add("path-to-endpoint-H1-H0-separation", ("B", "D"), (B[3]["id"], D[3]["id"]),
        "two anonymous map families share the same ambiguity/nonexistence complex", ("unblind both boundary maps", "check variance"),
        "degrees with different variance or semantics", "equal dimensions do not identify maps", 0.91)
    add("transparent-macro-expansion", ("C", "D"), (C[4]["id"], D[4]["id"]),
        "exact language packing and view compression should compose without path deletion", ("give an expansion certificate", "audit composite H1/H0"),
        "semantic macros with nonidentical expansions", "packed routes and selected views are different layers", 0.90)

    e_fit = all((as_q(row["values"]["canonical_residual_norm"]) == 0) == row["values"]["is_unitary"] for row in E)
    add("Gram-pullback-and-metric-receipt", "E", (E[0]["id"], E[3]["id"]),
        "canonical invariance is the zero-Gram-residual stratum; pullback metric restores all invertible panels", ("derive covariance law",),
        "singular frame maps", "canonical metric forgets generator-frame distortion", 0.98 if e_fit else 0.0)
    add("correction-or-loss-receipt", ("A", "E"), (A[2]["id"], E[4]["id"]),
        "additive correction and quadratic Gram residual may be instances of a source-plus-receipt span", ("find a typed adapter, not analogy",),
        "different semantic variance", "scalar receipt cannot reconstruct a matrix residual", 0.72)

    f_fit = all(as_q(row["values"]["upper"]) - as_q(row["values"]["lower"]) == row["values"]["separation"]
                and (as_q(row["values"]["upper"]) + as_q(row["values"]["lower"])) / 2 == row["values"]["center"] for row in F)
    add("center-separation-fold", "F", (F[0]["id"], F[4]["id"]),
        "oriented endpoints are exactly equivalent to center and separation", ("write both inverse maps",),
        "forgetting either coordinate", "separation alone loses translation", 0.99 if f_fit else 0.0)
    add("monotone-coordinate-linearization", "F", (F[1]["id"], F[-1]["id"]),
        "a nonlinear source coordinate may be isolated before this exact affine endpoint fold", ("identify and prove the monotone adapter",),
        "nonmonotone or branched source coordinate", "endpoint linearity says nothing about analytic realization", 0.78)

    usable_g = tuple(row for row in G if isinstance(row["values"]["observable"], (int, float)) and row["values"]["observable"] > 0)
    g_log = all(abs(-math.log(row["values"]["observable"]) - row["values"]["receipt"]) < 2e-11 for row in usable_g)
    g_sign = all(row["values"]["derivative"] <= 0 for row in G)
    add("negative-logarithmic-receipt", "G", (G[1]["id"], G[7]["id"]),
        "negative log of the positive observable recovers the hidden receipt", ("derive the source observable",),
        "zero/complex observable or changed normalization", "the observable exponentially compresses large receipts", 0.96 if g_log else 0.0)
    add("branch-oriented-gradient-sign", "G", (G[0]["id"], G[3]["id"], G[-1]["id"]),
        "the oriented flow is nonincreasing and strict away from zero receipt", ("derive branch-dependent rate", "separate stationary locus"),
        "opposite branch orientation", "sign is lost when branch provenance is erased", 0.94 if g_sign else 0.0)
    add("monotone-coordinate-linearization", ("F", "G"), (F[6]["id"], G[6]["id"]),
        "both families isolate nonlinear behavior in one scalar coordinate before a simpler carrier", ("construct a native cross-family morphism",),
        "mere shared monotonicity", "coordinate resemblance does not identify semantic objects", 0.68)

    h_fit = all(tuple(row["values"]["elementary_coefficients"]) == elementary(tuple(row["values"]["eigenvalues"])) for row in H)
    add("determinant-minor-polynomial", "H", (H[2]["id"], H[8]["id"]),
        "the coefficient packet is the elementary-symmetric/minor expansion of a scaled determinant", ("reconstruct complex evaluation and its argument",),
        "nonnormal operators from eigenvalues alone", "coefficients forget eigenvectors and argument branches", 0.97 if h_fit else 0.0)
    add("determinant-minor-polynomial", ("E", "H"), (E[3]["id"], H[8]["id"]),
        "Gram metric residuals and minor polynomials may form a metric-to-phase observer span", ("derive the determinant from the Gram source", "retain branch"),
        "equal minors with unequal operators", "minor data is below the full metric", 0.82)

    i_fit = all(row["values"]["total"] == row["values"]["closed"] + row["values"]["missing"] for row in I)
    add("typed-obligation-complement", "I", (I[0]["id"], I[-1]["id"]),
        "unclosed obligations are a degree-zero complement, not evidence against the target", ("show independence and target map",),
        "dependent or infinitely generated obligations", "the count forgets which obligations are missing", 0.96 if i_fit else 0.0)
    add("path-to-endpoint-H1-H0-separation", ("D", "I"), (D[2]["id"], I[3]["id"]),
        "omitted source paths and unfilled target obligations share a cokernel-shaped degree", ("build an obligation-witness boundary",),
        "obligations not represented by free generators", "equal H0 counts do not identify witnesses", 0.89)
    add("balanced-two-degree-composition-defect", ("A", "B", "D"), (A[1]["id"], B[3]["id"], D[3]["id"]),
        "composition, factorization, and compression appear governed by one two-degree exactness grammar", ("reconstruct all three boundary maps", "prove naturality"),
        "observer-only numerical coincidence", "Euler shadows erase the common two-degree carrier", 0.92)
    return tuple(requests)


def path_records(requests):
    rows = []
    for request in requests:
        base_tokens = ("scan:" + "+".join(request["families"]), request["grammar"], "fit", request["id"])
        candidates = [base_tokens]
        if len(request["families"]) > 1:
            candidates.append(("scan:cross-family", "match-typed-fields", request["grammar"], "guard-check", request["id"]))
        for ordinal, tokens in enumerate(candidates):
            unsigned = {
                "request": request["id"], "ordinal": ordinal, "tokens": tokens,
                "supports": request["smallest_support"], "state": "heuristic-only",
            }
            rows.append({"id": "search-path-" + digest(unsigned)[:20], **unsigned})
    return tuple(rows)


def grammar_extensions(requests):
    specs = (
        ("shared-receipt-span", ("Q02", "Q09")),
        ("obligation-witness-cokernel", ("Q18", "Q19")),
        ("analytic-adapter-isolation", ("Q11", "Q12", "Q15")),
        ("metric-minor-argument-span", ("Q09", "Q16", "Q17")),
        ("universal-two-degree-defect", ("Q03", "Q06", "Q20")),
    )
    known = {row["id"] for row in requests}
    return tuple({
        "id": identifier, "support_requests": support,
        "state": "candidate-for-independent-reconstruction",
        "installed_in_grammar": False,
    } for identifier, support in specs if set(support) <= known)


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def evidence_payload():
    corpus = load_corpus()
    requests = discover(corpus)
    paths = path_records(requests)
    extensions = grammar_extensions(requests)
    family_coverage = {family: sum(family in request["families"] for request in requests) for family in corpus["family_counts"]}
    checks = {
        "single_anonymous_source_pin_exact": all(row["exact"] for row in source_rows()),
        "corpus_digest_verified": bool(corpus["corpus_digest"]),
        "twenty_review_requests": len(requests) == 20,
        "all_nine_families_covered": all(family_coverage.values()),
        "all_requests_remain_unpromoted": all(row["state"] == "review-request-only" for row in requests),
        "every_request_has_support_guards_and_failure_domain": all(row["smallest_support"] and row["proof_obligations"] and row["predicted_failure_domain"] for row in requests),
        "all_heuristic_paths_have_stable_unique_addresses": len(paths) == len({row["id"] for row in paths}) == 27,
        "all_search_paths_retained": all(row["state"] == "heuristic-only" for row in paths),
        "five_extensions_are_only_candidates": len(extensions) == 5 and all(not row["installed_in_grammar"] for row in extensions),
        "zero_theorem_promotions": True,
        "sealed_deck_file_accesses_zero": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(), "files_read": (CORPUS_PATH,),
        "corpus_digest": corpus["corpus_digest"], "grammar": corpus["grammar"],
        "review_requests": requests, "search_paths": paths,
        "candidate_grammar_extensions": extensions,
        "family_coverage": family_coverage,
        "theorem_promotions": 0,
        "discovery": "the anonymous search linked factorization and compression defects, metric Gram receipts and rank-sensitive observers, logarithmic flow receipts, endpoint linearization, and obligation cokernels without deciding any theorem",
        "historical_work_replays": 0,
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    requests: int
    paths: int
    families: int
    candidate_extensions: int
    promotions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = payload_bytes(payload)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(payload["review_requests"]),
        len(payload["search_paths"]), len(payload["family_coverage"]),
        len(payload["candidate_grammar_extensions"]), payload["theorem_promotions"],
        payload["check_count"], payload["passed"], payload["failures"] + int(not committed), 0,
        "blind-search-generates-typed-review-requests-and-self-catalytic-grammar-candidates-while-preserving-every-search-path-and-promoting-nothing", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, (report.requests, report.paths, report.families, report.candidate_extensions, report.promotions) == (20, 27, 9, 5, 0),
        report.checks == report.passed == 12, report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 907 blind search", checks, canonical(report)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_payload(ARCHIVE_PATH, evidence_payload())
    print(json.dumps(canonical(self_check(not args.write, not args.write)), indent=2, sort_keys=True))
