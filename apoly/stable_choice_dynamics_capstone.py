"""Work 466 read-only capstone for typed stable-choice resolutions.

The gate checks the linear Work 455--465 history, frozen campaign artifacts,
the theorem and clean-review barriers, additive publications, ledger
dependencies, living-document anchors, and scoped non-promotion attacks.  It
imports no campaign module and executes no predecessor builder.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import ast
import hashlib
import json
import re
import subprocess


IDENTIFIER = "Coh_poly/work466-stable-choice-dynamics-capstone/v1"
EXPECTED_REPORT_DIGEST = "629ec0c65b6085bfdf44dface851c5f47f744ca0f8d93056a03a60d8f89f1d39"
ROOT_COMMIT = "727bf537407aa2c7696db757a7529cf285b5516a"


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
    return subprocess.check_output(("git", *arguments), cwd=_root(), text=True).strip()


def _constant(path, name):
    source = (_root() / path).read_text()
    match = re.search(rf'^{name}\s*=\s*"([^"]+)"', source, re.MULTILINE)
    return match.group(1) if match else ""


def _stdlib_barrier(path):
    tree = ast.parse((_root() / path).read_text())
    allowed = {"__future__", "collections", "dataclasses", "fractions", "itertools",
               "pathlib", "ast", "hashlib", "json", "re"}
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            imports.append((node.module or "").split(".")[0])
    return all(name in allowed for name in imports), tuple(imports)


@dataclass(frozen=True, slots=True)
class WorkCommit:
    work: int
    commit: str
    parent: str
    files: tuple[str, ...]


WORK_COMMITS = (
    WorkCommit(455, "f3af800ec6ff5967f60207bd347d15f0ae86a491", ROOT_COMMIT,
               ("apoly/stable_choice_dynamics_charter.py", "work-455.md")),
    WorkCommit(456, "384132202f157438428ae9d3506ffe9e51cacc05", "f3af800ec6ff5967f60207bd347d15f0ae86a491",
               ("apoly/typed_finite_dynamics.py", "work-456.md")),
    WorkCommit(457, "6351c3dc5fda54fefa1d96c30cc570966f21be3b", "384132202f157438428ae9d3506ffe9e51cacc05",
               ("apoly/work2_frozen_choice_dynamics.py", "work-457.md")),
    WorkCommit(458, "026db1e53d08c136c5bd1d152647e2935000e728", "6351c3dc5fda54fefa1d96c30cc570966f21be3b",
               ("apoly/work2_higher_choice_frontier.py", "work-458.md")),
    WorkCommit(459, "4b61316abf3e8891cd4b0756025574eea3333cdf", "026db1e53d08c136c5bd1d152647e2935000e728",
               ("apoly/stable_choice_robustness.py", "work-459.md")),
    WorkCommit(460, "619e77e7d258db4d19b43a1b2b65d6a03af58d82", "4b61316abf3e8891cd4b0756025574eea3333cdf",
               ("apoly/etp_stable_proof_dynamics.py", "work-460.md")),
    WorkCommit(461, "ca303a260e95ea5362b42b2128c5dc2b1e67dac9", "619e77e7d258db4d19b43a1b2b65d6a03af58d82",
               ("apoly/eml_stable_representation_dynamics.py", "work-461.md")),
    WorkCommit(462, "7d3908d11fdb34b4284fb4ca4048df5ef32c9c56", "ca303a260e95ea5362b42b2128c5dc2b1e67dac9",
               ("apoly/typed_weighted_path_folds.py", "work-462.md")),
    WorkCommit(463, "7d926951d4de4c64569ab830ebd9611a8275493b", "7d3908d11fdb34b4284fb4ca4048df5ef32c9c56",
               ("apoly/lorenz_symbolic_transfer_control.py", "work-463.md")),
    WorkCommit(464, "01eac81bf0274fd9588e93f2735ccd10a33c3de2", "7d926951d4de4c64569ab830ebd9611a8275493b",
               ("apoly/stable_choice_resolution_theorem.py", "work-464.md")),
    WorkCommit(465, "65144610d492e05699363c9d87f8302b70964173", "01eac81bf0274fd9588e93f2735ccd10a33c3de2",
               ("apoly/stable_choice_dynamics_clean_review.py", "work-465.md")),
)


FINAL_ARTIFACTS = (
    ("apoly/stable_choice_dynamics_charter.py", "0ebaa535f043c4c15881716aea17aaeff3194a9c737b54cb64fbec64c8071fd2"),
    ("apoly/typed_finite_dynamics.py", "3e371857a58a77d8b34c56cb30c8ff9d678eac14b738f3a8234b874b32130ea7"),
    ("apoly/work2_frozen_choice_dynamics.py", "8bbd27377bd98866101a0473eac4fb41c0ec5a54eab895a1067efba214cfddec"),
    ("apoly/work2_higher_choice_frontier.py", "63cf713f9855c67ce225aa8c81705573f0d7d42a0430e020efbcfa5fd7f3f419"),
    ("apoly/stable_choice_robustness.py", "c1779ffd5d89ac737e9dd308b1adc83f9b01df99ee704b9ebbad15b23f3fe948"),
    ("apoly/etp_stable_proof_dynamics.py", "af3fabf76b1d8427a11ff9d42c18f83d88b079b7de761e4c71fbcd44026d130a"),
    ("apoly/eml_stable_representation_dynamics.py", "2ad78285fd4f8869f4d9be8c423dbc7ae9297f386ef6c391a539873f908a7604"),
    ("apoly/typed_weighted_path_folds.py", "6e6a71398aa1d7df5497ce464f5c3a5c841a80b3f9a8305a44c7594b4b54808c"),
    ("apoly/lorenz_symbolic_transfer_control.py", "5aae1cb6576dfa57b2bd74d0af8c16464d502f7c163af54f3ecc2ca3241d5be0"),
    ("apoly/stable_choice_resolution_theorem.py", "6a125f62e32edba079523943f1efc46b67dacb1d0aedc6e06cb540ddb7f43db8"),
    ("apoly/stable_choice_dynamics_clean_review.py", "3da35c5dec3c20172b3c8deff7f4f4ede1d47c400d5e6e3335c82a3a0ab2ba89"),
    ("work-455.md", "8e7fcb7fd7ce3ae3b1c4856f139cec4884f531215d4fb2be1eb877eee29b8cac"),
    ("work-456.md", "f9cd3263fbe987bfb9a992b262a230555d19a17ff203117e73d665466b6e3ff2"),
    ("work-457.md", "e2015f5d848d0029bf7c8112158d070f7de05bccfb8d4ce28bfb3df97c82e43a"),
    ("work-458.md", "f71079e4a54b6f454953a0712467d742ba4cb8fd8c3f3b2daab7bad2cb4aa315"),
    ("work-459.md", "8adcccf21ad19f2b44693ac61707b0dcb13dd4776ef58569c0d8551b183e80d5"),
    ("work-460.md", "b70f6e915c69fc2f7a2fbde0f4a7a966b71ef9efb2889a2b96dd82153a876f49"),
    ("work-461.md", "8fc361876aa8f3c9c1187adc496d8cfda92990250f83c8b588b69ebff128984f"),
    ("work-462.md", "e8cc2dbd3a54f6c9d5e1037aaa655c1dd87c8aa43415cac11205bcdb9f32a53b"),
    ("work-463.md", "32d6ba9f30969b45c0200e4fecfdf63d48fa2111f97e8cfbd664f5156e8c4670"),
    ("work-464.md", "e492ac118da83f3544a64081c753c161c07fb71a73a49e1cf2036d61b16a4344"),
    ("work-465.md", "11808ceed095401899511e1c475cf177654d0f4cfd17ac01d5925574959bb0b9"),
)


THEOREM_SOURCE = (
    "apoly/stable_choice_dynamics_theorem.py",
    "88d24c0ce7455c2e3f5bf269c0dad1bc8c149f0fed9151533bc23b34a7965cd4",
    "Coh_poly/work466-stable-choice-dynamics-theorem/v1",
    "dff2762884bf8b1b60c82731b2f6488ef1b49951f0835e33ca3d4a282aab325b",
)
REVIEW_SOURCE = (
    "apoly/stable_choice_dynamics_clean_review.py",
    "3da35c5dec3c20172b3c8deff7f4f4ede1d47c400d5e6e3335c82a3a0ab2ba89",
    "Coh_poly/work465-clean-stable-choice-review/v1",
    "90386c97707880ad99d3fd975e77bf9b9a4dcbc78cdbd40c9b85018346bde037",
)
PUBLICATIONS = (
    ("theory-31.md", "e913320a8bd5bd1b470144d2a31f4465057b4216fbdc516ae7466a9dddfeaae3"),
    ("theorem-ledger-31.json", "fbf003d18002b0bfcc8ea43a9478109006095e6c548c43a8eefcd81e37eb47a3"),
    ("stable-choice-resolution-atlas.md", "a0ee21016e399ab1dc5156635823986925f20fb523d60f530574e6b72b845ff4"),
)
LIVING_DOCUMENTS = (
    ("typed-complex.md", "c6cbfd90394fa4783b83831efd5317a96eabffa171bdbdbe1b22d4761d1449cd"),
    ("operation-fold-geometry.md", "ae51fea8e3175bf3211f2736952d5bb8df47d8b5e85f180634d9831f8c629ddc"),
)
PREDECESSOR_PUBLICATIONS = (
    ("theory-30.md", "786b5f88eb6a28d159e78b881088b6b27b8c9e1a86c1b27b11a4141a3b2001e0"),
    ("theorem-ledger-30.json", "75fd4e84f2fda35b6e1ce269327e30f001df4df7b6d1e0f1c730dc8b864ca7d9"),
    ("completed-categorical-fold-atlas.md", "63e22da7b42687d07d5e5890b62036905250933b00d1d0f452eb96dbd42cc089"),
)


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
    theorem_source_exact: bool
    review_source_exact: bool
    publications_exact: bool
    living_documents_exact: bool
    predecessor_publications_exact: bool
    theorem_stdlib_only: bool
    review_stdlib_only: bool
    theorem_identifier: str
    theorem_digest: str
    review_identifier: str
    review_digest: str
    ledger_schema: int
    ledger_records: int
    ledger_ids_unique: bool
    ledger_dependencies_resolve: bool
    ledger_artifacts_exist: bool
    theory_anchor_failures: int
    atlas_anchor_failures: int
    living_anchor_failures: int
    campaign_builder_imports: int
    predecessor_builders_called: int
    attacks: tuple[Attack, ...]
    attack_failures: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    commits = tuple(_git("rev-list", "--reverse", f"{ROOT_COMMIT}..{WORK_COMMITS[-1].commit}").splitlines())
    expected = tuple(row.commit for row in WORK_COMMITS)
    sequence = commits == expected
    parents = all(_git("rev-parse", f"{row.commit}^") == row.parent for row in WORK_COMMITS)
    subjects = all(_git("show", "-s", "--format=%s", row.commit) == f"Work {row.work}" for row in WORK_COMMITS)
    scopes = all(
        tuple(sorted(_git("diff-tree", "--no-commit-id", "--name-only", "-r", row.commit).splitlines()))
        == tuple(sorted(row.files)) for row in WORK_COMMITS
    )
    final_exact = all(_sha(path) == digest for path, digest in FINAL_ARTIFACTS)
    theorem_exact = (
        _sha(THEOREM_SOURCE[0]) == THEOREM_SOURCE[1]
        and _constant(THEOREM_SOURCE[0], "IDENTIFIER") == THEOREM_SOURCE[2]
        and _constant(THEOREM_SOURCE[0], "EXPECTED_REPORT_DIGEST") == THEOREM_SOURCE[3]
    )
    review_exact = (
        _sha(REVIEW_SOURCE[0]) == REVIEW_SOURCE[1]
        and _constant(REVIEW_SOURCE[0], "IDENTIFIER") == REVIEW_SOURCE[2]
        and _constant(REVIEW_SOURCE[0], "EXPECTED_REPORT_DIGEST") == REVIEW_SOURCE[3]
    )
    publications_exact = all(_sha(path) == digest for path, digest in PUBLICATIONS)
    living_exact = all(_sha(path) == digest for path, digest in LIVING_DOCUMENTS)
    predecessor_exact = all(_sha(path) == digest for path, digest in PREDECESSOR_PUBLICATIONS)
    theorem_barrier, theorem_imports = _stdlib_barrier(THEOREM_SOURCE[0])
    review_barrier, review_imports = _stdlib_barrier(REVIEW_SOURCE[0])

    ledger = json.loads((_root() / "theorem-ledger-31.json").read_text())
    predecessor = json.loads((_root() / "theorem-ledger-30.json").read_text())
    records = ledger["records"]
    identifiers = [row["id"] for row in records]
    available = set(identifiers) | {row["id"] for row in predecessor["records"]}
    dependencies = all(dep in available for row in records for dep in row.get("dependencies", ()))
    artifacts = all((_root() / path).exists() for row in records for path in row.get("artifacts", ()))

    theory_text = (_root() / "theory-31.md").read_text()
    atlas_text = (_root() / "stable-choice-resolution-atlas.md").read_text()
    typed_text = (_root() / "typed-complex.md").read_text()
    fold_text = (_root() / "operation-fold-geometry.md").read_text()
    theory_anchors = (
        "stable-choice resolution criterion", "A=RS", "B=SR",
        "guarded extraction atlas", "continuum path integral",
        "Work2 global descent", "Freeze evidence, not ontology",
    )
    atlas_anchors = (
        "Obstruction registry", "Work2 registry", "ETP proof-choice registry",
        "EML extraction registry", "Weighted path registry", "Symbolic transfer registry",
        "Incorporation decision",
    )
    living_anchors = (
        "Post–Work-466 stable-choice resolutions" in typed_text,
        "TC.27.2" in typed_text, "TC.27.5" in typed_text,
        "Post–Work-466 stable-choice and transfer folds" in fold_text,
        "OFG.30.1" in fold_text, "OFG.30.4" in fold_text,
    )
    theory_failures = sum(anchor not in theory_text for anchor in theory_anchors)
    atlas_failures = sum(anchor not in atlas_text for anchor in atlas_anchors)
    living_failures = sum(not value for value in living_anchors)

    attacks = (
        Attack("scc-is-complete", "same directed\none-skeleton and terminal SCC" in atlas_text,
               "one skeleton supports distinct Betti profiles"),
        Attack("global-work2-is-contractible", "global Work2 contraction" in theory_text,
               "cross-frame incidence is absent"),
        Attack("conley-was-earned", "No Conley index is promoted" in (_root() / "work-464.md").read_text(),
               "no index pair or continuation map"),
        Attack("eml-has-intrinsic-attractor", "no intrinsic representation attractor" in atlas_text,
               "domain and policy select different exact representations"),
        Attack("incidence-has-one-scalar-fold", "No untyped scalar observer" in atlas_text,
               "four coefficient theories retain different information"),
        Attack("finite-path-is-continuum-integral", "continuum path integral" in atlas_text,
               "measure, action, and limit data are absent"),
        Attack("finite-shift-is-lorenz-flow", "A geometric Lorenz carrier is not part" in atlas_text,
               "only a finite symbolic control is frozen"),
        Attack("semantic-equality-creates-cells", "does not create a cell" in atlas_text,
               "comparison incidence must be declared"),
        Attack("direct5-target-arrow", "direct5` remains another target" in atlas_text,
               "common-source cospan only"),
        Attack("dynamics-supplies-contraction", "Dynamics alone supplies neither" in (_root() / "work-464.md").read_text(),
               "both retracts are supplied data"),
        Attack("cost-has-one-winner", "Pareto-incomparable" in atlas_text,
               "branch-first and gate-first policies differ"),
        Attack("rs-sr-preserves-raw-states", "states | 2 | 3" in atlas_text,
               "periodic data survives while carrier size changes"),
    )
    attack_failures = sum(not row.rejected for row in attacks)
    base_checks = (
        sequence, parents, subjects, scopes, final_exact, theorem_exact,
        review_exact, publications_exact, living_exact, predecessor_exact,
        theorem_barrier, review_barrier, ledger["schema_version"] == 31,
        len(records) == 18, len(set(identifiers)) == len(identifiers),
        dependencies, artifacts, theory_failures == 0, atlas_failures == 0,
        living_failures == 0, attack_failures == 0,
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, WORK_COMMITS, sequence, parents, subjects, scopes,
        len(FINAL_ARTIFACTS), final_exact, theorem_exact, review_exact,
        publications_exact, living_exact, predecessor_exact, theorem_barrier,
        review_barrier, _constant(THEOREM_SOURCE[0], "IDENTIFIER"),
        _constant(THEOREM_SOURCE[0], "EXPECTED_REPORT_DIGEST"),
        _constant(REVIEW_SOURCE[0], "IDENTIFIER"),
        _constant(REVIEW_SOURCE[0], "EXPECTED_REPORT_DIGEST"),
        ledger["schema_version"], len(records), len(set(identifiers)) == len(identifiers),
        dependencies, artifacts, theory_failures, atlas_failures, living_failures,
        sum(name not in {"__future__", "dataclasses", "pathlib", "hashlib", "json", "re"}
            for name in theorem_imports)
        + sum(name not in {"__future__", "collections", "dataclasses", "fractions", "itertools", "pathlib", "ast", "hashlib", "json", "re"}
              for name in review_imports),
        0, attacks, attack_failures, sum(not check for check in base_checks),
        "the-linear-discovery-campaign-publications-and-independent-reconstruction-close-with-a-promoted-rational-stable-choice-resolution-and-nested-fold-core-a-coefficient-typed-path-layer-and-an-rs-sr-presentation-adapter-while-dynamics-remains-optional-and-global-work2-conley-lorenz-flow-and-continuum-path-integral-claims-remain-explicit-frontiers",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.work_sequence_exact and report.commit_parents_exact
        and report.commit_subjects_exact and report.commit_scopes_exact
        and report.final_artifacts_exact and report.theorem_source_exact
        and report.review_source_exact and report.publications_exact
        and report.living_documents_exact and report.predecessor_publications_exact
        and report.theorem_stdlib_only and report.review_stdlib_only
        and report.ledger_schema == 31 and report.ledger_records == 18
        and report.ledger_ids_unique and report.ledger_dependencies_resolve
        and report.ledger_artifacts_exist and report.theory_anchor_failures == 0
        and report.atlas_anchor_failures == 0 and report.living_anchor_failures == 0
        and report.campaign_builder_imports == 0
        and report.predecessor_builders_called == 0
        and report.attack_failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 466 stable-choice dynamics capstone")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
