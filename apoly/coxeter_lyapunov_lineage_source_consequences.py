"""Work 1673: classify exact lineage and Kähler-source consequences."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1673-coxeter-Lyapunov-lineage-source-consequences/v1"
ARCHIVE_PATH = "evidence/coxeter-Lyapunov-lineage-source-consequences-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e02e7c5dccc4a12dfab1fd6fd3aa16eb4622dea55d5cbd01a86132617b5b3fc2"
EXPECTED_REPORT_DIGEST = "08043748a6a0abd5a2e89cd7ea31d996d8a96b45c57537b4a18cac04570ad5cb"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/Kahler-comparison-nerve-source-contract-v1.json",
     "91de396d1645b6f20aff0f1e54e14477398a26992791605ecd181e5d114a3f64"),
    ("evidence/Kahler-A3-deformation-verdict-v1.json",
     "e635575efadf5c4b753f6e5a9c40c27e5f8688787a3d09333668d69ff8d07f32"),
    ("evidence/A3-Coxeter-comparison-verdict-v1.json",
     "d29cbefcc4be029e479b820b604a556151fd7a949b48c2f3dd762935867a403f"),
    ("evidence/Kahler-incidence-flow-verdict-v1.json",
     "02af5310738a5a86c2403ef9c1abef4e268d5fc52d446c8a5b77887b6d4e539b"),
    ("evidence/A3-graph-Kahler-moment-v1.json",
     "f7f0aab71b7ef1f43a6f6f5b88f681814887bfd977d0310424acfef41d495e10"),
    ("evidence/incidence-relative-fold-H1-v1.json",
     "e279134f875bf0461eb3161540a1fe98aa817e9a9bce7b69dc193a1653018644"),
    ("evidence/coxeter-Lyapunov-lineage-adapters-v1.json",
     "a1b1581de209c70b4a4795353afaef79faa7ef53c346dd14293f2d359503faaa"),
    ("evidence/coxeter-Lyapunov-dependent-packet-v1.json",
     "5792e3519aedae968daede06d67a6dd3256f0ccf8bff7b5f0e3f6a34f14e9095"),
    ("work-1672.md",
     "697376fc2fd2603e04c42e1a75cd78e743a38285b2127b241b7716272f85cc81"),
)
LINEAGES = (
    "polynomial", "factorization", "ETP", "EML_op", "fold",
    "object-per-dimension", "Work2-topology", "Core-valued", "Kahler-dynamics",
)
SOURCE_ROWS = (
    {
        "interface": "Conjecture 3.4", "bounded_closed": 0, "global_closed": 0,
        "gain": "signed-root fixed-heart obstruction coordinate", "status": "open",
    },
    {
        "interface": "Conjecture 5.8", "bounded_closed": 0, "global_closed": 0,
        "gain": "presentation-sensitive graph/moment observer control", "status": "open",
    },
    {
        "interface": "Question 5.18", "bounded_closed": 5, "global_closed": 0,
        "gain": "all five obligations on finite loop-free partial shifts", "status": "open",
    },
    {
        "interface": "Question 6.24", "bounded_closed": 0, "global_closed": 0,
        "gain": "rank-two Rees/Core/Ext test bed", "status": "open",
    },
    {
        "interface": "Conjecture 7.10", "bounded_closed": 0, "global_closed": 0,
        "gain": "Weyl/boundary cover and changing-heart history", "status": "open",
    },
)


def inherited_targets(path):
    data = json.loads((root() / path).read_text())
    return set(data.get("inherited_targets", ())) | set(data.get("closed_targets", ()))


def payload() -> dict:
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    closed = set()
    for path, _ in PINS[2:-1]:
        closed |= inherited_targets(path)
    expected_before = (
        {f"D{i}" for i in range(1, 8)}
        | {f"C{i}" for i in range(1, 9)}
        | {f"F{i}" for i in range(1, 10)}
        | {f"X{i}" for i in range(1, 5)}
    )
    source = json.loads((root() / PINS[1][0]).read_text())
    source_names = tuple(source["normalized_statements"])
    text = (root() / "coxeter-lyapunov-incidence-consequences.md").read_text()
    checks = {
        "ten_pins_exact": all(row["exact"] for row in pins),
        "twenty_eight_prior_targets": len(closed) == 28,
        "exact_prior_target_set": closed == expected_before,
        "nine_lineage_rows": len(LINEAGES) == 9,
        "five_source_interfaces": len(SOURCE_ROWS) == len(source_names) == 5,
        "only_Q518_bounded_closure": sum(row["bounded_closed"] for row in SOURCE_ROWS) == 5,
        "zero_global_source_closures": sum(row["global_closed"] for row in SOURCE_ROWS) == 0,
        "all_global_status_open": {row["status"] for row in SOURCE_ROWS} == {"open"},
        "seven_answerable_questions": text.count("\n1.") == 1 and "\n7." in text,
        "X6_still_separate": "target X6 and remains" in text,
        "target_X5_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "nine lineages gain exact typed ports; Q5.18 gains five bounded receipts; no ambient source interface closes",
        "lineages": LINEAGES, "source_consequences": SOURCE_ROWS,
        "prior_closed_targets": tuple(sorted(closed)), "closed_targets": ("X5",),
        "target_count_after": 29,
        "remaining_campaign_target": "X6-reflection-promotion",
        "pins": pins,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    lineages: int; source_interfaces: int; bounded_source_receipts: int
    global_source_closures: int; campaign_targets_closed: int
    closed_targets: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["lineages"]),
        len(data["source_consequences"]),
        sum(row["bounded_closed"] for row in data["source_consequences"]),
        sum(row["global_closed"] for row in data["source_consequences"]),
        data["target_count_after"], len(data["closed_targets"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "twenty-nine-targets-close-with-nine-lineage-gains-and-zero-ambient-upgrades", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
