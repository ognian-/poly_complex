"""Independent read-only capstone for Works 956--978.

The capstone imports no campaign implementation and runs no builder,
experiment, heuristic search, Lean compiler, or network operation.  It checks
the exact committed lineage through Work 977, frozen evidence, Work 978's
public surface, and retained authority boundaries.  It cannot certify its own
commit.
"""
from __future__ import annotations

import argparse
import ast
from dataclasses import dataclass, asdict, replace
import hashlib
import json
from pathlib import Path
import re
import subprocess


IDENTIFIER = "Coh_poly/work978-residual-Segal-fibration-capstone/v1"
ARCHIVE_PATH = "evidence/residual-Segal-fibration-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7ce9b4e90c2c9a330639c6035f63292739babf21f34045e04246add472cb2787"
EXPECTED_REPORT_DIGEST = "075e9487004a751d36774611aeb95c8937d9173bcb0bd0ba6074e72f4b558acf"
ROOT_COMMIT = "6057ac883b261a0768809f6b9113a5a6d56bdfc3"

WORK_COMMITS = (
    (956, "a7eb72d72ea678023eb671201164650a5d44c3ac", ROOT_COMMIT, ("apoly/residual_segal_charter.py", "evidence/residual-segal-charter-v1.json", "residual-segal-fibration-campaign.md", "work-956.md")),
    (957, "e4efa304d6beb8cec9e0add142959fa4efb629ac", "a7eb72d72ea678023eb671201164650a5d44c3ac", ("apoly/operadic_associahedral_carrier.py", "evidence/operadic-associahedral-carrier-v1.json", "work-957.md")),
    (958, "b0ce76305cffafa7096e588a762be95df5c7e7d4", "e4efa304d6beb8cec9e0add142959fa4efb629ac", ("apoly/residual_segal_base.py", "evidence/residual-segal-base-v1.json", "work-958.md")),
    (959, "f3ba20df4a40ab7b0aa25eb11e16155a63ea7db5", "b0ce76305cffafa7096e588a762be95df5c7e7d4", ("apoly/work2_residual_segal_section.py", "evidence/work2-residual-Segal-section-v1.json", "work-959.md")),
    (960, "4e887b93686f8688ade8e3034c69465896c01308", "f3ba20df4a40ab7b0aa25eb11e16155a63ea7db5", ("apoly/etp_residual_segal_section.py", "evidence/ETP-residual-Segal-section-v1.json", "work-960.md")),
    (961, "918b73606a13b27662a792f1b35f5f42fdf6a07c", "4e887b93686f8688ade8e3034c69465896c01308", ("apoly/eml_residual_connection.py", "evidence/EML-residual-connection-v1.json", "work-961.md")),
    (962, "96606710cbaf66e64aa717fbc58ff3a4c906102a", "918b73606a13b27662a792f1b35f5f42fdf6a07c", ("apoly/semantic_connection_classification.py", "evidence/semantic-connection-classification-v1.json", "work-962.md")),
    (963, "2d4cce7d38e6f3f836edff5f0e291fb606842c87", "96606710cbaf66e64aa717fbc58ff3a4c906102a", ("apoly/conditional_covariance_residual.py", "evidence/conditional-covariance-residual-v1.json", "work-963.md")),
    (964, "638c61deb56d5f5104039cd2f01d1475e3e241c4", "2d4cce7d38e6f3f836edff5f0e291fb606842c87", ("apoly/schur_gkz_residual_bridge.py", "evidence/Schur-GKZ-residual-bridge-v1.json", "work-964.md")),
    (965, "ff914a8b39d18bd854fe1f3148d683027a0e5384", "638c61deb56d5f5104039cd2f01d1475e3e241c4", ("apoly/smooth_gkz_rank_strata.py", "evidence/smooth-GKZ-rank-strata-v1.json", "work-965.md")),
    (966, "e4e3500517a06cd583a55107e012113eef1b48c2", "ff914a8b39d18bd854fe1f3148d683027a0e5384", ("apoly/factor_orbit_descent.py", "evidence/factor-orbit-descent-v1.json", "work-966.md")),
    (967, "3ca2a7e75630eadcab8c91823bb3fe75d9826b96", "e4e3500517a06cd583a55107e012113eef1b48c2", ("apoly/symmetric_factor_ramification.py", "evidence/symmetric-factor-ramification-v1.json", "work-967.md")),
    (968, "19d2d8537a0ddacbf63628c4d60d8c70753d8392", "3ca2a7e75630eadcab8c91823bb3fe75d9826b96", ("apoly/typed_q_cech_refinement.py", "evidence/typed-q-Cech-refinement-v1.json", "work-968.md")),
    (969, "371b73189a807fa991d0f68dc8284bcc2f514ee3", "19d2d8537a0ddacbf63628c4d60d8c70753d8392", ("apoly/nonabelian_factor_catalan_descent.py", "evidence/nonabelian-factor-Catalan-descent-v1.json", "work-969.md")),
    (970, "a87cd86a1284ce9430c8b192a7aaf88e74314bdb", "371b73189a807fa991d0f68dc8284bcc2f514ee3", ("apoly/witt_catalan_reconstruction.py", "evidence/Witt-Catalan-reconstruction-v1.json", "work-970.md")),
    (971, "5b22509450d70802c5e3f0e096640a40cd5676f5", "a87cd86a1284ce9430c8b192a7aaf88e74314bdb", ("apoly/associahedral_path_integral_dynamics.py", "evidence/associahedral-path-integral-dynamics-v1.json", "work-971.md")),
    (972, "b01e948e9f1d9e2eb982af8ec53225311c5d02bb", "5b22509450d70802c5e3f0e096640a40cd5676f5", ("apoly/associahedral_harmonic_residual.py", "evidence/associahedral-harmonic-residual-v1.json", "work-972.md")),
    (973, "5e79715c45edf642405d0895d6a6f23e7b80a6b3", "b01e948e9f1d9e2eb982af8ec53225311c5d02bb", ("apoly/kahler_frontier_reaudit.py", "evidence/Kahler-frontier-reaudit-v1.json", "work-973.md")),
    (974, "be9f6e317d5164078530877147ce82c08067d8f3", "5e79715c45edf642405d0895d6a6f23e7b80a6b3", ("apoly/residual_segal_reflection_corpus.py", "evidence/residual-Segal-reflection-attacks-v1.json", "evidence/residual-Segal-reflection-corpus-v1.json", "work-974.md")),
    (975, "52516b2e4dceae53e24407321113e9926fdeae35", "be9f6e317d5164078530877147ce82c08067d8f3", ("apoly/residual_segal_blind_search.py", "evidence/residual-Segal-blind-search-v1.json", "work-975.md")),
    (976, "dda5e76b8eb25249c18cb064abb82251eea0ae9c", "52516b2e4dceae53e24407321113e9926fdeae35", ("apoly/residual_segal_independent_reconstruction.py", "evidence/residual-Segal-independent-reconstruction-v1.json", "work-976.md")),
    (977, "93ae71f991d3a2d521e5d53bfca30b3fb5ce8977", "dda5e76b8eb25249c18cb064abb82251eea0ae9c", ("apoly/residual_segal_formal.py", "env-lean/EnvLean/ResidualSegalFibration.lean", "evidence/residual-Segal-formal-v1.json", "work-977.md")),
)

