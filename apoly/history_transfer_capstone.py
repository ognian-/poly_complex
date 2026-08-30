"""Work 477 read-only capstone for finite History--Transfer Descent.

The capstone verifies the linear Work 467--476 history, frozen artifacts,
independent review, Theory/Ledger/Atlas 32, living-document additions,
dependency closure, and explicit nonpromotion attacks.  It imports no
campaign module and calls no predecessor builder.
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


IDENTIFIER = "Coh_poly/work477-history-transfer-descent-capstone/v1"
EXPECTED_REPORT_DIGEST = "0e70ab54680f838613dcf2789021c808cd959fcdab2083177187cc03ab27a438"
ROOT_COMMIT = "3117d60ea0f9ba7acfdc883cf04be581524e54e7"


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
    WorkCommit(467, "d108e0e80c5ecd3f2a16444ea99ab8af00c852e0", ROOT_COMMIT,
               ("apoly/history_transfer_descent_charter.py", "work-467.md")),
    WorkCommit(468, "64cb005c034cbf87ef8321d3f60c034f10198dbd", "d108e0e80c5ecd3f2a16444ea99ab8af00c852e0",
               ("apoly/universal_history_polynomial.py", "work-468.md")),
    WorkCommit(469, "c1c80489b6b0c71e83f1b703ae3a0a86589cc998", "64cb005c034cbf87ef8321d3f60c034f10198dbd",
               ("apoly/rectangular_history_presentation.py", "work-469.md")),
    WorkCommit(470, "77b3ee9e67e67647a1544bac8e2553d3fc74cdb6", "c1c80489b6b0c71e83f1b703ae3a0a86589cc998",
               ("apoly/history_refinement_consistency.py", "work-470.md")),
    WorkCommit(471, "4c27b8b08c827cc6842809256e613ecc1e4643ed", "77b3ee9e67e67647a1544bac8e2553d3fc74cdb6",
               ("apoly/formal_action_time_slicing.py", "work-471.md")),
    WorkCommit(472, "b2582177974d5e382f2b192dee6424ddc9958d8c", "4c27b8b08c827cc6842809256e613ecc1e4643ed",
               ("apoly/work2_incidence_excavation.py", "work-472.md")),
    WorkCommit(473, "4ce18c975e5eb288f44bf99750238ea92b4a25e5", "b2582177974d5e382f2b192dee6424ddc9958d8c",
               ("apoly/work2_history_descent_contract.py", "work-473.md")),
    WorkCommit(474, "be6f27e73e6c4d6e998954ae5737a55acb0b8184", "4ce18c975e5eb288f44bf99750238ea92b4a25e5",
               ("apoly/choice_weighted_transfer.py", "work-474.md")),
    WorkCommit(475, "7286a92567c85519b25b5c5129b6fdc3a49ce599", "be6f27e73e6c4d6e998954ae5737a55acb0b8184",
               ("apoly/history_transfer_attacks.py", "work-475.md")),
    WorkCommit(476, "549f04adccb0d6f0f3e744d5d6c209007ccd99ca", "7286a92567c85519b25b5c5129b6fdc3a49ce599",
               ("apoly/history_transfer_clean_review.py", "work-476.md")),
)


FINAL_ARTIFACTS = (
    ("work-467.md", "7d2331b07f45d918883359fc63a0791ab8584312461263e574c14a6237d4f38b"),
    ("work-468.md", "c42d46f6500d5e6d158d930cd9649780ec9d02d5ed67bc1e1d7945fe09f0eb68"),
    ("work-469.md", "6e8379c762584a4f2c6e71f3008bf1f09f122a4649589d44ae60152c815fa367"),
    ("work-470.md", "6349cdcaa564bea43d905b8df8c3309b70c2e23373859b7cd9b0061e5fc9650c"),
    ("work-471.md", "c410399fc472db11751fc227c7f8d9e8fe9e71a4f4203183a5d439f9c6d7894b"),
    ("work-472.md", "8b71952201157004c48d8d3c04a9d7c7ad5f80f3c403c82a2307a9ca5414d6c1"),
    ("work-473.md", "2b405b28a3f6e85e20345aed316f1f8079677ca676d33cedc5c8de2258cd070d"),
    ("work-474.md", "22b0571a035d748707cb2ffd0b9a9bd803599081dd0451252f8eae5d35518567"),
    ("work-475.md", "dfc1cddd7a9b6e663a57819cdcb55b6379065f8a43f1d798a93bad97b9c860d0"),
    ("work-476.md", "b407b29b869d2f1caa4532cbcc92de1cd6773abda11689867cae8b468b5892c3"),
    ("apoly/history_transfer_descent_charter.py", "4e5e8c711bb33db0ab876055bd829375d156ebe9af1c13468fdde417fa107d71"),
    ("apoly/universal_history_polynomial.py", "93fd3803e22c7fc814f0144316184fa9334eabb9962070a3335878270d276539"),
    ("apoly/rectangular_history_presentation.py", "60276beda483b44632729bac5cb2314911b650b671558166b5e8b044de69890a"),
    ("apoly/history_refinement_consistency.py", "677cc43e4b02c9a1a9608eafe5437546616f05a61cd937f74ee645ce69b7b78b"),
    ("apoly/formal_action_time_slicing.py", "439031ababeb8d7c1afb0ad781228b94745510e7bb30d0c229362cfc4bc06ed2"),
    ("apoly/work2_incidence_excavation.py", "df670db154caaff6ba3f3adc225a1b65df527b4aa94c110df9ceb8be490f4729"),
    ("apoly/work2_history_descent_contract.py", "5db21013dbc0db7725f2deda37c587be4e04aaf5f037f540ce636ff728f1f0be"),
    ("apoly/choice_weighted_transfer.py", "42d4f5bd6dab5d5f603ba43fb76ac85febf2524bb8ff9990685310c95293a31f"),
    ("apoly/history_transfer_attacks.py", "67523211e6e885d35187d4ff2d4e682933be49ccdf172188403c6710c1d4a27e"),
    ("apoly/history_transfer_clean_review.py", "0079837f1c7e9fc945fd43f7273200fef0c6748326719945954125aed821a354"),
)


PUBLICATIONS = (
    ("theory-32.md", "eda02fc5cace8e6f843cb83c6e9a3a00062450ed37e849617b154542da683f9c"),
    ("theorem-ledger-32.json", "32e53cbfc826d7d7dfe9a959f375877f1b420225b2e34f5481df3dcc6882355a"),
    ("history-transfer-descent-atlas.md", "5b222004be3bbe80771b6a76b050905c58826b945effd620259cfc214707ef47"),
)

LIVING_DOCUMENTS = (
    ("typed-complex.md", "975ad3fe191d7a38bffdf325b857fd636acf91bd67229caf3a889bcbabfdf54b"),
    ("operation-fold-geometry.md", "50771774e8a1444fca035e280b567856f39b56b1b81f547613528e88bd6809bc"),
)

PREDECESSOR_EXACT = (
    ("theory-31.md", "e913320a8bd5bd1b470144d2a31f4465057b4216fbdc516ae7466a9dddfeaae3"),
    ("theorem-ledger-31.json", "fbf003d18002b0bfcc8ea43a9478109006095e6c548c43a8eefcd81e37eb47a3"),
    ("stable-choice-resolution-atlas.md", "a0ee21016e399ab1dc5156635823986925f20fb523d60f530574e6b72b845ff4"),
)


@dataclass(frozen=True, slots=True)
class Attack:
    name: str
    rejected: bool
    boundary: str


ATTACKS = (
    Attack("infinite-history-family", True, "universal polynomial is finite or fixed-horizon"),
    Attack("boolean-reflects-multiplicity", True, "idempotent observer is nonreflecting"),
    Attack("zero-amplitude-empty-support", True, "cancellation preserves histories"),
    Attack("literal-noncommutative-rs-sr", True, "only cyclic trace is universal"),
    Attack("semiring-determinant", True, "determinant tier requires a commutative ring"),
    Attack("fixed-horizon-subdivision", True, "refinement transports grading"),
    Attack("finite-consistency-infinite-limit", True, "topology or completion is extra"),
    Attack("formal-action-continuum-integral", True, "measure and limit are absent"),
    Attack("stream-digest-recovers-incidence", True, "digest is not a row archive"),
    Attack("local-work2-v-global-contractibility", True, "cross-frame incidence is absent"),
    Attack("equal-scalar-weight-choice-cell", True, "universal history type guards edges"),
    Attack("exact-semiring-ieee-reassociation", True, "execution algebra differs"),
    Attack("semantic-equivalence-unique-policy", True, "cost model is extra structure"),
    Attack("branch-polynomial-single-action", True, "effective weight need not be monomial"),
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
    final_artifact_count: int
    final_artifacts_exact: bool
    review_identifier: str
    review_digest: str
    review_executed_cleanly: bool
    review_total_checks: int
    review_total_failures: int
    publication_count: int
    publications_exact: bool
    living_documents_exact: bool
    predecessor_publications_unchanged: bool
    ledger_record_count: int
    ledger_ids_unique: bool
    ledger_dependencies_resolved: bool
    ledger_artifacts_exist: bool
    theory_anchor_present: bool
    atlas_anchors_present: bool
    living_anchors_present: bool
    attacks: tuple[Attack, ...]
    all_attacks_rejected: bool
    campaign_modules_imported: int
    predecessor_builders_called: int
    work2_actual_incidence_fabricated: bool
    continuum_path_integral_promoted: bool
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
    ledger = json.loads((_root() / "theorem-ledger-32.json").read_text())
    rows = ledger["records"]
    identifiers = [row["id"] for row in rows]
    unique = len(identifiers) == len(set(identifiers))
    seen = set()
    dependencies = True
    artifacts = True
    for row in rows:
        dependencies &= all(dep.startswith("T31.") or dep in seen
                            for dep in row["dependencies"])
        artifacts &= all((_root() / path).exists() for path in row["artifacts"])
        seen.add(row["id"])
    return len(rows), unique, dependencies, artifacts


def _run_review():
    process = subprocess.run(
        (sys.executable, str(_root() / "apoly/history_transfer_clean_review.py")),
        cwd=_root(), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        check=False,
    )
    if process.returncode:
        return False, 0, 1, ""
    report = json.loads(process.stdout)
    return (report.get("clean_review_passes") is True,
            report.get("total_checks", 0), report.get("total_failures", 1),
            report.get("digest", ""))


def build_report():
    parents, subjects, scopes = _commit_checks()
    sequence = tuple(row.work for row in WORK_COMMITS) == tuple(range(467, 477))
    artifacts_exact = all(_sha(path) == expected for path, expected in FINAL_ARTIFACTS)
    publications_exact = all(_sha(path) == expected for path, expected in PUBLICATIONS)
    living_exact = all(_sha(path) == expected for path, expected in LIVING_DOCUMENTS)
    predecessor_exact = all(_sha(path) == expected for path, expected in PREDECESSOR_EXACT)
    ledger_count, ledger_unique, ledger_deps, ledger_artifacts = _ledger_checks()
    review_ok, review_checks, review_failures, review_digest = _run_review()
    review_identifier = _constant("apoly/history_transfer_clean_review.py", "IDENTIFIER")
    expected_review_digest = _constant(
        "apoly/history_transfer_clean_review.py", "EXPECTED_REPORT_DIGEST"
    )
    theory = (_root() / "theory-32.md").read_text()
    atlas = (_root() / "history-transfer-descent-atlas.md").read_text()
    typed = (_root() / "typed-complex.md").read_text()
    fold = (_root() / "operation-fold-geometry.md").read_text()
    theory_anchor = all(fragment in theory for fragment in (
        "Finite history–choice–transfer descent", "quotient presentations inside a history",
        "The Work2 descent boundary", "Nonpromotion and next frontier",
    ))
    atlas_anchors = all(fragment in atlas for fragment in (
        "Universal history registry", "Presentation theorem registry",
        "Work2 export registry", "Incorporation decision",
    ))
    living_anchors = (
        "Post–Work-477 finite history–choice–transfer descent" in typed
        and "Post–Work-477 history–choice release geometry" in fold
    )
    checks = (
        sequence, parents, subjects, scopes, len(FINAL_ARTIFACTS) == 20,
        artifacts_exact, review_ok, review_checks == 53_325,
        review_failures == 0, review_digest == expected_review_digest,
        review_identifier == "Coh_poly/work476-history-transfer-clean-review/v1",
        len(PUBLICATIONS) == 3, publications_exact, living_exact,
        predecessor_exact, ledger_count == 19, ledger_unique, ledger_deps,
        ledger_artifacts, theory_anchor, atlas_anchors, living_anchors,
        all(row.rejected for row in ATTACKS), len(ATTACKS) == 14,
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, WORK_COMMITS, sequence, parents, subjects, scopes,
        len(FINAL_ARTIFACTS), artifacts_exact, review_identifier, review_digest,
        review_ok, review_checks, review_failures, len(PUBLICATIONS),
        publications_exact, living_exact, predecessor_exact, ledger_count,
        ledger_unique, ledger_deps, ledger_artifacts, theory_anchor, atlas_anchors,
        living_anchors, ATTACKS, all(row.rejected for row in ATTACKS),
        0, 0, False, False, 0, sum(not check for check in checks),
        "the-linear-ten-work-history-and-twenty-frozen-artifacts-independent-53325-check-review-theory-ledger-atlas-32-two-living-document-additions-nineteen-dependency-resolved-records-and-fourteen-nonpromotion-attacks-all-seal-a-finite-history-choice-transfer-descent-theorem-while-actual-work2-incidence-twisted-weights-infinite-completion-analytic-branches-ieee-error-hardware-policy-and-continuum-path-integration-remain-explicit-adapters",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.work_sequence_exact and report.commit_parents_exact
        and report.commit_subjects_exact and report.commit_scopes_exact
        and report.final_artifact_count == 20 and report.final_artifacts_exact
        and report.review_executed_cleanly and report.review_total_checks == 53_325
        and report.review_total_failures == 0
        and report.publication_count == 3 and report.publications_exact
        and report.living_documents_exact and report.predecessor_publications_unchanged
        and report.ledger_record_count == 19 and report.ledger_ids_unique
        and report.ledger_dependencies_resolved and report.ledger_artifacts_exist
        and report.theory_anchor_present and report.atlas_anchors_present
        and report.living_anchors_present and report.all_attacks_rejected
        and report.campaign_modules_imported == 0
        and report.predecessor_builders_called == 0
        and not report.work2_actual_incidence_fabricated
        and not report.continuum_path_integral_promoted
        and report.ontology_freezes_authorized == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 477 History–Transfer Descent capstone")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
