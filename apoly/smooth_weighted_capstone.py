"""Work 776: read-only seal of the smooth weighted relation-chart campaign."""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import re


IDENTIFIER = "Coh_poly/work776-smooth-weighted-capstone/v1"
ARCHIVE_PATH = "evidence/smooth-weighted-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "bc44359b7f9f854f1e512a7b08d5d12b48b5f375d6e7a58d3267205e396a0204"
EXPECTED_REPORT_DIGEST = "2e69457bf5393678a47135eaab2135014fe7116b1e57b6a0c91cfe92e5999d04"

TOP_PINS = (
    ("work-775.md", "d7911ff1f7d397dcfe58e63da2f09efc218765dbb7b192077efb5e83d4c7c459", "work"),
    ("evidence/smooth-weighted-theorem-v1.json", "b5f6ce2b3f1425c1885155845eed03cd8f2cb6549a0db96843850707977b6df1", "evidence"),
    ("apoly/smooth_weighted_theorem.py", "823979aa642a7a6ed094e033c8584c974433f47810936c9b17955df2c28d14ba", "module"),
)


def root():
    return Path(__file__).resolve().parents[1]


def pin_rows(pins):
    rows = []
    for path, expected, kind in pins:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "kind": kind, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, tuple):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def evidence_payload():
    top_rows = pin_rows(TOP_PINS)
    publication = json.loads((root() / TOP_PINS[1][0]).read_text())
    nested_rows = tuple(publication["source_pins"])
    nested_exact = []
    for row in nested_rows:
        actual = hashlib.sha256((root() / row["path"]).read_bytes()).hexdigest()
        nested_exact.append({**row, "capstone_actual_sha256": actual,
                             "capstone_exact": actual == row["expected_sha256"]})

    inherited_evidence_paths = tuple(row["path"] for row in nested_rows
                                     if row["path"].startswith("evidence/"))
    inherited = tuple(json.loads((root() / path).read_text())
                      for path in inherited_evidence_paths)
    all_evidence = inherited + (publication,)
    ledger_path = publication["ledger"]["path"]
    ledger_raw = (root() / ledger_path).read_bytes()
    ledger = json.loads(ledger_raw)
    records = ledger["records"]
    open_records = tuple(row for row in records if row["status"].startswith("open-"))
    lean_path = publication["publication"]["formal_spine"]
    Lean = (root() / lean_path).read_text()
    theorem_names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", Lean,
                                     flags=re.MULTILINE))

    self_source = Path(__file__).read_text()
    syntax = ast.parse(self_source)
    imported_modules = []
    for node in ast.walk(syntax):
        if isinstance(node, ast.Import):
            imported_modules.extend(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            imported_modules.append(node.module or "")
    mutating_methods = {"write_text", "write_bytes", "unlink", "mkdir", "touch",
                        "rename", "remove", "rmdir", "chmod", "symlink_to",
                        "hardlink_to", "truncate"}
    mutating_calls = tuple(node for node in ast.walk(syntax)
                           if isinstance(node, ast.Call)
                           and isinstance(node.func, ast.Attribute)
                           and node.func.attr in mutating_methods)
    writable_open_calls = tuple(
        node for node in ast.walk(syntax)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
        and node.func.id == "open"
        and any(isinstance(argument, ast.Constant)
                and isinstance(argument.value, str)
                and any(flag in argument.value for flag in "wax+")
                for argument in node.args[1:]))
    dynamic_calls = tuple(node for node in ast.walk(syntax)
                          if isinstance(node, ast.Call)
                          and isinstance(node.func, ast.Name)
                          and node.func.id in {"eval", "exec", "__import__"})
    allowed_imports = {"__future__", "ast", "dataclasses", "hashlib", "json",
                       "pathlib", "re"}
    standard_library_only = {name.split(".")[0] for name in imported_modules} <= allowed_imports
    builder_imports = tuple(name for name in imported_modules
                            if name.startswith(("apoly", "smooth_weighted",
                                                "cross_lineage", "reflective_")))
    read_only = not mutating_calls and not writable_open_calls and not dynamic_calls

    work_paths = tuple(row["path"] for row in nested_rows
                       if re.fullmatch(r"work-\d+\.md", row["path"])) + (TOP_PINS[0][0],)
    module_paths = tuple(row["path"] for row in nested_rows
                         if row["path"].startswith("apoly/")) + (TOP_PINS[2][0],)
    evidence_paths = inherited_evidence_paths + (TOP_PINS[1][0],)
    unique_paths = {row["path"] for row in nested_rows}
    unique_paths.update(path for path, _, _ in TOP_PINS)
    work_titles = tuple((root() / f"work-{number}.md").read_text().splitlines()[0]
                        for number in range(758, 776))
    cleanroom = inherited[-2]
    formal = inherited[-1]
    checks = {
        "three_top_pins_exact": len(top_rows) == 3 and all(row["exact"] for row in top_rows),
        "fifty_nine_nested_publication_pins": len(nested_rows) == 59,
        "all_nested_pins_rechecked": all(row["capstone_exact"] for row in nested_exact),
        "sixty_two_unique_artifacts": len(unique_paths) == 62,
        "eighteen_work_files": len(work_paths) == 18 and len(set(work_paths)) == 18,
        "eighteen_module_files": len(module_paths) == 18 and len(set(module_paths)) == 18,
        "eighteen_evidence_archives": len(evidence_paths) == 18 and len(set(evidence_paths)) == 18,
        "work_titles_sequential": work_titles == tuple(f"# Work {number}" + {
            758: " — Smooth weighted relation-chart charter",
            759: " — Exact harmonic-Catalan parameter adapter",
            760: " — Weighted inside/outside two-jet algebra",
            761: " — Harmonic-Catalan chart benchmark",
            762: " — Finite generated diffeology and quotient plots",
            763: " — Plot sheaves and descent",
            764: " — D-topological shadow and homological comparison",
            765: " — Smooth folds and the Jacobian-kernel law",
            766: " — Metric gradients and adjoint residuals",
            767: " — Second jets, Hessians, and connection correction",
            768: " — Intrinsic ramification and the divisor gate",
            769: " — Associahedral connections and retained holonomy",
            770: " — The smooth weighted observer lattice",
            771: " — Candidate-blind homological visibility sieve",
            772: " — Typed transport groupoids across the lineages",
            773: " — Clean-room audit of the smooth weighted campaign",
            774: " — Lean spine for typed smooth transport",
            775: " — Theory 52 publication",
        }[number] for number in range(758, 776)),
        "all_evidence_pass": all(row["failures"] == 0 for row in all_evidence),
        "three_hundred_twenty_six_checks": sum(row["check_count"] for row in all_evidence) == 326,
        "all_three_hundred_twenty_six_pass": sum(row["passed"] for row in all_evidence) == 326,
        "publication_report_exact": publication["check_count"] == publication["passed"] == 35,
        "ledger_hash_exact": hashlib.sha256(ledger_raw).hexdigest() == publication["ledger"]["sha256"],
        "ledger_has_fifty_records": ledger["summary"]["records"] == 50,
        "ledger_has_thirty_eight_closed": ledger["summary"]["closed_or_scoped"] == 38,
        "ledger_has_twelve_open": ledger["summary"]["open"] == 12,
        "open_ids_are_39_through_50": tuple(row["id"] for row in open_records) == tuple(f"T52.{number}" for number in range(39, 51)),
        "open_dependencies_resolve": all(dependency in {row["id"] for row in records}
                                         for row in open_records for dependency in row["dependencies"]),
        "theory_and_atlas_declared": publication["publication"]["theory"] == "theory-52.md" and publication["publication"]["atlas"] == "smooth-weighted-chart-observer-atlas.md",
        "five_living_documents": len(publication["publication"]["living_documents"]) == 5,
        "twenty_three_Lean_theorems": len(theorem_names) == 23,
        "Lean_no_proof_escape": all(not re.search(pattern, Lean, flags=re.MULTILINE)
                                     for pattern in (r"\bsorry\b", r"^\s*axiom\b", r"\badmit\b")),
        "cleanroom_thirteen_controls": len(cleanroom["adversarial_controls"]) == 13 and all(row["detected"] for row in cleanroom["adversarial_controls"]),
        "formal_compilation_succeeded": formal["Lean_compilation"]["exit_code"] == 0,
        "reflection_promoted_nothing": inherited[-4]["promoted_candidates"] == [],
        "all_historical_replays_zero": all(row.get("historical_work_replays") == 0 for row in all_evidence),
        "capstone_source_read_only": read_only,
        "capstone_uses_standard_library_only": standard_library_only,
        "no_campaign_builder_imports": not builder_imports,
        "no_dynamic_execution": not dynamic_calls,
        "freeze_rule_present": "Freeze evidence, not ontology" in (root() / "theory-52.md").read_text(),
        "typed_path_groupoid_published": "path-groupoid representation must stay typed" in (root() / "theory-52.md").read_text(),
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "top_pins": top_rows,
        "nested_publication_pins": nested_exact,
        "sealed_artifacts": len(unique_paths),
        "works": {"first": 758, "last": 775, "count": len(work_paths),
                  "titles": work_titles},
        "modules": {"count": len(module_paths), "paths": module_paths},
        "evidence": {"archives": len(all_evidence), "checks": 326, "passed": 326},
        "ledger": ledger["summary"],
        "open_records": tuple({"id": row["id"], "kind": row["kind"],
                               "status": row["status"]} for row in open_records),
        "formal_spine": {"path": lean_path, "theorems": theorem_names,
                         "compile_exit_code": formal["Lean_compilation"]["exit_code"]},
        "read_only_audit": {
            "syntax_nodes": sum(1 for _ in ast.walk(syntax)),
            "mutating_calls": len(mutating_calls),
            "writable_open_calls": len(writable_open_calls),
            "dynamic_calls": len(dynamic_calls),
            "standard_library_only": standard_library_only,
            "builder_imports": len(builder_imports),
            "read_only": read_only,
        },
        "campaign_verdict": "sealed as a scoped observer-lattice and typed-transport theorem with twelve discovery reopenings retained",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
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
    evidence_archives: int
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
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        758, 775, 18, payload["sealed_artifacts"], 18, 326, 50, 12, 23,
        payload["read_only_audit"]["read_only"], payload["check_count"],
        payload["passed"], payload["failures"] + int(not committed), 0,
        "the-smooth-weighted-campaign-is-sealed-read-only-with-Theory-52-and-twelve-creative-reopenings-preserved", ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.first_work, report.last_work, report.works) == (758, 775, 18),
        report.sealed_artifacts == 62,
        (report.evidence_archives, report.inherited_checks) == (18, 326),
        (report.ledger_records, report.open_reopenings) == (50, 12),
        report.Lean_theorems == 23,
        report.read_only,
        report.checks == report.passed == 32,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 776 smooth weighted capstone")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
