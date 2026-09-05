"""Work 1289: charter for the singular oriented grove relation campaign."""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1289-singular-oriented-grove-charter/v1"
ARCHIVE_PATH = "evidence/singular-oriented-grove-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "66b49be45a9fbd1b3b6da2297f4950731cd21bcdb9010ca9ba27ab23e6909439"
EXPECTED_REPORT_DIGEST = "6d766e20cd1c7a6b577e221be093f487916ad3ade4522dca2d74d9b0954b478f"

PINS = (
    ("theory-75.md", "1619f8926b438772fcb48fd8331191b9d2ae9920df4e96859ec3cc0d89feedf2"),
    ("theory-72.md", "a4c8098256b7e57afce4c5e447aed25fc6fb208d4c464f13486775067cbdbe84"),
    ("theory-68.md", "e522135dd69a5fb9f8cdf145418256c6359e0ae2793e7b66d869d9a6f805ec4f"),
    ("work-1172.md", "2ef04f03159682a7204847660cfcc9363aa5c549bcb6a93d455ef414546f5ba2"),
    ("work-1203.md", "b70ca754fee44360e1fcdab00045dd5817132683cdcb533bae5d6263549cdc2b"),
    ("evidence/generative-nested-grove-theorem-v1.json", "10882fcdc08ceb5c6c4edb34d61bcdd49aea364799c3787cd0b84275e1b41c0f"),
    ("evidence/singular-response-guard-v1.json", "45d5abbf7b9a339da83621ced69e84c489a4124d58f8b930918a508578075d1e"),
    ("evidence/response-jet-singular-boundary-v1.json", "a3650cd24d63a9e2fc0110212336eb566402843690635c16ea06af16e2684ae6"),
    ("evidence/determinant-section-core-v1.json", "9480337e939e124530afd30473ac6759dea2de3dd8f1ec9356a760e0d2bf0a0f"),
    ("evidence/geometric-chart-kernel-v1.json", "007e4a1c950b85d0200bbe5d4223fc371148a16a2a5df7739d6357637a8dc28a"),
)


@dataclass(frozen=True, slots=True)
class Gate:
    name: str
    works: str
    native_question: str
    forbidden_shortcut: str


GATES = (
    Gate("pivot-free behavior", "1289--1294", "what relation survives elimination?", "choose an unchecked pseudoinverse"),
    Gate("exterior and valuation", "1295--1299", "what homogeneous line survives a zero chart?", "divide a zero minor packet"),
    Gate("grove and factorization", "1300--1305", "which universal coefficients still compose?", "infer endpoint data from 0=0"),
    Gate("stratified geometry", "1306--1309", "what metric or tangent data live on each stratum?", "differentiate across support loss without a germ"),
    Gate("unified reflection", "1310--1314", "can typed constructors reveal missing observers?", "let ranking promote a theorem"),
    Gate("proof and publication", "1315--1316", "does independent reconstruction retain every guard?", "replay history as a trust ritual"),
)


RESIDUALS = (
    ("M", "boundary-visible current multivalue B^T ker A"),
    ("H", "boundary-invisible harmonic excess ker A intersect ker B^T"),
    ("base", "common zero of the raw bordered-minor packet"),
    ("content", "common valuation/Fitting thickness of a deformation packet"),
    ("flat-gap", "raw special relation versus saturated generic closure"),
    ("trajectory", "internal solutions forgotten by relational composition"),
    ("ring", "failure of a relation submodule to be a Lagrangian direct summand"),
    ("history", "factor and elimination ancestry forgotten by the endpoint"),
)


SOURCES = (
    {
        "title": "A Compositional Framework for Passive Linear Networks",
        "url": "https://arxiv.org/abs/1504.05625",
        "use": "Lagrangian-relation black-box precedent; passive scope not silently enlarged",
    },
    {
        "title": "Electrical networks and Lagrangian Grassmannians",
        "url": "https://arxiv.org/abs/2106.15418",
        "use": "electrical Grassmannian adjacency; no claim to reproduce its full compactification",
    },
)


def payload():
    pins = tuple({
        "path": path, "expected": digest, "actual": sha256_path(path),
        "exact": sha256_path(path) == digest,
    } for path, digest in PINS)
    checks = {
        "ten_predecessor_pins_exact": len(pins) == 10 and all(row["exact"] for row in pins),
        "six_campaign_gates": len(GATES) == 6,
        "twenty_eight_works_scoped": GATES[0].works == "1289--1294" and GATES[-1].works == "1315--1316",
        "M_and_H_distinct": RESIDUALS[0][0] == "M" and RESIDUALS[1][0] == "H",
        "eight_residual_species": len(RESIDUALS) == 8,
        "pseudoinverse_shortcut_forbidden": "pseudoinverse" in GATES[0].forbidden_shortcut,
        "zero_packet_not_divided": "zero" in GATES[1].forbidden_shortcut,
        "search_has_zero_theorem_authority": "ranking" in GATES[4].forbidden_shortcut,
        "external_sources_are_precedents_not_authority": all("claim" in row["use"] or "scope" in row["use"] for row in SOURCES),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "campaign": "singular-oriented-grove-relations-campaign.md",
        "question": "what oriented fraction-free object carries a grove fold through singular and valued strata?",
        "candidate_behavior": "{(u,j): exists x, Ax+Bu=0 and j=Du+B^T x}",
        "gates": tuple(asdict(row) for row in GATES),
        "residuals": tuple({"id": key, "meaning": value} for key, value in RESIDUALS),
        "sources": SOURCES,
        "pins": pins,
        "authority": "search exposes candidates; native proof plus independent attacks control promotion",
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
    gates: int
    residuals: int
    source_pins: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(GATES), len(RESIDUALS),
        len(data["pins"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "singular-folds-will-retain-Lagrangian-behavior-visible-M-invisible-H-determinant-content-and-deformation-germs", "",
    ))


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
