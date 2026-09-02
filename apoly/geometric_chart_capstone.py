"""Work 757: read-only seal of the geometric inside/outside chart campaign."""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass, replace
import hashlib
import json
import re
from pathlib import Path


IDENTIFIER = "Coh_poly/work757-geometric-chart-capstone/v1"
ARCHIVE_PATH = "evidence/geometric-chart-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8000565fcd64ac63820668102698e26f55972b594b9a4584c372519ffa876f34"
EXPECTED_REPORT_DIGEST = "ef494def76a4894f391a7dd6ae6fd75b7d3e414a433d09b27a47fe0201c1722a"

TOP_PINS = (
    ("work-756.md", "999259a326189ec42d5ae027820afb5858760c78bb780400da2b72d322408527"),
    ("evidence/geometric-chart-theorem-v1.json", "20e537252003749f1ebfa25f8f123ce25ceef540cc50152d576c609f577379c2"),
)

MODULE_PINS = (
    ("apoly/geometric_chart_charter.py", "d690227c8b9680a0bb9de06410502a664f2e526a30ab2f1b570e396897c2cdf7"),
    ("apoly/private_phantom_exactification.py", "4e9edf1fa2e7797531cd6013581e9b18a6ceb68216e1d9033e829409574416b5"),
    ("apoly/shared_phantom_obstruction.py", "a0f76bddb56eb75ddc3c8c6a02a8afff209ee00643b562091ac903a32dc79cf8"),
    ("apoly/geometric_realization_gates.py", "dc84024113c36de50ff1fa0373005f677e5f522aa4b1838ce3d8b3d4f48fb688"),
    ("apoly/geometric_chart.py", "b104bf785b2b5228a7e5440909ce30ee39ba1c33bfe5875a53c551dacfe088c4"),
    ("apoly/geometric_chart_contexts.py", "82ed7c21f87d5a9c1477735401169577ecd6e6a28777f92c2a485839a4cd8c64"),
    ("apoly/global_relation_chart_grammar.py", "ab5859805ddb74bb824ca13e801db60dfc6a7f7326e8a5c072035ce8184c8007"),
    ("apoly/geometric_chart_recognition.py", "7fd9a83b8e088534ebd82d62b02303f4b0fa032a82d3d683e95409ee0b4017d3"),
    ("apoly/packed_polygon_chart.py", "7c587666407183f19e700f3adb76c3dedf9613d29d95549ac5eda6381c87dad9"),
    ("apoly/polygon_coherence_chart.py", "dd20fb8d42baab6b00797dd589dcd7c3f692a519bc9edf428b9bdf60820abd32"),
    ("apoly/chart_metric_cost.py", "20a095fb419f48652f63ae75d15fc1774c077b76a4153f44f55069f68d21a1a9"),
    ("apoly/relative_koszul_chart.py", "a8e4a9f99007130902785e2129162b16a1b8baa601f00b282a49001b2201881d"),
    ("apoly/nonlinear_positive_chart.py", "9f43e07e08db3ff35f76c0a9dadf6183ecd4aef2c3dcf6854e295d2cdf79c19b"),
    ("apoly/guarded_analytic_chart.py", "1a51d0fc4a38311791cc1bc4c9ce1c9ad03e4f74eaa25f8cb9ddf3450eff0519"),
    ("apoly/geometric_chart_blind_corpus.py", "cc1ef976643a041bca33ecb4730f3b022ed93ef8332711c1a7a1d680b1d424a3"),
    ("apoly/geometric_chart_reflection.py", "987707295288a95a727176c2d3b0251a690cb9bc3cccb5f0618ac38207433592"),
    ("apoly/geometric_chart_independent_checker.py", "c90a339d6d1c9f94baf69b036ed170bb3ccefae1fde9343b3972fd28043dc7d7"),
    ("apoly/geometric_chart_theorem.py", "a13bb09aa17574c4d66fb6ae13f6e71db189f069c99ccb74a6bacaa56e731241"),
)


