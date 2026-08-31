"""Work 579: read-only capstone for Theory/Ledger/Atlas 40.

The capstone hashes committed campaign artifacts and current publications,
checks the Work 566--578 commit lineage, and reads sealed JSON reports.  It
imports and executes no campaign module, builder, search, or clean-room code.
"""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import subprocess


IDENTIFIER = "Coh_poly/work579-higher-jet-sieve-capstone/v1"
EXPECTED_REPORT_DIGEST = "13dc61f008213cff400f7740efc4667e00a38e0b14194db6ba5ce69477f6ed38"
ROOT_COMMIT = "ff7685d6b832843d80b6f4349ca52111fd448bf0"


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


def _load(relative):
    return json.loads((_root() / relative).read_text())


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
    WorkCommit(566, "9ec9bb291f5ce84a5cdb5a36607c2dcf6bf9c474", "ed66883508a584ddf29d8367217819a3508c3772", ("apoly/higher_jet_sieve_charter.py", "work-566.md")),
    WorkCommit(567, "1233f6c98ef213aad32a93a358c278c85afef20c", "9ec9bb291f5ce84a5cdb5a36607c2dcf6bf9c474", ("apoly/higher_jet_exact_kernel.py", "evidence/higher-jet-exact-kernel-v1.json", "work-567.md")),
    WorkCommit(568, "62d429e9fb3d1bd4510587fe995cf15c5a02a5ed", "1233f6c98ef213aad32a93a358c278c85afef20c", ("apoly/derived_jet_tower_controls.py", "evidence/derived-jet-tower-controls-v1.json", "work-568.md")),
    WorkCommit(569, "11b1d76d4696cc498330c67d65a62ac08bd068c2", "62d429e9fb3d1bd4510587fe995cf15c5a02a5ed", ("apoly/prime_coloured_block_census.py", "evidence/prime-coloured-block-census-v1.json", "work-569.md")),
    WorkCommit(570, "f5dbbf39915abb0ce873352e70536b2e19cff37c", "11b1d76d4696cc498330c67d65a62ac08bd068c2", ("apoly/delayed_jet_collision_tournament.py", "evidence/delayed-jet-collision-tournament-v1.json", "work-570.md")),
    WorkCommit(571, "deb1c6c9b2be42c3be8f2e9108cb92ea45260d34", "f5dbbf39915abb0ce873352e70536b2e19cff37c", ("apoly/delayed_jet_pair_theorem.py", "evidence/delayed-jet-pair-theorem-v1.json", "work-571.md")),
    WorkCommit(572, "85aee72cad8241fb1187a293bf9d0b04fd272465", "deb1c6c9b2be42c3be8f2e9108cb92ea45260d34", ("apoly/jet_partition_reconstruction.py", "evidence/jet-partition-reconstruction-v1.json", "work-572.md")),
    WorkCommit(573, "4e81d379ae3bc0b517bafaa89e9c752f70c1d89a", "85aee72cad8241fb1187a293bf9d0b04fd272465", ("apoly/whitehead_gamma_jet_intersection.py", "evidence/whitehead-gamma-jet-intersection-v1.json", "work-573.md")),
    WorkCommit(574, "c6027b1c448a91a70fa296c71c2f7c215e0321a5", "4e81d379ae3bc0b517bafaa89e9c752f70c1d89a", ("apoly/higher_jet_lineage_intersection.py", "evidence/higher-jet-lineage-intersection-v1.json", "work-574.md")),
    WorkCommit(575, "ad1986376371819f00360a1b164e048bf6e47782", "c6027b1c448a91a70fa296c71c2f7c215e0321a5", ("apoly/reflective_higher_jet_feedback.py", "evidence/reflective-higher-jet-feedback-r3.json", "work-575.md")),
    WorkCommit(576, "f93d513db30617c3bbe3482113144ef24eafd84e", "ad1986376371819f00360a1b164e048bf6e47782", ("apoly/higher_jet_sieve_theorem.py", "evidence/higher-jet-sieve-theorem-v1.json", "work-576.md")),
    WorkCommit(577, "48380246953f5a531d76169293bce90682ad27be", "f93d513db30617c3bbe3482113144ef24eafd84e", ("apoly/higher_jet_sieve_attacks.py", "evidence/higher-jet-sieve-attacks-v1.json", "work-577.md")),
    WorkCommit(578, "ff7685d6b832843d80b6f4349ca52111fd448bf0", "48380246953f5a531d76169293bce90682ad27be", ("apoly/higher_jet_sieve_cleanroom.py", "evidence/higher-jet-sieve-cleanroom-v1.json", "work-578.md")),
)


