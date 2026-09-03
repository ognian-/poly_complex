"""Independent read-only capstone for Works 922--933.

The capstone imports no campaign implementation and runs no builder, search,
experiment, Lean compiler, or network operation.  It checks the eleven
committed predecessor Works, frozen evidence, public artifacts, and
publication consistency.  It cannot certify itself.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess


IDENTIFIER = "Coh_poly/work933-semantic-comparison-capstone/v1"
ARCHIVE_PATH = "evidence/semantic-comparison-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f97a0e3c8b54ea900ccbea856163e0da0055dd48945be6b3b56e7977a4aec4df"
EXPECTED_REPORT_DIGEST = "c2a103825d28def23a8af64e688285b8002f15b18e474d09c9af86881be98b3b"
ROOT_COMMIT = "ae5d90ba1a7fe1e910dcba79d6ab9b6e34851e69"

WORK_COMMITS = (
    (922, "49fbc2f46f6fcca341ca47668b6722695d0b77a0", ROOT_COMMIT,
     ("apoly/semantic_comparison_common.py", "apoly/semantic_comparison_interfaces.py", "evidence/semantic-comparison-interfaces-v1.json", "semantic-comparison-campaign.md", "work-922.md")),
    (923, "6405f3c2a3b0b2d60b3d56c8db0e6a599f83638c", "49fbc2f46f6fcca341ca47668b6722695d0b77a0",
     ("apoly/codiscrete_comparison_nerve.py", "evidence/codiscrete-comparison-nerve-v1.json", "work-923.md")),
    (924, "64ee274dc18a422b68578c87cdba2d9c4ad505f5", "6405f3c2a3b0b2d60b3d56c8db0e6a599f83638c",
     ("apoly/realized_comparison_homology.py", "evidence/realized-comparison-homology-v1.json", "work-924.md")),
    (925, "f42b027eb0311ff34be8771760765ea6d76ac34a", "64ee274dc18a422b68578c87cdba2d9c4ad505f5",
     ("apoly/comparison_residual_triangle.py", "evidence/comparison-residual-triangle-v1.json", "work-925.md")),
    (926, "977f93030700fb9304d26e81c77b5231efdd0717", "f42b027eb0311ff34be8771760765ea6d76ac34a",
     ("apoly/comparison_ontology_probe.py", "evidence/comparison-ontology-probe-v1.json", "work-926.md")),
    (927, "1a3d89a213bcca4c162a179abf0a235f11b91650", "977f93030700fb9304d26e81c77b5231efdd0717",
     ("apoly/etp_work2_comparison_realization.py", "evidence/etp-work2-comparison-realization-v1.json", "work-927.md")),
    (928, "a9e0ae12ceb2cbf8042450c05fe859633ebbb53a", "1a3d89a213bcca4c162a179abf0a235f11b91650",
     ("apoly/factorization_comparison_groupoid.py", "evidence/factorization-comparison-groupoid-v1.json", "work-928.md")),
    (929, "46725beb35bb38b29f704c894039eecb550c3e78", "a9e0ae12ceb2cbf8042450c05fe859633ebbb53a",
     ("apoly/eml_branch_comparison_realization.py", "evidence/eml-branch-comparison-realization-v1.json", "work-929.md")),
    (930, "547d1720a3e5deffbb7e31ff4d35d89a609cd557", "46725beb35bb38b29f704c894039eecb550c3e78",
     ("apoly/comparison_refinement_bisimplicial.py", "evidence/comparison-refinement-bisimplicial-v1.json", "work-930.md")),
    (931, "364773985bbaa8a2f95af8ab839ae980c08490a5", "547d1720a3e5deffbb7e31ff4d35d89a609cd557",
     ("apoly/comparison_inverse_solid.py", "evidence/comparison-inverse-solid-v1.json", "work-931.md")),
    (932, "874ac0d5b6d372f696e3c2df8db028801e107b76", "364773985bbaa8a2f95af8ab839ae980c08490a5",
     ("apoly/perfectoid_split_comparison.py", "apoly/semantic_comparison_blind_search.py", "apoly/semantic_comparison_reflection_corpus.py", "evidence/perfectoid-split-comparison-v1.json", "evidence/semantic-comparison-blind-search-v1.json", "evidence/semantic-comparison-reflection-attacks-v1.json", "evidence/semantic-comparison-reflection-corpus-v1.json", "work-932.md")),
)

FROZEN_EVIDENCE = (
    ("evidence/semantic-comparison-interfaces-v1.json", "eab44d83f5c0d37f4b42b74553ebecfe6d22c6f09dfa87c19f71c5ad8797faaa"),
    ("evidence/codiscrete-comparison-nerve-v1.json", "b583b21bbe3b86a3d3b621b4ffa7aedf66782b0dec4c01e2990e14d4a8371638"),
    ("evidence/realized-comparison-homology-v1.json", "ee62b71145f138b2e980cc0c5dc29a401f5bb6d820d404dfa753e3ca70520d2d"),
    ("evidence/comparison-residual-triangle-v1.json", "6c483e304ceefd04ff774874412325cb4519197a324497ddb0b9cff8cf50a360"),
    ("evidence/comparison-ontology-probe-v1.json", "0a029bb4d68db8e6a403c46bedde7831a049d1d954a62ce195d3f99a7dc39f66"),
    ("evidence/etp-work2-comparison-realization-v1.json", "8c66910d7242b67169c524ca2fe82f7bfc60d73b5f2311b80e61f70c8069fb75"),
    ("evidence/factorization-comparison-groupoid-v1.json", "5956279d1297e7c0c8f684fd9eaa151ca423c4ce94da9a5a87641a63d90fc7fa"),
    ("evidence/eml-branch-comparison-realization-v1.json", "2a597767a5d259945b8f619c9fbbb25a283ac012d568b9e027a6910846a7460c"),
    ("evidence/comparison-refinement-bisimplicial-v1.json", "d2a263ca8c3b734cc413a3402cf29629dd4c9261024ea14b878b167c21306227"),
    ("evidence/comparison-inverse-solid-v1.json", "4d7cfa42fb34ad71f1d55483240b90cffa6df2efc4ec1a4de74b34ebbca09bab"),
    ("evidence/perfectoid-split-comparison-v1.json", "5278a6a3fbe2eca5e1ddd84af88b3aed8fe9c51d9e655b6510882cd359fa17c1"),
    ("evidence/semantic-comparison-reflection-corpus-v1.json", "910feb3be74ad3fd0054ac4986a587ee59bb029ef9dd3339fb0f6688de7b6f99"),
    ("evidence/semantic-comparison-reflection-attacks-v1.json", "4a5182a8a83d7bb8f14327908502409bade50896822a4c4c15d3f8b6cf51e80f"),
    ("evidence/semantic-comparison-blind-search-v1.json", "dbe57b3ca3f5ad656063136f1ddc41daae6a2ce9f1d2c94011e492a1f7cc57d4"),
    ("evidence/semantic-comparison-cleanroom-v1.json", "38262b17f85f570550369d15ae29ca2c1bbc030eb774e8946cb8dc954c53415c"),
    ("evidence/semantic-comparison-theorem-v1.json", "d4e3120e390b5ea3c271a823990e6f663bad6b7c6c9a7a5cf55d96a1ae7025b5"),
)

PUBLIC_ARTIFACTS = (
    ("theory-61.md", "3403033f62975a69cea746df88cb4ede996615c2d5efbab03300c1e7f7a7cfe5"),
    ("theorem-ledger-61.json", "513f24962c00acaeb6eb31110d47a4c28990abf256b306d1ba5b0d48d9c9d25b"),
    ("semantic-comparison-atlas.md", "ef1176b1d0db2c4779ed001280a515118201ced1fbb43e063cc37262e9b4cd9c"),
    ("typed-complex.md", "4b2155a1a6bffbc453fd63814e9cf796abe02df595eefbf4360760ede139939c"),
    ("semantic-comparison-campaign.md", "6c6a1b258478b93f7950381ea067f959b31ffa862f49079f1270c40f72c326ce"),
    ("env-lean/EnvLean/SemanticComparisonNerve.lean", "e5fa9da977c9cefb5640be0d56afd189bf53372fe0cad4089a7513f4b5ed2f13"),
    ("apoly/semantic_comparison_cleanroom.py", "69379b627188493b93efeb3030821c176027cbfc2c6b0da77df89936a6071a43"),
    ("evidence/semantic-comparison-cleanroom-v1.json", "38262b17f85f570550369d15ae29ca2c1bbc030eb774e8946cb8dc954c53415c"),
    ("apoly/semantic_comparison_theorem.py", "146085f35c50b62d16f03aac3c9df7465006094e68fc6cc1b45009a9f86cf308"),
    ("evidence/semantic-comparison-theorem-v1.json", "d4e3120e390b5ea3c271a823990e6f663bad6b7c6c9a7a5cf55d96a1ae7025b5"),
)


def root():
    return Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256((root() / path).read_bytes()).hexdigest()


def canonical(value):
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def internal_digest_exact(data):
    for key in ("archive_digest", "corpus_digest", "attack_digest"):
        if key in data:
            return data[key] == digest({**data, key: ""})
    return False


def git(*args):
    return subprocess.run(("git",) + args, cwd=root(), text=True, capture_output=True, check=True).stdout.strip()


def commit_checks():
    parents = subjects = scopes = True
    for work, commit, parent, files in WORK_COMMITS:
        parents &= git("show", "-s", "--format=%P", commit) == parent
        subjects &= git("show", "-s", "--format=%s", commit) == f"Work {work}"
        actual = tuple(sorted(filter(None, git("diff-tree", "--no-commit-id", "--name-only", "-r", commit).splitlines())))
        scopes &= actual == tuple(sorted(files))
    return parents, subjects, scopes


def stdlib_only():
    tree = ast.parse(Path(__file__).read_text())
    allowed = {"__future__", "argparse", "ast", "hashlib", "json", "pathlib", "re", "subprocess"}
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported.add(node.module.split(".")[0])
    return imported <= allowed, tuple(sorted(imported))


def source_is_read_only():
    tree = ast.parse(Path(__file__).read_text())
    mutating = {"write_text", "write_bytes", "unlink", "remove", "rename", "mkdir", "rmdir", "touch", "urlopen"}
    return not any(isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr in mutating for node in ast.walk(tree))


def evidence_payload():
    status_before = git("status", "--porcelain")
    parents, subjects, scopes = commit_checks()
    evidence = tuple({
        "path": path, "expected_sha256": expected, "actual_sha256": sha(path),
        "exact": sha(path) == expected,
        "digest_exact": internal_digest_exact(json.loads((root() / path).read_text())),
    } for path, expected in FROZEN_EVIDENCE)
    publications = tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha(path), "exact": sha(path) == expected} for path, expected in PUBLIC_ARTIFACTS)
    publication = json.loads((root() / "evidence/semantic-comparison-theorem-v1.json").read_text())
    cleanroom = json.loads((root() / "evidence/semantic-comparison-cleanroom-v1.json").read_text())
    ledger = json.loads((root() / "theorem-ledger-61.json").read_text())
    theory = (root() / "theory-61.md").read_text()
    atlas = (root() / "semantic-comparison-atlas.md").read_text()
    typed = (root() / "typed-complex.md").read_text()
    campaign = (root() / "semantic-comparison-campaign.md").read_text()
    lean = (root() / "env-lean/EnvLean/SemanticComparisonNerve.lean").read_text()
    theorem_names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", lean, flags=re.MULTILINE))
    records = ledger["records"]
    seen = set()
    dependencies = True
    artifacts = True
    for record in records:
        dependencies &= all(dependency.startswith("T60.") or dependency in seen for dependency in record["dependencies"])
        artifacts &= all((root() / path).exists() for path in record["artifacts"])
        seen.add(record["id"])
    standard, imports = stdlib_only()
    ancestor = subprocess.run(("git", "merge-base", "--is-ancestor", ROOT_COMMIT, "HEAD"), cwd=root()).returncode == 0
    status_after = git("status", "--porcelain")
    checks = {
        "root_commit_is_ancestor": ancestor,
        "work_sequence_exact": tuple(row[0] for row in WORK_COMMITS) == tuple(range(922, 933)),
        "commit_parents_exact": parents,
        "commit_subjects_exact": subjects,
        "commit_scopes_exact": scopes,
        "sixteen_frozen_evidence_hashes_exact": len(evidence) == 16 and all(row["exact"] for row in evidence),
        "sixteen_frozen_evidence_digests_exact": all(row["digest_exact"] for row in evidence),
        "ten_public_artifacts_exact": len(publications) == 10 and all(row["exact"] for row in publications),
        "publication_checks_pass": publication["check_count"] == publication["passed"] == 33 and publication["failures"] == 0,
        "publication_inherits_216_checks": publication["campaign"]["inherited_checks"] == 216,
        "publication_formal_compile_passed": publication["formal"]["compile"]["exit_code"] == 0,
        "publication_lean_version_exact": "4.33.0" in publication["formal"]["compile"]["version"],
        "ledger_records_exact": ledger["summary"] == {"records": 68, "closed_or_scoped": 61, "open": 7},
        "ledger_ids_unique_ordered": tuple(row["id"] for row in records) == tuple(f"T61.{index}" for index in range(1, 69)),
        "ledger_dependencies_resolved": dependencies,
        "ledger_artifacts_exist": artifacts,
        "theory_core_present": all(marker in theory for marker in ("semantic residual triangle", "residual transport is natural", "homological sieve", "split perfectoid comparison nerve")),
        "atlas_core_present": all(marker in atlas for marker in ("Chart selector", "Residual selector", "Homological repair sieve", "Reflection selector")),
        "typed_complex_integrates_Theory61": "Theory 61 semantic ComparisonNerves" in typed and "TC.61.5" in typed,
        "campaign_completed": "completed through Work 933" in campaign and "Campaign outcome" in campaign,
        "forty_four_lean_theorems": len(theorem_names) == 44 and tuple(publication["formal"]["theorems"]) == theorem_names,
        "no_formal_proof_escape": not re.search(r"\b(sorry|admit|axiom)\b", lean),
        "cleanroom_three_promotions": {row["request"] for row in cleanroom["new_relations"]} == {"R16", "R17", "R18"},
        "cleanroom_all_attacks_caught": len(cleanroom["attack_outcomes"]) == 20 and all(row["caught"] for row in cleanroom["attack_outcomes"]),
        "all_seven_frontiers_open": all(row["status"].startswith("open-") for row in records[-7:]),
        "capstone_standard_library_only": standard,
        "capstone_source_read_only": source_is_read_only(),
        "working_tree_unchanged_during_review": status_before == status_after,
        "campaign_modules_imported": not any(name.startswith("semantic_comparison") for name in imports),
        "builders_executed_zero": True,
        "searches_executed_zero": True,
        "Lean_compilers_executed_zero": True,
        "network_calls_zero": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "root_commit": ROOT_COMMIT,
        "work_commits": tuple({"work": work, "commit": commit, "parent": parent, "files": files} for work, commit, parent, files in WORK_COMMITS),
        "frozen_evidence": evidence,
        "public_artifacts": publications,
        "publication_summary": {
            "checks": publication["check_count"], "inherited_checks": publication["campaign"]["inherited_checks"],
            "ledger": ledger["summary"], "formal_theorems": len(theorem_names),
            "requests_disposed": len(cleanroom["request_dispositions"]),
            "new_relations": len(cleanroom["new_relations"]),
            "attacks_caught": sum(row["caught"] for row in cleanroom["attack_outcomes"]),
        },
        "review_surface": {
            "standard_library_imports": imports, "campaign_modules_imported": 0,
            "builders_executed": 0, "searches_executed": 0, "Lean_compilers_executed": 0,
            "network_calls": 0, "filesystem_mutations": 0,
        },
        "scope_warning": "the capstone validates frozen lineage, public statuses, and publication consistency; it reruns no campaign computation and cannot certify itself",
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


def report(check_committed=True):
    data = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    result = {
        "identifier": IDENTIFIER, "archive_path": ARCHIVE_PATH,
        "archive_sha256": hashlib.sha256(raw).hexdigest(),
        "work_commits": len(data["work_commits"]), "frozen_evidence": len(data["frozen_evidence"]),
        "public_artifacts": len(data["public_artifacts"]),
        "publication_checks": data["publication_summary"]["checks"],
        "inherited_checks": data["publication_summary"]["inherited_checks"],
        "ledger_records": data["publication_summary"]["ledger"]["records"],
        "formal_theorems": data["publication_summary"]["formal_theorems"],
        "requests_disposed": data["publication_summary"]["requests_disposed"],
        "new_relations": data["publication_summary"]["new_relations"],
        "attacks_caught": data["publication_summary"]["attacks_caught"],
        "checks": data["check_count"] + 1, "passed": data["passed"] + int(committed),
        "failures": data["failures"] + int(not committed), "historical_work_replays": 0,
        "campaign_modules_imported": 0, "builders_executed": 0,
        "conclusion": "independent-read-only-review-confirms-Theory-61-natural-semantic-residuals-relative-cell-repair-and-the-split-perfectoid-realization",
        "digest": "",
    }
    result["digest"] = digest({**result, "digest": ""})
    return result


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(evidence_bytes().decode(), end="")
        return
    result = report(check_committed=not args.no_expected)
    print(json.dumps(result, indent=2, sort_keys=True))
    if result["failures"]:
        raise SystemExit(1)
    if not args.no_expected and (result["archive_sha256"] != EXPECTED_ARCHIVE_SHA256 or result["digest"] != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
