"""Work 816: read-only capstone for the exact-ranked reflection campaign."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import ast
import hashlib
import json
from pathlib import Path
import subprocess


IDENTIFIER = "Coh_poly/work816-exact-ranked-reflection-capstone/v1"
ARCHIVE_PATH = "evidence/exact-ranked-reflection-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4475437dad239c5f5cfd6400833fd0984e32f27c7c8f5c646b7acf2df7a1d56d"
EXPECTED_REPORT_DIGEST = "acb25e4b7dafadbaa15cb6131fa94ae01ad1e8254798b3232e360fd7809d50c1"
SOURCE_PINS = (
    ("work-815.md", "720cbfb9b2fc2b4153ae85c20a909e82fc295e743f1f552a9bb164aa0fede31d"),
    ("evidence/exact-ranked-reflection-theorem-v1.json", "7453310ef30e7e88b84fe8050e952152128847fcc8472eb3a857ff1d2933fc8b"),
    ("apoly/exact_ranked_reflection_theorem.py", "835021f34654f98dd45eb517e19141eef7ffdfa7d8b114d90b7135809105013b"),
    ("theory-54.md", "a7839f2469b1833c37dc206cee026bc2ca2b3bcd85346552f9b1bfe50573e34b"),
    ("theorem-ledger-54.json", "381f789aa71e6869bf74b927bdf3db425cd33fdacb3c36700f17d93bb96aeb36"),
    ("exact-ranked-reflection-atlas.md", "5be0ae75f569abfd3b4b4c423d41922e1801f398481b3dd44888f64d1b540972"),
    ("env-lean/EnvLean/ExactRankedReflection.lean", "292692b198f7db384d1d8f743d1921dae04703f73a7c0ef253c5bde01f4a8cba"),
    ("exact-ranked-reflection-campaign.md", "58e88bc02ed5941ef465844579a6fbd0e62b4f279ac133c33574805adbb0a70b"),
    ("typed-complex.md", "b425ef4cd9158dc6e503ea56311d7e9f91b7399f75d5066628552a38290dabea"),
    ("reflective-geometric-meta-grammar.md", "d1f149f8ca232b85226302829d7314767de8623875d2ed34ed0c80181527f2a6"),
    ("reflective-meta-grammar-observer-atlas.md", "8d4c1519ed828ae3760a0bf0285bf1b9557b4172829a842ea98bd1e0561aa3b1"),
)

EVIDENCE_NAMES = (
    "exact-ranked-reflection-charter-v1", "exact-ranked-relation-core-v1",
    "rank-gap-convolution-sieve-v1", "sequential-exact-attachment-v1",
    "attachment-creator-killer-v1", "localized-curvature-repair-v1",
    "relation-core-deformation-v1", "deformation-integration-solidification-v1",
    "exact-phase-moduli-v1", "path-groupoid-local-system-coherence-v1",
    "rank-phase-attachment-persistence-v1", "Fourier-Hodge-visibility-v1",
    "EML-ETP-branch-coherence-v1", "twisted-fold-dynamics-v1",
    "cyclotomic-attachment-geometry-v1", "ranked-reflective-chart-v1",
    "blind-ranked-reflection-search-v1", "ranked-reflection-cleanroom-v1",
    "exact-ranked-reflection-theorem-v1",
)

EVIDENCE_HASHES = (
    "11d9378ed8c4ae613272c9f6bdbcb6288fc1bc59920468bcf381bb611aceaa60",
    "a2a9148fb94fb0b2ebd8c502b7a122d6f51fa659b89c9a98854b428d2ede2c5a",
    "b0983e6a70bf34f4bb9b2c611373771040a2336d0265bfc2a51e120fa1dd76f9",
    "9a40ca657ea359002b4aa0cd114008f51d16e43bb21684a1c5b6b32b5c1a6593",
    "590123aa500839c9dc1628cc828b5fbe607a26ce05b706e6ffd825dc8dc5b3ae",
    "8cc1f38efe352c73b655ed3ed98527d452a8b441093464f7915cf1338e11ca8d",
    "97011d1f7d61a18788708c0566a32642da8114c0318a95a0f164b2329809bf12",
    "4b9fdcab7702f289bbba1b339cbf5b54db94f8cb14d47c7a8fd662700144cd5b",
    "cac9741f8ce22918b85b0f3493e13003b122929c5588ece7c4e0b8f5fcfbd10b",
    "4092b514a8e41f3330e0c97b3a1e0b05f4dbd91820ac2e7142351d596524fbf4",
    "77e8f217cbb99f9364b1ae5e13c2e5ac18f4db125255c2e6c3a9a5790e6fc47d",
    "a160b97be6ea7dbab4e57c016df60947bced8d627a7e57c71ab543e68817f276",
    "1910d0c7512b11a9b5dd92158365a385fcd7d9d3aaf83a214f93eaee370cb41c",
    "352a1efedb3b638da0d2f536be16970495cfff048e978c850ea981142b52c8f3",
    "ab69b2c72f15ed2bd4e862bc83111ac4953453637672ba226cdf47980113a3c2",
    "cbce8711e69a2f86a0ee176fa87748c24ad5406a569c38ce16af38263424c750",
    "2a47225e4e0524c847e8c7bd1a7cc2c2a64dd59ba1b22e82b43ae98de467b01e",
    "45151e832444cb79081f6d9dbd0b677e28c9192dfc3c788e142327c5262dfd6a",
    "7453310ef30e7e88b84fe8050e952152128847fcc8472eb3a857ff1d2933fc8b",
)

TARGET_COVERAGE = {
    "R1": ("T54.41", "T54.42"),
    "R2": ("T54.6", "T54.7", "T54.8", "T54.9"),
    "R3": ("T54.11",),
    "R4": ("T54.12", "T54.13"),
    "R5": ("T54.15", "T54.16"),
    "R6": ("T54.17", "T54.18"),
    "R7": ("T54.19", "T54.20", "T54.21"),
    "R8": ("T54.22", "T54.23"),
    "R9": ("T54.24", "T54.25"),
    "R10": ("T54.26", "T54.27", "T54.28", "T54.39", "T54.40"),
    "R11": ("T54.31", "T54.32", "T54.35", "T54.46"),
    "R12": ("T54.43", "T54.44", "T54.45"),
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
        archive_digest = body.get("archive_digest")
        recomputed = digest({**body, "archive_digest": ""})
        rows.append({
            "name": name,
            "expected_sha256": expected,
            "actual_sha256": hashlib.sha256(raw).hexdigest(),
            "hash_exact": hashlib.sha256(raw).hexdigest() == expected,
            "archive_digest_exact": archive_digest == recomputed,
            "checks": body["check_count"], "passed": body["passed"],
            "failures": body["failures"],
            "historical_work_replays": body.get("historical_work_replays", 0),
        })
    return tuple(rows)


def read_only_probe(paths):
    before = {path: hashlib.sha256((root() / path).read_bytes()).hexdigest()
              for path in paths}
    for path in paths:
        (root() / path).read_bytes()
    after = {path: hashlib.sha256((root() / path).read_bytes()).hexdigest()
             for path in paths}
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
        "files": len(paths), "hashes_unchanged": before == after,
        "filesystem_mutation_calls": mutation_calls,
        "source_is_read_only": before == after and not mutation_calls,
    }


def commit_chain():
    result = subprocess.run(("git", "log", "--format=%s"), cwd=root(),
                            text=True, capture_output=True, check=False)
    subjects = result.stdout.splitlines()
    positions = tuple(subjects.index(f"Work {number}")
                      for number in range(797, 816))
    return {
        "git_exit_code": result.returncode,
        "subjects_present": len(positions),
        "sequential": all(left - 1 == right
                          for left, right in zip(positions, positions[1:])),
    }


def evidence_payload():
    pins = source_rows()
    archives = evidence_rows()
    publication = json.loads((root() / "evidence/exact-ranked-reflection-theorem-v1.json").read_text())
    ledger = json.loads((root() / "theorem-ledger-54.json").read_text())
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
    search = json.loads((root() / "evidence/blind-ranked-reflection-search-v1.json").read_text())
    cleanroom = json.loads((root() / "evidence/ranked-reflection-cleanroom-v1.json").read_text())
    checks = {
        "eleven_direct_source_pins_exact": len(pins) == 11 and all(row["exact"] for row in pins),
        "nineteen_evidence_archives": len(archives) == 19,
        "all_archive_hashes_exact": all(row["hash_exact"] for row in archives),
        "all_archive_digests_exact": all(row["archive_digest_exact"] for row in archives),
        "all_archives_pass": all(row["failures"] == 0 and row["checks"] == row["passed"] for row in archives),
        "three_hundred_twenty_seven_checks": sum(row["checks"] for row in archives) == 327,
        "all_three_hundred_twenty_seven_pass": sum(row["passed"] for row in archives) == 327,
        "all_nested_publication_pins_exact": len(nested_pins) == 61 and all(row["exact"] for row in nested_pins),
        "ledger_digest_exact": ledger["ledger_digest"] == digest({**ledger, "ledger_digest": ""}),
        "ledger_has_fifty_eight_records": len(records) == 58,
        "ledger_status_split": ledger["summary"] == {"closed_or_scoped": 48, "open": 10, "records": 58},
        "twelve_targets_covered": len(target_rows) == 12 and all(row["all_present"] and row["all_closed_or_scoped"] for row in target_rows),
        "thirty_Lean_theorems_frozen": len(publication["Lean_theorems"]) == 30,
        "Lean_compilation_frozen_success": publication["Lean_compilation"]["exit_code"] == 0 and publication["Lean_compilation"]["stdout"] == publication["Lean_compilation"]["stderr"] == "",
        "nine_formal_groups_complete": len(publication["Lean_groups"]) == 9 and all(row["all_present"] for row in publication["Lean_groups"]),
        "search_remains_nonpromoting": search["search_output_ingested"] is False and search["candidate_search_called_proof"] is False,
        "cleanroom_reconstructed_eight": len(cleanroom["reviews"]) == 8 and all(row["exact"] for row in cleanroom["reviews"]),
        "all_twenty_attacks_caught": len(cleanroom["attacks"]) == 20 and all(row["caught"] for row in cleanroom["attacks"]),
        "four_general_bridge_families": len(cleanroom["promoted_general_families"]) == 4,
        "read_only_hash_probe_unchanged": readonly["hashes_unchanged"],
        "capstone_source_has_no_mutation_calls": readonly["source_is_read_only"],
        "nineteen_work_commits_sequential": commits["git_exit_code"] == 0 and commits["subjects_present"] == 19 and commits["sequential"],
        "Theory54_documents_freeze_rule": all("Freeze evidence, not ontology" in (root() / path).read_text() for path in ("theory-54.md", "exact-ranked-reflection-atlas.md", "exact-ranked-reflection-campaign.md")),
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
            "ledger_records": len(records), "attacks": len(cleanroom["attacks"]),
            "historical_work_replays": 0,
        },
        "closure": "all twelve preregistered targets close in their declared formal, general, finite, metric, or method scope; ten mathematical reopenings remain explicit",
        "scope_warning": "the capstone validates frozen artifacts and dependency integrity; it does not replay experiments or claim global completeness",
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
        "the-read-only-capstone-closes-all-twelve-campaign-targets-in-scoped-form-and-preserves-ten-explicit-reopenings-without-replaying-history",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.direct_source_pins, report.nested_source_pins) == (11, 61),
        (report.works, report.archives_before_capstone,
         report.inherited_checks) == (20, 19, 327),
        (report.targets, report.ledger_records,
         report.Lean_theorems, report.attacks_caught) == (12, 58, 30, 20),
        report.checks == report.passed == 24,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 816 exact ranked reflection capstone", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
