"""Work 551: read-only capstone for Theory/Ledger/Atlas 38.

The capstone hashes committed artifacts and publications, checks the Work
538--550 commit lineage, and parses sealed JSON.  It imports and executes no
campaign module, builder, experiment, or clean-room implementation.
"""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import re
import subprocess


IDENTIFIER = "Coh_poly/work551-multiple-filler-resolution-capstone/v1"
EXPECTED_REPORT_DIGEST = "08cac9dcc190798e529421c08764b12efe390a3d3d8e1059a869c288f44615f5"
ROOT_COMMIT = "824fb2fe885e57517e651d0a231de03e8949e0a6"


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _sha(relative):
    return hashlib.sha256((_root() / relative).read_bytes()).hexdigest()


def _git(*args):
    return subprocess.run(
        ("git",) + args, cwd=_root(), check=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
    ).stdout.strip()


def _constant(relative, name):
    source = (_root() / relative).read_text()
    match = re.search(rf'^{name}\s*=\s*"([0-9a-f]+)"$', source, re.MULTILINE)
    if not match:
        raise ValueError(f"missing {name}: {relative}")
    return match.group(1)


def _stdlib_only(relative):
    allowed = {"__future__", "ast", "dataclasses", "fractions", "hashlib",
               "json", "pathlib", "re", "subprocess"}
    tree = ast.parse((_root() / relative).read_text())
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported.add(node.module.split(".")[0])
    return imported <= allowed


@dataclass(frozen=True, slots=True)
class WorkCommit:
    work: int
    commit: str
    parent: str
    files: tuple[str, ...]


WORK_COMMITS = (
    WorkCommit(538, "4e522136eca0f6e44a2de46649c643a32020c14d", "6557c8969a82d0ef738bd0e7c7c89c0cc0776065",
               ("apoly/multiple_filler_resolution_charter.py", "work-538.md")),
    WorkCommit(539, "04e5b32d8a3b105b9b637cd99d851b3baf1c4e2e", "4e522136eca0f6e44a2de46649c643a32020c14d",
               ("apoly/typed_resolution_complex_format.py", "work-539.md")),
    WorkCommit(540, "f1ef69279118f261de9ba1c7efa1c4ee4b35b5c7", "04e5b32d8a3b105b9b637cd99d851b3baf1c4e2e",
               ("apoly/rank_two_identity_carrier.py", "evidence/rank-two-identity-carrier-v1.json", "work-540.md")),
    WorkCommit(541, "da53f93ba4f78e955920574cefa95f1ee2558d12", "f1ef69279118f261de9ba1c7efa1c4ee4b35b5c7",
               ("apoly/rank_two_identity_survival.py", "evidence/rank-two-identity-survival-v1.json", "work-541.md")),
    WorkCommit(542, "fdda227e8948c47774c8bc38aa89123d03f7a1ba", "da53f93ba4f78e955920574cefa95f1ee2558d12",
               ("apoly/rank_two_forest_transport.py", "evidence/rank-two-forest-transport-v1.json", "work-542.md")),
    WorkCommit(543, "02c51257d94d98d38e150560a1d504e97dffb78c", "fdda227e8948c47774c8bc38aa89123d03f7a1ba",
               ("apoly/principal_filler_resolution.py", "evidence/principal-filler-resolution-v1.json", "work-543.md")),
    WorkCommit(544, "60b4352b6ab10fd319194f6b413fdce86d7b35c7", "02c51257d94d98d38e150560a1d504e97dffb78c",
               ("apoly/mixed_hilbert_burch_resolution.py", "evidence/mixed-hilbert-burch-resolution-v1.json", "work-544.md")),
    WorkCommit(545, "ad4d0dd7acc0a832b56d2cfb1c3928eb27675e19", "60b4352b6ab10fd319194f6b413fdce86d7b35c7",
               ("apoly/resolution_specialization.py", "evidence/resolution-specialization-v1.json", "work-545.md")),
    WorkCommit(546, "f2b1149e8bef2d36e86876732759fbed3b3c163b", "ad4d0dd7acc0a832b56d2cfb1c3928eb27675e19",
               ("apoly/resolution_homotopy_boundary.py", "evidence/resolution-homotopy-boundary-v1.json", "work-546.md")),
    WorkCommit(547, "35b39347e0f69ba0e06265400adbd3fda4357ea5", "f2b1149e8bef2d36e86876732759fbed3b3c163b",
               ("apoly/multiple_filler_adapter_intersection.py", "evidence/multiple-filler-adapter-intersection-v1.json", "work-547.md")),
    WorkCommit(548, "9cec017c4b0daf29a12b92ca2c2e273c9064e68b", "35b39347e0f69ba0e06265400adbd3fda4357ea5",
               ("apoly/multiple_filler_resolution_theorem.py", "evidence/multiple-filler-resolution-theorem-v1.json", "work-548.md")),
    WorkCommit(549, "9a4cf5f702998c2d9c1a4687eeda99989ddf25aa", "9cec017c4b0daf29a12b92ca2c2e273c9064e68b",
               ("apoly/multiple_filler_boundary_attacks.py", "evidence/multiple-filler-boundary-attacks-v1.json", "work-549.md")),
    WorkCommit(550, "824fb2fe885e57517e651d0a231de03e8949e0a6", "9a4cf5f702998c2d9c1a4687eeda99989ddf25aa",
               ("apoly/multiple_filler_cleanroom.py", "evidence/multiple-filler-cleanroom-v1.json", "work-550.md")),
)


