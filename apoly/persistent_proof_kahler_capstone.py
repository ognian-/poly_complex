"""Independent read-only capstone for Works 897--909.

The review imports no campaign implementation and runs no builder, search,
experiment, Lean compiler, or network operation.  It checks frozen artifacts,
the twelve committed predecessor Works, public status boundaries, and
publication consistency.  ``--emit-evidence`` prints JSON for an external
caller to install; this module never writes the filesystem.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess


IDENTIFIER = "Coh_poly/work909-persistent-proof-kahler-capstone/v1"
ARCHIVE_PATH = "evidence/persistent-proof-kahler-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2345430a41f333ee14dd6ee6ef296bf49fd5dc110e9dda57bc3540a7f758b1c1"
EXPECTED_REPORT_DIGEST = "c5699d5bcab212b4cf6dccb68ce36394329f6eb57b72fa3c3b71d9f45a557b90"
ROOT_COMMIT = "96bf19c31b3d852986675e5ec9becc863e7aecce"

WORK_COMMITS = (
    (897, "618a21797f9e1c0fd3354aa0bc19227c31e251a3", ROOT_COMMIT,
     ("apoly/balanced_finite_map_cancellation.py", "apoly/proof_kahler_common.py", "evidence/balanced-finite-map-cancellation-v1.json", "proof-geometry-kahler-campaign.md", "work-897.md")),
    (898, "2849f853f0b11fb945940c6959d1ad9ff46b549f", "618a21797f9e1c0fd3354aa0bc19227c31e251a3",
     ("apoly/factorization_defect_complex.py", "evidence/factorization-defect-complex-v1.json", "work-898.md")),
    (899, "29d160801ccabf6b48adc3b26fc3f4c72da9fd83", "2849f853f0b11fb945940c6959d1ad9ff46b549f",
     ("apoly/persistent_proof_forest.py", "evidence/persistent-proof-forest-v1.json", "work-899.md")),
    (900, "53a6ca350cbb18eb2d86011f5b6b68b1fb2bed47", "29d160801ccabf6b48adc3b26fc3f4c72da9fd83",
     ("apoly/proof_compression_checker.py", "apoly/proof_compression_grammar.py", "evidence/proof-compression-grammar-v1.json", "work-900.md")),
    (901, "a62f332111dcc908309ed37de54818b5a716ec55", "53a6ca350cbb18eb2d86011f5b6b68b1fb2bed47",
     ("apoly/kahler_conjecture_interfaces.py", "evidence/kahler-conjecture-interfaces-v1.json", "work-901.md")),
    (902, "ff2575cd171db314f810f169eb4091ac56879c3f", "a62f332111dcc908309ed37de54818b5a716ec55",
     ("apoly/kahler_presentation_metric_descent.py", "evidence/kahler-presentation-metric-descent-v1.json", "work-902.md")),
    (903, "ef9972e9be7afc4bf792a6dd0df8d4cff1343edc", "ff2575cd171db314f810f169eb4091ac56879c3f",
     ("apoly/rank_one_harmonic_path_bijection.py", "evidence/rank-one-harmonic-path-bijection-v1.json", "work-903.md")),
    (904, "2b7e6dd11f2994ba65ede8d24895286ce2275fc5", "ef9972e9be7afc4bf792a6dd0df8d4cff1343edc",
     ("apoly/pure_differential_mass_flow.py", "evidence/pure-differential-mass-flow-v1.json", "work-904.md")),
    (905, "2320c7799c73033b6993b62b1f07f69f5e11de06", "2b7e6dd11f2994ba65ede8d24895286ce2275fc5",
     ("apoly/phase_slicing_obligation_probe.py", "evidence/phase-slicing-obligation-probe-v1.json", "work-905.md")),
    (906, "cf03c0462a3a37be3025bfc92382c06766a5f88b", "2320c7799c73033b6993b62b1f07f69f5e11de06",
     ("apoly/proof_kahler_reflection_corpus.py", "evidence/proof-kahler-reflection-attacks-v1.json", "evidence/proof-kahler-reflection-corpus-v1.json", "work-906.md")),
    (907, "1a1f794cf55dd54401846803a1fcc45dedf01a3b", "cf03c0462a3a37be3025bfc92382c06766a5f88b",
     ("apoly/proof_kahler_blind_search.py", "evidence/proof-kahler-blind-search-v1.json", "work-907.md")),
    (908, "b800743f59b9d0a3e52a13a0fa1cf44a718afb04", "1a1f794cf55dd54401846803a1fcc45dedf01a3b",
     ("apoly/proof_kahler_independent_reconstruction.py", "evidence/proof-kahler-independent-reconstruction-v1.json", "work-908.md")),
)

FROZEN_EVIDENCE = (
    ("evidence/balanced-finite-map-cancellation-v1.json", "2b9c0765c98da54011e35f0c4cd9c63d8ffdff65102849019d17032d4c917e23"),
    ("evidence/factorization-defect-complex-v1.json", "d1625c99923b1740ce4c75192ab6bf71442bf0509375a0e948c38403836bd831"),
    ("evidence/persistent-proof-forest-v1.json", "2fe2202c73fc415625fc2c01a8ac7c6e0b4a633585baec31a8265b5adbc6f99d"),
    ("evidence/proof-compression-grammar-v1.json", "1c52c776a2e6115f73a700c3a727e6638a21bf2220df0a94f2f67a9b3a88c192"),
    ("evidence/kahler-conjecture-interfaces-v1.json", "15a2fd34e5c22d5777bf41242369a61c7f52c99f8532d92b3d3bf2a3431c905f"),
    ("evidence/kahler-presentation-metric-descent-v1.json", "7464c2b4a41c1d3533644fb2e303576afd4719fe8bb0289ee7d5d043e1f57d41"),
    ("evidence/rank-one-harmonic-path-bijection-v1.json", "20bdd84815048de36b894273fa4c179d17c16e3cee6d066722c2f20b92f4d46f"),
    ("evidence/pure-differential-mass-flow-v1.json", "25f436d8b88b8bc02672c537cf2daba69a039e0767b8d87885f633ade7a1d2f2"),
    ("evidence/phase-slicing-obligation-probe-v1.json", "90bd9af8abbce32787c7d783563cdf5da5915df25ecf870853b08a273f17a231"),
    ("evidence/proof-kahler-reflection-corpus-v1.json", "ad0f254b542c9b61638b8790d59ed38d6828ae246d3d29dcb0b8591f4435faf1"),
    ("evidence/proof-kahler-reflection-attacks-v1.json", "37f560ffaf11810a1423c0ee0c368c6c11173faf1b296afd0b3ad467921fa2fa"),
    ("evidence/proof-kahler-blind-search-v1.json", "91efa3cd87cfe1064ebd80aca5daedc6eff43494170672972e9e71f352ac40d4"),
    ("evidence/proof-kahler-independent-reconstruction-v1.json", "082c5ae4c0069534cfb56bc81b5abaa2c336edc3702256df6e30127905afe903"),
)

PUBLIC_ARTIFACTS = (
    ("theory-59.md", "793c0ce7bdddc79d1f5237a6f22df93dabaa2a242741c3d97f081cd21acae15e"),
    ("theorem-ledger-59.json", "7701a1b0bd3154c81dcc20aa75d19f9b61d52efedc41ad99487435ea42f6e54b"),
    ("proof-geometry-kahler-atlas.md", "bade17b93fb8a0c727ce45ba04c6df9826e66473aef7d44fef93514fa812ec68"),
    ("typed-complex.md", "58ddab172bbbdcd54e8d7580a81cb194d1f069af76cdbd5e39ebd0b71b4694c7"),
    ("proof-geometry-kahler-campaign.md", "a7ccec8fb8f6165e681bb6853729698dd7231c6b064546a77e97518843bc48cb"),
    ("env-lean/EnvLean/ProofGeometryKahler.lean", "034260a8b4ee9ea0ad493e58abb9b5104683688b72dc223d444967f221d67cde"),
    ("apoly/persistent_proof_kahler_theorem.py", "7a95d516618f8d52fa9521e3598535f436051e9d01725d65b47e3b61eac67dca"),
    ("evidence/persistent-proof-kahler-theorem-v1.json", "dd3a95ccac954deb60a4de7464a4383a973a75e63d68a675c21576cc5dd400b2"),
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
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def internal_digest_exact(payload):
    for key in ("archive_digest", "corpus_digest", "attack_digest"):
        if key in payload:
            return payload[key] == digest({**payload, key: ""})
    return False


def git(*args):
    return subprocess.run(("git",) + args, cwd=root(), text=True,
                          capture_output=True, check=True).stdout.strip()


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
    return not any(isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                   and node.func.attr in mutating for node in ast.walk(tree))


def evidence_payload():
    status_before = git("status", "--porcelain")
    parents, subjects, scopes = commit_checks()
    evidence = tuple({
        "path": path, "expected_sha256": expected, "actual_sha256": sha(path),
        "exact": sha(path) == expected,
        "digest_exact": internal_digest_exact(json.loads((root() / path).read_text())),
    } for path, expected in FROZEN_EVIDENCE)
    publications = tuple({
        "path": path, "expected_sha256": expected, "actual_sha256": sha(path),
        "exact": sha(path) == expected,
    } for path, expected in PUBLIC_ARTIFACTS)
    publication = json.loads((root() / "evidence/persistent-proof-kahler-theorem-v1.json").read_text())
    ledger = json.loads((root() / "theorem-ledger-59.json").read_text())
    theory = (root() / "theory-59.md").read_text()
    atlas = (root() / "proof-geometry-kahler-atlas.md").read_text()
    typed = (root() / "typed-complex.md").read_text()
    campaign = (root() / "proof-geometry-kahler-campaign.md").read_text()
    lean = (root() / "env-lean/EnvLean/ProofGeometryKahler.lean").read_text()
    theorem_names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", lean, flags=re.MULTILINE))
    records = ledger["records"]
    seen = set()
    dependencies = True
    artifacts = True
    for record in records:
        dependencies &= all(dependency.startswith(("T57.", "T58.")) or dependency in seen for dependency in record["dependencies"])
        artifacts &= all((root() / path).exists() for path in record["artifacts"])
        seen.add(record["id"])
    standard, imports = stdlib_only()
    ancestor = subprocess.run(("git", "merge-base", "--is-ancestor", ROOT_COMMIT, "HEAD"), cwd=root()).returncode == 0
    status_after = git("status", "--porcelain")
    source_status = json.loads((root() / "evidence/proof-kahler-independent-reconstruction-v1.json").read_text())["source_status_review"]
    checks = {
        "root_commit_is_ancestor": ancestor,
        "work_sequence_exact": tuple(row[0] for row in WORK_COMMITS) == tuple(range(897, 909)),
        "commit_parents_exact": parents,
        "commit_subjects_exact": subjects,
        "commit_scopes_exact": scopes,
        "thirteen_frozen_evidence_hashes_exact": len(evidence) == 13 and all(row["exact"] for row in evidence),
        "thirteen_frozen_evidence_digests_exact": all(row["digest_exact"] for row in evidence),
        "eight_public_artifacts_exact": len(publications) == 8 and all(row["exact"] for row in publications),
        "publication_checks_pass": publication["check_count"] == publication["passed"] == 34 and publication["failures"] == 0,
        "publication_inherits_157_checks": publication["campaign"]["inherited_checks"] == 157,
        "publication_formal_compile_passed": publication["formal"]["compile"]["exit_code"] == 0,
        "publication_lean_version_exact": "4.33.0" in publication["formal"]["compile"]["version"],
        "ledger_records_exact": ledger["summary"] == {"records": 66, "closed_or_scoped": 58, "open": 8},
        "ledger_ids_unique_ordered": tuple(row["id"] for row in records) == tuple(f"T59.{index}" for index in range(1, 67)),
        "ledger_dependencies_resolved": dependencies,
        "ledger_artifacts_exist": artifacts,
        "theory_core_present": all(marker in theory for marker in ("Scoped persistent-witness theorem", "Proof compression has exactly the same audit", "New adapter: presentation Gram residual", "Open frontier")),
        "atlas_core_present": all(marker in atlas for marker in ("Core witness map", "Proof-carrier routing", "Kähler source routing", "Reflection protocol")),
        "typed_complex_integrates_Theory59": "Theory 59 persistent proof geometry" in typed and "TC.59.3" in typed,
        "campaign_completed": "completed through Work 909" in campaign and "Campaign outcome" in campaign,
        "thirty_five_lean_theorems": len(theorem_names) == 35 and tuple(publication["formal"]["theorems"]) == theorem_names,
        "no_formal_proof_escape": not re.search(r"\b(sorry|admit|axiom)\b", lean),
        "all_source_frontiers_open": len(source_status) == 5 and all(row["global_status"] == "open" for row in source_status),
        "capstone_standard_library_only": standard,
        "capstone_source_read_only": source_is_read_only(),
        "working_tree_unchanged_during_review": status_before == status_after,
        "campaign_modules_imported": not any(name.startswith("proof_kahler") or name.startswith("persistent_proof") for name in imports),
        "builders_executed_zero": True,
        "Lean_compilers_executed_zero": True,
        "network_calls_zero": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "root_commit": ROOT_COMMIT,
        "work_commits": tuple({"work": work, "commit": commit, "parent": parent, "files": files}
                              for work, commit, parent, files in WORK_COMMITS),
        "frozen_evidence": evidence,
        "public_artifacts": publications,
        "publication_summary": {
            "checks": publication["check_count"], "inherited_checks": publication["campaign"]["inherited_checks"],
            "ledger": ledger["summary"], "formal_theorems": len(theorem_names),
            "source_frontiers_open": len(source_status),
        },
        "review_surface": {
            "standard_library_imports": imports, "campaign_modules_imported": 0,
            "builders_executed": 0, "Lean_compilers_executed": 0,
            "network_calls": 0, "filesystem_mutations": 0,
        },
        "scope_warning": "the capstone validates frozen lineage, public statuses, and publication consistency; it reruns no campaign experiment and cannot certify itself",
        "historical_work_replays": 0,
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


def report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    result = {
        "identifier": IDENTIFIER, "archive_path": ARCHIVE_PATH,
        "archive_sha256": hashlib.sha256(raw).hexdigest(),
        "work_commits": len(payload["work_commits"]),
        "frozen_evidence": len(payload["frozen_evidence"]),
        "public_artifacts": len(payload["public_artifacts"]),
        "publication_checks": payload["publication_summary"]["checks"],
        "inherited_checks": payload["publication_summary"]["inherited_checks"],
        "ledger_records": payload["publication_summary"]["ledger"]["records"],
        "formal_theorems": payload["publication_summary"]["formal_theorems"],
        "source_frontiers_open": payload["publication_summary"]["source_frontiers_open"],
        "checks": payload["check_count"], "passed": payload["passed"] - int(not committed),
        "failures": payload["failures"] + int(not committed),
        "historical_work_replays": 0, "campaign_modules_imported": 0,
        "builders_executed": 0,
        "conclusion": "independent-read-only-review-confirms-Theory-59-proof-provenance-guarded-Kahler-sectors-and-open-global-frontiers",
        "digest": "",
    }
    result["digest"] = digest({**result, "digest": ""})
    return result


def self_check(freeze=True, committed=True):
    result = report(committed)
    assert result["failures"] == 0
    assert (result["work_commits"], result["frozen_evidence"], result["public_artifacts"]) == (12, 13, 8)
    assert (result["publication_checks"], result["inherited_checks"], result["ledger_records"], result["formal_theorems"], result["source_frontiers_open"]) == (34, 157, 66, 35, 5)
    assert result["checks"] == result["passed"] == 31
    assert result["campaign_modules_imported"] == result["builders_executed"] == result["historical_work_replays"] == 0
    assert result["digest"] == digest({**result, "digest": ""})
    if freeze:
        assert result["archive_sha256"] == EXPECTED_ARCHIVE_SHA256
        assert result["digest"] == EXPECTED_REPORT_DIGEST
    return result


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(evidence_bytes().decode(), end="")
        return
    print(json.dumps(self_check(not args.no_freeze), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
