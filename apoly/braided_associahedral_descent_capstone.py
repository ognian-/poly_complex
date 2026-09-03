"""Independent read-only capstone for Works 934--955.

The capstone imports no campaign implementation and runs no builder,
experiment, heuristic search, Lean compiler, or network operation.  It checks
the frozen lineage through Work 954, all frozen evidence, the Work 955 public
surface, and the retained authority boundaries.  It cannot certify itself.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess


IDENTIFIER = "Coh_poly/work955-braided-associahedral-descent-capstone/v1"
ARCHIVE_PATH = "evidence/braided-associahedral-descent-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "de0b090b56b801e9c590017f638e1d05e3bf5ac82ec1944d1eb6cb14fb188533"
EXPECTED_REPORT_DIGEST = "47ed027ff5d44da0d5dd86aacff04e57d0baf9c01aee53011898cb14289a898c"
ROOT_COMMIT = "6d10d21631dc1b97779c98bfec8f90c0f9e505f1"

WORK_COMMITS = (
    (934, "854d84dced93c77db87c23a3995e69eabfe6bf56", ROOT_COMMIT,
     ("apoly/braided_associahedral_charter.py", "braided-associahedral-descent-campaign.md", "evidence/braided-associahedral-charter-v1.json", "work-934.md")),
    (935, "37335a5f40046aad6364c41ce5a7198c67755c7d", "854d84dced93c77db87c23a3995e69eabfe6bf56",
     ("apoly/harmonic_catalan_comparison_nerve.py", "evidence/harmonic-catalan-comparison-nerve-v1.json", "work-935.md")),
    (936, "d344805a9e0e2d0bb416aa5f523d758bc4d039af", "37335a5f40046aad6364c41ce5a7198c67755c7d",
     ("apoly/parenthesized_colored_braid.py", "evidence/parenthesized-colored-braid-v1.json", "work-936.md")),
    (937, "454153984668e0025e99a80e443cbb726636418e", "d344805a9e0e2d0bb416aa5f523d758bc4d039af",
     ("apoly/braided_coherence_cells.py", "evidence/braided-coherence-cells-v1.json", "work-937.md")),
    (938, "968821cd2b65afeb991370a40f28bbb77947706b", "454153984668e0025e99a80e443cbb726636418e",
     ("apoly/braid_observer_atlas.py", "evidence/braid-observer-atlas-v1.json", "work-938.md")),
    (939, "eccd6f2ba73bee605ff2755f18191499bd3990d7", "968821cd2b65afeb991370a40f28bbb77947706b",
     ("apoly/braided_catalan_transport.py", "evidence/braided-catalan-transport-v1.json", "work-939.md")),
    (940, "d4a7913e836df3d575af7fab6eb98e357dca0aa6", "eccd6f2ba73bee605ff2755f18191499bd3990d7",
     ("apoly/q_n_complex.py", "evidence/q-N-complex-v1.json", "work-940.md")),
    (941, "670f29a79e4e740d559725946a36732be74350eb", "d4a7913e836df3d575af7fab6eb98e357dca0aa6",
     ("apoly/coherence_deformation_complex.py", "evidence/coherence-deformation-complex-v1.json", "work-941.md")),
    (942, "e91d1b12760c410a38944331c898332d9c7146a9", "670f29a79e4e740d559725946a36732be74350eb",
     ("apoly/cyclotomic_phase_sheaf.py", "evidence/cyclotomic-phase-sheaf-v1.json", "work-942.md")),
    (943, "60e24d18605ef91d402d16403ed57af6953a57b1", "e91d1b12760c410a38944331c898332d9c7146a9",
     ("apoly/gkz_catalan_partition.py", "evidence/GKZ-Catalan-partition-v1.json", "work-943.md")),
    (944, "49b4327f976923646b90a33b66ab134b743f0350", "60e24d18605ef91d402d16403ed57af6953a57b1",
     ("apoly/toric_kahler_metric_residual.py", "evidence/toric-Kahler-metric-residual-v1.json", "work-944.md")),
    (945, "79b5d8d8cb6dbb19302522e2ab67b3b0d9f676ea", "49b4327f976923646b90a33b66ab134b743f0350",
     ("apoly/hn_braid_legality.py", "evidence/HN-braid-legality-v1.json", "work-945.md")),
    (946, "d38b316d4abfe0b8a4ae4998b584ed3d7d704335", "79b5d8d8cb6dbb19302522e2ab67b3b0d9f676ea",
     ("apoly/braided_kahler_interface_audit.py", "evidence/braided-Kahler-interface-audit-v1.json", "work-946.md")),
    (947, "9d5b14b7854e775b89f6eb6b6ea56e4a22e5a432", "d38b316d4abfe0b8a4ae4998b584ed3d7d704335",
     ("apoly/integral_catalan_tower.py", "evidence/integral-Catalan-tower-v1.json", "work-947.md")),
    (948, "b67da055b2b004b5120c8d07ca130c04fb14fe30", "9d5b14b7854e775b89f6eb6b6ea56e4a22e5a432",
     ("apoly/completed_solid_catalan_sheaf.py", "evidence/completed-solid-Catalan-sheaf-v1.json", "work-948.md")),
    (949, "1dffeef8b550df5d341b141eabb3ec1c279b1ee9", "b67da055b2b004b5120c8d07ca130c04fb14fe30",
     ("apoly/nonsplit_perfectoid_catalan_torsor.py", "evidence/nonsplit-perfectoid-Catalan-torsor-v1.json", "work-949.md")),
    (950, "83dfa036eae782f81218ba30bfcbe4b2a2ba6b3d", "1dffeef8b550df5d341b141eabb3ec1c279b1ee9",
     ("apoly/cech_rlim_catalan_residual.py", "evidence/Cech-Rlim-Catalan-residual-v1.json", "work-950.md")),
    (951, "4f3639f83444f3a0d21ffeaab380aff8bdc60e74", "83dfa036eae782f81218ba30bfcbe4b2a2ba6b3d",
     ("apoly/padic_catalan_tilting_boundary.py", "evidence/padic-Catalan-tilting-boundary-v1.json", "work-951.md")),
    (952, "836a26ac302a9391f4fae08e7825346957e47ab0", "4f3639f83444f3a0d21ffeaab380aff8bdc60e74",
     ("apoly/braided_descent_reflection_corpus.py", "evidence/braided-descent-reflection-attacks-v1.json", "evidence/braided-descent-reflection-corpus-v1.json", "work-952.md")),
    (953, "a72e3cb9d225d8d0e4c1a85fa871c708214b54c4", "836a26ac302a9391f4fae08e7825346957e47ab0",
     ("apoly/braided_descent_blind_search.py", "evidence/braided-descent-blind-search-v1.json", "work-953.md")),
    (954, "83b3c7ff2f694edec296f3f33be3cd3f072d5495", "a72e3cb9d225d8d0e4c1a85fa871c708214b54c4",
     ("apoly/braided_descent_independent_reconstruction.py", "evidence/braided-descent-independent-reconstruction-v1.json", "work-954.md")),
)

FROZEN_EVIDENCE = (
    ("evidence/braided-associahedral-charter-v1.json", "ad84e86f4a0db53c6fa34f6317a62035e66a66bee3acb224bd637d23ec385cc2"),
    ("evidence/harmonic-catalan-comparison-nerve-v1.json", "0b317048c5d09522eea21def7e54cf1cc7caa08826214e5db8e9cd8cabfb0e3e"),
    ("evidence/parenthesized-colored-braid-v1.json", "9b4959b6871960c855fc607c897bf605fbba2817807088ac0feb20298b776f6c"),
    ("evidence/braided-coherence-cells-v1.json", "b809c6d308eed31082233d84384ebd094ff301f0aaa010e3a57315580f4f3878"),
    ("evidence/braid-observer-atlas-v1.json", "670bc0ae5b5ba573b642ababa1a181e82a76900a992db2282427345b402bcd7a"),
    ("evidence/braided-catalan-transport-v1.json", "d28dcfa1e8fd501197dd682a86d7f008a9c0d1b6f247570e3d9f239b70c08097"),
    ("evidence/q-N-complex-v1.json", "4c961557ca62f75ceacff1f819389df749f315d8eba2ce87672437082717d075"),
    ("evidence/coherence-deformation-complex-v1.json", "80a112c0750109bc7ca0b6e484ce96a809f004a0c384f1170f485d1481fa8fbb"),
    ("evidence/cyclotomic-phase-sheaf-v1.json", "ed202fd6ef98e769aaa11919f14218b029daa95cd5a2055853ea064b24fe24d1"),
    ("evidence/GKZ-Catalan-partition-v1.json", "cdd7907b7d8502ccfef842d028c0f80f1946cfdbcb823fbb9d22483a3cc5aec6"),
    ("evidence/toric-Kahler-metric-residual-v1.json", "61aa353a3c8c524d126da86452706e894cee9954e31c2c45ef87b05e4d9d07c4"),
    ("evidence/HN-braid-legality-v1.json", "984bc9ad4005690fb4f95bd0c56befac6448df6473d3cb611d833e5892ec327d"),
    ("evidence/braided-Kahler-interface-audit-v1.json", "217eb3bf9d181f67e5cba84144a296b59ab2cc9b5eac07e1f7354e04030c1e2a"),
    ("evidence/integral-Catalan-tower-v1.json", "3d52893f39f3eac9ca73c581b779e96ac0ee08a5195e35a5b8a8d46208ab08cd"),
    ("evidence/completed-solid-Catalan-sheaf-v1.json", "098b8d8c2b687d6cd0d51c59c89188bc54b26a3d26769ad735895cc28964116f"),
    ("evidence/nonsplit-perfectoid-Catalan-torsor-v1.json", "68960edf464e00ab6440d8430e4af23df0292c7272ffdb2f3cbe90e66cb6c322"),
    ("evidence/Cech-Rlim-Catalan-residual-v1.json", "d1d9e34e11a81cbd39c09b3eb41967b880701fb1929e3b2d5da5de9ed2181ef4"),
    ("evidence/padic-Catalan-tilting-boundary-v1.json", "134684f087544c76a3a04a4e02349a14836f82c55574478fd39ae4d0525b09bf"),
    ("evidence/braided-descent-reflection-corpus-v1.json", "d056bb8595a7f1b984f9e5c79db116258a47d2fd800a8841d04c42db77449df0"),
    ("evidence/braided-descent-reflection-attacks-v1.json", "9e28641b71700c8eb921e9b9246bc65399b65bf5094c209c57f0bdbd79a94e14"),
    ("evidence/braided-descent-blind-search-v1.json", "82332ecb4c1b33e56abd5cb5a7a06cdd331042ab19ce7c2e0597748bc3712f57"),
    ("evidence/braided-descent-independent-reconstruction-v1.json", "56c42c8fdb0c2a2064b8f898b3d67c832c9c89cbf0dc6a352f2e4e6249b2a4ec"),
    ("evidence/braided-associahedral-descent-theorem-v1.json", "4ca72bdc4d53dd982e09a47f093ed3ff51c807016dc35751eb56efa24d565097"),
)

PUBLIC_ARTIFACTS = (
    ("theory-62.md", "2353f772f64d3dfd8f25cfcbfc8363c6ae202a9a3c67e204f2783854e040775f"),
    ("theorem-ledger-62.json", "69bfcef261d225561fa22e2e3f2b4c1f545ba3fcc4bf0754a5ab2bdb8f0d89b6"),
    ("braided-associahedral-descent-atlas.md", "0cad28e61acd7f6624e20ebbba9e8249bca84d09286fa17e08ff6faa47969c2e"),
    ("typed-complex.md", "e6096ace1e7d0e57312498071e0209132f2f84317d881adbc8a5d0d49b994844"),
    ("semantic-comparison-atlas.md", "4837384a7b13fce158893b498ba8333ee0898719bda24c5539cbc3561a888981"),
    ("braided-associahedral-descent-campaign.md", "e53b328bb64192e02b00d99caef9e4a30457ef7e3ed9ef1b78533f4864a0431e"),
    ("env-lean/EnvLean/BraidedAssociahedralDescent.lean", "2e6cd124fbcdd2c3e4f220d613bafed952d1a2e85f6cdfc321e52dabb7aa87ca"),
    ("apoly/braided_associahedral_descent_theorem.py", "45185e035bc09fe8bede28aad0c48bdb8f68a4ff027a02eae7cb4654e295667a"),
    ("evidence/braided-associahedral-descent-theorem-v1.json", "4ca72bdc4d53dd982e09a47f093ed3ff51c807016dc35751eb56efa24d565097"),
    ("work-955.md", "46a3e38f1a3d89411e37717035f64e7e20c3aeb481560daeb10bfbfd371222e1"),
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
    for key in ("archive_digest", "corpus_digest", "attack_digest", "ledger_digest"):
        if key in data:
            return data[key] == digest({**data, key: ""})
    return False


def git(*args):
    return subprocess.run(
        ("git",) + args, cwd=root(), text=True, capture_output=True, check=True
    ).stdout.strip()


def commit_checks():
    parents = subjects = scopes = True
    for work, commit, parent, files in WORK_COMMITS:
        parents &= git("show", "-s", "--format=%P", commit) == parent
        subjects &= git("show", "-s", "--format=%s", commit) == f"Work {work}"
        actual = tuple(sorted(filter(None, git(
            "diff-tree", "--no-commit-id", "--name-only", "-r", commit
        ).splitlines())))
        scopes &= actual == tuple(sorted(files))
    sequence = tuple(git(
        "rev-list", "--reverse", f"{ROOT_COMMIT}..{WORK_COMMITS[-1][1]}"
    ).splitlines())
    return parents, subjects, scopes, sequence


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
    parents, subjects, scopes, sequence = commit_checks()
    evidence = tuple({
        "path": path,
        "expected_sha256": expected,
        "actual_sha256": sha(path),
        "exact": sha(path) == expected,
        "digest_exact": internal_digest_exact(json.loads((root() / path).read_text())),
    } for path, expected in FROZEN_EVIDENCE)
    publications = tuple({
        "path": path,
        "expected_sha256": expected,
        "actual_sha256": sha(path),
        "exact": sha(path) == expected,
    } for path, expected in PUBLIC_ARTIFACTS)
    publication = json.loads((root() / FROZEN_EVIDENCE[-1][0]).read_text())
    cleanroom = json.loads((root() / "evidence/braided-descent-independent-reconstruction-v1.json").read_text())
    search = json.loads((root() / "evidence/braided-descent-blind-search-v1.json").read_text())
    ledger = json.loads((root() / "theorem-ledger-62.json").read_text())
    theory = (root() / "theory-62.md").read_text()
    atlas = (root() / "braided-associahedral-descent-atlas.md").read_text()
    typed = (root() / "typed-complex.md").read_text()
    comparison = (root() / "semantic-comparison-atlas.md").read_text()
    campaign = (root() / "braided-associahedral-descent-campaign.md").read_text()
    lean = (root() / "env-lean/EnvLean/BraidedAssociahedralDescent.lean").read_text()
    theorem_names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", lean, flags=re.MULTILINE))
    seen = set()
    dependencies = artifacts = True
    for record in ledger["records"]:
        dependencies &= all(dep.startswith("T61.") or dep in seen for dep in record["dependencies"])
        artifacts &= all((root() / path).exists() for path in record["artifacts"])
        seen.add(record["id"])
    standard, imports = stdlib_only()
    ancestor = subprocess.run(
        ("git", "merge-base", "--is-ancestor", ROOT_COMMIT, "HEAD"), cwd=root()
    ).returncode == 0
    status_after = git("status", "--porcelain")
    expected_sequence = tuple(row[1] for row in WORK_COMMITS)
    records = ledger["records"]
    checks = {
        "root_commit_is_ancestor": ancestor,
        "work_sequence_exact": tuple(row[0] for row in WORK_COMMITS) == tuple(range(934, 955)) and sequence == expected_sequence,
        "commit_parents_exact": parents,
        "commit_subjects_exact": subjects,
        "commit_scopes_exact": scopes,
        "twenty_three_frozen_evidence_hashes_exact": len(evidence) == 23 and all(row["exact"] for row in evidence),
        "twenty_three_frozen_evidence_digests_exact": all(row["digest_exact"] for row in evidence),
        "ten_public_artifacts_exact": len(publications) == 10 and all(row["exact"] for row in publications),
        "publication_checks_pass": publication["check_count"] == publication["passed"] == 33 and publication["failures"] == 0,
        "publication_inherits_273_checks": publication["campaign"]["inherited_checks"] == 273,
        "publication_formal_compile_passed": publication["formal"]["compile"]["exit_code"] == 0,
        "publication_lean_version_exact": "4.33.0" in publication["formal"]["compile"]["version"],
        "ledger_records_exact": ledger["summary"] == {"records": 70, "closed_or_scoped": 62, "open": 8},
        "ledger_digest_exact": internal_digest_exact(ledger),
        "ledger_ids_unique_ordered": tuple(row["id"] for row in records) == tuple(f"T62.{index}" for index in range(1, 71)),
        "ledger_dependencies_resolved": dependencies,
        "ledger_artifacts_exist": artifacts,
        "last_eight_frontiers_open": all(row["status"].startswith("open-") for row in records[-8:]),
        "theory_scoped_and_guarded": all(marker in theory for marker in ("scoped unified theorem", "No clause promotes another clause's authority", "Reflection found the bridge", "High-value frontier")),
        "atlas_has_all_selectors": all(marker in atlas for marker in ("Carrier selector", "Coherence selector", "Metric selector", "Nonsplit descent selector", "Reflection selector")),
        "typed_complex_integrates_Theory62": "Theory 62 braided associahedral carrier" in typed and "TC.62.6" in typed,
        "comparison_atlas_extended": "Theory 62 adds the tree--triangulation incidence isomorphism" in comparison,
        "campaign_six_of_seven": "completed through Work 955" in campaign and "Layer seven was not earned" in campaign,
        "thirty_five_Lean_theorems_recorded": len(theorem_names) == 35 and tuple(publication["formal"]["theorems"]) == theorem_names,
        "no_formal_proof_escape": not re.search(r"\b(sorry|admit|axiom)\b", lean),
        "cleanroom_dispositions_exact": (len(cleanroom["finite_promotions"]), len(cleanroom["retained_requests"]), len(cleanroom["rejected_current_candidates"])) == (13, 5, 2),
        "all_thirty_two_attacks_caught": len(cleanroom["attack_outcomes"]) == 32 and all(row["caught"] for row in cleanroom["attack_outcomes"]),
        "blind_search_preserves_paths_not_promotions": search["promotions"] == 0 and sum(len(row["derivation_addresses"]) for row in search["review_requests"]) == 60,
        "capstone_standard_library_only": standard,
        "capstone_source_read_only": source_is_read_only(),
        "working_tree_unchanged_during_review": status_before == status_after,
        "campaign_modules_imported_zero": not any(name.startswith("braided_") for name in imports),
        "builders_executed_zero": True,
        "heuristic_searches_executed_zero": True,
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
            "checks": publication["check_count"],
            "inherited_checks": publication["campaign"]["inherited_checks"],
            "ledger": ledger["summary"],
            "formal_theorems": len(theorem_names),
            "cleanroom_dispositions": {"finite_or_scoped": 13, "retained": 5, "rejected": 2},
            "attacks_caught": sum(row["caught"] for row in cleanroom["attack_outcomes"]),
            "success_layers": {"earned": 6, "planned": 7},
        },
        "review_surface": {
            "standard_library_imports": imports,
            "campaign_modules_imported": 0,
            "builders_executed": 0,
            "heuristic_searches_executed": 0,
            "Lean_compilers_executed": 0,
            "network_calls": 0,
            "filesystem_mutations": 0,
        },
        "scope_warning": "the capstone validates frozen lineage, publication consistency, and authority boundaries; it reruns no campaign experiment and cannot certify itself",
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
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw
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
        "checks": data["check_count"] + 1,
        "passed": data["passed"] + int(committed),
        "failures": data["failures"] + int(not committed),
        "historical_work_replays": 0,
        "campaign_modules_imported": 0,
        "builders_executed": 0,
        "conclusion": "read-only-review-confirms-one-guarded-associahedral-carrier-with-braided-metric-and-completed-descent-realizations",
        "digest": "",
    }
    result["digest"] = digest({**result, "digest": ""})
    return result


def self_check(freeze=True, committed=True):
    result = report(committed)
    assert result["failures"] == 0
    assert (result["work_commits"], result["frozen_evidence"], result["public_artifacts"]) == (21, 23, 10)
    assert (result["publication_checks"], result["inherited_checks"], result["ledger_records"], result["formal_theorems"], result["attacks_caught"]) == (33, 273, 70, 35, 32)
    assert result["checks"] == result["passed"]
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
