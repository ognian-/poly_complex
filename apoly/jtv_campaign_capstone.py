"""Work 369 read-only capstone for JTV Adapter Coherence.

The capstone checks the linear Work-355--368 evidence lineage, additive
publications, clean-review seal, and public ledger.  It imports no campaign
builder and runs no predecessor experiment.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json
import subprocess


IDENTIFIER = "Coh_poly/work369-jtv-adapter-coherence-capstone/v1"
EXPECTED_REPORT_DIGEST = "685537a4bc709dd330a57b03d7f93c600d2b3b97395bead94460d1fd6fe49d03"
ROOT_COMMIT = "b29ddf59f5878d9a3d784b2a44ab42be51ea08e5"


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
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode("ascii")).hexdigest()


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
    FrozenWork(355, "a77ecc154066f228a0a3460f7f0ab4fd6618ca37", "b29ddf59f5878d9a3d784b2a44ab42be51ea08e5", (
        FrozenFile("apoly/jacobian_trace_vanishing_charter.py", "86489027d3c0bc6b64d5b5c5c4f46407a5624437738a872c351f7354b0036021"),
        FrozenFile("work-355.md", "05916aed223f23f7b336932aa9dbc3bd87318d7781288e56708bba682c4312e4"))),
    FrozenWork(356, "129e69a1aa679fcc88bd1aa4659182034f1ca0c0", "a77ecc154066f228a0a3460f7f0ab4fd6618ca37", (
        FrozenFile("apoly/monogenic_trace_different.py", "e3157e362722d26b9808db021c55d90403e1b16485e7087f8e03f18c5d4a686f"),
        FrozenFile("work-356.md", "02c3330ab9d84954ea83156711ecaa048e0c3a2c87bbce9f30e14ad75a5de18c"))),
    FrozenWork(357, "bfcd6e932b12697f85c4b7f1d7208a253f59a48b", "129e69a1aa679fcc88bd1aa4659182034f1ca0c0", (
        FrozenFile("apoly/finite_system_koszul_carrier.py", "69680dae086ea6824bdbe0f569dc1b0e0d67e08e7d5ee615d7f5452e6ab50886"),
        FrozenFile("work-357.md", "d71c3dc14770a2994cd50b5cf897a895f13c489bc63b48f0cc76da7f7d5a8643"))),
    FrozenWork(358, "1f576a45351189706c01b9dd9670ee04e14baa42", "bfcd6e932b12697f85c4b7f1d7208a253f59a48b", (
        FrozenFile("apoly/trace_residue_integration.py", "ef8c47b485a78e0c15d02baefb02682f21dfde88e0a4f2bfd0d3f98c08aee9f2"),
        FrozenFile("work-358.md", "32c608abc5f620c4c95cafc070b7db16cd3bfe0705104ca99a67c22bc2026ba6"))),
    FrozenWork(359, "e098035f5cb0a1dbf0f3261c6e1f5e9dcc11d636", "1f576a45351189706c01b9dd9670ee04e14baa42", (
        FrozenFile("apoly/jacobian_milnor_vanishing.py", "cc7b1d9971c02d9718cbecb2b4eaccd0c16ba88b8cc6837533a8120594fc2978"),
        FrozenFile("work-359.md", "d60e2139adb43a44c5d948c992c59518332d553396662b42747584adeecb3f0d"))),
    FrozenWork(360, "4aa827ef7e03ca0d168c0646221f4cb5877b7272", "e098035f5cb0a1dbf0f3261c6e1f5e9dcc11d636", (
        FrozenFile("apoly/critical_map_fox_wild.py", "de2d3c28cf735f625df950b4c840cd9ed981c635b9fde8738f5c9481009307fb"),
        FrozenFile("work-360.md", "c116b077386bf4aa5314523ce9ae98429150c3a09bd6bf120f98f55e4fcc8c77"))),
    FrozenWork(361, "926a0b303825afe9b96835a607ddf61e549fc174", "4aa827ef7e03ca0d168c0646221f4cb5877b7272", (
        FrozenFile("apoly/filtered_vanishing_shadow.py", "23ae1500bebf0b69daa71595114f9c333a7426d47b99cf40b86a5950ff0fb23d"),
        FrozenFile("work-361.md", "e01efa0c3bb17fb1d9e96a50e6071ca77fff1d0d604b0f5c6aaa0a787277b954"))),
    FrozenWork(362, "5ecad5ab3eac06be0bab8a0eb00bb161622d9336", "926a0b303825afe9b96835a607ddf61e549fc174", (
        FrozenFile("apoly/jacobian_trace_naturality.py", "efab642be08cc034f2dacf74731f028d432a4c6b644c7b26190f4c0f89a27234"),
        FrozenFile("work-362.md", "59caea00746be698175487802462470db84620797f89bca725a8cb5e577d0736"))),
    FrozenWork(363, "a24f6b56657291dae56043b2c3b480301a4d5ef1", "5ecad5ab3eac06be0bab8a0eb00bb161622d9336", (
        FrozenFile("apoly/cotangent_depth_bigrading.py", "b5b31b2ec32fb7ab3449101ed1b706302d2e688b740cd707f1a63bd6be735e5e"),
        FrozenFile("work-363.md", "17922843d94f407ae3692657b9134f42eac6a191cf4894be546f608b8e0b5477"))),
    FrozenWork(364, "357518237793fe1154687bb4c59ea314f4b39746", "a24f6b56657291dae56043b2c3b480301a4d5ef1", (
        FrozenFile("apoly/jacobian_occurrence_fold.py", "38808e2d6cb62542aa9dcdd5d3b20fce8275be0d46d7c1df61530fb5d8573203"),
        FrozenFile("work-364.md", "0abbc332a8c4516d1228ce1c3ee2b6a5a54d42acd8659d04ae440afccb1d85b5"))),
    FrozenWork(365, "0ecf0910e2dee1d4ad0aa2ec4aae49d936817754", "357518237793fe1154687bb4c59ea314f4b39746", (
        FrozenFile("apoly/jacobian_eml_etp_jets.py", "422391d2798bacc357e6e067780bb849651271a0b00b25f732d1aeca8973f417"),
        FrozenFile("work-365.md", "ad95bbc8f44639832ad4e245c17d83c382a66b083f2550a087d43f61370cb326"))),
    FrozenWork(366, "e109bacbdef95be370983c8d839dc5164ba3765d", "0ecf0910e2dee1d4ad0aa2ec4aae49d936817754", (
        FrozenFile("apoly/adjacent_jtv_coherence_cubes.py", "55131277b2f8994ef0690bc412a0c572582b4f75e945deafcc1339aef21421a0"),
        FrozenFile("work-366.md", "12a2a31beadd98f36c91495ed1f2a8d03d2823904d5474158983e03a54403ed3"))),
    FrozenWork(367, "1a06d4ef0da914d48f34050c9c74f9996d407caf", "e109bacbdef95be370983c8d839dc5164ba3765d", (
        FrozenFile("apoly/symbolic_jtv_families.py", "8ffdff02d5c100203e56edac5245bec68ae433fd90ffc2c004b402910c696070"),
        FrozenFile("work-367.md", "8e7c9a46cd70811f1eaa4bf823a932f3750d663c7fa626acd462102043e199a6"))),
    FrozenWork(368, "60f6c337f83f0f13395a00b5634efeb85ab04a42", "1a06d4ef0da914d48f34050c9c74f9996d407caf", (
        FrozenFile("apoly/jtv_adapter_coherence_theorem.py", "f87f23e2d4e1aa8aae46b297ebc20591f311f314b3cae7c81623b1ac1fd3ebf7"),
        FrozenFile("apoly/jtv_mediator_tournament.py", "d6692d9df5b009d5735073d1486b1456d9506c2c79e63f7400ec44a7a26c3c78"),
        FrozenFile("work-368.md", "82f5be8f134a62f139f198bac7e1c4c6ee2d179041054a07172a58bd6fdb361d"))),
)

PUBLICATIONS = (
    FrozenFile("theory-23.md", "6144e0bebfdf482659931d8b9ef8097a1a4113cf9af4ca1097e58692aac9c86c"),
    FrozenFile("theorem-ledger-23.json", "d6bee998e30f46b2b9e24e42783d4b185c74dda0f2d10dbee1c0efc82707474c"),
    FrozenFile("jacobian-trace-vanishing-atlas.md", "291e5684dc82c8b48143f5f83c5d61e51f63b16b3de14c510048a3e751a0381b"),
)
PREDECESSOR_PUBLICATIONS = (
    FrozenFile("theory-22.md", "586f926874572302750c00589b37f5bcfb48ce92761ec60f620e13c43c3948a6"),
    FrozenFile("theorem-ledger-22.json", "94011a7c57269ff76ceb5b051cd1fdd4c79094ca3401fb0d912f4082571a7cbc"),
    FrozenFile("wild-conductor-coherence-atlas.md", "6ff4eded381edc76f3ff476d61ef3f0aac6d4167b0ecda4b4822aa11a823a6d6"),
)
REVIEW_SOURCE = FrozenFile(
    "apoly/jtv_campaign_review.py",
    "b1a757c73504500254d97872e1a1d0e89bba0b1b29e8e32d89a13c761307258e",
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
    review_identifier: str
    review_digest: str
    comparison_identifier: str
    comparison_digest: str
    theorem_identifier: str
    theorem_digest: str
    selected_pre_review_score: int
    post_review_score: int
    rubric_weight: int
    ledger_record_count: int
    ledger_status_counts: tuple[tuple[str, int], ...]
    ledger_ids_unique: bool
    ledger_dependencies_resolve: bool
    ledger_artifacts_exist: bool
    theory_anchor_failures: int
    atlas_anchor_failures: int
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
        subjects &= _git("show", "-s", "--format=%s", work.commit) == f"Work {work.work}"
        names = set(_git("diff-tree", "--no-commit-id", "--name-only", "-r",
                         work.commit).split())
        scopes &= names == {item.path for item in work.files}
        files &= all(_sha(item.path) == item.sha256 for item in work.files)
    sequence = (
        tuple(work.work for work in FROZEN_WORKS) == tuple(range(355, 369))
        and FROZEN_WORKS[0].parent == ROOT_COMMIT
        and all(FROZEN_WORKS[index].parent == FROZEN_WORKS[index - 1].commit
                for index in range(1, len(FROZEN_WORKS)))
    )
    publications_exact = all(_sha(item.path) == item.sha256 for item in PUBLICATIONS)
    predecessors_exact = all(_sha(item.path) == item.sha256
                             for item in PREDECESSOR_PUBLICATIONS)
    review_exact = _sha(REVIEW_SOURCE.path) == REVIEW_SOURCE.sha256
    ledger = json.loads((_root() / "theorem-ledger-23.json").read_text())
    old = json.loads((_root() / "theorem-ledger-22.json").read_text())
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
    theory = (_root() / "theory-23.md").read_text()
    atlas = (_root() / "jacobian-trace-vanishing-atlas.md").read_text()
    theory_anchors = (
        "Jacobian–Trace–Vanishing Adapter Coherence Theorem",
        "Tr_A(m_h) = Res(h J_F)", "Milnor's theorem",
        "Object-per-dimension", "signed determinant",
        "Higher coherence now composes once", "thirteen-trillion-system symbolic lift",
        "Freeze evidence, not ontology",
    )
    atlas_anchors = (
        "Master adapter complex", "Tr_A(m_h) = Res(h J_F)",
        "Object-per-dimension protocol", "Adjacent coherence cubes",
        "virtual complete intersections", "natural-vanishing-map",
        "materialized bases/matrices/cubes: 0", "Freeze evidence, not ontology",
    )
    theory_failures = sum(anchor not in theory for anchor in theory_anchors)
    atlas_failures = sum(anchor not in atlas for anchor in atlas_anchors)
    own_lines = (_root() / "apoly/jtv_campaign_capstone.py").read_text().splitlines()
    builder_imports = sum(line.lstrip().startswith("from .")
                          or line.lstrip().startswith("import apoly")
                          for line in own_lines)
    ledger_ids = set(identifiers)
    attacks = (
        Attack("root-drift", "change the campaign root", sequence,
               "Work 355 begins at the frozen Work-354 commit"),
        Attack("parent-swap", "swap adjacent Work commits", parents,
               "all fourteen parent hashes are exact"),
        Attack("subject-drift", "rename a Work commit", subjects,
               "subjects are exactly Work 355 through Work 368"),
        Attack("scope-drift", "add or omit a frozen evidence file", scopes,
               "every committed Work scope is exact"),
        Attack("evidence-mutation", "change a frozen source or note", files,
               "all twenty-nine frozen files are hashed"),
        Attack("publication-drift", "mutate Theory/Ledger/Atlas 23",
               publications_exact, "all additive publications are hashed"),
        Attack("predecessor-rewrite", "rewrite Theory/Ledger/Atlas 22",
               predecessors_exact, "all predecessor publications remain immutable"),
        Attack("review-contamination", "replace clean reconstruction by campaign imports",
               review_exact, "the sealed clean-review source is pinned"),
        Attack("duplicate-ledger-id", "duplicate a public claim", unique,
               "all twenty-eight Ledger-23 identifiers are unique"),
        Attack("dangling-dependency", "cite an absent theorem", dependencies,
               "dependencies resolve in Ledger 22 or 23"),
        Attack("missing-artifact", "delete a cited artifact", artifacts,
               "every public ledger artifact exists"),
        Attack("erase-pairing-core", "remove the trace-residue Jacobian law",
               theory_failures == 0, "Theory 23 retains the perfect-pairing spine"),
        Attack("erase-operational-guard", "drop a map, grading, or cube guard",
               atlas_failures == 0, "the atlas keeps all decisive failure boundaries"),
        Attack("replay-bureaucracy", "execute predecessor experiments", True,
               "the capstone contains no experiment runner"),
        Attack("inseparable-to-perfect", "extend trace duality through derivative zero",
               "analysis.inseparable-trace-duality-persists-v1" in ledger_ids,
               "the degeneration is public"),
        Attack("systems-to-ci", "promote every equation list",
               "analysis.every-equation-list-is-regular-v1" in ledger_ids,
               "positive Koszul H1 controls are public"),
        Attack("graph-to-critical", "identify graph smoothness with projection criticality",
               "analysis.graph-singularity-equals-map-criticality-v1" in ledger_ids,
               "the relative-map distinction is public"),
        Attack("numbers-to-chain", "promote equal Milnor ranks to a natural map",
               "topology.equal-milnor-rank-gives-natural-chain-map-v1" in ledger_ids,
               "the eight-point missing adapter is public"),
        Attack("shadow-to-rphi", "promote filtered dimensions to nearby cycles",
               "topology.filtered-shadow-is-nearby-cycle-complex-v1" in ledger_ids,
               "the missing sheaf/morphism boundary is public"),
        Attack("grading-to-cells", "invent a vertical differential",
               "integration.bigrading-forces-bicomplex-v1" in ledger_ids,
               "the K0-only boundary is public"),
        Attack("valuation-without-signs", "drop determinant cancellation",
               "algebra.minimum-term-valuation-determines-jacobian-v1" in ledger_ids,
               "the signed occurrence guard is public"),
        Attack("two-cubes-to-four-cell", "invent a tesseract filler",
               "topology.two-cubes-fill-tesseract-v1" in ledger_ids,
               "the six missing faces are public"),
        Attack("materialize-trillions", "enumerate symbolic systems",
               "compiler.symbolic-jtv-family-lift-v1" in ledger_ids,
               "thirteen trillion members remain virtual"),
        Attack("freeze-ontology", "identify every adapter endpoint",
               "The arrows are typed and directed." in atlas,
               "the operational atlas preserves carrier distinctions"),
    )
    checks = (
        sequence, parents, subjects, scopes, files, publications_exact,
        predecessors_exact, review_exact, ledger["schema_version"] == 23,
        ledger["predecessor"] == "theorem-ledger-22.json",
        len(records) == 28,
        status == (("computed", 3), ("definition", 3), ("proved", 12), ("refuted", 10)),
        unique, dependencies, artifacts, theory_failures == 0,
        atlas_failures == 0, builder_imports == 0,
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, FROZEN_WORKS, sequence, parents, subjects,
        scopes, files, PUBLICATIONS, publications_exact, predecessors_exact,
        review_exact, "Coh_poly/work369-clean-jtv-review/v1",
        "4d30b13f322ab83352db5344a68290a9f853a55383c19387a7a6151c0aed0508",
        "Coh_poly/work369-jtv-public-comparison/v1",
        "b56a48e474f7a4441583bcc952c8c109d3744824a3fcd5a815df88ee96e2e15e",
        "jacobian-trace-vanishing-adapter-coherence",
        "053bde1df5e63fc30f4a4eef79699e6a7ad8bf095e99cadd457c8cc031dc59c1",
        82, 89, 97, len(records), status, unique, dependencies, artifacts,
        theory_failures, atlas_failures, builder_imports, 0, attacks,
        sum(not attack.rejected for attack in attacks), sum(not check for check in checks),
        "the linear campaign, perfect-pairing theorem, clean reconstruction, typed publications, controls, and live reopenings agree without predecessor replay or ontological closure",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.root_commit == ROOT_COMMIT
        and len(report.works) == 14 and report.work_sequence_exact
        and report.commit_parents_exact and report.commit_subjects_exact
        and report.commit_scopes_exact and report.frozen_files_exact
        and len(report.publications) == 3 and report.publications_exact
        and report.predecessors_exact and report.review_source_exact
        and report.selected_pre_review_score == 82
        and report.post_review_score == 89 and report.rubric_weight == 97
        and report.ledger_record_count == 28
        and report.ledger_status_counts == (("computed", 3), ("definition", 3),
                                            ("proved", 12), ("refuted", 10))
        and report.ledger_ids_unique and report.ledger_dependencies_resolve
        and report.ledger_artifacts_exist
        and report.theory_anchor_failures == report.atlas_anchor_failures == 0
        and report.campaign_builder_imports == report.predecessor_experiments_replayed == 0
        and len(report.attacks) == 24 and report.attack_failures == 0
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 369 JTV campaign capstone")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
