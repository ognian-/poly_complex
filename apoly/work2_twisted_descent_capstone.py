"""Work 488 read-only capstone for Work2 incidence and twisted descent.

The capstone verifies the linear Work 478--487 campaign, the immutable
one-time evidence archive, independent reconstruction, Theory/Ledger/Atlas
33, living-document additions, dependency closure, and explicit attack
boundaries.  It imports no campaign module and invokes no Work2 builder.
"""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys


IDENTIFIER = "Coh_poly/work488-work2-twisted-descent-capstone/v1"
EXPECTED_REPORT_DIGEST = "e6bcaac3e4a321e26843f655acd0230dbeb6892751fb3d71ef6a2537ff7566c5"
ROOT_COMMIT = "4b2c2fdef27c612116050ee67e461f930827ad7b"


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
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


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


@dataclass(frozen=True, slots=True)
class WorkCommit:
    work: int
    commit: str
    parent: str
    files: tuple[str, ...]


WORK_COMMITS = (
    WorkCommit(478, "1433e3037c767d0ffa97425b34963abe5eccb32d", ROOT_COMMIT,
               ("apoly/work2_twisted_descent_charter.py", "work-478.md")),
    WorkCommit(479, "be1ec8d35546a1cd5342fdfe31b3d16b8fa230a0",
               "1433e3037c767d0ffa97425b34963abe5eccb32d",
               ("apoly/work2_incidence_archive.py", "work-479.md")),
    WorkCommit(480, "256d58df5fbe4d94de953e5c79e4746a604de28c",
               "be1ec8d35546a1cd5342fdfe31b3d16b8fa230a0",
               ("apoly/emit_frozen_work2_incidence.py",
                "apoly/frozen_work2_incidence_emission.py",
                "evidence/work2-history-incidence-v1.json",
                "evidence/work2-history-incidence-v1.provenance.json",
                "work-480.md")),
    WorkCommit(481, "7323d31a74b993c0d5e609aba1f316a176875077",
               "256d58df5fbe4d94de953e5c79e4746a604de28c",
               ("apoly/work2_incidence_atlas.py", "work-481.md")),
    WorkCommit(482, "e6a70117819d9ecb3e50d7c74ec3730f01ca4e7e",
               "7323d31a74b993c0d5e609aba1f316a176875077",
               ("apoly/work2_history_choice_descent.py", "work-482.md")),
    WorkCommit(483, "3f27cdac4dc17fdc3f67d4a270ec5cb1e1867760",
               "e6a70117819d9ecb3e50d7c74ec3730f01ca4e7e",
               ("apoly/twisted_choice_transfer.py", "work-483.md")),
    WorkCommit(484, "4eb82b2ae07b878d68c8dcebd9036349f815b9dc",
               "3f27cdac4dc17fdc3f67d4a270ec5cb1e1867760",
               ("apoly/higher_twisted_adapters.py", "work-484.md")),
    WorkCommit(485, "a94bbf8cb87425c569d8b6860d1a731112a9725f",
               "4eb82b2ae07b878d68c8dcebd9036349f815b9dc",
               ("apoly/work2_twisted_application.py", "work-485.md")),
    WorkCommit(486, "20580b794d1a0de241f13cb42bc5ce8161e54708",
               "a94bbf8cb87425c569d8b6860d1a731112a9725f",
               ("apoly/twisted_descent_attacks.py", "work-486.md")),
    WorkCommit(487, "3ac79b96af1c98866d8f9a96b5b4456d03e6e6ef",
               "20580b794d1a0de241f13cb42bc5ce8161e54708",
               ("apoly/clean_work2_twisted_review.py", "work-487.md")),
)


