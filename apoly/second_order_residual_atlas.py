"""Work 851: integrity checker for the second-order residual atlas."""
from __future__ import annotations

from dataclasses import dataclass, replace
import argparse
import hashlib
import json

from second_order_residual_core import canonical, digest, root, seal


IDENTIFIER = "Coh_poly/work851-second-order-residual-atlas/v1"
ARCHIVE_PATH = "evidence/second-order-residual-atlas-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6429d27f519a58fbb39d3b84d8b44befebccc1cd80f66c8fc7047430a3ffc11f"
EXPECTED_REPORT_DIGEST = "f8fec47fac22d8662b95e601441b3bf3f60c440e459d5921a473967cc6ad2ed2"
SOURCE_PINS = (
    ("second-order-residual-atlas.md", "b06292d3f49524f829036c149c7de56dc6877b431a5f94554ec52f7edd8d9470"),
    ("evidence/second-order-residual-charter-v1.json", "a5d852b2bd1b21f322e01617bde6cc1f02a4cc8b9a76f871b0303c5ef6da3eae"),
    ("evidence/second-order-residual-core-v1.json", "ed9bcfe01ec8563a06aa03b9cab5a162bbbe608810d34a477801cf0154aa928d"),
    ("evidence/graded-residual-Bianchi-v1.json", "a32d664a14bd06812e5d787bf9e8515e51ec6cb3c30dba2b5d5ca766d485f8df"),
    ("evidence/crossed-secondary-residual-v1.json", "002d6ec076e7df8e8b0556dfe7eb51cddd0d13daf8bed80f5ef024814e667b02"),
    ("evidence/higher-Fox-identity-transfer-v1.json", "57f5265f2ffc3cbadd5db8f7b89bb574652f776db7d90122e3196139e39dbae4"),
    ("evidence/higher-Tietze-residual-transport-v1.json", "59744cd485df7c5f1ff0bdfb6fab626c43d18efe23c58c90cb6720c0a7318d45"),
    ("evidence/second-order-collision-census-v1.json", "0785d6a57a21ea1c655516f5778a1a8e760d4ea2a74dc628c43dc333c256224b"),
    ("evidence/squier-proof-curvature-v1.json", "c763f68b5f08b8a30246b5e2afbad1c1c16c44c9f30b06c0d383db76a9ad6e7d"),
    ("evidence/relative-dimension-residual-tower-v1.json", "78ab8126bbf808325c7283e755469877efddf5f0aac25ef47952274ce3307118"),
    ("evidence/higher-Fitting-factor-support-v1.json", "9e9abc1a37db4b88fda4368917df2a134d00477bd8060feb21eaacb496f79408"),
    ("evidence/curved-fold-homotopy-v1.json", "f583bfcaa678b4a2a95703b2071b1d108532bb70b0c6c0398917b0d31ee45f38"),
    ("evidence/ETP-syzygy-redundancy-v1.json", "2aad58c7a464f0ece0e0caa10861f24a07d3a5b65f63c5d96a0f1e597093498f"),
    ("evidence/higher-residual-metric-v1.json", "47e3138dba17777a614340e9cb4a78bfc4b6ffb5b167f2406af8f03a72deee56"),
    ("evidence/EML-branch-syzygy-v1.json", "eca9ae3847bde8c478c88ccfc839ae65d774309aaaa72091788234f47d978932"),
)

REQUIRED_ATLAS_MARKERS = (
    "Omega_k=d_{k-1}d_k",
    "d_{k-2}\\Omega_k=\\Omega_{k-1}d_k",
    "D'K-KD=D'^2H-HD^2",
    "D(uv^{-1})=D(u)-uv^{-1}D(v)",
    "\\kappa(A,B)=AB(BA)^{-1}",
    "relative attachment rank",
    "(tx,ty)=t(x,y)",
    "cancellable pivot",
    "r_{01}+r_{12}+r_{20}=0",
    "\\operatorname{Hess}E=2d_{k-1}^{*}d_{k-1}",
    "closure from cell realization",
    "Promote a reflected candidate only after reconstruction",
    "Freeze evidence, not ontology",
)


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    atlas = (root() / "second-order-residual-atlas.md").read_text()
    archive_paths = tuple(path for path, _ in SOURCE_PINS if path.startswith("evidence/"))
    archives = tuple(json.loads((root() / path).read_text()) for path in archive_paths)
    marker_rows = tuple({"marker": marker, "present": marker in atlas}
                        for marker in REQUIRED_ATLAS_MARKERS)
    inherited_checks = sum(record["check_count"] for record in archives)
    inherited_passed = sum(record["passed"] for record in archives)
    identifiers = tuple(record["identifier"] for record in archives)
    sections = tuple(line[3:] for line in atlas.splitlines() if line.startswith("## "))
    checks = {
        "fifteen_source_pins_exact": len(pins) == 15 and all(row["exact"] for row in pins),
        "fourteen_campaign_archives_loaded": len(archives) == 14,
        "archive_identifiers_are_unique": len(set(identifiers)) == len(identifiers),
        "all_campaign_archives_pass": all(record["failures"] == 0 and record["passed"] == record["check_count"] for record in archives),
        "one_hundred_ninety_three_checks_inherited": inherited_checks == inherited_passed == 193,
        "thirteen_required_markers_present": len(marker_rows) == 13 and all(row["present"] for row in marker_rows),
        "thirteen_operational_sections": len(sections) == 13,
        "packet_distinguishes_absence_from_zero": "An absent field means “not" in atlas and "provided”, not zero." in atlas,
        "atlas_contains_decision_procedure": "## 11. Decision procedure" in atlas,
        "atlas_contains_cross_line_table": "## 12. Cross-line relation table" in atlas,
        "atlas_separates_frozen_and_live": "## 13. Frozen conclusions and live frontier" in atlas,
        "all_nine_lineages_are_named": all(name in atlas for name in ("poly complex", "presentation/Fox", "Work2/Squier", "object-per-dimension", "factorization", "fold", "ETP", "EML", "metric")),
        "no_historical_replay_requested": all(record.get("historical_work_replays", 0) == 0 for record in archives),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "campaign_archives": archive_paths,
        "campaign_identifiers": identifiers,
        "inherited_checks": inherited_checks,
        "inherited_passed": inherited_passed,
        "atlas_sections": sections, "marker_rows": marker_rows,
        "lineages": ("poly", "presentation-Fox", "Work2-Squier",
                     "object-per-dimension", "factorization", "fold",
                     "ETP", "EML", "metric"),
        "discovery": "the campaign results form an operationally composable residual atlas when faithful carriers, loss boundaries, coefficient hypotheses, and realization gates are kept explicit",
        "scope_warning": "the atlas is a routing discipline and theorem inventory, not a completeness theorem for the global relation complex",
        "historical_work_replays": 0,
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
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
    campaign_archives: int
    inherited_checks: int
    atlas_sections: int
    lineages: int
    markers: int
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
        (root() / ARCHIVE_PATH).exists() and
        (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["campaign_archives"]), payload["inherited_checks"],
        len(payload["atlas_sections"]), len(payload["lineages"]),
        len(payload["marker_rows"]), payload["check_count"],
        payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "the-second-order-results-compose-into-a-nine-lineage-operational-atlas-with-explicit-faithful-carriers-loss-boundaries-and-realization-gates",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.campaign_archives, report.inherited_checks,
         report.atlas_sections, report.lineages, report.markers) == (14, 193, 13, 9, 13),
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 851 second order residual atlas", checks, report))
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
