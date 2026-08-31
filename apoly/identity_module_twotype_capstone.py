"""Work 537: read-only capstone for Theory/Ledger/Atlas 37.

The capstone hashes committed artifacts and publications, inspects the Work
525--536 commit lineage, and parses sealed JSON.  It imports no campaign
module and executes no campaign builder, experiment, or clean room.
"""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import re
import subprocess


IDENTIFIER = "Coh_poly/work537-identity-module-twotype-capstone/v1"
EXPECTED_REPORT_DIGEST = "1e31f87e0fa067773e55ed42c4b44d5285152ff8e5b277d59de6b391eeb29ff8"
ROOT_COMMIT = "09a0aace048eb4ccb6204db1fcc75f4f61a500a3"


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
    WorkCommit(525, "a6f678f9d074866b8f47b73a900f4a3dee5b373b",
               "d6941bf9931c0054bb01cb0716d1333e11b8aa1f",
               ("apoly/identity_module_twotype_charter.py", "work-525.md")),
    WorkCommit(526, "787be044f337a2dd939a62a4bcc0baa9c125e307",
               "a6f678f9d074866b8f47b73a900f4a3dee5b373b",
               ("apoly/typed_identity_complex_format.py", "work-526.md")),
    WorkCommit(527, "36efa38a672ed5f230118e3f39bb7d4d987e266b",
               "787be044f337a2dd939a62a4bcc0baa9c125e307",
               ("apoly/identity_module_carrier.py", "evidence/identity-module-carrier-v3.json", "work-527.md")),
    WorkCommit(528, "c2ce2f6f46fa7ee8eea718d273dde14cb41a5913",
               "36efa38a672ed5f230118e3f39bb7d4d987e266b",
               ("apoly/identity_module_survival.py", "evidence/identity-module-survival-v1.json", "work-528.md")),
    WorkCommit(529, "b98a18921cd7ee2b44ae15b43701102ba3dac690",
               "c2ce2f6f46fa7ee8eea718d273dde14cb41a5913",
               ("apoly/identity_module_nested_transport.py", "evidence/identity-module-nested-transport-v1.json", "work-529.md")),
    WorkCommit(530, "7f102553cd39cb1dc4d969fa73fb152796e05217",
               "b98a18921cd7ee2b44ae15b43701102ba3dac690",
               ("apoly/identity_module_fox_cover.py", "evidence/identity-module-fox-cover-v1.json", "work-530.md")),
    WorkCommit(531, "a3a4efde2b1831b3f9075b624896a79f09c1de20",
               "7f102553cd39cb1dc4d969fa73fb152796e05217",
               ("apoly/identity_module_twotype.py", "evidence/identity-module-twotype-v1.json", "work-531.md")),
    WorkCommit(532, "9e1acfec3c4af969c134398c7a8988ab7f6d5658",
               "a3a4efde2b1831b3f9075b624896a79f09c1de20",
               ("apoly/identity_module_specialization.py", "evidence/identity-module-specialization-v1.json", "work-532.md")),
    WorkCommit(533, "243a17a1f21cb0aea8db7902735c6facfb615ee5",
               "9e1acfec3c4af969c134398c7a8988ab7f6d5658",
               ("apoly/identity_module_adapter_intersection.py", "evidence/identity-module-adapter-intersection-v1.json", "work-533.md")),
    WorkCommit(534, "68212292386064c950b6157c2872e6521db0afdc",
               "243a17a1f21cb0aea8db7902735c6facfb615ee5",
               ("apoly/identity_module_twotype_theorem.py", "evidence/identity-module-twotype-theorem-v1.json", "work-534.md")),
    WorkCommit(535, "0ce27472d1e2538711b5710144a36a31816736cf",
               "68212292386064c950b6157c2872e6521db0afdc",
               ("apoly/identity_module_boundary_attacks.py", "evidence/identity-module-boundary-attacks-v1.json", "work-535.md")),
    WorkCommit(536, "09a0aace048eb4ccb6204db1fcc75f4f61a500a3",
               "0ce27472d1e2538711b5710144a36a31816736cf",
               ("apoly/identity_module_cleanroom.py", "evidence/identity-module-cleanroom-v1.json", "work-536.md")),
)