FROZEN_ARTIFACTS = (
    ("work-538.md", "47662a82392e68642c2bb1a09255feb09e3763c8e3fe51702c3ed53b1e98366d"),
    ("apoly/multiple_filler_resolution_charter.py", "2518cc04eb574d5a93b7da4b6098e87edf0ae0943369285dc4edd16d8b47f148"),
    ("work-539.md", "77f0aad32708925cccb732d968911d88c89ae9181d3b84d03c15181a2936208a"),
    ("apoly/typed_resolution_complex_format.py", "b184e37afaa9993c6e91e4dabfdeb305b25e92be2f59d7b36fc97f71bf7edbf9"),
    ("work-540.md", "a4a99a1e9c7beeade45501bd693985f9fc64626e04e399ebcce1abf77b996b6d"),
    ("apoly/rank_two_identity_carrier.py", "e0978c1acf5bb7fa6468e6b08571be3e42d5d93997ef33d45f8b88093997ac45"),
    ("evidence/rank-two-identity-carrier-v1.json", "1f830fda1249c2c32a409993534863f42d9126fdb3170f5ff7ba9462dc45c312"),
    ("work-541.md", "739c528fbbfd30d911ded874fec4af5954a08538168021c86f903e843529e7b5"),
    ("apoly/rank_two_identity_survival.py", "686be941b0c3cc9663f0c14df2f867aa93eccf6dfbbe51c7006f869f2543f0ee"),
    ("evidence/rank-two-identity-survival-v1.json", "5ceb5e54f73798d6a37c98d71e8ef5e40752c6cd71ef13a1a6591381c73b28f2"),
    ("work-542.md", "0638c7b8093f7cc7cbff9e8321f8f8a0073948af79eb62c553b4d813c3eccb88"),
    ("apoly/rank_two_forest_transport.py", "ff185cc49d9927be2b700f0661984d465c4439357485f80d64a79c92473cffe9"),
    ("evidence/rank-two-forest-transport-v1.json", "55c614b4bd223ce8594867d15755c281e3aab3e62cd9be671caf814df49a4c51"),
    ("work-543.md", "0a6704716bc3956428e58ab79ce85d1a0634252cf7115d1441a5a73c815ff7cd"),
    ("apoly/principal_filler_resolution.py", "2a92ca1bf816e29711ffd6d81977b5d06ed0b78ad030ba628a2a110c888f320f"),
    ("evidence/principal-filler-resolution-v1.json", "793ce83766e1b26cf73cf5e2a0fa47b2dbd04953b06f67ce1f45dbeee4085a4a"),
    ("work-544.md", "c050485eb33cafc7994cd67d7fcdaa99656d3583aee0f4b4621b2300b7dc06de"),
    ("apoly/mixed_hilbert_burch_resolution.py", "5bcabb399fe2e47fed4e62b93d56cca61d4d1a2497af4e76646b7b7a9a8f0eac"),
    ("evidence/mixed-hilbert-burch-resolution-v1.json", "efa3f7418904ac8b57ec6c79f3e7dc64a3a0ef54c8d992f11e8b6d3735044ba3"),
    ("work-545.md", "d3cd23c6f88ec25c768303819da38dc1db2276334c7fa515b928a701e3fa936a"),
    ("apoly/resolution_specialization.py", "0237642b72b588fe8052edb3e70a7dd4ac618a62f7cc82bef813d48d8db71655"),
    ("evidence/resolution-specialization-v1.json", "e25b135b769dfa4b3e0dbf59c3c6c21c64393977206cff24e19b617171f440f1"),
    ("work-546.md", "c7919ca4c520ced84defb16e32afd648a287233477269fc09d1b48a3badcc460"),
    ("apoly/resolution_homotopy_boundary.py", "a93d6d53b955aba45d5a93498710e043d56f70002cdc98500372514e210af494"),
    ("evidence/resolution-homotopy-boundary-v1.json", "80b08305f1b7d03ed1546fb2bebf5faa363b94d98c01cf7a43feded35b2c53b3"),
    ("work-547.md", "1ce3c32a9c8b66183e572943a9330d984c94be1fd5658f2fd97791a9daa5c13f"),
    ("apoly/multiple_filler_adapter_intersection.py", "b95913995b273226a8d05dac11d8ed32d52cdf1a39cc5e3fd332ef93774a6f34"),
    ("evidence/multiple-filler-adapter-intersection-v1.json", "c5970c4a1776db7dc9bec659822831960d1abc3fc84c74d7cf844e33984ef732"),
    ("work-548.md", "fb989c441f7f4ab9211fd4f1290c426de21981f011ce1e8a0a8f70387c4f37ea"),
    ("apoly/multiple_filler_resolution_theorem.py", "29d9e64c25b5bc05447b273b0806b97014d73e4e48304f1b0c27749b382044e2"),
    ("evidence/multiple-filler-resolution-theorem-v1.json", "647a54d66aca9f008c14776486018d53f0aab890fd3b199b8c8fdcc1d40b947f"),
    ("work-549.md", "865d84a4b5fe67371c066b8810d62551ef5ec920bd09deb4e4dffe0b365ab06a"),
    ("apoly/multiple_filler_boundary_attacks.py", "6793618b27a5f173653d1aa496d1517a1a19a5d792b18ad6d67d5424e17a58c6"),
    ("evidence/multiple-filler-boundary-attacks-v1.json", "3e604fc4449298422fdf4fd4e66f2e3469fd94d6af532c04213d649ae5202c41"),
    ("work-550.md", "25c82a7045eb11d56097ef75ca4a6a8187788ca87fbc6ae4a9cbd1a3658e1951"),
    ("apoly/multiple_filler_cleanroom.py", "76c8c95ec89934d8dd771933c6f1dadde1ea75836371123c0334412f96703caf"),
    ("evidence/multiple-filler-cleanroom-v1.json", "cfb591042f9c1ae408f313310a406c799e66ff5bb25bae98c40d87b62dda876a"),
)