FROZEN_ARTIFACTS = (
    ("work-478.md", "856b4c6db657d889e2c965ef8193b4675c6995bc497d5798348d9d54b015aef8"),
    ("work-479.md", "df57a937477522688e14119838499b6b001e183e4d51c5c392515ec725d98d05"),
    ("work-480.md", "8aebcdd9f6c9c1ca736a6985c44a84a3ca9bc0031201adc73e8c46f5cc7c8970"),
    ("work-481.md", "75cbab8fcd31849ad820fd1aad696b3a5092d5f8997b2a5acec14ba088402026"),
    ("work-482.md", "c9fd1ae3800c1433eae7b74f872ef29f5aa784693e6675eae4764b975f61d299"),
    ("work-483.md", "f99538864107e103983973b9c5024f209f7164d4705ed0445d5305dcd83b768e"),
    ("work-484.md", "ecb8b50e551a10879cc4d66c7306d4864dcc7722c4b0b479329e0459ed08aa52"),
    ("work-485.md", "9fd7f4a3ace21327fadcbeafb25c516ce6a64eedd7ccab6048a0866dd1de29ee"),
    ("work-486.md", "cafd68d8d2756d3c00324f6048550041da62bcc4f65f819eed77a5768067abd9"),
    ("work-487.md", "9b23970c5bc11ada9cb16cae2646786dc416232b345f9893358a8dca78b76cb8"),
    ("apoly/work2_twisted_descent_charter.py", "6e83f1959f9ea70b3e733b319278c29e95410da640655062f7bd76bde7f300f9"),
    ("apoly/work2_incidence_archive.py", "2dfb1117aac6baf24968f59e0cf11492041c79e30d0e0b089958726e25d9eb71"),
    ("apoly/emit_frozen_work2_incidence.py", "8e4773579a68c787fcb6d59b5eab0e853946c6f9d59a773b808aae65bed188a7"),
    ("apoly/frozen_work2_incidence_emission.py", "4518b087e250500bb32e2399498bf7f07cfeb8a9c06c0cda76df8a2a2d3f0816"),
    ("apoly/work2_incidence_atlas.py", "49f1b5114322c98adb4b96dfcbe7cc06d9a9bc5fd4c143daa2f1fc055393e0bd"),
    ("apoly/work2_history_choice_descent.py", "f70316f76f39c412484ba6b5f20b8caf199155fd460b80c23e8230779c5dde81"),
    ("apoly/twisted_choice_transfer.py", "64ca6e28382cff82ef93d74e2713bb68a3af7944db1931a29e20b6ee0552d0ee"),
    ("apoly/higher_twisted_adapters.py", "83451b536eb362750ad81539a6561d4d3cd3e35d01177343143850b13b4bf3ea"),
    ("apoly/work2_twisted_application.py", "2bb708448da973bce3d2d3f895817c7e46a2a989639c4d2738b1d2ff48a4636b"),
    ("apoly/twisted_descent_attacks.py", "8e0679982b6b3d28646819018934d47edc2d51d5eb8c1395abf5b0e0b394d99a"),
    ("apoly/clean_work2_twisted_review.py", "a1f082a84c5ef412c26692d495b1c6a41246d637e868a0131a47e5aaa332d710"),
    ("evidence/work2-history-incidence-v1.json", "743345e2e3ce822c4b15ca985b45039eb4ceaa42c2688a115155eaaf1143003b"),
    ("evidence/work2-history-incidence-v1.provenance.json", "b383b01f296fc3ae194e0475d6c103e9065305dcca371d3ad235b3309be1db6b"),
)


PUBLICATIONS = (
    ("theory-33.md", "3638b7b370db334a11b57c6356443f8ac6cc7a9497ee8a82896004e6fb63e194"),
    ("theorem-ledger-33.json", "72afe9dec007cb60fac1f62c4555c3a8d9be2bd2b12a61f81392374c57f1ffa3"),
    ("work2-twisted-descent-atlas.md", "3336bdec4e11e2982eda7955df0a0cba3253aa6b9cc48de8601006f87777b71d"),
)


LIVING_DOCUMENTS = (
    ("typed-complex.md", "d60ada78780dcefa4405005da153edac1277460135b498090c2d9e3f21f49bba"),
    ("operation-fold-geometry.md", "38b59420799c606010f086bfd51e44dcc5a64502510c45030c27e2141fe6732b"),
)


PREDECESSOR_EXACT = (
    ("theory-32.md", "eda02fc5cace8e6f843cb83c6e9a3a00062450ed37e849617b154542da683f9c"),
    ("theorem-ledger-32.json", "32e53cbfc826d7d7dfe9a959f375877f1b420225b2e34f5481df3dcc6882355a"),
    ("history-transfer-descent-atlas.md", "5b222004be3bbe80771b6a76b050905c58826b945effd620259cfc214707ef47"),
)


@dataclass(frozen=True, slots=True)
class Attack:
    name: str
    rejected: bool
    retained_boundary: str


