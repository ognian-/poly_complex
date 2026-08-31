"""Work 512 read-only capstone for Relative Fold--Relator Coherence.

The capstone checks the linear Work 501--511 provenance, frozen artifacts,
publication dependency closure, report constants, and retained theorem
boundaries.  It imports no campaign module and executes no experiment,
builder, or clean-room reconstruction.
"""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import re
import subprocess


IDENTIFIER = "Coh_poly/work512-relative-fold-relator-coherence-capstone/v1"
EXPECTED_REPORT_DIGEST = "06635969326a1312c44f232424b4ac42f6dd4a0a8c51b48080bfb35af034df8a"
ROOT_COMMIT = "8948c9190d166e3f0f14060404802f69ff07bc0e"
SOURCE_ARCHIVE_SHA256 = "fff1134f2d65eba92a974a1fa50a2976af27936e1b082189cb257630f9bdc65d"
QUOTIENT_ARCHIVE_SHA256 = "07d09f5f07e396f80336c407dbe0aed2e1438618ae0a7b21c6b82209c5bfd3fb"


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
        "hashlib", "itertools", "json", "math", "pathlib", "re",
        "subprocess",
    }


@dataclass(frozen=True, slots=True)
class WorkCommit:
    work: int
    commit: str
    parent: str
    files: tuple[str, ...]


WORK_COMMITS = (
    WorkCommit(501, "d112016070aafde3ab7b923f505d2c778ea34fb6", ROOT_COMMIT,
               ("apoly/relative_fold_relator_charter.py", "work-501.md")),
    WorkCommit(502, "d6cd56b751b799fa2ef1120dd280c6f5cd991ab6",
               "d112016070aafde3ab7b923f505d2c778ea34fb6",
               ("apoly/typed_three_complex_format.py", "work-502.md")),
    WorkCommit(503, "f38f02bbc08fb25facc67ddfa366fe6dfb0053bc",
               "d6cd56b751b799fa2ef1120dd280c6f5cd991ab6",
               ("apoly/relative_fold_relator_carrier.py",
                "evidence/relative-fold-relator-carrier-v1.json", "work-503.md")),
    WorkCommit(504, "6a40bb31fb504bfc3284ab4dbdff702fe777b8df",
               "f38f02bbc08fb25facc67ddfa366fe6dfb0053bc",
               ("apoly/relative_fold_quotient.py",
                "evidence/relative-fold-relator-quotient-v1.json", "work-504.md")),
    WorkCommit(505, "bd182cbd7034310563d5d3f3df8db1867e69aed7",
               "6a40bb31fb504bfc3284ab4dbdff702fe777b8df",
               ("apoly/twisted_relative_three_chain.py", "work-505.md")),
    WorkCommit(506, "d316c5b03da7b79484aede61af5f9a91b0c32c4e",
               "bd182cbd7034310563d5d3f3df8db1867e69aed7",
               ("apoly/etp_relative_coherence_adapter.py", "work-506.md")),
    WorkCommit(507, "8f0ef29b013cd47eeaf2d00ac728382e180f4c05",
               "d316c5b03da7b79484aede61af5f9a91b0c32c4e",
               ("apoly/eml_action_relative_coherence.py", "work-507.md")),
    WorkCommit(508, "5727d1e40b6fa370cd64751666dc130df7e17bfd",
               "8f0ef29b013cd47eeaf2d00ac728382e180f4c05",
               ("apoly/factor_root_poly_relative_adapter.py", "work-508.md")),
    WorkCommit(509, "94d91bb658195a0bc346056486db980bcef8fc04",
               "5727d1e40b6fa370cd64751666dc130df7e17bfd",
               ("apoly/relative_fold_relator_coherence_theorem.py", "work-509.md")),
    WorkCommit(510, "d9015e314876fe344a867331443533dd5dae7dc9",
               "94d91bb658195a0bc346056486db980bcef8fc04",
               ("apoly/relative_coherence_boundary_attacks.py", "work-510.md")),
    WorkCommit(511, "34833dca813b98396ed61264d8dee60b1e0fa6ad",
               "d9015e314876fe344a867331443533dd5dae7dc9",
               ("apoly/relative_coherence_cleanroom.py", "work-511.md")),
)