FROZEN_EVIDENCE = (
    ("evidence/residual-segal-charter-v1.json", "708d19ec94824cbcb02ce3606cb69d8a46b12148b41a12ac408d399968eefb92"),
    ("evidence/operadic-associahedral-carrier-v1.json", "1ba98f3b9342ba97377487e15a460550d4ace5dcd20497337b6f8b729b9a70ea"),
    ("evidence/residual-segal-base-v1.json", "5529afef8bf6cc446759d2ba392e8889e903d5a6c668e80d1a472f10a4f18424"),
    ("evidence/work2-residual-Segal-section-v1.json", "2bd9f259558d34802ec5720a823f0cd88228dc27fb47d04e006649999aa25c1c"),
    ("evidence/ETP-residual-Segal-section-v1.json", "6a8c7d1103a5f269b194dfe50df174087ecf44eb96ee0e143203cfeb380f0b83"),
    ("evidence/EML-residual-connection-v1.json", "5f06ee43974a8500eacb53ebf0d8bb07b2c734debe72c58b432a60ce0dba0c5f"),
    ("evidence/semantic-connection-classification-v1.json", "5e29451509ae2425faae8bf8bc300b8fda8c1176a3ddf3fefea9b867d3574be7"),
    ("evidence/conditional-covariance-residual-v1.json", "b9d170f08d47fd2adcf8f299cf29ab5d479545e4e8c1aa5c8bc4c58488f69d9b"),
    ("evidence/Schur-GKZ-residual-bridge-v1.json", "9d2823ee828d509aa4c98ad4cd8350c3c20d27b12af5c32915f29a8abf3a2078"),
    ("evidence/smooth-GKZ-rank-strata-v1.json", "2df0762c2488d3e1e7f3bf881fd7dab8d758c868f24d5817b047c5107cf8836c"),
    ("evidence/factor-orbit-descent-v1.json", "246bc67227c93c40c3a3e076b462ba7f8c5cfeadcb0b0eb2789e93a29a4935d1"),
    ("evidence/symmetric-factor-ramification-v1.json", "891b4ec1762daa85543c766d6343d18f0f0664f39a343d56ef4ba37460a06955"),
    ("evidence/typed-q-Cech-refinement-v1.json", "b03e3d2c5f50a8d482da0728b1e86efe0b4efee966fdfa2a0ffc671abf260edb"),
    ("evidence/nonabelian-factor-Catalan-descent-v1.json", "57a63ac6c0d1d7a784395ed88707c00267f2d414dde8f19cb64617f5945ef852"),
    ("evidence/Witt-Catalan-reconstruction-v1.json", "b833088f6474314103f341f9f1c7056e98eea79798c9de8219fe8c8edd7a4445"),
    ("evidence/associahedral-path-integral-dynamics-v1.json", "a7046aad9165f112e3dd6015db3a5ffbe1431e5754d0558b631187967b069f00"),
    ("evidence/associahedral-harmonic-residual-v1.json", "48b3f50b0c46251679e8342fbb5215674371a1dd1f5dfead707aefad5cfce170"),
    ("evidence/Kahler-frontier-reaudit-v1.json", "a7a3dada40b71e6758f3f905c5fcdd9de66aa306c075b8647246962caaf98c76"),
    ("evidence/residual-Segal-reflection-corpus-v1.json", "cfbd2e72be787eba343181da5ebceec5ff30aaf9b0a112b3ad80c3e4e5c4b3a7"),
    ("evidence/residual-Segal-reflection-attacks-v1.json", "3e8442195ebb8b5d59b690bccc2bbeb82bd158db96d1681cfdac4d7ee785af95"),
    ("evidence/residual-Segal-blind-search-v1.json", "c2c4eed070b44aca7066c0937e57e6efbaab35357fb97acf591f5633a0185b51"),
    ("evidence/residual-Segal-independent-reconstruction-v1.json", "98337faa0aeff4990d67028fc5b82ca53d52adbc4c6e137ff682427774a709ad"),
    ("evidence/residual-Segal-formal-v1.json", "f1a4dca5a3cb403a2c8956dfa6219449302cfa2e18acd347ad6121454f0896c5"),
    ("evidence/residual-Segal-fibration-theorem-v1.json", "9874e407f3e59b4c3c65313285fa6e5747bfaacb88f3fbc583244a4da9d9dbea"),
)