FROZEN_ARTIFACTS = (
    ("work-566.md", "7c86e19ad8189f09c42a36e76b42262a4bd15cf7e98460561a7e88e585a3f341"),
    ("apoly/higher_jet_sieve_charter.py", "2ebc998495de702c230c41448dfbc59d8b736638de269971d4ae9f619062fb24"),
    ("work-567.md", "f5fc4c994f90a51dbd919e1532619e254f7d615d6c2dca3c4cc1d6b6b13f7466"),
    ("apoly/higher_jet_exact_kernel.py", "8cd70a497b161438a6f04a3425637424cc2a4df79d14a1a4594ffe2aa38792cd"),
    ("evidence/higher-jet-exact-kernel-v1.json", "18d73a04db261aa3f5c5ba77515d68c853528033119ddfc8e8c086c5d0082221"),
    ("work-568.md", "42d80c74b7a5257f9bb6b038785376e4981010e1473eb5d9195ab431312ad8c6"),
    ("apoly/derived_jet_tower_controls.py", "8bdd9e5b766e29937970ca42f8fca31192ec44fdf80e2605506df0a4718a3beb"),
    ("evidence/derived-jet-tower-controls-v1.json", "9bc83e3200cc558e9e5037f06c6b0d4add7d223eb4b30fd466b2683f7820488e"),
    ("work-569.md", "d1035fc7eb24ae3c07ac00159cbcc5aa9d14998c8143ef7ab7d654fc8ebc849e"),
    ("apoly/prime_coloured_block_census.py", "6ad5338aa1bc850299bb1a53f8c938896dea0643ff780a562214ac95ca65ed0b"),
    ("evidence/prime-coloured-block-census-v1.json", "eeadd98888233e5980ee4b28a1215cbe71d685c25ec18b603dbad2a89af5a168"),
    ("work-570.md", "3c18766f52dd22bec41a1208892f1d728e247b96d4c799a2e3799676d5ea8af8"),
    ("apoly/delayed_jet_collision_tournament.py", "8509bb9d3307ec655ab0be582c52c233b64ac5bf975f1325b0da0838484acbbe"),
    ("evidence/delayed-jet-collision-tournament-v1.json", "e129fb9d896995f6391158907cfc11767f737a4ebd921d4fbef9d1362583a7af"),
    ("work-571.md", "c96dfebbd6bea79ea06799167c80fe3d159f8c20279add1d671bd9834a73bd8f"),
    ("apoly/delayed_jet_pair_theorem.py", "5da1bd859386c8443e8916b459c844c41ac6f52683333cc19d9a1cd9d3b0e9fa"),
    ("evidence/delayed-jet-pair-theorem-v1.json", "bb7679b23ee12935a1dddda2174f85c8edb78a475a65a2b036f421c4bda12a31"),
    ("work-572.md", "16056135207bdc2b4c7e20ad749c66b2dcc9fa2510427c7ccd8ba7a7e4198a60"),
    ("apoly/jet_partition_reconstruction.py", "3a81f7655b78d14a29a7d59a420a104d9484a2cd977de717427d19030c862cf5"),
    ("evidence/jet-partition-reconstruction-v1.json", "e496c1635a30e35fa8163f723c360a2d0e348a8bbe73ed53280a4c68209870d2"),
    ("work-573.md", "dc39fa81f67fe5dd2a652c2470caad562469dc06cf09597083a7c15db7c07cdd"),
    ("apoly/whitehead_gamma_jet_intersection.py", "a5e262ea2dcd248223ee035e48fee6b0fe138a50041a7d20b4874970c0d5c9f3"),
    ("evidence/whitehead-gamma-jet-intersection-v1.json", "a1210d5845bc45da7fe7f6b65e338cbf5c14a4c738205816c569bd2234433df4"),
    ("work-574.md", "fc051685bed41ca31ea81214a25fb1519efffb74706dcf45b2514e8526574bde"),
    ("apoly/higher_jet_lineage_intersection.py", "8f185634f1b514c37e789345b490c189de816549ad58d2e0e35b2ce5fa103490"),
    ("evidence/higher-jet-lineage-intersection-v1.json", "ce3665ff29607f1a81b156d16741ae657b966a19abb30f092b4c55d22e54964e"),
    ("work-575.md", "054f503cd9b77249029d0fd3ed0f81cfc8d32c35a337379301b2470f51f427a7"),
    ("apoly/reflective_higher_jet_feedback.py", "66cded0542ba9ea55e9f8124212e6e3bd40af5e63e76420da19174090024c7b4"),
    ("evidence/reflective-higher-jet-feedback-r3.json", "596994856ec9691705eecd1b7a0a34ebe589bb14080cd2988ec7bed65332f18c"),
    ("work-576.md", "f062437e644a78b8f286af499a4e900f74dc0fb3c03071497250778317c5eb05"),
    ("apoly/higher_jet_sieve_theorem.py", "a42cfe94559362e66887118936de8438ad155a915beb3b09f565f3d8568c2e44"),
    ("evidence/higher-jet-sieve-theorem-v1.json", "6b14d3e0aa67dcfaa075b90082f958eeb23624e4eff74afdd42497cf3e057d2e"),
    ("work-577.md", "f22485775f89eaf56383fc464d0834363edd8ae4680f54747c1294b3592dfd05"),
    ("apoly/higher_jet_sieve_attacks.py", "97448a5986e2807878fe9e7129de10f765bd6f646c1b02e4045c5475fff8670a"),
    ("evidence/higher-jet-sieve-attacks-v1.json", "ebdbf8e1ed27a18e13f32a248d97f7ec2322ed95bd68e0e5db96637814487a7f"),
    ("work-578.md", "8ed9911a940b9252a92bb8e6a77a37f39b86afd94c2cdab55727e1b172307d58"),
    ("apoly/higher_jet_sieve_cleanroom.py", "2e91d253955eb78a238c75b7630b8dbed93414409c462a4bd1e67aafb02309a1"),
    ("evidence/higher-jet-sieve-cleanroom-v1.json", "397a70e010e8f1d18a113be4f119db2cdc19a4358a1c7a3b71aac327ddd01ca0"),
)


