"""Work 565: read-only capstone for Theory/Ledger/Atlas 39.

The capstone hashes committed campaign artifacts and current publications,
checks the Work 552--564 commit lineage, and parses sealed JSON.  It imports
and executes no campaign module, builder, search, or clean-room implementation.
"""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import subprocess


IDENTIFIER = "Coh_poly/work565-reflective-discovery-capstone/v1"
EXPECTED_REPORT_DIGEST = "af1fc3bf0df996565dd53a0092e5d6cc643ef2c8236759eec30111284df3d3ae"
ROOT_COMMIT = "68d7b8fbf58e2bb5c09dbe6443e9acd64fe44799"


def _root():
    return Path(__file__).resolve().parents[1]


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
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _sha(relative):
    return hashlib.sha256((_root() / relative).read_bytes()).hexdigest()


def _git(*args):
    return subprocess.run(("git",) + args, cwd=_root(), check=True,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          text=True).stdout.strip()


@dataclass(frozen=True, slots=True)
class WorkCommit:
    work: int
    commit: str
    parent: str
    files: tuple[str, ...]


WORK_COMMITS = (
    WorkCommit(552, "bd6710303905ef69bffe2df54bc0db91509abda6", "1baf1ac7d87d4d741e3d01373d5a42fd151deda5", ("apoly/reflective_typed_complex_charter.py", "work-552.md")),
    WorkCommit(553, "9cdbeb00dc3978f80000f7f35b0958115725f458", "bd6710303905ef69bffe2df54bc0db91509abda6", ("apoly/reflective_complex_format.py", "work-553.md")),
    WorkCommit(554, "7f4cc51766e907e24ac5792519a50b723e7ac2a5", "9cdbeb00dc3978f80000f7f35b0958115725f458", ("apoly/reflective_forest_proof_complex.py", "evidence/reflective-forest-proof-complex-r1.json", "work-554.md")),
    WorkCommit(555, "b07a5e09e474dd70fa50ee83511f4e06e2ae1ce1", "7f4cc51766e907e24ac5792519a50b723e7ac2a5", ("apoly/reflective_resolution_proof_complex.py", "evidence/reflective-resolution-proof-complex-r1.json", "work-555.md")),
    WorkCommit(556, "0266ed75ef1cdb9702ecd57b44f41af1831f9ea9", "b07a5e09e474dd70fa50ee83511f4e06e2ae1ce1", ("apoly/bounded_laurent_matrix_census.py", "evidence/bounded-laurent-matrix-census-v1.json", "work-556.md")),
    WorkCommit(557, "c16789589552178cefcae3e79e5d69ee8f2a4152", "0266ed75ef1cdb9702ecd57b44f41af1831f9ea9", ("apoly/laurent_collision_tournament.py", "evidence/laurent-collision-tournament-v1.json", "work-557.md")),
    WorkCommit(558, "ebb4ff244ae655d008520e5c0a851ebf8d31bee3", "c16789589552178cefcae3e79e5d69ee8f2a4152", ("apoly/prime_switched_tangent_theorem.py", "evidence/prime-switched-tangent-theorem-v1.json", "work-558.md")),
    WorkCommit(559, "f165bd9d9192df91592edc0e6becf86ce18fa003", "ebb4ff244ae655d008520e5c0a851ebf8d31bee3", ("apoly/infinitesimal_lineage_adapter.py", "evidence/infinitesimal-lineage-adapter-v1.json", "work-559.md")),
    WorkCommit(560, "c4e9bff67e0e8eb77f2a401734639cf9080187ea", "f165bd9d9192df91592edc0e6becf86ce18fa003", ("apoly/reflective_discovery_feedback.py", "evidence/reflective-discovery-feedback-r2.json", "work-560.md")),
    WorkCommit(561, "40c5de020a13461cf2bdacc9c01ab193cac2c947", "c4e9bff67e0e8eb77f2a401734639cf9080187ea", ("apoly/reflective_lineage_intersection.py", "evidence/reflective-lineage-intersection-v1.json", "work-561.md")),
    WorkCommit(562, "813ff413aa05e6ac6360f7f9682e5d97bad4f78a", "40c5de020a13461cf2bdacc9c01ab193cac2c947", ("apoly/reflective_discovery_theorem.py", "evidence/reflective-discovery-theorem-v1.json", "work-562.md")),
    WorkCommit(563, "5ca7b48b5936c92a4144fdb7270fb0043b24eefa", "813ff413aa05e6ac6360f7f9682e5d97bad4f78a", ("apoly/reflective_discovery_attacks.py", "evidence/reflective-discovery-attacks-v1.json", "work-563.md")),
    WorkCommit(564, "68d7b8fbf58e2bb5c09dbe6443e9acd64fe44799", "5ca7b48b5936c92a4144fdb7270fb0043b24eefa", ("apoly/reflective_discovery_cleanroom.py", "evidence/reflective-discovery-cleanroom-v1.json", "work-564.md")),
)


