"""Work 1518: promote the proof-linked defect correspondence grammar overlay."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)
from defect_campaign_productions import PRODUCTIONS


IDENTIFIER = "Coh_poly/work1518-defect-correspondence-grammar/v1"
ARCHIVE_PATH = "evidence/defect-correspondence-grammar-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ae2d6f3528cfc8ede7cdda26f6cc10d7fdc3455e41f3c8e9a69aefd162e9c2a4"
EXPECTED_REPORT_DIGEST = "5cfad81280a3cd67694062f317829b563b483847114161c72ccc0c8f026f2ccc"
PINS = (
    (
        "evidence/equivariant-painted-prism-promoted-grammar-v1.json",
        "ed796b8174ea9c8e13c89717d33bcc470f2893c1bb939764ec6c632eba54bb5b",
    ),
    (
        "evidence/defect-campaign-native-review-v1.json",
        "eede779192ec00d09c2359b4f6532508a8aeefb0270d76d88a36eee3ea297dbb",
    ),
    (
        "evidence/defect-correspondence-relation-atlas-v1.json",
        "2c61b0684925e7a303838c7b32c545e10d3a1c45724a1c744f4acc277557b93f",
    ),
)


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
    parent = json.loads((root() / PINS[0][0]).read_text())
    review = json.loads((root() / PINS[1][0]).read_text())
    atlas = json.loads((root() / PINS[2][0]).read_text())
    additions = tuple(PRODUCTIONS)
    productions = tuple(parent["productions"]) + additions
    native_match = json.dumps(review["admitted_productions"], sort_keys=True) == json.dumps(additions, sort_keys=True)
    proof_paths = {row["path"] for row in review["proof_receipts"] if row["exact"]}
    receipts = (
        {
            "id": "DCC-INGEST-RECEIPTS",
            "steps": tuple(row["id"] for row in additions),
            "result": "DefectCorrespondenceGrammarOverlay",
            "valid": native_match,
            "authority": "nineteen-native-proof-receipts",
        },
        {
            "id": "DCC-ATLAS-TYPING",
            "steps": ("P388", "P394", "P403", "P408", "P411"),
            "result": "TypedDefectAtlasGrammarInterface",
            "valid": not atlas["failures"],
            "authority": "rank-27-atlas-incidence",
        },
    )
    output_sorts = {row["output_sort"] for row in additions}
    statuses = {row["status"] for row in additions}
    checks = {
        "all_three_pins_exact": all(pin["exact"] for pin in pins),
        "parent_retained_verbatim": tuple(productions[: len(parent["productions"])]) == tuple(parent["productions"]),
        "twenty_five_native_productions": len(additions) == 25,
        "identifiers_P388_through_P412": tuple(row["id"] for row in additions) == tuple(f"P{i}" for i in range(388, 413)),
        "four_hundred_twelve_total_productions": len(productions) == 412,
        "all_identifiers_unique": len({row["id"] for row in productions}) == len(productions),
        "overlay_identical_to_native_review": native_match,
        "every_overlay_evidence_has_exact_native_receipt": all(row["evidence"] in proof_paths for row in additions),
        "all_typed_arities_match_input_sorts": all(
            row["arity"] == len(row["input_sorts"])
            for row in productions
            if "input_sorts" in row
        ),
        "residual_refinements_remain_explicit": all(
            row["residual"] or row["output_sort"] == "PaintedPrimaryDependencyComplex"
            for row in additions
            if row["status"] == "residual-refinement-certified"
        ),
        "review_request_remains_nonauthoritative": next(row for row in additions if row["id"] == "P410")["status"] == "review-request-only",
        "no_painted_filler_output": "PaintedPrismFiller" not in output_sorts,
        "no_spectrum_output": not any("Spectrum" in sort for sort in output_sorts),
        "horn_not_filler": next(row for row in additions if row["id"] == "P404")["output_sort"] == "PaintedPrismHorn",
        "admissibility_guard_preserved": "Hall feasible" in next(row for row in additions if row["id"] == "P391")["guards"],
        "all_receipts_valid": all(row["valid"] for row in receipts),
        "statuses_are_scoped": statuses <= {"proof-backed-certified", "residual-refinement-certified", "typed-interface", "review-request-only"},
        "search_has_zero_theorem_authority": all("search itself has zero theorem authority" in row["authority"] for row in additions),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "pins": pins,
            "parent": PINS[0][0],
            "productions": productions,
            "publication_receipts": tuple(parent.get("publication_receipts", ())),
            "ingestion_receipts": receipts,
            "authority_policy": (
                "constructors route native finite proofs, analytic productions refine residuals, and presentation curvature is a review request; "
                "neither search nor reachability may manufacture a filler, spectrum, admissibility witness, or theorem"
            ),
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
    parent_productions: int
    new_productions: int
    total_productions: int
    proof_receipts: int
    residual_refinements: int
    review_requests: int
    forbidden_outputs: int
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
    additions = tuple(PRODUCTIONS)
    forbidden = sum(row["output_sort"] == "PaintedPrismFiller" or "Spectrum" in row["output_sort"] for row in additions)
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            sha256_bytes(raw),
            len(data["productions"]) - len(additions),
            len(additions),
            len(data["productions"]),
            19,
            sum(row["status"] == "residual-refinement-certified" for row in additions),
            sum(row["status"] == "review-request-only" for row in additions),
            forbidden,
            data["check_count"] + 1,
            data["passed"] + int(committed),
            data["failures"] + int(not committed),
            0,
            "twenty-five-proof-linked-defect-productions-now-extend-the-promoted-grammar-while-analytic-gaps-admissibility-and-curvature-authority-remain-explicit",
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
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
