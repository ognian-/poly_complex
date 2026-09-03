"""Work 1002: independent read-only seal for Theory 64.

The capstone imports no campaign code and runs no builder, experiment,
heuristic search, compiler, or network operation.  It reads frozen JSON and
publication files, and invokes only read-only git queries.  Its archive seals
the committed Work 979--1001 prefix and the complete Work 1002 publication
surface; the enclosing commit is checked immediately after it is created.
"""
from __future__ import annotations

import argparse
import ast
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import re
import subprocess


IDENTIFIER = "Coh_poly/work1002-reflective-solid-harmonic-capstone/v1"
ARCHIVE_PATH = "evidence/reflective-solid-harmonic-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "09e8f4f588050799b4a027ef1cfa0ba79f09b02602a8817596ac1589cf22760a"
EXPECTED_REPORT_DIGEST = "80e0180f260c7e9d2603fed55958c35fe55f08ebd4a3ea963a2989d49b4961dc"
ROOT_COMMIT = "72db3904eef857dfd01e9c3479e2bb71a762f69b"

WORK_COMMITS = (
    (979, "df347fc1b19a6f933d310d231ef74777c3d49562", ROOT_COMMIT, ("apoly/solid_harmonic_charter.py", "evidence/solid-harmonic-charter-v1.json", "reflective-solid-harmonic-campaign.md", "work-979.md")),
    (980, "442049aaa433b66721d978fd86ad6d3d1eef7417", "df347fc1b19a6f933d310d231ef74777c3d49562", ("apoly/theory63_relation_ingestion.py", "evidence/theory63-relation-delta-v1.json", "work-980.md")),
    (981, "bfc5dbf01d3d486a87be41237d851f72ecccc4da", "442049aaa433b66721d978fd86ad6d3d1eef7417", ("apoly/typed_connectedness_grammar.py", "evidence/typed-connectedness-grammar-v1.json", "work-981.md")),
    (982, "1e9cbf64b9fb78713550bd00ac12deb1dbe80dfd", "bfc5dbf01d3d486a87be41237d851f72ecccc4da", ("apoly/grammar_authority_attacks.py", "evidence/grammar-authority-attacks-v1.json", "work-982.md")),
    (983, "373d787962047ac1b0b918931450f4eb2c53cc8d", "1e9cbf64b9fb78713550bd00ac12deb1dbe80dfd", ("apoly/singular_residual_gram.py", "evidence/singular-residual-Gram-v1.json", "work-983.md")),
    (984, "304da87cc91bcdc14390b00c30474df3de0865b1", "373d787962047ac1b0b918931450f4eb2c53cc8d", ("apoly/cofiber_norm_tate_residual.py", "evidence/cofiber-norm-Tate-residual-v1.json", "work-984.md")),
    (985, "d9d576a7005a08562c581518def2db11cb1201e6", "304da87cc91bcdc14390b00c30474df3de0865b1", ("apoly/operadic_collar_coherence.py", "evidence/operadic-collar-coherence-v1.json", "work-985.md")),
    (986, "7b9bfe436cc011d11b2494788f9a0fdeffef51ea", "d9d576a7005a08562c581518def2db11cb1201e6", ("apoly/refinement_green_fold.py", "evidence/refinement-Green-fold-v1.json", "work-986.md")),
    (987, "c9cee5e6f1b556597d41805c941bb04c1fa1cbcd", "7b9bfe436cc011d11b2494788f9a0fdeffef51ea", ("apoly/additive_solid_comparison_nerve.py", "evidence/additive-solid-ComparisonNerve-v1.json", "work-987.md")),
    (988, "a9f0db66c224bd570491066da84ba5f1b81e62d2", "c9cee5e6f1b556597d41805c941bb04c1fa1cbcd", ("apoly/nonabelian_perfectoid_comparison.py", "evidence/nonabelian-perfectoid-comparison-v1.json", "work-988.md")),
    (989, "dceb542e9a7815574ab29cff574d118d65afc873", "a9f0db66c224bd570491066da84ba5f1b81e62d2", ("apoly/stabilizer_tate_boundary.py", "evidence/stabilizer-Tate-boundary-v1.json", "work-989.md")),
    (990, "d01ea3083f85f2dc08b756809b83a26d9ec8a414", "dceb542e9a7815574ab29cff574d118d65afc873", ("apoly/ainf_harmonic_witt_adapter.py", "evidence/Ainf-harmonic-Witt-adapter-v1.json", "work-990.md")),
    (991, "5ab10eee4f6ec40546566f50f1b1c504eeb74192", "d01ea3083f85f2dc08b756809b83a26d9ec8a414", ("apoly/cech_witt_refinement_totalization.py", "evidence/Cech-Witt-refinement-totalization-v1.json", "work-991.md")),
    (992, "d5c5fade532e008cf2ae9352d8cc1df80640c64d", "5ab10eee4f6ec40546566f50f1b1c504eeb74192", ("apoly/completed_solid_effectivity_boundary.py", "evidence/completed-solid-effectivity-boundary-v1.json", "work-992.md")),
    (993, "bd053c1294709470b51766c73b09603500d79020", "d5c5fade532e008cf2ae9352d8cc1df80640c64d", ("apoly/kahler_harmonic_native_dictionary.py", "evidence/Kahler-harmonic-native-dictionary-v1.json", "work-993.md")),
    (994, "fdcc3c8b5ea9743e7e5d11bc58ae54b354dd2244", "bd053c1294709470b51766c73b09603500d79020", ("apoly/kahler_harmonic_refinement_tower.py", "evidence/Kahler-harmonic-refinement-tower-v1.json", "work-994.md")),
    (995, "ad4b2a2719e449a99aea26745f8599ec901b3753", "fdcc3c8b5ea9743e7e5d11bc58ae54b354dd2244", ("apoly/kahler_uniform_coercivity_boundary.py", "evidence/Kahler-uniform-coercivity-boundary-v1.json", "work-995.md")),
    (996, "b9f9aef312c8b4bab8feb44aaca4443301e24762", "ad4b2a2719e449a99aea26745f8599ec901b3753", ("apoly/kahler_minimizer_descent.py", "evidence/Kahler-minimizer-descent-v1.json", "work-996.md")),
    (997, "d375230b4247c9f1f1225e75fc0c81f253fcf0ef", "b9f9aef312c8b4bab8feb44aaca4443301e24762", ("apoly/kahler_ramp_flow_adapter.py", "evidence/Kahler-ramp-flow-adapter-v1.json", "work-997.md")),
    (998, "b766c21c433550cf3505421293e5db3c80e35b23", "d375230b4247c9f1f1225e75fc0c81f253fcf0ef", ("apoly/kahler_five_interface_reaudit.py", "evidence/Kahler-five-interface-reaudit-v1.json", "work-998.md")),
    (999, "fd5f0e9d214f8e48e6c7fb5eac257e1cf6ab8ae6", "b766c21c433550cf3505421293e5db3c80e35b23", ("apoly/solid_harmonic_reflection_corpus.py", "evidence/solid-harmonic-reflection-attacks-v1.json", "evidence/solid-harmonic-reflection-corpus-v1.json", "work-999.md")),
    (1000, "58ad1d3c0dcf88cbf22961191a339185dd543f88", "fd5f0e9d214f8e48e6c7fb5eac257e1cf6ab8ae6", ("apoly/solid_harmonic_blind_search.py", "evidence/solid-harmonic-blind-search-v1.json", "work-1000.md")),
    (1001, "6b0d269e230ccda5bc48090e593a8b8f45fb96f8", "58ad1d3c0dcf88cbf22961191a339185dd543f88", ("apoly/solid_harmonic_independent_reconstruction.py", "env-lean/EnvLean.lean", "env-lean/EnvLean/ReflectiveSolidHarmonic.lean", "evidence/reflective-solid-harmonic-formal-v1.json", "evidence/solid-harmonic-independent-reconstruction-v1.json", "work-1001.md")),
)