FROZEN_ARTIFACTS = (
    ("work-525.md", "f1a97634b594fe0a284ca03ee6e03b8c4a0ed10dc567d2574cd1a3b35534dacc"),
    ("apoly/identity_module_twotype_charter.py", "e54d80f305b3d8263626dfe01e04dfebc61887b62c48561dc58044ae74913cce"),
    ("work-526.md", "f43876273f69a17faaa5eb2ac759ab0f0adea84f4bf73bfcfb64cbb517634e15"),
    ("apoly/typed_identity_complex_format.py", "6ebbc4a82bb9129560803f5e1ed99d0e5e7f4396fef9c3d0dc70a446997ae2f1"),
    ("work-527.md", "daae74bcc95222c4d55d6f1bf6ac5134959dcb0f62ed4a9041d7ea2d65a7abf8"),
    ("apoly/identity_module_carrier.py", "944055895cf96c23ade0dcbfaa2157ba85da0a2e595008178287202a8cc19197"),
    ("evidence/identity-module-carrier-v3.json", "cd12be5550f5eaa54530888004b0ca45c52e5ebaddfa6679ecbf8284441e83ab"),
    ("work-528.md", "110e354e8627a4fd437ea2d27558e65ab0b1bfb9626edb518344831ba86d2661"),
    ("apoly/identity_module_survival.py", "94ab5cf27fa978f6aef85c4154b0399cf64a31a76ca7540ac22d4fb03e0503da"),
    ("evidence/identity-module-survival-v1.json", "45b76e39625ba466275b6c4b6d6480ce5bc051e3290cd52235cd0ce431ad9c51"),
    ("work-529.md", "43dba6a057ea31c9052a4383f916a1a3b2976db1ae94e1162731e159deebe186"),
    ("apoly/identity_module_nested_transport.py", "5d67067656d70018177d532ba40dbf0b2619b041078cf43cbb15875bc5b6fcdf"),
    ("evidence/identity-module-nested-transport-v1.json", "a96522499d95420d7123db772f1b41b62d612bef021b03c3a8522ad62b23bdbd"),
    ("work-530.md", "1338a56d2619e0215f96e51f66e4c27e018479905ab4da4415c57a987a530870"),
    ("apoly/identity_module_fox_cover.py", "e860e476be2891b564b3d2b208645fbeee6b0d7148ea597d9b9e5b93bfae41c5"),
    ("evidence/identity-module-fox-cover-v1.json", "b8baf8238b07114faaf3cdb0e8156607a841532469f69cc42361bd0e18fd8690"),
    ("work-531.md", "f5708a1582ca44235c32997cf3a1e285f5279cce314e92e56329c865e87d2271"),
    ("apoly/identity_module_twotype.py", "c7b3501b2fc110d35dfc56a4e33122640904b46a70561122a675e43d58be446d"),
    ("evidence/identity-module-twotype-v1.json", "bfcd7879257372f49379980bbbc6c95d238f5fd1410825b35f0fb13955c9cfd9"),
    ("work-532.md", "6bd8911d1d7404e980ccdfbc072bb58b60cb08d6875391a329f569e0917f6af7"),
    ("apoly/identity_module_specialization.py", "e7ebc7e385c0bc2fe770b83c1ff5833b3598e44780edab247ec627c342d167db"),
    ("evidence/identity-module-specialization-v1.json", "b93beddbb6aa05a0ab238afa74782e1753c58d4d293c332478101dfa009b4607"),
    ("work-533.md", "a07d89c609a56ffb865dbf3cbdc6d597327c0ecec3147c5724ed768e55512f46"),
    ("apoly/identity_module_adapter_intersection.py", "a2c50fbe90a64d654b1cdc2f68e5b4208ef69cf4841f0c4022c5d8d359071fe8"),
    ("evidence/identity-module-adapter-intersection-v1.json", "3c18327d3eeb5a41d7c07f8f5763c8d4c090c5754c10a527f25868d8a6b1d290"),
    ("work-534.md", "aa38822cdbd982c6a1c7c59403d53ef2ad861b38d775d51261c774930c667879"),
    ("apoly/identity_module_twotype_theorem.py", "918c8746e55072f7ae7208d6c3ab90bba7ac6912ec3b1079c12735dadecd9f31"),
    ("evidence/identity-module-twotype-theorem-v1.json", "d76348e2332fa8b7b63a6550db66ddd6fc93511a9c678c61bae0bf8c24410c12"),
    ("work-535.md", "bd0a24cf9462e73a7caf9fc074bddb46fa41b43a5a7254d712fa7acce0326eaa"),
    ("apoly/identity_module_boundary_attacks.py", "8e37b8a2df51bc0a769498f5d3ad57768be46b3d927990d4b920d9c57311ad62"),
    ("evidence/identity-module-boundary-attacks-v1.json", "096874399328c2aa88c394b090ec4d9063c4521e7e69769078924af04b3be27c"),
    ("work-536.md", "43eefceb8271de6ba89e0ab173e2f95057c7c8b9674a4268aaae2ccb5be21d08"),
    ("apoly/identity_module_cleanroom.py", "0780d345aa350f13ba3ea087dee1e3825e917e15bfef8e52da42c3b6a869489b"),
    ("evidence/identity-module-cleanroom-v1.json", "afbe995bfe4de32608a7adbbe76375eb9aaffd0e969a063a54cd62c46dd92d6e"),
)


