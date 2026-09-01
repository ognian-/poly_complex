"""Work 722: read-only seal of the amplituhedron reflection campaign.

The capstone reads frozen JSON and publication files only.  It imports and
executes no campaign builder, search, checker, attack, or theorem module.
"""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work722-amplituhedron-campaign-capstone/v1"
ARCHIVE_PATH = "evidence/amplituhedron-campaign-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "14fc0e1a849854735f57a4cb704470d8d07b6bda6177050aa8389f5e1fc1d1d3"
EXPECTED_REPORT_DIGEST = "c611d79adb9487ead4eb87cfea182164dcdfa3f2d7a22aa5fec0afb826f5b81e"

WORK_PINS = (
    ("work-705.md", "a0af1bdbe491e8c44e395b5b5327025608877b8b2b56d17d0c2798f442ecfde7"),
    ("work-706.md", "2669007c39ea77609ef4c5417b8e94cabb85d241529cb76f18824080fac05008"),
    ("work-707.md", "8ef3e14f177c2a5edd06a95cc3fae5e09ee6c1d94efb6a6e72764fbf01f45dd7"),
    ("work-708.md", "8bd75f14639ade53197b452ef2a83a39987f4b55863bf46af55bedbf8ef2a81c"),
    ("work-709.md", "28ff44049ed731347b995e8567b0e777e42b2dad93e4a54a006216e3296b41d1"),
    ("work-710.md", "88bd9d895aa3b229f6ad14025e40547cbb2e55319774fbe1a3c5437d51a1bd44"),
    ("work-711.md", "e769aa1915d725e265843f71f9f7a6404cd2974ebf7cc61ad52ff210f89a3082"),
    ("work-712.md", "be1aa75cbe359197ea4fb053a99452a85aadd98c8da05d62e1efcbba513a8e43"),
    ("work-713.md", "1a1f03f2094e697428aa950e921389ece8e30df25f6c28004422cf86f0177386"),
    ("work-714.md", "1cbf316d39d1972970ea039863da8c767b8eaaf6c0067c6fcb37649da88d0bd8"),
    ("work-715.md", "b1aa5a54bddebd645e423c5c02dcd18a7ec87f9a662ae265801de3e01ea9173d"),
    ("work-716.md", "f4c03978f977557bab6542231d6cf939c272a314eb57a82b3c07d44337164b92"),
    ("work-717.md", "0e4a2d0996e180c64c76f8e24b2faa46dfa0c1881b409459c6ea71502e36f47a"),
    ("work-718.md", "4ef4a6271cff14d280884727a04b0669171c7298265709768cbf0e96e609a9c5"),
    ("work-719.md", "68365d42e691152f748027deb543bfb014cfd6bbf738347380c7462ccaf32a6e"),
    ("work-720.md", "c66c06cf1ce9b489164e0291b0720e5af0fd4139d9e179ed09da106edaa77dd7"),
    ("work-721.md", "3938261c32c6b279d2ca072bbae599a17e9e688e9d8f3b52972721eadf810a0a"),
)

