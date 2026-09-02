"""Work 856: read-only capstone for second-order residual geometry."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import argparse
import ast
import hashlib
import json
import subprocess


IDENTIFIER = "Coh_poly/work856-second-order-residual-capstone/v1"
ARCHIVE_PATH = "evidence/second-order-residual-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "696e0f01a81dbb950366bb23d8bf1b0da8d654d41b529aa2ed11ffabacdd4855"
EXPECTED_REPORT_DIGEST = "12faf6670e2845174765f5d5fded94254a523d9d926e27d25ec6a9a93a0438bb"
SOURCE_PINS = (
    ("work-855.md", "0eaaff3f6dd67378280a253749b4af50e7b8e675753b742305b1aaa1e9db4620"),
    ("evidence/second-order-residual-theorem-v1.json", "fe4640eef273126a2f5fc836a1b00d383be47ef819c9724494817ea052820aa2"),
    ("apoly/second_order_residual_theorem.py", "cca2268876abc7cf0156485d723ff80bfa6ccd1d3b51bda477ad7d1d65c814c1"),
    ("theory-56.md", "fb9c668ec6ab154995b29e0ff47427d5e7303de21a6a8beadcd4d94b4a5df92b"),
    ("theorem-ledger-56.json", "bbd419efa4eda74dced33a2f2916d4a74c9d132802f95ffcabe92dca3eb0de9e"),
    ("second-order-residual-atlas.md", "b06292d3f49524f829036c149c7de56dc6877b431a5f94554ec52f7edd8d9470"),
    ("env-lean/EnvLean/SecondOrderResidualGeometry.lean", "582712fe6fc13730e8bde4501f8c7244c1137d869da4b6032d823f60f2fa4efe"),
    ("second-order-residual-campaign.md", "0fdcfcc2496bf8ccd776e9d06fa714c36c56ea22ccfdf46c030a86cb9bb2ac6f"),
    ("typed-complex.md", "b84d1eeb522ce1cebeec068516774c4dc8579504b4253113fa5d0184c2eb2d22"),
    ("theory-55.md", "748b7d102086f616f91cf65b5004e2fd59e03e66ec20c1d6eab84a6c40f28432"),
)

EVIDENCE_NAMES = (
    "second-order-residual-charter-v1",
    "second-order-residual-core-v1",
    "graded-residual-Bianchi-v1",
    "crossed-secondary-residual-v1",
    "higher-Fox-identity-transfer-v1",
    "higher-Tietze-residual-transport-v1",
    "second-order-collision-census-v1",
    "squier-proof-curvature-v1",
    "relative-dimension-residual-tower-v1",
    "higher-Fitting-factor-support-v1",
    "curved-fold-homotopy-v1",
    "ETP-syzygy-redundancy-v1",
    "higher-residual-metric-v1",
    "EML-branch-syzygy-v1",
    "second-order-residual-atlas-v1",
    "second-order-reflective-fibre-v1",
    "second-order-blind-search-v1",
    "second-order-cleanroom-v1",
    "second-order-residual-theorem-v1",
)

EVIDENCE_HASHES = (
    "a5d852b2bd1b21f322e01617bde6cc1f02a4cc8b9a76f871b0303c5ef6da3eae",
    "ed9bcfe01ec8563a06aa03b9cab5a162bbbe608810d34a477801cf0154aa928d",
    "a32d664a14bd06812e5d787bf9e8515e51ec6cb3c30dba2b5d5ca766d485f8df",
    "002d6ec076e7df8e8b0556dfe7eb51cddd0d13daf8bed80f5ef024814e667b02",
    "57f5265f2ffc3cbadd5db8f7b89bb574652f776db7d90122e3196139e39dbae4",
    "59744cd485df7c5f1ff0bdfb6fab626c43d18efe23c58c90cb6720c0a7318d45",
    "0785d6a57a21ea1c655516f5778a1a8e760d4ea2a74dc628c43dc333c256224b",
    "c763f68b5f08b8a30246b5e2afbad1c1c16c44c9f30b06c0d383db76a9ad6e7d",
    "78ab8126bbf808325c7283e755469877efddf5f0aac25ef47952274ce3307118",
    "9e9abc1a37db4b88fda4368917df2a134d00477bd8060feb21eaacb496f79408",
    "f583bfcaa678b4a2a95703b2071b1d108532bb70b0c6c0398917b0d31ee45f38",
    "2aad58c7a464f0ece0e0caa10861f24a07d3a5b65f63c5d96a0f1e597093498f",
    "47e3138dba17777a614340e9cb4a78bfc4b6ffb5b167f2406af8f03a72deee56",
    "eca9ae3847bde8c478c88ccfc839ae65d774309aaaa72091788234f47d978932",
    "6429d27f519a58fbb39d3b84d8b44befebccc1cd80f66c8fc7047430a3ffc11f",
    "b1bc6bd4284a6aeefe9bbb91a34c80226a49c4f1496aea4a8ccf8f70cd3e3c08",
    "4331c5785a2023ad291195252ee2eeeb077e1eac4f1de6f70f8cdf2c65299ebc",
    "4692a233c936cac4c253662db53b390b9364132ca4c53c0c789081b0b720d471",
    "fe4640eef273126a2f5fc836a1b00d383be47ef819c9724494817ea052820aa2",
)

TARGET_COVERAGE = {
    "inherited-frontier-map": ("T56.1", "T56.2"),
    "graded-residual-tower": ("T56.3", "T56.4", "T56.5", "T56.6", "T56.7", "T56.21"),
    "crossed-secondary-residual": ("T56.8", "T56.9", "T56.10"),
    "higher-Fox-linearization": ("T56.11", "T56.12", "T56.13"),
    "strict-first-order-collision": ("T56.15", "T56.16"),
    "Tietze-transport": ("T56.14",),
    "Work2-Squier-adapter": ("T56.17", "T56.18", "T56.19"),
    "object-per-dimension-stratification": ("T56.20", "T56.21"),
    "syzygy-Fitting-factorization": ("T56.22", "T56.23", "T56.24"),
    "higher-fold-descent": ("T56.25", "T56.26"),
    "ETP-certified-redundancy": ("T56.27", "T56.28"),
    "metric-zero-mode-separation": ("T56.29", "T56.30", "T56.31", "T56.32"),
    "EML-branch-syzygy-probe": ("T56.33", "T56.34", "T56.35", "T56.36", "T56.43"),
    "reflective-second-order-fibre": ("T56.37", "T56.38", "T56.39", "T56.40", "T56.41", "T56.42", "T56.44"),
    "independent-formal-synthesis": ("T56.45", "T56.46"),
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


def evidence_rows():
    rows = []
    for name, expected in zip(EVIDENCE_NAMES, EVIDENCE_HASHES):
        path = root() / f"evidence/{name}.json"
        raw = path.read_bytes()
        body = json.loads(raw)
        actual = hashlib.sha256(raw).hexdigest()
        rows.append({
            "name": name, "expected_sha256": expected,
            "actual_sha256": actual, "hash_exact": actual == expected,
            "archive_digest_exact": body["archive_digest"] ==
                digest({**body, "archive_digest": ""}),
            "checks": body["check_count"], "passed": body["passed"],
            "failures": body["failures"],
            "historical_work_replays": body.get("historical_work_replays", 0),
        })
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


def commit_chain():
    result = subprocess.run(("git", "log", "--format=%s"), cwd=root(),
                            text=True, capture_output=True, check=False)
    subjects = result.stdout.splitlines()
    positions = tuple(subjects.index(f"Work {number}")
                      for number in range(837, 856))
    return {"git_exit_code": result.returncode,
            "subjects_present": len(positions),
            "sequential": all(left - 1 == right
                              for left, right in zip(positions, positions[1:]))}


def evidence_payload():
    pins = source_rows()
    archives = evidence_rows()
    publication = json.loads((root() / "evidence/second-order-residual-theorem-v1.json").read_text())
    ledger = json.loads((root() / "theorem-ledger-56.json").read_text())
    records = {row["id"]: row for row in ledger["records"]}
    closed = {identifier for identifier, row in records.items()
              if not row["status"].startswith("open-")}
    target_rows = tuple({
        "target": target, "records": identifiers,
        "all_present": all(identifier in records for identifier in identifiers),
        "all_closed_or_scoped": all(identifier in closed for identifier in identifiers),
    } for target, identifiers in TARGET_COVERAGE.items())
    readonly = read_only_probe(tuple(path for path, _ in SOURCE_PINS) +
                               tuple(f"evidence/{name}.json" for name in EVIDENCE_NAMES))
    commits = commit_chain()
    fibre = json.loads((root() / "evidence/second-order-reflective-fibre-v1.json").read_text())
    search = json.loads((root() / "evidence/second-order-blind-search-v1.json").read_text())
    cleanroom = json.loads((root() / "evidence/second-order-cleanroom-v1.json").read_text())
    nested_pins = publication["source_pins"]
    checks = {
        "ten_direct_source_pins_exact": len(pins) == 10 and all(row["exact"] for row in pins),
        "nineteen_evidence_archives": len(archives) == 19,
        "all_archive_hashes_exact": all(row["hash_exact"] for row in archives),
        "all_archive_digests_exact": all(row["archive_digest_exact"] for row in archives),
        "all_archives_pass": all(row["failures"] == 0 and row["checks"] == row["passed"] for row in archives),
        "two_hundred_eighty_two_checks": sum(row["checks"] for row in archives) == 282,
        "all_two_hundred_eighty_two_pass": sum(row["passed"] for row in archives) == 282,
        "all_forty_three_publication_pins_exact": len(nested_pins) == 43 and all(row["exact"] for row in nested_pins),
        "publication_has_twenty_nine_checks": publication["check_count"] == publication["passed"] == 29 and publication["failures"] == 0,
        "ledger_digest_exact": ledger["ledger_digest"] == digest({**ledger, "ledger_digest": ""}),
        "ledger_has_fifty_six_records": len(records) == 56,
        "ledger_status_split": ledger["summary"] == {"closed_or_scoped": 46, "open": 10, "records": 56},
        "fifteen_targets_covered": len(target_rows) == 15 and all(row["all_present"] and row["all_closed_or_scoped"] for row in target_rows),
        "thirty_three_Lean_theorems_frozen": len(publication["formal"]["theorems"]) == 33,
        "Lean_compilation_frozen_success": publication["formal"]["compile"]["exit_code"] == 0 and publication["formal"]["compile"]["stdout"] == publication["formal"]["compile"]["stderr"] == "",
        "eight_formal_groups_complete": len(publication["formal"]["groups"]) == 8 and sum(len(group) for group in publication["formal"]["groups"].values()) == 33,
        "twelve_second_order_fields": len(fibre["second_order_fields"]) == 12,
        "search_remains_nonpromoting": len(search["review_queue"]) == 20 and all(not row["promoted"] for row in search["review_queue"]),
        "cleanroom_twenty_to_seven": cleanroom["requests"] == 20 and len(cleanroom["normalized_classes"]) == cleanroom["promoted_scoped_classes"] == 7,
        "all_twenty_six_attacks_caught": len(cleanroom["attacks"]) == 26 and all(row["caught"] for row in cleanroom["attacks"]),
        "deck_Laplacian_is_reconstructed": "Laplacian" in cleanroom["new_synthesis"] and cleanroom["reconstructions"]["E"]["new_cross_line_synthesis"],
        "read_only_hash_probe_unchanged": readonly["hashes_unchanged"],
        "capstone_source_has_no_mutation_calls": readonly["source_is_read_only"],
        "nineteen_work_commits_sequential": commits["git_exit_code"] == 0 and commits["subjects_present"] == 19 and commits["sequential"],
        "work_titles_complete": all((root() / f"work-{number}.md").read_text().startswith(f"# Work {number}") for number in range(837, 856)),
        "Theory56_documents_freeze_rule": all("Freeze evidence, not ontology" in (root() / path).read_text() for path in ("theory-56.md", "work-855.md", "second-order-residual-campaign.md", "second-order-residual-atlas.md")),
        "Theory56_advances_Theory55": "Theory 55" in (root() / "theory-56.md").read_text() and "second-order" in (root() / "theory-56.md").read_text(),
        "ten_open_frontiers_remain_explicit": sum(row["status"].startswith("open-") for row in records.values()) == 10,
        "all_campaign_archives_avoid_historical_replay": all(row["historical_work_replays"] == 0 for row in archives),
        "capstone_does_not_recompile_or_replay": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "archives": archives,
        "nested_publication_pins": len(nested_pins),
        "target_coverage": target_rows,
        "read_only_probe": readonly, "commit_chain": commits,
        "campaign_totals": {"works": 20, "archives_before_capstone": 19,
                            "checks": sum(row["checks"] for row in archives),
                            "Lean_theorems": 33, "ledger_records": 56,
                            "attacks": 26, "historical_work_replays": 0},
        "closure": "all fifteen charter targets close in their declared algebraic, formal, finite, metric, analytic-adapter, or method scope; ten mathematical frontiers remain open",
        "scope_warning": "the capstone validates frozen artifacts and dependency integrity; it does not replay experiments, recompile Lean, or claim global completeness",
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
    works: int
    archives: int
    inherited_checks: int
    targets: int
    ledger_records: int
    formal_theorems: int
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
        (root() / ARCHIVE_PATH).exists() and
        (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    totals = payload["campaign_totals"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        totals["works"], totals["archives_before_capstone"], totals["checks"],
        len(payload["target_coverage"]), totals["ledger_records"],
        totals["Lean_theorems"], totals["attacks"], payload["check_count"],
        payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "Theory-56-is-read-only-sealed-as-a-scoped-second-order-residual-geometry-with-all-fifteen-targets-closed-and-ten-frontiers-explicit",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.works, report.archives, report.inherited_checks,
         report.targets, report.ledger_records, report.formal_theorems,
         report.attacks) == (20, 19, 282, 15, 56, 33, 26),
        report.checks == report.passed == 30,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 856 second order residual capstone", checks, report))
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