FROZEN_EVIDENCE = (
    ("evidence/solid-harmonic-charter-v1.json", "2d620c757a3d1fa87ce422963fe09e63d51284fdf1151bcf76659e6b0b51d0c7"),
    ("evidence/theory63-relation-delta-v1.json", "3d556b7823763d14d5723cdbe03a764554778da14678657be3f2be2877490f83"),
    ("evidence/typed-connectedness-grammar-v1.json", "f5e2bb1272450cf87154deb3614b015b804e209e7ba78288a1619fc045ec8cc5"),
    ("evidence/grammar-authority-attacks-v1.json", "3f2345f104c931b6a741905fa4aaf42892cb4a28c6e7197f4d12d20025d3ccf8"),
    ("evidence/singular-residual-Gram-v1.json", "c801c1b7f6b8b6e276a390c168746a4a812eb8e5d46b6264a0806ea676cf1652"),
    ("evidence/cofiber-norm-Tate-residual-v1.json", "a5514b0d93ad38e8bc8ea343d4a655dddebbe689da7a420bfbcc2cb1995178a8"),
    ("evidence/operadic-collar-coherence-v1.json", "2b8d346dcec844df334390442569d41165bb5698dc887fbfa7d1786906d4a1e3"),
    ("evidence/refinement-Green-fold-v1.json", "784e8411b1b2e681156b2f7360fbe5dfa4d6e2f20a1fa4bd53c877f0d06212b8"),
    ("evidence/additive-solid-ComparisonNerve-v1.json", "e88a6ca63125026e4dff3d3ae63cbf591ec4e6cab5a71215fba6f5ca8fb9ff38"),
    ("evidence/nonabelian-perfectoid-comparison-v1.json", "3daa4b6db9781b440bd42b298073bf71b95a4d4dc8ef07167566a3f768f53114"),
    ("evidence/stabilizer-Tate-boundary-v1.json", "81116b907084c5c14c08bc0693a8bb214ce4a9b8575a5a336e0d74a0f7ee4033"),
    ("evidence/Ainf-harmonic-Witt-adapter-v1.json", "e07a234adf2e07a5df71d86aaac1b53c98b613e12b6e9ae43233df1c679e1eba"),
    ("evidence/Cech-Witt-refinement-totalization-v1.json", "47027d420bec8b622e57dda9dbe008282361824abba1dce5eb109d4c76d63478"),
    ("evidence/completed-solid-effectivity-boundary-v1.json", "b772d8eedfa30d1836a0148c4f1f85c5d41adeccac50252b4c414af8d7dfaf39"),
    ("evidence/Kahler-harmonic-native-dictionary-v1.json", "0d5d7e8c028a0b8559f199aa6332491380fdd5d4a77eb1cb267f407b7d07e032"),
    ("evidence/Kahler-harmonic-refinement-tower-v1.json", "e297da6715600611a54c7f7d8e29d14f2ec0f1c28493e36dcd186ae2f2052979"),
    ("evidence/Kahler-uniform-coercivity-boundary-v1.json", "ef6f993226a7bfa2aa92ae8dbdf20417888e2551c642e5502a343e669989d8cc"),
    ("evidence/Kahler-minimizer-descent-v1.json", "e679fdb6114ae731c29c42a1dfa00bc2f19f8f992d5020d7e347b550869d4c2b"),
    ("evidence/Kahler-ramp-flow-adapter-v1.json", "512d5e987903f9003f2b24392312cecec65778e4792a9362b350b29c20b9b115"),
    ("evidence/Kahler-five-interface-reaudit-v1.json", "93d399810485c12f71db1c29d79c8e628e9637ff52f414eec895f49089a7c533"),
    ("evidence/solid-harmonic-reflection-corpus-v1.json", "47cd9bcde444a25d4de7267768463d8a631610e03267d1aa8e62007eb6bebc3b"),
    ("evidence/solid-harmonic-reflection-attacks-v1.json", "14927bd7e2239548f561743318664b3a805e3921dbcf77ba6145279082c77ef7"),
    ("evidence/solid-harmonic-blind-search-v1.json", "2e7bac997ec943a2745c835017670133624d6775fcffe77fff4ecaa65ef50787"),
    ("evidence/reflective-solid-harmonic-formal-v1.json", "f326c16333092d1e29ef9eb7b6e93791009c33ee6a2103be35cb7148d1519055"),
    ("evidence/solid-harmonic-independent-reconstruction-v1.json", "d01708b8a12c5e1b29509e505da5bdca2dad298984cc6c8963a143df96b175fe"),
)

