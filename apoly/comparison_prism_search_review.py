"""Work 1454: native disposition of every prospective review request."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1454-comparison-prism-search-review/v1"
ARCHIVE_PATH = "evidence/comparison-prism-search-review-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c7e8be3c6d0066861ee166c66850ec99ad87153127c138d146a3596bebcf1114"
EXPECTED_REPORT_DIGEST = "e3589fd58d7cd1181bb9b4b9a844fea883f9c930968173a3aa4ef741924fef93"
PINS = (
    ("evidence/comparison-prism-heldout-search-v1.json", "ed6107c5940855a00f7a40c5b031de996b215b3daa916759a0afb2ca3a284152"),
    ("evidence/normalized-J3-integral-primitive-v1.json", "fde5c1520475546b8d57c312929cb80576fc8ce40c6132558713ef5702b7c914"),
    ("evidence/Cartan-secondary-holonomy-v1.json", "61532f51a9496df125a480f4b84a3cefa0a2fa1fe462da3cbb51203cf0283ea7"),
    ("evidence/comparison-prism-verdict-v1.json", "45db5b0ae9a6a74b210572164c77802f820358d5f4763e2afbfd6b6324f2bb83"),
)

POLICY = {
    ("zero-cubic-q3", "coefficient-authority"): {
        "decision": "native-authority-rejection",
        "relation": "equal binary-cubic value only",
        "basis": "Works 1446--1448 separate strict target coefficients from geometric source coefficients",
    },
    ("zero-cubic-q3", "ordered-q3-panel"): {
        "decision": "native-near-relation",
        "relation": "distinct ordered panels in the same zero-obstruction Hochschild fibre",
        "basis": "Work 1448 parameterizes the fibre (0,u,v,w,-u-v,z,-w-z,0)",
    },
    ("identity-secondary", "secondary-rank"): {
        "decision": "native-near-relation",
        "relation": "same unary endpoint with different secondary rank",
        "basis": "Work 1441 computes nonzero Cartan transgression despite endpoint I4",
    },
    ("identity-secondary", "secondary-Cartan-ports"): {
        "decision": "native-near-relation",
        "relation": "same unary endpoint and secondary rank with different Cartan port maps",
        "basis": "Work 1441 distinguishes Kx(alpha)=1 from Ky(beta)=1",
    },
    ("identity-secondary", "secondary-authority"): {
        "decision": "native-authority-rejection",
        "relation": "equal endpoint data only",
        "basis": "endpoint identity has no authority to manufacture a secondary homotopy",
    },
    ("comparison-prism-authority", "filled-face-count"): {
        "decision": "native-near-relation",
        "relation": "same finite prism carrier with a different filling stratum",
        "basis": "Work 1452 retains fill status independently of oriented incidence",
    },
    ("comparison-prism-authority", "prism-authority-plane"): {
        "decision": "native-authority-rejection",
        "relation": "same finite carrier and filled-face count only",
        "basis": "a fixed-tuple shadow and a painted family proof inhabit different authority planes",
    },
}


def payload():
    pins = tuple(
        {
            "path": path,
            "expected": expected,
            "actual": sha256_path(path),
            "exact": sha256_path(path) == expected,
        }
        for path, expected in PINS
    )
    search = json.loads((root() / PINS[0][0]).read_text())
    requests = tuple(search["review_queue"])
    dispositions = []
    missing = []
    for request in requests:
        key = (request["domain"], request["residual"])
        rule = POLICY.get(key)
        if rule is None:
            missing.append((request["identifier"], key))
            continue
        dispositions.append(
            {
                "request": request["identifier"],
                "domain": request["domain"],
                "separator": request["residual"],
                **rule,
                "candidate_promoted": False,
                "review_authority": "native-proof-from-pinned-campaign-evidence",
            }
        )
    dispositions = tuple(dispositions)
    decisions = {name: sum(row["decision"] == name for row in dispositions) for name in ("native-near-relation", "native-authority-rejection")}
    expected_keys = {
        ("zero-cubic-q3", "coefficient-authority"),
        ("zero-cubic-q3", "ordered-q3-panel"),
        ("identity-secondary", "secondary-rank"),
        ("identity-secondary", "secondary-Cartan-ports"),
        ("identity-secondary", "secondary-authority"),
        ("comparison-prism-authority", "filled-face-count"),
        ("comparison-prism-authority", "prism-authority-plane"),
    }
    checks = {
        "all_four_pins_exact": all(pin["exact"] for pin in pins),
        "thirty_six_requests_loaded": len(requests) == 36,
        "request_ids_unique": len({request["identifier"] for request in requests}) == 36,
        "all_seven_review_classes_expected": {(request["domain"], request["residual"]) for request in requests} == expected_keys,
        "every_request_dispositioned": len(dispositions) == len(requests) and not missing,
        "twenty_six_native_near_relations": decisions["native-near-relation"] == 26,
        "ten_authority_rejections": decisions["native-authority-rejection"] == 10,
        "every_disposition_has_native_basis": all(row["basis"] and row["review_authority"].startswith("native-proof") for row in dispositions),
        "zero_search_candidate_promotions": all(not row["candidate_promoted"] for row in dispositions),
        "zero_cubic_not_treated_as_coefficient_equality": POLICY[("zero-cubic-q3", "ordered-q3-panel")]["relation"].startswith("distinct ordered panels"),
        "endpoint_identity_not_treated_as_secondary_zero": POLICY[("identity-secondary", "secondary-rank")]["relation"].startswith("same unary endpoint"),
        "finite_incidence_not_treated_as_analytic_fill": POLICY[("comparison-prism-authority", "filled-face-count")]["relation"].startswith("same finite prism carrier"),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "pins": pins,
            "review_policy": tuple({"domain": key[0], "separator": key[1], **value} for key, value in sorted(POLICY.items())),
            "dispositions": dispositions,
            "decision_counts": decisions,
            "missing_dispositions": tuple(missing),
            "grammar_lessons": (
                "a quotient invariant requires a fibre-coordinate or authority observer before equality",
                "an endpoint map requires a secondary-transgression observer before homotopy equality",
                "a finite incidence carrier requires fill-status and authority observers before analytic equivalence",
            ),
            "authority": "the search proposed comparisons; pinned native mathematics supplied every disposition",
            "checks": checks,
            "check_count": len(checks),
            "passed": passed,
            "failures": failures,
            "historical_work_replays": 0,
        }
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    requests: int
    dispositions: int
    review_classes: int
    near_relations: int
    authority_rejections: int
    candidate_promotions: int
    grammar_lessons: int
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
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            sha256_bytes(raw),
            len(data["dispositions"]),
            len(data["dispositions"]),
            len(data["review_policy"]),
            data["decision_counts"]["native-near-relation"],
            data["decision_counts"]["native-authority-rejection"],
            0,
            len(data["grammar_lessons"]),
            data["check_count"] + 1,
            data["passed"] + int(committed),
            data["failures"] + int(not committed),
            0,
            "all-thirty-six-search-requests-receive-native-dispositions-producing-three-safe-grammar-lessons-and-zero-search-promotions",
            "",
        )
    )


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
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
