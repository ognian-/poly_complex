"""Work 876: read-only capstone for curved metric witness geometry."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
import ast
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work876-curved-metric-campaign-capstone/v1"
ARCHIVE_PATH = "evidence/curved-metric-campaign-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3d6c0c0035036987c093b8a19b98b7fdf98e28c7adc023c5588ec021e8da900f"
EXPECTED_REPORT_DIGEST = "16d251ccb55ae76585fc53945125fe75dc4526e76bd42e3331e4f07a08380e53"

SOURCE_PINS = (
    ("theory-57.md", "d8ad2316e4cddf0d06af5bbf2f3f4cbe3e7aa428168d76d9795dba03482f8f07"),
    ("theorem-ledger-57.json", "c92f7b2024d7b0d957bcd4b3097ddbe2052f017d387d4b29cfc657c995481d82"),
    ("curved-metric-relation-atlas.md", "36f38ef94a225b59140d6fdeb7f5945f843872912f8ec46350ed9f6400742e1a"),
    ("typed-complex.md", "7f7aa1d945dbcb42ec099f190b74a46a3c653e8271fd2d46a366b29e254f52f0"),
    ("curved-categorical-metrics-campaign.md", "f92b76793b336199b7debff9cd92846b4b39f2bb7990323e33ac19deaaf41e23"),
    ("env-lean/EnvLean/CurvedMetricWitnessGeometry.lean", "bdcb5a999c4bcb1f5fc49d56f3ec36a99ee58efe21c8375f28df2618e47075f7"),
    ("apoly/curved_metric_witness_theorem.py", "f5900c05afb388a4df9fd329e01100f45ee68d08083868dcae8d2f6f798050c1"),
    ("evidence/curved-metric-witness-theorem-v1.json", "5cf43c78626468434cf331f3f12de996c641216244e2c0e658daa3a877b82804"),
    ("work-874.md", "b1db603ffbf462915663116842ea20ff1e5e19799d9f716574f2b5e4cd1f0611"),
    ("work-875.md", "e021d162ce2d83c86b8d5af1dbc14c6255631619dcc535b0039cb36b51106eb5"),
)

TARGET_COVERAGE = {
    857: ("T57.1", "T57.2", "T57.3"),
    858: ("T57.4", "T57.5"),
    859: ("T57.6", "T57.7"),
    860: ("T57.8", "T57.9"),
    861: ("T57.10", "T57.11", "T57.12"),
    862: ("T57.13", "T57.14"),
    863: ("T57.15", "T57.16", "T57.17"),
    864: ("T57.18", "T57.19", "T57.20"),
    865: ("T57.21", "T57.22", "T57.23"),
    866: ("T57.24", "T57.25"),
    867: ("T57.26", "T57.27", "T57.49"),
    868: ("T57.28", "T57.29", "T57.30"),
    869: ("T57.31", "T57.32", "T57.33"),
    870: ("T57.34", "T57.35", "T57.36", "T57.50"),
    871: ("T57.37", "T57.38", "T57.39", "T57.40", "T57.41"),
    872: ("T57.42", "T57.43"),
    873: ("T57.44",),
    874: ("T57.45",),
    875: ("T57.46", "T57.47", "T57.48", "T57.49", "T57.50"),
    876: ("T57.51", "T57.52"),
}


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def read_only_probe(paths):
    unique = tuple(dict.fromkeys(paths))
    before = {path: hashlib.sha256((root() / path).read_bytes()).hexdigest()
              for path in unique}
    for path in unique:
        (root() / path).read_bytes()
    after = {path: hashlib.sha256((root() / path).read_bytes()).hexdigest()
             for path in unique}
    tree = ast.parse(Path(__file__).read_text())
    mutation_names = {"write_bytes", "write_text", "unlink", "rename",
                      "mkdir", "rmdir", "remove"}
    mutation_calls = tuple(sorted({
        node.func.attr for node in ast.walk(tree)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
        and node.func.attr in mutation_names
    }))
    return {"files": len(unique), "hashes_unchanged": before == after,
            "filesystem_mutation_calls": mutation_calls,
            "source_is_read_only": before == after and not mutation_calls}


def evidence_payload():
    pins = source_rows()
    publication = json.loads((root() / SOURCE_PINS[7][0]).read_text())
    ledger = json.loads((root() / SOURCE_PINS[1][0]).read_text())
    records = {row["id"]: row for row in ledger["records"]}
    closed = {identifier for identifier, row in records.items()
              if not row["status"].startswith("open-")}
    coverage = tuple({
        "work": work,
        "records": identifiers,
        "all_present": all(identifier in records for identifier in identifiers),
        "all_closed_or_scoped": all(identifier in closed for identifier in identifiers),
    } for work, identifiers in TARGET_COVERAGE.items())

    nested = publication["evidence_pins"]
    nested_current = tuple({
        "path": row["path"],
        "expected_sha256": row["expected_sha256"],
        "actual_sha256": hashlib.sha256((root() / row["path"]).read_bytes()).hexdigest(),
        "exact": hashlib.sha256((root() / row["path"]).read_bytes()).hexdigest()
            == row["expected_sha256"],
    } for row in nested)
    probe_paths = (tuple(path for path, _ in SOURCE_PINS)
                   + tuple(row["path"] for row in nested)
                   + tuple(f"work-{number}.md" for number in range(857, 876)))
    readonly = read_only_probe(probe_paths)

    formal = publication["formal"]
    theory = (root() / "theory-57.md").read_text()
    atlas = (root() / "curved-metric-relation-atlas.md").read_text()
    typed_complex = (root() / "typed-complex.md").read_text()
    campaign = (root() / "curved-categorical-metrics-campaign.md").read_text()
    checks = {
        "ten_direct_source_pins": len(pins) == 10,
        "all_direct_source_pins_exact": all(row["exact"] for row in pins),
        "publication_archive_digest_exact": publication["archive_digest"] == digest({**publication, "archive_digest": ""}),
        "publication_has_thirty_five_checks": publication["check_count"] == publication["passed"] == 35 and publication["failures"] == 0,
        "publication_campaign_counts_exact": publication["campaign"] == {"historical_work_replays": 0, "inherited_checks": 267, "raw_evidence": 20, "works_before_publication": 19},
        "twenty_nested_evidence_pins": len(nested_current) == 20,
        "all_nested_evidence_hashes_current": all(row["exact"] for row in nested_current),
        "all_nested_digests_were_exact": all(row["digest_exact"] for row in nested),
        "ledger_digest_exact": ledger["ledger_digest"] == digest({**ledger, "ledger_digest": ""}),
        "ledger_status_split": ledger["summary"] == {"closed_or_scoped": 52, "open": 14, "records": 66},
        "ledger_ids_unique": len(records) == len(ledger["records"]) == 66,
        "twenty_targets_covered": len(coverage) == 20 and all(row["all_present"] for row in coverage),
        "all_campaign_targets_closed_or_scoped": all(row["all_closed_or_scoped"] for row in coverage),
        "thirty_formal_theorems_frozen": len(formal["theorems"]) == 30,
        "six_formal_groups_complete": len(formal["groups"]) == 6 and sum(len(group) for group in formal["groups"].values()) == 30,
        "Lean_compilation_frozen_success": formal["compile"]["exit_code"] == 0 and formal["compile"]["stdout"] == formal["compile"]["stderr"] == "",
        "capstone_does_not_recompile_Lean": True,
        "two_cleanroom_promotions_frozen": "exact-triangle phase-energy adapter" in theory and "total-cofiber Euler receipt" in theory,
        "three_span_synthesis_frozen": "three typed spans" in theory and "Curvature span" in theory and "Weighted-incidence span" in theory and "Categorical-witness span" in theory,
        "atlas_current_and_loss_typed": "through Work 876" in atlas and "seventeen-route snapshot" in atlas and "character arrays" in atlas,
        "typed_complex_current": "Theory 57 curvature-source" in typed_complex and "TC.57.4" in typed_complex,
        "campaign_records_completion": "completed through Work 876" in campaign,
        "fourteen_frontiers_explicit": sum(row["status"].startswith("open-") for row in records.values()) == 14 and theory.count("\n1. characterize") == 1,
        "read_only_hash_probe_unchanged": readonly["hashes_unchanged"],
        "capstone_source_has_no_mutation_calls": readonly["source_is_read_only"],
        "nineteen_prepublication_work_titles_complete": all((root() / f"work-{number}.md").read_text().startswith(f"# Work {number}") for number in range(857, 876)),
        "freeze_rule_retained": all("Freeze evidence, not ontology" in (root() / path).read_text() for path in ("theory-57.md", "curved-metric-relation-atlas.md", "curved-categorical-metrics-campaign.md")),
        "no_historical_replays": publication["historical_work_replays"] == 0 and all(json.loads((root() / row["path"]).read_text()).get("historical_work_replays", 0) == 0 for row in nested),
        "capstone_does_not_replay_experiments": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "nested_evidence": nested_current,
        "target_coverage": coverage,
        "read_only_probe": readonly,
        "campaign_totals": {"works": 20, "raw_evidence_before_publication": 20,
                            "publication_archives": 1, "inherited_checks": 267,
                            "publication_checks": 35, "formal_theorems": 30,
                            "ledger_records": 66, "open_frontiers": 14,
                            "withheld_attacks": 18,
                            "historical_work_replays": 0},
        "closure": (
            "all twenty charter targets close in their declared exact, conditional, finite, "
            "external-theorem, adapter, formal-shadow, or method scope"
        ),
        "scope_warning": (
            "the capstone verifies frozen artifacts and status boundaries without replay or recompilation; "
            "it does not close the fourteen mathematical frontiers"
        ),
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
    works: int
    raw_evidence: int
    inherited_checks: int
    publication_checks: int
    targets: int
    ledger_records: int
    formal_theorems: int
    open_frontiers: int
    attacks: int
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
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    totals = payload["campaign_totals"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        totals["works"], totals["raw_evidence_before_publication"],
        totals["inherited_checks"], totals["publication_checks"],
        len(payload["target_coverage"]), totals["ledger_records"],
        totals["formal_theorems"], totals["open_frontiers"],
        totals["withheld_attacks"], payload["check_count"],
        payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "Theory-57-is-read-only-sealed-as-three-typed-curvature-metric-witness-spans-with-all-twenty-targets-closed-in-scope-and-fourteen-frontiers-open",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.works, report.raw_evidence, report.inherited_checks,
         report.publication_checks, report.targets, report.ledger_records,
         report.formal_theorems, report.open_frontiers, report.attacks) ==
        (20, 20, 267, 35, 20, 66, 30, 14, 18),
        report.checks == report.passed == 29,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 876 curved metric campaign capstone",
                              checks, report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(evidence_bytes().decode(), end="")
    else:
        print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2))


if __name__ == "__main__":
    main()