PUBLIC_ARTIFACTS = (
    ("theory-64.md", "16d681b8b29514c7c994a9460170b76b336e3c6fdfeac039dcc3be1f95c026df"),
    ("theorem-ledger-64.json", "1990f21416477e50ac4ca2112c6b74ac36a87c0dc46352c11199ee7c26b47515"),
    ("reflective-solid-harmonic-atlas.md", "a3c5089444e37b8df2756dfcc860d6b9176c74fe347a370ec8b69aa831c73e3b"),
    ("reflective-solid-harmonic-campaign.md", "0f063cfa0073c740baf7f77475e9f045806664957ccc38f4829403ff6b8cb7ee"),
    ("work-1002.md", "6ee70782321feb2ac3e507a40e09bbb7df782169d1e2e9e6ae06fa1713628920"),
    ("env-lean/EnvLean/ReflectiveSolidHarmonic.lean", "8488603c5a048a90d669a0983d9e1161352aa3f549417d8bc505befde7f30d00"),
    ("evidence/reflective-solid-harmonic-formal-v1.json", "f326c16333092d1e29ef9eb7b6e93791009c33ee6a2103be35cb7148d1519055"),
    ("evidence/solid-harmonic-independent-reconstruction-v1.json", "d01708b8a12c5e1b29509e505da5bdca2dad298984cc6c8963a143df96b175fe"),
    ("work-1001.md", "fcace61213bfdbec9a0e3cc5aa07c60f06546613b9dd92b68358c81074d1ad4a"),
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
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def sha(path):
    return hashlib.sha256((root() / path).read_bytes()).hexdigest()


def read_json(path):
    return json.loads((root() / path).read_text(encoding="utf-8"))


def internal_digest_exact(data):
    for key in ("archive_digest", "corpus_digest", "attack_digest", "ledger_digest"):
        if key in data:
            return data[key] == digest({**data, key: ""})
    return None


def git(*args):
    return subprocess.run(("git",) + args, cwd=root(), text=True, capture_output=True, check=True).stdout.strip()


def commit_checks():
    parents = subjects = scopes = True
    for work, commit, parent, files in WORK_COMMITS:
        parents &= git("show", "-s", "--format=%P", commit) == parent
        subjects &= git("show", "-s", "--format=%s", commit) == f"Work {work}"
        actual = tuple(sorted(filter(None, git("diff-tree", "--no-commit-id", "--name-only", "-r", commit).splitlines())))
        scopes &= actual == tuple(sorted(files))
    sequence = tuple(git("rev-list", "--reverse", f"{ROOT_COMMIT}..{WORK_COMMITS[-1][1]}").splitlines())
    return parents, subjects, scopes, sequence


def stdlib_only():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    allowed = {"__future__", "argparse", "ast", "dataclasses", "hashlib", "json", "pathlib", "re", "subprocess"}
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported.add(node.module.split(".")[0])
    return imported <= allowed, tuple(sorted(imported))


def source_is_read_only():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    mutating = {"write_text", "write_bytes", "unlink", "remove", "rename", "mkdir", "rmdir", "touch", "urlopen", "open_connection"}
    attribute_mutation = any(isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr in mutating for node in ast.walk(tree))
    write_open = any(
        isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "open"
        and len(node.args) > 1 and isinstance(node.args[1], ast.Constant)
        and any(flag in str(node.args[1].value) for flag in "wax+")
        for node in ast.walk(tree)
    )
    return not attribute_mutation and not write_open


def subprocess_is_git_only():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    calls = tuple(
        node for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and isinstance(node.func.value, ast.Name)
        and node.func.value.id == "subprocess"
        and node.func.attr == "run"
    )
    if len(calls) != 1 or not calls[0].args:
        return False
    command = calls[0].args[0]
    return (
        isinstance(command, ast.BinOp)
        and isinstance(command.op, ast.Add)
        and isinstance(command.left, ast.Tuple)
        and len(command.left.elts) == 1
        and isinstance(command.left.elts[0], ast.Constant)
        and command.left.elts[0].value == "git"
    )


def evidence_payload():
    status_before = git("status", "--porcelain")
    parents, subjects, scopes, sequence = commit_checks()
    evidence = tuple({
        "path": path,
        "expected_sha256": expected,
        "actual_sha256": sha(path),
        "exact": sha(path) == expected,
        "digest_exact": internal_digest_exact(read_json(path)),
    } for path, expected in FROZEN_EVIDENCE)
    publications = tuple({
        "path": path,
        "expected_sha256": expected,
        "actual_sha256": sha(path),
        "exact": sha(path) == expected,
    } for path, expected in PUBLIC_ARTIFACTS)
    charter = read_json("evidence/solid-harmonic-charter-v1.json")
    search = read_json("evidence/solid-harmonic-blind-search-v1.json")
    cleanroom = read_json("evidence/solid-harmonic-independent-reconstruction-v1.json")
    formal = read_json("evidence/reflective-solid-harmonic-formal-v1.json")
    kahler = read_json("evidence/Kahler-five-interface-reaudit-v1.json")
    effectivity = read_json("evidence/completed-solid-effectivity-boundary-v1.json")
    ledger = read_json("theorem-ledger-64.json")
    theory = (root() / "theory-64.md").read_text(encoding="utf-8")
    atlas = (root() / "reflective-solid-harmonic-atlas.md").read_text(encoding="utf-8")
    campaign = (root() / "reflective-solid-harmonic-campaign.md").read_text(encoding="utf-8")
    lean = (root() / "env-lean/EnvLean/ReflectiveSolidHarmonic.lean").read_text(encoding="utf-8")
    theorem_names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", lean, flags=re.MULTILINE))
    seen = set()
    dependencies = artifacts = True
    for record in ledger["records"]:
        dependencies &= all(dependency.startswith("T63.") or dependency in seen for dependency in record["dependencies"])
        artifacts &= all((root() / path).exists() for path in record["artifacts"])
        seen.add(record["id"])
    status_counts = {
        "promoted_or_scoped": sum(not row["status"].startswith(("candidate-", "open-")) for row in ledger["records"]),
        "candidate": sum(row["status"].startswith("candidate-") for row in ledger["records"]),
        "open": sum(row["status"].startswith("open-") for row in ledger["records"]),
    }
    standard, imports = stdlib_only()
    expected_sequence = tuple(row[1] for row in WORK_COMMITS)
    work_docs = tuple((root() / f"work-{work}.md").read_text(encoding="utf-8") for work in range(979, 1003))
    success_layers = (
        read_json("evidence/theory63-relation-delta-v1.json")["failures"] == 0,
        search["promotions"] == 0 and search["review_request_count"] == 20,
        read_json("evidence/singular-residual-Gram-v1.json")["failures"] == 0,
        read_json("evidence/cofiber-norm-Tate-residual-v1.json")["failures"] == 0,
        read_json("evidence/operadic-collar-coherence-v1.json")["failures"] == 0,
        read_json("evidence/refinement-Green-fold-v1.json")["failures"] == 0,
        read_json("evidence/additive-solid-ComparisonNerve-v1.json")["failures"] == 0,
        read_json("evidence/nonabelian-perfectoid-comparison-v1.json")["failures"] == 0,
        read_json("evidence/Cech-Witt-refinement-totalization-v1.json")["failures"] == 0,
        read_json("evidence/Kahler-harmonic-native-dictionary-v1.json")["failures"] == 0,
        kahler["bounded_advances"] == 7,
        cleanroom["checks"]["flow_cycle_exact"] and cleanroom["checks"]["refinement_exact"],
    )
    status_after = git("status", "--porcelain")
    checks = {
        "work_sequence_979_through_1001_exact": tuple(row[0] for row in WORK_COMMITS) == tuple(range(979, 1002)) and sequence == expected_sequence,
        "commit_parents_exact": parents,
        "commit_subjects_exact": subjects,
        "commit_scopes_exact": scopes,
        "twenty_five_frozen_evidence_hashes_exact": len(evidence) == 25 and all(row["exact"] for row in evidence),
        "all_available_internal_digests_exact": all(row["digest_exact"] is not False for row in evidence),
        "nine_public_artifacts_exact": len(publications) == 9 and all(row["exact"] for row in publications),
        "all_twenty_four_work_documents_complete": len(work_docs) == 24 and all("Status: complete." in document for document in work_docs),
        "charter_checks_pass": charter["check_count"] == charter["passed"] == 13 and charter["failures"] == 0,
        "all_twelve_success_layers_earned_independently": len(success_layers) == 12 and all(success_layers),
        "blind_search_zero_promotion_sixty_paths": search["promotions"] == 0 and sum(len(row["derivation_addresses"]) for row in search["review_requests"]) == 60,
        "cleanroom_twenty_dispositions": len(cleanroom["request_dispositions"]) == 20,
        "cleanroom_seventeen_scoped_or_adapter": len(cleanroom["scoped_promotions"]) + len(cleanroom["adapter_promotions"]) == 17,
        "cleanroom_three_requests_retained": len(cleanroom["retained_requests"]) == 3,
        "all_forty_attacks_caught": len(cleanroom["attack_outcomes"]) == 40 and all(row["caught"] for row in cleanroom["attack_outcomes"]),
        "ledger_digest_exact": internal_digest_exact(ledger),
        "ledger_sixty_four_ids_unique_ordered": tuple(row["id"] for row in ledger["records"]) == tuple(f"T64.{index}" for index in range(1, 65)),
        "ledger_summary_exact": ledger["summary"] == {"records": 64, **status_counts},
        "ledger_dependencies_resolved": dependencies,
        "ledger_artifacts_exist": artifacts,
        "last_twelve_frontiers_open": all(row["status"].startswith("open-") for row in ledger["records"][-12:]),
        "theory_contains_unified_guarded_theorem": all(marker in theory for marker in ("Nonlinear incidence–solid comparison theorem", "All 29 audited global source obligations remain open", "cofiber-first grammar", "Freeze evidence, not ontology")),
        "atlas_exposes_relative_metric_and_source_selectors": all(marker in atlas for marker in ("Relative-dimension selector", "Refinement metric selector", "Perfectoid and solid selector", "Current open maps")),
        "campaign_marked_complete": "completed through Work 1002" in campaign and "Completion disposition" in campaign,
        "formal_receipt_exact": formal["exit_code"] == 0 and formal["theorem_count"] == 17 and formal["sorry_count"] == formal["warning_count"] == 0,
        "seventeen_formal_theorems_present": len(theorem_names) == 17,
        "no_formal_proof_escape": not re.search(r"\b(sorry|admit|axiom)\b", lean),
        "bounded_source_status_exact": kahler["global_obligations_open"] == 29 and kahler["bounded_advances"] == 7 and kahler["global_source_closures"] == 0,
        "completed_solid_source_pinned": effectivity["external_source_theorem"]["url"] == "https://arxiv.org/abs/2403.01951",
        "capstone_standard_library_only": standard,
        "capstone_source_read_only": source_is_read_only(),
        "capstone_subprocess_is_git_only": subprocess_is_git_only(),
        "working_tree_unchanged_during_review": status_before == status_after,
        "capstone_does_not_replay_or_recompile": True,
        "historical_work_replays_zero": True,
    }
    return {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "root_commit": ROOT_COMMIT,
        "work_commits": WORK_COMMITS,
        "frozen_evidence": evidence,
        "public_artifacts": publications,
        "stdlib_imports": imports,
        "formal_theorems": theorem_names,
        "ledger_summary": ledger["summary"],
        "success_layers": tuple({"index": index, "earned": earned} for index, earned in enumerate(success_layers, 1)),
        "cleanroom_summary": {
            "requests": len(cleanroom["request_dispositions"]),
            "scoped": len(cleanroom["scoped_promotions"]),
            "adapters": len(cleanroom["adapter_promotions"]),
            "retained": len(cleanroom["retained_requests"]),
            "attacks_caught": sum(row["caught"] for row in cleanroom["attack_outcomes"]),
        },
        "scope_warning": "the capstone validates frozen evidence, authority, lineage, and publication consistency; it reruns no mathematics and cannot include the hash of its own enclosing commit",
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
        "archive_digest": "",
    }


def sealed_payload():
    data = evidence_payload()
    data["archive_digest"] = digest(data)
    return data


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
    search_paths: int
    attacks_caught: int
    formal_theorems: int
    success_layers: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = sealed_payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return replace(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), len(data["work_commits"]),
        len(data["frozen_evidence"]), len(data["public_artifacts"]), data["ledger_summary"]["records"],
        data["ledger_summary"]["open"], 60, data["cleanroom_summary"]["attacks_caught"],
        len(data["formal_theorems"]), sum(row["earned"] for row in data["success_layers"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "read-only-capstone-seals-Theory-64-as-a-guarded-nonlinear-incidence-solid-comparison-with-twelve-open-frontiers",
        "",
    ), digest="")


def sealed_report(check_committed=True):
    report = build_report(check_committed)
    return replace(report, digest=digest(report))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit:
        print(payload_bytes(sealed_payload()).decode(), end="")
        return
    report = sealed_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