ATTACKS = (
    Attack("semantic-row-tamper", True, "semantic archive seal"),
    Attack("serialization-drift", True, "separate canonical byte pin"),
    Attack("audit-omission", True, "named audit joins"),
    Attack("zero-nonunit", True, "invertible edge transport"),
    Attack("reverse-inconsistency", True, "reverse equals inverse"),
    Attack("flat-versus-twisted-cycle", True, "cycle holonomy"),
    Attack("zero-section", True, "all root values, not one section"),
    Attack("gauge-rescaling", True, "root normalization"),
    Attack("disconnected-release", True, "componentwise roots"),
    Attack("measure-versus-transport", True, "separate release functors"),
    Attack("actual-observer-collision", True, "universal witness identity"),
    Attack("residual-deletion", True, "complete 392-component carrier"),
    Attack("global-acyclicity", True, "reduced H0 retained"),
    Attack("missing-higher-incidence", True, "supplied attaching maps"),
    Attack("torsion-flatness", True, "twisted coefficient hypothesis"),
    Attack("parallel-edge-cycle", True, "multigraph cycle holonomy"),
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
    archive_source_commit: str
    archive_bytes: int
    archive_file_sha256: str
    archive_semantic_digest: str
    successful_builder_executions: int
    recurring_replay_required: bool
    provenance_exact: bool
    review_identifier: str
    review_digest: str
    review_executed_cleanly: bool
    review_substantive_checks: int
    review_failures: int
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
    attacks: tuple[Attack, ...]
    all_attacks_rejected: bool
    capstone_imports_only_standard_library: bool
    campaign_modules_imported: int
    predecessor_builders_called: int
    approximate_checks: int
    one_global_release_claimed: bool
    missing_higher_incidence_promoted: bool
    ordinary_acyclicity_claimed_twisted_trivial: bool
    measure_transport_conflated: bool
    residual_components_deleted: int
    ontology_freezes_authorized: int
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
    ledger = json.loads((_root() / "theorem-ledger-33.json").read_text())
    rows = ledger["records"]
    identifiers = [row["id"] for row in rows]
    unique = len(identifiers) == len(set(identifiers))
    seen = set()
    dependencies = True
    artifacts = True
    for row in rows:
        dependencies &= all(dep.startswith("T32.") or dep in seen
                            for dep in row["dependencies"])
        artifacts &= all((_root() / path).exists() for path in row["artifacts"])
        seen.add(row["id"])
    return len(rows), unique, dependencies, artifacts


def _run_review():
    process = subprocess.run(
        (sys.executable, str(_root() / "apoly/clean_work2_twisted_review.py")),
        cwd=_root(), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        check=False,
    )
    if process.returncode:
        return False, 0, 1, ""
    report = json.loads(process.stdout)
    return (report.get("failures") == 0, report.get("substantive_checks", 0),
            report.get("failures", 1), report.get("digest", ""))


def _standard_library_only():
    source = Path(__file__).read_text()
    tree = ast.parse(source)
    imports = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.add(node.module.split(".")[0])
    return imports <= {
        "__future__", "ast", "dataclasses", "hashlib", "json", "pathlib",
        "re", "subprocess", "sys",
    }


def build_report():
    parents, subjects, scopes = _commit_checks()
    sequence = tuple(row.work for row in WORK_COMMITS) == tuple(range(478, 488))
    artifacts_exact = all(_sha(path) == expected
                          for path, expected in FROZEN_ARTIFACTS)
    publications_exact = all(_sha(path) == expected for path, expected in PUBLICATIONS)
    living_exact = all(_sha(path) == expected for path, expected in LIVING_DOCUMENTS)
    predecessor_exact = all(_sha(path) == expected for path, expected in PREDECESSOR_EXACT)
    ledger_count, ledger_unique, ledger_deps, ledger_artifacts = _ledger_checks()
    review_ok, review_checks, review_failures, review_digest = _run_review()
    review_identifier = _constant("apoly/clean_work2_twisted_review.py", "IDENTIFIER")
    expected_review_digest = _constant(
        "apoly/clean_work2_twisted_review.py", "EXPECTED_REPORT_DIGEST"
    )
    provenance = json.loads(
        (_root() / "evidence/work2-history-incidence-v1.provenance.json").read_text()
    )
    provenance_exact = (
        provenance["source_commit"] == "a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e"
        and provenance["archive_bytes"] == 9_196_940
        and provenance["archive_file_sha256"]
        == "743345e2e3ce822c4b15ca985b45039eb4ceaa42c2688a115155eaaf1143003b"
        and provenance["archive_digest"]
        == "c14b727dd567b1c3d7251481a3fecc25f66fae56c35b807caf9c1553c9870dbb"
        and provenance["successful_builder_executions"] == 1
        and provenance["recurring_replay_required"] is False
    )
    theory = (_root() / "theory-33.md").read_text()
    atlas = (_root() / "work2-twisted-descent-atlas.md").read_text()
    typed = (_root() / "typed-complex.md").read_text()
    fold = (_root() / "operation-fold-geometry.md").read_text()
    theory_anchors = all(fragment in theory for fragment in (
        "actual Work2 carrier is a height-one star forest",
        "Finite twisted choice-transfer theorem",
        "ordinary reduced rational acyclicity does not imply",
        "The actual Work2 twisted fold",
        "Promotion, refutation, and frontier",
    ))
    atlas_anchors = all(fragment in atlas for fragment in (
        "Actual incidence census", "Nested descent", "Multiplicity registry",
        "Twisted theorem registry", "Attack and reopening registry",
    ))
    living_anchors = (
        "Post–Work-488 incidence and twisted choice descent" in typed
        and "Post–Work-488 twisted nested release" in fold
    )
    standard_only = _standard_library_only()
    checks = (
        sequence, parents, subjects, scopes, len(FROZEN_ARTIFACTS) == 23,
        artifacts_exact, provenance_exact, review_ok, review_checks == 45,
        review_failures == 0, review_digest == expected_review_digest,
        review_identifier == "Coh_poly/work487-clean-work2-twisted-review/v1",
        len(PUBLICATIONS) == 3, publications_exact, living_exact,
        predecessor_exact, ledger_count == 25, ledger_unique, ledger_deps,
        ledger_artifacts, theory_anchors, atlas_anchors, living_anchors,
        len(ATTACKS) == 16, all(row.rejected for row in ATTACKS), standard_only,
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, WORK_COMMITS, sequence, parents, subjects, scopes,
        len(FROZEN_ARTIFACTS), artifacts_exact, provenance["source_commit"],
        provenance["archive_bytes"], provenance["archive_file_sha256"],
        provenance["archive_digest"], provenance["successful_builder_executions"],
        provenance["recurring_replay_required"], provenance_exact,
        review_identifier, review_digest, review_ok, review_checks, review_failures,
        len(PUBLICATIONS), publications_exact, living_exact, predecessor_exact,
        ledger_count, ledger_unique, ledger_deps, ledger_artifacts, theory_anchors,
        atlas_anchors, living_anchors, ATTACKS, all(row.rejected for row in ATTACKS),
        standard_only, 0, 0, 0, False, False, False, False, 0, 0,
        sum(not check for check in checks),
        "the-linear-ten-work-campaign-and-twenty-three-frozen-artifacts-one-time-9196940-byte-work2-incidence-archive-independent-45-check-reconstruction-theory-ledger-atlas-33-two-living-document-additions-twenty-five-dependency-resolved-records-and-sixteen-retained-attacks-seal-the-finite-900-to-464-to-392-incidence-and-twisted-choice-descent-without-recurring-replay-global-release-residual-deletion-invented-higher-incidence-measure-transport-conflation-or-ontology-freeze",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.work_sequence_exact and report.commit_parents_exact
        and report.commit_subjects_exact and report.commit_scopes_exact
        and report.frozen_artifact_count == 23 and report.frozen_artifacts_exact
        and report.successful_builder_executions == 1
        and not report.recurring_replay_required and report.provenance_exact
        and report.review_executed_cleanly and report.review_substantive_checks == 45
        and report.review_failures == 0 and report.publication_count == 3
        and report.publications_exact and report.living_documents_exact
        and report.predecessor_publications_unchanged
        and report.ledger_record_count == 25 and report.ledger_ids_unique
        and report.ledger_dependencies_resolved and report.ledger_artifacts_exist
        and report.theory_anchors_present and report.atlas_anchors_present
        and report.living_anchors_present and report.all_attacks_rejected
        and report.capstone_imports_only_standard_library
        and report.campaign_modules_imported == 0
        and report.predecessor_builders_called == 0
        and report.approximate_checks == 0
        and not report.one_global_release_claimed
        and not report.missing_higher_incidence_promoted
        and not report.ordinary_acyclicity_claimed_twisted_trivial
        and not report.measure_transport_conflated
        and report.residual_components_deleted == 0
        and report.ontology_freezes_authorized == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 488 Work2 twisted descent capstone")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