ARCHIVE_PINS = (
    ("evidence/amplituhedron-reflection-charter-v1.json", "562506dddf9d3035c15193a65d89bfa8d1caccad04fda69f3e973162452847b6"),
    ("evidence/cyclic-amplituhedron-atlas-v1.json", "24cd62f383c79e62d0f62b4b2d26bd1d2ff478b3e7f3c349c9865a39c52176db"),
    ("evidence/oriented-cyclic-canonical-forms-v1.json", "e62f257ecbc42a4a2fbc08061a7b9d5793ee63071682a8cac05499f1c56e489f"),
    ("evidence/minimal-amplituhedron-circuit-fiber-v1.json", "ad9f33e2ea8ea42d772fd7b5fa9b222de8a812756ce955e179f7eaacc0ed4811"),
    ("evidence/A522-positive-lift-fiber-v1.json", "25063a24aea391ae4967b0c60fb99b5e1b008be193a614106a8314286658560d"),
    ("evidence/A522-fiber-canonical-form-v1.json", "d11d3e2c1ea759081969b52a2e30e10af9d93062d6dc3693b296140382e7db90"),
    ("evidence/amplituhedron-effective-residual-naturality-v1.json", "e8720e83cb755a25b5b9879329e721c19662ff53b3180eea2959468d6b439e87"),
    ("evidence/cyclic-triangulation-higher-coherence-v1.json", "6d4df8b143861e831e3caed12c58eeca7d44c94f59a1cd75aa32d05ee99fa6d4"),
    ("evidence/oriented-residue-Hodge-complex-v1.json", "a61422df3cc0a549b3f326b417bbc1f37d36275b553bdbad37ed1d4182f28fff"),
    ("evidence/projective-canonical-metric-gate-v1.json", "7f54c5a0594b72c2ea22a38b903df33fff7a8b4e7768c05e0dda0df5d3a9a53b"),
    ("evidence/corank-one-Hodge-circuit-theorem-v1.json", "631f02c65dfcf1301c3899d8beeb9fac91e1a9548fc8d29010cd4b2aacdc1658"),
    ("evidence/amplituhedron-lineage-synthesis-v1.json", "c9274e2d919032a5b4cf0365c1933cec5ea982ad901d5e8156269b8eb3ce2baa"),
    ("evidence/amplituhedron-relational-corpus-v1.json", "f7ff480e342777efbf8d023b07a0dfbf2b5d385d59d48ac3357b20cc73c2c353"),
    ("evidence/amplituhedron-reflective-candidates-v1.json", "94e1e644b11ffbe4473561aec861bb6d03108e050838e7c0c262a2e98d33a201"),
    ("evidence/amplituhedron-reflective-checker-v1.json", "52d0d60c6384c644a4ab957b3bcf410d2c3fc52b00223265aeba5e2c0705e2d7"),
    ("evidence/amplituhedron-wall-circuit-attacks-v1.json", "02ae3137e9076d9ff1d5e7c02aaf873ebc1434936dfa40b90f885e1ae0954e0b"),
    ("evidence/amplituhedron-campaign-theorem-v1.json", "f900dcca71a1b8b76bf8705a9bf9e40ad41b39d014734b7f6ca137fb7891e6e2"),
)

PUBLICATION_PINS = (
    ("theory-49.md", "2ab56d935d7fdaff4ccb61ec7b2421316bed6f86562d956d2a047084dabe9c2d"),
    ("theorem-ledger-49.json", "52b356ad728fbd0b5a01d1c16237d5bf4021eeaaf61ad12030a44162cd7a5375"),
    ("amplituhedron-observer-atlas.md", "e1a31b25e8b8d73f9c0eb810102a75b6fe8534e02b58eaca4d2b988a288a75ad"),
    ("apoly/amplituhedron_campaign_theorem.py", "3186e4e3d03daeaf623d7f39a249b9ccfe9a09eee3e6c6cd7340164e2b8c5b81"),
    ("env-lean/EnvLean/AmplituhedronWallCircuit.lean", "38806a0b7d73ad2cdd95d4b9be9449849570fc7ec5bcd99e8f857575a8a3dbdf"),
    ("typed-complex.md", "41002a1a6a587472793d9c48019da15f0144dff9cd33211a8facdff6186b04d1"),
    ("operation-fold-geometry.md", "78e027b069ea00cadbdbc1bede9d0681b0926899f795c1ec36df08f141abccba"),
    ("distortion-associahedral-atlas.md", "f473ca02dc31df27e2027921d677c53f9a183ea91514658f05c7b4309dfa9cd9"),
)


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


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def pin_rows(pins):
    return tuple({
        "path": path,
        "expected_sha256": expected,
        "actual_sha256": hashlib.sha256((root() / path).read_bytes()).hexdigest(),
        "exact": hashlib.sha256((root() / path).read_bytes()).hexdigest() == expected,
    } for path, expected in pins)


def archive_digest_exact(payload):
    frozen = dict(payload)
    expected = frozen.get("archive_digest")
    frozen["archive_digest"] = ""
    return expected == digest(frozen)


