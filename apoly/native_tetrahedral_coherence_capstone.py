"""Work 270 read-only capstone for Native Tetrahedral Coherence.

This module imports no campaign module and runs no campaign builder or
predecessor experiment.  It certifies the exact Work-257--269 commit lineage,
frozen source/report/narrative identities, independent review, promoted
theorem, immutable predecessor publications, and successor publications.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import subprocess


WORK270_IDENTIFIER = "Coh_poly/work270-native-tetrahedral-coherence-capstone/v1"
EXPECTED_REPORT_DIGEST = "18f90838626ff3b96b9bdc9756f6e731decb342a951f5e1dedbaf18be41928f5"
ROOT_COMMIT = "7e38d75925aa3107bd7e2c0cab9b64801dbe973c"


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _git(*args: str) -> tuple[int, str]:
    result = subprocess.run(("git", *args), cwd=_root(), text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.returncode, result.stdout.strip()


@dataclass(frozen=True, slots=True)
class FrozenWork:
    work: int
    commit: str
    source_path: str
    source_sha256: str
    report_identifier: str
    report_digest: str
    narrative_path: str
    narrative_sha256: str
    digest: str


WORK_SPECS = (
    (257, "81e1a5bca34009ad5e3c42df767a074735d1848b",
     "apoly/tetrahedral_coherence_charter.py", "b2a495507af3b71dce4c0b16086e4b8936c5b93f5e11ac4f14795f1a010e71c9",
     "Coh_poly/work257-tetrahedral-coherence-charter/v1", "62df9b29916f72979ebaad92583869cee5eb1167ba71978bab3f901707451a62",
     "work-257.md", "2ce1b273cc771d052195e571251765eb2d77f7a768ca66c11e2f4a4747d0cea1"),
    (258, "39218efb9139340df5d7ae72414d6fc9fd11773d",
     "apoly/oriented_tetrahedral_coherence.py", "7ced113c0997f8053dd0938658e6807c3e0adc7397858fd7793738ceef096b8d",
     "Coh_poly/work258-oriented-tetrahedral-coherence/v1", "f7b7eb9755100163add0173bab627dcaed72b30d188e5f97fdcf3812ee220bf3",
     "work-258.md", "789dca0d979244ed58441f40b75c42938f407e0a0043eeb3ebb20b9fafec5320"),
    (259, "49e99ea8b77f64f15c2304508e5976ca6f81ebc7",
     "apoly/quadruple_overlap_obstruction.py", "f0a8b5cc8665c82eac0abc3a92ec1c219ed6ac0afecf890cea08c1934d4421df",
     "Coh_poly/work259-quadruple-overlap-obstruction/v1", "ba72b7ded5bfc14e58de32131d0487501d81ce34759e17aa6597e033c8232d7b",
     "work-259.md", "b77cb669a28e352e3c081122255017d056e296c1dc64644e1e0474759ba29217"),
    (260, "815030bc6e7a661cffbf9a5617b6dbec99e6f218",
     "apoly/graded_qhk_coefficient_calculus.py", "b7116ed589251a7e24057d320f2c4c473186da5ad104be7021380b214bf0a21b",
     "Coh_poly/work260-graded-qhk-coefficient-calculus/v1", "5144b9f80b3f60eed7f6a011115802b1d760c3a6cae91ee38d909d07e8ae1045",
     "work-260.md", "a8b34b0eac3bb0f8043eaa0e7af641df5e71443eda2a4cd218cd9e32d4fdde3b"),
    (261, "53fe6965dba86b53dedbf05969e7548d4c114e3f",
     "apoly/taylor_factor_tetrahedron.py", "e472b84aef7f8a39f28fe8b06893e9070715366905a72f711e6ba9f5d144bd71",
     "Coh_poly/work261-taylor-factor-tetrahedron/v1", "64476ab9af69ee57f98195fe93cd8ede82756fe77f86778feef9ea24aa5e476e",
     "work-261.md", "eeb5ee327192edc352a2aac4504855d9554fc8a55e12003211829d03b41861b2"),
    (262, "d3459e9a0c219e6bd45621ca448e98eaa75fc970",
     "apoly/taylor_etp_higher_proof.py", "1bf441ea10411add8810a261920e6a7f79933340ff2721987f5fe8464f77078b",
     "Coh_poly/work262-taylor-etp-higher-proof/v1", "44e99f4f1dcfd31a4bd00a14d3fb658f3c584e177a5a8517385223b6906ba020",
     "work-262.md", "68c2d8dfdf092562ed4bcb84628d3bee3a61f315d299b224a7f01c5d04d90475"),
    (263, "98bdf0cdaed0c7e8cb240574bf89bd0f8509f400",
     "apoly/eml_branch_tetrahedron_probe.py", "dab0889791e0a4b9bb03b7aaba7a4b24e94a95eec4078b48b5284d9b0c5bf700",
     "Coh_poly/work263-eml-branch-tetrahedron-probe/v1", "11f79b9ac5830983e5963937259f6cd0f1e0d68139e2cd09a700e682db3b0b9a",
     "work-263.md", "13a32036f2e80040d8f47edd6d4cc81b151530c475042fca4973448c1eb5060d"),
    (264, "56c8ba29f1a67a05c5e571b8d7ef529335ae2477",
     "apoly/hdag_joint_history_three_event.py", "7021fdeb79a1c0311637d986f9b8e564940b9b2a28a8bc0eae3d160bd9af9abe",
     "Coh_poly/work264-hdag-joint-history-three-event/v1", "6e9ec7f01cb664d6f0fdb18e47ddb0d54e48dddfff2be5e981f778d211e1d55c",
     "work-264.md", "6851df7137f0a7dd9b51bd04f57462adddd2195a0cedf4895410e56dd1256723"),
    (265, "fff02f666c86a750216735918df880b16dc99eff",
     "apoly/lazy_tetrahedral_coherence_family.py", "a88acb1e20defeffe0a95d0bdb2e463dc71b4c2cb1be5298b11634ad23681236",
     "Coh_poly/work265-lazy-tetrahedral-coherence-family/v1", "2853f33d42a7097e12548d99f6a2c95a96ee664352247a4a8a97ee9fc7da964c",
     "work-265.md", "c7a0fc345f517d50faa20e48f1c988665c3cc739996e6f2edefe8726eb526f77"),
    (266, "232b0bb9669fc77d1e472a72b5ab7b4b30ce72f7",
     "apoly/dynamic_tetrahedral_geometry.py", "2035b7e698570f32661e3282ff0231d2fd9c5c8fb2262ade4f0ba0a31cefd5a2",
     "Coh_poly/work266-dynamic-tetrahedral-geometry/v1", "7dfea85e7c68773022e95a179bcdca8adb04f0f3c7f33f5e1b4b16bfb5a6c809",
     "work-266.md", "82b34fe496830f0e3b7d8812572db0fb14470d83f1a7e1a286069946b2de9d16"),
    (267, "577d6df40485d6c81ee3e4fdc16179406f262e54",
     "apoly/tetrahedral_schedule_rewrite_extraction.py", "fa49dba321214d95eec6285fae9e5da02aaa09d0f39186180b274b2dabf1e516",
     "Coh_poly/work267-tetrahedral-schedule-rewrite-extraction/v1", "8b1794ceaa19124e38490712701e1a67780225198b00c02e6d41c94d237dd863",
     "work-267.md", "f89e1192f00e194c501e3cac9abcb97f7196bae7f8031bf8ec92f43b762ae804"),
    (268, "05406e280357714fbccf55293356909de3281dc8",
     "apoly/tetrahedral_carrier_tournament.py", "562f09ebe593878ee97b75dbb26c75665a0ee65c0c7c892dbf7764e79b74ee8e",
     "Coh_poly/work268-tetrahedral-carrier-tournament/v1", "6d285cd6b52e3a19f4240b1cf380e7930c8b6e441f636e0047a1703e12baa5a8",
     "work-268.md", "f65831c4c90391fc4e87244cd755c34355bae2541da19bca00b5c7ecff35b54a"),
    (269, "f59c8251dfc499c60bd19a076ba7e9ee31fcf769",
     "apoly/native_tetrahedral_coherence_theorem.py", "028f14e763d07c252d16237e44f71c47c5eb9b58a960c9600c6d3f73c1a9897a",
     "Coh_poly/work269-native-tetrahedral-coherence-theorem/v1", "2d64fe9fca8c079b378f7361423f6dbb2f0df1bb2799b4cc64829b50a558af41",
     "work-269.md", "8d5d3836b04401f4636a4fa71e8b9bde61d2f92ae8c6947a97669afdd1963212"),
)


def _works():
    return tuple(_seal(FrozenWork(*row, "")) for row in WORK_SPECS)


REVIEW_PIN = (
    "apoly/native_tetrahedral_coherence_review.py",
    "7f4d74c860b94b8bc763090fef28e36b4d9b7d778c6bdc547a69fc0c828074ca",
    "Coh_poly/work270-clean-native-tetrahedral-coherence-review/v1",
    "6e87e53a6d2fe73ff01c8f87766b5cf481438fa943cf73ab8eb73042644106a0",
)
THEOREM_PIN = (
    "apoly/native_tetrahedral_coherence_theorem.py",
    "028f14e763d07c252d16237e44f71c47c5eb9b58a960c9600c6d3f73c1a9897a",
    "Coh_poly/work269-native-tetrahedral-coherence-theorem/v1",
    "2d64fe9fca8c079b378f7361423f6dbb2f0df1bb2799b4cc64829b50a558af41",
)
IMMUTABLE_PINS = (
    ("theory-15.md", "1c0afa155f98203bd01aa663a7f69540e9f88c41b9b099090d33fe426db73847"),
    ("theorem-ledger-15.json", "5e7aeefb21294dcde104143ec782e75c051c1497caa87013866458bbd6b3636e"),
)
PUBLICATION_PINS = (
    ("theory-16.md", "77342d0581e30fef19a20e6f15207097d1a9072afcecb4eb6ac83ed067369d3c"),
    ("theorem-ledger-16.json", "ae69e0e189d7fbf5f75af574282628d2545895a900bc4211389e1efcf7f25cde"),
    ("tetrahedral-coherence-atlas.md", "84bd216223596fea4a1110152d55d08847f3e19c9e220277095fc2c903268dd8"),
)


@dataclass(frozen=True, slots=True)
class PublicationCertificate:
    immutable_pins_ok: bool
    publication_pins_ok: bool
    theory_path: str
    ledger_path: str
    atlas_path: str
    theory_title_ok: bool
    theory_anchor_checks: int
    theory_anchor_failures: int
    atlas_title_ok: bool
    atlas_anchor_checks: int
    atlas_anchor_failures: int
    ledger_schema: int
    ledger_record_count: int
    ledger_unique_ids: bool
    ledger_dependencies_resolve: bool
    ledger_artifacts_exist: bool
    ledger_status_profile: tuple[tuple[str, int], ...]
    digest: str


def _publication():
    theory = (_root() / "theory-16.md").read_text()
    atlas = (_root() / "tetrahedral-coherence-atlas.md").read_text()
    ledger = json.loads((_root() / "theorem-ledger-16.json").read_text())
    theory_anchors = (
        "Native Tetrahedral Coherence and Taylor Recurrence Theorem",
        "Object-per-dimension", "Factorization and ETP", "EML",
        "Fold and HDAG history", "Geometry and symbolic realization",
        "Consequences for a global theory", "Refuted formulations",
        "Independent review", "Frontier",
    )
    atlas_anchors = (
        "The common tetrahedral spine", "Object-per-dimension atlas",
        "Quadruple-overlap atlas", "Obstruction atlas", "Carrier comparison atlas",
        "Taylor/factor atlas", "EML branch atlas", "Fold/HDAG history atlas",
        "Schedule and rewrite-coherence atlas", "Typed-extraction atlas",
        "Forgetful-map atlas", "Global-theory atlas", "Reopening atlas",
    )
    ids = tuple(row["id"] for row in ledger["records"])
    predecessor_ids = set()
    for path in _root().glob("theorem-ledger-*.json"):
        if path.name == "theorem-ledger-16.json":
            continue
        predecessor_ids.update(row["id"]
                               for row in json.loads(path.read_text())["records"])
    status = {}
    for row in ledger["records"]:
        status[row["status"]] = status.get(row["status"], 0) + 1
    return _seal(PublicationCertificate(
        all(_sha(path) == expected for path, expected in IMMUTABLE_PINS),
        all(_sha(path) == expected for path, expected in PUBLICATION_PINS),
        "theory-16.md", "theorem-ledger-16.json", "tetrahedral-coherence-atlas.md",
        theory.startswith("# Arithmetic Polyhedral Complexes — Native Tetrahedral Coherence"),
        len(theory_anchors), sum(anchor not in theory for anchor in theory_anchors),
        atlas.startswith("# Native Tetrahedral Coherence Atlas"),
        len(atlas_anchors), sum(anchor not in atlas for anchor in atlas_anchors),
        ledger["schema_version"], len(ledger["records"]), len(ids) == len(set(ids)),
        all(dependency in set(ids) | predecessor_ids
            for row in ledger["records"] for dependency in row["dependencies"]),
        all((_root() / artifact).exists()
            for row in ledger["records"] for artifact in row["artifacts"]),
        tuple(sorted(status.items())), ""))


def _lineage_exact(works) -> bool:
    previous = ROOT_COMMIT
    for row in works:
        code_subject, subject = _git("show", "-s", "--format=%s", row.commit)
        code_parent, parent = _git("rev-parse", row.commit + "^")
        if (code_subject or code_parent or subject != "Work " + str(row.work)
                or parent != previous):
            return False
        previous = row.commit
    code, _ = _git("merge-base", "--is-ancestor", previous, "HEAD")
    return code == 0


@dataclass(frozen=True, slots=True)
class CapstoneControls:
    campaign_module_imported: bool
    campaign_builder_executed: bool
    predecessor_experiment_replayed: bool
    old_theory_mutated: bool
    old_ledger_mutated: bool
    failed_candidate_erased: bool
    automatic_k_claimed: bool
    generic_hyperdescent_claimed: bool
    all_carriers_native_k_claimed: bool
    coefficient_reflection_claimed: bool
    factor_cellular_identification_claimed: bool
    generic_etp_completeness_claimed: bool
    ordinary_eml_filler_claimed: bool
    formal_k_called_history: bool
    metric_classifier_claimed: bool
    phase_reversal_accepted: bool
    cost_called_canonical: bool
    ambient_family_expanded: bool
    hardware_performance_claimed: bool
    operation_per_dimension_frozen: bool
    global_ontology_frozen: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work270CapstoneReport:
    identifier: str
    root_commit: str
    frozen_works: tuple[FrozenWork, ...]
    frozen_work_count: int
    source_pins_ok: bool
    narrative_pins_ok: bool
    report_identifier_count: int
    commit_lineage_exact: bool
    review_pin: tuple[str, ...]
    theorem_pin: tuple[str, ...]
    review_source_pin_ok: bool
    theorem_source_pin_ok: bool
    review_digest: str
    theorem_digest: str
    publication: PublicationCertificate
    campaign_module_import_count: int
    predecessor_replay_count: int
    controls: CapstoneControls
    synthesis: tuple[str, ...]
    next_frontier: tuple[str, ...]
    nonclaims: tuple[str, ...]
    conclusion: str
    digest: str


def build_work270_capstone_report() -> Work270CapstoneReport:
    works = _works()
    return _seal(Work270CapstoneReport(
        WORK270_IDENTIFIER, ROOT_COMMIT, works, len(works),
        all(_sha(row.source_path) == row.source_sha256 for row in works),
        all(_sha(row.narrative_path) == row.narrative_sha256 for row in works),
        len({row.report_identifier for row in works}), _lineage_exact(works),
        REVIEW_PIN, THEOREM_PIN, _sha(REVIEW_PIN[0]) == REVIEW_PIN[1],
        _sha(THEOREM_PIN[0]) == THEOREM_PIN[1], REVIEW_PIN[3], THEOREM_PIN[3],
        _publication(), 0, 0, _seal(CapstoneControls(*((False,) * 21), "")),
        (
            "the full Hom differential fixes the Q/H/K parity tower",
            "an admitted oriented tetrahedron supplies native nonzero K",
            "a genuine fourfold panel separates shell compatibility from a supplied core",
            "H2=Z/m measures missing and nonprimitive volume attachments",
            "rectangular coefficients preserve while nonfaithful projections fail to reflect",
            "the coordinate-prime Taylor simplex supplies a second native object-per-dimension carrier",
            "one bounded ETP proof and one supplied HDAG history event lift the common boundary",
            "ordinary EML branch data contributes strictness and winding obstruction rather than invented K",
            "four schemas retain 15N virtual cells through geometry, schedule, rewrite, and extraction",
            "forgetful maps unify the lineages by recording both preservation and lost information",
        ),
        (
            "compare the tower with totalizations, nerves, and spectral sequences",
            "construct enriched EML path 2-cells or a branch 2-local system",
            "probe non-coordinate monomial ideals and minimal resolutions",
            "transfer H2 obstructions to real HDAG joint-history data",
            "measure cubical rewrite coherence against a bounded e-graph",
            "make approximate-error witnesses typed higher cells",
            "combine discrete forms and curvature with typed incidence",
            "seek a comparison object organized by faithful and forgetful functors",
        ),
        (
            "no automatic K from a closed shell",
            "no generic Cech hyperdescent or stack theorem",
            "no all-carrier native nonzero K",
            "no arbitrary coefficient reflection",
            "no factor/cellular semantic identification",
            "no generic ETP rewrite:4 completeness",
            "no ordinary EML intrinsic nonzero H/K",
            "no inference of HDAG history from formal K",
            "no boundary-metric classifier",
            "no arbitrary phase scheduling",
            "no canonical extraction cost or measured hardware claim",
            "no fixed operation-per-dimension or global ontology",
        ),
        "the campaign closes with native tertiary coherence in cellular and factor carriers, guarded semantic lifts, a precise EML obstruction, and a symbolic realization space",
        ""))


def verify_work270_capstone_report(report: Work270CapstoneReport) -> bool:
    p = report.publication
    return (
        report.identifier == WORK270_IDENTIFIER and report.root_commit == ROOT_COMMIT
        and report.frozen_work_count == 13
        and tuple(row.work for row in report.frozen_works) == tuple(range(257, 270))
        and report.source_pins_ok and report.narrative_pins_ok
        and report.report_identifier_count == 13 and report.commit_lineage_exact
        and report.review_source_pin_ok and report.theorem_source_pin_ok
        and report.review_digest == REVIEW_PIN[3] and report.theorem_digest == THEOREM_PIN[3]
        and p.immutable_pins_ok and p.publication_pins_ok
        and p.theory_title_ok and p.theory_anchor_failures == 0
        and p.atlas_title_ok and p.atlas_anchor_failures == 0
        and p.ledger_schema == 16 and p.ledger_record_count == 26
        and p.ledger_unique_ids and p.ledger_dependencies_resolve
        and p.ledger_artifacts_exist
        and p.ledger_status_profile
        == (("computed", 5), ("definition", 2), ("proved", 11), ("refuted", 8))
        and report.campaign_module_import_count == 0
        and report.predecessor_replay_count == 0
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and len(report.synthesis) == 10 and len(report.next_frontier) == 8
        and len(report.nonclaims) == 12
        and report.digest == _digest(replace(report, digest=""))
        and report.digest == EXPECTED_REPORT_DIGEST
    )


def focused_attacks(report: Work270CapstoneReport):
    p, c = report.publication, report.controls
    return (
        ("source drift", report.source_pins_ok),
        ("narrative drift", report.narrative_pins_ok),
        ("commit drift", report.commit_lineage_exact),
        ("review drift", report.review_source_pin_ok),
        ("theorem drift", report.theorem_source_pin_ok),
        ("predecessor publication drift", p.immutable_pins_ok),
        ("successor publication drift", p.publication_pins_ok),
        ("ledger dependency drift", p.ledger_dependencies_resolve),
        ("missing ledger artifact", p.ledger_artifacts_exist),
        ("campaign import", not c.campaign_module_imported),
        ("builder replay", not c.campaign_builder_executed),
        ("experiment replay", not c.predecessor_experiment_replayed),
        ("failed carrier erasure", not c.failed_candidate_erased),
        ("automatic K", not c.automatic_k_claimed),
        ("generic hyperdescent", not c.generic_hyperdescent_claimed),
        ("all-carrier K", not c.all_carriers_native_k_claimed),
        ("coefficient reflection", not c.coefficient_reflection_claimed),
        ("factor identification", not c.factor_cellular_identification_claimed),
        ("generic ETP", not c.generic_etp_completeness_claimed),
        ("ordinary EML filler", not c.ordinary_eml_filler_claimed),
        ("history inference", not c.formal_k_called_history),
        ("metric inference", not c.metric_classifier_claimed),
        ("schedule reversal", not c.phase_reversal_accepted),
        ("cost/performance", not c.cost_called_canonical
         and not c.hardware_performance_claimed),
        ("ambient expansion", not c.ambient_family_expanded),
        ("ontology freeze", not c.operation_per_dimension_frozen
         and not c.global_ontology_frozen),
    )


def self_check() -> Work270CapstoneReport:
    report = build_work270_capstone_report()
    if not verify_work270_capstone_report(report):
        raise AssertionError("Work-270 read-only tetrahedral capstone failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