FROZEN_ARTIFACTS = (
    ("work-552.md", "f73574079cb2ece0c798d60483ff0f8ee6013cc54abe6e9f4825866a1585ddcb"),
    ("apoly/reflective_typed_complex_charter.py", "ccf02ede9ca78ca67534e017271b3d0516a974d72051b47b4f512ae190e8f897"),
    ("work-553.md", "f1b4b60148cc1fb6c0365c991c5d6a5871e73daff138f0d8c29965da48898a2f"),
    ("apoly/reflective_complex_format.py", "94b00740d5457eaeaed38467bc41846b1d080326c5840c4a4a9bd25152cc3956"),
    ("work-554.md", "43c3ec098edd9a6e6f8404da6924e803b1aa5e6cc18640990f4f980dd60bcfc8"),
    ("apoly/reflective_forest_proof_complex.py", "7080a04bb57183f46a2d4121120e13253905bbc5ac74366e46b9a0adc3f5c0ec"),
    ("evidence/reflective-forest-proof-complex-r1.json", "2193019940e5b38311f6b51dbacc1c1ed4836f4286ed832699e1543950ea2c36"),
    ("work-555.md", "0f249545cd0b98fbf4c78b70dca04f21c6692ba6ab603cdae2e50c006a56bbb1"),
    ("apoly/reflective_resolution_proof_complex.py", "b783f7d91ac1ebcc205df4975bde4b5e2d0357faacbe89b526b974cea207f978"),
    ("evidence/reflective-resolution-proof-complex-r1.json", "fe944aac45ec8242145ae0e80e5bd9c83d77f650573fba5ba6a1e7177c02cd25"),
    ("work-556.md", "70802af0c978941ec2c030b96aadb1bb1ab106db05df064f9467d18dca38f796"),
    ("apoly/bounded_laurent_matrix_census.py", "0ccb18326f8b8d6a15ed013473b0b085ef3d351c8004e1e84cec12765c40d7e2"),
    ("evidence/bounded-laurent-matrix-census-v1.json", "e5718eef9645c81de4ecace9c6d46858dc7bfbebedaaaf30466eda8e75cfb540"),
    ("work-557.md", "b0f76622c102ed0e5c96244993c4fbbcbaa1c299f56a3c5ce43d29a794789995"),
    ("apoly/laurent_collision_tournament.py", "e0be42808f9729113b0d77fbf8e7e445b7cfc0926478afe324c55e7d257969fc"),
    ("evidence/laurent-collision-tournament-v1.json", "150f9dc02974693176510f4534e1ba324a9b04367c57ef3b9d9b76013c15df47"),
    ("work-558.md", "7384d24a5e3c7bbd14e61dde659a0ef67f37497f4fe9f663de3f466e68aaa724"),
    ("apoly/prime_switched_tangent_theorem.py", "fddaf6e0992968f5d62b387927de06118df0211c184767c7fbb66070ccf5174b"),
    ("evidence/prime-switched-tangent-theorem-v1.json", "44173e5bd198be22217d8c5672b69cb6031301637dc6a170099998d5105d7266"),
    ("work-559.md", "5927f8fb476beb262718673a3a67d90f75a669deb1ede63a6c37ef0197ed84db"),
    ("apoly/infinitesimal_lineage_adapter.py", "2446b3592ba02032f90dfa005a7917256c475c414f93745f29a6cd2108a131d2"),
    ("evidence/infinitesimal-lineage-adapter-v1.json", "15fab4fd7c1c3dcefb82c240f59b2d030d47baf0771807e3542ce7351ce2b2f8"),
    ("work-560.md", "b2da05b7f7b0e71baa6af9dcda2b884af7303a266a18e01a41e0896638c88c54"),
    ("apoly/reflective_discovery_feedback.py", "a5681cb0f4b74a2eb734114d3ca3943d5abe41079fbef9fb3dba649b1f54755d"),
    ("evidence/reflective-discovery-feedback-r2.json", "ef767dad283bd04e0347c69c65da44d68aa8f088ff98ffa696f68d044dbfdff4"),
    ("work-561.md", "566cf9166e8a9f52b374a377298b3cf5522fef34093d69b9b5180ee29f46ae51"),
    ("apoly/reflective_lineage_intersection.py", "19013e884b9222ce156c229e43a01a2c93836d7a02d9f60e4da5457b09723336"),
    ("evidence/reflective-lineage-intersection-v1.json", "2aa075267868a6f94925bb2e2efc852392b19b67d81299f794fc12dc17ab5621"),
    ("work-562.md", "653d3db0bb75797b67a4847f390d525061ac3b3db5c69f9b45a65076d1794d60"),
    ("apoly/reflective_discovery_theorem.py", "c68c9474f6399f39d346a0aaf480802aff82ab9e6ea2910158dad306e0aa6d1a"),
    ("evidence/reflective-discovery-theorem-v1.json", "89b1800fae7f6d99d7c79937fbaceeaef6c376dd83d6250aa9afbf4c9735edf0"),
    ("work-563.md", "b7ac60b07e92d9742301b22bfdc99a664d5317d3b950ba253930c6976f6c32f0"),
    ("apoly/reflective_discovery_attacks.py", "0431f6f48569c4857ce5ba84f68eac8caeb86597ae53462537d7e6c0a2a90048"),
    ("evidence/reflective-discovery-attacks-v1.json", "9c41e07b39c23b17f9991420ac8c74831edb55c8ef54417da5dc496faa64be99"),
    ("work-564.md", "295f97abf0818c44cd1bded7512b1affcdc97edb21da9430bf06596ba7cfb0ff"),
    ("apoly/reflective_discovery_cleanroom.py", "95676f5a157388ce287f9ac60c05552ee2572f05e088300658ad383e171073de"),
    ("evidence/reflective-discovery-cleanroom-v1.json", "04e1635daa68b5e7e7623931c7d238fccdcc816ed228731bd4ed38a8b86f7e78"),
)