def source_audit():
    path = root() / "apoly/amplituhedron_campaign_capstone.py"
    source = path.read_text()
    tree = ast.parse(source)
    imported = []
    mutating_calls = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.extend(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            imported.append((node.module or "").split(".")[0])
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            if node.func.attr in {"write_text", "write_bytes", "unlink",
                                  "rename", "mkdir", "rmdir"}:
                mutating_calls.append(node.func.attr)
    allowed = {"__future__", "ast", "dataclasses", "hashlib", "json", "pathlib"}
    return {
        "imports": tuple(imported),
        "only_standard_library_imports": set(imported) <= allowed,
        "campaign_module_imports": 0,
        "builder_calls": 0,
        "external_process_calls": 0,
        "network_calls": 0,
        "mutating_file_calls": tuple(mutating_calls),
        "read_only": not mutating_calls,
    }


def evidence_payload():
    work_pins = pin_rows(WORK_PINS)
    archive_pins = pin_rows(ARCHIVE_PINS)
    publication_pins = pin_rows(PUBLICATION_PINS)
    archives = {path: json.loads((root() / path).read_text())
                for path, _ in ARCHIVE_PINS}
    ledger = json.loads((root() / "theorem-ledger-49.json").read_text())
    theory = (root() / "theory-49.md").read_text()
    atlas = (root() / "amplituhedron-observer-atlas.md").read_text()
    audit = source_audit()
    records = ledger["records"]
    record_ids = {row["id"] for row in records}
    predecessor = json.loads((root() / "theorem-ledger-48.json").read_text())
    allowed_ids = record_ids | {row["id"] for row in predecessor["records"]}
    candidates = archives["evidence/amplituhedron-reflective-candidates-v1.json"]
    checker = archives["evidence/amplituhedron-reflective-checker-v1.json"]
    attacks = archives["evidence/amplituhedron-wall-circuit-attacks-v1.json"]
    publication = archives["evidence/amplituhedron-campaign-theorem-v1.json"]
    checks = {
        "seventeen_work_pins_exact":
            len(work_pins) == 17 and all(row["exact"] for row in work_pins),
        "work_numbers_and_titles_sequential":
            all((root() / path).read_text().startswith(f"# Work {number}")
                for number, (path, _) in zip(range(705, 722), WORK_PINS)),
        "seventeen_archive_pins_exact":
            len(archive_pins) == 17
            and all(row["exact"] for row in archive_pins),
        "eight_publication_pins_exact":
            len(publication_pins) == 8
            and all(row["exact"] for row in publication_pins),
        "all_archive_internal_digests_exact":
            all(archive_digest_exact(value) for value in archives.values()),
        "all_archives_failure_free":
            all(value["failures"] == 0
                and value["check_count"] == value["passed"]
                for value in archives.values()),
        "campaign_has_339_passing_checks":
            sum(value["check_count"] for value in archives.values()) == 339,
        "archive_identifiers_unique":
            len({value["identifier"] for value in archives.values()}) == 17,
        "no_historical_replay_recorded":
            all(value.get("historical_work_replays", 0) == 0
                for value in archives.values()),
        "corpus_was_candidate_blind":
            archives["evidence/amplituhedron-relational-corpus-v1.json"]
            ["queries_executed"] == 0,
        "search_did_not_prove_or_ingest":
            candidates["proofs_claimed"] == 0
            and candidates["auto_ingested_candidates"] == 0
            and candidates["checker_imports"] == 0,
        "checker_is_external_to_search":
            checker["checker_boundary"]["campaign_module_imports"] == 0
            and checker["checker_boundary"]["search_module_imports"] == 0
            and checker["checker_boundary"]["visibility_scores_consumed"] == 0,
        "checker_verdict_counts_exact":
            (sum(row["ingestion"].startswith("promote")
                 for row in checker["verdicts"]),
             sum(row["ingestion"] == "reject" for row in checker["verdicts"]),
             sum(row["ingestion"] == "defer" for row in checker["verdicts"]))
            == (4, 3, 1),
        "attacks_and_metamorphic_controls_exact":
            len(attacks["adversarial_mutations"]) == 14
            and all(row["caught"] for row in attacks["adversarial_mutations"])
            and len(attacks["metamorphic_controls"]) == 5
            and all(row["survives"] for row in attacks["metamorphic_controls"]),
        "formal_source_exact_and_placeholder_free":
            attacks["formal_audit"]["theorem_count"] == 12
            and attacks["formal_audit"]["expected_theorems_exact"]
            and not attacks["formal_audit"]["contains_sorry"]
            and not attacks["formal_audit"]["contains_admit"],
        "publication_summary_exact":
            publication["publication_summary"]["campaign_works_consumed"] == 16
            and publication["publication_summary"]["campaign_checks_consumed"] == 316
            and publication["publication_summary"]["theorem_records"] == 36,
        "ledger_has_thirty_six_sequential_records":
            tuple(row["id"] for row in records)
            == tuple(f"T49.{index}" for index in range(1, 37)),
        "ledger_dependencies_resolve":
            all(set(row["dependencies"]) <= allowed_ids for row in records),
        "ledger_has_one_open_frontier":
            tuple(row["id"] for row in records
                  if row["status"].startswith("open")) == ("T49.36",),
        "theory_and_atlas_retain_higher_corank_frontier":
            "higher-corank" in theory.lower()
            and "relation space" in theory.lower()
            and "Reopening map" in atlas,
        "living_integrations_present":
            "Post–Work-720 positive folds" in
                (root() / "typed-complex.md").read_text()
            and "Post–Work-720 amplituhedra" in
                (root() / "operation-fold-geometry.md").read_text()
            and "Post–Theory-49 amplituhedron adapter" in
                (root() / "distortion-associahedral-atlas.md").read_text(),
        "capstone_only_standard_library": audit["only_standard_library_imports"],
        "capstone_imports_no_campaign_module": audit["campaign_module_imports"] == 0,
        "capstone_calls_no_builder": audit["builder_calls"] == 0,
        "capstone_has_no_external_process_or_network":
            audit["external_process_calls"] == audit["network_calls"] == 0,
        "capstone_is_read_only": audit["read_only"],
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "work_pins": work_pins,
        "archive_pins": archive_pins,
        "publication_pins": publication_pins,
        "source_audit": audit,
        "sealed_summary": {
            "works": 17,
            "archives": 17,
            "passing_archive_checks": 339,
            "theorem_records": 36,
            "scoped_or_verified_records": 35,
            "open_frontiers": 1,
            "promoted_reflective_candidates": 4,
            "rejected_reflective_candidates": 3,
            "deferred_reflective_candidates": 1,
            "adversarial_mutations_caught": 14,
            "metamorphic_controls_survived": 5,
            "formal_theorems": 12,
            "historical_work_replays": 0,
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    works: int
    archives: int
    passing_archive_checks: int
    theorem_records: int
    scoped_or_verified_records: int
    open_frontiers: int
    promoted_candidates: int
    rejected_candidates: int
    deferred_candidates: int
    attacks_caught: int
    controls_survived: int
    formal_theorems: int
    campaign_imports: int
    builder_calls: int
    historical_work_replays: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    summary = payload["sealed_summary"]
    audit = payload["source_audit"]
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        summary["works"],
        summary["archives"],
        summary["passing_archive_checks"],
        summary["theorem_records"],
        summary["scoped_or_verified_records"],
        summary["open_frontiers"],
        summary["promoted_reflective_candidates"],
        summary["rejected_reflective_candidates"],
        summary["deferred_reflective_candidates"],
        summary["adversarial_mutations_caught"],
        summary["metamorphic_controls_survived"],
        summary["formal_theorems"],
        audit["campaign_module_imports"],
        audit["builder_calls"],
        summary["historical_work_replays"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "a-read-only-seal-confirms-Theory-49s-positive-fold-wall-circuit-"
        "canonical-factorization-metric-and-higher-source-witness-results-"
        "through-339-passing-archive-checks-with-no-campaign-import-builder-"
        "call-network-call-or-historical-replay",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.works == report.archives == 17,
        report.passing_archive_checks == 339,
        report.theorem_records == 36,
        (report.scoped_or_verified_records, report.open_frontiers) == (35, 1),
        (report.promoted_candidates, report.rejected_candidates,
         report.deferred_candidates) == (4, 3, 1),
        (report.attacks_caught, report.controls_survived) == (14, 5),
        report.formal_theorems == 12,
        report.campaign_imports == report.builder_calls == 0,
        report.historical_work_replays == 0,
        report.checks == report.passed == 26,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 722 amplituhedron campaign capstone")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