PUBLIC_ARTIFACTS = (
    ("theory-63.md", "a2e752de9d0df53b755140a7e9d61703d0e11c59995584b73c710d14bf5db55a"),
    ("theorem-ledger-63.json", "9e1974c9b00ada8e604659f79002b16e5981324349fcd3b521098c9002199c39"),
    ("residual-segal-fibration-atlas.md", "33b0cb9cacf84438d963ac59e26e59024233318eae7c762e55fbd2983855452b"),
    ("typed-complex.md", "6d7b07923fa50ab660872459b3ac8b3d202dd42b46ee270a1468ad767bfc843d"),
    ("operation-fold-geometry.md", "4d9b3505b241131f54ebb07a699819193658545cc08b328c11e190db13884a35"),
    ("semantic-comparison-atlas.md", "e456f68014deaa6a6645c0d4d16f3c3f856a6fec70d0d37db73a671391a90a96"),
    ("residual-segal-fibration-campaign.md", "6d179e9e11ec110abf446951e90f187b9f5090d5bbb7fbf8d1241e0fcb35826a"),
    ("env-lean/EnvLean/ResidualSegalFibration.lean", "6451bb8c33a321dda412224c4f3fd3fbcd5754c15a88048880607e1d3a1898c7"),
    ("apoly/residual_segal_fibration_theorem.py", "5e91c01ceb5b20520fb383aa0cbd3164e6f0cdab5820aa8b3c292002be07b452"),
    ("evidence/residual-Segal-fibration-theorem-v1.json", "9874e407f3e59b4c3c65313285fa6e5747bfaacb88f3fbc583244a4da9d9dbea"),
    ("evidence/residual-Segal-formal-v1.json", "f1a4dca5a3cb403a2c8956dfa6219449302cfa2e18acd347ad6121454f0896c5"),
    ("work-978.md", "e18bc8c881f2776e157cfd6ab6819f59e393249f452bcee145a37ae6472160d7"),
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return canonical(asdict(value))
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode()).hexdigest()


