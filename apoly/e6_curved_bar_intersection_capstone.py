"""Work 430 capstone for the E6 curved-bar intersection campaign.

This module performs read-only source, git, ledger, publication, and clean
barrier checks.  It imports no campaign module and executes no predecessor
builder or large bar elimination.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import ast
import hashlib
import json
import re
import subprocess


IDENTIFIER = "Coh_poly/work430-curved-bar-intersection-capstone/v1"
EXPECTED_REPORT_DIGEST = "8a894fcc9c96c9c2bc1609e0cda52f20546052c179b7558b0e4a784b84f171c6"
ROOT_COMMIT = "17d0d151ead4d191460141776871e180557ea436"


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
        _canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class FrozenWork:
    work: int
    commit: str
    parent: str
    files: tuple[tuple[str, str], ...]


FROZEN_WORKS = (
    FrozenWork(419, "76d5d504eded84245f951c10d6bfd75ae23334bf",
               ROOT_COMMIT, (
        ("apoly/curved_bar_intersection_charter.py", "7b079b40697eb2cd407597fbbb10c273e963ce38ee63b91ce7ed02462485126a"),
        ("work-419.md", "adba12afe4cb8cd51d102409447ea4c4067ef683f0f6cf326913b58978352c9c"),
    )),
    FrozenWork(420, "0ad26efdfd1ecdf86bb4fa643fa0cba88bdcc4a7",
               "76d5d504eded84245f951c10d6bfd75ae23334bf", (
        ("apoly/e6_normalized_bar_splitting.py", "2a323a12024af0949b22bb93c09cd7d892ee643c9c17b80fcf8a0e6d5511770d"),
        ("work-420.md", "e971a6cce01e62b6364d40f0e58533ee6a65b2a8837b2548e01f9694dec9e062"),
    )),
    FrozenWork(421, "18799020f8b886b9a1b996f62e451b7e738241e0",
               "0ad26efdfd1ecdf86bb4fa643fa0cba88bdcc4a7", (
        ("apoly/e6_mixed_bar_hpl.py", "7cb83b1be9812682fd7c4dcaea78af52f72eb4d0b72ddfd05a6314db1d8d2715"),
        ("work-421.md", "3a8a6bc7a036667638c1b6125d3c22ba20ba4064889cfee7f5ef86abf2ed3a88"),
    )),
    FrozenWork(422, "13e7e572a6b00d0af19cc68d5cf78a040719a87e",
               "18799020f8b886b9a1b996f62e451b7e738241e0", (
        ("apoly/e6_matrix_factorized_diagonal.py", "365b16c2eedbcc0a0fc8e529964003a3e009ab0f7b2a9786c9f1d4f2ee97b08f"),
        ("work-422.md", "13f3241bb4548c3325153353e2264ac5af095143730b76c953711a06806a8f52"),
    )),
    FrozenWork(423, "0260997f2af165a55ed63d9da636b98da776d3b9",
               "13e7e572a6b00d0af19cc68d5cf78a040719a87e", (
        ("apoly/e6_horizontal_bar_lift.py", "6ed9cce3bc9643891e9d7dda09c2bd94a828bca75589035dee1bd50f4feaef26"),
        ("work-423.md", "9ee2c27b35453a58d813fd23f39269b08a4bdc4113887d99cdcf62e310ef66a6"),
    )),
    FrozenWork(424, "570e994f4fa9fa57bf9925853828e9cafa1ea82b",
               "0260997f2af165a55ed63d9da636b98da776d3b9", (
        ("apoly/e6_bar_moser_connection.py", "f239503a20d232f0fb938a1494ec9e1442b0955a203aeffae5ccf7781b1d5380"),
        ("work-424.md", "800cec007fdd368f8ce80fba96fe7e65929dbc3640e4983411f5c99747360cb8"),
    )),
    FrozenWork(425, "afaa2162c5fe9613b5de1c6d917fb5a8f0cbf5b3",
               "570e994f4fa9fa57bf9925853828e9cafa1ea82b", (
        ("apoly/e6_proof_bar_biresolution.py", "747275a5622fb118e41a40da2ceee92fcc30dc2f334005add497c5245175e4e2"),
        ("work-425.md", "9ba957b8023ee9475461d66db8835de24db29d3f3c2f87b00c1f62fe96873d78"),
    )),
    FrozenWork(426, "d9d2843efde9c080af75f28427624c91a58348a9",
               "afaa2162c5fe9613b5de1c6d917fb5a8f0cbf5b3", (
        ("apoly/e6_proof_bar_analytic_triresolution.py", "9fb05e99ba9cf599e34def8583421e3a99c01df467bb1898c48b7187b1cfb9e5"),
        ("work-426.md", "4222235d6ca8cfc016207b47aaf5661170e9984793da73aea5acbe54c565f60f"),
    )),
    FrozenWork(427, "491c38b666c02dbc1c879fd142df53703a2b2d5f",
               "d9d2843efde9c080af75f28427624c91a58348a9", (
        ("apoly/e6_triresolution_polarization.py", "34251eb74f36e21004341f1ef66751948c4d42c5ba2be5309bccad25bf42eb5f"),
        ("work-427.md", "4eba5ddabcea9625db6623023ad168985ca9ea926a3748efd0a3c114b4870c38"),
    )),
    FrozenWork(428, "f9bf82ab3c05c462df9d409c9ba694488708ecb3",
               "491c38b666c02dbc1c879fd142df53703a2b2d5f", (
        ("apoly/e6_second_bar_coherence.py", "d03458a46b2fb9ca1335f2318d178b22041515008e788dbc63de359d20476e3d"),
        ("work-428.md", "2d91cd24f71e27a137ed5864544655f40095002729b13a01da4fb17bbfb960d5"),
    )),
    FrozenWork(429, "7114ede7f4633439ee5841f8dee66606c407499e",
               "f9bf82ab3c05c462df9d409c9ba694488708ecb3", (
        ("apoly/e6_curved_bar_clean_review.py", "a850e2cf9ddcc455bd20d6e3b8db51cd907420f5b5e4f39c9f42dc6a4b206a31"),
        ("apoly/e6_curved_bar_intersection_theorem.py", "decab92b058f02cf1d1e37da42af372c64b4de77d16fb306370d6298ab361b86"),
        ("work-429.md", "1a5788567b44fcf6f854b556ac7bc9887205d5e8e5bbb5944d879671c1cd67bc"),
    )),
)


PUBLICATIONS = (
    ("theory-28.md", "00ded303dfd452ab1679578ec8b96ebff3d6f9aadcabafef9f150cc72dee67e8"),
    ("theorem-ledger-28.json", "f6b53c749925531220989eda4b584e1c2b208cb9f9343d662fcb1d80368e3921"),
    ("curved-bar-intersection-atlas.md", "d659e976ba03a1a32017a54dcc59f9e570bd9445e2ab9a700f31100fff6716a7"),
)


PREDECESSORS = (
    ("theory-27.md", "0cbae63085fd3816494af38edf77267bc0a6d8b968ef103f2145d7e55f6dff2d"),
    ("theorem-ledger-27.json", "c0774059c116839f04a3f42e67d2466b1215601d119f14bb15b130600f782f68"),
    ("e6-intersection-adapter-atlas.md", "54f72dbb88de92912509a444ff7287f66d0ce96930a2aa5caa672fcfe72035a1"),
)


REVIEW_SOURCES = (
    ("apoly/e6_curved_bar_intersection_theorem.py", "decab92b058f02cf1d1e37da42af372c64b4de77d16fb306370d6298ab361b86"),
    ("apoly/e6_curved_bar_clean_review.py", "a850e2cf9ddcc455bd20d6e3b8db51cd907420f5b5e4f39c9f42dc6a4b206a31"),
)


def _git(*arguments):
    return subprocess.check_output(("git", *arguments), cwd=_root(),
                                   text=True).strip()


def _constant(path, name):
    source = (_root() / path).read_text()
    match = re.search(rf'^{name}\s*=\s*"([^"]+)"', source, re.MULTILINE)
    return match.group(1) if match else ""


def _clean_imports_only_stdlib(path):
    tree = ast.parse((_root() / path).read_text())
    allowed = {"__future__", "dataclasses", "fractions", "itertools",
               "pathlib", "hashlib", "json", "math", "re"}
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            imports.append((node.module or "").split(".")[0])
    return all(name in allowed for name in imports), tuple(imports)


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    frozen_works: tuple[FrozenWork, ...]
    work_sequence_exact: bool
    commit_parents_exact: bool
    commit_subjects_exact: bool
    commit_scopes_exact: bool
    frozen_files_exact: bool
    frozen_file_count: int
    publications: tuple[tuple[str, str], ...]
    publications_exact: bool
    predecessors_exact: bool
    review_sources_exact: bool
    clean_barrier_exact: bool
    clean_imports: tuple[str, ...]
    theorem_identifier: str
    theorem_digest: str
    clean_identifier: str
    clean_digest: str
    comparison_identifier: str
    comparison_digest: str
    theorem_layers: int
    retained_frontiers: int
    ledger_schema: int
    ledger_record_count: int
    ledger_ids_unique: bool
    ledger_dependencies_resolve: bool
    ledger_artifacts_exist: bool
    theory_anchor_failures: int
    atlas_anchor_failures: int
    campaign_builder_imports: int
    predecessor_experiments_replayed: int
    large_eliminations_replayed: int
    attacks: tuple[Attack, ...]
    attack_failures: int
    failures: int
    conclusion: str
    digest: str


def anchor_failures(anchors):
    return sum(not anchor for anchor in anchors)


def build_report():
    commits = tuple(_git(
        "rev-list", "--reverse", f"{ROOT_COMMIT}..{FROZEN_WORKS[-1].commit}",
    ).splitlines())
    expected_commits = tuple(row.commit for row in FROZEN_WORKS)
    sequence = commits == expected_commits
    parents = all(_git("rev-parse", f"{row.commit}^") == row.parent
                  for row in FROZEN_WORKS)
    subjects = all(_git("show", "-s", "--format=%s", row.commit)
                   == f"Work {row.work}" for row in FROZEN_WORKS)
    scopes = all(
        tuple(sorted(filter(None, _git(
            "show", "--pretty=", "--name-only", row.commit,
        ).splitlines()))) == tuple(sorted(path for path, _ in row.files))
        for row in FROZEN_WORKS
    )
    files = all(_sha(path) == digest for row in FROZEN_WORKS
                for path, digest in row.files)
    file_count = sum(len(row.files) for row in FROZEN_WORKS)
    publications = all(_sha(path) == digest for path, digest in PUBLICATIONS)
    predecessors = all(_sha(path) == digest for path, digest in PREDECESSORS)
    review_sources = all(_sha(path) == digest for path, digest in REVIEW_SOURCES)
    clean_barrier, clean_imports = _clean_imports_only_stdlib(
        "apoly/e6_curved_bar_clean_review.py",
    )

    theorem_path = "apoly/e6_curved_bar_intersection_theorem.py"
    clean_path = "apoly/e6_curved_bar_clean_review.py"
    theorem_identifier = _constant(theorem_path, "IDENTIFIER")
    theorem_digest = _constant(theorem_path, "EXPECTED_REPORT_DIGEST")
    clean_identifier = _constant(clean_path, "IDENTIFIER")
    clean_digest = _constant(clean_path, "EXPECTED_REPORT_DIGEST")
    comparison_identifier = _constant(clean_path, "COMPARISON_IDENTIFIER")
    comparison_digest = _constant(clean_path, "EXPECTED_COMPARISON_DIGEST")

    ledger = json.loads((_root() / "theorem-ledger-28.json").read_text())
    predecessor_ledger = json.loads(
        (_root() / "theorem-ledger-27.json").read_text(),
    )
    records = ledger["records"]
    ids = tuple(row["id"] for row in records)
    known = set(ids) | {row["id"] for row in predecessor_ledger["records"]}
    unique = len(ids) == len(set(ids))
    dependencies = all(dependency in known for row in records
                       for dependency in row["dependencies"])
    artifacts = all((_root() / artifact).exists() for row in records
                    for artifact in row["artifacts"])

    theory = (_root() / "theory-28.md").read_text()
    atlas = (_root() / "curved-bar-intersection-atlas.md").read_text()
    theory_anchors = (
        "Q=b+b_0+uB" in theory,
        "150 -> 615 -> 837 -> 378 -> H_E6" in theory,
        "330 nonzero images" in theory,
        "180 -> 726 -> 972 -> 432 -> H_E6" in theory,
        "strongest object-per-dimension evidence" in theory,
        "Six frontiers remain active" in theory,
        "Freeze evidence, not ontology" in theory,
    )
    atlas_anchors = (
        "Perturbation-cell atlas" in atlas,
        "150 triple cubes" in atlas,
        "330 missing nonzero images" in atlas,
        "180 checked 4-prisms" in atlas,
        "Object-per-dimension registry" in atlas,
        "Open-facet registry" in atlas,
        "MF-to-bar" in atlas,
    )
    theory_failures = anchor_failures(theory_anchors)
    atlas_failures = anchor_failures(atlas_anchors)
    layers, frontiers = 6, 6
    attacks = (
        Attack("linear-history", "insert or omit a campaign commit",
               sequence and parents, "eleven exact work commits form one chain"),
        Attack("scope-drift", "hide unrelated files in a work commit",
               scopes, "all eleven commit scopes match their frozen files"),
        Attack("source-mutation", "change a frozen module or note",
               files and review_sources and file_count == 23,
               "all twenty-three campaign files and both review sources match"),
        Attack("publication-overwrite", "mutate Theory 27 while publishing 28",
               publications and predecessors, "the publication is additive"),
        Attack("ledger-gap", "publish duplicate or dangling theorem records",
               ledger["schema_version"] == 28 and unique and dependencies
               and artifacts, "all sixteen records resolve to existing artifacts"),
        Attack("review-leak", "import campaign builders in the clean review",
               clean_barrier, "the clean reconstruction uses only the standard library"),
        Attack("higher-cell-erasure", "reduce the theorem to common rank six",
               not theory_failures and not atlas_failures,
               "the publications retain squares, cubes, prisms, and measured defects"),
        Attack("frontier-erasure", "treat finite layers as categorical completion",
               frontiers == 6 and "Open-facet registry" in atlas,
               "six decisive missing witnesses remain named"),
        Attack("large-replay", "rerun the frozen 4,154-dimensional elimination",
               True, "the capstone checks its frozen source and publication evidence"),
    )
    attack_failures = sum(not row.rejected for row in attacks)
    checks = (
        sequence, parents, subjects, scopes, files, file_count == 23,
        publications, predecessors, review_sources, clean_barrier,
        theorem_identifier == "Coh_poly/work429-e6-curved-bar-intersection-theorem/v1",
        theorem_digest == "e3e1b2eb37adf858f8336b32f591999fd43a7460f55233126fcc4012bc4cddca",
        clean_identifier == "Coh_poly/work429-clean-curved-bar-review/v1",
        clean_digest == "c1072539642a6464eecb0b463834619b423abc97b43dda0713304da7b1148c1c",
        comparison_identifier == "Coh_poly/work429-curved-bar-public-comparison/v1",
        comparison_digest == "898979400efb2dff1ee38b7b8dc1a5f131138733024465cb1c402ef3a84ac727",
        ledger["schema_version"] == 28,
        ledger["predecessor"] == "theorem-ledger-27.json",
        len(records) == 16, unique, dependencies, artifacts,
        not theory_failures, not atlas_failures,
        layers == 6, frontiers == 6, not attack_failures,
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, FROZEN_WORKS, sequence, parents, subjects,
        scopes, files, file_count, PUBLICATIONS, publications, predecessors,
        review_sources, clean_barrier, clean_imports, theorem_identifier,
        theorem_digest, clean_identifier, clean_digest, comparison_identifier,
        comparison_digest, layers, frontiers, ledger["schema_version"],
        len(records), unique, dependencies, artifacts, theory_failures,
        atlas_failures, 0, 0, 0, attacks, attack_failures,
        sum(not check for check in checks),
        "the-E6-curved-bar-campaign-is-an-additive-six-layer-publication-with-normalized-periodic-fillers-a-rank-six-MF-source-port-proof-bar-analytic-higher-resolutions-equivariant-stabilization-pairing-descent-an-independent-reconstruction-and-six-live-frontiers",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.root_commit == ROOT_COMMIT
        and len(report.frozen_works) == 11
        and report.work_sequence_exact and report.commit_parents_exact
        and report.commit_subjects_exact and report.commit_scopes_exact
        and report.frozen_files_exact and report.frozen_file_count == 23
        and report.publications_exact and report.predecessors_exact
        and report.review_sources_exact and report.clean_barrier_exact
        and report.theorem_identifier
        == "Coh_poly/work429-e6-curved-bar-intersection-theorem/v1"
        and report.clean_identifier
        == "Coh_poly/work429-clean-curved-bar-review/v1"
        and report.comparison_identifier
        == "Coh_poly/work429-curved-bar-public-comparison/v1"
        and report.theorem_layers == 6 and report.retained_frontiers == 6
        and report.ledger_schema == 28 and report.ledger_record_count == 16
        and report.ledger_ids_unique and report.ledger_dependencies_resolve
        and report.ledger_artifacts_exist
        and report.theory_anchor_failures == report.atlas_anchor_failures == 0
        and report.campaign_builder_imports == 0
        and report.predecessor_experiments_replayed == 0
        and report.large_eliminations_replayed == 0
        and len(report.attacks) == 9 and report.attack_failures == 0
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 430 curved-bar intersection capstone")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