PUBLICATIONS = (
    ("theory-39.md", "18968506eed2fe1cce79fcd146ed5efe29e2f9a452bd0337033bb1f78a99ab4c"),
    ("theorem-ledger-39.json", "7ae64f9870994312d5beaa8d3ea8ce4bca5a190db213af5e96cb34557b755049"),
    ("reflective-discovery-atlas.md", "5081aade0a7545dbf08dfe71ddb856fe478f9aab9d42268a9ce0aefc4657e111"),
)
LIVING_DOCUMENTS = (
    ("typed-complex.md", "74d1ef06f97fbaf50dc49c8ec6b989a74a41750356f2425e637ee757b8028dfd"),
    ("operation-fold-geometry.md", "221ca725000217089ffe87d0521785c366af69113fc26b912816d3dbba98e38b"),
)
SYNTHESIS = (("work-565.md", "1dc01a3363aa61ab8eb9bf81982f5910f81745454aa8eb588c8efce4ac84f53f"),)
PREDECESSOR_PUBLICATIONS = (
    ("theory-38.md", "3927f53d73b9857c0875170a4415584ed2662597af52173b4711484cf3a6788b"),
    ("theorem-ledger-38.json", "75721c360ff7d58b87fa199e1cb4a7ae3c2a64a68809e161f381c7a14f2afed5"),
    ("presentation-matrix-resolution-atlas.md", "85a634bf630588f46c5393f662e014f48835f86b1f4e9419a9a0f99fb2b3da8d"),
)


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
    ledger = json.loads((_root() / "theorem-ledger-39.json").read_text())
    rows = ledger["records"]
    identifiers = [row["id"] for row in rows]
    seen = set()
    dependencies = artifacts = True
    for row in rows:
        dependencies &= all(dependency.startswith("T38.") or dependency in seen
                            for dependency in row["dependencies"])
        artifacts &= all((_root() / path).exists() for path in row["artifacts"])
        seen.add(row["id"])
    return len(rows), len(identifiers) == len(set(identifiers)), dependencies, artifacts