def sha(path):
    return hashlib.sha256((root() / path).read_bytes()).hexdigest()


def internal_digest_exact(data):
    for key in ("archive_digest", "corpus_digest", "attack_digest", "ledger_digest"):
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
        actual = tuple(sorted(filter(None, git(
            "diff-tree", "--no-commit-id", "--name-only", "-r", commit,
        ).splitlines())))
        scopes &= actual == tuple(sorted(files))
    sequence = tuple(git(
        "rev-list", "--reverse", f"{ROOT_COMMIT}..{WORK_COMMITS[-1][1]}",
    ).splitlines())
    return parents, subjects, scopes, sequence


def stdlib_only():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    allowed = {
        "__future__", "argparse", "ast", "dataclasses", "hashlib",
        "json", "pathlib", "re", "subprocess",
    }
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported.add(node.module.split(".")[0])
    return imported <= allowed, tuple(sorted(imported))


def source_is_read_only():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    mutating = {
        "write_text", "write_bytes", "unlink", "remove", "rename",
        "mkdir", "rmdir", "touch", "urlopen", "open_connection",
    }
    return not any(
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr in mutating
        for node in ast.walk(tree)
    )


def subprocess_is_git_only():
    source = Path(__file__).read_text(encoding="utf-8")
    forbidden = (
        "subprocess.run((\"python", "subprocess.run((\"lean",
        "subprocess.run((\"lake", "subprocess.run((\"curl",
        "subprocess.run((\"wget",
    )
    return all(marker not in source for marker in forbidden)


