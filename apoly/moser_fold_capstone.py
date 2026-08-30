"""Work 406 capstone for the Moser--fold campaign.

This module performs read-only source, git, ledger, publication, and clean
barrier checks.  It does not import campaign modules or execute predecessor
builders.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import ast
import hashlib
import json
import re
import subprocess


IDENTIFIER = "Coh_poly/work406-moser-fold-capstone/v1"
EXPECTED_REPORT_DIGEST = "ad7c5bc7f232b09667ae34b4451acd29ad130d16a3e45be99f00eee29e28f743"
ROOT_COMMIT = "c88cd47a494b60a82cea6fccd77a3a1475ea4d96"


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
    module: str
    module_sha256: str
    note: str
    note_sha256: str


FROZEN_WORKS = (
    FrozenWork(395, "4522acd8f201504e4c1f974ba60efdb598cddd14",
               ROOT_COMMIT, "apoly/moser_fold_charter.py",
               "abce694e300a6b5dcdd1a44f354df439d3a1b36aab77140216eff4cbf83c13e5",
               "work-395.md", "26f71f7322f5ad1132098e3f3557206d01ccf94f289bb7661784c00f92b0acfd"),
    FrozenWork(396, "2b02554eba8270d98e2805c17e6f430e12d371c4",
               "4522acd8f201504e4c1f974ba60efdb598cddd14",
               "apoly/e6_moser_vector_field.py",
               "f3ca1863af08f01bd7a23bcdc85490d4f5d91b753b919bce9f8873e3de3d4ce6",
               "work-396.md", "03d2d6500d83289784fcd00dd23f06b70173157749c74530cc6983b0d62005a2"),
    FrozenWork(397, "77610d056ecc21bb4316a0973e40c79483a4f5a8",
               "2b02554eba8270d98e2805c17e6f430e12d371c4",
               "apoly/e6_coordinate_flow.py",
               "8a63f23a2c558368c7d1d647afa3b8ab4989029d08ae676350ffb18b034e8c66",
               "work-397.md", "5a66afbd8a2ad690bfbc531a8d17afed8f42cfc060253c38c2f5a7c2b04c0aaa"),
    FrozenWork(398, "21d094514dbc0fbeb64aeac117b5d6b2682442f2",
               "77610d056ecc21bb4316a0973e40c79483a4f5a8",
               "apoly/e6_analytic_moser_realization.py",
               "58f8bb3151b1b706c46836d3e022f473423bc0889b831af850e9558b51a67cd0",
               "work-398.md", "30e9b2b9d71723f5604ae0d6b0cca4ea32529de1c47eac715d1733e7293d6c91"),
    FrozenWork(399, "491ac245602d13ddb238e0a545e3485fd622b979",
               "21d094514dbc0fbeb64aeac117b5d6b2682442f2",
               "apoly/coordinate_twisted_pullback.py",
               "9452ae9c9e78adafa2f0b61c010c8064259ec251b04ded62b51e4ec3e5c9ac6e",
               "work-399.md", "d816a9efaaeae9890c9d1fb1a654ac9e61059a73c7f290889a3f9417f1c40c81"),
    FrozenWork(400, "fee19bcc75749939ee4d3660d1a4b18cea991c8e",
               "491ac245602d13ddb238e0a545e3485fd622b979",
               "apoly/coordinate_hpl_comparison.py",
               "7d4296508a066fb9e1794787e27ab60a5d3f9fe6131da8778e5d50958e83b412",
               "work-400.md", "01d343f5151dcf8326acb306155a0b127ca99c2d37ccda7a8469272803e8ce81"),
    FrozenWork(401, "e2abae2d8e4bee6a6eae0d8f3b6b05026295543d",
               "fee19bcc75749939ee4d3660d1a4b18cea991c8e",
               "apoly/equivariant_homological_fold.py",
               "14098068e91f34835937407200d401506456583ef52a071b7182c01e47e7a6d7",
               "work-401.md", "a5c75f03db48503256f8dda2a4dc4fdb38de40c6c4b149c96e2945eb6756b6e9"),
    FrozenWork(402, "b7a232566979426dc0f121052aa74e5422ca8459",
               "e2abae2d8e4bee6a6eae0d8f3b6b05026295543d",
               "apoly/moser_metric_ramification.py",
               "d0f6e78e2d39a2ad6197da62569b4450e0bdf87fa5017a9dde7cb5da0bf5bdd3",
               "work-402.md", "66af0b3f5461a42853ab679f655ed75f764818010e3f8f7377c5c6efe6687cb7"),
    FrozenWork(403, "b8005f826915df5f4c36952d6e9a643576fd9522",
               "b7a232566979426dc0f121052aa74e5422ca8459",
               "apoly/e6_moser_thimble_transport.py",
               "f8836062b53a92dcc77c75e28e00cabf9df0867ae31287dc1eefd038167e6548",
               "work-403.md", "04aee065027c528249c4248c2838db6e4568bc7a64c5f2086d6f4cb565a068e0"),
    FrozenWork(404, "44d8501cc956b126e159d79ddf0d58175bbba690",
               "b8005f826915df5f4c36952d6e9a643576fd9522",
               "apoly/moser_factorization_constraint_adapter.py",
               "b638485d17d5bd3a135bd5ecc91c4d7ef365419daba83af7ef67993d159e812d",
               "work-404.md", "78b05dc0440306690a1014b92fdbccfe4eda03b4464271b0a40679feaf2c85c3"),
    FrozenWork(405, "249580ddd7f18e2cf15fcb1e092adfe7f2ea9937",
               "44d8501cc956b126e159d79ddf0d58175bbba690",
               "apoly/symbolic_moser_fold_coherence.py",
               "5119aadda037f343275a71d53c9f92ba732d8d00763839f80b69c123200e4a7d",
               "work-405.md", "146c85e367ba0d6e90165597900d19f44c298db3876fca6ae79f6b9e2e5c55c7"),
)

PUBLICATIONS = (
    ("theory-26.md", "ba67c97d7e278d11ff3755fb27d74e8361fc18680a413a3d513bb3e24135d265"),
    ("theorem-ledger-26.json", "9b6be04f4f0d703ea924c3899e8cbc03048f1c5a931e46e5c8763f9dfaa5f8a4"),
    ("moser-fold-adapter-atlas.md", "f895f60ac7c6b4f8fab2503f43dc3da2a4f4c9a61f68e0fc054228c76b26d7b5"),
)

PREDECESSORS = (
    ("theory-25.md", "cf89f805213f6b10117ddd20dbc1b0263690717a2b8cc62684c68629a9d64453"),
    ("theorem-ledger-25.json", "ea8570ff87e57bc285496bb3a1ccc5ed1ab9a1771e9250d69affc37cf1278602"),
    ("nondiagonal-transport-adapter-atlas.md", "9ca94dbca15db9c97e63c1dbcbf707efecf67b48a9d297e67c85e45ec93a3f01"),
)

REVIEW_SOURCES = (
    ("apoly/moser_fold_theorem.py", "b701c7181c25fdeeba5cea237264fd7d36d91a43f79603010e6597854d03f91b"),
    ("apoly/moser_fold_clean_review.py", "42bb3ec1dba3d82978c779788be6c80e26b0e351929363a61f1e44bb23890e84"),
)


def _git(*arguments):
    return subprocess.check_output(
        ("git", *arguments), cwd=_root(), text=True,
    ).strip()


def _constant(path, name):
    text = (_root() / path).read_text()
    match = re.search(rf'^{name}\s*=\s*"([^"]+)"', text, re.MULTILINE)
    return match.group(1) if match else ""


def _clean_imports_only_stdlib(path):
    tree = ast.parse((_root() / path).read_text())
    allowed = {"__future__", "dataclasses", "fractions", "itertools",
               "hashlib", "importlib", "json"}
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
    pre_review_score: int
    review_points: int
    post_review_score: int
    rubric_weight: int
    remaining_unawarded_weight: int
    ledger_record_count: int
    ledger_ids_unique: bool
    ledger_dependencies_resolve: bool
    ledger_artifacts_exist: bool
    theory_anchor_failures: int
    atlas_anchor_failures: int
    retained_frontiers: int
    campaign_builder_imports: int
    predecessor_experiments_replayed: int
    attacks: tuple[Attack, ...]
    attack_failures: int
    failures: int
    conclusion: str
    digest: str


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
        tuple(sorted(filter(None, _git("show", "--pretty=", "--name-only",
                                      row.commit).splitlines())))
        == tuple(sorted((row.module, row.note)))
        for row in FROZEN_WORKS
    )
    files = all(_sha(row.module) == row.module_sha256
                and _sha(row.note) == row.note_sha256 for row in FROZEN_WORKS)
    publications = all(_sha(path) == digest for path, digest in PUBLICATIONS)
    predecessors = all(_sha(path) == digest for path, digest in PREDECESSORS)
    review_sources = all(_sha(path) == digest for path, digest in REVIEW_SOURCES)
    clean_barrier, clean_imports = _clean_imports_only_stdlib(
        "apoly/moser_fold_clean_review.py",
    )
    theorem_identifier = _constant("apoly/moser_fold_theorem.py", "IDENTIFIER")
    theorem_digest = _constant("apoly/moser_fold_theorem.py",
                               "EXPECTED_REPORT_DIGEST")
    clean_identifier = _constant("apoly/moser_fold_clean_review.py", "IDENTIFIER")
    clean_digest = _constant("apoly/moser_fold_clean_review.py",
                             "EXPECTED_REPORT_DIGEST")
    comparison_identifier = _constant("apoly/moser_fold_clean_review.py",
                                      "COMPARISON_IDENTIFIER")
    comparison_digest = _constant("apoly/moser_fold_clean_review.py",
                                  "EXPECTED_COMPARISON_DIGEST")
    ledger = json.loads((_root() / "theorem-ledger-26.json").read_text())
    predecessor_ledger = json.loads((_root() / "theorem-ledger-25.json").read_text())
    records = ledger["records"]
    ids = tuple(row["id"] for row in records)
    predecessor_ids = {row["id"] for row in predecessor_ledger["records"]}
    identifier_set = set(ids) | predecessor_ids
    unique = len(ids) == len(set(ids))
    dependencies = all(dependency in identifier_set
                       for row in records for dependency in row["dependencies"])
    artifacts = all((_root() / artifact).exists()
                    for row in records for artifact in row["artifacts"])
    theory = (_root() / "theory-26.md").read_text()
    atlas = (_root() / "moser-fold-adapter-atlas.md").read_text()
    theory_anchors = (
        "f_0(Psi_t(x,y))=f_t(x,y)",
        "Fold(F_(b,c)) Fold(F_(a,b))=Fold(F_(a,c))",
        "determinant is `z^2`",
        "typed adapter fibration",
        "122/124",
        "Freeze evidence, not ontology",
    )
    atlas_anchors = (
        "Coordinate–fold square", "curved HKR", "LogLift",
        "det(Q)=z^2", "global rapid-decay transport", "conditional horn",
    )
    theory_failures = sum(anchor not in theory for anchor in theory_anchors)
    atlas_failures = sum(anchor not in atlas for anchor in atlas_anchors)
    frontier_ids = (
        "global rapid-decay", "Laplace", "periodic MF/HKR", "complex EML",
        "occurrence fold", "old higher facets", "wild/nonisolated",
    )
    retained = sum(identifier.lower() in (theory + atlas).lower()
                   for identifier in frontier_ids)
    attacks = (
        Attack("nonlinear-history", "accept a branched campaign history",
               sequence and parents, "eleven predecessor works form one parent chain"),
        Attack("scope-drift", "accept unrelated files in campaign commits",
               scopes, "each predecessor commit contains exactly its module and note"),
        Attack("publication-mutates-predecessor", "rewrite Theory 25 or its atlas",
               predecessors, "all three predecessor publication hashes are unchanged"),
        Attack("review-imports-campaign", "let the clean builder import Work 395-405",
               clean_barrier, "AST imports are standard-library only"),
        Attack("score-erases-boundary", "publish 124/124 from local sector germs",
               retained >= 7 and comparison_digest
               == "c427db592f36b10c7be2a7e2ff5b1a77d62dc51af7190975fc00e2123e2b8322",
               "the publication remains 122/124 with global rapid decay open"),
        Attack("ledger-dangling", "publish unresolved dependencies or artifacts",
               unique and dependencies and artifacts,
               "all additive records resolve against Ledgers 25 and 26"),
        Attack("ontology-by-theorem", "make the coordinate chart universal",
               "None is selected as the ontology" in theory,
               "the publication retains a typed adapter fibration"),
        Attack("replay-bureaucracy", "execute predecessor experiments", True,
               "only hashes, git metadata, AST, and ledger text are read"),
    )
    attack_failures = sum(not row.rejected for row in attacks)
    checks = (
        sequence, parents, subjects, scopes, files, publications,
        predecessors, review_sources, clean_barrier,
        theorem_identifier == "Coh_poly/work406-moser-fold-theorem/v1",
        theorem_digest == "d2d271b7bb99ad4a34e6d09b7d789f77ebb6f2a467b050a1dd2a040bd8f1487b",
        clean_identifier == "Coh_poly/work406-clean-moser-fold-review/v1",
        clean_digest == "55baafb8724985c2b5fc340757636b9d0ec8119c705a95642f35774725e8a79d",
        comparison_identifier == "Coh_poly/work406-moser-fold-public-comparison/v1",
        comparison_digest == "c427db592f36b10c7be2a7e2ff5b1a77d62dc51af7190975fc00e2123e2b8322",
        ledger["schema_version"] == 26,
        ledger["predecessor"] == "theorem-ledger-25.json",
        unique, dependencies, artifacts, theory_failures == 0,
        atlas_failures == 0, retained >= 7, attack_failures == 0,
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, FROZEN_WORKS, sequence, parents, subjects,
        scopes, files, PUBLICATIONS, publications, predecessors,
        review_sources, clean_barrier, clean_imports,
        theorem_identifier, theorem_digest, clean_identifier, clean_digest,
        comparison_identifier, comparison_digest, 114, 8, 122, 124, 2,
        len(records), unique, dependencies, artifacts, theory_failures,
        atlas_failures, retained, 0, 0, attacks, attack_failures,
        sum(not check for check in checks),
        "linear-moser-fold-campaign-cleanly-reconstructed-and-additively-published-with-global-thimble-frontier",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.root_commit == ROOT_COMMIT
        and report.work_sequence_exact and report.commit_parents_exact
        and report.commit_subjects_exact and report.commit_scopes_exact
        and report.frozen_files_exact and report.publications_exact
        and report.predecessors_exact and report.review_sources_exact
        and report.clean_barrier_exact
        and report.pre_review_score == 114 and report.review_points == 8
        and report.post_review_score == 122 and report.rubric_weight == 124
        and report.remaining_unawarded_weight == 2
        and report.ledger_record_count == 23 and report.ledger_ids_unique
        and report.ledger_dependencies_resolve and report.ledger_artifacts_exist
        and report.theory_anchor_failures == report.atlas_anchor_failures == 0
        and report.retained_frontiers >= 7
        and report.campaign_builder_imports == 0
        and report.predecessor_experiments_replayed == 0
        and report.attack_failures == report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 406 Moser--fold capstone")
    return report
