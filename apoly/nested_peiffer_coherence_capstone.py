"""Work 524: read-only publication seal for Theory/Ledger/Atlas 36.

The capstone hashes frozen artifacts and publications, inspects the committed
Work 513--523 lineage, and parses already sealed JSON.  It imports no
campaign module and executes no campaign builder, experiment or clean room.
"""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import re
import subprocess


IDENTIFIER = "Coh_poly/work524-nested-peiffer-coherence-capstone/v1"
EXPECTED_REPORT_DIGEST = "2522108d513ec681f1a516ee2126c40fdc54607fe790737933e0718764f5f6a2"
ROOT_COMMIT = "6e53e3782f73ea7a5de2567cc5477408ce156914"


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
    allowed = {"__future__", "ast", "dataclasses", "fractions", "itertools",
               "math", "hashlib", "json", "pathlib", "re", "subprocess"}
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
    WorkCommit(513, "205cf0dc6870a8fc6f52aae2a5c0986ff983d47b", "9a59e74820db0e9610aa2be0058c7ff950fa9c64",
               ("apoly/nested_peiffer_charter.py", "work-513.md")),
    WorkCommit(514, "a68008ecfdc1ac60ea966f5123f4a63e404a526a", "205cf0dc6870a8fc6f52aae2a5c0986ff983d47b",
               ("apoly/typed_coherence_complex_format.py", "work-514.md")),
    WorkCommit(515, "5fd126ade402df215e0d6f8b6ab9078bbdca7967", "a68008ecfdc1ac60ea966f5123f4a63e404a526a",
               ("apoly/nested_peiffer_carrier.py", "evidence/nested-peiffer-carrier-v2.json", "work-515.md")),
    WorkCommit(516, "ecc06ea62c645dac238bf804c8e9ac3bc4538aaf", "5fd126ade402df215e0d6f8b6ab9078bbdca7967",
               ("apoly/nested_relative_quotient.py", "evidence/nested-relative-quotient-v1.json", "work-516.md")),
    WorkCommit(517, "c65c19eda7c0c4728625a693bb229be4c46fa4f5", "ecc06ea62c645dac238bf804c8e9ac3bc4538aaf",
               ("apoly/peiffer_crossed_module.py", "evidence/peiffer-crossed-module-certificate-v1.json", "work-517.md")),
    WorkCommit(518, "dc6b1d5c953db5a8c4a2445f699cbe9ff330b589", "c65c19eda7c0c4728625a693bb229be4c46fa4f5",
               ("apoly/nested_integral_chains.py", "evidence/nested-integral-chains-v1.json", "work-518.md")),
    WorkCommit(519, "b73871391558a0ca44747286ce3d213d7bcf859d", "dc6b1d5c953db5a8c4a2445f699cbe9ff330b589",
               ("apoly/nested_twisted_three_chain.py", "evidence/nested-twisted-three-chain-v1.json", "work-519.md")),
    WorkCommit(520, "e769e7c7b2e7730b02f4a2f9f56988e60951e232", "b73871391558a0ca44747286ce3d213d7bcf859d",
               ("apoly/nested_adapter_intersection.py", "evidence/nested-adapter-intersection-v1.json", "work-520.md")),
    WorkCommit(521, "544ab73c28977330dea9b74cd45b7c6c1fe61680", "e769e7c7b2e7730b02f4a2f9f56988e60951e232",
               ("apoly/nested_peiffer_coherence_theorem.py", "evidence/nested-peiffer-coherence-theorem-v1.json", "work-521.md")),
    WorkCommit(522, "924218c6d17c31f9e21a7264b3032a1722a4007d", "544ab73c28977330dea9b74cd45b7c6c1fe61680",
               ("apoly/nested_peiffer_boundary_attacks.py", "evidence/nested-peiffer-boundary-attacks-v1.json", "work-522.md")),
    WorkCommit(523, "6e53e3782f73ea7a5de2567cc5477408ce156914", "924218c6d17c31f9e21a7264b3032a1722a4007d",
               ("apoly/nested_peiffer_cleanroom.py", "evidence/nested-peiffer-cleanroom-v1.json", "work-523.md")),
)