def evidence_payload():
    status_before = git("status", "--porcelain")
    parents, subjects, scopes, sequence = commit_checks()
    evidence = tuple({
        "path": path,
        "expected_sha256": expected,
        "actual_sha256": sha(path),
        "exact": sha(path) == expected,
        "digest_exact": internal_digest_exact(json.loads((root() / path).read_text(encoding="utf-8"))),
    } for path, expected in FROZEN_EVIDENCE)
    publications = tuple({
        "path": path,
        "expected_sha256": expected,
        "actual_sha256": sha(path),
        "exact": sha(path) == expected,
    } for path, expected in PUBLIC_ARTIFACTS)
    publication = json.loads((root() / "evidence/residual-Segal-fibration-theorem-v1.json").read_text(encoding="utf-8"))
    formal = json.loads((root() / "evidence/residual-Segal-formal-v1.json").read_text(encoding="utf-8"))
    cleanroom = json.loads((root() / "evidence/residual-Segal-independent-reconstruction-v1.json").read_text(encoding="utf-8"))
    search = json.loads((root() / "evidence/residual-Segal-blind-search-v1.json").read_text(encoding="utf-8"))
    kahler = json.loads((root() / "evidence/Kahler-frontier-reaudit-v1.json").read_text(encoding="utf-8"))
    ledger = json.loads((root() / "theorem-ledger-63.json").read_text(encoding="utf-8"))
    theory = (root() / "theory-63.md").read_text(encoding="utf-8")
    atlas = (root() / "residual-segal-fibration-atlas.md").read_text(encoding="utf-8")
    typed = (root() / "typed-complex.md").read_text(encoding="utf-8")
    fold = (root() / "operation-fold-geometry.md").read_text(encoding="utf-8")
    campaign = (root() / "residual-segal-fibration-campaign.md").read_text(encoding="utf-8")
    lean = (root() / "env-lean/EnvLean/ResidualSegalFibration.lean").read_text(encoding="utf-8")
    theorem_names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", lean, flags=re.MULTILINE))
    seen = set()
    dependencies = artifacts = True
    for record in ledger["records"]:
        dependencies &= all(dep.startswith("T62.") or dep in seen for dep in record["dependencies"])
        artifacts &= all((root() / path).exists() for path in record["artifacts"])
        seen.add(record["id"])
    standard, imports = stdlib_only()
    ancestor = subprocess.run(
        ("git", "merge-base", "--is-ancestor", ROOT_COMMIT, "HEAD"),
        cwd=root(), capture_output=True,
    ).returncode == 0
    status_after = git("status", "--porcelain")
    expected_sequence = tuple(row[1] for row in WORK_COMMITS)
    checks = {
        "root_commit_is_ancestor": ancestor,
        "work_sequence_exact": tuple(row[0] for row in WORK_COMMITS) == tuple(range(956, 978)) and sequence == expected_sequence,
        "commit_parents_exact": parents,
        "commit_subjects_exact": subjects,
        "commit_scopes_exact": scopes,
        "twenty_four_frozen_evidence_hashes_exact": len(evidence) == 24 and all(row["exact"] for row in evidence),
        "twenty_four_frozen_evidence_digests_exact": all(row["digest_exact"] for row in evidence),
        "twelve_public_artifacts_exact": len(publications) == 12 and all(row["exact"] for row in publications),
        "publication_checks_pass": publication["check_count"] == publication["passed"] == 29 and publication["failures"] == 0,
        "publication_inherits_286_checks": publication["campaign"]["inherited_checks"] == 286,
        "publication_earns_nine_layers": publication["campaign"]["success_layers_earned"] == 9,
        "ledger_summary_exact": ledger["summary"] == {"records": 105, "closed_or_scoped": 95, "open": 10},
        "ledger_digest_exact": internal_digest_exact(ledger),
        "ledger_ids_unique_ordered": tuple(row["id"] for row in ledger["records"]) == tuple(f"T63.{index}" for index in range(1, 106)),
        "ledger_dependencies_resolved": dependencies,
        "ledger_artifacts_exist": artifacts,
        "last_ten_frontiers_open": all(row["status"].startswith("open-") for row in ledger["records"][-10:]),
        "theory_scoped_and_guarded": all(marker in theory for marker in ("Residual Segal atlas theorem", "No clause promotes another clause's authority", "All 29", "High-value frontier")),
        "atlas_exposes_collar_and_projector": all(marker in atlas for marker in ("Operadic product/collar selector", "Residual-Gram selector", "Current open horns")),
        "typed_complex_integrated": "Theory 63 residual Segal atlas" in typed and "TC.63.3" in typed,
        "fold_geometry_integrated": "Theory 63: projector folds" in fold and "OFG.63.2" in fold,
        "campaign_completed": "completed through Work 978" in campaign and "Completion disposition" in campaign,
        "formal_receipt_passes": formal["check_count"] == formal["passed"] == 26 and formal["failures"] == 0,
        "formal_compile_was_frozen_in_Work977": formal["Lean_compilation"]["exit_code"] == 0 and "4.33.0" in formal["Lean_compilation"]["version"],
        "forty_nine_formal_theorems_recorded": len(theorem_names) == 49 and tuple(formal["theorem_names"]) == theorem_names,
        "no_formal_proof_escape": not re.search(r"\b(sorry|admit|axiom)\b", lean),
        "cleanroom_dispositions_exact": cleanroom["status_counts"] == {"proved-new-scoped": 5, "proved-separation": 2, "retained-request": 7, "verified-existing-scoped": 8},
        "all_thirty_six_attacks_caught": len(cleanroom["attack_decisions"]) == 36 and all(row["caught"] for row in cleanroom["attack_decisions"]),
        "blind_search_preserves_paths_not_promotions": search["promotion_count"] == 0 and search["derivation_count"] == 88,
        "Kahler_obligations_still_open": kahler["source_obligations_open"] == 29 and kahler["new_source_closures"] == 0,
        "capstone_standard_library_only": standard,
        "capstone_source_read_only": source_is_read_only(),
        "capstone_subprocess_is_git_only": subprocess_is_git_only(),
        "working_tree_unchanged_during_review": status_before == status_after,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "root_commit": ROOT_COMMIT,
        "work_commits": WORK_COMMITS,
        "frozen_evidence": evidence,
        "public_artifacts": publications,
        "stdlib_imports": imports,
        "formal_theorems": theorem_names,
        "ledger_summary": ledger["summary"],
        "cleanroom_summary": cleanroom["status_counts"],
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def payload_bytes(payload):
    return (json.dumps(canonical(payload), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    work_commits: int
    frozen_evidence: int
    public_artifacts: int
    ledger_records: int
    open_frontiers: int
    formal_theorems: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = evidence_payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return replace(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(data["work_commits"]), len(data["frozen_evidence"]),
        len(data["public_artifacts"]), data["ledger_summary"]["records"],
        data["ledger_summary"]["open"], len(data["formal_theorems"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "read-only-capstone-seals-the-exact-residual-Segal-lineage-public-atlas-projector-collar-and-ten-retained-frontiers-without-replay",
        "",
    ), digest="")


def sealed_report(check_committed=True):
    report = build_report(check_committed)
    return replace(report, digest=digest(report))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(evidence_payload()).decode(), end="")
        return
    report = sealed_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