def _stdlib_only(relative):
    allowed = {"__future__", "ast", "dataclasses", "hashlib", "json",
               "pathlib", "subprocess"}
    tree = ast.parse((_root() / relative).read_text())
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported.add(node.module.split(".")[0])
    return imported <= allowed


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    work_sequence_exact: bool
    commit_parents_exact: bool
    commit_subjects_exact: bool
    commit_scopes_exact: bool
    frozen_artifact_count: int
    frozen_artifacts_exact: bool
    publication_count: int
    publications_exact: bool
    living_documents_exact: bool
    synthesis_exact: bool
    predecessor_publications_unchanged: bool
    ledger_record_count: int
    ledger_ids_unique: bool
    ledger_dependencies_resolved: bool
    ledger_artifacts_exist: bool
    theory_anchors_present: bool
    atlas_anchors_present: bool
    living_anchors_present: bool
    promoted_theorem_parts: int
    attacks: int
    attack_categories: int
    census_raw_matrices: int
    census_quotient_classes: int
    eligible_candidates: int
    cleanroom_checks: int
    cleanroom_failures: int
    lineage_adapters: int
    nonreflections: int
    r2_comparison_cells: int
    r2_trusted_roots: int
    unseeded_pair: bool
    distinct_prime_family: bool
    observer_relative_coherence: bool
    r1_r2_feedback: bool
    higher_jet_reopening: bool
    squarefree_block_reopening: bool
    Gamma_computed: bool
    self_hosting_claimed: bool
    self_certification_claimed: bool
    common_ontology_claimed: bool
    component_v5_completed: bool
    campaign_modules_imported: int
    builders_executed: int
    cleanroom_standard_library_only: bool
    capstone_standard_library_only: bool
    permanent_dead_ends: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    parents, subjects, scopes = _commit_checks()
    ledger_count, ledger_unique, dependencies, artifacts = _ledger_checks()
    theorem = json.loads((_root() / "evidence/reflective-discovery-theorem-v1.json").read_text())
    attacks = json.loads((_root() / "evidence/reflective-discovery-attacks-v1.json").read_text())
    census = json.loads((_root() / "evidence/bounded-laurent-matrix-census-v1.json").read_text())
    tournament = json.loads((_root() / "evidence/laurent-collision-tournament-v1.json").read_text())
    clean = json.loads((_root() / "evidence/reflective-discovery-cleanroom-v1.json").read_text())
    intersection = json.loads((_root() / "evidence/reflective-lineage-intersection-v1.json").read_text())
    feedback = json.loads((_root() / "evidence/reflective-discovery-feedback-r2.json").read_text())
    family = json.loads((_root() / "evidence/infinitesimal-lineage-adapter-v1.json").read_text())
    pair = json.loads((_root() / "evidence/prime-switched-tangent-theorem-v1.json").read_text())
    frozen_exact = all(_sha(path) == expected for path, expected in FROZEN_ARTIFACTS)
    publications_exact = all(_sha(path) == expected for path, expected in PUBLICATIONS)
    living_exact = all(_sha(path) == expected for path, expected in LIVING_DOCUMENTS)
    synthesis_exact = all(_sha(path) == expected for path, expected in SYNTHESIS)
    predecessor_exact = all(_sha(path) == expected for path, expected in PREDECESSOR_PUBLICATIONS)
    theory_text = (_root() / "theory-39.md").read_text()
    atlas_text = (_root() / "reflective-discovery-atlas.md").read_text()
    typed_text = (_root() / "typed-complex.md").read_text()
    fold_text = (_root() / "operation-fold-geometry.md").read_text()
    theory_anchors = all(anchor in theory_text for anchor in (
        "Weak reflection", "Exact prime-switched pair theorem", "Observer-relative coherence",
        "Reflective feedback", r"\text{higher }q\text{-adic jet tower"))
    atlas_anchors = all(anchor in atlas_text for anchor in (
        "Reflective architecture", "Prime-switched pair", "Observer ladder",
        "Bigrading panel", "Constructive reopening panel"))
    living_anchors = ("Post–Work-565 weak reflection" in typed_text and
                      "Post–Work-565 observer-relative folds" in fold_text)
    sequence = tuple(row.work for row in WORK_COMMITS) == tuple(range(552, 565))
    checks = (
        sequence, parents, subjects, scopes, frozen_exact, publications_exact,
        living_exact, synthesis_exact, predecessor_exact,
        ledger_count == 34, ledger_unique, dependencies, artifacts,
        theory_anchors, atlas_anchors, living_anchors,
        theorem["theorem_part_count"] == 10,
        attacks["attack_count"] == attacks["passed"] == 50 and attacks["failures"] == 0,
        census["raw_admissible_matrices"] == 3072 and census["quotient_classes"] == 296,
        tournament["eligible_candidate_count"] == 5 and not tournament["selected_is_seeded"],
        clean["check_count"] == clean["passed"] == 38 and clean["failures"] == 0,
        intersection["adapter_count"] == 8 and len(intersection["nonreflections"]) == 10,
        len(feedback["archive"]["comparison_cells"]) == 3 and len(feedback["archive"]["trusted_roots"]) == 2,
        pair["prime_switched_thickness"] and not pair["cokernel_modules_isomorphic"],
        family["family_statement"]["proof_scope"] == "all distinct prime pairs",
        intersection["observer_relative_coherence"]["coarse_paths_certified"] and not intersection["observer_relative_coherence"]["fine_outputs_equal"],
        feedback["certificate_binding_probe"]["r1_accepts_unbound_result"] and feedback["certificate_binding_probe"]["r2_rejects_unbound_result"],
        any("higher-jet" in row for row in attacks["constructive_reopenings"]),
        any("squarefree" in row for row in attacks["constructive_reopenings"]),
        not theorem["Gamma_computed"], not theorem["self_hosting_claimed"],
        not theorem["self_certification_claimed"], not theorem["common_ontology_claimed"],
        not theorem["component_v5_completed"],
        clean["campaign_modules_imported"] == clean["builders_executed"] == 0,
        clean["standard_library_only"], _stdlib_only("apoly/reflective_discovery_capstone.py"),
        attacks["permanent_dead_ends"] == 0,
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, sequence, parents, subjects, scopes,
        len(FROZEN_ARTIFACTS), frozen_exact, len(PUBLICATIONS), publications_exact,
        living_exact, synthesis_exact, predecessor_exact,
        ledger_count, ledger_unique, dependencies, artifacts,
        theory_anchors, atlas_anchors, living_anchors,
        theorem["theorem_part_count"], attacks["attack_count"], attacks["category_count"],
        census["raw_admissible_matrices"], census["quotient_classes"],
        tournament["eligible_candidate_count"], clean["check_count"], clean["failures"],
        intersection["adapter_count"], len(intersection["nonreflections"]),
        len(feedback["archive"]["comparison_cells"]), len(feedback["archive"]["trusted_roots"]),
        not tournament["selected_is_seeded"],
        family["family_statement"]["proof_scope"] == "all distinct prime pairs",
        intersection["observer_relative_coherence"]["coarse_paths_certified"] and not intersection["observer_relative_coherence"]["fine_outputs_equal"],
        feedback["certificate_binding_probe"]["r1_accepts_unbound_result"] and feedback["certificate_binding_probe"]["r2_rejects_unbound_result"],
        any("higher-jet" in row for row in attacks["constructive_reopenings"]),
        any("squarefree" in row for row in attacks["constructive_reopenings"]),
        theorem["Gamma_computed"], theorem["self_hosting_claimed"],
        theorem["self_certification_claimed"], theorem["common_ontology_claimed"],
        theorem["component_v5_completed"], clean["campaign_modules_imported"],
        clean["builders_executed"], clean["standard_library_only"],
        _stdlib_only("apoly/reflective_discovery_capstone.py"),
        attacks["permanent_dead_ends"], sum(not check for check in checks),
        "the-reflective-campaign-is-byte-and-lineage-sealed-with-ten-promoted-parts-an-independently-reselected-unseeded-prime-switched-family-observer-relative-coherence-additive-r2-feedback-eight-lossy-lineage-adapters-fifty-passing-attacks-and-thirty-eight-cleanroom-reconstructions-while-self-certification-Gamma-component-v5-and-ontology-identification-remain-open",
        "",
    ))


def self_check(freeze_digest=True):
    report = build_report()
    if report.failures or report.permanent_dead_ends or report.Gamma_computed:
        raise AssertionError("Work 565 reflective discovery capstone")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 565 report digest")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 565 frozen report")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False)), indent=2, sort_keys=True))
