"""Read-only Work-216 synthesis for typed resolution base change.

The capstone validates frozen Work-205--215 sources, gates, reports, commits,
and Theory-12 publication surfaces by hash.  It imports no predecessor work
module, executes no predecessor experiment, and rebuilds no predecessor
report.  Its content is a compact evidence atlas, not an ontology.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


WORK216_IDENTIFIER = "Coh_poly/work216-resolution-base-change-capstone/v1"
EXPECTED_REPORT_DIGEST = "a1b757360c9c2f0300bfa31b67ae0be82c95fb34487049f36110dcdee9d7045e"

CAMPAIGN_COMMITS = (
    (205, "d55506ddd1f5e6eb3f424e1bf805a7e408133bae"),
    (206, "8035219174b16982b3a729f7303ef74c635eb3e6"),
    (207, "d59a5139c803c5b649ebdfe1f50c71f5be70e38a"),
    (208, "278003275e4b50ddcb2ea2e62a6cc7172cf634bb"),
    (209, "b9af7a5bdae5b3c490b476e033d1bdf553f73459"),
    (210, "a9b29ef7012970a1ce57b09ed74e1054bf905e80"),
    (211, "0b447de101e9efc842e04b6a3bff53862b30003d"),
    (212, "4e3ef56204c95492ec526b898828251a3ed03a6f"),
    (213, "2d627726cf16ba1ba8f539f77ecc1337c79a167b"),
    (214, "cc1325e2c57549d302e2d537ffa372db2441b112"),
    (215, "5f882b938287bf7c42aa379cdece26ec1ca5d385"),
)

SOURCE_PINS = (
    ("apoly/resolution_base_change_charter.py",
     "dbc8cf1ab0ef6ddcb50f95fe99ce21ccb6147b35101c6bf896c82d040475574f"),
    ("apoly/factor_resolution_base_change.py",
     "74be99a2fcc93c3125d7860cb6be42ee1deee98539226e3a669c64f8d697843f"),
    ("apoly/eml_resolution_base_change.py",
     "fd1a4b8f9860276abb825944af6eaedfc8d23edc0c9d4655f2a73a97c2c54e52"),
    ("apoly/interacting_indexed_base_change.py",
     "d595d46e87c2d426f7830f9bcc1aac40361681c7e02069805a6993629125ecdf"),
    ("apoly/branch_diagonal_base_change.py",
     "41f0068113d1f85122d2292b833fc35632f29b247045e2a4a854a1edbc04141d"),
    ("apoly/peiffer_additive_extension.py",
     "b0bfe6e34d95fd31b4ae1b20fe2afe55cf4881ad4f4434f56e01ddd6b0e3e284"),
    ("apoly/copy_conormal_factor_separator.py",
     "882b0a546b7f828988f747f6630a20aafbab36b14d9d629192175bb8aa907052"),
    ("apoly/target_specific_extraction.py",
     "25ba3d6f5b2546b6bd1c472cb4a8e8b9526be2c5e295c0c362325554cc2e4e3d"),
    ("apoly/base_change_evidence_tournament.py",
     "9dd945da172517c2e4566fb86fe396538c8ace72c2167a9471f665af611af60c"),
    ("apoly/typed_resolution_base_change_theorem.py",
     "eaa4070985d2a32561dca53106140b404de520f7262b834236d2c0714d732674"),
    ("apoly/typed_resolution_base_change_review.py",
     "ab46996dbc9e84b2f6492dcc4ae61ecdfa825ebdd307b2d8d8100abfb121c266"),
)

GATE_PINS = (
    ("experiments/exp220_resolution_base_change_charter.py",
     "fd572d4e98562483cc9910bf85bc439ad709abf415611512589cf88a67a828ae"),
    ("experiments/exp221_factor_resolution_base_change.py",
     "e48351ec0b51b999428939a82c50ea7eec5a8dff6809e031aa144cc875b30b5b"),
    ("experiments/exp222_eml_resolution_base_change.py",
     "8d7f139df1a438c3afb71474e5f149105bed55b90d15be71fe06d0ce8196a85f"),
    ("experiments/exp223_interacting_indexed_base_change.py",
     "b075c7d05ca88bf91c7018bf15d11d0e54c85f2e9512255f7f90544077d11b9e"),
    ("experiments/exp224_branch_diagonal_base_change.py",
     "682c33eab19256683e24d61fe2ac399272679e1951648ef85e1b414a273526ec"),
    ("experiments/exp225_peiffer_additive_extension.py",
     "e1126d7895d194a2ffe248def30e1321485129609e1293ad00bdb759a78284c1"),
    ("experiments/exp226_copy_conormal_factor_separator.py",
     "e36dd59b8de744c1e3a39b91a300270f6c0f71b0ce8cdfdb6572749d432967a7"),
    ("experiments/exp227_target_specific_extraction.py",
     "7997f7e2b9ad9e5413d749a82f4d758b819e925b518804024dc7e2f9422c6886"),
    ("experiments/exp228_base_change_evidence_tournament.py",
     "19847937a23637b8bdc8eba2958596c75df7edd2019e9aa785b08bb153ee9c0d"),
    ("experiments/exp229_typed_resolution_base_change_theorem.py",
     "6c4dd581aebc6689687ccea253e5a6c63d5d13706aacb58eeaa8cc617c09a996"),
    ("experiments/exp230_typed_resolution_base_change_review.py",
     "e8a447209a8f7d7c9cd99a77feb5bbc7da86bb374b4d7383769b0455cd52b671"),
)

REPORT_PINS = (
    ("work-205.md", "ba6e87742cbf05c5c03b839a120a8debdb27c8f0880e73fd1d71f32362b02b28"),
    ("work-206.md", "5e6c10bee76d66c198ffd7131c86bb7cccddfec6c355cbbd6ef831e98924ac1b"),
    ("work-207.md", "ba4abbaa59e7538ace85cc44a6b49a1be0ac6b9671b387bf851b4bfb41a4a560"),
    ("work-208.md", "52a48b5d1f5883e02d872b2f4acfdac443361fb7304cf5d3af5b7e5b45cd817b"),
    ("work-209.md", "854867992f2983c0162c0811cefa38c4bab389fb39935f2422e3b2460d8d3ea4"),
    ("work-210.md", "baeaa7adbc710eb2fe1161777d3e9a64c199094d19ec0ee2bde37035743d2e8d"),
    ("work-211.md", "fdfcd947acbc5a7e4b918df1c95b3e705658fc8fe0b3cd12f5b3cbf5cffc6a6e"),
    ("work-212.md", "858d170a7e985e57661775aa93a2e6e3e57d6da66c47fd765eb445a7aa7f7005"),
    ("work-213.md", "7d06b12f46e061f08890691e93879dabe490a9ecea5f7acd8d62e9e0282a16f0"),
    ("work-214.md", "c1f364368975ad76f01ae34d0034736adc39663824dbc4154e6a74bdd4c5c4a3"),
    ("work-215.md", "862b3de739bf9c87a5d82d7b0c376ca692e6e316329c500ee129ff7f0740fe28"),
)

DOCUMENT_PINS = (
    ("theory-11.md",
     "6da62cedb068579afe5b2c9a9d4dfba0bb2e4edda795ce9b838e944ddd58941d"),
    ("theorem-ledger-11.json",
     "19ac483439f9be0cf812f0928dadd9e9684f016ba09c74f9beceacaa6a48e0bd"),
    ("base-change-atlas.md",
     "372811f27389a29faf92762bbe9bae577b9f33513be1649e3dbfe840171cea8f"),
    ("theory-12.md",
     "9db35fa5e4930a03286c7f799ff136ec2465838601b23d584803559e6088ae92"),
    ("theorem-ledger-12.json",
     "ced7052131bbd44a4f24b03cacc1075d491e922770e9b003e0554e34566f6e4a"),
)

REPORT_SURFACES = (
    (205, "Coh_poly/work205-resolution-base-change-charter/v1",
     "8929b8d5b6d012cf307d775c1e7acc9adea2354d1fcf68b6671a203eea20c0aa"),
    (206, "Coh_poly/work206-factor-resolution-base-change/v1",
     "c2e4c3ae0fdc37bd236a1bc378f5e0c7c4f8f3bb150f3f3fc3255f31094ab164"),
    (207, "Coh_poly/work207-eml-resolution-base-change/v1",
     "1ee49a86913d92af66eb19cee7d6e377d9aa89078b8b0f9b40343850a63b3301"),
    (208, "Coh_poly/work208-interacting-indexed-base-change/v1",
     "77b23195b7a0778d4efa7ccb031047b95d4386ad3a588fc373e8bb6968a9f01e"),
    (209, "Coh_poly/work209-branch-diagonal-base-change/v1",
     "1f981d72a16024c9cc8345535ea2a1d9612de303db4fd56f27da1a7bb7398be8"),
    (210, "Coh_poly/work210-peiffer-additive-extension/v1",
     "ac72bd1fe46f8aa030eb0efd05a8ebc725d5a3f480c4ab0dcdb1facaf6a0bbfe"),
    (211, "Coh_poly/work211-copy-conormal-factor-separator/v1",
     "f23fbdb89b86450d028c8574af3b00153f0421989460bce7450f179369879720"),
    (212, "Coh_poly/work212-target-specific-extraction/v1",
     "ca08d90682198aae14aaed0cb1590e1888b948d83b0db3bf9a7f91e3f34a1868"),
    (213, "Coh_poly/work213-base-change-evidence-tournament/v1",
     "6752069f0a670277738972dcca98f4acf0689a4c1610eb77476e94632814862c"),
    (214, "Coh_poly/work214-typed-resolution-base-change-theorem/v1",
     "3c5f073b6823b147b60fae84934ddf6945492953f291b044f76f38ec1846f874"),
    (215, "Coh_poly/work215-typed-resolution-base-change-clean-review/v1",
     "a2c38b01f84493930674c33b7092cf4d652bf7f7e13f0a514025b9e4dc847549"),
)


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
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


@dataclass(frozen=True, slots=True)
class CampaignArtifact:
    work: int
    commit: str
    report_identifier: str
    report_digest: str
    source_path: str
    source_sha256: str
    frozen_without_replay: bool


@dataclass(frozen=True, slots=True)
class ResolutionSector:
    identifier: str
    works: tuple[int, ...]
    vertical_form: str
    kernel_result: str
    cone_result: str
    load_bearing_control: str


@dataclass(frozen=True, slots=True)
class PromotedLaw:
    identifier: str
    hypotheses: tuple[str, ...]
    conclusion: str
    proof_anchor: str
    generic_finite_free_z: bool
    carrier_identity_required: bool


@dataclass(frozen=True, slots=True)
class DecorationLane:
    identifier: str
    positive_result: str
    obstruction: str
    relation_to_base_change: str
    inferred_by_chain_theorem: bool


@dataclass(frozen=True, slots=True)
class ReopenableBoundary:
    identifier: str
    falsifier: str
    reopening_datum: str
    permanent_impossibility: bool


@dataclass(frozen=True, slots=True)
class LineageRelation:
    identifier: str
    new_strength: str
    current_bridge: str
    next_transport: str


@dataclass(frozen=True, slots=True)
class CapstoneControls:
    predecessor_module_imported: bool
    predecessor_experiment_executed: bool
    predecessor_report_rebuilt: bool
    theory11_mutated: bool
    ledger11_mutated: bool
    carrier_identity_inferred: bool
    semantic_square_called_chain_square: bool
    commuting_square_called_equivalence_without_vertical_data: bool
    branch_inferred_from_chain_theorem: bool
    proof_constructor_inferred_from_chain_theorem: bool
    factor_completeness_inferred: bool
    cost_made_canonical: bool
    disjoint_family_called_interacting: bool
    ambient_family_enumerated: bool
    dimension_made_operation_ontology: bool


@dataclass(frozen=True, slots=True)
class Work216CapstoneReport:
    identifier: str
    campaign_commits: tuple[tuple[int, str], ...]
    source_pins: tuple[tuple[str, str], ...]
    gate_pins: tuple[tuple[str, str], ...]
    report_pins: tuple[tuple[str, str], ...]
    document_pins: tuple[tuple[str, str], ...]
    report_surfaces: tuple[tuple[int, str, str], ...]
    artifacts: tuple[CampaignArtifact, ...]
    sectors: tuple[ResolutionSector, ...]
    promoted_laws: tuple[PromotedLaw, ...]
    decorations: tuple[DecorationLane, ...]
    boundaries: tuple[ReopenableBoundary, ...]
    lineages: tuple[LineageRelation, ...]
    controls: CapstoneControls
    ledger_record_count: int
    ledger_status_counts: tuple[tuple[str, int], ...]
    campaign_artifact_count: int
    sector_count: int
    generic_law_count: int
    indexed_corollary_count: int
    decoration_count: int
    boundary_count: int
    lineage_count: int
    central_result: str
    next_frontier: str
    governing_rule: str
    digest: str


def _artifacts() -> tuple[CampaignArtifact, ...]:
    commits = dict(CAMPAIGN_COMMITS)
    surfaces = {work: (identifier, digest)
                for work, identifier, digest in REPORT_SURFACES}
    sources = dict(zip(range(205, 216), SOURCE_PINS, strict=True))
    return tuple(CampaignArtifact(
        work, commits[work], surfaces[work][0], surfaces[work][1],
        sources[work][0], sources[work][1], True,
    ) for work in range(205, 216))


SECTORS = (
    ResolutionSector(
        "factor-subdivision", (206, 211),
        "compatible geometric subdivision/collapse deformation retract",
        "(2,2) coarse kernel retracts from (4,4) refined kernel",
        "(2,5,3) coarse cone retracts from (3,9,6) refined cone",
        "valid vertical target quasi-isomorphism has rank-one square defects",
    ),
    ResolutionSector(
        "guarded-eml-split", (207,),
        "strict unimodular target-plus-kernel chain isomorphism",
        "integral kernel isomorphism at ranks (2,3,1)",
        "integral cone isomorphism at ranks (3,7,5,1)",
        "triangular chain automorphism has defect ranks (1,1,0)",
    ),
    ResolutionSector(
        "interacting-indexed-factor", (208, 214),
        "objectwise compatible retract on incidence-closed observations",
        "all ten finite kernel transports succeed",
        "all ten finite cone transports succeed with at most 164 cells",
        "copied blocks change H0 and an unclosed observation loses a boundary",
    ),
)

PROMOTED_LAWS = (
    PromotedLaw(
        "strict-isomorphism-base-change",
        ("four finite free Z-chain complexes", "two horizontal chain folds",
         "two vertical chain isomorphisms with inverses", "strict fold square"),
        "vertical maps restrict to kernel isomorphisms and induce block-diagonal cone isomorphisms",
        "kernel reduction GRk=SFk=0 and three cone block identities",
        True, False,
    ),
    PromotedLaw(
        "compatible-retract-base-change",
        ("strict forward and collapse fold squares", "PI=id",
         "id-IP=dH+Hd", "fold-compatible homotopies"),
        "I,P,H restrict to a kernel retract and lift to a cone retract",
        "cone homotopy diag(H_shared,-H_rich), with off-diagonal H_shared G-G H_rich",
        True, False,
    ),
    PromotedLaw(
        "incidence-closed-indexed-corollary",
        ("symbolic cyclic factor schema", "finite requested blocks",
         "boundary closure J union (J+1)", "objectwise retract hypotheses"),
        "every released finite closed observation inherits compatible kernel and cone retracts without ambient scans",
        "ten applications including empty and trillion-ambient observations",
        False, False,
    ),
)

DECORATIONS = (
    DecorationLane(
        "branch-local-system", "simultaneous deck transport has exact affine EML value and jet correction",
        "one-sided values differ by plus/minus pi*i despite first-jet agreement",
        "candidate local-system coefficient field on a future coherent square", False),
    DecorationLane(
        "proof-etp", "one literal Peiffer constructor lowers the relative proof cokernel to Z^2",
        "native square and triangle classes remain",
        "model for a supplied proof-relevant comparison 2-cell", False),
    DecorationLane(
        "factor-conormal", "COPY is coordinate-prime with rank-one conormal and exact normal coefficients",
        "modular Newton refinements retain collisions at coefficients 7 and 31",
        "separately transported boundary-module decoration", False),
    DecorationLane(
        "target-extraction", "typed filtering plus two costs yields opposite exact EML representatives",
        "the semantic class supplies no canonical cost and shared form fails occurrence audit",
        "observer on the equivalence space after required-interface admission", False),
)

BOUNDARIES = (
    ReopenableBoundary("vertical-without-square", "good vertical maps with nonzero fold-square defect",
                       "strict square or specified chain homotopy", False),
    ReopenableBoundary("square-without-equivalence", "commuting weak square changes cone homology",
                       "vertical isomorphism, retract, or sufficient derived data", False),
    ReopenableBoundary("wrong-cone-sign", "plus shifted-source homotopy fails in two degrees",
                       "a different cone convention with consistently transported signs", False),
    ReopenableBoundary("disjoint-is-interacting", "copied adjacent blocks change H0 from one to two",
                       "literal common state, edge, or face", False),
    ReopenableBoundary("observation-without-halo", "state 4 escapes the requested boundary",
                       "incidence closure or another proved observation functor", False),
    ReopenableBoundary("jet-determines-branch", "first jets agree while values differ by pi*i",
                       "branch-local constant or monodromy field", False),
    ReopenableBoundary("proof-from-square", "native proof classes survive Peiffer repair",
                       "signature/non-Boolean adapters and constructors", False),
    ReopenableBoundary("factor-completeness", "modular collisions at 7 and 31",
                       "separating theorem on a declared class", False),
    ReopenableBoundary("canonical-cost", "compute and fanout algebras choose opposite winners",
                       "fixed target and validated resource algebra", False),
    ReopenableBoundary("dimension-ontology", "same-dimensional branch, proof, native, and chain cells have different admission",
                       "an equivalence preserving all typed fields", False),
)

LINEAGES = (
    LineageRelation(
        "polynomial", "integral native geometry now has a generic transport law available for fold resolutions",
        "factor/COPY star is the first polynomial-sector resolution witness",
        "apply coherent base change to a larger native triangle-square carrier"),
    LineageRelation(
        "factor", "geometric resolution transport and conormal algebra coexist on one fold square",
        "subdivision fixes delta, [delta], z, and -y",
        "transport nontrivial coefficient modules and factor observers"),
    LineageRelation(
        "eml", "uniform analytic syntax admits a strict integral presentation change",
        "displayed diamond to target-plus-kernel split",
        "combine corrected homotopy squares with branch/sheaf semantics"),
    LineageRelation(
        "etp", "a higher constructor demonstrably kills one relative boundary class",
        "literal Peiffer cell with typed orientation",
        "use proof cells as coherence witnesses between comparison squares"),
    LineageRelation(
        "work2", "colored occurrence and missing-joint topology remain exact interaction controls",
        "shared-incidence versus copied-family distinction",
        "build a Work2 resolution square carrying joint-history data"),
    LineageRelation(
        "hdag", "resolution-sensitive cones now have a theorem template for comparison",
        "fold is retained as the common typed morphism",
        "construct discrete-to-transition vertical maps and measure the square defect"),
    LineageRelation(
        "object-per-dimension", "dimension now records level of relation while decoration records meaning",
        "fold squares, homotopies, Peiffer cells, and cocycles are distinct higher relations",
        "compose homotopy-corrected squares and seek a secondary coherence cell"),
)

LEDGER_IDS = {
    "integration.resolution-base-change-charter-v1",
    "homology.factor-subdivision-base-change-v1",
    "algebra.copy-conormal-subdivision-transport-v1",
    "homology.good-vertical-maps-force-fold-square-v1",
    "homology.guarded-eml-strict-base-change-v1",
    "homology.chain-isomorphism-terminal-agreement-force-square-v1",
    "compiler.interacting-indexed-factor-resolution-v1",
    "topology.equal-local-semantics-determine-incidence-v1",
    "topology.unclosed-index-observation-is-subcomplex-v1",
    "topology.branch-affine-eml-diagonal-equivariance-v1",
    "calculus.first-jet-agreement-determines-branch-value-v1",
    "proof.additive-peiffer-constructor-v1",
    "proof.relative-defect-after-peiffer-repair-v1",
    "algebra.copy-coordinate-prime-conormal-v1",
    "algebra.modular-newton-factor-completeness-v1",
    "compiler.typed-target-specific-extraction-v1",
    "compiler.semantic-class-determines-canonical-extraction-v1",
    "integration.base-change-evidence-tournament-v1",
    "homology.typed-resolution-base-change-v1",
    "compiler.incidence-closed-indexed-base-change-v1",
    "integration.typed-base-change-independent-promotion-v1",
    "integration.typed-resolution-transport-atlas-v1",
}


def build_work216_capstone_report() -> Work216CapstoneReport:
    return _seal(Work216CapstoneReport(
        WORK216_IDENTIFIER, CAMPAIGN_COMMITS, SOURCE_PINS, GATE_PINS,
        REPORT_PINS, DOCUMENT_PINS, REPORT_SURFACES, _artifacts(), SECTORS,
        PROMOTED_LAWS, DECORATIONS, BOUNDARIES, LINEAGES,
        CapstoneControls(False, False, False, False, False, False, False,
                          False, False, False, False, False, False, False,
                          False),
        22, (("computed", 2), ("definition", 3), ("proved", 10),
             ("refuted", 7)), 11, 3, 2, 1, 4, 10, 7,
        "compatible typed fold squares transport kernel and mapping-cone resolutions",
        "homotopy-coherent decorated base change with composable correction cells",
        "freeze evidence, not ontology", "",
    ))


def _pins_valid(pins) -> bool:
    return all((_root() / path).is_file() and _sha(path) == expected
               for path, expected in pins)


def _reports_contain_surfaces() -> bool:
    for work, identifier, digest in REPORT_SURFACES:
        text = (_root() / f"work-{work}.md").read_text()
        if identifier not in text or digest not in text:
            return False
    return True


def _ledger_valid() -> bool:
    ledger = json.loads((_root() / "theorem-ledger-12.json").read_text())
    records = ledger.get("records", ())
    counts: dict[str, int] = {}
    for row in records:
        counts[row["status"]] = counts.get(row["status"], 0) + 1
    predecessor = ledger.get("immutable_predecessor", {})
    successor = ledger.get("successor", {})
    return (
        ledger.get("schema_version") == 12
        and ledger.get("updated_after_work") == 216
        and ledger.get("campaign") == "interacting-resolution-base-change/v1"
        and predecessor.get("theory_sha256") == DOCUMENT_PINS[0][1]
        and predecessor.get("ledger_sha256") == DOCUMENT_PINS[1][1]
        and predecessor.get("mutation_permitted") is False
        and successor.get("theory_surface") == "theory-12.md"
        and successor.get("atlas_surface") == "base-change-atlas.md"
        and len(records) == 22
        and {row["id"] for row in records} == LEDGER_IDS
        and tuple(sorted(counts.items()))
            == (("computed", 2), ("definition", 3), ("proved", 10),
                ("refuted", 7))
        and all(row.get("scope") and row.get("artifacts") and row.get("nonclaims")
                for row in records)
        and all(row.get("evidence") for row in records[:-1])
        and records[-1].get("id") == "integration.typed-resolution-transport-atlas-v1"
    )


def _document_anchors_valid() -> bool:
    atlas = (_root() / "base-change-atlas.md").read_text()
    theory = (_root() / "theory-12.md").read_text()
    return (
        "## 1. What was promoted" in atlas
        and "## 4. Seven-lane evidence table" in atlas
        and "## 7. Reopening register" in atlas
        and "## 8. Highest-value next frontier" in atlas
        and "### Theorem 12.6.1 — strict-isomorphism base change" in theory
        and "### Theorem 12.6.2 — compatible-deformation-retract base change" in theory
        and "### Theorem 12.7.1 — bounded lazy indexed corollary" in theory
        and "## 13. Object-per-dimension after base change" in theory
        and "## 15. Transfer to Work2 and HDAG fold theory" in theory
        and "## 16. Highest-value successor campaign" in theory
    )


def verify_work216_capstone_report(report: Work216CapstoneReport, *,
                                    check_files=True,
                                    check_expected_digest=True) -> bool:
    try:
        if type(report) is not Work216CapstoneReport \
                or report.identifier != WORK216_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE" \
                and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if (report.campaign_commits, report.source_pins, report.gate_pins,
                report.report_pins, report.document_pins,
                report.report_surfaces) != (CAMPAIGN_COMMITS, SOURCE_PINS,
                GATE_PINS, REPORT_PINS, DOCUMENT_PINS, REPORT_SURFACES):
            return False
        if check_files and not (_pins_valid(SOURCE_PINS) and _pins_valid(GATE_PINS)
                and _pins_valid(REPORT_PINS) and _pins_valid(DOCUMENT_PINS)
                and _reports_contain_surfaces() and _ledger_valid()
                and _document_anchors_valid()):
            return False
        if tuple(row.work for row in report.artifacts) != tuple(range(205, 216)) \
                or not all(row.frozen_without_replay for row in report.artifacts):
            return False
        if tuple(row.identifier for row in report.sectors) != (
                "factor-subdivision", "guarded-eml-split",
                "interacting-indexed-factor"):
            return False
        if tuple(row.identifier for row in report.promoted_laws) != (
                "strict-isomorphism-base-change",
                "compatible-retract-base-change",
                "incidence-closed-indexed-corollary"):
            return False
        if sum(row.generic_finite_free_z for row in report.promoted_laws) != 2 \
                or any(row.carrier_identity_required for row in report.promoted_laws):
            return False
        if tuple(row.identifier for row in report.decorations) != (
                "branch-local-system", "proof-etp", "factor-conormal",
                "target-extraction") \
                or any(row.inferred_by_chain_theorem for row in report.decorations):
            return False
        if len(report.boundaries) != 10 \
                or any(row.permanent_impossibility or not row.reopening_datum
                       for row in report.boundaries):
            return False
        if tuple(row.identifier for row in report.lineages) != (
                "polynomial", "factor", "eml", "etp", "work2", "hdag",
                "object-per-dimension") \
                or any(not row.current_bridge or not row.next_transport
                       for row in report.lineages):
            return False
        if any(asdict(report.controls).values()):
            return False
        return (
            (report.ledger_record_count, report.ledger_status_counts,
             report.campaign_artifact_count, report.sector_count,
             report.generic_law_count, report.indexed_corollary_count,
             report.decoration_count, report.boundary_count,
             report.lineage_count)
            == (22, (("computed", 2), ("definition", 3), ("proved", 10),
                     ("refuted", 7)), 11, 3, 2, 1, 4, 10, 7)
            and report.central_result
                == "compatible typed fold squares transport kernel and mapping-cone resolutions"
            and report.next_frontier
                == "homotopy-coherent decorated base change with composable correction cells"
            and report.governing_rule == "freeze evidence, not ontology"
        )
    except (AttributeError, IndexError, KeyError, OSError, TypeError, ValueError):
        return False


def focused_attacks(report=None):
    report = report or build_work216_capstone_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("artifact-shortfall", replace(report, campaign_artifact_count=10,
                                       digest=""), True),
        ("sector-shortfall", replace(report, sectors=report.sectors[:-1],
                                     digest=""), True),
        ("generic-law-shortfall", replace(report, generic_law_count=1,
                                          digest=""), True),
        ("carrier-identity", replace(report, promoted_laws=(replace(
            report.promoted_laws[0], carrier_identity_required=True),
            *report.promoted_laws[1:]), digest=""), True),
        ("decoration-inferred", replace(report, decorations=(replace(
            report.decorations[0], inferred_by_chain_theorem=True),
            *report.decorations[1:]), digest=""), True),
        ("boundary-frozen", replace(report, boundaries=(replace(
            report.boundaries[0], permanent_impossibility=True),
            *report.boundaries[1:]), digest=""), True),
        ("reopening-erased", replace(report, boundaries=(replace(
            report.boundaries[0], reopening_datum=""),
            *report.boundaries[1:]), digest=""), True),
        ("predecessor-import", replace(report, controls=replace(
            report.controls, predecessor_module_imported=True), digest=""), True),
        ("predecessor-replay", replace(report, controls=replace(
            report.controls, predecessor_experiment_executed=True), digest=""), True),
        ("predecessor-rebuild", replace(report, controls=replace(
            report.controls, predecessor_report_rebuilt=True), digest=""), True),
        ("theory11-mutation", replace(report, controls=replace(
            report.controls, theory11_mutated=True), digest=""), True),
        ("semantic-is-chain", replace(report, controls=replace(
            report.controls, semantic_square_called_chain_square=True), digest=""), True),
        ("weak-square-equivalence", replace(report, controls=replace(
            report.controls, commuting_square_called_equivalence_without_vertical_data=True),
            digest=""), True),
        ("branch-inferred", replace(report, controls=replace(
            report.controls, branch_inferred_from_chain_theorem=True), digest=""), True),
        ("cost-canonical", replace(report, controls=replace(
            report.controls, cost_made_canonical=True), digest=""), True),
        ("dimension-ontology", replace(report, controls=replace(
            report.controls, dimension_made_operation_ontology=True), digest=""), True),
        ("frontier-drift", replace(report, next_frontier="universal ontology",
                                   digest=""), True),
    )
    return tuple((label, not verify_work216_capstone_report(
        _seal(candidate) if reseal else candidate,
        check_files=False, check_expected_digest=False,
    )) for label, candidate, reseal in mutations)


def self_check() -> Work216CapstoneReport:
    report = build_work216_capstone_report()
    if not verify_work216_capstone_report(report):
        raise AssertionError("Work216 capstone verification failed")
    if not all(rejected for _label, rejected in focused_attacks(report)):
        raise AssertionError("Work216 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print(result.digest)