FROZEN_ARTIFACTS = (
    ("work-501.md", "b15153ab2536be30e31de1332bdc0ac37145fdbb037585323979b9d2593c53c3"),
    ("work-502.md", "83656e657722371e811f21a126aca64c6e6b0193f6acb221eaa521ffee389f22"),
    ("work-503.md", "e8681ebad70960d7c73eb34fa7642e86cd749fe2c4af4f800c4132fe42f4cdb1"),
    ("work-504.md", "547f9a147ecb01c602f6cb29aafa4987180e56901bb34322ed8c0cae3e8407be"),
    ("work-505.md", "745071690079d5a5fc0329fef91a38b1c124cb82957f00a9020f5bd62a42476d"),
    ("work-506.md", "1d7d518c5a6136f7f67ddb9ac43dc246d4dffa06c7b17a1c6fec8cde761e388e"),
    ("work-507.md", "a6a1adafe2da3aef5506c736b20cdec2f6331c7d8e328c226c896a33920770bb"),
    ("work-508.md", "fffd1be74cd18d029892159d014989f200ad51bb255886be2d75735612c54d15"),
    ("work-509.md", "c5aec45099f885f05bb8ceae259865bca51a38c048c979d79263f7b6755b01d2"),
    ("work-510.md", "7f4a46f35e0394693e2631d333db5729feb43c6fb5d34cb2f49c2becd4786201"),
    ("work-511.md", "b886eb06df406b30c8b8b9b01163028f0ff75b90d57f374144590d90ee7afa73"),
    ("apoly/relative_fold_relator_charter.py", "aad16f37d6b53cadad4ba07d41229eb30d957f36905253354c302410e6dfdeb5"),
    ("apoly/typed_three_complex_format.py", "535b301f8a43f7cc410d2384aa8b322f56d38bc304ab664c303272f001854af5"),
    ("apoly/relative_fold_relator_carrier.py", "82471fb9a0c930b4334139b36f24ffdcbeecb8d7260eb7bb9372a654a0710db0"),
    ("apoly/relative_fold_quotient.py", "06a5d784e594c0de0449cad37483b50d00029200a49e20f8c6152a10209b1215"),
    ("apoly/twisted_relative_three_chain.py", "36b6d8dffef2a50930c8c5e7e93a86b63439e7513442c692f48a88876ccf3037"),
    ("apoly/etp_relative_coherence_adapter.py", "614cc4138ea73946debe732c38cb25e1f8f68d6ffb1e51f0721066be32aee4f2"),
    ("apoly/eml_action_relative_coherence.py", "b0914d798e434a48a25f4764d237cf5e0f8e4a3742c78536f0527c19a67b043a"),
    ("apoly/factor_root_poly_relative_adapter.py", "e5815eb81eeb0a0e618bc9bcb811c29d0c5f7153782e1d36ba8c9ee04da50aa6"),
    ("apoly/relative_fold_relator_coherence_theorem.py", "a58f1db8264022cf46ac95a2d7c5d24eeaeda3a08b298219fc3d89b7572319ec"),
    ("apoly/relative_coherence_boundary_attacks.py", "7d12d57f34e1c56eeef47fba4c355b88464aeda96cc3cf604e76ed9e36635594"),
    ("apoly/relative_coherence_cleanroom.py", "7dee765908467c4d608455ace6cb2bcd778d31cb0c73b7165040552050a690dc"),
    ("evidence/relative-fold-relator-carrier-v1.json", SOURCE_ARCHIVE_SHA256),
    ("evidence/relative-fold-relator-quotient-v1.json", QUOTIENT_ARCHIVE_SHA256),
)


PUBLICATIONS = (
    ("theory-35.md", "d7600a14907007973440c1d4a32b9e72b11c017a33222e45a1fdba2f61819297"),
    ("theorem-ledger-35.json", "bcb9d954c375200274f2c90abfd240d23859bef12cea64dd9b2b816496e12894"),
    ("relative-fold-relator-coherence-atlas.md", "a050803a6131bdfb1d1cf79297d2a2418169ace518141008e4b15cadb83cafb1"),
)


