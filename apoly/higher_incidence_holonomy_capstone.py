"""Work 500 read-only capstone for Higher-Incidence Holonomy Intersection.

The capstone hash-checks the linear Work 489--499 evidence, publication
surfaces, dependency closure and retained attack/reopening boundaries.  It
imports no campaign module and executes no experiment or reconstruction.
"""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import re
import subprocess


IDENTIFIER = "Coh_poly/work500-higher-incidence-holonomy-capstone/v1"
EXPECTED_REPORT_DIGEST = "dbf3449dfe27d1bd990b24c9a83dc93382ba1c80d2fb8faca9f5922d2f56f1b7"
ROOT_COMMIT = "9e4e0ed2062490632b613c286513e3ac0eeeb43b"
ARCHIVE_SHA256 = "b60684b6db8ca808f489d0107465067a50befb63da9773f9fa1ed115939d7f21"


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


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


def _git(*arguments):
    process = subprocess.run(
        ("git",) + arguments, cwd=_root(), text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    if process.returncode:
        raise RuntimeError(process.stderr.strip())
    return process.stdout.strip()


def _constant(path, name):
    source = (_root() / path).read_text()
    match = re.search(rf'^{name}\s*=\s*"([^"]+)"', source, re.MULTILINE)
    return match.group(1) if match else ""


def _standard_library_only(path):
    tree = ast.parse((_root() / path).read_text())
    imports = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.add(node.module.split(".")[0])
    return imports <= {
        "__future__", "ast", "collections", "dataclasses", "fractions",
        "functools", "hashlib", "itertools", "json", "math", "pathlib",
        "re", "subprocess",
    }


@dataclass(frozen=True, slots=True)
class WorkCommit:
    work: int
    commit: str
    parent: str
    files: tuple[str, ...]


WORK_COMMITS = (
    WorkCommit(489, "c7e4e836835dcb6f498e43f974e0f47719b9a315", ROOT_COMMIT,
               ("apoly/higher_incidence_intersection_charter.py", "work-489.md")),
    WorkCommit(490, "c71bbe33f17d1e4b48a468465d9436fef4a141ed",
               "c7e4e836835dcb6f498e43f974e0f47719b9a315",
               ("apoly/typed_two_complex_format.py", "work-490.md")),
    WorkCommit(491, "cae19b55eb45f7bc9e9bb920d5d2d4e78f56bdb0",
               "c71bbe33f17d1e4b48a468465d9436fef4a141ed",
               ("apoly/higher_incidence_carrier.py",
                "evidence/higher-incidence-carrier-v1.json", "work-491.md")),
    WorkCommit(492, "a4e054af4cb7f0e64137ae64a2731bb829a4291c",
               "cae19b55eb45f7bc9e9bb920d5d2d4e78f56bdb0",
               ("apoly/twisted_fox_intersection.py", "work-492.md")),
    WorkCommit(493, "df826330340973b7ecbbace18f40175128ad12b1",
               "a4e054af4cb7f0e64137ae64a2731bb829a4291c",
               ("apoly/nested_forest_holonomy.py", "work-493.md")),
    WorkCommit(494, "1f0ab74f9ca404485656b38f034971bb599b9ee3",
               "df826330340973b7ecbbace18f40175128ad12b1",
               ("apoly/etp_holonomy_adapter.py", "work-494.md")),
    WorkCommit(495, "3ce44bcb246aea80dff73dd9cba79065dced4988",
               "1f0ab74f9ca404485656b38f034971bb599b9ee3",
               ("apoly/eml_action_period_adapter.py", "work-495.md")),
    WorkCommit(496, "d1b6db01eab6dd7e82e0abeafa063d91467cd2ea",
               "3ce44bcb246aea80dff73dd9cba79065dced4988",
               ("apoly/factor_poly_incidence_adapter.py", "work-496.md")),
    WorkCommit(497, "95249926389251a73dd5cf721a8a7b662a075f3b",
               "d1b6db01eab6dd7e82e0abeafa063d91467cd2ea",
               ("apoly/holonomy_intersection_theorem.py", "work-497.md")),
    WorkCommit(498, "e41bc0f2fb47f8cc71cc8526b16e56a573fb9993",
               "95249926389251a73dd5cf721a8a7b662a075f3b",
               ("apoly/holonomy_intersection_attacks.py", "work-498.md")),
    WorkCommit(499, "f6c790e22111a734f75b202b47022cf9ab2bacfb",
               "e41bc0f2fb47f8cc71cc8526b16e56a573fb9993",
               ("apoly/holonomy_intersection_cleanroom.py", "work-499.md")),
)


FROZEN_ARTIFACTS = (
    ("work-489.md", "f0294b6a49dddb6dedea9d2340c4e3a3b31bfdd80a16746ed313874de072bb4f"),
    ("work-490.md", "ba96df7444bf095aca032f5eb1710df7df605bbfccc97aaf795448878e580f11"),
    ("work-491.md", "4667a84752ea8adf23cc49e60857a759f791e83a587eeb596eebbc8435e426a9"),
    ("work-492.md", "6a200c33da53350cea120f8d1f10efca9ff8eca383c0f655da64314aac8e335b"),
    ("work-493.md", "c1a4ea9d195b524508dc6e5705256aa2ca5ae2a4582fa2fc503b5ff0b01c36a2"),
    ("work-494.md", "b22b97588714d31446fe80055f926f8bed575f3e0b09f0b56e227ce7a50d5fb9"),
    ("work-495.md", "65f9f49029198e0349b6cb38bcb21d44b344280d336e1b6cd6d03d88410f30a1"),
    ("work-496.md", "abe178f3acfe4efd980309f3d7fe32bfa6823de771abdc12276c41e9ced1c436"),
    ("work-497.md", "c9940bcd1643dab3fc21f19f8bfa79f99e6cf411d1dced0e126221200434d542"),
    ("work-498.md", "45e0f6d5091023009ac576a74b0a036b4b5b362df475c8f2d6b47a1fdd8adfa5"),
    ("work-499.md", "23a1c1b77c6b750fe6cd38613f16206fc92f09d957b7be7109cd316d02c36258"),
    ("apoly/higher_incidence_intersection_charter.py", "1b567f5a55a994897eb3d3c6a55d48a44e884b635fc0cc5ce54c1e12055cdccc"),
    ("apoly/typed_two_complex_format.py", "1317a386b75b07f492bf286aa5a090922abb1a8bf1447b83621d205c8130db61"),
    ("apoly/higher_incidence_carrier.py", "01c440147e73af89c56bdb711f774079aa228620b3741c8710144ee183c9d92e"),
    ("apoly/twisted_fox_intersection.py", "e5d6e4cdcf6fc438cbeea23bbf785c854fb27d74892005ecd59229fc2786491e"),
    ("apoly/nested_forest_holonomy.py", "29e501c6b3707cb3b95dbfd1ec8bfec3e595684bbb59d8466acc5565384efdff"),
    ("apoly/etp_holonomy_adapter.py", "202d5d4bc779cd1079ea9e8ee50c1c067dfa21a86d141dd07e8559d12c6b8f2d"),
    ("apoly/eml_action_period_adapter.py", "a8ed2531b12e53154de6b343048eeefa14d6b31fd3e174914f0b7ed98c9b5404"),
    ("apoly/factor_poly_incidence_adapter.py", "25990ac90fcc280613427a15ead7f56a7beb91c8137b4de129ec3299ed206d2a"),
    ("apoly/holonomy_intersection_theorem.py", "427e084317784b7db3aa173da16b32ffc1388a05c8adc17da8bcce8f3c7b9a17"),
    ("apoly/holonomy_intersection_attacks.py", "8ff56b4ba4f12c5586732717d3f4850a9f217ab306b58c69a4dcee70a16aa00f"),
    ("apoly/holonomy_intersection_cleanroom.py", "2e8143d2e9e4c0fa697118b91f19ef791f343a754a5ce48971f3b746d6d2edd5"),
    ("evidence/higher-incidence-carrier-v1.json", "b60684b6db8ca808f489d0107465067a50befb63da9773f9fa1ed115939d7f21"),
)


PUBLICATIONS = (
    ("theory-34.md", "b1188c4d9063125d59c24bc66cc24490d1a907260b21ea1a3fd9f1b8a4e8e87f"),
    ("theorem-ledger-34.json", "97cca900c605d63cc20834d2b4c81919f592699b3e9ba313a3160c8286e58fa3"),
    ("higher-incidence-holonomy-atlas.md", "967344f5d0f36985f40802253275d4eca81fea6669deee1cae77439772e1c87b"),
)


LIVING_DOCUMENTS = (
    ("typed-complex.md", "1deb674f3b642ef439b19ea5f7652df67f2a7635c5308a606a70e509670eedbf"),
    ("operation-fold-geometry.md", "3cb861fef0dabfd8c9081b0022a377dc715819990e69b4213c408aa94ff5b5e9"),
)


PREDECESSOR_PUBLICATIONS = (
    ("theory-33.md", "3638b7b370db334a11b57c6356443f8ac6cc7a9497ee8a82896004e6fb63e194"),
    ("theorem-ledger-33.json", "72afe9dec007cb60fac1f62c4555c3a8d9be2bd2b12a61f81392374c57f1ffa3"),
    ("work2-twisted-descent-atlas.md", "3336bdec4e11e2982eda7955df0a0cba3253aa6b9cc48de8601006f87777b71d"),
)


ATTACK_NAMES = (
    "face-crossing-fold", "cyclic-fold", "disconnected-bridge",
    "semantic-seal-tamper", "byte-seal-is-semantic-seal",
    "orientation-without-order-reversal", "basepoint-as-absolute-matrix",
    "gauge-as-absolute-matrix", "opposite-Fox-convention",
    "commuting-nested-path", "nonunit-tree-gauge", "nonflat-k",
    "nonflat-t-square", "nonflat-commutator", "torsion-free-reflection",
    "valuation-reflection", "exponentiated-deck-reflection",
    "symmetric-root-reflection", "directed-proof-as-local-system",
    "H2-as-supplied-coherence", "ordinary-H1-classifies-pi1",
    "measure-is-transport", "invented-t-commutation",
    "boundary-matrix-recovers-word", "universal-scalar-observer",
)


REOPENING_NAMES = (
    "fold cycles", "faces crossing fold edges", "nonunit transports",
    "higher coherence", "measure/transport interaction",
    "approximate analytic adapters",
)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    work_commits: tuple[WorkCommit, ...]
    work_sequence_exact: bool
    commit_parents_exact: bool
    commit_subjects_exact: bool
    commit_scopes_exact: bool
    frozen_artifact_count: int
    frozen_artifacts_exact: bool
    archive_sha256: str
    theorem_report_digest: str
    attack_report_digest: str
    cleanroom_report_digest: str
    report_constants_exact: bool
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
    attack_count: int
    attack_names_unique: bool
    reopening_count: int
    reopening_names_unique: bool
    cleanroom_standard_library_only: bool
    capstone_standard_library_only: bool
    campaign_modules_imported: int
    experiment_or_reconstruction_scripts_executed: int
    predecessor_builders_called: int
    work2_cells_retrofitted: int
    missing_three_cells_promoted: int
    nonunit_theorem_claimed: bool
    continuum_theorem_claimed: bool
    common_coefficient_ontology_claimed: bool
    permanent_dead_ends_frozen: int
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
    ledger = json.loads((_root() / "theorem-ledger-34.json").read_text())
    rows = ledger["records"]
    identifiers = [row["id"] for row in rows]
    unique = len(identifiers) == len(set(identifiers))
    seen = set()
    dependencies = artifacts = True
    for row in rows:
        dependencies &= all(dep.startswith("T33.") or dep in seen
                            for dep in row["dependencies"])
        artifacts &= all((_root() / path).exists() for path in row["artifacts"])
        seen.add(row["id"])
    return len(rows), unique, dependencies, artifacts


def build_report():
    parents, subjects, scopes = _commit_checks()
    sequence = tuple(row.work for row in WORK_COMMITS) == tuple(range(489, 500))
    frozen_exact = all(_sha(path) == expected for path, expected in FROZEN_ARTIFACTS)
    publications_exact = all(_sha(path) == expected for path, expected in PUBLICATIONS)
    living_exact = all(_sha(path) == expected for path, expected in LIVING_DOCUMENTS)
    predecessor_exact = all(_sha(path) == expected
                            for path, expected in PREDECESSOR_PUBLICATIONS)
    ledger_count, ledger_unique, ledger_deps, ledger_artifacts = _ledger_checks()

    theorem_digest = _constant(
        "apoly/holonomy_intersection_theorem.py", "EXPECTED_REPORT_DIGEST"
    )
    attack_digest = _constant(
        "apoly/holonomy_intersection_attacks.py", "EXPECTED_REPORT_DIGEST"
    )
    cleanroom_digest = _constant(
        "apoly/holonomy_intersection_cleanroom.py", "EXPECTED_REPORT_DIGEST"
    )
    constants_exact = (
        theorem_digest == "cb5c79b373ddada6b0ffde98dbd9fc79257cfc5bb7d80f86795732548b4e3d42"
        and attack_digest == "3e0ae087b5982d623b720057296beec488881c2ffd7e2f6bb550731e5aea1d0e"
        and cleanroom_digest == "ccb631727bc2cf48be6b2acaf677e8f947938b606d1fecb32dae289a03f95bef"
    )

    theory = (_root() / "theory-34.md").read_text()
    atlas = (_root() / "higher-incidence-holonomy-atlas.md").read_text()
    typed = (_root() / "typed-complex.md").read_text()
    fold = (_root() / "operation-fold-geometry.md").read_text()
    theory_anchors = all(fragment in theory for fragment in (
        "Nested forest–holonomy separation",
        "higher-incidence holonomy intersection theorem",
        "Coefficient visibility", "The three-layer unification",
        "Preferred successor frontier",
    ))
    atlas_anchors = all(fragment in atlas for fragment in (
        "Frozen carrier", "Representation normal form", "Adapter registry",
        "Selective relation probes", "Clean-room registry",
    ))
    living_anchors = (
        "Post–Work-500 higher-incidence holonomy intersection" in typed
        and "Post–Work-500 relation-preserving fold geometry" in fold
    )
    cleanroom_standard = _standard_library_only(
        "apoly/holonomy_intersection_cleanroom.py"
    )
    capstone_standard = _standard_library_only(
        "apoly/higher_incidence_holonomy_capstone.py"
    )
    checks = (
        sequence, parents, subjects, scopes, len(FROZEN_ARTIFACTS) == 23,
        frozen_exact, constants_exact, len(PUBLICATIONS) == 3,
        publications_exact, living_exact, predecessor_exact,
        ledger_count == 28, ledger_unique, ledger_deps, ledger_artifacts,
        theory_anchors, atlas_anchors, living_anchors,
        len(ATTACK_NAMES) == 25 and len(set(ATTACK_NAMES)) == 25,
        len(REOPENING_NAMES) == 6 and len(set(REOPENING_NAMES)) == 6,
        cleanroom_standard, capstone_standard,
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, WORK_COMMITS, sequence, parents, subjects,
        scopes, len(FROZEN_ARTIFACTS), frozen_exact, ARCHIVE_SHA256,
        theorem_digest, attack_digest, cleanroom_digest, constants_exact,
        len(PUBLICATIONS), publications_exact, living_exact, predecessor_exact,
        ledger_count, ledger_unique, ledger_deps, ledger_artifacts,
        theory_anchors, atlas_anchors, living_anchors, len(ATTACK_NAMES),
        len(set(ATTACK_NAMES)) == len(ATTACK_NAMES), len(REOPENING_NAMES),
        len(set(REOPENING_NAMES)) == len(REOPENING_NAMES),
        cleanroom_standard, capstone_standard, 0, 0, 0, 0, 0,
        False, False, False, 0, sum(not check for check in checks),
        "the-linear-work489-through-499-campaign-twenty-three-frozen-artifacts-versioned-seven-vertex-nine-edge-three-face-carrier-nested-forest-contraction-right-Fox-chains-typed-ETP-EML-action-factor-root-and-poly-adapters-representation-normal-form-twenty-five-counterfixtures-six-reopenings-independent-standard-library-reconstruction-Theory-Ledger-Atlas-34-and-two-additive-living-document-incorporations-pass-a-read-only-publication-gate-without-executing-predecessors-retrofitting-Work2-promoting-missing-three-cells-or-freezing-a-common-ontology",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.work_sequence_exact and report.commit_parents_exact
        and report.commit_subjects_exact and report.commit_scopes_exact
        and report.frozen_artifact_count == 23 and report.frozen_artifacts_exact
        and report.archive_sha256 == ARCHIVE_SHA256 and report.report_constants_exact
        and report.publication_count == 3 and report.publications_exact
        and report.living_documents_exact and report.predecessor_publications_unchanged
        and report.ledger_record_count == 28 and report.ledger_ids_unique
        and report.ledger_dependencies_resolved and report.ledger_artifacts_exist
        and report.theory_anchors_present and report.atlas_anchors_present
        and report.living_anchors_present and report.attack_count == 25
        and report.attack_names_unique and report.reopening_count == 6
        and report.reopening_names_unique and report.cleanroom_standard_library_only
        and report.capstone_standard_library_only
        and report.campaign_modules_imported == 0
        and report.experiment_or_reconstruction_scripts_executed == 0
        and report.predecessor_builders_called == 0
        and report.work2_cells_retrofitted == 0
        and report.missing_three_cells_promoted == 0
        and not report.nonunit_theorem_claimed and not report.continuum_theorem_claimed
        and not report.common_coefficient_ontology_claimed
        and report.permanent_dead_ends_frozen == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 500 higher-incidence holonomy capstone")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