PUBLICATIONS = (
    ("theory-37.md", "17fc7f6e34fc0e450831be32787e8470f42ad3c572e8d927392a5a300b9e6497"),
    ("theorem-ledger-37.json", "e7e7c1f0058e68d70d460755de4eddf80984f0867391f9471ba168cf9614c98d"),
    ("identity-module-twotype-atlas.md", "e4868e732ff466b04a47912d58b4c3c87ed73a36e583e0b3e1331bb2502fb83c"),
)


LIVING_DOCUMENTS = (
    ("typed-complex.md", "ab6711cf296b4342b87d6f5a5259fb1520a5f7a9dc2511a02ab5223d5e8b13e4"),
    ("operation-fold-geometry.md", "d8fb21b916ab3a373320fb59156b4a14dd56a34ee5bf97ac8b50edfd75f205d7"),
)


PREDECESSOR_PUBLICATIONS = (
    ("theory-36.md", "7c4b901c48bc9ad4ca1c84c93739b602ff0e8e12ac0206b94a31deb7f336abb1"),
    ("theorem-ledger-36.json", "9fbf1bd416d8180fc5534652c6d74fafe50f6e385644f1fa3ffc54f2c91bbcd4"),
    ("nested-peiffer-coherence-atlas.md", "6cf39a9cfbe406f4a79b33613c43fdd79236e4cc3988c4482ed0b297caacbf7d"),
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
    proof_obligations: int
    attacks: int
    reopenings: int
    positive_extensions: int
    cleanroom_reconstructions: int
    cleanroom_mismatches: int
    cleanroom_standard_library_only: bool
    capstone_standard_library_only: bool
    campaign_modules_imported: int
    experiments_or_builders_executed: int
    cyclic_fold_theorem_claimed: bool
    nonunit_local_system_theorem_claimed: bool
    arbitrary_presentation_theorem_claimed: bool
    complete_crossed_resolution_claimed: bool
    common_coefficient_ontology_claimed: bool
    observer_reflection_claimed: bool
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
    ledger = json.loads((_root() / "theorem-ledger-37.json").read_text())
    rows = ledger["records"]
    identifiers = [row["id"] for row in rows]
    seen = set()
    dependencies = artifacts = True
    for row in rows:
        dependencies &= all(dependency.startswith("T36.") or dependency in seen
                            for dependency in row["dependencies"])
        artifacts &= all((_root() / path).exists() for path in row["artifacts"])
        seen.add(row["id"])
    return len(rows), len(identifiers) == len(set(identifiers)), dependencies, artifacts


def build_report():
    parents, subjects, scopes = _commit_checks()
    sequence = tuple(row.work for row in WORK_COMMITS) == tuple(range(525, 537))
    frozen_exact = all(_sha(path) == expected for path, expected in FROZEN_ARTIFACTS)
    publication_exact = all(_sha(path) == expected for path, expected in PUBLICATIONS)
    living_exact = all(_sha(path) == expected for path, expected in LIVING_DOCUMENTS)
    predecessor_exact = all(_sha(path) == expected for path, expected in PREDECESSOR_PUBLICATIONS)
    ledger_count, ledger_unique, ledger_dependencies, ledger_artifacts = _ledger_checks()
    theorem_digest = _constant("apoly/identity_module_twotype_theorem.py", "EXPECTED_REPORT_DIGEST")
    attack_digest = _constant("apoly/identity_module_boundary_attacks.py", "EXPECTED_REPORT_DIGEST")
    cleanroom_digest = _constant("apoly/identity_module_cleanroom.py", "EXPECTED_REPORT_DIGEST")
    constants_exact = (
        theorem_digest == "8b8f7ade45cf2fb045a29987e59cf2c0dd4c739238f5170b32561b2d3c70ca51"
        and attack_digest == "4684882eae8bec106055f7c1fe7b830c7e7c174e14db72f2225c31c83ef28343"
        and cleanroom_digest == "d76af982946acc0353229e1ba74a98b3948cdd672ea0c7c2d2155f41d9ca5f03"
    )
    theorem = json.loads((_root() / "evidence/identity-module-twotype-theorem-v1.json").read_text())
    attacks = json.loads((_root() / "evidence/identity-module-boundary-attacks-v1.json").read_text())
    cleanroom = json.loads((_root() / "evidence/identity-module-cleanroom-v1.json").read_text())
    theory_text = (_root() / "theory-37.md").read_text()
    atlas_text = (_root() / "identity-module-twotype-atlas.md").read_text()
    typed_text = (_root() / "typed-complex.md").read_text()
    fold_text = (_root() / "operation-fold-geometry.md").read_text()
    theorem_ids = tuple(row["theorem_id"] for row in theorem["theorems"])
    theory_anchors = all(anchor in theory_text for anchor in (
        "IM2-1", "IM2-5", "pi_2(X_p)=R/(p)", "operatorname{Syz}",
        "multiple-filler presentation-matrix"))
    atlas_anchors = all(anchor in atlas_text for anchor in (
        "Peiffer-survival panel", "Polynomial 2-type panel", "Specialization panel",
        "Successor route"))
    living_anchors = ("Post–Work-537 identity modules" in typed_text
                      and "Post–Work-537 folds on identity modules" in fold_text)
    proof_obligations = len(theorem["proof_obligations"])
    attack_count = len(attacks["attacks"])
    reopening_count = len(attacks["reopenings"])
    positive_count = len(attacks["positive_extensions"])
    reconstruction_count = cleanroom["matches_total"]
    mismatches = reconstruction_count - cleanroom["matches_passed"]
    checks = (
        _git("rev-parse", ROOT_COMMIT) == ROOT_COMMIT,
        sequence, parents, subjects, scopes, frozen_exact, publication_exact,
        living_exact, predecessor_exact, ledger_count == 41, ledger_unique,
        ledger_dependencies, ledger_artifacts, theory_anchors, atlas_anchors,
        living_anchors, constants_exact,
        theorem_ids == tuple(f"IM2-{index}" for index in range(1, 6)),
        proof_obligations == 18, attack_count == reopening_count == 57,
        positive_count == 2, reconstruction_count == 66, mismatches == 0,
        _stdlib_only("apoly/identity_module_cleanroom.py"),
        _stdlib_only("apoly/identity_module_twotype_capstone.py"),
        cleanroom["campaign_modules_imported"] == 0,
        cleanroom["campaign_experiments_executed"] == 0,
        attacks["permanent_dead_ends"] == 0,
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, sequence, parents, subjects, scopes,
        len(FROZEN_ARTIFACTS), frozen_exact, len(PUBLICATIONS), publication_exact,
        living_exact, predecessor_exact, ledger_count, ledger_unique,
        ledger_dependencies, ledger_artifacts, theory_anchors, atlas_anchors,
        living_anchors, constants_exact, theorem_ids, proof_obligations,
        attack_count, reopening_count, positive_count, reconstruction_count,
        mismatches, _stdlib_only("apoly/identity_module_cleanroom.py"),
        _stdlib_only("apoly/identity_module_twotype_capstone.py"),
        cleanroom["campaign_modules_imported"], cleanroom["campaign_experiments_executed"],
        False, False, False, False, False, False, attacks["permanent_dead_ends"],
        sum(not check for check in checks),
        "the-read-only-capstone-seals-twelve-committed-works-thirty-four-frozen-artifacts-three-publications-two-living-updates-forty-one-ledger-records-five-theorems-eighteen-obligations-fifty-seven-attacks-and-reopenings-two-positive-extensions-and-sixty-six-cleanroom-reconstructions-with-no-campaign-import-experiment-predecessor-mutation-ontology-identification-or-permanent-dead-end",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.root_commit == ROOT_COMMIT
        and report.work_sequence_exact and report.commit_parents_exact
        and report.commit_subjects_exact and report.commit_scopes_exact
        and report.frozen_artifact_count == 34 and report.frozen_artifacts_exact
        and report.publication_count == 3 and report.publications_exact
        and report.living_documents_exact and report.predecessor_publications_unchanged
        and report.ledger_record_count == 41 and report.ledger_ids_unique
        and report.ledger_dependencies_resolved and report.ledger_artifacts_exist
        and report.theory_anchors_present and report.atlas_anchors_present
        and report.living_anchors_present and report.report_constants_exact
        and report.promoted_theorems == tuple(f"IM2-{index}" for index in range(1, 6))
        and report.proof_obligations == 18
        and report.attacks == report.reopenings == 57 and report.positive_extensions == 2
        and report.cleanroom_reconstructions == 66 and report.cleanroom_mismatches == 0
        and report.cleanroom_standard_library_only and report.capstone_standard_library_only
        and report.campaign_modules_imported == report.experiments_or_builders_executed == 0
        and not report.cyclic_fold_theorem_claimed
        and not report.nonunit_local_system_theorem_claimed
        and not report.arbitrary_presentation_theorem_claimed
        and not report.complete_crossed_resolution_claimed
        and not report.common_coefficient_ontology_claimed
        and not report.observer_reflection_claimed and report.permanent_dead_ends == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 537 identity-module capstone")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False)), indent=2, sort_keys=True))
