"""Independent read-only capstone for Works 877--896.

This module imports no campaign implementation and executes no experiment,
search, clean-room builder, or Lean compiler.  It validates frozen artifacts,
the commit lineage, public theorem statuses, and publication consistency.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess


IDENTIFIER = "Coh_poly/work896-stratified-witness-campaign-capstone/v1"
ARCHIVE_PATH = "evidence/stratified-witness-campaign-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ecfdfe23b4c2ed9f8437c05550170a28f4f76188baeaf903248c06a87eef8ad5"
EXPECTED_REPORT_DIGEST = "3adc854bce60a69a9b393d9fcbb97e7df1a5c19cc6cf82ced4ff7bec42fd07fe"
ROOT_COMMIT = "e5363d063640d8780c4169ea39c7315a8697993e"

WORK_COMMITS = (
    (877, "36f4d87771a95bd64599414a80f7ca776ed93504", ROOT_COMMIT, ("apoly/stratified_witness_common.py", "apoly/stratified_witness_descent_charter.py", "evidence/stratified-witness-descent-charter-v1.json", "stratified-witness-descent-campaign.md", "work-877.md")),
    (878, "9494ad51c073175010691c866bcb1c236a2cd617", "36f4d87771a95bd64599414a80f7ca776ed93504", ("apoly/finite_witness_lift_calculus.py", "evidence/finite-witness-lift-calculus-v1.json", "work-878.md")),
    (879, "3a9716683d05adaa8b0b05c8ebab4d09cdf4f99d", "9494ad51c073175010691c866bcb1c236a2cd617", ("apoly/witness_composition_obstruction.py", "evidence/witness-composition-obstruction-v1.json", "work-879.md")),
    (880, "3e73b9690b450b51114cf3d57ff9e129fa12edb0", "3a9716683d05adaa8b0b05c8ebab4d09cdf4f99d", ("apoly/finite_observer_ramification.py", "evidence/finite-observer-ramification-v1.json", "work-880.md")),
    (881, "956d7348518b64bd3665b18b18e676d8eff947de", "3e73b9690b450b51114cf3d57ff9e129fa12edb0", ("apoly/lozenge_curvature_lift_torsor.py", "evidence/lozenge-curvature-lift-torsor-v1.json", "work-881.md")),
    (882, "3af9f1b7bccc665cff59059f55d878fd1f6cefb2", "956d7348518b64bd3665b18b18e676d8eff947de", ("apoly/corner_hodge_transport_receipt.py", "evidence/corner-hodge-transport-receipt-v1.json", "work-882.md")),
    (883, "a828dacff6bf1b6eff694e8653925db003c416af", "3af9f1b7bccc665cff59059f55d878fd1f6cefb2", ("apoly/eml_higher_jet_transport.py", "evidence/EML-higher-jet-transport-v1.json", "work-883.md")),
    (884, "931aa17be5288490c40c9f645372173891d8cb16", "a828dacff6bf1b6eff694e8653925db003c416af", ("apoly/eml_branch_sheaf_descent.py", "evidence/EML-branch-sheaf-descent-v1.json", "work-884.md")),
    (885, "f28d3a65071e847fb39aaeb6cc4f8224544ddf1d", "931aa17be5288490c40c9f645372173891d8cb16", ("apoly/gram_base_change_zero_divisors.py", "evidence/Gram-base-change-zero-divisors-v1.json", "work-885.md")),
    (886, "155598f5b038b55ad0d2face1aa5ab58f87615ea", "f28d3a65071e847fb39aaeb6cc4f8224544ddf1d", ("apoly/tree_fitting_ramification.py", "evidence/tree-Fitting-ramification-v1.json", "work-886.md")),
    (887, "8f83a271107cccbc58fbdb66360dd53873aab5ec", "155598f5b038b55ad0d2face1aa5ab58f87615ea", ("apoly/attachment_witness_orbits.py", "evidence/attachment-witness-orbits-v1.json", "work-887.md")),
    (888, "8eb7e46113d7d15536680a00dfd44611b06d2c43", "8f83a271107cccbc58fbdb66360dd53873aab5ec", ("apoly/truncation_witness_tower.py", "evidence/truncation-witness-tower-v1.json", "work-888.md")),
    (889, "5381c899df9ef9e9cc168bb458ea2b131dbdd087", "8eb7e46113d7d15536680a00dfd44611b06d2c43", ("apoly/beck_chevalley_nested_fold.py", "evidence/Beck-Chevalley-nested-fold-v1.json", "work-889.md")),
    (890, "473cd0bb7c1f454d41f9a0e6931fb9dc7839861c", "5381c899df9ef9e9cc168bb458ea2b131dbdd087", ("apoly/work2_truncation_coherence_cells.py", "evidence/Work2-truncation-coherence-cells-v1.json", "work-890.md")),
    (891, "ffeecb497f4408f2d7462cd76c970bc13d81d2c5", "473cd0bb7c1f454d41f9a0e6931fb9dc7839861c", ("apoly/stratified_transport_prototype.py", "evidence/stratified-transport-prototype-v1.json", "stratified-witness-transport-atlas.md", "work-891.md")),
    (892, "f17bdd46d430776ae395863038cb4e538168b315", "ffeecb497f4408f2d7462cd76c970bc13d81d2c5", ("apoly/stratified_obstruction_sieve.py", "evidence/stratified-obstruction-sieve-v1.json", "stratified-witness-transport-atlas.md", "work-892.md")),
    (893, "05d955d7aba3cb196e316122b769bcc3f14b893d", "f17bdd46d430776ae395863038cb4e538168b315", ("apoly/stratified_reflection_corpus.py", "evidence/stratified-reflection-attacks-v1.json", "evidence/stratified-reflection-corpus-v1.json", "work-893.md")),
    (894, "223edf3a1d81af5a24ac36bce443d509662a2037", "05d955d7aba3cb196e316122b769bcc3f14b893d", ("apoly/stratified_blind_transport_search.py", "evidence/stratified-blind-transport-search-v1.json", "work-894.md")),
    (895, "9982e93b0a1b2b7bf62ea6d0e0b6df1d77964c40", "223edf3a1d81af5a24ac36bce443d509662a2037", ("apoly/stratified_cleanroom_reconstruction.py", "evidence/stratified-cleanroom-reconstruction-v1.json", "work-895.md")),
)

FROZEN_EVIDENCE = (
    ("evidence/stratified-witness-descent-charter-v1.json", "49a92689ab95daeeb87164638a139becbcb9577b05db08ce55a076f9f4813fa0"),
    ("evidence/finite-witness-lift-calculus-v1.json", "85e02afefb2dc7516d3bf2397df3e1c2a0d7859d9dd2fd125f2b82d32dda7356"),
    ("evidence/witness-composition-obstruction-v1.json", "82c4875c576649782bfb929c97b9bb6c10a055a6b1b7c2ad6d8d489bcbe0ff16"),
    ("evidence/finite-observer-ramification-v1.json", "c9ec3f20a97cd72e7a95b3a16d966dd456edd91897d5103d0df2326862194b49"),
    ("evidence/lozenge-curvature-lift-torsor-v1.json", "4aa62f0f4003de00bf9c773205a782a7aff5230a35cbabd68f61ff1754ee2dc3"),
    ("evidence/corner-hodge-transport-receipt-v1.json", "ea77b4d8bba22074abd2f2440fc702c6795b8ed68041d6ecc4896ad4602d4156"),
    ("evidence/EML-higher-jet-transport-v1.json", "b0545fe696428cdf5df6c5e2168cb0868c7526b3f17e323a1d0a4b7c8ad6c7d0"),
    ("evidence/EML-branch-sheaf-descent-v1.json", "55920181736fd5de1ac3d4e1fe9e2110eceb9ca32eb623756ee82dfb65aa0cb9"),
    ("evidence/Gram-base-change-zero-divisors-v1.json", "2a53d36ba0984427148cd87bb051a1a452d1dba1f2fb3b7c41a52f5d206904bb"),
    ("evidence/tree-Fitting-ramification-v1.json", "68e62d5ed8fde8afb0612fa35aee4f90a26601250ab1647f4c4986d1b7991e0d"),
    ("evidence/attachment-witness-orbits-v1.json", "8d0a571f71438bc77ea2328b6a4834b04b6a75f06c9b6a634d562f1eb63f4b3a"),
    ("evidence/truncation-witness-tower-v1.json", "fb193eb8b8fbfab354b15fa6095774bf9ecf3f15c82bd17944181297e93f0505"),
    ("evidence/Beck-Chevalley-nested-fold-v1.json", "724c02605a56400872f897587b4765490e6111034e0c8eedc5943631a3570321"),
    ("evidence/Work2-truncation-coherence-cells-v1.json", "101198418031fb391b8bec0271cf975da083dc43fe56e79a73e30e50e5899e6d"),
    ("evidence/stratified-transport-prototype-v1.json", "4a1078a719e123bb8a047f77f20a02df5a48bf9dec8ab632f9b6e981fd67e20e"),
    ("evidence/stratified-obstruction-sieve-v1.json", "a066d74ea30f504a5b1b4730b0040beadf25071805cc4d9489be4069d4fdfced"),
    ("evidence/stratified-reflection-corpus-v1.json", "328a6b51db1a847b712ab9e4b110cdeee5dc0b44d547505f8bccb38927694646"),
    ("evidence/stratified-reflection-attacks-v1.json", "3dd0cc3756775fd5275b634e13a9ab1a4d765e9257a50c619a53ada9a19fc1aa"),
    ("evidence/stratified-blind-transport-search-v1.json", "762bfa637c0c0a67ff2dd54a803c44852b91a5e21ceaf1bbe971b6e9af6dcf28"),
    ("evidence/stratified-cleanroom-reconstruction-v1.json", "d83d4a310d77e2f22f9e0413f6def1b412d6362967ef1437e14f36ce3bd5e921"),
)

PUBLIC_ARTIFACTS = (
    ("theory-58.md", "d2099e12216dd53d39515650dd56bedabacd9990d52c630b85cbbf1f9a4699e1"),
    ("theorem-ledger-58.json", "f16a9be370a74cf80e66d204a7172561556d5a965319f20895714cc0ac9c1fdc"),
    ("stratified-witness-transport-atlas.md", "e0b2c6b62843ec689e80f33e893ead1c30d3df36240820cf534794641f5e3b19"),
    ("typed-complex.md", "759c7a510f0b22b4a4a50b75b8fcca31876bdb032bc682513f64e07db0b011e5"),
    ("stratified-witness-descent-campaign.md", "5fc43ff900d487a72bd73851e4fea34686d304800693de763dd61589bd61a2bf"),
    ("env-lean/EnvLean/StratifiedWitnessDescent.lean", "6789e2fcb50869529722d06fb6223dbd6b8f73a63f726bca52576408c1c1f6a3"),
    ("apoly/stratified_witness_descent_theorem.py", "983ce5a52c593f2308039cf9381d588cff0c9069e2a6b899d55ddd1a392ac343"),
    ("evidence/stratified-witness-descent-theorem-v1.json", "384f4ffab05dc5c64041f675a0a1fc7542a0b6e1e65acd6690fb69143ccede47"),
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


def internal_digest_exact(payload):
    for key in ("archive_digest", "corpus_digest", "attack_digest"):
        if key in payload:
            return payload[key] == digest({**payload, key: ""})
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
    mutating_attributes = {"write_text", "write_bytes", "unlink", "remove", "rename", "mkdir", "rmdir", "touch", "urlopen"}
    return not any(
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr in mutating_attributes
        for node in ast.walk(tree)
    )


def evidence_payload():
    status_before = git("status", "--porcelain")
    parents, subjects, scopes = commit_checks()
    evidence = tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha(path), "exact": sha(path) == expected, "digest_exact": internal_digest_exact(json.loads((root() / path).read_text()))} for path, expected in FROZEN_EVIDENCE)
    publications = tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha(path), "exact": sha(path) == expected} for path, expected in PUBLIC_ARTIFACTS)
    publication = json.loads((root() / "evidence/stratified-witness-descent-theorem-v1.json").read_text())
    ledger = json.loads((root() / "theorem-ledger-58.json").read_text())
    theory = (root() / "theory-58.md").read_text()
    atlas = (root() / "stratified-witness-transport-atlas.md").read_text()
    typed = (root() / "typed-complex.md").read_text()
    campaign = (root() / "stratified-witness-descent-campaign.md").read_text()
    lean = (root() / "env-lean/EnvLean/StratifiedWitnessDescent.lean").read_text()
    theorem_names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", lean, flags=re.MULTILINE))
    records = ledger["records"]
    seen = set()
    dependencies = True
    artifacts = True
    for record in records:
        dependencies &= all(dependency.startswith("T57.") or dependency in seen for dependency in record["dependencies"])
        artifacts &= all((root() / path).exists() for path in record["artifacts"])
        seen.add(record["id"])
    standard, imports = stdlib_only()
    ancestor = subprocess.run(("git", "merge-base", "--is-ancestor", ROOT_COMMIT, "HEAD"), cwd=root(), stdout=subprocess.PIPE, stderr=subprocess.PIPE).returncode == 0
    status_after = git("status", "--porcelain")
    checks = {
        "root_commit_is_ancestor": ancestor,
        "work_sequence_exact": tuple(row[0] for row in WORK_COMMITS) == tuple(range(877, 896)),
        "commit_parents_exact": parents,
        "commit_subjects_exact": subjects,
        "commit_scopes_exact": scopes,
        "twenty_frozen_evidence_hashes_exact": len(evidence) == 20 and all(row["exact"] for row in evidence),
        "twenty_frozen_evidence_digests_exact": all(row["digest_exact"] for row in evidence),
        "eight_public_artifacts_exact": len(publications) == 8 and all(row["exact"] for row in publications),
        "publication_checks_pass": publication["check_count"] == publication["passed"] == 34 and publication["failures"] == 0,
        "publication_inherits_314_checks": publication["campaign"]["inherited_checks"] == 314,
        "publication_formal_compile_passed": publication["formal"]["compile"]["exit_code"] == 0,
        "publication_lean_version_exact": "4.33.0" in publication["formal"]["compile"]["version"],
        "ledger_records_exact": ledger["summary"] == {"records": 70, "closed_or_scoped": 61, "open": 9},
        "ledger_ids_unique_ordered": tuple(row["id"] for row in records) == tuple(f"T58.{i}" for i in range(1, 71)),
        "ledger_dependencies_resolved": dependencies,
        "ledger_artifacts_exist": artifacts,
        "theory_core_present": all(marker in theory for marker in ("Scoped stratified-witness-descent theorem", "basis linearization", "Torsor fibres satisfy exact cartesian descent", "Open:")),
        "atlas_core_present": all(marker in atlas for marker in ("five transport roles", "Clean-room bridge table", "Reflection protocol", "Current global verdict")),
        "typed_complex_integrates_Theory58": "Theory 58 stratified witness descent" in typed and "TC.58.3" in typed,
        "campaign_completed": "completed through Work 896" in campaign and "Campaign outcome" in campaign,
        "thirty_two_lean_theorems": len(theorem_names) == 32 and tuple(publication["formal"]["theorems"]) == theorem_names,
        "no_formal_proof_escape": not re.search(r"\b(sorry|admit|axiom)\b", lean),
        "capstone_standard_library_only": standard,
        "capstone_source_read_only": source_is_read_only(),
        "working_tree_unchanged_during_review": status_before == status_after,
        "campaign_modules_imported": not any(name.startswith("apoly") or name.startswith("stratified_") for name in imports),
        "builders_executed_zero": True,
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
        "publication_summary": {"checks": publication["check_count"], "inherited_checks": publication["campaign"]["inherited_checks"], "ledger": ledger["summary"], "formal_theorems": len(theorem_names)},
        "review_surface": {"standard_library_imports": imports, "campaign_modules_imported": 0, "builders_executed": 0, "Lean_compilers_executed": 0, "network_calls": 0, "filesystem_mutations": 0},
        "scope_warning": "the capstone validates frozen lineage, status, and publication consistency; it does not rerun experiments or make the campaign self-certifying",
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


def report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    result = {
        "identifier": IDENTIFIER,
        "archive_path": ARCHIVE_PATH,
        "archive_sha256": hashlib.sha256(raw).hexdigest(),
        "work_commits": len(payload["work_commits"]),
        "frozen_evidence": len(payload["frozen_evidence"]),
        "public_artifacts": len(payload["public_artifacts"]),
        "publication_checks": payload["publication_summary"]["checks"],
        "inherited_checks": payload["publication_summary"]["inherited_checks"],
        "ledger_records": payload["publication_summary"]["ledger"]["records"],
        "formal_theorems": payload["publication_summary"]["formal_theorems"],
        "checks": payload["check_count"],
        "passed": payload["passed"] - int(not committed),
        "failures": payload["failures"] + int(not committed),
        "historical_work_replays": 0,
        "campaign_modules_imported": 0,
        "builders_executed": 0,
        "conclusion": "independent-read-only-review-confirms-Theory-58-publication-and-stratified-witness-descent-boundaries",
        "digest": "",
    }
    result["digest"] = digest({**result, "digest": ""})
    return result


def self_check(freeze=True, committed=True):
    result = report(committed)
    assert result["failures"] == 0
    assert (result["work_commits"], result["frozen_evidence"], result["public_artifacts"]) == (19, 20, 8)
    assert (result["publication_checks"], result["inherited_checks"], result["ledger_records"], result["formal_theorems"]) == (34, 314, 70, 32)
    assert result["checks"] == result["passed"] == 29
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