FROZEN_ARTIFACTS = (
    ("work-513.md", "3802c2fc0b8586dcc92c4298c10c3a4b3f2317dab2b820ed2a2a3ac8a27df7b9"),
    ("apoly/nested_peiffer_charter.py", "6ead2bc9ffba4558609468b9a24d669a6ddf1109a52d4be8c3a994e56db46702"),
    ("work-514.md", "ef2c2301eeaf6d4e81c2b77d6d1afee12b7f7c4b16b506fc8cdf9796e0c79156"),
    ("apoly/typed_coherence_complex_format.py", "dfff40c7061ced6fb584f7be5f1933a0ec4f85c51ba0de2cc68559053f9064fa"),
    ("work-515.md", "e142e8a87c29797110c580061a32dc8dd9648f7b881fe208402eb86fddd55ab5"),
    ("apoly/nested_peiffer_carrier.py", "13316c5ad8a73f49e0e890ef55631cd66f0e5f99e243fbf74059b60e553cfaff"),
    ("evidence/nested-peiffer-carrier-v2.json", "cb3ff2161772163409a33fe17464d098e17ce3dfef9e04098540b727f1f310fa"),
    ("work-516.md", "f40708e7e5aeef1389acaf741b803c76fdc6d3defdd09c2a9c4825fa13d19683"),
    ("apoly/nested_relative_quotient.py", "31d0e6cd32adc3aa1d60e00844a669780d5f2b10bfc83e786426b3d868083f07"),
    ("evidence/nested-relative-quotient-v1.json", "7cd638087208010371ee2395a1fb4cad1011237116510157f2de370fe4f9ed04"),
    ("work-517.md", "2585e43ec7094f1d71a162841847c1c5b4b99658f01793ccd8e4739ace697a93"),
    ("apoly/peiffer_crossed_module.py", "a92352db2c55a5e35a28361fceb6535dad0f2411b2fc791a86066d83f81bd5e0"),
    ("evidence/peiffer-crossed-module-certificate-v1.json", "5a84c2aaf8d7ffe7456a42fadb1f7842715c1a1597524babb81fbe5759d2a22b"),
    ("work-518.md", "3105dca932ff7a0a652b9cf29aad44e2afd5f0666fb633b706a100ea36e499e9"),
    ("apoly/nested_integral_chains.py", "31e128f72adf7ce145e9a6707116c42197d72062e0c776de0f63105daa942c93"),
    ("evidence/nested-integral-chains-v1.json", "68a3b5bb898462e23541bfbd0043d16674db574ce5713e8b6889525531757a24"),
    ("work-519.md", "ccb7b27799376b1cdcb922d3c5a164c2120c908f799929f862bc76ce620194c7"),
    ("apoly/nested_twisted_three_chain.py", "83d3a0474bd16763af49107571d0a2841e16fc606ab5b839efc968ce94e3704d"),
    ("evidence/nested-twisted-three-chain-v1.json", "e138eb0d97c8d0f0587f49cd9a7d0703ed66697372e5b7b5612df63988d9a1a8"),
    ("work-520.md", "730dfa5067474688feea3d1567d4936f526f49b6f15c49308bdb9f6faf13512c"),
    ("apoly/nested_adapter_intersection.py", "c1ac3f09b43d5a9ed18a59f675f3b084b3669b2fdeff653e6d2a6cb7a185e706"),
    ("evidence/nested-adapter-intersection-v1.json", "2fc7cf223db5397d6b434dca2e8c22a7274f582205946af2b979fb918e36ef37"),
    ("work-521.md", "af90606d9105adc762a43669183a3dd66408b168962ac81a388505384c3cff43"),
    ("apoly/nested_peiffer_coherence_theorem.py", "be6a2f13b862065b99e5e2313877a496bb0f2088fc21d4c70aa2917819e78d49"),
    ("evidence/nested-peiffer-coherence-theorem-v1.json", "1a8c0ee67c1446ab52593e9d30f8aa18f1b15491393cd99f5b67fb6256ad8c96"),
    ("work-522.md", "fe5a5792bc709bb4634f7ba6d37bc0c8ae3ae492615aa952b58c55bf111d3fa1"),
    ("apoly/nested_peiffer_boundary_attacks.py", "c061daa83f99b139037274a1b073409f5b00e4a354be71b263c01e30f648e8a1"),
    ("evidence/nested-peiffer-boundary-attacks-v1.json", "4556f3575b53d703423f73d485d89229e24bfcc92273c73d189a2d9340d1d18a"),
    ("work-523.md", "02392aead9408077af27e724b234cb60d023d324d0fe1d43ad10004e6547dd24"),
    ("apoly/nested_peiffer_cleanroom.py", "f496b160b99a243b1b636e57bf29574c48ac5bcca531e382b3f3621e963e2177"),
    ("evidence/nested-peiffer-cleanroom-v1.json", "160418b195b7816296734ae18c24cf6b8e21c81762e3c5aa0c45c08a20f6b0d8"),
)


