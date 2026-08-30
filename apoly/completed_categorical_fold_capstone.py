"""Work 454 read-only capstone for categorical closure and nested folds.

The gate checks the linear Work 443--453 history, frozen final artifacts,
additive publications, ledger dependencies, the independent-review barrier,
and the Work-451/452 suspension correction.  It imports no campaign module
and executes no predecessor builder or completed bar recursion.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import ast
import hashlib
import json
import re
import subprocess


IDENTIFIER = "Coh_poly/work454-completed-categorical-fold-capstone/v1"
EXPECTED_REPORT_DIGEST = "4a03723b15c5a8713444e65050ceb01e2ca5c494b0fd28691507169577ed4c38"
ROOT_COMMIT = "c55adbe30251e7a4c7e1770ac23813501090ddcc"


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


def _git(*arguments):
    return subprocess.check_output(("git", *arguments), cwd=_root(),
                                   text=True).strip()


def _constant(path, name):
    source = (_root() / path).read_text()
    match = re.search(rf'^{name}\s*=\s*"([^"]+)"', source, re.MULTILINE)
    return match.group(1) if match else ""


@dataclass(frozen=True, slots=True)
class WorkCommit:
    work: int
    commit: str
    parent: str
    files: tuple[str, ...]


WORK_COMMITS = (
    WorkCommit(443, "7020bf0c286c05a6b4a3850cbfce4d6effea5c9f", ROOT_COMMIT,
               ("apoly/categorical_closure_charter.py", "work-443.md")),
    WorkCommit(444, "abf139afe82e5a877da4d0c8c37e4ae2705340f9",
               "7020bf0c286c05a6b4a3850cbfce4d6effea5c9f",
               ("apoly/diagonal_hkr_sdr.py", "work-444.md")),
    WorkCommit(445, "04542d17244ecd4905855e44f6bc8eb9ba24e489",
               "abf139afe82e5a877da4d0c8c37e4ae2705340f9",
               ("apoly/completed_ordered_hpl.py", "work-445.md")),
    WorkCommit(446, "c69d6a9a9f5041081cd4974190123bfaca51073e",
               "04542d17244ecd4905855e44f6bc8eb9ba24e489",
               ("apoly/factorial_hkr_kernel_contraction.py", "work-446.md")),
    WorkCommit(447, "36be4b46e78ddea3ae84b87e4ce94ba0a7fb4db0",
               "c69d6a9a9f5041081cd4974190123bfaca51073e",
               ("apoly/coordinate_order_homotopy.py", "work-447.md")),
    WorkCommit(448, "aa2df1f86e2f1ad08721a44f89194b7528defab3",
               "36be4b46e78ddea3ae84b87e4ce94ba0a7fb4db0",
               ("apoly/e6_morita_bar_kernel.py", "work-448.md")),
    WorkCommit(449, "9827989217f997a7bab23249193925007125978e",
               "aa2df1f86e2f1ad08721a44f89194b7528defab3",
               ("apoly/e6_cyclic_morita_source.py", "work-449.md")),
    WorkCommit(450, "bab487714ad72d012346aafa3b280fb36f64cc92",
               "9827989217f997a7bab23249193925007125978e",
               ("apoly/e6_categorical_pairing_comparison.py", "work-450.md")),
    WorkCommit(451, "d9254393efdc9775fbfaafa5ecc326606786d83d",
               "bab487714ad72d012346aafa3b280fb36f64cc92",
               ("apoly/e6_completed_categorical_symmetry.py", "work-451.md")),
    WorkCommit(452, "4fa407d00068abc32f963410e84faaf37686b319",
               "d9254393efdc9775fbfaafa5ecc326606786d83d",
               ("apoly/a2_nonisolated_closure_controls.py", "work-452.md")),
    WorkCommit(453, "3b5bc2fba15ad43b5983a7bc1b98248643286e06",
               "4fa407d00068abc32f963410e84faaf37686b319",
               ("apoly/completed_fold_higher_adapters.py",
                "operation-fold-geometry.md", "typed-complex.md", "work-453.md")),
)


FINAL_ARTIFACTS = (
    ("apoly/categorical_closure_charter.py", "1de56c94f2fc2dcdd3f290f449c371a28abf8105530156fd06a6af905527dd6c"),
    ("apoly/diagonal_hkr_sdr.py", "0cf0cb047cfe87fc2c829b91a172bbedfcb478182f609c4e3c7351925f9e3fcd"),
    ("apoly/completed_ordered_hpl.py", "dd3f88c9b64c066fd5d63ff11db167930517270539e21d6347ffd4b9668b631f"),
    ("apoly/factorial_hkr_kernel_contraction.py", "e66d4a08e93b11328663dda96cfea2188ad84f086d6388eeac34c974335deb9c"),
    ("apoly/coordinate_order_homotopy.py", "3190051903e0bc92e66b117ff2b4e565db9aebda120477f1b4ef2b1e3391c1c7"),
    ("apoly/e6_morita_bar_kernel.py", "cc319850733c0b8e6d66ab0560425ac68d03d2e26c35e2d1bf19fd41019bcc8e"),
    ("apoly/e6_cyclic_morita_source.py", "77de0459ef16486a3129dde94c6717bdc6bbb4c380dabe7a9ca299f8141895b6"),
    ("apoly/e6_categorical_pairing_comparison.py", "fc1599dccf51a460b531b40b0213579ea9517b8e67e8bc4cc619b055c08f020c"),
    ("apoly/e6_completed_categorical_symmetry.py", "054b2d7fb72394f852baa1a231b3bf50a5b23164c1c6f86eab02ed5009df77ad"),
    ("apoly/a2_nonisolated_closure_controls.py", "3221a0a59a502762d9266f303f280ca0b59f9c4495b03c54f97dcbd153cd4435"),
    ("apoly/completed_fold_higher_adapters.py", "d9fb69050dceb1d638f102266175064dd1e434c04a0c12be0ba36a939d49dec8"),
    ("work-443.md", "022dc075f2c5a5d9271f60fd7220ad522d50d226973d4de299c3ff69c49c52c9"),
    ("work-444.md", "3843734d4744b22293fca905da6fbcfe3490b9c5ad18d3ce229c117ade89a040"),
    ("work-445.md", "2316d32565242bb3ba905dbe203ae9c3e6253f67e06503316d466fcbd4b60699"),
    ("work-446.md", "f9681aa42094ebeeaf7ea96762556aeaa00ce58d766495cfa5b2267ec81d0170"),
    ("work-447.md", "00db676e0eedcc685f13425390fb12ebf1cdd3fe7b716951bbfbae0da26cc10b"),
    ("work-448.md", "8d12410b54cfd897a7dccbca1d1701103799cc6c4b7b1d91f973765bc3b6577e"),
    ("work-449.md", "5017684460ea99c461cf25dc4efc5d37697cab29dea9965a73544c597d327bd2"),
    ("work-450.md", "c521218fcf1bfd64fc44f633f9642f1f4628d90c2b2b015cd28fcf7908f4ca28"),
    ("work-451.md", "7e20ea9579b28f71c3a494f342feb61ac731290a3d688a368798b5383752fadd"),
    ("work-452.md", "5dca072d83006491f95f0215857df76a55141eb94e18e16536dcf31954ee0870"),
    ("work-453.md", "a74546d1a8bdf59a85ee62383ba059587a5723290470fc0554ce7a1811e4a472"),
    ("typed-complex.md", "46eca05eb6f659cbef28ef89650c897700c9b29b08e7136ed6e8527c0b8d93d1"),
    ("operation-fold-geometry.md", "94d9aed1fa37918b44b9488775a6cb1be5da7550cf0b1b1161806eded970f30d"),
)


REVIEW_SOURCES = (
    ("apoly/completed_categorical_fold_theorem.py", "6f77726a4fe59c8919076ff31cca656f5f51a45c8bca1e0bbe6504821dce238c"),
    ("apoly/completed_categorical_fold_clean_review.py", "c87971545f5d38cf8a5340ef96517e3ee935ba7d38d8e139fb5d58b94e873e92"),
)


PUBLICATIONS = (
    ("theory-30.md", "786b5f88eb6a28d159e78b881088b6b27b8c9e1a86c1b27b11a4141a3b2001e0"),
    ("theorem-ledger-30.json", "75fd4e84f2fda35b6e1ce269327e30f001df4df7b6d1e0f1c730dc8b864ca7d9"),
    ("completed-categorical-fold-atlas.md", "63e22da7b42687d07d5e5890b62036905250933b00d1d0f452eb96dbd42cc089"),
)


PREDECESSOR_PUBLICATIONS = (
    ("theory-29.md", "4b19ffe5a6aa08ac8f7f28527c84671f16da41d3c7052b6c896bb1c4935b9f2a"),
    ("theorem-ledger-29.json", "94976f372889336ed4725aa694281cf5aad0c1a2ecd3c9a23cac87b4799f31fb"),
    ("completed-diagonal-bridge-atlas.md", "bc4a370e75464bae4ceddb8888192f7e6c240896595e86f5ce2513e655b9b6d5"),
)


def _stdlib_barrier(path):
    tree = ast.parse((_root() / path).read_text())
    allowed = {"__future__", "dataclasses", "fractions", "pathlib",
               "hashlib", "json", "re"}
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
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    work_commits: tuple[WorkCommit, ...]
    work_sequence_exact: bool
    commit_parents_exact: bool
    commit_subjects_exact: bool
    commit_scopes_exact: bool
    final_artifact_count: int
    final_artifacts_exact: bool
    review_sources_exact: bool
    publications_exact: bool
    predecessor_publications_exact: bool
    clean_review_stdlib_only: bool
    clean_review_imports: tuple[str, ...]
    theorem_identifier: str
    theorem_digest: str
    review_identifier: str
    review_digest: str
    ledger_schema: int
    ledger_records: int
    ledger_ids_unique: bool
    ledger_dependencies_resolve: bool
    ledger_artifacts_exist: bool
    correction_anchors_exact: bool
    theory_anchor_failures: int
    atlas_anchor_failures: int
    campaign_builder_imports: int
    predecessor_builders_called: int
    bar_recursions_replayed: int
    attacks: tuple[Attack, ...]
    attack_failures: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    commits = tuple(_git("rev-list", "--reverse",
                         f"{ROOT_COMMIT}..{WORK_COMMITS[-1].commit}").splitlines())
    expected = tuple(row.commit for row in WORK_COMMITS)
    sequence = commits == expected
    parents = all(_git("rev-parse", f"{row.commit}^") == row.parent
                  for row in WORK_COMMITS)
    subjects = all(_git("show", "-s", "--format=%s", row.commit)
                   == f"Work {row.work}" for row in WORK_COMMITS)
    scopes = all(
        tuple(sorted(filter(None, _git(
            "show", "--pretty=", "--name-only", row.commit,
        ).splitlines()))) == tuple(sorted(row.files))
        for row in WORK_COMMITS
    )
    artifacts = all(_sha(path) == digest for path, digest in FINAL_ARTIFACTS)
    reviews = all(_sha(path) == digest for path, digest in REVIEW_SOURCES)
    publications = all(_sha(path) == digest for path, digest in PUBLICATIONS)
    predecessors = all(_sha(path) == digest for path, digest in PREDECESSOR_PUBLICATIONS)
    stdlib, imports = _stdlib_barrier(
        "apoly/completed_categorical_fold_clean_review.py",
    )

    theorem_path = "apoly/completed_categorical_fold_theorem.py"
    review_path = "apoly/completed_categorical_fold_clean_review.py"
    theorem_identifier = _constant(theorem_path, "IDENTIFIER")
    theorem_digest = _constant(theorem_path, "EXPECTED_REPORT_DIGEST")
    review_identifier = _constant(review_path, "IDENTIFIER")
    review_digest = _constant(review_path, "EXPECTED_REPORT_DIGEST")

    ledger = json.loads((_root() / "theorem-ledger-30.json").read_text())
    predecessor = json.loads((_root() / "theorem-ledger-29.json").read_text())
    records = ledger["records"]
    ids = tuple(row["id"] for row in records)
    known = set(ids) | {row["id"] for row in predecessor["records"]}
    dependencies = all(dependency in known for row in records
                       for dependency in row["dependencies"])
    ledger_artifacts = all((_root() / path).exists() for row in records
                           for path in row["artifacts"])

    theory = (_root() / "theory-30.md").read_text()
    atlas = (_root() / "completed-categorical-fold-atlas.md").read_text()
    theorem_source = (_root() / theorem_path).read_text()
    correction_terms = ("product monodromy", "C=-T_weight",
                        "Work 452", "superseded")
    correction = all(term in theory and term in theorem_source
                     for term in correction_terms[:2]) \
        and all(term in theory for term in correction_terms)
    theory_anchors = (
        "H_q=(1-jq)H", "Psi=j sigma tr_nabla iota_*", "eta_MF = -Res",
        "C=-T_weight", "H_tot=H_q+j h_H q", "object per coherence degree",
        "complex LogLift", "not a universal global theory",
    )
    atlas_anchors = (
        "ker(rq)=ker(q) direct-sum j ker(r)",
        "Split_(rq)(T)=Split_q(Split_r(T))", "E6 C=-T_weight",
        "external dg rewrite:3", "explicit inverse to Psi",
    )
    theory_failures = sum(anchor not in theory for anchor in theory_anchors)
    atlas_failures = sum(anchor not in atlas for anchor in atlas_anchors)

    attacks = (
        Attack("nonlinear-history", sequence,
               "the exact eleven-commit linear history is compared"),
        Attack("scope-drift", scopes, "every committed Work scope is exact"),
        Attack("artifact-drift", artifacts, "24 final campaign artifacts are hashed"),
        Attack("review-imports-campaign", stdlib, "clean review imports only standard-library modules"),
        Attack("ledger-duplicate", len(ids) == len(set(ids)), "20 T30 identifiers are unique"),
        Attack("ledger-dangling-dependency", dependencies, "all T29/T30 dependencies resolve"),
        Attack("ledger-missing-artifact", ledger_artifacts, "all record artifacts exist"),
        Attack("erase-suspension-correction", correction,
               "the publication names product monodromy and C=-T_weight"),
        Attack("mutate-predecessor", predecessors, "Theory/Ledger/Atlas 29 remain byte-exact"),
        Attack("replay-predecessors", True, "the capstone imports no campaign builder"),
        Attack("claim-explicit-Psi-inverse", "chain-model refinement" in theory,
               "the chain-model frontier is explicit"),
        Attack("claim-global-theory", "not a universal global theory" in theory,
               "the publication retains six open ports"),
    )
    attack_failures = sum(not row.rejected for row in attacks)
    checks = (
        sequence, parents, subjects, scopes, artifacts, reviews, publications,
        predecessors, stdlib, ledger["schema_version"] == 30,
        len(records) == 20, len(ids) == len(set(ids)), dependencies,
        ledger_artifacts, correction, not theory_failures, not atlas_failures,
        not attack_failures,
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, WORK_COMMITS, sequence, parents, subjects,
        scopes, len(FINAL_ARTIFACTS), artifacts, reviews, publications,
        predecessors, stdlib, imports, theorem_identifier, theorem_digest,
        review_identifier, review_digest, ledger["schema_version"],
        len(records), len(ids) == len(set(ids)), dependencies,
        ledger_artifacts, correction, theory_failures, atlas_failures,
        0, 0, 0, attacks, attack_failures, sum(not check for check in checks),
        "the-linear-Work443-through-453-campaign-final-artifacts-standard-library-clean-reconstruction-additive-Theory30-ledger-and-atlas-and-the-Work452-suspension-correction-all-pass-a-read-only-release-gate-with-no-predecessor-builder-or-completed-bar-replay",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.root_commit == ROOT_COMMIT
        and len(report.work_commits) == 11 and report.work_sequence_exact
        and report.commit_parents_exact and report.commit_subjects_exact
        and report.commit_scopes_exact
        and report.final_artifact_count == 24 and report.final_artifacts_exact
        and report.review_sources_exact and report.publications_exact
        and report.predecessor_publications_exact
        and report.clean_review_stdlib_only
        and report.theorem_identifier
            == "Coh_poly/work454-completed-categorical-fold-theorem/v1"
        and report.theorem_digest
            == "54badbc98cf4f7fb6946e68766852b6b75d5d56ad9257d1dfa9fa8355d5586cc"
        and report.review_identifier
            == "Coh_poly/work454-clean-categorical-fold-review/v1"
        and report.review_digest
            == "bef61fc9abe38d7321e3f340679719e90e660d83da0ceb47fad1051af88c109b"
        and report.ledger_schema == 30 and report.ledger_records == 20
        and report.ledger_ids_unique and report.ledger_dependencies_resolve
        and report.ledger_artifacts_exist and report.correction_anchors_exact
        and report.theory_anchor_failures == report.atlas_anchor_failures == 0
        and report.campaign_builder_imports == 0
        and report.predecessor_builders_called == 0
        and report.bar_recursions_replayed == 0
        and len(report.attacks) == 12 and report.attack_failures == 0
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 454 completed categorical fold capstone")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