PUBLICATIONS = (
    ("theory-40.md", "12752b1be82da0f51657994e70446b2e13dc81b73a433703a23b8baec274ea78"),
    ("theorem-ledger-40.json", "7d7ffcddd27f7ae6aa135d735ec0c5117390b5acf70076f34ec31f00eb8544e3"),
    ("higher-jet-homological-sieve-atlas.md", "b2540183a9c18e36239ed7a21de98029e85960f4bd771ede5ea985795990b429"),
)
LIVING_DOCUMENTS = (
    ("typed-complex.md", "503f7bdc42ad6d47e876b77a86ddd833c2d616ea0d0f91b5c618ba180e25311e"),
    ("operation-fold-geometry.md", "97ef7b8098b732c6ea2d6d7b3c64095b9bbca690b047ed71681aad3f63a43311"),
)
SYNTHESIS = (("work-579.md", "47bc6d0d0b1a058efc0241e351c72585748181db8c9a11bacc7b6d0cae22fc73"),)
PREDECESSOR_PUBLICATIONS = (
    ("theory-39.md", "18968506eed2fe1cce79fcd146ed5efe29e2f9a452bd0337033bb1f78a99ab4c"),
    ("theorem-ledger-39.json", "7ae64f9870994312d5beaa8d3ea8ce4bca5a190db213af5e96cb34557b755049"),
    ("reflective-discovery-atlas.md", "5081aade0a7545dbf08dfe71ddb856fe478f9aab9d42268a9ce0aefc4657e111"),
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
    ledger = _load("theorem-ledger-40.json")
    rows = ledger["records"]
    identifiers = [row["id"] for row in rows]
    seen = set()
    dependencies = artifacts = True
    for row in rows:
        dependencies &= all(
            dependency.startswith("T38.") or dependency.startswith("T39.") or
            dependency in seen for dependency in row["dependencies"]
        )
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
    root_is_ancestor: bool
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
    exact_kernel_checks: int
    exact_kernel_records: int
    census_ordered_objects: int
    census_quotient_objects: int
    tournament_pairs: int
    eligible_candidates: int
    selected_first_order: int
    selected_pair_nonisomorphic: bool
    partition_reconstructions: int
    arbitrary_delay_samples: int
    Gamma_source_order: str
    Gamma_full_p2_order: str
    Gamma_p3_order: str
    Gamma_mod2_order: str
    Gamma_realization_constructed: bool
    lineage_adapters: int
    nonreflections: int
    r3_comparison_cells: int
    r3_obligations: int
    r3_trusted_roots: int
    r3_mutations_rejected: int
    r3_positive_reflection_bound: bool
    r3_stability_bound: bool
    promoted_theorem_parts: int
    attacks: int
    attack_categories: int
    constructive_reopenings: int
    cleanroom_checks: int
    cleanroom_failures: int
    cleanroom_standard_library_only: bool
    cleanroom_campaign_imports: int
    cleanroom_builders_executed: int
    cleanroom_subprocess_calls: int
    cleanroom_network_calls: int
    arbitrary_module_classification_claimed: bool
    finite_survival_equivalence_claimed: bool
    unconditional_pi3_claimed: bool
    Gamma_homology_claimed: bool
    self_certification_claimed: bool
    common_ontology_claimed: bool
    permanent_dead_ends: int
    campaign_modules_imported: int
    builders_executed: int
    capstone_standard_library_only: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    parents, subjects, scopes = _commit_checks()
    ledger_count, ledger_unique, dependencies, artifacts = _ledger_checks()
    kernel = _load("evidence/higher-jet-exact-kernel-v1.json")
    census = _load("evidence/prime-coloured-block-census-v1.json")
    tournament = _load("evidence/delayed-jet-collision-tournament-v1.json")
    pair = _load("evidence/delayed-jet-pair-theorem-v1.json")
    reconstruction = _load("evidence/jet-partition-reconstruction-v1.json")
    gamma = _load("evidence/whitehead-gamma-jet-intersection-v1.json")
    intersection = _load("evidence/higher-jet-lineage-intersection-v1.json")
    feedback = _load("evidence/reflective-higher-jet-feedback-r3.json")
    theorem = _load("evidence/higher-jet-sieve-theorem-v1.json")
    attacks = _load("evidence/higher-jet-sieve-attacks-v1.json")
    clean = _load("evidence/higher-jet-sieve-cleanroom-v1.json")
    frozen_exact = all(_sha(path) == expected for path, expected in FROZEN_ARTIFACTS)
    publications_exact = all(_sha(path) == expected for path, expected in PUBLICATIONS)
    living_exact = all(_sha(path) == expected for path, expected in LIVING_DOCUMENTS)
    synthesis_exact = all(_sha(path) == expected for path, expected in SYNTHESIS)
    predecessor_exact = all(_sha(path) == expected for path, expected in PREDECESSOR_PUBLICATIONS)
    theory_text = (_root() / "theory-40.md").read_text()
    atlas_text = (_root() / "higher-jet-homological-sieve-atlas.md").read_text()
    typed_text = (_root() / "typed-complex.md").read_text()
    fold_text = (_root() / "operation-fold-geometry.md").read_text()
    theory_anchors = all(anchor in theory_text for anchor in (
        "Exact derived jet kernel", "Reconstruction and the exact reflection boundary",
        "Whitehead \\(\\Gamma\\) as a quadratic depth transform",
        "Amplification is characteristic-sensitive", "Two constructive reopenings",
        "Whitehead boundary", "bifiltered quadratic-realization"))
    atlas_anchors = all(anchor in atlas_text for anchor in (
        "Sieve architecture", "Selected pair panel", "Reconstruction panel",
        "Quadratic depth-transform panel", "Modular resonance panel",
        "Unified-lineage panel", "Constructive frontier panel"))
    living_anchors = ("Post–Work-579 higher-jet sieves" in typed_text and
                      "Post–Work-579 formal fold towers" in fold_text)
    sequence = tuple(row.work for row in WORK_COMMITS) == tuple(range(566, 579))
    ancestor = subprocess.run(
        ("git", "merge-base", "--is-ancestor", ROOT_COMMIT, "HEAD"),
        cwd=_root(), stdout=subprocess.PIPE, stderr=subprocess.PIPE
    ).returncode == 0
    separation = gamma["result"]["first_separation"]
    archive = feedback["archive"]
    observers = archive["observers"]
    positive = [row for row in observers if row.get("reflects")]
    stable = [row for row in observers if row.get("stable_under")]
    checks = (
        ancestor, sequence, parents, subjects, scopes, frozen_exact,
        publications_exact, living_exact, synthesis_exact, predecessor_exact,
        ledger_count == 34, ledger_unique, dependencies, artifacts,
        theory_anchors, atlas_anchors, living_anchors,
        kernel["check_count"] == kernel["passed"] == 285 and kernel["failures"] == 0,
        len(kernel["records"]) == 100,
        census["raw_ordered_objects"] == 25 and census["quotient_objects"] == 9,
        census["candidate_pair"] is None and census["candidate_score"] is None,
        tournament["pair_count"] == 36 and tournament["eligible_candidate_count"] == 1,
        tournament["selected"]["first_separating_order"] == 2,
        pair["checks"]["modules_nonisomorphic"] and pair["theorem"]["first_separating_order"] == 2,
        reconstruction["bounded_reconstruction_count"] == 271,
        reconstruction["family_sample_count"] == 24,
        separation == {
            "full_p2_Gamma": "jet order 1",
            "mod2_p2_Gamma_shadow": "not separated in the complete nilpotent profile",
            "original_module": "jet order 2",
            "p3_Gamma": "jet order 0",
        },
        not gamma["result"]["realization_constructed"],
        intersection["adapter_count"] == 10 and len(intersection["nonreflections"]) == 13,
        not intersection["common_ontology_claimed"] and not intersection["pi3_computed_unconditionally"],
        len(archive["comparison_cells"]) == 4 and len(archive["obligations"]) == 6,
        len(archive["trusted_roots"]) == 4 and all(feedback["mutation_probes"]),
        len(positive) == 1 and len(stable) == 1,
        feedback["reflection_probe"]["r3_rejects_unobligated_positive_reflection"],
        theorem["theorem_part_count"] == 12,
        attacks["attack_count"] == attacks["passed"] == 74 and attacks["failures"] == 0,
        attacks["category_count"] == 15 and len(attacks["constructive_reopenings"]) == 8,
        clean["check_count"] == clean["passed"] == 37 and clean["failures"] == 0,
        clean["standard_library_only"] and clean["campaign_modules_imported"] == 0,
        clean["builders_executed"] == clean["subprocess_calls"] == clean["network_calls"] == 0,
        not theorem["arbitrary_Laurent_module_classification_claimed"],
        not theorem["finite_survival_proves_equivalence"],
        not theorem["pi3_computed_unconditionally"],
        not theorem["Gamma_is_homology_theory_claimed"],
        not theorem["self_certification_claimed"], not theorem["common_ontology_claimed"],
        attacks["permanent_dead_ends"] == 0,
        _stdlib_only("apoly/higher_jet_sieve_capstone.py"),
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, ancestor, sequence, parents, subjects, scopes,
        len(FROZEN_ARTIFACTS), frozen_exact, len(PUBLICATIONS), publications_exact,
        living_exact, synthesis_exact, predecessor_exact,
        ledger_count, ledger_unique, dependencies, artifacts,
        theory_anchors, atlas_anchors, living_anchors,
        kernel["check_count"], len(kernel["records"]),
        census["raw_ordered_objects"], census["quotient_objects"],
        tournament["pair_count"], tournament["eligible_candidate_count"],
        tournament["selected"]["first_separating_order"],
        pair["checks"]["modules_nonisomorphic"],
        reconstruction["bounded_reconstruction_count"], reconstruction["family_sample_count"],
        separation["original_module"], separation["full_p2_Gamma"],
        separation["p3_Gamma"], separation["mod2_p2_Gamma_shadow"],
        gamma["result"]["realization_constructed"], intersection["adapter_count"],
        len(intersection["nonreflections"]), len(archive["comparison_cells"]),
        len(archive["obligations"]), len(archive["trusted_roots"]),
        sum(feedback["mutation_probes"]), len(positive) == 1, len(stable) == 1,
        theorem["theorem_part_count"], attacks["attack_count"], attacks["category_count"],
        len(attacks["constructive_reopenings"]), clean["check_count"], clean["failures"],
        clean["standard_library_only"], clean["campaign_modules_imported"],
        clean["builders_executed"], clean["subprocess_calls"], clean["network_calls"],
        theorem["arbitrary_Laurent_module_classification_claimed"],
        theorem["finite_survival_proves_equivalence"], theorem["pi3_computed_unconditionally"],
        theorem["Gamma_is_homology_theory_claimed"], theorem["self_certification_claimed"],
        theorem["common_ontology_claimed"], attacks["permanent_dead_ends"],
        0, 0, _stdlib_only("apoly/higher_jet_sieve_capstone.py"),
        sum(not check for check in checks),
        "the-higher-jet-campaign-is-byte-and-lineage-sealed-with-an-exact-derived-kernel-one-unseeded-delayed-pair-a-scoped-block-classification-arbitrary-delay-quadratic-depth-transport-proof-carrying-r3-ten-loss-declared-adapters-seventy-four-passing-attacks-and-thirty-seven-independent-reconstructions-while-global-classification-realized-pi3-self-certification-and-common-ontology-remain-open",
        "",
    ))


def self_check(freeze_digest=True):
    report = build_report()
    if report.failures or report.permanent_dead_ends:
        raise AssertionError("Work 579 higher-jet sieve capstone")
    if (report.arbitrary_module_classification_claimed or
            report.finite_survival_equivalence_claimed or
            report.unconditional_pi3_claimed or report.Gamma_homology_claimed or
            report.self_certification_claimed or report.common_ontology_claimed):
        raise AssertionError("Work 579 theorem boundary")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 579 report digest")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 579 frozen report")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False)), indent=2, sort_keys=True))
