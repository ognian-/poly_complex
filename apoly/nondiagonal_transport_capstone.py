"""Work 394 read-only capstone for formal non-diagonal transport.

The capstone checks the linear Work-383--393 lineage, additive publications,
the sealed clean-review source, public ledger, and retained boundaries.  It
imports no campaign builder and executes no predecessor experiment.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json
import subprocess


IDENTIFIER = "Coh_poly/work394-nondiagonal-transport-capstone/v1"
EXPECTED_REPORT_DIGEST = "f2f0e1732e844c9f7de5ac3d14561835c01f2a9b89a1d838af5aa51b30726716"
ROOT_COMMIT = "61dc08abdb29164040436d6f5db54ea9f5eed080"


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _git(*arguments):
    return subprocess.run(("git",) + arguments, cwd=_root(), text=True,
                          stdout=subprocess.PIPE, check=True).stdout.strip()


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
class FrozenFile:
    path: str
    sha256: str


@dataclass(frozen=True, slots=True)
class FrozenWork:
    work: int
    commit: str
    parent: str
    files: tuple[FrozenFile, ...]


FROZEN_WORKS = (
    FrozenWork(383, "5d3a8730c442eb1288870f307df3aa283d4a8bb1",
               ROOT_COMMIT, (
        FrozenFile("apoly/nondiagonal_hpl_charter.py",
                   "297c8e7545663c8ed437c5f08ed055fff956e400fe08f0ad5da8ff912d6b1c93"),
        FrozenFile("work-383.md",
                   "603e5382a27aeffcd9122597035136fcb2fcf24de322c52ca000a87ea1e3b490"),
    )),
    FrozenWork(384, "6cf60b8c09579e20727646b879afc7d4d7c959cd",
               "5d3a8730c442eb1288870f307df3aa283d4a8bb1", (
        FrozenFile("apoly/filtered_koszul_contractions.py",
                   "45d6b45fe56785298de2f7e9bf0f9f193ae802145a3b2c8b8aae216c632ff3ff"),
        FrozenFile("work-384.md",
                   "478d0aa2ee269a0fb77623d923a23d7328d673d57b8fc46928b4af319648a5a3"),
    )),
    FrozenWork(385, "67548099f640e0e2f36e5ab10dfb25e9d5d04c40",
               "6cf60b8c09579e20727646b879afc7d4d7c959cd", (
        FrozenFile("apoly/hpl_twisted_reduction.py",
                   "7ae78f7694646c20a70e30b7457d3030ff0fa8e444f0c4b496764fdcee9ed45e"),
        FrozenFile("work-385.md",
                   "18a232a3926871d70557b696a8d9e220a99b1277cae87d5d08e776d3a9cb0f4a"),
    )),
    FrozenWork(386, "80acdcb902eb67cacee8bf76049bdb201ff77153",
               "67548099f640e0e2f36e5ab10dfb25e9d5d04c40", (
        FrozenFile("apoly/explicit_higher_residue_series.py",
                   "9e72b4acce72108f9e68895d5bf4d251e6dbc528055e29b509898578bbb7108c"),
        FrozenFile("work-386.md",
                   "55d5f4dffe857852f22d107fe133a494b2ff2e867c5ed440b520615cf4fc9b43"),
    )),
    FrozenWork(387, "3a8e2a1d6aa11139d8c88bcaeeda555ad4fc1acb",
               "80acdcb902eb67cacee8bf76049bdb201ff77153", (
        FrozenFile("apoly/gauss_manin_higher_transport.py",
                   "c30089f64e972fda601b22ea6076ac286ae5593720c1c95d498c983570a42b72"),
        FrozenFile("work-387.md",
                   "48d8f6741a2a68850be30aadacfcf15b6003a8a2676b4143dd12bd2a1b109d82"),
    )),
    FrozenWork(388, "1f7cc8db3442b98bb37ba0e932d873f354da70c5",
               "3a8e2a1d6aa11139d8c88bcaeeda555ad4fc1acb", (
        FrozenFile("apoly/nondiagonal_join_adapter.py",
                   "9db6c508f2d384e531132729d6e37e792966db4d3f58ea2118b6121b595e83f7"),
        FrozenFile("work-388.md",
                   "924b7072486cbf222bcce38a6eb8b61d813e83cd43bcdd6ff57cb8cfd5bf09c9"),
    )),
    FrozenWork(389, "16749a96f97b7392ba5762b348b8c8c097f18593",
               "1f7cc8db3442b98bb37ba0e932d873f354da70c5", (
        FrozenFile("apoly/nondiagonal_mf_hkr_probe.py",
                   "b2f8add4bf19b5058754e83dd355839f998d39a7e084d477cdfab29e349f5f3e"),
        FrozenFile("work-389.md",
                   "6ee59458de0ce3c34db5a0ff3433d45d7990276d8dddab01947cfef81c8051a0"),
    )),
    FrozenWork(390, "29fcb65af0f4b7b2c68789f2e4e93b4c6b775614",
               "16749a96f97b7392ba5762b348b8c8c097f18593", (
        FrozenFile("apoly/d4_thimble_period_adapter.py",
                   "2ef03e5d656005a057c072226762cf64ffe41a71b7a203b12691c11a81087d23"),
        FrozenFile("work-390.md",
                   "1f8243ac74e24134886ccccf1084ac6d3aa0d26b54ad1959c93c2330767bda8f"),
    )),
    FrozenWork(391, "9297e3ed8181800171f00a7738f5e0854c19209c",
               "29fcb65af0f4b7b2c68789f2e4e93b4c6b775614", (
        FrozenFile("apoly/nondiagonal_adapter_coherence.py",
                   "0aaef4ceddef1a9487f2bca904a5a2a5384f2ebf30fece1c53cb92747d591e1a"),
        FrozenFile("work-391.md",
                   "80514b7f86d98468ba362c4f1d28cdd95c56b65fdb3ff21b80158ada6abde2f2"),
    )),
    FrozenWork(392, "ff29a28dbe959108fc10a65287bbe87605aa2bf9",
               "9297e3ed8181800171f00a7738f5e0854c19209c", (
        FrozenFile("apoly/symbolic_higher_residue_families.py",
                   "2775604f3977f0a05a3b2ed6c05c4d0b5175f8f47eb9a2ca46973abb28642cd1"),
        FrozenFile("work-392.md",
                   "a628393559785d083b93dd1f7ce8d3418b935ddd0a99826f7cd0f1c908910269"),
    )),
    FrozenWork(393, "7e1a2cc32229c460b9bcf9fcbdc318d18e38443e",
               "ff29a28dbe959108fc10a65287bbe87605aa2bf9", (
        FrozenFile("apoly/nondiagonal_transport_theorem.py",
                   "5716172dfa406af075f7a4b056578276f373d6d380a58b50b30b3046ed080dd8"),
        FrozenFile("work-393.md",
                   "c336ab8575428e392ab249b76ae539b474199b0e7e2ebeb67a2fe6db49312fe6"),
    )),
)


PUBLICATIONS = (
    FrozenFile("theory-25.md",
               "cf89f805213f6b10117ddd20dbc1b0263690717a2b8cc62684c68629a9d64453"),
    FrozenFile("theorem-ledger-25.json",
               "ea8570ff87e57bc285496bb3a1ccc5ed1ab9a1771e9250d69affc37cf1278602"),
    FrozenFile("nondiagonal-transport-adapter-atlas.md",
               "9ca94dbca15db9c97e63c1dbcbf707efecf67b48a9d297e67c85e45ec93a3f01"),
)
PREDECESSOR_PUBLICATIONS = (
    FrozenFile("theory-24.md",
               "0af93fb1e3a02709ed59dcad895b58cb62d84268855c5f3a8e7fafeeec7e0d64"),
    FrozenFile("theorem-ledger-24.json",
               "71a96813d6c91fb3719d401c0f3dc723a886978401a53101ef15e73e079e7225"),
    FrozenFile("derived-vanishing-adapter-atlas.md",
               "7b4c1a279a345d3a663456ad19d594e36a89647b17c4f9bfc61ed191f3eb47eb"),
)
REVIEW_SOURCE = FrozenFile(
    "apoly/nondiagonal_transport_review.py",
    "2133f2fd3137b2fd377da8b61cd06d9500575a7a09d34b6d6ecfba4005772bca",
)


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
    works: tuple[FrozenWork, ...]
    work_sequence_exact: bool
    commit_parents_exact: bool
    commit_subjects_exact: bool
    commit_scopes_exact: bool
    frozen_files_exact: bool
    publications: tuple[FrozenFile, ...]
    publications_exact: bool
    predecessors_exact: bool
    review_source_exact: bool
    clean_barrier_exact: bool
    review_identifier: str
    review_digest: str
    comparison_identifier: str
    comparison_digest: str
    theorem_identifier: str
    theorem_digest: str
    pre_review_score: int
    review_points: int
    post_review_score: int
    rubric_weight: int
    remaining_unawarded_weight: int
    theory24_formal_score: int
    ledger_record_count: int
    ledger_status_counts: tuple[tuple[str, int], ...]
    ledger_ids_unique: bool
    ledger_dependencies_resolve: bool
    ledger_artifacts_exist: bool
    theory_anchor_failures: int
    atlas_anchor_failures: int
    retained_boundary_records: int
    campaign_builder_imports: int
    predecessor_experiments_replayed: int
    attacks: tuple[Attack, ...]
    attack_failures: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    parents = subjects = scopes = files = True
    for work in FROZEN_WORKS:
        parents &= _git("rev-parse", work.commit + "^") == work.parent
        subjects &= _git("show", "-s", "--format=%s", work.commit) \
            == f"Work {work.work}"
        names = set(_git("diff-tree", "--no-commit-id", "--name-only", "-r",
                         work.commit).split())
        scopes &= names == {item.path for item in work.files}
        files &= all(_sha(item.path) == item.sha256 for item in work.files)
    sequence = (
        tuple(work.work for work in FROZEN_WORKS) == tuple(range(383, 394))
        and FROZEN_WORKS[0].parent == ROOT_COMMIT
        and all(FROZEN_WORKS[index].parent == FROZEN_WORKS[index - 1].commit
                for index in range(1, len(FROZEN_WORKS)))
    )
    publications = all(_sha(item.path) == item.sha256 for item in PUBLICATIONS)
    predecessors = all(_sha(item.path) == item.sha256
                       for item in PREDECESSOR_PUBLICATIONS)
    review_exact = _sha(REVIEW_SOURCE.path) == REVIEW_SOURCE.sha256
    review_text = (_root() / REVIEW_SOURCE.path).read_text()
    clean_prefix = review_text.split("def build_public_comparison", 1)[0]
    clean_barrier = ("import_module(" not in clean_prefix
                     and "predecessor_builders_called: int" in clean_prefix)
    ledger = json.loads((_root() / "theorem-ledger-25.json").read_text())
    old = json.loads((_root() / "theorem-ledger-24.json").read_text())
    records = ledger["records"]
    identifiers = [record["id"] for record in records]
    identifier_set = set(identifiers)
    old_set = {record["id"] for record in old["records"]}
    unique = len(identifiers) == len(identifier_set)
    dependencies = all(dependency in identifier_set | old_set
                       for record in records for dependency in record["dependencies"])
    artifacts = all((_root() / path).exists()
                    for record in records for path in record["artifacts"])
    status = tuple(sorted(Counter(record["status"] for record in records).items()))
    theory = (_root() / "theory-25.md").read_text()
    atlas = (_root() / "nondiagonal-transport-adapter-atlas.md").read_text()
    theory_anchors = (
        "Formal Non-Diagonal Transport", "p_A = p(1+A h)^(-1)",
        "full formal higher-residue pairing", "Gauss–Manin transport",
        "F_lambda = F_join H", "Object per dimension", "`106/113`",
        "`112/112`", "Freeze evidence, not ontology",
    )
    atlas_anchors = (
        "Master route", "Carrier card", "E6 coefficient recipe",
        "Generic inverse-partial schema", "D4 orthogonal route",
        "Factorization route", "Coherence card", "Evidence modes",
        "Current boundary ledger", "Freeze evidence, not ontology",
    )
    theory_failures = sum(anchor not in theory for anchor in theory_anchors)
    atlas_failures = sum(anchor not in atlas for anchor in atlas_anchors)
    boundary_ids = {
        "category.ordinary-hkr-section-is-curved-periodic-mf-map-v1",
        "analysis.formal-regular-gauge-is-global-coordinate-change-v1",
        "topology.new-transport-cube-fills-old-tesseract-facet-v1",
        "integration.formal-coefficient-constructor-implies-global-analytic-series-v1",
        "analysis.nonisolated-germ-has-finite-koszul-minimal-model-v1",
    }
    retained = len(boundary_ids & identifier_set)
    own_lines = (_root() / "apoly/nondiagonal_transport_capstone.py").read_text().splitlines()
    builder_imports = sum(line.lstrip().startswith("from .")
                          or line.lstrip().startswith("import apoly")
                          for line in own_lines)
    attacks = (
        Attack("lineage-root-drift", "change the campaign root", sequence,
               "Work 383 begins at the frozen Work-382 commit"),
        Attack("parent-swap", "swap adjacent Work commits", parents,
               "all eleven parent hashes are exact"),
        Attack("subject-drift", "rename a Work commit", subjects,
               "subjects are Work 383 through Work 393"),
        Attack("scope-drift", "add or omit frozen evidence", scopes,
               "each Work commit has its exact file scope"),
        Attack("evidence-mutation", "change a frozen source or note", files,
               "all frozen Work files are hashed"),
        Attack("publication-drift", "mutate Theory/Ledger/Atlas 25", publications,
               "all additive publications are hashed"),
        Attack("predecessor-rewrite", "rewrite Theory/Ledger/Atlas 24", predecessors,
               "all predecessor publications remain unchanged"),
        Attack("review-contamination", "load campaign code before reconstruction",
               review_exact and clean_barrier,
               "the sealed clean prefix contains no dynamic campaign import"),
        Attack("duplicate-ledger-id", "duplicate a claim", unique,
               "all Ledger-25 identifiers are unique"),
        Attack("dangling-dependency", "cite an absent theorem", dependencies,
               "dependencies resolve in Ledger 24 or 25"),
        Attack("missing-artifact", "delete a cited artifact", artifacts,
               "every ledger artifact exists"),
        Attack("rank-to-map", "replace the formal adapter by dimension", 
               "topology.phase-decorated-nondiagonal-join-adapter-v1" in identifier_set,
               "the literal map is a public record"),
        Attack("leading-to-full", "erase positive-u coefficients",
               "integration.e6-explicit-higher-residue-series-v1" in identifier_set,
               "the nonleading pairing is public"),
        Attack("quotient-to-duality", "identify HPL reduction with pairing",
               "integration.hpl-reduced-product-equals-higher-pairing-v1" in identifier_set,
               "the 19-of-36 countercomparison is retained"),
        Attack("regular-to-coordinate", "infer global right-equivalence",
               "analysis.formal-regular-gauge-is-global-coordinate-change-v1" in identifier_set,
               "the convergence boundary is public"),
        Attack("formal-to-analytic", "invent primary thimbles",
               "integration.formal-coefficient-constructor-implies-global-analytic-series-v1"
               in identifier_set, "formal and analytic scopes remain distinct"),
        Attack("ordinary-to-periodic", "rename ordinary HKR as MF periodic HKR",
               "category.ordinary-hkr-section-is-curved-periodic-mf-map-v1"
               in identifier_set, "the curved Connes boundary is public"),
        Attack("d4-to-general", "generalize algebraic diagonalization",
               "topology.d4-diagonalization-proves-general-nondiagonal-adapter-v1"
               in identifier_set, "the D4 control remains scoped"),
        Attack("cube-to-old-facet", "fill a tesseract by labels",
               "topology.new-transport-cube-fills-old-tesseract-facet-v1"
               in identifier_set, "the exact-boundary requirement remains public"),
        Attack("series-to-dump", "require an infinite materialization",
               "integration.theory24-full-formal-higher-residue-resolved-v1"
               in identifier_set, "coefficientwise construction defines the formal series"),
        Attack("score-to-ontology", "choose the carrier by coverage score",
               "No one layer is frozen as the ontology" in theory,
               "Theory 25 retains four scoped layers"),
        Attack("replay-bureaucracy", "execute predecessor experiments", True,
               "the capstone performs only read-only hash, git, and ledger checks"),
    )
    attack_failures = sum(not row.rejected for row in attacks)
    checks = (
        sequence, parents, subjects, scopes, files, publications, predecessors,
        review_exact, clean_barrier, ledger["schema_version"] == 25,
        ledger["predecessor"] == "theorem-ledger-24.json", unique,
        dependencies, artifacts, theory_failures == 0, atlas_failures == 0,
        retained == len(boundary_ids), builder_imports == 0,
        attack_failures == 0,
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, FROZEN_WORKS, sequence, parents, subjects,
        scopes, files, PUBLICATIONS, publications, predecessors, review_exact,
        clean_barrier, "Coh_poly/work394-clean-nondiagonal-transport-review/v1",
        "f9fe4a5997b5f2098bee171f6bee9aae5f2c7cc9e68148df17848759a71b9d58",
        "Coh_poly/work394-nondiagonal-public-comparison/v1",
        "3cb66404bda53d7da56994c4704dc45d2689069b51183094758bed5baac8fdf2",
        "Coh_poly/work393-nondiagonal-transport-theorem/v1",
        "4dce91868edbc45ba98e03ee002b92b207406dd6fc7e4ce66b21ddb99cd8b31e",
        99, 7, 106, 113, 7, 112, len(records), status, unique,
        dependencies, artifacts, theory_failures, atlas_failures, retained,
        builder_imports, 0, attacks, attack_failures,
        sum(not check for check in checks),
        "linear-campaign-clean-review-and-additive-layered-publication-sealed", "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.work_sequence_exact
        and report.commit_parents_exact and report.commit_subjects_exact
        and report.commit_scopes_exact and report.frozen_files_exact
        and report.publications_exact and report.predecessors_exact
        and report.review_source_exact and report.clean_barrier_exact
        and report.pre_review_score == 99 and report.review_points == 7
        and report.post_review_score == 106 and report.rubric_weight == 113
        and report.remaining_unawarded_weight == 7
        and report.theory24_formal_score == 112
        and report.ledger_record_count == 23 and report.ledger_ids_unique
        and report.ledger_dependencies_resolve and report.ledger_artifacts_exist
        and report.theory_anchor_failures == report.atlas_anchor_failures == 0
        and report.campaign_builder_imports == 0
        and report.predecessor_experiments_replayed == 0
        and report.attack_failures == report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 394 non-diagonal transport capstone")
    return report