def root():
    return Path(__file__).resolve().parents[1]


def pin_rows(pins):
    rows = []
    for path, expected in pins:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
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
    module_rows = pin_rows(MODULE_PINS)
    publication = json.loads((root() / TOP_PINS[1][0]).read_text())
    nested_rows = tuple(publication["source_pins"])
    nested_exact = []
    for row in nested_rows:
        actual = hashlib.sha256((root() / row["path"]).read_bytes()).hexdigest()
        nested_exact.append({**row, "capstone_actual_sha256": actual,
                             "capstone_exact": actual == row["expected_sha256"]})

    evidence_paths = tuple(row["path"] for row in nested_rows
                           if row["path"].startswith("evidence/"))
    inherited = tuple(json.loads((root() / path).read_text())
                      for path in evidence_paths)
    all_evidence = inherited + (publication,)
    ledger = json.loads((root() / publication["ledger"]["path"]).read_text())
    records = ledger["records"]
    open_records = tuple(row for row in records
                         if row["status"].startswith("open-"))
    lean_path = publication["publication"]["formal_spine"]
    lean = (root() / lean_path).read_text()
    theorem_names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", lean,
                                     flags=re.MULTILINE))
    self_source = Path(__file__).read_text()
    syntax = ast.parse(self_source)
    imported_modules = tuple(
        node.module if isinstance(node, ast.ImportFrom) else alias.name
        for node in ast.walk(syntax)
        if isinstance(node, (ast.Import, ast.ImportFrom))
        for alias in (node.names if isinstance(node, ast.Import) else (node.names[0],))
    )
    mutating_methods = {"write_text", "write_bytes", "unlink", "mkdir",
                        "touch", "rename", "remove", "rmdir"}
    mutating_calls = tuple(
        node for node in ast.walk(syntax)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr in mutating_methods
    )
    writable_open_calls = tuple(
        node for node in ast.walk(syntax)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "open"
        and any(isinstance(argument, ast.Constant)
                and isinstance(argument.value, str)
                and any(flag in argument.value for flag in "wax+")
                for argument in node.args[1:])
    )
    self_read_only = not mutating_calls and not writable_open_calls
    standard_library_only = set(imported_modules) <= {
        "__future__", "ast", "dataclasses", "hashlib", "json", "re", "pathlib"
    }
    builder_imports = tuple(module for module in imported_modules
                            if module.startswith(("apoly", "geometric_")))
    work_titles = tuple((root() / f"work-{number}.md").read_text().splitlines()[0]
                        for number in range(739, 757))
    unique_paths = {row["path"] for row in nested_rows}
    unique_paths.update(path for path, _ in TOP_PINS)
    unique_paths.update(path for path, _ in MODULE_PINS)
    checks = {
        "two_top_pins_exact": len(top_rows) == 2 and all(row["exact"] for row in top_rows),
        "eighteen_module_pins_exact": len(module_rows) == 18 and all(row["exact"] for row in module_rows),
        "forty_one_nested_pins": len(nested_rows) == 41,
        "all_nested_pins_rechecked": all(row["capstone_exact"] for row in nested_exact),
        "sixty_one_unique_artifacts": len(unique_paths) == 61,
        "eighteen_work_titles": len(work_titles) == 18,
        "work_titles_sequential": work_titles == tuple(f"# Work {number}" + ({739: " — Geometric relation-chart charter", 740: " — Universal private phantom exactification", 741: " — Shared phantom obstruction", 742: " — Geometric realization gates", 743: " — The geometric inside–outside chart kernel", 744: " — Typed inside/outside actions", 745: " — A seed grammar for the global relation complex", 746: " — Candidate-blind motif recognition", 747: " — Packed polygon inside/outside charts", 748: " — Coherence cells derived from the packed chart", 749: " — Pareto extraction and metric residuals", 750: " — The relative/Koszul chart double complex", 751: " — Nonlinear divisor objects and positive correspondences", 752: " — Guarded analytic charts, branches, jets, and integrals", 753: " — A lineage-blind discovery corpus", 754: " — Candidate-blind reflection over the chart", 755: " — Independent reconstruction and adversarial gate", 756: " — Theory 51 and the geometric-chart atlas"}[number]) for number in range(739, 757)),
        "eighteen_evidence_archives": len(all_evidence) == 18,
        "all_evidence_pass": all(row["failures"] == 0 for row in all_evidence),
        "four_hundred_forty_one_checks": sum(row["check_count"] for row in all_evidence) == 441,
        "all_four_hundred_forty_one_pass": sum(row["passed"] for row in all_evidence) == 441,
        "publication_report_exact": publication["check_count"] == publication["passed"] == 33,
        "ledger_hash_exact": hashlib.sha256((root() / publication["ledger"]["path"]).read_bytes()).hexdigest() == publication["ledger"]["sha256"],
        "ledger_has_forty_five_records": ledger["summary"]["records"] == 45,
        "ledger_has_thirty_five_closed": ledger["summary"]["closed_or_scoped"] == 35,
        "ledger_has_ten_open": ledger["summary"]["open"] == 10,
        "open_ids_are_36_through_45": tuple(row["id"] for row in open_records) == tuple(f"T51.{number}" for number in range(36, 46)),
        "open_dependencies_resolve": all(dependency in {row["id"] for row in records} for row in open_records for dependency in row["dependencies"]),
        "theory_and_atlas_declared": publication["publication"]["theory"] == "theory-51.md" and publication["publication"]["atlas"] == "geometric-chart-observer-atlas.md",
        "four_living_documents": len(publication["publication"]["living_documents"]) == 4,
        "ten_Lean_theorems": len(theorem_names) == 10,
        "Lean_no_proof_escape": all(token not in lean for token in ("sorry", "axiom", "admit")),
        "reflection_remains_visibility": inherited[-2]["status"].startswith("visibility candidates"),
        "independent_gate_answers_three": len(inherited[-1]["held_out_answers"]) == 3,
        "all_historical_replays_zero": all(row.get("historical_work_replays") == 0 for row in all_evidence),
        "capstone_source_read_only": self_read_only,
        "capstone_uses_standard_library_only": standard_library_only,
        "no_campaign_builder_imports": not builder_imports,
        "freeze_rule_present": "Freeze evidence, not ontology" in (root() / "theory-51.md").read_text(),
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "top_pins": top_rows,
        "module_pins": module_rows,
        "nested_publication_pins": nested_exact,
        "sealed_artifacts": len(unique_paths),
        "works": {"first": 739, "last": 756, "count": 18,
                  "titles": work_titles},
        "evidence": {"archives": 18, "checks": 441, "passed": 441},
        "ledger": ledger["summary"],
        "open_records": tuple({"id": row["id"], "kind": row["kind"],
                               "status": row["status"]}
                              for row in open_records),
        "formal_spine": {"path": lean_path, "theorems": theorem_names},
        "read_only_audit": {"syntax_nodes": sum(1 for _ in ast.walk(syntax)),
                            "mutating_calls": len(mutating_calls),
                            "writable_open_calls": len(writable_open_calls),
                            "standard_library_only": standard_library_only,
                            "read_only": self_read_only,
                            "builder_imports": len(builder_imports)},
        "historical_work_replays": 0,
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
        739, 756, 18, payload["sealed_artifacts"], 18, 441, 45, 10, 10,
        payload["read_only_audit"]["read_only"],
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "the-geometric-inside-outside-chart-campaign-is-sealed-read-only-with-Theory-51-published-and-ten-creative-reopening-hooks-preserved",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, (report.first_work, report.last_work, report.works) == (739, 756, 18),
        report.sealed_artifacts == 61, report.evidence_archives == 18,
        report.inherited_checks == 441, (report.ledger_records, report.open_reopenings) == (45, 10),
        report.Lean_theorems == 10, report.read_only,
        report.checks == report.passed == 29, report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 757 geometric chart capstone")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
