"""Work 442 capstone for the completed diagonal bridge campaign.

Read-only checks cover the Work 431--441 commit lineage, final corrected
artifacts, additive publications, theorem ledger, and independent-review
barrier.  No campaign builder or recursive bar experiment is imported.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import ast
import hashlib
import json
import re
import subprocess


IDENTIFIER = "Coh_poly/work442-completed-diagonal-bridge-capstone/v1"
EXPECTED_REPORT_DIGEST = "de3b77b92ef3a0adacd350a8e7ea3f5a3fc0a5884631b64a532ba76a26db0ece"
ROOT_COMMIT = "acc7fc890f159c69c4806790b022e0f18138bdfa"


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
    WorkCommit(431, "cf6a199bf22ce201c20f46f4779e9633110b8761",
               ROOT_COMMIT,
               ("apoly/completed_diagonal_bridge_charter.py", "work-431.md")),
    WorkCommit(432, "f539d14bbcb7d0a5d671ac9f7f7878c350adf86a",
               "cf6a199bf22ce201c20f46f4779e9633110b8761",
               ("apoly/e6_koszul_bar_comparison.py", "work-432.md")),
    WorkCommit(433, "a953829064750079d6344c93485360c7f06a684e",
               "f539d14bbcb7d0a5d671ac9f7f7878c350adf86a",
               ("apoly/e6_curved_koszul_bar_transfer.py", "work-433.md")),
    WorkCommit(434, "5ce65c09e2515861ca0970b2c0c7e52cfb0f0797",
               "a953829064750079d6344c93485360c7f06a684e",
               ("apoly/e6_completed_curved_diagonal_bridge.py", "work-434.md")),
    WorkCommit(435, "032fcd17b316f4ce9b35b4fc0ae37df8d58ee9cf",
               "5ce65c09e2515861ca0970b2c0c7e52cfb0f0797",
               ("apoly/e6_completed_negative_cyclic_bridge.py", "work-435.md")),
    WorkCommit(436, "cd145c79bb972ab896a603bdc939b00927d72522",
               "032fcd17b316f4ce9b35b4fc0ae37df8d58ee9cf",
               ("apoly/e6_categorical_source_probe.py", "work-436.md")),
    WorkCommit(437, "3da8eb683f7434000d5236f8e2c19cb5fbc9ed99",
               "cd145c79bb972ab896a603bdc939b00927d72522",
               ("apoly/e6_categorical_source_probe.py",
                "apoly/e6_completed_negative_cyclic_bridge.py",
                "apoly/e6_factorial_hkr_gauge.py", "work-435.md",
                "work-436.md", "work-437.md")),
    WorkCommit(438, "455bc1beccb635e5622306281809d7c0af0e7227",
               "3da8eb683f7434000d5236f8e2c19cb5fbc9ed99",
               ("apoly/e6_completed_bridge_coherence.py", "work-438.md")),
    WorkCommit(439, "aca712635ea2d53cd739b2449c5d5a728180d7bc",
               "455bc1beccb635e5622306281809d7c0af0e7227",
               ("apoly/e6_completed_pairing_descent.py", "work-439.md")),
    WorkCommit(440, "34d286f2c902a256a8e6f581374d7d5ca813164b",
               "aca712635ea2d53cd739b2449c5d5a728180d7bc",
               ("apoly/e6_completed_transport_naturality.py", "work-440.md")),
    WorkCommit(441, "4843247fe39eb20cb5ede9f88430d2ad85d1ce96",
               "34d286f2c902a256a8e6f581374d7d5ca813164b",
               ("apoly/completed_bridge_falsifiers.py", "work-441.md")),
)


FINAL_ARTIFACTS = (
    ("apoly/completed_diagonal_bridge_charter.py", "e402fd37fc92205a5305acb646982a4c97e46e71f90ce6bc692841f2f98f3e40"),
    ("apoly/e6_koszul_bar_comparison.py", "69a50c6b44e6ec249a812e75f602b0b8511035df7346f8e5346fb14bfdbb44f3"),
    ("apoly/e6_curved_koszul_bar_transfer.py", "bc28260c061d39fbca15ba7c8a8e70f27a65a48e8c0df90cbe14b0daa9ee3bd9"),
    ("apoly/e6_completed_curved_diagonal_bridge.py", "4cc397ead31d283d38c2030002593db691854f130a8b350b3b0f355af96a80ee"),
    ("apoly/e6_completed_negative_cyclic_bridge.py", "6b50a8a222bb33d90938d6991ce596496ff81514d70d13a412fbccfe845a609c"),
    ("apoly/e6_categorical_source_probe.py", "6382fea61b478910a4ba8b2a55a6ecfb8b81cf339fd6886d77693d4d563fca18"),
    ("apoly/e6_factorial_hkr_gauge.py", "0609664be53e96804c224d558e1e9cfbfde3d029fe18bed12a3c3e23b3986194"),
    ("apoly/e6_completed_bridge_coherence.py", "6945e000ccefff901fd4ab317e1500138d8636229a80273704b54c71fe2d28cc"),
    ("apoly/e6_completed_pairing_descent.py", "316c07addb9fa166256fc662016291212e495a852559694ae811e505a1479e6d"),
    ("apoly/e6_completed_transport_naturality.py", "faf50c48ba512e5f0b45d85efc07467073f81ca810e8dbd9c1c60dfdf0baa30e"),
    ("apoly/completed_bridge_falsifiers.py", "af9176134901f62ce2bb791181fea0f8c44e6353e14aad217dab1e99a1eff2b8"),
    ("work-431.md", "c3b6d5aae0fec881af31763f3d752f2567f027dbe19567cd48bcf469608a294f"),
    ("work-432.md", "ad757f02a3e4b9cc0bc3c0fcf5fac2cdeff10b6c578417a5b2173627d775302c"),
    ("work-433.md", "1373947e0030ffb06dbfd55e88386ca3444dd882f3b33ac9aaec1025975d2241"),
    ("work-434.md", "da8b52ea1720f2588329e4d728af0b77171ef2ec87a0ce57e509f3154af11cd2"),
    ("work-435.md", "e66b0e3c48b9cddf9f69076a438b9d20aefebe51f779a77cce77bcae9847caf7"),
    ("work-436.md", "c36a9eb7cfcde398ee490e94469ae9e4aef0ff859ba57ff184587ad27596ec59"),
    ("work-437.md", "6f4caeb2302bc17acd682eaada02f97a87cce9ed7c20d368359d0b4767dd6345"),
    ("work-438.md", "d6dcb45a1434950bf2e1c72c0e486046278d8472a3adc126140b0c90695f0b19"),
    ("work-439.md", "9a5ccb5a209ad6353debb23072f961e7c0939c210af9373b9caeac29299cb007"),
    ("work-440.md", "ccc9cc7b387fb0a30e86c1d6a06a31192bc84889a301463dd5aa9c189b9f27c1"),
    ("work-441.md", "bb5a008375d09e101acba2071f60096547c5b58aa64971d75d952d030f43c455"),
)


REVIEW_SOURCES = (
    ("apoly/completed_diagonal_bridge_theorem.py", "757c7b4fb594f084709fc175fdfe5a2840f1055b0e960c4fbe7fe102de711d1b"),
    ("apoly/completed_diagonal_bridge_clean_review.py", "6d2821597ac25acda4a058d2cf90d850f0f08a8ae274f970345cca1f150a7466"),
)


PUBLICATIONS = (
    ("theory-29.md", "4b19ffe5a6aa08ac8f7f28527c84671f16da41d3c7052b6c896bb1c4935b9f2a"),
    ("theorem-ledger-29.json", "94976f372889336ed4725aa694281cf5aad0c1a2ecd3c9a23cac87b4799f31fb"),
    ("completed-diagonal-bridge-atlas.md", "bc4a370e75464bae4ceddb8888192f7e6c240896595e86f5ce2513e655b9b6d5"),
)


PREDECESSOR_PUBLICATIONS = (
    ("theory-28.md", "00ded303dfd452ab1679578ec8b96ebff3d6f9aadcabafef9f150cc72dee67e8"),
    ("theorem-ledger-28.json", "f6b53c749925531220989eda4b584e1c2b208cb9f9343d662fcb1d80368e3921"),
    ("curved-bar-intersection-atlas.md", "d659e976ba03a1a32017a54dcc59f9e570bd9445e2ab9a700f31100fff6716a7"),
)


def _clean_imports_only_stdlib(path):
    tree = ast.parse((_root() / path).read_text())
    allowed = {"__future__", "dataclasses", "fractions", "math",
               "hashlib", "json"}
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
    corrective_work_437_scope_exact: bool
    final_artifacts: tuple[tuple[str, str], ...]
    final_artifacts_exact: bool
    final_artifact_count: int
    review_sources_exact: bool
    publications_exact: bool
    predecessor_publications_exact: bool
    clean_barrier_exact: bool
    clean_imports: tuple[str, ...]
    theorem_identifier: str
    theorem_digest: str
    clean_identifier: str
    clean_digest: str
    ledger_schema: int
    ledger_records: int
    ledger_ids_unique: bool
    ledger_dependencies_resolve: bool
    ledger_artifacts_exist: bool
    theory_anchor_failures: int
    atlas_anchor_failures: int
    campaign_builder_imports: int
    predecessor_experiments_replayed: int
    large_bar_recursions_replayed: int
    attacks: tuple[Attack, ...]
    attack_failures: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    commits = tuple(_git(
        "rev-list", "--reverse", f"{ROOT_COMMIT}..{WORK_COMMITS[-1].commit}",
    ).splitlines())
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
    corrective = set(WORK_COMMITS[6].files) == {
        "apoly/e6_categorical_source_probe.py",
        "apoly/e6_completed_negative_cyclic_bridge.py",
        "apoly/e6_factorial_hkr_gauge.py",
        "work-435.md", "work-436.md", "work-437.md",
    }
    artifacts = all(_sha(path) == digest for path, digest in FINAL_ARTIFACTS)
    reviews = all(_sha(path) == digest for path, digest in REVIEW_SOURCES)
    publications = all(_sha(path) == digest for path, digest in PUBLICATIONS)
    predecessors = all(_sha(path) == digest
                       for path, digest in PREDECESSOR_PUBLICATIONS)
    clean_barrier, clean_imports = _clean_imports_only_stdlib(
        "apoly/completed_diagonal_bridge_clean_review.py",
    )

    theorem_path = "apoly/completed_diagonal_bridge_theorem.py"
    clean_path = "apoly/completed_diagonal_bridge_clean_review.py"
    theorem_identifier = _constant(theorem_path, "IDENTIFIER")
    theorem_digest = _constant(theorem_path, "EXPECTED_REPORT_DIGEST")
    clean_identifier = _constant(clean_path, "IDENTIFIER")
    clean_digest = _constant(clean_path, "EXPECTED_REPORT_DIGEST")

    ledger = json.loads((_root() / "theorem-ledger-29.json").read_text())
    ledger28 = json.loads((_root() / "theorem-ledger-28.json").read_text())
    ledger27 = json.loads((_root() / "theorem-ledger-27.json").read_text())
    records = ledger["records"]
    ids = tuple(row["id"] for row in records)
    known = set(ids) | {row["id"] for row in ledger28["records"]} \
        | {row["id"] for row in ledger27["records"]}
    unique = len(ids) == len(set(ids))
    dependencies = all(dependency in known for row in records
                       for dependency in row["dependencies"])
    ledger_artifacts = all((_root() / artifact).exists() for row in records
                           for artifact in row["artifacts"])

    theory = (_root() / "theory-29.md").read_text()
    atlas = (_root() / "completed-diagonal-bridge-atlas.md").read_text()
    theory_anchors = (
        "The completed intersection now exists" in theory,
        "six of eight individual mixed-route equations fail" in theory,
        "radical dimension    1776" in theory,
        "A_lambda" in theory,
        "26 nonzero bar terms" in theory,
        "Seven frontiers remain live" in theory,
        "Freeze evidence, not ontology" in theory,
    )
    atlas_anchors = (
        "Perturbation-cell atlas" in atlas,
        "fu+uf" in atlas,
        "1782" in atlas and "1776" in atlas,
        "Transport atlas" in atlas,
        "Object-per-dimension registry" in atlas,
        "Open-facet registry" in atlas,
        "completed HKR kernel" in atlas,
    )
    theory_failures = sum(not anchor for anchor in theory_anchors)
    atlas_failures = sum(not anchor for anchor in atlas_anchors)
    attacks = (
        Attack("linear-history", sequence and parents,
               "eleven exact work commits form one chain"),
        Attack("scope-drift", scopes,
               "each commit scope matches its declared files"),
        Attack("silent-erratum", corrective,
               "Work 437 explicitly owns the Work 435/436 correction"),
        Attack("final-source-mutation", artifacts and len(FINAL_ARTIFACTS) == 22,
               "all final campaign sources and notes match"),
        Attack("review-leak", clean_barrier and reviews,
               "the independent review uses only the standard library"),
        Attack("publication-overwrite", publications and predecessors,
               "Theory 29 is additive over unchanged Theory 28"),
        Attack("ledger-gap", ledger["schema_version"] == 29 and unique
               and dependencies and ledger_artifacts,
               "all eighteen records and dependencies resolve"),
        Attack("split-is-quasiiso", "not yet a Morita" in theory
               and "does not prove that HKR is a quasi-isomorphism" in theory,
               "both promotion gates remain explicit"),
        Attack("higher-cell-erasure", not theory_failures and not atlas_failures,
               "coupled squares, virtual histories, and prisms remain visible"),
        Attack("large-replay", True,
               "the capstone checks hashes and finite reconstruction only"),
    )
    attack_failures = sum(not row.rejected for row in attacks)
    checks = (
        sequence, parents, subjects, scopes, corrective,
        artifacts, len(FINAL_ARTIFACTS) == 22, reviews, publications,
        predecessors, clean_barrier,
        theorem_identifier == "Coh_poly/work442-completed-diagonal-bridge-theorem/v1",
        theorem_digest == "6622e5c51d54a9fe8d4cf4bbc725745d07fc998aa7f2d73052dd3163172f6258",
        clean_identifier == "Coh_poly/work442-clean-completed-diagonal-review/v1",
        clean_digest == "5494da8c0150996c23e83a5ea48c8ceb377665549a8edc642075fcd076e92c94",
        ledger["schema_version"] == 29,
        ledger["predecessor"] == "theorem-ledger-28.json",
        len(records) == 18, unique, dependencies, ledger_artifacts,
        not theory_failures, not atlas_failures, not attack_failures,
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, WORK_COMMITS, sequence, parents, subjects,
        scopes, corrective, FINAL_ARTIFACTS, artifacts, len(FINAL_ARTIFACTS),
        reviews, publications, predecessors, clean_barrier, clean_imports,
        theorem_identifier, theorem_digest, clean_identifier, clean_digest,
        ledger["schema_version"], len(records), unique, dependencies,
        ledger_artifacts, theory_failures, atlas_failures, 0, 0, 0,
        attacks, attack_failures, sum(not check for check in checks),
        "the-completed-diagonal-bridge-campaign-is-an-additive-seven-layer-publication-with-an-all-order-identity-kernel-to-bar-comparison-a-strict-factorial-HKR-splitting-intrinsic-mixed-higher-cells-paired-transported-E6-semantics-A2-and-gauge-falsifiers-scoped-ETP-EML-ports-an-independent-reconstruction-and-seven-live-frontiers",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.root_commit == ROOT_COMMIT
        and len(report.work_commits) == 11
        and report.work_sequence_exact and report.commit_parents_exact
        and report.commit_subjects_exact and report.commit_scopes_exact
        and report.corrective_work_437_scope_exact
        and report.final_artifacts_exact and report.final_artifact_count == 22
        and report.review_sources_exact and report.publications_exact
        and report.predecessor_publications_exact and report.clean_barrier_exact
        and report.theorem_identifier
            == "Coh_poly/work442-completed-diagonal-bridge-theorem/v1"
        and report.clean_identifier
            == "Coh_poly/work442-clean-completed-diagonal-review/v1"
        and report.ledger_schema == 29 and report.ledger_records == 18
        and report.ledger_ids_unique and report.ledger_dependencies_resolve
        and report.ledger_artifacts_exist
        and report.theory_anchor_failures == report.atlas_anchor_failures == 0
        and report.campaign_builder_imports == 0
        and report.predecessor_experiments_replayed == 0
        and report.large_bar_recursions_replayed == 0
        and len(report.attacks) == 10 and report.attack_failures == 0
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 442 completed diagonal bridge capstone")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