PUBLICATIONS = (
    ("theory-38.md", "3927f53d73b9857c0875170a4415584ed2662597af52173b4711484cf3a6788b"),
    ("theorem-ledger-38.json", "75721c360ff7d58b87fa199e1cb4a7ae3c2a64a68809e161f381c7a14f2afed5"),
    ("presentation-matrix-resolution-atlas.md", "85a634bf630588f46c5393f662e014f48835f86b1f4e9419a9a0f99fb2b3da8d"),
)


LIVING_DOCUMENTS = (
    ("typed-complex.md", "cd76d0b963da09f333cbb7fcf2da870c9e20d3b39fbd94130762b357e2c5e10a"),
    ("operation-fold-geometry.md", "c15ae493c96d46db974d2c4f943544bf6233a3960a9317569c0d295b8472183f"),
)


PREDECESSOR_PUBLICATIONS = (
    ("theory-37.md", "17fc7f6e34fc0e450831be32787e8470f42ad3c572e8d927392a5a300b9e6497"),
    ("theorem-ledger-37.json", "e7e7c1f0058e68d70d460755de4eddf80984f0867391f9471ba168cf9614c98d"),
    ("identity-module-twotype-atlas.md", "e4868e732ff466b04a47912d58b4c3c87ed73a36e583e0b3e1331bb2502fb83c"),
)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    work_sequence_exact: bool
    commit_parents_exact: bool
    commit_subjects_exact: bool
    commit_scopes_exact: bool
    frozen_artifact_count: int
    frozen_artifacts_exact: bool
    publication_count: int
    publications_exact: bool
    living_documents_exact: bool
    predecessor_publications_unchanged: bool
    ledger_record_count: int
    ledger_ids_unique: bool
    ledger_dependencies_resolved: bool
    ledger_artifacts_exist: bool
    theory_anchors_present: bool
    atlas_anchors_present: bool
    living_anchors_present: bool
    report_constants_exact: bool
    promoted_theorems: tuple[str, ...]
    attacks: int
    attack_categories: int
    observers: int
    nonreflections: int
    field_fibers: int
    cleanroom_checks: int
    cleanroom_mismatches: int
    cleanroom_standard_library_only: bool
    capstone_standard_library_only: bool
    campaign_modules_imported: int
    experiments_or_builders_executed: int
    p2_pi3_control_present: bool
    unit_asphericity_present: bool
    mixed_Gamma_computed: bool
    arbitrary_forest_theorem_claimed: bool
    disconnected_theorem_claimed: bool
    nonunit_inverted: bool
    PID_reduction_claimed: bool
    common_coefficient_ontology_claimed: bool
    observer_reflection_claimed: bool
    componentwise_v5_reopening: bool
    permanent_dead_ends: int
    failures: int
    conclusion: str
    digest: str


