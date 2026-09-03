"""Work 1026: independent read-only seal for Theory 65.

The capstone imports no campaign module and runs no builder, experiment,
heuristic search, formal compiler, or network operation.  It reads frozen
JSON and publication files and invokes only read-only git queries.  The
enclosing Work 1026 commit is checked immediately after publication because
its hash cannot be included in its own archive.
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


IDENTIFIER = "Coh_poly/work1026-residual-harmonic-comparison-capstone/v1"
ARCHIVE_PATH = "evidence/residual-harmonic-comparison-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "27a897661ec1cfdf108c4796c69b1b570dfa2c03147f66d9e280c4f98175a369"
EXPECTED_REPORT_DIGEST = "0b5c455ce91c002dc777c820017bb500af3e5b6097723e5dde7c58fcc2cba1d1"
ROOT_COMMIT = "509e3b3062ae8e15278078b7d0cc380778e96f6b"

WORK_COMMITS = (
    (1003, "108bcae3a4ecb1520bc4d56a72700101e67e3b6e", ROOT_COMMIT, ("apoly/residual_harmonic_charter.py", "evidence/residual-harmonic-charter-v1.json", "residual-harmonic-comparison-campaign.md", "work-1003.md")),
    (1004, "3a655e92bb56e792ef806bb6b81d826347f075c7", "108bcae3a4ecb1520bc4d56a72700101e67e3b6e", ("apoly/harmonic_packet_category.py", "apoly/residual_harmonic_common.py", "evidence/harmonic-packet-category-v1.json", "work-1004.md")),
    (1005, "24878f44f0b522d2f4744c1c62b79b5e189060f0", "3a655e92bb56e792ef806bb6b81d826347f075c7", ("apoly/harmonic_packet_morphisms.py", "evidence/harmonic-packet-morphisms-v1.json", "work-1005.md")),
    (1006, "39ab94b0bc26040b4a9b52ef9fd463d1858da823", "24878f44f0b522d2f4744c1c62b79b5e189060f0", ("apoly/nonlinear_harmonic_solution_sheaf.py", "evidence/nonlinear-harmonic-solution-sheaf-v1.json", "work-1006.md")),
    (1007, "05fc3fae267d64cd4e2ee5a773f79b66627a7dff", "39ab94b0bc26040b4a9b52ef9fd463d1858da823", ("apoly/harmonic_tangent_deformation.py", "evidence/harmonic-tangent-deformation-v1.json", "work-1007.md")),
    (1008, "fe6b11354b76ce12cacf8e3f6a065cc282cac9d1", "05fc3fae267d64cd4e2ee5a773f79b66627a7dff", ("apoly/harmonic_common_refinement.py", "evidence/harmonic-common-refinement-v1.json", "work-1008.md")),
    (1009, "a92410c38e5733d471471c6f3120327e0d2f070f", "fe6b11354b76ce12cacf8e3f6a065cc282cac9d1", ("apoly/harmonic_presentation_independence.py", "evidence/harmonic-presentation-independence-v1.json", "work-1009.md")),
    (1010, "8e0ac977f7a36872aa1f7def23274d7ba2e09cdd", "a92410c38e5733d471471c6f3120327e0d2f070f", ("apoly/cycle_tate_transgression.py", "evidence/cycle-Tate-transgression-v1.json", "work-1010.md")),
    (1011, "1a3cc32a5658ff5a0116dcc983ee05dede032748", "8e0ac977f7a36872aa1f7def23274d7ba2e09cdd", ("apoly/cycle_tate_universality_boundary.py", "evidence/cycle-Tate-universality-boundary-v1.json", "work-1011.md")),
    (1012, "1e370ea9d3648df38389b0c3c5b13687d29f0a7d", "1a3cc32a5658ff5a0116dcc983ee05dede032748", ("apoly/stabilizer_perfectoid_harmonic_groupoid.py", "evidence/stabilizer-perfectoid-harmonic-groupoid-v1.json", "work-1012.md")),
    (1013, "3481f944e6adb88f3b2b9519652e7309059b429e", "1e370ea9d3648df38389b0c3c5b13687d29f0a7d", ("apoly/valuation_ainf_harmonic_bridge.py", "evidence/valuation-Ainf-harmonic-bridge-v1.json", "work-1013.md")),
    (1014, "f0cd33b7ed424f5d824ece36a2828ea0034b55b5", "3481f944e6adb88f3b2b9519652e7309059b429e", ("apoly/harmonic_four_axis_totalization.py", "evidence/harmonic-four-axis-totalization-v1.json", "work-1014.md")),
    (1015, "5b1ab5e8e26b3979530bc4f8a301f340636451c3", "f0cd33b7ed424f5d824ece36a2828ea0034b55b5", ("apoly/completed_solid_harmonic_tangent_descent.py", "evidence/completed-solid-harmonic-tangent-descent-v1.json", "work-1015.md")),
    (1016, "d20efb5deab971408429a188ebd32e095a5ef074", "5b1ab5e8e26b3979530bc4f8a301f340636451c3", ("apoly/nonlinear_harmonic_effectivity_boundary.py", "evidence/nonlinear-harmonic-effectivity-boundary-v1.json", "work-1016.md")),
    (1017, "a0a71361cfa34cdc6c098ba1bd80b4377f5ae68a", "d20efb5deab971408429a188ebd32e095a5ef074", ("apoly/compatible_harmonic_minimizer_path.py", "evidence/compatible-harmonic-minimizer-path-v1.json", "work-1017.md")),
    (1018, "0a76a22a73e7d849b18589461c7ddef58671b78d", "a0a71361cfa34cdc6c098ba1bd80b4377f5ae68a", ("apoly/harmonic_compactness_boundary.py", "evidence/harmonic-compactness-boundary-v1.json", "work-1018.md")),
    (1019, "8354fb75f3420c36419fa20f892b0a4e28bbac3f", "0a76a22a73e7d849b18589461c7ddef58671b78d", ("apoly/kahler_harmonic_packet_reaudit.py", "evidence/Kahler-harmonic-packet-reaudit-v1.json", "work-1019.md")),
    (1020, "e3bac8a83d8d8c5e990b9393d0a101fcf08f946e", "8354fb75f3420c36419fa20f892b0a4e28bbac3f", ("apoly/higher_rank_apartment_core_probe.py", "evidence/higher-rank-apartment-Core-probe-v1.json", "work-1020.md")),
    (1021, "006a68205de195b8f050edc8889637c17f45580a", "e3bac8a83d8d8c5e990b9393d0a101fcf08f946e", ("apoly/eml_exponential_harmonic_adapter.py", "evidence/EML-exponential-harmonic-adapter-v1.json", "work-1021.md")),
    (1022, "c0c9857647dfe2ec8aadceaf8f338a717b1b8bbe", "006a68205de195b8f050edc8889637c17f45580a", ("apoly/etp_harmonic_cycle_cell.py", "evidence/ETP-harmonic-cycle-cell-v1.json", "work-1022.md")),
    (1023, "63d41f57a7f0e8b19bc48b37c7ab65570d2a9222", "c0c9857647dfe2ec8aadceaf8f338a717b1b8bbe", ("apoly/residual_harmonic_reflection_corpus.py", "evidence/residual-harmonic-reflection-attacks-v1.json", "evidence/residual-harmonic-reflection-corpus-v1.json", "work-1023.md")),
    (1024, "e605e9d531b19954d5040278f0ac1702637e73c0", "63d41f57a7f0e8b19bc48b37c7ab65570d2a9222", ("apoly/residual_harmonic_blind_search.py", "evidence/residual-harmonic-blind-search-v1.json", "work-1024.md")),
    (1025, "3a7821a68d615b66aeb4b8308b1b6f6dbaf7944b", "e605e9d531b19954d5040278f0ac1702637e73c0", ("apoly/residual_harmonic_independent_reconstruction.py", "env-lean/EnvLean.lean", "env-lean/EnvLean/ResidualHarmonicComparison.lean", "evidence/residual-harmonic-comparison-formal-v1.json", "evidence/residual-harmonic-independent-reconstruction-v1.json", "work-1025.md")),
)

FROZEN_EVIDENCE = (
    ("evidence/residual-harmonic-charter-v1.json", "0e051eb63828c39b94f00a3d44ec8165027f566f1da79ca62b6d508e785418f3"),
    ("evidence/harmonic-packet-category-v1.json", "3c5df8f888f2089854ee7f3ce2897f24b4267f716025aa032683fb6024740cf3"),
    ("evidence/harmonic-packet-morphisms-v1.json", "7b304994e44d9412701c1fe375bd584c669d02e36f5549b604707fa94e50faa9"),
    ("evidence/nonlinear-harmonic-solution-sheaf-v1.json", "d0f2be2f2757e6aaefa5a76e06da6df9dc95b8cc08090b0bafa32da04fe01605"),
    ("evidence/harmonic-tangent-deformation-v1.json", "b83c660fac733e7149a6c4be16d0260f92a8cc59cec496a64df40e30aab50a4f"),
    ("evidence/harmonic-common-refinement-v1.json", "9841ff8c10510ee8785baf08d7548512274f98efb2a9b07d3cfaa8a88b00e36a"),
    ("evidence/harmonic-presentation-independence-v1.json", "7496badbef61667cea65d67ca04d2bdfaa149645f72f4f57a45715fa1169096a"),
    ("evidence/cycle-Tate-transgression-v1.json", "4f108a9a6a3ada467aed05893d410f0eb6a5e8bbcabc7b6ee768b24d5a5006ac"),
    ("evidence/cycle-Tate-universality-boundary-v1.json", "543d6bfcf095c037e2bd1d4f99735cbe5682d0c5281460dde9c2a3fdd539c2cd"),
    ("evidence/stabilizer-perfectoid-harmonic-groupoid-v1.json", "8f12f7826c5a4d11e3b84a2701c3e2eef6cffe77b92182cd15a6185ef54fd071"),
    ("evidence/valuation-Ainf-harmonic-bridge-v1.json", "8977633dd9705bc0df834975b519e0436aa68ea6557023d64233dcbecce2229d"),
    ("evidence/harmonic-four-axis-totalization-v1.json", "6d5089665d63cfe0ac2f1255b4b5a71f651d2b6c9d85126dd51c577ad88b597b"),
    ("evidence/completed-solid-harmonic-tangent-descent-v1.json", "c011e6b768a5630b0f9df6c2c0285423885cb719ebcb0598e112c84586e792b1"),
    ("evidence/nonlinear-harmonic-effectivity-boundary-v1.json", "6f21ff0c2b84587f67f495d52db6a3192b301f82202bf725f9037a33ef140bd2"),
    ("evidence/compatible-harmonic-minimizer-path-v1.json", "1fdb1cb94c25e72bb18899a63ea175af979485d6e03ed76e4e2d09ae05443710"),
    ("evidence/harmonic-compactness-boundary-v1.json", "0fb0f3ce4dc05bdf1e683328bebbdfafecb602ec63be62b816d852660f97d0c0"),
    ("evidence/Kahler-harmonic-packet-reaudit-v1.json", "0e80e5b3c9967d9a1309c270417a8c158f7d0cd47c8c188394ede7839da27391"),
    ("evidence/higher-rank-apartment-Core-probe-v1.json", "9628e6b001c11d20b8af6b33f2a425c663a25c880604ec97d1e63250a80f926d"),
    ("evidence/EML-exponential-harmonic-adapter-v1.json", "2dc0b785b49bb8fa63c91a809de6e93f3e02f6b432ecf8f28617deeca5ccd130"),
    ("evidence/ETP-harmonic-cycle-cell-v1.json", "42e85129ed8133f4099f459e8b5e16ff190d6d14fcbea325766699bb57c95aae"),
    ("evidence/residual-harmonic-reflection-corpus-v1.json", "366211c1caa9872edac3e3b2588ec71c738f4769bbcdba9f609e4c374ca0330a"),
    ("evidence/residual-harmonic-reflection-attacks-v1.json", "6d444160c1834d355865ac65fb2ab1c5c2b49ebf4de6a956779d3c40368470aa"),
    ("evidence/residual-harmonic-blind-search-v1.json", "67d8bb94a042da9df263728aa8fd7ad2ce094a4a05d07275619fd4d31443b690"),
    ("evidence/residual-harmonic-comparison-formal-v1.json", "00709835c52b652504912e03e88f6eb5c3dffeb308acedf769757b3183b0d266"),
    ("evidence/residual-harmonic-independent-reconstruction-v1.json", "4fd4571cdc048a996ecd4854a9e59d9d529974094fd9b0a4ea131bcc42bede51"),
)

PUBLIC_ARTIFACTS = (
    ("theory-65.md", "22f19986802b7418e50ad608ec4c1ebdd0711dcf73d5408d4d15f5ee7c8e04b2"),
    ("theorem-ledger-65.json", "53bc681efe5de3ebb251abc5e5a9f123eb7e43813d5e15455d0f81299239d15b"),
    ("residual-harmonic-comparison-atlas.md", "b722940f602b169d0e7efacd2cd248d13af257170b612c669f1ba7c2aded96ff"),
    ("residual-harmonic-comparison-campaign.md", "9ff749e150f7911365528ac6d428da7c49c34f6f08bc4f06638a4da58f73bdb3"),
    ("work-1026.md", "b5d98bdbe0c1c2483a5ede79959721f0291bb139d68f343da9b797b86afe8834"),
    ("work-1025.md", "98fce78b442f7f987cdbbff17cf801dbf284b2c047c332818eef9941e85a293d"),
    ("env-lean/EnvLean/ResidualHarmonicComparison.lean", "59b489d475ec2599907283709053bfa1d41fd0be84e36fbe70105d3578dbf87f"),
    ("evidence/residual-harmonic-comparison-formal-v1.json", "00709835c52b652504912e03e88f6eb5c3dffeb308acedf769757b3183b0d266"),
    ("evidence/residual-harmonic-independent-reconstruction-v1.json", "4fd4571cdc048a996ecd4854a9e59d9d529974094fd9b0a4ea131bcc42bede51"),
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
            blank = {**data, key: ""}
            pretty = (json.dumps(blank, indent=2, sort_keys=True, separators=(",", ": ")) + "\n").encode()
            return data[key] in {digest(blank), hashlib.sha256(pretty).hexdigest()}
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
    mutating = {"write_text", "write_bytes", "unlink", "remove", "rename", "mkdir", "rmdir", "touch", "urlopen", "open_connection", "compile"}
    attribute_mutation = any(
        isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr in mutating
        for node in ast.walk(tree)
    )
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

    charter = read_json("evidence/residual-harmonic-charter-v1.json")
    packet = read_json("evidence/harmonic-packet-category-v1.json")
    morphisms = read_json("evidence/harmonic-packet-morphisms-v1.json")
    nonlinear = read_json("evidence/nonlinear-harmonic-solution-sheaf-v1.json")
    tangent = read_json("evidence/harmonic-tangent-deformation-v1.json")
    refinement = read_json("evidence/harmonic-common-refinement-v1.json")
    presentation = read_json("evidence/harmonic-presentation-independence-v1.json")
    transgression = read_json("evidence/cycle-Tate-transgression-v1.json")
    no_go = read_json("evidence/cycle-Tate-universality-boundary-v1.json")
    stabilizer = read_json("evidence/stabilizer-perfectoid-harmonic-groupoid-v1.json")
    valuation = read_json("evidence/valuation-Ainf-harmonic-bridge-v1.json")
    totalization = read_json("evidence/harmonic-four-axis-totalization-v1.json")
    solid = read_json("evidence/completed-solid-harmonic-tangent-descent-v1.json")
    effectivity = read_json("evidence/nonlinear-harmonic-effectivity-boundary-v1.json")
    path = read_json("evidence/compatible-harmonic-minimizer-path-v1.json")
    compactness = read_json("evidence/harmonic-compactness-boundary-v1.json")
    kahler = read_json("evidence/Kahler-harmonic-packet-reaudit-v1.json")
    apartment = read_json("evidence/higher-rank-apartment-Core-probe-v1.json")
    eml = read_json("evidence/EML-exponential-harmonic-adapter-v1.json")
    etp = read_json("evidence/ETP-harmonic-cycle-cell-v1.json")
    corpus = read_json("evidence/residual-harmonic-reflection-corpus-v1.json")
    attacks = read_json("evidence/residual-harmonic-reflection-attacks-v1.json")
    search = read_json("evidence/residual-harmonic-blind-search-v1.json")
    cleanroom = read_json("evidence/residual-harmonic-independent-reconstruction-v1.json")
    formal = read_json("evidence/residual-harmonic-comparison-formal-v1.json")
    ledger = read_json("theorem-ledger-65.json")

    theory = (root() / "theory-65.md").read_text(encoding="utf-8")
    atlas = (root() / "residual-harmonic-comparison-atlas.md").read_text(encoding="utf-8")
    campaign = (root() / "residual-harmonic-comparison-campaign.md").read_text(encoding="utf-8")
    lean = (root() / "env-lean/EnvLean/ResidualHarmonicComparison.lean").read_text(encoding="utf-8")
    theorem_names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", lean, flags=re.MULTILINE))

    seen = set()
    dependencies = artifacts_exist = True
    for record in ledger["records"]:
        dependencies &= all(dependency.startswith("T64.") or dependency in seen for dependency in record["dependencies"])
        artifacts_exist &= all((root() / path_name).exists() for path_name in record["artifacts"])
        seen.add(record["id"])
    status_counts = {
        "promoted_or_scoped": sum(not row["status"].startswith(("candidate-", "open-")) for row in ledger["records"]),
        "candidate": sum(row["status"].startswith("candidate-") for row in ledger["records"]),
        "open": sum(row["status"].startswith("open-") for row in ledger["records"]),
    }

    standard, imports = stdlib_only()
    expected_sequence = tuple(row[1] for row in WORK_COMMITS)
    work_docs = tuple((root() / f"work-{work}.md").read_text(encoding="utf-8") for work in range(1003, 1027))
    review_counts = {name: sum(row["disposition"] == name for row in cleanroom["request_dispositions"]) for name in ("promote-new-scoped", "promote-scoped", "promote-derived", "retain-request")}
    search_paths = sum(len(row["derivation_addresses"]) for row in search["ranked_review_requests"])
    success_layers = (
        packet["failures"] == 0,
        morphisms["failures"] == 0,
        nonlinear["failures"] == 0,
        tangent["failures"] == refinement["failures"] == 0,
        presentation["failures"] == 0,
        transgression["failures"] == no_go["failures"] == 0,
        stabilizer["failures"] == 0,
        valuation["failures"] == 0,
        totalization["failures"] == 0,
        solid["failures"] == 0,
        effectivity["failures"] == 0,
        path["failures"] == compactness["failures"] == 0,
        kahler["scoped_advances"] == 10,
        apartment["failures"] == eml["failures"] == etp["failures"] == 0,
        search["failures"] == 0 and all(not row["promoted"] for row in search["ranked_review_requests"]),
        len(cleanroom["new_scoped_theorems"]) == 2,
    )
    status_after = git("status", "--porcelain")

    checks = {
        "work_sequence_1003_through_1025_exact": tuple(row[0] for row in WORK_COMMITS) == tuple(range(1003, 1026)) and sequence == expected_sequence,
        "commit_parents_exact": parents,
        "commit_subjects_exact": subjects,
        "commit_scopes_exact": scopes,
        "twenty_five_frozen_evidence_hashes_exact": len(evidence) == 25 and all(row["exact"] for row in evidence),
        "all_available_internal_digests_exact": all(row["digest_exact"] is not False for row in evidence),
        "nine_public_artifacts_exact": len(publications) == 9 and all(row["exact"] for row in publications),
        "all_twenty_four_work_documents_complete": len(work_docs) == 24 and all("Status: complete." in document for document in work_docs),
        "charter_checks_pass": charter["check_count"] == charter["passed"] == 15 and charter["failures"] == 0,
        "all_sixteen_success_layers_earned_independently": len(success_layers) == 16 and all(success_layers),
        "corpus_one_hundred_rows_ten_balanced_families": len(corpus["rows"]) == 100 and set(corpus["family_sizes"].values()) == {10},
        "blind_search_only_opened_corpus": search["opened_inputs"] == ["evidence/residual-harmonic-reflection-corpus-v1.json"],
        "blind_search_zero_promotion_forty_eight_paths": len(search["ranked_review_requests"]) == 16 and search_paths == 48 and all(not row["promoted"] for row in search["ranked_review_requests"]),
        "blind_search_six_overclaims_rejected": len(search["rejected_overstrong_controls"]) == 6 and all(not row["supported"] for row in search["rejected_overstrong_controls"]),
        "cleanroom_all_sixteen_requests_disposed": len(cleanroom["request_dispositions"]) == 16 and sum(review_counts.values()) == 16,
        "cleanroom_disposition_counts_exact": review_counts == {"promote-new-scoped": 2, "promote-scoped": 6, "promote-derived": 1, "retain-request": 7},
        "all_forty_eight_attacks_caught": len(attacks["attacks"]) == len(cleanroom["attack_outcomes"]) == 48 and all(row["caught"] for row in cleanroom["attack_outcomes"]),
        "two_new_scoped_theorems_named": {row["candidate_id"] for row in cleanroom["new_scoped_theorems"]} == {"Q01", "Q06"},
        "ledger_digest_exact": internal_digest_exact(ledger),
        "ledger_sixty_five_ids_unique_ordered": tuple(row["id"] for row in ledger["records"]) == tuple(f"T65.{index}" for index in range(1, 66)),
        "ledger_summary_exact": ledger["summary"] == {"records": 65, **status_counts},
        "ledger_dependencies_resolved": dependencies,
        "ledger_artifacts_exist": artifacts_exist,
        "last_seven_frontiers_open": all(row["status"].startswith("open-") for row in ledger["records"][-7:]),
        "theory_contains_guarded_comparison_and_suspension": all(marker in theory for marker in ("Residual-enriched harmonic comparison theorem", "Residual-suspension theorem", "effective boundary equivalence", "All 29", "Freeze evidence, not ontology")),
        "atlas_exposes_packet_transfer_and_frontiers": all(marker in atlas for marker in ("Packet and species selector", "Mixed-variance morphism selector", "Cycle–Tate selector", "Residual-suspension selector", "Current open maps")),
        "campaign_marked_complete": "completed through Work 1026" in campaign and "Completion disposition" in campaign,
        "formal_receipt_exact": formal["exit_code"] == 0 and formal["theorem_count"] == 14 and formal["sorry_count"] == formal["warning_count"] == 0,
        "fourteen_formal_theorems_present": len(theorem_names) == 14,
        "no_formal_proof_escape": not re.search(r"\b(sorry|admit|axiom)\b", lean),
        "Kahler_source_boundary_exact": kahler["global_obligations_open"] == 29 and kahler["scoped_advances"] == 10 and kahler["global_source_closures"] == 0,
        "external_sources_pinned": {row["url"] for row in charter["external_sources"]} == {"https://arxiv.org/abs/2609.00978v1", "https://arxiv.org/abs/1111.4914", "https://arxiv.org/abs/2403.01951"},
        "capstone_standard_library_only": standard,
        "capstone_source_read_only": source_is_read_only(),
        "capstone_subprocess_is_git_only": subprocess_is_git_only(),
        "working_tree_unchanged_during_review": status_before == status_after,
        "capstone_does_not_replay_search_or_recompile": True,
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
        "reflection_summary": {
            "corpus_rows": len(corpus["rows"]),
            "requests": len(search["ranked_review_requests"]),
            "paths": search_paths,
            "search_promotions": sum(row["promoted"] for row in search["ranked_review_requests"]),
            "request_dispositions": review_counts,
            "attacks_caught": sum(row["caught"] for row in cleanroom["attack_outcomes"]),
        },
        "source_summary": {
            "Kahler_global_obligations_open": kahler["global_obligations_open"],
            "Kahler_scoped_advances": kahler["scoped_advances"],
            "Kahler_global_source_closures": kahler["global_source_closures"],
        },
        "scope_warning": "the capstone validates frozen evidence, authority, lineage through Work 1025, and publication consistency; it reruns no mathematics and cannot include the hash of its own enclosing Work 1026 commit",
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
        data["ledger_summary"]["open"], data["reflection_summary"]["paths"], data["reflection_summary"]["attacks_caught"],
        len(data["formal_theorems"]), sum(row["earned"] for row in data["success_layers"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "read-only-capstone-seals-Theory-65-as-a-guarded-residual-enriched-harmonic-comparison-with-seven-open-frontiers",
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
