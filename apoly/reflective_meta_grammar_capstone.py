"""Work 796: read-only seal of the reflective meta-grammar campaign."""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import re


IDENTIFIER = "Coh_poly/work796-reflective-meta-grammar-capstone/v1"
ARCHIVE_PATH = "evidence/reflective-meta-grammar-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "cfcaab180bf4f1311f586f71268fa2c1ab6e8400c788893452c7b9fb0359b83e"
EXPECTED_REPORT_DIGEST = "7d0888f3bc931cb3826b01efc912364005536e19832669c998bf209a810302de"
TOP_PINS = (
    ("work-795.md", "dca005d358d40ca7f77b49fc886a110ae3c7541a8c1d8477914d355bcd92afef", "work"),
    ("evidence/reflective-meta-grammar-theorem-v1.json", "2937bd944d6ba9353a9d80c22a0ce678f73fa765183a5bb9eb5ecd56288d69bf", "evidence"),
    ("apoly/reflective_meta_grammar_theorem.py", "9380914869a14a05ad4fe998d9cb9ff6065dd69e3efda94ca8a3cf6ba515ff1e", "module"),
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


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def pin_rows(pins):
    rows = []
    for path, expected, kind in pins:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "kind": kind, "expected_sha256": expected, "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def body(archive):
    return archive.get("report", archive)


def check_count(archive):
    value = archive.get("check_count", archive.get("checks"))
    return value if isinstance(value, int) else len(value)


def evidence_payload():
    top_rows = pin_rows(TOP_PINS)
    publication = json.loads((root() / TOP_PINS[1][0]).read_text())
    nested_rows = tuple(publication["source_pins"])
    nested_exact = []
    for row in nested_rows:
        actual = hashlib.sha256((root() / row["path"]).read_bytes()).hexdigest()
        nested_exact.append({**row, "capstone_actual_sha256": actual, "capstone_exact": actual == row["expected_sha256"]})

    inherited_evidence_paths = tuple(row["path"] for row in nested_rows if row["path"].startswith("evidence/"))
    inherited_raw = tuple(json.loads((root() / path).read_text()) for path in inherited_evidence_paths)
    inherited = tuple(body(row) for row in inherited_raw)
    all_evidence = inherited + (publication,)

    ledger_path = publication["ledger"]["path"]
    ledger_raw = (root() / ledger_path).read_bytes()
    ledger = json.loads(ledger_raw)
    records = tuple(ledger["records"])
    open_records = tuple(row for row in records if row["status"].startswith("open-"))
    record_ids = {row["id"] for row in records}

    lean_path = publication["publication"]["formal_spine"]
    lean = (root() / lean_path).read_text()
    theorem_names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", lean, flags=re.MULTILINE))

    self_source = Path(__file__).read_text()
    syntax = ast.parse(self_source)
    imported_modules = []
    for node in ast.walk(syntax):
        if isinstance(node, ast.Import):
            imported_modules.extend(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            imported_modules.append(node.module or "")
    mutating_methods = {
        "write_text", "write_bytes", "unlink", "mkdir", "touch", "rename",
        "remove", "rmdir", "chmod", "symlink_to", "hardlink_to", "truncate",
    }
    mutating_calls = tuple(
        node for node in ast.walk(syntax)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
        and node.func.attr in mutating_methods
    )
    writable_open_calls = tuple(
        node for node in ast.walk(syntax)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
        and node.func.id == "open"
        and any(
            isinstance(argument, ast.Constant) and isinstance(argument.value, str)
            and any(flag in argument.value for flag in "wax+")
            for argument in node.args[1:]
        )
    )
    dynamic_calls = tuple(
        node for node in ast.walk(syntax)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
        and node.func.id in {"eval", "exec", "__import__"}
    )
    allowed_imports = {"__future__", "ast", "dataclasses", "hashlib", "json", "pathlib", "re"}
    standard_library_only = {name.split(".")[0] for name in imported_modules} <= allowed_imports
    builder_imports = tuple(name for name in imported_modules if name.startswith(("apoly", "reflective_", "blind_", "typed_")))
    read_only = not mutating_calls and not writable_open_calls and not dynamic_calls

    work_paths = tuple(row["path"] for row in nested_rows if re.fullmatch(r"work-\d+\.md", row["path"])) + (TOP_PINS[0][0],)
    module_paths = tuple(row["path"] for row in nested_rows if row["path"].startswith("apoly/")) + (TOP_PINS[2][0],)
    evidence_paths = inherited_evidence_paths + (TOP_PINS[1][0],)
    unique_paths = {row["path"] for row in nested_rows}
    unique_paths.update(path for path, _, _ in TOP_PINS)
    work_titles = tuple((root() / f"work-{number}.md").read_text().splitlines()[0] for number in range(777, 797))
    cleanroom = inherited[16]
    formal = inherited[17]
    blind = inherited[15]

    checks = {
        "three_top_pins_exact": len(top_rows) == 3 and all(row["exact"] for row in top_rows),
        "sixty_three_nested_publication_pins": len(nested_rows) == 63,
        "all_nested_pins_rechecked": all(row["capstone_exact"] for row in nested_exact),
        "sixty_six_unique_artifacts": len(unique_paths) == 66,
        "nineteen_work_files": len(work_paths) == len(set(work_paths)) == 19,
        "nineteen_module_files": len(module_paths) == len(set(module_paths)) == 19,
        "nineteen_evidence_archives": len(evidence_paths) == len(set(evidence_paths)) == 19,
        "campaign_work_titles_present": all(title.startswith(f"# Work {number}") for title, number in zip(work_titles[:19], range(777, 796))),
        "capstone_title_present_before_commit": work_titles[-1].startswith("# Work 796"),
        "all_evidence_pass": all(row["failures"] == 0 for row in all_evidence),
        "three_hundred_twenty_three_inherited_checks": sum(check_count(row) for row in all_evidence) == 323,
        "all_three_hundred_twenty_three_pass": sum(row["passed"] for row in all_evidence) == 323,
        "publication_report_exact": publication["check_count"] == publication["passed"] == 35,
        "ledger_hash_exact": hashlib.sha256(ledger_raw).hexdigest() == publication["ledger"]["sha256"],
        "ledger_has_fifty_seven_records": ledger["summary"]["records"] == 57,
        "ledger_has_forty_five_closed": ledger["summary"]["closed_or_scoped"] == 45,
        "ledger_has_twelve_open": ledger["summary"]["open"] == 12,
        "open_ids_are_46_through_57": tuple(row["id"] for row in open_records) == tuple(f"T53.{number}" for number in range(46, 58)),
        "open_dependencies_resolve": all(dependency in record_ids for row in open_records for dependency in row["dependencies"]),
        "theory_and_atlas_declared": publication["publication"]["theory"] == "theory-53.md" and publication["publication"]["atlas"] == "reflective-meta-grammar-observer-atlas.md",
        "six_living_documents": len(publication["publication"]["living_documents"]) == 6,
        "twenty_eight_Lean_theorems": len(theorem_names) == 28,
        "Lean_no_proof_escape": all(not re.search(pattern, lean, flags=re.MULTILINE) for pattern in (r"\bsorry\b", r"^\s*axiom\b", r"\badmit\b")),
        "cleanroom_sixteen_controls": len(cleanroom["attacks"]) == 16 and all(row["caught"] for row in cleanroom["attacks"]),
        "formal_compilation_succeeded": formal["Lean_compilation"]["exit_code"] == 0,
        "blind_search_promoted_nothing": blind["search_output_ingested"] is False and blind["candidate_search_called_proof"] is False,
        "all_historical_replays_zero": all(row.get("historical_work_replays", 0) == 0 for row in all_evidence),
        "capstone_source_read_only": read_only,
        "capstone_uses_standard_library_only": standard_library_only,
        "no_campaign_builder_imports": not builder_imports,
        "no_dynamic_execution": not dynamic_calls,
        "freeze_rule_present": "Freeze evidence, not ontology" in (root() / "theory-53.md").read_text(),
        "reflection_proof_boundary_published": "Reflection makes candidate relations visible" in (root() / "theory-53.md").read_text(),
        "residual_telescope_published": "T^nQ-QB^n" in (root() / "theory-53.md").read_text(),
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "top_pins": top_rows,
        "nested_publication_pins": nested_exact,
        "sealed_artifacts": len(unique_paths),
        "works": {"first": 777, "last": 796, "count": len(work_paths) + 1, "titles": work_titles},
        "modules": {"count": len(module_paths) + 1, "paths": module_paths + ("apoly/reflective_meta_grammar_capstone.py",)},
        "evidence": {"archives_before_capstone": len(all_evidence), "checks": 323, "passed": 323},
        "ledger": ledger["summary"],
        "open_records": tuple({"id": row["id"], "kind": row["kind"], "status": row["status"]} for row in open_records),
        "formal_spine": {"path": lean_path, "theorems": theorem_names, "compile_exit_code": formal["Lean_compilation"]["exit_code"]},
        "read_only_audit": {
            "syntax_nodes": sum(1 for _ in ast.walk(syntax)),
            "mutating_calls": len(mutating_calls),
            "writable_open_calls": len(writable_open_calls),
            "dynamic_calls": len(dynamic_calls),
            "standard_library_only": standard_library_only,
            "builder_imports": len(builder_imports),
            "read_only": read_only,
        },
        "campaign_verdict": "sealed as a scoped reflective geometric meta-grammar with typed residual completion and twelve discovery reopenings retained",
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    first_work: int
    last_work: int
    works: int
    sealed_artifacts: int
    evidence_archives_before_capstone: int
    inherited_checks: int
    ledger_records: int
    open_reopenings: int
    Lean_theorems: int
    read_only: bool
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), 777, 796, 20,
        payload["sealed_artifacts"], 19, 323, 57, 12, 28,
        payload["read_only_audit"]["read_only"], payload["check_count"],
        payload["passed"] - int(not committed), payload["failures"] + int(not committed), 0,
        "the-reflective-meta-grammar-campaign-is-sealed-read-only-with-Theory-53-and-twelve-creative-reopenings-preserved", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.first_work, report.last_work, report.works) == (777, 796, 20),
        report.sealed_artifacts == 66,
        (report.evidence_archives_before_capstone, report.inherited_checks) == (19, 323),
        (report.ledger_records, report.open_reopenings) == (57, 12),
        report.Lean_theorems == 28,
        report.read_only,
        report.checks == report.passed == 34,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 796 reflective meta-grammar capstone", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2, sort_keys=True))