def _commit_checks():
    parents = subjects = scopes = True
    for row in WORK_COMMITS:
        parents &= _git("show", "-s", "--format=%P", row.commit) == row.parent
        subjects &= _git("show", "-s", "--format=%s", row.commit) == f"Work {row.work}"
        files = tuple(sorted(filter(None, _git(
            "diff-tree", "--no-commit-id", "--name-only", "-r", row.commit
        ).splitlines())))
        scopes &= files == tuple(sorted(row.files))
    return parents, subjects, scopes


def _ledger_checks():
    ledger = json.loads((_root() / "theorem-ledger-38.json").read_text())
    rows = ledger["records"]
    identifiers = [row["id"] for row in rows]
    seen = set()
    dependencies = artifacts = True
    for row in rows:
        dependencies &= all(dependency.startswith("T37.") or dependency in seen
                            for dependency in row["dependencies"])
        artifacts &= all((_root() / path).exists() for path in row["artifacts"])
        seen.add(row["id"])
    return len(rows), len(identifiers) == len(set(identifiers)), dependencies, artifacts


def build_report():
    parents, subjects, scopes = _commit_checks()
    sequence = tuple(row.work for row in WORK_COMMITS) == tuple(range(538, 551))
    frozen_exact = all(_sha(path) == expected for path, expected in FROZEN_ARTIFACTS)
    publications_exact = all(_sha(path) == expected for path, expected in PUBLICATIONS)
    living_exact = all(_sha(path) == expected for path, expected in LIVING_DOCUMENTS)
    predecessors_exact = all(_sha(path) == expected for path, expected in PREDECESSOR_PUBLICATIONS)
    ledger_count, ledger_unique, ledger_dependencies, ledger_artifacts = _ledger_checks()
    constants_exact = (
        _constant("apoly/multiple_filler_resolution_theorem.py", "EXPECTED_REPORT_DIGEST")
        == "7ae778036f0fbaf866d20255d7cc8c94a71ae625dff094d4f46a57193c5ba850"
        and _constant("apoly/multiple_filler_boundary_attacks.py", "EXPECTED_REPORT_DIGEST")
        == "ef95b9c7342ac5fd9c11437372a327aa46361678378c2ee9fc9353266b68fe72"
        and _constant("apoly/multiple_filler_cleanroom.py", "EXPECTED_REPORT_DIGEST")
        == "8f2b536dff335e9fc793b7a6d204443a626f71a4c9ff142c3dea1bd941de441e"
    )
    theorem = json.loads((_root() / "evidence/multiple-filler-resolution-theorem-v1.json").read_text())
    attacks = json.loads((_root() / "evidence/multiple-filler-boundary-attacks-v1.json").read_text())
    adapters = json.loads((_root() / "evidence/multiple-filler-adapter-intersection-v1.json").read_text())
    special = json.loads((_root() / "evidence/resolution-specialization-v1.json").read_text())
    homotopy = json.loads((_root() / "evidence/resolution-homotopy-boundary-v1.json").read_text())
    cleanroom = json.loads((_root() / "evidence/multiple-filler-cleanroom-v1.json").read_text())
    theory_text = (_root() / "theory-38.md").read_text()
    atlas_text = (_root() / "presentation-matrix-resolution-atlas.md").read_text()
    typed_text = (_root() / "typed-complex.md").read_text()
    fold_text = (_root() / "operation-fold-geometry.md").read_text()
    theorem_ids = tuple(row["theorem_id"] for row in theorem["claims"])
    clean_checks = cleanroom["independent_checks"]
    clean_mismatches = len(clean_checks) - sum(clean_checks.values())
    theory_anchors = all(anchor in theory_text for anchor in (
        "PMR-1", "PMR-9", "V(2,z-1)", "Successor frontier"))
    atlas_anchors = all(anchor in atlas_text for anchor in (
        "Mixed Hilbert–Burch panel", "Quadratic-boundary panel",
        "Constructive reopening panel", "Successor route"))
    living_anchors = ("Post–Work-551 presentation matrices" in typed_text
                      and "Post–Work-551 folds as semilinear" in fold_text)
    policy = theorem["promotion_policy"]
    component_reopening = attacks["discovery"]["v4_accepts_disconnected_component"]
    checks = (
        _git("rev-parse", ROOT_COMMIT) == ROOT_COMMIT,
        sequence, parents, subjects, scopes, frozen_exact, publications_exact,
        living_exact, predecessors_exact, ledger_count == 38, ledger_unique,
        ledger_dependencies, ledger_artifacts, theory_anchors, atlas_anchors,
        living_anchors, constants_exact,
        theorem_ids == tuple(f"T38.{index}" for index in range(1, 10)),
        len(attacks["attacks"]) == 36 and all(row["passed"] for row in attacks["attacks"]),
        len(attacks["categories"]) == 14, len(adapters["observers"]) == 13,
        len(adapters["strict_nonreflections"]) == 9,
        len(special["mixed_field_rows"]) == 7, len(clean_checks) == 20,
        clean_mismatches == 0, _stdlib_only("apoly/multiple_filler_cleanroom.py"),
        _stdlib_only("apoly/multiple_filler_resolution_capstone.py"),
        cleanroom["method"]["campaign_modules_imported"] == 0,
        cleanroom["method"]["subprocesses"] == 0,
        homotopy["p_equals_two_control"]["pi3_nonzero"],
        homotopy["principal_unit_lane"]["universal_cover_contractible"],
        not policy["mixed_Gamma_computed"], component_reopening,
        attacks["permanent_dead_ends"] == 0,
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, sequence, parents, subjects, scopes,
        len(FROZEN_ARTIFACTS), frozen_exact, len(PUBLICATIONS), publications_exact,
        living_exact, predecessors_exact, ledger_count, ledger_unique,
        ledger_dependencies, ledger_artifacts, theory_anchors, atlas_anchors,
        living_anchors, constants_exact, theorem_ids, len(attacks["attacks"]),
        len(attacks["categories"]), len(adapters["observers"]),
        len(adapters["strict_nonreflections"]), len(special["mixed_field_rows"]),
        len(clean_checks), clean_mismatches,
        _stdlib_only("apoly/multiple_filler_cleanroom.py"),
        _stdlib_only("apoly/multiple_filler_resolution_capstone.py"),
        cleanroom["method"]["campaign_modules_imported"], 0,
        homotopy["p_equals_two_control"]["pi3_nonzero"],
        homotopy["principal_unit_lane"]["universal_cover_contractible"],
        policy["mixed_Gamma_computed"], False, False, False, False,
        policy["common_ontology_claimed"], False, component_reopening,
        attacks["permanent_dead_ends"], sum(not check for check in checks),
        "the-read-only-capstone-seals-thirteen-committed-works-thirty-seven-frozen-artifacts-three-publications-two-living-updates-thirty-eight-ledger-records-nine-promoted-theorems-thirty-six-attacks-fourteen-categories-thirteen-observers-nine-nonreflections-seven-field-fibers-and-twenty-independent-reconstructions-including-the-p2-pi3-control-unit-asphericity-and-componentwise-v5-reopening-without-campaign-import-replay-predecessor-mutation-PID-collapse-ontology-identification-or-permanent-dead-end",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.root_commit == ROOT_COMMIT and report.work_sequence_exact
        and report.commit_parents_exact and report.commit_subjects_exact
        and report.commit_scopes_exact and report.frozen_artifact_count == 37
        and report.frozen_artifacts_exact and report.publication_count == 3
        and report.publications_exact and report.living_documents_exact
        and report.predecessor_publications_unchanged
        and report.ledger_record_count == 38 and report.ledger_ids_unique
        and report.ledger_dependencies_resolved and report.ledger_artifacts_exist
        and report.theory_anchors_present and report.atlas_anchors_present
        and report.living_anchors_present and report.report_constants_exact
        and report.promoted_theorems == tuple(f"T38.{index}" for index in range(1, 10))
        and report.attacks == 36 and report.attack_categories == 14
        and report.observers == 13 and report.nonreflections == 9
        and report.field_fibers == 7 and report.cleanroom_checks == 20
        and report.cleanroom_mismatches == 0 and report.cleanroom_standard_library_only
        and report.capstone_standard_library_only
        and report.campaign_modules_imported == report.experiments_or_builders_executed == 0
        and report.p2_pi3_control_present and report.unit_asphericity_present
        and not report.mixed_Gamma_computed and not report.arbitrary_forest_theorem_claimed
        and not report.disconnected_theorem_claimed and not report.nonunit_inverted
        and not report.PID_reduction_claimed
        and not report.common_coefficient_ontology_claimed
        and not report.observer_reflection_claimed and report.componentwise_v5_reopening
        and report.permanent_dead_ends == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 551 multiple-filler resolution capstone")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False)), indent=2, sort_keys=True))
