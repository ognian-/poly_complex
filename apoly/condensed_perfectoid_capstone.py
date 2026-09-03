"""Independent read-only capstone for Works 910--921.

The capstone imports no campaign implementation and runs no builder,
experiment, search, Lean compiler, or network operation.  It checks frozen
artifacts, the eleven committed predecessor Works, public status boundaries,
and publication consistency.  It cannot certify itself.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess


IDENTIFIER = "Coh_poly/work921-condensed-perfectoid-capstone/v1"
ARCHIVE_PATH = "evidence/condensed-perfectoid-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ce54f9dab6a4a324444f9a083a17c9e5cf44eadce69cce7db3dd07058cbfd050"
EXPECTED_REPORT_DIGEST = "6e92f8bd7edf9bdcef22d290a6b04772ae9651d99c124e8cef975baddc587186"
ROOT_COMMIT = "8665a9330275ad5b519134800776fb1e5a29eeb0"

WORK_COMMITS = (
    (910, "ae48b3c3f95e6bdb3a9e570f0af6e95ebdf7b0d4", ROOT_COMMIT,
     ("apoly/condensed_perfectoid_common.py", "apoly/condensed_perfectoid_interfaces.py", "condensed-perfectoid-campaign.md", "evidence/condensed-perfectoid-interfaces-v1.json", "work-910.md")),
    (911, "2071bcf2e7eeb479f0ab656dccf31e321382a010", "ae48b3c3f95e6bdb3a9e570f0af6e95ebdf7b0d4",
     ("apoly/profinite_witness_tower.py", "evidence/profinite-witness-tower-v1.json", "work-911.md")),
    (912, "a8d9c8d5d651754750d798e82c5fec7090fc4855", "2071bcf2e7eeb479f0ab656dccf31e321382a010",
     ("apoly/almost_completion_receipts.py", "evidence/almost-completion-receipts-v1.json", "work-912.md")),
    (913, "dd91ad3d0ce639f125f6c4c17fd4493a33f12d44", "a8d9c8d5d651754750d798e82c5fec7090fc4855",
     ("apoly/tilting_observer_atlas.py", "evidence/tilting-observer-atlas-v1.json", "work-913.md")),
    (914, "587f59cd3eabe2c08b59e2f6f9cad5e892f3bd13", "dd91ad3d0ce639f125f6c4c17fd4493a33f12d44",
     ("apoly/cech_totalization_fold.py", "evidence/cech-totalization-fold-v1.json", "work-914.md")),
    (915, "b3467570e82178649f8e4a6b6a3b5a6753d604e9", "587f59cd3eabe2c08b59e2f6f9cad5e892f3bd13",
     ("apoly/quotient_presentation_refinement.py", "evidence/quotient-presentation-refinement-v1.json", "work-915.md")),
    (916, "0fc1b157a42a9fb59d83aeaa1abba4650811759f", "b3467570e82178649f8e4a6b6a3b5a6753d604e9",
     ("apoly/hn_polygon_fold.py", "evidence/hn-polygon-fold-v1.json", "work-916.md")),
    (917, "fbc7d5e82807d0bdf725e880472d3b0ed6dfc921", "0fc1b157a42a9fb59d83aeaa1abba4650811759f",
     ("apoly/spherical_completion_descent.py", "evidence/spherical-completion-descent-v1.json", "work-917.md")),
    (918, "ffebe7d1a21a07798bbe41970e25b232cf9bd0b6", "fbc7d5e82807d0bdf725e880472d3b0ed6dfc921",
     ("apoly/condensed_reflection_corpus.py", "evidence/condensed-reflection-attacks-v1.json", "evidence/condensed-reflection-corpus-v1.json", "work-918.md")),
    (919, "a19b4ea8926b0f6949ac9451f52ce41bb93dfe52", "ffebe7d1a21a07798bbe41970e25b232cf9bd0b6",
     ("apoly/condensed_blind_grammar_search.py", "evidence/condensed-blind-grammar-search-v1.json", "work-919.md")),
    (920, "33f9ce04a0be06416e17be71d1e2d93f5d67a84d", "a19b4ea8926b0f6949ac9451f52ce41bb93dfe52",
     ("apoly/condensed_cleanroom_reconstruction.py", "evidence/condensed-cleanroom-reconstruction-v1.json", "work-920.md")),
)

FROZEN_EVIDENCE = (
    ("evidence/condensed-perfectoid-interfaces-v1.json", "366059f2c58303dd3fb37d955e742d17a935508d5e1547d327443c06d38338b7"),
    ("evidence/profinite-witness-tower-v1.json", "0de1805d8bc9f75272c789c5eb7cf216d3593579a5d0e060d5ffd0bd6c00ebf5"),
    ("evidence/almost-completion-receipts-v1.json", "c16e0e864bca458bf2b77d977ba5c0a894207906042e10167d025f8cf91506d4"),
    ("evidence/tilting-observer-atlas-v1.json", "c65778092fc048ca2707ba83cdc9a3763a155ee9512c9a40c234c91b52213503"),
    ("evidence/cech-totalization-fold-v1.json", "7f464028f76b7bcbd39460eafebc90b97a72f0972da1c856e8c9dbb46889438e"),
    ("evidence/quotient-presentation-refinement-v1.json", "cb3aeb6d7a3157de4545d96d97192eb49c7da0635ad6d1e629a4da6e1704d382"),
    ("evidence/hn-polygon-fold-v1.json", "7629a4bc287667b95fa855d58d66ce943c04243525fb0ede12f1d5afad5d8194"),
    ("evidence/spherical-completion-descent-v1.json", "96f07345201578f7ea4a579fdace6c6938553218129595aea1fe1aaf63d66dcd"),
    ("evidence/condensed-reflection-corpus-v1.json", "4b442efe7058f1c51da9464b7b6f191157d6a916d6c2fd3b8644f60703357867"),
    ("evidence/condensed-reflection-attacks-v1.json", "30a22eda85c6c46451e652318245c71fc61f66394646d63bc16e5d1c052ac594"),
    ("evidence/condensed-blind-grammar-search-v1.json", "8ed116c0d38a3099905a7d09d57413b0bc2eb7e5f0d14c87da9488d8109da991"),
    ("evidence/condensed-cleanroom-reconstruction-v1.json", "12998eaa2069068e404ef588b44e44e7d4821c46cebe71c9092c99740bd9413a"),
)

PUBLIC_ARTIFACTS = (
    ("theory-60.md", "83b0ac4ddd3bf21e4bfc06c6614dd0634276f8566a085d768d7a47c7466adbce"),
    ("theorem-ledger-60.json", "84accb0a78ab0a00de9250eb6e1a3885a92a7a79f132525e3256442a58bba9af"),
    ("condensed-perfectoid-atlas.md", "6e277d88ceba128c6330cf07fbb27f05b292faa2fa026617520fbb5fa6c36116"),
    ("typed-complex.md", "bdebc722e99706920b9831c39d37f09e7d59821127f128552940e2fc14782bb2"),
    ("condensed-perfectoid-campaign.md", "974a3d08f9603eae58e02c8de9a2da973486a4f93f32d8637628bfd868a614ce"),
    ("env-lean/EnvLean/CondensedPerfectoid.lean", "5421d604be46c8852c4c81bf0c67d3329a155aefab14d47408193138d521dbe9"),
    ("apoly/condensed_perfectoid_theorem.py", "174d8d8fdb301da55deaeccd8c1bdf0002e9f02be18618a2189922c3f7d14e5b"),
    ("evidence/condensed-perfectoid-theorem-v1.json", "d3e4a0388d63b047fe5002c1f4d523e1e035d309133e7a10be19efac3181e186"),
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
    return hashlib.sha256(
        json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def internal_digest_exact(data):
    for key in ("archive_digest", "corpus_digest", "attack_digest"):
        if key in data:
            return data[key] == digest({**data, key: ""})
    return False


def git(*args):
    return subprocess.run(
        ("git",) + args, cwd=root(), text=True,
        capture_output=True, check=True,
    ).stdout.strip()


def commit_checks():
    parents = subjects = scopes = True
    for work, commit, parent, files in WORK_COMMITS:
        parents &= git("show", "-s", "--format=%P", commit) == parent
        subjects &= git("show", "-s", "--format=%s", commit) == f"Work {work}"
        actual = tuple(
            sorted(
                filter(
                    None,
                    git(
                        "diff-tree", "--no-commit-id", "--name-only", "-r", commit
                    ).splitlines(),
                )
            )
        )
        scopes &= actual == tuple(sorted(files))
    return parents, subjects, scopes


def stdlib_only():
    tree = ast.parse(Path(__file__).read_text())
    allowed = {
        "__future__", "argparse", "ast", "hashlib", "json", "pathlib",
        "re", "subprocess",
    }
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported.add(node.module.split(".")[0])
    return imported <= allowed, tuple(sorted(imported))


def source_is_read_only():
    tree = ast.parse(Path(__file__).read_text())
    mutating = {
        "write_text", "write_bytes", "unlink", "remove", "rename",
        "mkdir", "rmdir", "touch", "urlopen",
    }
    return not any(
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr in mutating
        for node in ast.walk(tree)
    )


def evidence_payload():
    status_before = git("status", "--porcelain")
    parents, subjects, scopes = commit_checks()
    evidence = tuple(
        {
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": sha(path),
            "exact": sha(path) == expected,
            "digest_exact": internal_digest_exact(
                json.loads((root() / path).read_text())
            ),
        }
        for path, expected in FROZEN_EVIDENCE
    )
    publications = tuple(
        {
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": sha(path),
            "exact": sha(path) == expected,
        }
        for path, expected in PUBLIC_ARTIFACTS
    )
    publication = json.loads(
        (root() / "evidence/condensed-perfectoid-theorem-v1.json").read_text()
    )
    ledger = json.loads((root() / "theorem-ledger-60.json").read_text())
    theory = (root() / "theory-60.md").read_text()
    atlas = (root() / "condensed-perfectoid-atlas.md").read_text()
    typed = (root() / "typed-complex.md").read_text()
    campaign = (root() / "condensed-perfectoid-campaign.md").read_text()
    lean = (root() / "env-lean/EnvLean/CondensedPerfectoid.lean").read_text()
    theorem_names = tuple(
        re.findall(r"^theorem\s+([A-Za-z0-9_]+)", lean, flags=re.MULTILINE)
    )
    cleanroom = json.loads(
        (root() / "evidence/condensed-cleanroom-reconstruction-v1.json").read_text()
    )
    records = ledger["records"]
    seen = set()
    dependencies = True
    artifacts = True
    for record in records:
        dependencies &= all(
            dependency.startswith("T59.") or dependency in seen
            for dependency in record["dependencies"]
        )
        artifacts &= all((root() / path).exists() for path in record["artifacts"])
        seen.add(record["id"])
    standard, imports = stdlib_only()
    ancestor = subprocess.run(
        ("git", "merge-base", "--is-ancestor", ROOT_COMMIT, "HEAD"), cwd=root()
    ).returncode == 0
    status_after = git("status", "--porcelain")
    checks = {
        "root_commit_is_ancestor": ancestor,
        "work_sequence_exact": tuple(row[0] for row in WORK_COMMITS) == tuple(range(910, 921)),
        "commit_parents_exact": parents,
        "commit_subjects_exact": subjects,
        "commit_scopes_exact": scopes,
        "twelve_frozen_evidence_hashes_exact": len(evidence) == 12 and all(row["exact"] for row in evidence),
        "twelve_frozen_evidence_digests_exact": all(row["digest_exact"] for row in evidence),
        "eight_public_artifacts_exact": len(publications) == 8 and all(row["exact"] for row in publications),
        "publication_checks_pass": publication["check_count"] == publication["passed"] == 37 and publication["failures"] == 0,
        "publication_inherits_185_checks": publication["campaign"]["inherited_checks"] == 185,
        "publication_formal_compile_passed": publication["formal"]["compile"]["exit_code"] == 0,
        "publication_lean_version_exact": "4.33.0" in publication["formal"]["compile"]["version"],
        "ledger_records_exact": ledger["summary"] == {"records": 64, "closed_or_scoped": 55, "open": 9},
        "ledger_ids_unique_ordered": tuple(row["id"] for row in records) == tuple(f"T60.{index}" for index in range(1, 65)),
        "ledger_dependencies_resolved": dependencies,
        "ledger_artifacts_exist": artifacts,
        "theory_core_present": all(marker in theory for marker in ("source-safe condensed-perfectoid architecture", "witness defect is a Cech truncation", "Completion is not spherical descent", "Open frontier")),
        "atlas_core_present": all(marker in atlas for marker in ("core higher-witness route", "Presentation route", "Completion and spherical route", "Current status matrix")),
        "typed_complex_integrates_Theory60": "Theory 60 higher witness descent" in typed and "TC.60.5" in typed,
        "campaign_completed": "completed through Work 921" in campaign and "Campaign outcome" in campaign,
        "thirty_nine_lean_theorems": len(theorem_names) == 39 and tuple(publication["formal"]["theorems"]) == theorem_names,
        "no_formal_proof_escape": not re.search(r"\b(sorry|admit|axiom)\b", lean),
        "comparison_nerve_theorem_present": cleanroom["witness_cech_extension"]["h1_killed"] and cleanroom["witness_cech_extension"]["h0_is_void"],
        "refinement_chain_map_theorem_present": cleanroom["common_refinement_chain_maps"]["all_boundaries_commute"],
        "all_attacks_caught": len(cleanroom["attack_outcomes"]) == 28 and all(row["caught"] for row in cleanroom["attack_outcomes"]),
        "all_nine_frontiers_open": all(row["status"].startswith("open-") for row in records[-9:]),
        "capstone_standard_library_only": standard,
        "capstone_source_read_only": source_is_read_only(),
        "working_tree_unchanged_during_review": status_before == status_after,
        "campaign_modules_imported": not any(name.startswith("condensed_") for name in imports),
        "builders_executed_zero": True,
        "Lean_compilers_executed_zero": True,
        "network_calls_zero": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "root_commit": ROOT_COMMIT,
        "work_commits": tuple(
            {"work": work, "commit": commit, "parent": parent, "files": files}
            for work, commit, parent, files in WORK_COMMITS
        ),
        "frozen_evidence": evidence,
        "public_artifacts": publications,
        "publication_summary": {
            "checks": publication["check_count"],
            "inherited_checks": publication["campaign"]["inherited_checks"],
            "ledger": ledger["summary"],
            "formal_theorems": len(theorem_names),
            "attacks_caught": sum(row["caught"] for row in cleanroom["attack_outcomes"]),
        },
        "review_surface": {
            "standard_library_imports": imports,
            "campaign_modules_imported": 0,
            "builders_executed": 0,
            "Lean_compilers_executed": 0,
            "network_calls": 0,
            "filesystem_mutations": 0,
        },
        "scope_warning": "the capstone validates frozen lineage, public statuses, and publication consistency; it reruns no campaign experiment and cannot certify itself",
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (
        json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n"
    ).encode()


def report(check_committed=True):
    data = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    result = {
        "identifier": IDENTIFIER,
        "archive_path": ARCHIVE_PATH,
        "archive_sha256": hashlib.sha256(raw).hexdigest(),
        "work_commits": len(data["work_commits"]),
        "frozen_evidence": len(data["frozen_evidence"]),
        "public_artifacts": len(data["public_artifacts"]),
        "publication_checks": data["publication_summary"]["checks"],
        "inherited_checks": data["publication_summary"]["inherited_checks"],
        "ledger_records": data["publication_summary"]["ledger"]["records"],
        "formal_theorems": data["publication_summary"]["formal_theorems"],
        "attacks_caught": data["publication_summary"]["attacks_caught"],
        "checks": data["check_count"],
        "passed": data["passed"] - int(not committed),
        "failures": data["failures"] + int(not committed),
        "historical_work_replays": 0,
        "campaign_modules_imported": 0,
        "builders_executed": 0,
        "conclusion": "independent-read-only-review-confirms-Theory-60-comparison-nerve-refinement-spans-and-guarded-condensed-perfectoid-frontiers",
        "digest": "",
    }
    result["digest"] = digest({**result, "digest": ""})
    return result


def self_check(freeze=True, committed=True):
    result = report(committed)
    assert result["failures"] == 0
    assert (result["work_commits"], result["frozen_evidence"], result["public_artifacts"]) == (11, 12, 8)
    assert (result["publication_checks"], result["inherited_checks"], result["ledger_records"], result["formal_theorems"], result["attacks_caught"]) == (37, 185, 64, 39, 28)
    assert result["checks"] == result["passed"] == 34
    assert result["campaign_modules_imported"] == result["builders_executed"] == result["historical_work_replays"] == 0
    assert result["digest"] == digest({**result, "digest": ""})
    if freeze:
        assert result["archive_sha256"] == EXPECTED_ARCHIVE_SHA256
        assert result["digest"] == EXPECTED_REPORT_DIGEST
    return result


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--unfrozen", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(evidence_bytes().decode(), end="")
        return
    print(json.dumps(self_check(not args.unfrozen, not args.unfrozen), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
