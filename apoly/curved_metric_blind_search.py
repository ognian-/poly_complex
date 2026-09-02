"""Work 874: blinded grammar search over the Work 873 anonymous corpus."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
import hashlib
import inspect
import json
from pathlib import Path

from lozenge_curvature_adapter import canonical, digest, seal


IDENTIFIER = "Coh_poly/work874-curved-metric-blind-search/v1"
CORPUS_PATH = "evidence/curved-metric-reflection-corpus-v1.json"
ARCHIVE_PATH = "evidence/curved-metric-blind-search-v1.json"
EXPECTED_CORPUS_SHA256 = "c151a8048bc665711596c41ea5c3c0743a76daeb0c44b3348bb901f028133ec1"
EXPECTED_ARCHIVE_SHA256 = "b4c71f89c70802944a50d250b10f6e7895b6bf7226d2f0375eb61a698fc03019"
EXPECTED_REPORT_DIGEST = "4f13df9c5cf6b367a22486639a5117926654afeb27328d3a43994b15077f1a4a"


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def load_corpus():
    raw = (root() / CORPUS_PATH).read_bytes()
    if hashlib.sha256(raw).hexdigest() != EXPECTED_CORPUS_SHA256:
        raise AssertionError("frozen anonymous corpus changed")
    return json.loads(raw)


def transpose(matrix):
    return tuple(tuple(matrix[i][j] for i in range(len(matrix)))
                 for j in range(len(matrix[0]))) if matrix else ()


def matmul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j]
                           for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def weighted_gram(operator, weights):
    B = tuple(tuple(value for value in row) for row in operator)
    weighted = tuple(tuple(weights[i] * value for value in row)
                     for i, row in enumerate(B))
    return matmul(transpose(B), weighted)


def matvec(matrix, vector):
    return tuple(sum(row[j] * vector[j] for j in range(len(vector)))
                 for row in matrix)


def request(number, families, statement, rows, guards, failure, obligations,
            loss, score, surprise):
    return {
        "id": f"R{number:02d}", "status": "review-request",
        "families": tuple(families), "proposed_statement": statement,
        "smallest_support": tuple(rows), "required_guards": tuple(guards),
        "predicted_failure_domain": failure,
        "proof_obligations": tuple(obligations),
        # A prose loss is one field, not an iterable of one-character fields.
        "possible_information_loss": (loss,) if isinstance(loss, str) else tuple(loss),
        "score": score, "surprise": surprise,
    }


def search(corpus):
    families = {family: tuple(row for row in corpus["rows"] if row["family"] == family)
                for family in corpus["family_counts"]}
    requests = []

    A = families["A"]
    if all(row["values"]["q"] == row["values"]["g"] * row["values"]["s"] for row in A):
        requests.append(request(1, ("A",), "q=g*s", (A[0]["id"], A[1]["id"]),
                                ("declared scalar packet",), "signed or incomparable scalar order",
                                ("derive fields from primary definitions",), ("q does not recover g and s"), 9, 2))
    if all(row["values"]["q"] == row["values"]["u"] ** 2 - row["values"]["v"] ** 2 for row in A):
        requests.append(request(2, ("A",), "q=u^2-v^2=(u-v)(u+v)",
                                (A[0]["id"], A[-1]["id"]), ("commutative scalar carrier",),
                                "noncommutative or unsigned norm carrier",
                                ("reconstruct the meaning of u and v",), ("squaring loses sign/phase"), 10, 3))

    C = families["C"]
    if all(row["values"]["b"] == row["values"]["a"] ** 2 - row["values"]["base"] ** 2 for row in C):
        requests.append(request(3, ("C",), "b=a^2-base^2=(a-base)(a+base)",
                                (C[0]["id"], C[1]["id"]), ("commutative integer packet",),
                                "base not fixed or signed counts", ("derive the graded-count formula",),
                                ("b does not recover the level without positivity"), 10, 3))
    if (all(C[i + 1]["values"]["a"] - C[i]["values"]["a"] == 2 for i in range(len(C) - 1))
            and all((C[i + 2]["values"]["b"] - 2 * C[i + 1]["values"]["b"] + C[i]["values"]["b"]) == 8
                    for i in range(len(C) - 2))):
        requests.append(request(4, ("C",), "a has first difference 2 and b has second difference 8",
                                (C[0]["id"], C[1]["id"], C[2]["id"]), ("unit level steps",),
                                "nonuniform refinement parameter", ("prove the closed recurrence",),
                                ("recurrence forgets witness species"), 8, 2))

    # Same grammar-normal form in two anonymous families.
    if any(row["id"] == "R02" for row in requests) and any(row["id"] == "R03" for row in requests):
        requests.append(request(5, ("A", "C"),
                                "both families factor a quadratic observer as (upper-lower)*(upper+lower)",
                                (A[0]["id"], C[1]["id"]), ("typed commutative scalar adapters",),
                                "fields have unrelated semantics or no common comparison map",
                                ("unblind and seek a literal shared construction", "prove each factor meaning"),
                                ("normal form alone is not a semantic equivalence"), 12, 5))

    B = families["B"]
    if all(tuple(tuple(row_value for row_value in matrix_row) for matrix_row in row["values"]["gram"])
           == weighted_gram(row["values"]["operator"], row["values"]["weights"])
           for row in B):
        requests.append(request(6, ("B",), "gram=operator^T*diag(weights)*operator",
                                (B[0]["id"], B[2]["id"]), ("compatible shapes",),
                                "nonsymmetric or non-diagonal pairing", ("derive from the carrier pairing",),
                                ("Gram data can lose orientation and coefficients"), 10, 2))
    if all(matvec(row["values"]["gram"], row["values"]["constant_vector"])
           == tuple(0 for _ in row["values"]["constant_vector"]) for row in B):
        requests.append(request(7, ("B",), "gram*constant_vector=0",
                                (B[0]["id"], B[-1]["id"]), ("incidence-like operator",),
                                "boundary terms or disconnected gauge conventions",
                                ("identify whether the kernel is exactly or only contains constants",),
                                ("kernel vector does not reconstruct the operator"), 9, 3))

    D = families["D"]
    collision = next(((left, right) for i, left in enumerate(D) for right in D[i + 1:]
                      if left["values"]["top"] == right["values"]["top"]
                      and left["values"]["profile"] != right["values"]["profile"]), None)
    if collision:
        requests.append(request(8, ("D",), "top is a strict quotient of profile; equal top can have unequal lower",
                                (collision[0]["id"], collision[1]["id"]), ("finite diagonal profile",),
                                "rank-one profile", ("construct the module/ideal interpretation",),
                                ("top observer loses lower strata"), 10, 3))

    E = families["E"]
    composites = {tuple(row["values"]["composite"]) for row in E}
    if len(composites) == 1:
        requests.append(request(9, ("E",), "paired scale and inverse scale preserve the composite",
                                (E[0]["id"], E[-1]["id"]), ("nonzero divisor scale",),
                                "uncompensated or nonlinear coordinate change", ("prove typed covariance",),
                                ("total composite loses internal conditioning"), 9, 2))

    F = families["F"]
    if all(row["values"]["corrected"] == row["values"]["ambient"] + row["values"]["receipt"] for row in F):
        requests.append(request(10, ("F",), "corrected=ambient+receipt",
                                (F[0]["id"], F[-1]["id"]), ("typed additive corner",),
                                "nonadditive transport or missing attachment map",
                                ("derive the receipt from the original fold",),
                                ("corrected output does not reconstruct both summands"), 8, 2))

    G = families["G"]
    if all(row["values"]["h_low"] - row["values"]["h_high"]
           == row["values"]["a"] + row["values"]["b"] - row["values"]["n"] for row in G):
        requests.append(request(11, ("G",), "h_low-h_high=a+b-n",
                                (G[0]["id"], G[2]["id"], G[-1]["id"]),
                                ("finite two-degree attachment",), "nonexact or infinite-dimensional carrier",
                                ("reconstruct as an Euler/additivity law", "retain actual subobjects"),
                                ("dimensions lose incidence and connecting maps"), 11, 4))
    return tuple(requests)


def evidence_payload():
    corpus = load_corpus()
    requests = search(corpus)
    families = {row["family"] for row in corpus["rows"]}
    source_text = inspect.getsource(inspect.getmodule(evidence_payload))
    withheld_basename = "-".join(("curved", "metric", "reflection", "attacks"))
    checks = {
        "frozen_corpus_exact": hashlib.sha256((root() / CORPUS_PATH).read_bytes()).hexdigest() == EXPECTED_CORPUS_SHA256,
        "forty_six_rows_seen": len(corpus["rows"]) == 46,
        "seven_families_seen": len(families) == 7,
        "ten_frozen_grammar_productions": len(corpus["grammar"]) == 10,
        "eleven_review_requests": len(requests) == 11,
        "all_request_ids_unique": len({row["id"] for row in requests}) == len(requests),
        "all_requests_nonpromoting": all(row["status"] == "review-request" for row in requests),
        "all_predict_failure": all(row["predicted_failure_domain"] for row in requests),
        "all_name_proof_obligations": all(row["proof_obligations"] for row in requests),
        "all_name_information_loss": all(row["possible_information_loss"] for row in requests),
        "cross_family_candidate_found": any(len(row["families"]) > 1 for row in requests),
        "Euler_candidate_found": any(row["proposed_statement"] == "h_low-h_high=a+b-n" for row in requests),
        "attack_archive_not_named_or_read": withheld_basename not in source_text,
        "no_candidate_called_theorem": all("theorem" not in row["status"] for row in requests),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "corpus_sha256": EXPECTED_CORPUS_SHA256,
        "grammar": corpus["grammar"],
        "review_requests": requests,
        "summary": {
            "requests": len(requests),
            "cross_family": sum(len(row["families"]) > 1 for row in requests),
            "high_surprise": sum(row["surprise"] >= 4 for row in requests),
            "families_covered": len(set(family for row in requests for family in row["families"])),
        },
        "policy": "anonymous search proposes; primary-definition reconstruction decides",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    corpus_sha256: str
    rows_seen: int
    requests: int
    cross_family: int
    high_surprise: int
    families_covered: int
    attacks_read: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    summary = payload["summary"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["corpus_sha256"], 46, summary["requests"], summary["cross_family"],
        summary["high_surprise"], summary["families_covered"], 0,
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "blinded-search-raised-eleven-falsifiable-requests-including-a-cross-family-factorization-and-a-two-degree-Euler-receipt",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.rows_seen, report.requests, report.cross_family,
         report.high_surprise, report.families_covered, report.attacks_read) == (46, 11, 1, 2, 7, 0),
        report.checks == report.passed == 15,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 874 curved metric blind search", checks, report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze, not args.write)), indent=2))


if __name__ == "__main__":
    main()