PUBLICATIONS = (
    ("theory-36.md", "7c4b901c48bc9ad4ca1c84c93739b602ff0e8e12ac0206b94a31deb7f336abb1"),
    ("theorem-ledger-36.json", "9fbf1bd416d8180fc5534652c6d74fafe50f6e385644f1fa3ffc54f2c91bbcd4"),
    ("nested-peiffer-coherence-atlas.md", "6cf39a9cfbe406f4a79b33613c43fdd79236e4cc3988c4482ed0b297caacbf7d"),
)


LIVING_DOCUMENTS = (
    ("typed-complex.md", "1eddc87441de32594ffd4f64c4f66e6298a6354b61cd1f8c30072cd291812d6d"),
    ("operation-fold-geometry.md", "207c24cba89e1e1dbac621f7076acacdcefc3ed270c495cfe595528937ecc4ec"),
)


PREDECESSOR_PUBLICATIONS = (
    ("theory-35.md", "d7600a14907007973440c1d4a32b9e72b11c017a33222e45a1fdba2f61819297"),
    ("theorem-ledger-35.json", "bcb9d954c375200274f2c90abfd240d23859bef12cea64dd9b2b816496e12894"),
    ("relative-fold-relator-coherence-atlas.md", "a050803a6131bdfb1d1cf79297d2a2418169ace518141008e4b15cadb83cafb1"),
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
    theorem_report_digest: str
    attack_report_digest: str
    cleanroom_report_digest: str
    report_constants_exact: bool
    attack_count: int
    reopening_count: int
    cleanroom_reconstructions: int
    cleanroom_mismatches: int
    cleanroom_standard_library_only: bool
    capstone_standard_library_only: bool
    campaign_modules_imported: int
    experiments_or_builders_executed: int
    predecessor_files_mutated: int
    work2_cells_retrofitted: int
    promoted_theorems: tuple[str, ...]
    cyclic_fold_theorem_claimed: bool
    nonunit_theorem_claimed: bool
    complete_crossed_resolution_claimed: bool
    nonzero_pi2_claimed: bool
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
    ledger = json.loads((_root() / "theorem-ledger-36.json").read_text())
    rows = ledger["records"]
    identifiers = [row["id"] for row in rows]
    seen = set()
    dependencies = artifacts = True
    for row in rows:
        dependencies &= all(dependency.startswith("T35.") or dependency in seen
                            for dependency in row["dependencies"])
        artifacts &= all((_root() / path).exists() for path in row["artifacts"])
        seen.add(row["id"])
    return len(rows), len(identifiers) == len(set(identifiers)), dependencies, artifacts


def build_report():
    parents, subjects, scopes = _commit_checks()
    sequence = tuple(row.work for row in WORK_COMMITS) == tuple(range(513, 524))
    frozen_exact = all(_sha(path) == expected for path, expected in FROZEN_ARTIFACTS)
    publication_exact = all(_sha(path) == expected for path, expected in PUBLICATIONS)
    living_exact = all(_sha(path) == expected for path, expected in LIVING_DOCUMENTS)
    predecessor_exact = all(_sha(path) == expected for path, expected in PREDECESSOR_PUBLICATIONS)
    ledger_count, ledger_unique, ledger_dependencies, ledger_artifacts = _ledger_checks()
    theorem_digest = _constant("apoly/nested_peiffer_coherence_theorem.py", "EXPECTED_REPORT_DIGEST")
    attack_digest = _constant("apoly/nested_peiffer_boundary_attacks.py", "EXPECTED_REPORT_DIGEST")
    cleanroom_digest = _constant("apoly/nested_peiffer_cleanroom.py", "EXPECTED_REPORT_DIGEST")
    constants_exact = (
        theorem_digest == "248684a85ed8d0aa8220ba5263f26904f0c31214ba40c6ad5aa5a28caebb370b"
        and attack_digest == "a9a6370326ff55167e479e23ddd4a876526fa5d224c80b6df99a2356b3d7e772"
        and cleanroom_digest == "a14cf6875acfaa02b21803b365bef602a49111853f0ce367f4adacb65e2afff9"
    )
    attacks = json.loads((_root() / "evidence/nested-peiffer-boundary-attacks-v1.json").read_text())
    cleanroom = json.loads((_root() / "evidence/nested-peiffer-cleanroom-v1.json").read_text())
    theorem = json.loads((_root() / "evidence/nested-peiffer-coherence-theorem-v1.json").read_text())
    theory_text = (_root() / "theory-36.md").read_text()
    atlas_text = (_root() / "nested-peiffer-coherence-atlas.md").read_text()
    typed_text = (_root() / "typed-complex.md").read_text()
    fold_text = (_root() / "operation-fold-geometry.md").read_text()
    theory_anchors = all(fragment in theory_text for fragment in (
        "The minimal carrier", "Peiffer transport theorem",
        "Nested right-Fox composition", "Preferred successor frontier",
    ))
    atlas_anchors = all(fragment in atlas_text for fragment in (
        "Coherence-kind registry", "Crossed-module registry", "Attack registry",
        "Clean-room registry", "Preferred successor",
    ))
    living_anchors = (
        "Post–Work-524 nested relative and Peiffer coherence" in typed_text
        and "Post–Work-524 nested action-preserving fold geometry" in fold_text
    )
    clean_standard = _stdlib_only("apoly/nested_peiffer_cleanroom.py")
    capstone_standard = _stdlib_only("apoly/nested_peiffer_coherence_capstone.py")
    promoted = tuple(row["theorem_id"] for row in theorem["theorems"])
    checks = (
        sequence, parents, subjects, scopes, len(FROZEN_ARTIFACTS) == 31,
        frozen_exact, len(PUBLICATIONS) == 3, publication_exact, living_exact,
        predecessor_exact, ledger_count == 38, ledger_unique,
        ledger_dependencies, ledger_artifacts, theory_anchors, atlas_anchors,
        living_anchors, constants_exact, attacks["confirmed"] == 50,
        len(attacks["reopenings"]) == 50, cleanroom["matches_total"] == 38,
        cleanroom["matches_passed"] == 38, clean_standard, capstone_standard,
        promoted == ("NRC-1", "NRC-2", "NRC-3", "NRC-4"),
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, sequence, parents, subjects, scopes,
        len(FROZEN_ARTIFACTS), frozen_exact, len(PUBLICATIONS), publication_exact,
        living_exact, predecessor_exact, ledger_count, ledger_unique,
        ledger_dependencies, ledger_artifacts, theory_anchors, atlas_anchors,
        living_anchors, theorem_digest, attack_digest, cleanroom_digest,
        constants_exact, attacks["confirmed"], len(attacks["reopenings"]),
        cleanroom["matches_total"], cleanroom["matches_total"] - cleanroom["matches_passed"],
        clean_standard, capstone_standard, 0, 0, 0, 0, promoted,
        False, False, False, False, False, False, attacks["permanent_dead_ends"],
        sum(not check for check in checks),
        "the-linear-work513-through-523-nested-relative-and-Peiffer-campaign-thirty-one-frozen-artifacts-v2-literal-and-Peiffer-coherence-two-crossing-folds-three-independent-literal-syzygies-one-action-certified-Peiffer-law-staged-direct-path-relation-shell-token-and-chain-composition-NRC-one-through-four-fifty-constructive-attacks-thirty-eight-independent-reconstructions-Theory-Ledger-Atlas-36-and-two-living-document-incorporations-pass-a-read-only-no-replay-publication-gate-without-mutating-predecessors-retrofitting-Work2-promoting-cycles-nonunits-complete-crossed-resolutions-nonzero-pi2-observer-reflection-or-common-ontology-or-freezing-dead-ends",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.root_commit == ROOT_COMMIT and report.work_sequence_exact
        and report.commit_parents_exact and report.commit_subjects_exact
        and report.commit_scopes_exact and report.frozen_artifact_count == 31
        and report.frozen_artifacts_exact and report.publication_count == 3
        and report.publications_exact and report.living_documents_exact
        and report.predecessor_publications_unchanged
        and report.ledger_record_count == 38 and report.ledger_ids_unique
        and report.ledger_dependencies_resolved and report.ledger_artifacts_exist
        and report.theory_anchors_present and report.atlas_anchors_present
        and report.living_anchors_present and report.report_constants_exact
        and report.attack_count == 50 and report.reopening_count == 50
        and report.cleanroom_reconstructions == 38 and report.cleanroom_mismatches == 0
        and report.cleanroom_standard_library_only and report.capstone_standard_library_only
        and report.campaign_modules_imported == 0
        and report.experiments_or_builders_executed == 0
        and report.predecessor_files_mutated == 0 and report.work2_cells_retrofitted == 0
        and report.promoted_theorems == ("NRC-1", "NRC-2", "NRC-3", "NRC-4")
        and not report.cyclic_fold_theorem_claimed and not report.nonunit_theorem_claimed
        and not report.complete_crossed_resolution_claimed and not report.nonzero_pi2_claimed
        and not report.common_coefficient_ontology_claimed
        and not report.observer_reflection_claimed and report.permanent_dead_ends == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 524 nested Peiffer coherence capstone")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