LIVING_DOCUMENTS = (
    ("typed-complex.md", "9378314e77dede2b464d53e4cd586ee5a9a57f3de8cfe666591c3d02034485ba"),
    ("operation-fold-geometry.md", "344e2c93357485fd6aa9f7f6913c2460f78dd0fb0942eee08e18474b5cf82218"),
)


PREDECESSOR_PUBLICATIONS = (
    ("theory-34.md", "b1188c4d9063125d59c24bc66cc24490d1a907260b21ea1a3fd9f1b8a4e8e87f"),
    ("theorem-ledger-34.json", "97cca900c605d63cc20834d2b4c81919f592699b3e9ba313a3160c8286e58fa3"),
    ("higher-incidence-holonomy-atlas.md", "967344f5d0f36985f40802253275d4eca81fea6669deee1cae77439772e1c87b"),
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
    source_archive_sha256: str
    quotient_archive_sha256: str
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
    reopening_count: int
    cleanroom_standard_library_only: bool
    capstone_standard_library_only: bool
    campaign_modules_imported: int
    experiment_or_reconstruction_scripts_executed: int
    predecessor_builders_called: int
    work2_cells_retrofitted: int
    face_crossing_fold_promoted: bool
    literal_three_coherence_promoted: bool
    arbitrary_fold_cycles_claimed: bool
    nonunit_theorem_claimed: bool
    arbitrary_nonliteral_three_cells_claimed: bool
    common_coefficient_ontology_claimed: bool
    observer_reflection_claimed: bool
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
    ledger = json.loads((_root() / "theorem-ledger-35.json").read_text())
    rows = ledger["records"]
    identifiers = [row["id"] for row in rows]
    unique = len(identifiers) == len(set(identifiers))
    seen = set()
    dependencies = artifacts = True
    for row in rows:
        dependencies &= all(dep.startswith("T34.") or dep in seen
                            for dep in row["dependencies"])
        artifacts &= all((_root() / path).exists() for path in row["artifacts"])
        seen.add(row["id"])
    return len(rows), unique, dependencies, artifacts


def build_report():
    parents, subjects, scopes = _commit_checks()
    sequence = tuple(row.work for row in WORK_COMMITS) == tuple(range(501, 512))
    frozen_exact = all(_sha(path) == expected for path, expected in FROZEN_ARTIFACTS)
    publications_exact = all(_sha(path) == expected for path, expected in PUBLICATIONS)
    living_exact = all(_sha(path) == expected for path, expected in LIVING_DOCUMENTS)
    predecessor_exact = all(_sha(path) == expected
                            for path, expected in PREDECESSOR_PUBLICATIONS)
    ledger_count, ledger_unique, ledger_deps, ledger_artifacts = _ledger_checks()

    theorem_digest = _constant(
        "apoly/relative_fold_relator_coherence_theorem.py", "EXPECTED_REPORT_DIGEST"
    )
    attack_digest = _constant(
        "apoly/relative_coherence_boundary_attacks.py", "EXPECTED_REPORT_DIGEST"
    )
    cleanroom_digest = _constant(
        "apoly/relative_coherence_cleanroom.py", "EXPECTED_REPORT_DIGEST"
    )
    constants_exact = (
        theorem_digest == "2c18ec34115f4ec87fb326387ffeaaf2afa30a7b86b10e2468ea088ebe66143f"
        and attack_digest == "c97006c1db3852f138c8f9c5883445a75da070b92abd1e4642c004fd09e0b3bb"
        and cleanroom_digest == "fb34b2254522494928b5a1c5a1c6eeabf28d4c04cdea8f6b5be52242b9601d9b"
    )

    theory = (_root() / "theory-35.md").read_text()
    atlas = (_root() / "relative-fold-relator-coherence-atlas.md").read_text()
    typed = (_root() / "typed-complex.md").read_text()
    fold = (_root() / "operation-fold-geometry.md").read_text()
    theory_anchors = all(fragment in theory for fragment in (
        "The relative fold–relator coherence theorem",
        "Representation variety of the intersection",
        "The unified essence", "Preferred successor frontier",
    ))
    atlas_anchors = all(fragment in atlas for fragment in (
        "Frozen evidence", "Flat-moduli registry", "Coherence registry",
        "Clean-room registry", "Preferred successor",
    ))
    living_anchors = (
        "Post–Work-512 relative fold–relator coherence" in typed
        and "Post–Work-512 relative relation-preserving fold geometry" in fold
    )
    cleanroom_standard = _standard_library_only("apoly/relative_coherence_cleanroom.py")
    capstone_standard = _standard_library_only(
        "apoly/relative_fold_relator_coherence_capstone.py"
    )
    checks = (
        sequence, parents, subjects, scopes, len(FROZEN_ARTIFACTS) == 24,
        frozen_exact, constants_exact, len(PUBLICATIONS) == 3,
        publications_exact, living_exact, predecessor_exact,
        ledger_count == 32, ledger_unique, ledger_deps, ledger_artifacts,
        theory_anchors, atlas_anchors, living_anchors,
        cleanroom_standard, capstone_standard,
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, WORK_COMMITS, sequence, parents, subjects,
        scopes, len(FROZEN_ARTIFACTS), frozen_exact, SOURCE_ARCHIVE_SHA256,
        QUOTIENT_ARCHIVE_SHA256, theorem_digest, attack_digest,
        cleanroom_digest, constants_exact, len(PUBLICATIONS),
        publications_exact, living_exact, predecessor_exact, ledger_count,
        ledger_unique, ledger_deps, ledger_artifacts, theory_anchors,
        atlas_anchors, living_anchors, 39, 9, cleanroom_standard,
        capstone_standard, 0, 0, 0, 0, True, True, False, False, False,
        False, False, 0, sum(not check for check in checks),
        "the-linear-work501-through-511-relative-fold-relator-campaign-twenty-four-frozen-artifacts-two-versioned-evidence-archives-literal-face-crossing-relator-and-three-shell-ordinary-and-right-Fox-contractions-through-d3-separate-ETP-EML-action-factor-valuation-root-and-poly-adapters-flat-moduli-theorem-thirty-nine-boundary-probes-nine-live-reopenings-independent-standard-library-reconstruction-Theory-Ledger-Atlas-35-and-two-additive-living-document-incorporations-pass-a-read-only-no-replay-publication-gate-without-retrofitting-Work2-promoting-cycles-nonunits-or-nonliteral-three-cells-identifying-coefficient-ontologies-or-freezing-dead-ends",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.work_sequence_exact and report.commit_parents_exact
        and report.commit_subjects_exact and report.commit_scopes_exact
        and report.frozen_artifact_count == 24 and report.frozen_artifacts_exact
        and report.source_archive_sha256 == SOURCE_ARCHIVE_SHA256
        and report.quotient_archive_sha256 == QUOTIENT_ARCHIVE_SHA256
        and report.report_constants_exact and report.publication_count == 3
        and report.publications_exact and report.living_documents_exact
        and report.predecessor_publications_unchanged
        and report.ledger_record_count == 32 and report.ledger_ids_unique
        and report.ledger_dependencies_resolved and report.ledger_artifacts_exist
        and report.theory_anchors_present and report.atlas_anchors_present
        and report.living_anchors_present and report.attack_count == 39
        and report.reopening_count == 9
        and report.cleanroom_standard_library_only
        and report.capstone_standard_library_only
        and report.campaign_modules_imported == 0
        and report.experiment_or_reconstruction_scripts_executed == 0
        and report.predecessor_builders_called == 0
        and report.work2_cells_retrofitted == 0
        and report.face_crossing_fold_promoted
        and report.literal_three_coherence_promoted
        and not report.arbitrary_fold_cycles_claimed
        and not report.nonunit_theorem_claimed
        and not report.arbitrary_nonliteral_three_cells_claimed
        and not report.common_coefficient_ontology_claimed
        and not report.observer_reflection_claimed
        and report.permanent_dead_ends_frozen == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 512 relative fold-relator coherence capstone")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
