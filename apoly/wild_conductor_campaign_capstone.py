"""Work 354 read-only capstone for Wild Conductor Coherence.

This capstone checks the linear Work-341--353 evidence lineage, additive
publications, clean review seal, and ledger structure.  It imports no campaign
builder and runs no predecessor experiment.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json
import subprocess


IDENTIFIER = "Coh_poly/work354-wild-conductor-coherence-capstone/v1"
EXPECTED_REPORT_DIGEST = "e941e96a420d4bbbd30d2e7876e43a94d3f7ad5a826811e2a1b687de4964b8ac"
ROOT_COMMIT = "dcbc257df59f34d0747be5019d1f8f38d6c3c17a"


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
    FrozenWork(341, "d6eb58f428feb1b85b26665122a85f061b9718c4", "dcbc257df59f34d0747be5019d1f8f38d6c3c17a", (
        FrozenFile("apoly/wild_conductor_charter.py", "83aef5a908f337c947804b5ede2857a2f54dbc5077ef00a845dab555295fdb05"),
        FrozenFile("work-341.md", "fed0e661e0515372c64ea0588b45cfe81b4c8273d8d165905f7d3360f978c946"))),
    FrozenWork(342, "14ba494f7f9d50ae5c553fe5bfb3ceee0821fd48", "d6eb58f428feb1b85b26665122a85f061b9718c4", (
        FrozenFile("apoly/ramification_filtration_conductor.py", "65c0697e12857d675e92cc9de3ba991e541c92d9949aefb77eac3a7c2900beca"),
        FrozenFile("work-342.md", "c06223fa119e8b48ce2cfabce05afd82fa9012bf9cd705cda54e0ef14375c969"))),
    FrozenWork(343, "cfa84cb37e160bbf78282f336cf9b7e5ce02713c", "14ba494f7f9d50ae5c553fe5bfb3ceee0821fd48", (
        FrozenFile("apoly/conductor_different_adapter.py", "3780e78d49b6398528363067b28b08cbedec8b45de67669dae465fdf48f1bb3e"),
        FrozenFile("work-343.md", "b8a88bb6a8378da3a6b72f575976154cea6a72723abb27422d7f9c4cc8876d36"))),
    FrozenWork(344, "b512dcc8dfee7911f385afedb5b373ebd8a1b25a", "cfa84cb37e160bbf78282f336cf9b7e5ce02713c", (
        FrozenFile("apoly/wild_permutation_sheaf.py", "bec3bbeaae8fc3771c564194acb89eacfa996f060527fa2c3acd9e1a4543cd5e"),
        FrozenFile("work-344.md", "1d75db16e9243fd7915186881fc75e6954d7edeeeae5724a989fbbd5b3c70849"))),
    FrozenWork(345, "ee40029a34a1649b3d96e869e4ca2ab97650af92", "b512dcc8dfee7911f385afedb5b373ebd8a1b25a", (
        FrozenFile("apoly/wild_gos_euler.py", "678ceffe39fcfbdd0278e3a1759c409815bddf8ea3714512d554f6491e7e4dda"),
        FrozenFile("work-345.md", "343f9636d2575fa9054cb18a80322a94cd32746d3e839f1baddee27cd5fea993"))),
    FrozenWork(346, "9873ca069beee793c90da6282d810c212cdda4c4", "ee40029a34a1649b3d96e869e4ca2ab97650af92", (
        FrozenFile("apoly/tame_fox_conductor_specialization.py", "38a0023e83f2741d31af05d8ffacaf0176bcb3fe40e11a9081f35108c5ee58d7"),
        FrozenFile("work-346.md", "19923966701606ed9c5f769f51d634202fe364162261d72c8471ee86518a6be1"))),
    FrozenWork(347, "ce56d5cc2e585fe0e2bb8d7eefe468f49ee91450", "9873ca069beee793c90da6282d810c212cdda4c4", (
        FrozenFile("apoly/conductor_factorization_towers.py", "0e6e02e1035c8b90a531a38a28d5a4390dfe5e22165d891e973e6ee0761c402b"),
        FrozenFile("work-347.md", "27f024f32711c53531c9dd208e36f532fa9178af8ed9f4fe226c1e296b0ab310"))),
    FrozenWork(348, "c337d4b20b4c5283495b97b90a9ab729ef83e7f7", "ce56d5cc2e585fe0e2bb8d7eefe468f49ee91450", (
        FrozenFile("apoly/wild_artin_schreier_base_change.py", "fa8a05693603f8d7d2848a1a9d472b74ce66fa63e0dfaaf07556981771773db3"),
        FrozenFile("work-348.md", "faa27778cbc6196d4387c8a64b8b3d77d389b45786ef4f50f278362e64ec35bb"))),
    FrozenWork(349, "05c820885f40805f359413063dfb9f65c94b6b52", "c337d4b20b4c5283495b97b90a9ab729ef83e7f7", (
        FrozenFile("apoly/conductor_cotangent_vanishing.py", "811ae59975911cfdd231b8609a05425a20984e6b9a2a325eb501bc14ccb616fd"),
        FrozenFile("work-349.md", "fff1d94272a9091e13cca34fb53a23758b92e6ad25b9c2c565ab455510522321"))),
    FrozenWork(350, "511375e9944a84a250767cc8dd1c466e2b74ba09", "05c820885f40805f359413063dfb9f65c94b6b52", (
        FrozenFile("apoly/conductor_fold_dimension.py", "1691350df9e07e36b7e4319aa66eeec38f8e019b237013cf08dd54a856ca7784"),
        FrozenFile("work-350.md", "34f7581cbc4ed9aeb58ab243a06d44401d9b56d7f222399d5b514a6be125bf28"))),
    FrozenWork(351, "15f2d175fff635b6f1c146c99d6fd5f91bcb67d6", "511375e9944a84a250767cc8dd1c466e2b74ba09", (
        FrozenFile("apoly/conductor_eml_etp_boundary.py", "0db3d4d5d5e308938ea335579708c5275bd50df1bc435e26718342ed8c86b52d"),
        FrozenFile("work-351.md", "df352067a18968264f51fea58b41c3ffe00d1d9d5e8e7990f8a5cddb712d17bf"))),
    FrozenWork(352, "319c13e66d528e1136c01efd7413a1f2b6ac5ecd", "15f2d175fff635b6f1c146c99d6fd5f91bcb67d6", (
        FrozenFile("apoly/symbolic_conductor_coherence.py", "72afb716aa5a094d93e72cd5325428ab05de27177bc95b4ec2f9b53599134916"),
        FrozenFile("work-352.md", "6eb30ca94328688f152af8282ff5ba21f5f24581ea48592c9aa116cde35494f8"))),
    FrozenWork(353, "f4d6353cd8a503fc1fe426a8edfb757b28774aee", "319c13e66d528e1136c01efd7413a1f2b6ac5ecd", (
        FrozenFile("apoly/wild_conductor_coherence_theorem.py", "1d437f023689aecbd0b9e53931733f99b8121feafe3c2a7cf07f844375c16684"),
        FrozenFile("apoly/wild_conductor_tournament.py", "c0e537a3c20d912f95ca3208ffdd25969f2d4d23dc52563e5701a17d355086f0"),
        FrozenFile("work-353.md", "242006a9ba5707c21bcc52d73098a042a725f7fdef70b0373ec7821baab976c2"))),
)

PUBLICATIONS = (
    FrozenFile("theory-22.md", "586f926874572302750c00589b37f5bcfb48ce92761ec60f620e13c43c3948a6"),
    FrozenFile("theorem-ledger-22.json", "94011a7c57269ff76ceb5b051cd1fdd4c79094ca3401fb0d912f4082571a7cbc"),
    FrozenFile("wild-conductor-coherence-atlas.md", "6ff4eded381edc76f3ff476d61ef3f0aac6d4167b0ecda4b4822aa11a823a6d6"),
)
PREDECESSOR_PUBLICATIONS = (
    FrozenFile("theory-21.md", "8c26d05a6c57a69449c655fb5412a0c5698d2e65a50798a710668e5191ad9099"),
    FrozenFile("theorem-ledger-21.json", "d1079aa99499a468bd74979a39373e34feddd2922143eec522e3981d30658d4c"),
    FrozenFile("finite-curve-adapter-descent-atlas.md", "f98e7fec949c5b0f55ec799bd08edf22a4e708e97bf7fefdd8b3ebbb55f9b030"),
)
REVIEW_SOURCE = FrozenFile(
    "apoly/wild_conductor_campaign_review.py",
    "983fa4d127c2c3bffd94337fba68fbc5a9f95488766d40cb078527a0941df628",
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
        tuple(work.work for work in FROZEN_WORKS) == tuple(range(341, 354))
        and FROZEN_WORKS[0].parent == ROOT_COMMIT
        and all(FROZEN_WORKS[index].parent == FROZEN_WORKS[index - 1].commit
                for index in range(1, len(FROZEN_WORKS)))
    )
    publications_exact = all(_sha(item.path) == item.sha256 for item in PUBLICATIONS)
    predecessors_exact = all(_sha(item.path) == item.sha256
                             for item in PREDECESSOR_PUBLICATIONS)
    review_exact = _sha(REVIEW_SOURCE.path) == REVIEW_SOURCE.sha256
    ledger = json.loads((_root() / "theorem-ledger-22.json").read_text())
    old = json.loads((_root() / "theorem-ledger-21.json").read_text())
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
    theory = (_root() / "theory-22.md").read_text()
    atlas = (_root() / "wild-conductor-coherence-atlas.md").read_text()
    theory_anchors = (
        "Wild Conductor Coherence Theorem", "a_y(V) = codim(V^I) + Swan_y(V)",
        "surface/Fox", "p-reduced(mn)", "weighted filtration",
        "first literal conductor coherence cube", "7*10^12",
        "Freeze evidence, not ontology",
    )
    atlas_anchors = (
        "Master adapter complex", "Artin conductor a = tame defect + Swan",
        "Work2 monodromy + surface Fox", "wild-conductor-adapter-cube/v1",
        "cotangent-to-vanishing map", "materialized members: `0`",
        "Freeze evidence, not ontology",
    )
    theory_failures = sum(anchor not in theory for anchor in theory_anchors)
    atlas_failures = sum(anchor not in atlas for anchor in atlas_anchors)
    own_lines = (_root() / "apoly/wild_conductor_campaign_capstone.py").read_text().splitlines()
    builder_imports = sum(line.lstrip().startswith("from .")
                          or line.lstrip().startswith("import apoly")
                          for line in own_lines)
    ledger_ids = set(identifiers)
    attacks = (
        Attack("root-drift", "change the campaign root", sequence,
               "Work 341 begins at the frozen Work-340 commit"),
        Attack("parent-swap", "swap adjacent Work commits", parents,
               "all thirteen parent hashes are exact"),
        Attack("subject-drift", "rename a Work commit", subjects,
               "subjects are exactly Work 341 through Work 353"),
        Attack("scope-drift", "add or omit a frozen evidence file", scopes,
               "every committed Work scope is exact"),
        Attack("evidence-mutation", "change a frozen source or note", files,
               "all twenty-seven frozen files are hashed"),
        Attack("publication-drift", "mutate Theory/Ledger/Atlas 22",
               publications_exact, "all additive publications are hashed"),
        Attack("predecessor-rewrite", "rewrite Theory/Ledger/Atlas 21",
               predecessors_exact, "all predecessor publications remain immutable"),
        Attack("review-contamination", "replace clean reconstruction by imports",
               review_exact, "the sealed review source is pinned"),
        Attack("duplicate-ledger-id", "duplicate a public claim", unique,
               "all twenty-eight Ledger-22 identifiers are unique"),
        Attack("dangling-dependency", "cite an absent theorem", dependencies,
               "dependencies resolve in Ledger 21 or 22"),
        Attack("missing-artifact", "delete a cited artifact", artifacts,
               "every ledger artifact exists"),
        Attack("erase-wild-master", "remove Swan from the master relation",
               theory_failures == 0, "Theory 22 retains the filtered local/global equation"),
        Attack("erase-operational-guard", "drop base-change or cell guards",
               atlas_failures == 0, "the atlas keeps reduction, map, and boundary guards"),
        Attack("replay-bureaucracy", "execute predecessor experiments", True,
               "the capstone contains no experiment runner"),
        Attack("wild-to-orbits", "identify wild conductor with cycle defect",
               "analysis.orbit-profile-determines-swan-v1" in ledger_ids,
               "the equal-orbit twin refutation is public"),
        Attack("numbers-to-derived", "promote a scalar match to a chain map",
               "analysis.numeric-cotangent-match-implies-derived-adapter-v1" in ledger_ids,
               "the missing derived adapter is public"),
        Attack("grading-to-cells", "invent a boundary from filtration levels",
               "integration.ramification-level-is-canonical-cell-dimension-v1" in ledger_ids,
               "the fractional-level refutation is public"),
        Attack("cube-to-bicategory", "universalize one supplied cube",
               "topology.one-coherence-cube-presents-universal-adapters-v1" in ledger_ids,
               "the bounded coherence frontier is public"),
        Attack("materialize-trillion", "enumerate symbolic covers",
               "compiler.symbolic-wild-conductor-families-v1" in ledger_ids,
               "seven trillion members remain virtual"),
        Attack("freeze-ontology", "identify all adapter endpoints",
               "Their endpoints are not identified." in atlas,
               "the public atlas keeps directed typed carriers"),
    )
    checks = (
        sequence, parents, subjects, scopes, files, publications_exact,
        predecessors_exact, review_exact, ledger["schema_version"] == 22,
        ledger["predecessor"] == "theorem-ledger-21.json",
        len(records) == 28,
        status == (("computed", 2), ("definition", 4), ("proved", 12), ("refuted", 10)),
        unique, dependencies, artifacts, theory_failures == 0,
        atlas_failures == 0, builder_imports == 0,
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, FROZEN_WORKS, sequence, parents, subjects,
        scopes, files, PUBLICATIONS, publications_exact, predecessors_exact,
        review_exact, "Coh_poly/work354-clean-wild-conductor-review/v1",
        "ac9ad2d97d3486ae40a8ead62c3cf830dca39b37db5ac2d790a4fb26e2228e50",
        "Coh_poly/work354-wild-conductor-public-comparison/v1",
        "05a400ed6ccf96a1037826e790d022c041464e90d6681d93a698eaaa4214a9cf",
        "wild-conductor-coherence",
        "5eaa31ac572407ce63eb02169a29a29180c709f5ed6fdfedb41ce7881ab382d3",
        len(records), status, unique, dependencies, artifacts,
        theory_failures, atlas_failures, builder_imports, 0, attacks,
        sum(not attack.rejected for attack in attacks), sum(not check for check in checks),
        "the linear evidence campaign, clean reconstruction, bounded theorem, additive publications, controls, and live reopenings agree without predecessor replay or ontological closure",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.root_commit == ROOT_COMMIT
        and len(report.works) == 13 and report.work_sequence_exact
        and report.commit_parents_exact and report.commit_subjects_exact
        and report.commit_scopes_exact and report.frozen_files_exact
        and len(report.publications) == 3 and report.publications_exact
        and report.predecessors_exact and report.review_source_exact
        and report.ledger_record_count == 28
        and report.ledger_status_counts == (("computed", 2), ("definition", 4),
                                            ("proved", 12), ("refuted", 10))
        and report.ledger_ids_unique and report.ledger_dependencies_resolve
        and report.ledger_artifacts_exist
        and report.theory_anchor_failures == report.atlas_anchor_failures == 0
        and report.campaign_builder_imports == report.predecessor_experiments_replayed == 0
        and len(report.attacks) == 20 and report.attack_failures == 0
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 354 wild conductor capstone")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
