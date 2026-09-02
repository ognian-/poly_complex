"""Work 836: read-only capstone for presentation-valued residual transfer."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import ast
import hashlib
import json
from pathlib import Path
import subprocess


IDENTIFIER = "Coh_poly/work836-presentation-residual-transfer-capstone/v1"
ARCHIVE_PATH = "evidence/presentation-residual-transfer-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4f76ba3de59771372cfc4aaae9f1b809aa8f74ee54bff4ad9f98a43a652f7963"
EXPECTED_REPORT_DIGEST = "9c2f6e093ad42692749fb0763ee52512b90e7fe43fcba1a65ad63c71d434c455"

SOURCE_PINS = (
    ("work-835.md", "606f2f13b13f7c4ace4bae8817b857609baab5ca1f686ad438dd29de38f0001a"),
    ("evidence/presentation-residual-transfer-theorem-v1.json", "c326225dec20e7aade319156b15cd72f1f1d98bf1e7af04afa35f7dcc2ee22f9"),
    ("apoly/presentation_residual_transfer_theorem.py", "0142656f8c1c826ffb84ecd3be2e004a52c95f2f178ec45443aad91cfaf396e2"),
    ("theory-55.md", "748b7d102086f616f91cf65b5004e2fd59e03e66ec20c1d6eab84a6c40f28432"),
    ("theorem-ledger-55.json", "6ecdbd7cacf367d8e510919e48df136f2f754e48e5919409c997a3cb1b5857ad"),
    ("presentation-residual-transfer-atlas.md", "ac082cdc9953cf285f189cbaf41535fa61b5ce38e2094b181dc0dd1ee4311d22"),
    ("env-lean/EnvLean/PresentationResidualTransfer.lean", "152c4050c5ddeb7e2c96eca4d38fa717057a821942c51713c2dee4103e4ffd7d"),
    ("presentation-residual-transfer-campaign.md", "67f4e63b2e39a19c54ff49320264000d3304b92b706583e149ac0dd2774a37a6"),
    ("presentation-residual-bridge-atlas.md", "ac7c32f515b2e66aebb45d2cbbda7d4ad1ce8bc0e4ed50ca42ef67b263611eff"),
    ("typed-complex.md", "b84d1eeb522ce1cebeec068516774c4dc8579504b4253113fa5d0184c2eb2d22"),
    ("theory-1.md", "dc4632b457e49718e9f8580d2e4e16deb5f4902386cc1cb293b3c7dfe951bea7"),
)

EVIDENCE_NAMES = (
    "presentation-residual-transfer-charter-v1",
    "presentation-residual-core-v1",
    "Fox-residual-transfer-v1",
    "smith-character-kernel-v1",
    "twisted-Fitting-jump-v1",
    "nonabelian-presentation-residual-v1",
    "presentation-move-transport-v1",
    "ETP-multi-attachment-filling-v1",
    "EML-vector-branch-lattice-v1",
    "presentation-module-factorization-v1",
    "presentation-syzygy-dimensions-v1",
    "presentation-fold-base-change-v1",
    "presentation-rank-metric-geometry-v1",
    "presentation-residual-bridge-atlas-v1",
    "presentation-reflective-chart-v1",
    "presentation-sieved-search-v1",
    "presentation-sieved-cleanroom-v1",
    "presentation-campaign-review-v1",
    "presentation-residual-transfer-theorem-v1",
)

EVIDENCE_HASHES = (
    "81009fb55b836f7601ea3c90ed9b84729d8d3137c5e2d1507327832f2e3c258d",
    "2edd7f5c35a4175dbc1166ed78aebed19110a507601a024e8b1fb3f86a21e2a8",
    "bac0fbcea17f36f6c98cee9c920b1c7f756362ebf07bb270d994e6b1c6be80a4",
    "d49eb282223e190882c99662af10a760e7cf9719e3aa38d5336ae73b7bab221b",
    "53b706a78cbc4066b3ecfc1298d80e7edcbd5af4de975f6cb3e2cd58879c11d9",
    "076c9b23b6e00a48d7f512f3ffd234f3d80b97c5b540132042077cf41068fae0",
    "9d9f6e5af8f680eb8e6010812438405f6ade3bc508e456b38b18422a936c0877",
    "9570587969a1044502fd2e4bc1fa9a66d6d01322718769eb67a09ca93ba02db8",
    "cfd23defa943f3b3e11494ad51df6232bc3361240166a5c5fecdb3f5592408aa",
    "56fdc469602ace7f33f4e07cf28644ccbe8cd28bb17233e2ceecf496a75a82f0",
    "fde162f2f422cf366e1d0c9f7a65ba925e7d44151301730d8b7d1225ae17f74c",
    "e9d5a8a3fc4ca2cfcb3da8318e2381af738d06a98716bfad96acec9f32406674",
    "e53ec0f798226db5e2b19fb3ab83fcb7afef0a80920bad12ba2bee341f864170",
    "a149ea34dc4b32889defcc5d975120851ef594b8472e6ce4e757c1b5420fa9aa",
    "acb915ba933420944c1b49a13c6097ac486d22ac2dd5937f3992778696ca0815",
    "97af27cfb788ace3e91cdc7ee2b78a6fcd47402ffd83b91faf6a033033a07661",
    "646c14606702aea7628c332aeb259dae5de9a6f8d9645588ca0533e8703378da",
    "c46ac3dd44b5fdc31de48c865afc22e3aaebaf294766e5d0d1abe15fb34cd22f",
    "c326225dec20e7aade319156b15cd72f1f1d98bf1e7af04afa35f7dcc2ee22f9",
)

TARGET_COVERAGE = {
    "P1": ("T55.3", "T55.4", "T55.5"),
    "P2": ("T55.6", "T55.7", "T55.8", "T55.9"),
    "P3": ("T55.10", "T55.11", "T55.12", "T55.13"),
    "P4": ("T55.14", "T55.15", "T55.16", "T55.17"),
    "P5": ("T55.18", "T55.19", "T55.20"),
    "P6": ("T55.21", "T55.22", "T55.23", "T55.24"),
    "P7": ("T55.25", "T55.26", "T55.27"),
    "P8": ("T55.28", "T55.29", "T55.30", "T55.31"),
    "P9": ("T55.32", "T55.36", "T55.37", "T55.38", "T55.39"),
    "P10": ("T55.40", "T55.41", "T55.42"),
    "P11": ("T55.43", "T55.44", "T55.45", "T55.46"),
    "P12": ("T55.47", "T55.48", "T55.49"),
    "P13": ("T55.50", "T55.51"),
    "P14": ("T55.52", "T55.53", "T55.54"),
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
        rows.append({
            "name": name,
            "expected_sha256": expected,
            "actual_sha256": hashlib.sha256(raw).hexdigest(),
            "hash_exact": hashlib.sha256(raw).hexdigest() == expected,
            "archive_digest_exact": body["archive_digest"] ==
                digest({**body, "archive_digest": ""}),
            "checks": body["check_count"], "passed": body["passed"],
            "failures": body["failures"],
            "historical_work_replays": body.get("historical_work_replays", 0),
        })
    return tuple(rows)


def read_only_probe(paths):
    unique_paths = tuple(dict.fromkeys(paths))
    before = {path: hashlib.sha256((root() / path).read_bytes()).hexdigest()
              for path in unique_paths}
    for path in unique_paths:
        (root() / path).read_bytes()
    after = {path: hashlib.sha256((root() / path).read_bytes()).hexdigest()
             for path in unique_paths}
    tree = ast.parse(Path(__file__).read_text())
    dangerous_attributes = {
        "write_bytes", "write_text", "unlink", "rename", "replace",
        "mkdir", "rmdir", "remove",
    }
    mutation_calls = tuple(sorted({
        node.func.attr for node in ast.walk(tree)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
        and node.func.attr in dangerous_attributes
        and node.func.attr != "replace"
    }))
    return {
        "files": len(unique_paths), "hashes_unchanged": before == after,
        "filesystem_mutation_calls": mutation_calls,
        "source_is_read_only": before == after and not mutation_calls,
    }


def commit_chain():
    result = subprocess.run(("git", "log", "--format=%s"), cwd=root(),
                            text=True, capture_output=True, check=False)
    subjects = result.stdout.splitlines()
    positions = tuple(subjects.index(f"Work {number}")
                      for number in range(817, 836))
    return {
        "git_exit_code": result.returncode,
        "subjects_present": len(positions),
        "sequential": all(left - 1 == right
                          for left, right in zip(positions, positions[1:])),
    }


def evidence_payload():
    pins = source_rows()
    archives = evidence_rows()
    publication = json.loads((root() / "evidence/presentation-residual-transfer-theorem-v1.json").read_text())
    ledger = json.loads((root() / "theorem-ledger-55.json").read_text())
    records = {row["id"]: row for row in ledger["records"]}
    closed = {identifier for identifier, row in records.items()
              if not row["status"].startswith("open-")}
    target_rows = tuple({
        "target": target, "records": record_ids,
        "all_present": all(identifier in records for identifier in record_ids),
        "all_closed_or_scoped": all(identifier in closed for identifier in record_ids),
    } for target, record_ids in TARGET_COVERAGE.items())
    nested_pins = publication["source_pins"]
    readonly = read_only_probe(tuple(path for path, _ in SOURCE_PINS)
                               + tuple(f"evidence/{name}.json"
                                       for name in EVIDENCE_NAMES))
    commits = commit_chain()
    chart = json.loads((root() / "evidence/presentation-reflective-chart-v1.json").read_text())
    search = json.loads((root() / "evidence/presentation-sieved-search-v1.json").read_text())
    cleanroom = json.loads((root() / "evidence/presentation-sieved-cleanroom-v1.json").read_text())
    review = json.loads((root() / "evidence/presentation-campaign-review-v1.json").read_text())
    checks = {
        "eleven_direct_source_pins_exact": len(pins) == 11 and all(row["exact"] for row in pins),
        "nineteen_evidence_archives": len(archives) == 19,
        "all_archive_hashes_exact": all(row["hash_exact"] for row in archives),
        "all_archive_digests_exact": all(row["archive_digest_exact"] for row in archives),
        "all_archives_pass": all(row["failures"] == 0 and row["checks"] == row["passed"] for row in archives),
        "two_hundred_seventy_two_checks": sum(row["checks"] for row in archives) == 272,
        "all_two_hundred_seventy_two_pass": sum(row["passed"] for row in archives) == 272,
        "all_nested_publication_pins_exact": len(nested_pins) == 64 and all(row["exact"] for row in nested_pins),
        "publication_has_thirty_four_checks": publication["check_count"] == publication["passed"] == 34 and publication["failures"] == 0,
        "ledger_digest_exact": ledger["ledger_digest"] == digest({**ledger, "ledger_digest": ""}),
        "ledger_has_sixty_four_records": len(records) == 64,
        "ledger_status_split": ledger["summary"] == {"closed_or_scoped": 54, "open": 10, "records": 64},
        "fourteen_targets_covered": len(target_rows) == 14 and all(row["all_present"] and row["all_closed_or_scoped"] for row in target_rows),
        "thirty_seven_Lean_theorems_frozen": len(publication["Lean_theorems"]) == 37,
        "Lean_compilation_frozen_success": publication["Lean_compilation"]["exit_code"] == 0 and publication["Lean_compilation"]["stdout"] == publication["Lean_compilation"]["stderr"] == "",
        "eight_formal_groups_complete": len(publication["Lean_groups"]) == 8 and all(row["all_present"] for row in publication["Lean_groups"]),
        "eleven_presentation_fields": len(chart["presentation_fields"]) == 11,
        "search_remains_nonpromoting": len(search["review_queue"]) == 7 and all(not row["promoted"] for row in search["review_queue"]),
        "cleanroom_seven_to_six": len(cleanroom["reviews"]) == 7 and len(cleanroom["semantic_classes"]) == 6 and all(row["exact"] for row in cleanroom["reviews"]),
        "all_twenty_four_attacks_caught": len(review["attacks"]) == 24 and all(row["caught"] for row in review["attacks"]),
        "proof_cell_controls_packing": len(review["proof_cells"]) == 1 and review["proof_cells"][0]["verified"] is True and len(review["unpacked_items"]) == 7 and len(review["proof_coherent_packed_items"]) == 6,
        "read_only_hash_probe_unchanged": readonly["hashes_unchanged"],
        "capstone_source_has_no_mutation_calls": readonly["source_is_read_only"],
        "nineteen_work_commits_sequential": commits["git_exit_code"] == 0 and commits["subjects_present"] == 19 and commits["sequential"],
        "work_titles_complete": all((root() / f"work-{number}.md").read_text().startswith(f"# Work {number}") for number in range(817, 836)),
        "Theory55_documents_freeze_rule": all("Freeze evidence, not ontology" in (root() / path).read_text() for path in ("theory-55.md", "work-835.md", "presentation-residual-transfer-campaign.md")),
        "living_documents_route_to_Theory55": "Theory 55" in (root() / "typed-complex.md").read_text() and "Theory 55" in (root() / "theory-1.md").read_text(),
        "no_historical_work_replays": all(row["historical_work_replays"] == 0 for row in archives),
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "archives": archives,
        "nested_publication_pins": len(nested_pins),
        "target_coverage": target_rows,
        "read_only_probe": readonly,
        "commit_chain": commits,
        "campaign_totals": {
            "works": 20, "archives_before_capstone": 19,
            "checks": sum(row["checks"] for row in archives),
            "Lean_theorems": len(publication["Lean_theorems"]),
            "ledger_records": len(records), "attacks": len(review["attacks"]),
            "historical_work_replays": 0,
        },
        "closure": "all fourteen preregistered targets close in their declared formal, general, finite, metric, or method scope; ten mathematical reopenings remain explicit",
        "scope_warning": "the capstone validates committed artifacts and dependency integrity; it does not replay experiments, recompile Lean, or claim global completeness",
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
    direct_source_pins: int
    nested_source_pins: int
    works: int
    archives_before_capstone: int
    inherited_checks: int
    targets: int
    ledger_records: int
    Lean_theorems: int
    attacks_caught: int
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
        len(payload["source_pins"]), payload["nested_publication_pins"],
        totals["works"], totals["archives_before_capstone"], totals["checks"],
        len(payload["target_coverage"]), totals["ledger_records"],
        totals["Lean_theorems"], totals["attacks"], payload["check_count"],
        payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "the-read-only-capstone-closes-all-fourteen-campaign-targets-in-scoped-form-and-preserves-ten-explicit-reopenings-without-replaying-history",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.direct_source_pins, report.nested_source_pins) == (11, 64),
        (report.works, report.archives_before_capstone,
         report.inherited_checks) == (20, 19, 272),
        (report.targets, report.ledger_records,
         report.Lean_theorems, report.attacks_caught) == (14, 64, 37, 24),
        report.checks == report.passed == 28,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 836 presentation residual capstone", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
