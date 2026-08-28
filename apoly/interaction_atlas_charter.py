"""Work 193 executable charter for the Interacting Semantic Carrier Atlas.

This module freezes the evidence boundary for Works 193--204.  It specifies
two shared panels, a neutral displayed-totalization candidate, orthogonal
probe lanes, exact cell-admission and adapter obligations, a preregistered
tournament, and falsifiers.  It constructs no totalization, interacting
carrier, branch object, proof filler, factor invariant, or global ontology.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from enum import Enum
import hashlib
import json
from pathlib import Path


__all__ = [
    "WORK193_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "EvidenceState",
    "PanelKind", "ProbeKind", "ArtifactPin", "DocumentPin",
    "InteractionField", "PanelSpec", "AdapterObligation",
    "CellAdmissionRule", "ControlFixture", "ProbeLane",
    "TournamentCriterion", "PromotionRule", "Falsifier",
    "Work193InteractionAtlasCharterReport", "SOURCE_PINS", "DOCUMENT_PINS",
    "INTERACTION_FIELDS", "PANELS", "ADAPTER_OBLIGATIONS",
    "CELL_ADMISSION_RULES", "CONTROL_FIXTURES", "PROBE_LANES",
    "TOURNAMENT_CRITERIA", "PROMOTION_RULES", "FALSIFIERS",
    "build_work193_interaction_atlas_charter_report",
    "verify_work193_interaction_atlas_charter_report", "focused_attacks",
    "self_check",
]


WORK193_IDENTIFIER = "Coh_poly/work193-interaction-atlas-charter/v1"
EXPECTED_REPORT_DIGEST = "881d6bc5e656989067e669fedcdc04540ade2b5d322599bd79a0bd4443a129bb"


class EvidenceState(str, Enum):
    PRESENT = "present-on-pinned-evidence"
    TARGET = "construction-target"
    OPTIONAL = "optional-typed-field"
    CONTROL = "negative-control-present"
    DEFERRED = "deferred-until-tournament"


class PanelKind(str, Enum):
    ALGEBRAIC = "algebraic-distributivity-copy"
    ANALYTIC = "analytic-eml-root-log"


class ProbeKind(str, Enum):
    DISPLAYED = "displayed-totalization"
    NATIVE = "native-directed-incidence"
    BRANCH = "branch-local-system"
    PROOF = "etp-proof-boundary"
    FACTOR = "valuation-factor-geometry"
    FOLD = "fold-relative-topology"
    METRIC = "metric-stability-cost"


@dataclass(frozen=True, slots=True)
class ArtifactPin:
    work: int
    path: str
    sha256: str
    report_identifier: str
    report_digest: str
    role: str


SOURCE_PINS = (
    ArtifactPin(
        126, "apoly/proof_relevant_derivations.py",
        "9e7e3a758d52a17df604a0f04f4f4ce4185e7c2af543a43f82b53cec0fb9cd75",
        "work126/proof-relevant-selected-panel/v1",
        "43ba4f0267f2ba5d0c707d29a3a5cfb9f5b6809977bc1cc4f57e107eb3b6f50d",
        "literal ETP derivations and proof constructors",
    ),
    ArtifactPin(
        136, "apoly/joint_display_work136.py",
        "1e818af7455353cdeae1a1dfc1058cdb22759308010622f0e90c1bab48236c15",
        "Coh_poly/work136-joint-display/v1",
        "8aae3b11a47c68a7397c8a87b540bad46f8385e719b06add16def2e24c63627c",
        "pairwise-without-joint source-history control",
    ),
    ArtifactPin(
        144, "apoly/colored_factorization_fibers.py",
        "0500aa629c9d7825b04c8daed1c5f8c3440371e88b213e6070a7e323a7d61951",
        "Coh_poly/work144-colored-factorization-fibers/v1",
        "646848640044ec50d5dfdf2027ba061ce5ee6475e3198e71a4aaabaf7552a505",
        "coupled-color missing-filler and factorization control",
    ),
    ArtifactPin(
        150, "apoly/root_eml_branch_cover.py",
        "a250546aed5dc6e47965ec0fe377e039d786d5b658c3d07acfe61670fff66fca",
        "Coh_poly/work150-root-eml-branch-cover/v1",
        "0610f42701a7e10f8820d260b942389325fc2605769a82c516726835a1e01f15",
        "local root relation, cover, EML macro, branch, and jet panel",
    ),
    ArtifactPin(
        151, "apoly/factor_graph_adapter.py",
        "a59af65fe745cfeb59d51cf812f398d4131bd12a64d42ac97c7f453baa87a4f2",
        "Coh_poly/work151-factor-graph-adapter/v1",
        "a2822ab3e574e13a8aaa35cb83cae7920206f42113f09946010f40bc1b05bf83",
        "factored, shared, fresh, and explicit-COPY boundary semantics",
    ),
    ArtifactPin(
        166, "apoly/hdag_typed_transfer.py",
        "a029a69a80f2584e627729ead7aad4ee13c0b7d4ff2e12abae0c01df97fbeab0",
        "Coh_poly/work166-hdag-typed-transfer/v1",
        "6411241cc7e868f045f2d3c635ab84ac789769d96a7c93edb57ded8de6bdb9a3",
        "bounded HDAG realization folds and joint-history controls",
    ),
    ArtifactPin(
        183, "apoly/factor_semantic_state.py",
        "fdbdb38ef6cd21011886171f53cc9f2e4d87fde7df0065fb591ce8d31e0558d7",
        "Coh_poly/work183-factor-semantic-state/v1",
        "1623bdd17f9a199b150c571fec090a5004b07bb858184f339df794be22060b2f",
        "literal factor semantic-state functor",
    ),
    ArtifactPin(
        184, "apoly/eml_semantic_state.py",
        "8641195b076936457a580c3e36129f80465d402913685bd16e0620f069e63cdc",
        "Coh_poly/work184-eml-semantic-state/v1",
        "44490f83fc9fb52004b69dfa9be4f54e7681ee9e299d0c4dc75f30b97f3b0353",
        "guarded EML functors and noninjective sharing fold",
    ),
    ArtifactPin(
        186, "apoly/semantic_proof_comparisons.py",
        "a4a5c07dcf2accb856307ef9fecf6a47da9cbc0b773ba67317d27894b195f5da",
        "Coh_poly/work186-semantic-proof-comparisons/v1",
        "c6aca818abc24b47e3526665a278bd4d6a0508e7e89806d2b1c95d40b7af7210",
        "semantic-cell versus proof-cell admission boundary",
    ),
    ArtifactPin(
        187, "apoly/nonboolean_candidate_tournament.py",
        "cae7037967920b27be8d3bd7c5e4fa0383cdacc263137edecff7f06ed0fca746",
        "Coh_poly/work187-nonboolean-candidate-tournament/v1",
        "53299a05c9277de4ef52f7041afb760b2dcdce79a64bb31c97c1ae30fa65084e",
        "complete native Work-44 candidate inventory",
    ),
    ArtifactPin(
        188, "apoly/nonboolean_triangle_geometry.py",
        "a0414735580ffa2c7767667cb87d81e4e8d3f88912f41cb92cc4d259df9d87c1",
        "Coh_poly/work188-nonboolean-triangle-geometry/v1",
        "f804a5f2a6221d7e75ee19cd5537d01b2e8dc5ae83b93967e5669496025491a1",
        "oriented overlap triangle and local Stokes identity",
    ),
    ArtifactPin(
        189, "apoly/nonboolean_native_carrier.py",
        "87a478a0b2fba8d9e5935a2c22660ab1512e31a4c192173de6e43f6f778c8391",
        "Coh_poly/work189-nonboolean-native-carrier/v1",
        "646966e8dc2b848a132a16bf48329a6171fe8c86813a7de8d0aec91bf4447549",
        "native-carrier topology, links, Hodge, and metric fork",
    ),
    ArtifactPin(
        192, "apoly/semantic_state_geometry_synthesis.py",
        "8e549002365a0e68903faf8dbe1536c011867ec23f42d9f2e8ce1c4180bbef7a",
        "Coh_poly/work192-semantic-state-geometry-synthesis/v1",
        "eb929414fa4b99b5de8a3d17b10683b1bbcb78cf8513d91cca92ae47c0862d77",
        "immediate Theory-10 synthesis boundary",
    ),
)


@dataclass(frozen=True, slots=True)
class DocumentPin:
    path: str
    sha256: str
    role: str
    mutation_permitted: bool


DOCUMENT_PINS = (
    DocumentPin(
        "theory-10.md",
        "581ddcf784a87011edd1aeaf1932fe76d0e0f709950281615778f2fae5d35653",
        "immutable predecessor theory", False,
    ),
    DocumentPin(
        "theorem-ledger-10.json",
        "d8c6335474474199482bd019ede18170733177ae4639696954298912e25785b8",
        "immutable predecessor ledger", False,
    ),
)


@dataclass(frozen=True, slots=True)
class InteractionField:
    name: str
    typed_role: str
    admission_policy: str
    target_work: int


INTERACTION_FIELDS = (
    InteractionField("dependency_base", "finite poset P and J(P)", "supplied", 193),
    InteractionField("semantic_state", "guarded functor X:J(P)->C", "already-earned-per-sector", 194),
    InteractionField("displayed_totalization", "objects (I,x) and lifted arrows", "constructed-and-checked", 194),
    InteractionField("projection", "typed map totalization->J(P)", "constructed-not-called-fibration", 194),
    InteractionField("source_history", "occurrence-rich execution witness", "retained-when-supplied", 193),
    InteractionField("joint_display", "jointly realizable patches", "never-inferred-from-pairs", 193),
    InteractionField("representation_fold", "possibly lossy release or sharing map", "typed-components-required", 199),
    InteractionField("native_cell", "supplied directed comparison attachment", "never-inferred", 195),
    InteractionField("semantic_cell", "equal guarded boundary composites", "witnessed", 195),
    InteractionField("proof_cell", "literal proof constructor and boundary adapter", "separately-supplied", 197),
    InteractionField("integral_chain", "oriented cellular boundary over Z", "boundary-squared-checked", 195),
    InteractionField("branch_local_system", "charts, lifts, deck transitions, holonomy", "separately-supplied", 196),
    InteractionField("factor_observable", "valuation/Newton/tropical/COPY datum", "typed-and-incomplete-by-default", 198),
    InteractionField("fold_defect", "kernel, cone, relative class, or collision", "construction-dependent", 199),
    InteractionField("metric_cost", "declared geometry, conditioning, or cost", "never-canonical-by-default", 200),
    InteractionField("symbolic_index", "shared indexed family and observation", "lift-only-after-survival", 202),
    InteractionField("comparison_evidence", "literal map/equality/obstruction certificate", "required-per-arrow", 193),
    InteractionField("evidence_scope", "bounded panel or generic theorem scope", "always-recorded", 193),
)


@dataclass(frozen=True, slots=True)
class PanelSpec:
    identifier: str
    kind: PanelKind
    semantic_anchors: tuple[str, ...]
    representation_views: tuple[str, ...]
    carrier_sources: tuple[str, ...]
    present_evidence: tuple[str, ...]
    construction_targets: tuple[str, ...]
    load_bearing_controls: tuple[str, ...]
    state: EvidenceState


PANELS = (
    PanelSpec(
        "work193/algebraic-panel", PanelKind.ALGEBRAIC,
        ("F3 distributive boundary tensor", "named polynomial release"),
        ("factored", "shared", "fresh occurrences", "explicit COPY"),
        ("Work-44 cell 23", "one supplied adjacent native cell"),
        (
            "27 named solutions versus 81 fresh solutions",
            "COPY is the x_L=x_R zero-defect section",
            "cell 23 has boundary e27+e45-e29",
            "factor Q4 already has a literal semantic-state functor",
        ),
        (
            "select an adjacent supplied cell by exact incidence",
            "share real carrier states or edges",
            "make at least one intermediate semantic state nonconstant",
            "retain an oriented integral boundary and semantic comparison",
        ),
        (
            "Work-144 coupled-color shell remains unfilled",
            "fresh off-diagonal assignments remain semantically defective",
        ),
        EvidenceState.TARGET,
    ),
    PanelSpec(
        "work193/analytic-panel", PanelKind.ANALYTIC,
        ("relation y^2=x", "safe-real or local complex EML macro"),
        ("algebraic relation", "two-sheet cover", "local germs", "expanded/shared EML DAG"),
        ("two slit-plane charts", "EML dependency ideals"),
        (
            "18 released branch records agree locally",
            "first jets equal dy/dx=1/(2y) away from the discriminant",
            "lower overlap carries the deck swap",
            "expanded-to-shared EML is a natural noninjective fold",
        ),
        (
            "totalize branch-labelled semantic states",
            "compose chart transitions around a loop",
            "compare macro, relation, cover, germ, and shared DAG without erasure",
        ),
        (
            "the discriminant (0,0) breaks cover, macro, and jet together",
            "unlabelled local values do not give a global branch",
        ),
        EvidenceState.TARGET,
    ),
)


@dataclass(frozen=True, slots=True)
class AdapterObligation:
    identifier: str
    requirement: str
    failure_if_absent: str
    applies_to: tuple[str, ...]


ADAPTER_OBLIGATIONS = (
    AdapterObligation("A1-typed-ends", "exact source, target, coefficient and mode types", "arrow ill-typed", ("all",)),
    AdapterObligation("A2-domain", "exact nonempty guard or declared total domain", "partiality erased", ("semantic", "branch", "metric")),
    AdapterObligation("A3-base-map", "literal map of dependency bases when bases differ", "no diagram morphism", ("totalization", "fold")),
    AdapterObligation("A4-components", "total typed state components", "endpoint agreement only", ("semantic", "fold")),
    AdapterObligation("A5-naturality", "cover-by-cover commuting squares", "representation change unproved", ("semantic", "fold", "branch")),
    AdapterObligation("A6-token", "occurrence, route, and native-cell tokens retained or explicitly quotiented", "incidence ambiguity", ("native", "fold", "proof")),
    AdapterObligation("A7-chain", "integer matrix satisfying dF=Fd", "topology cannot transfer", ("native", "fold")),
    AdapterObligation("A8-proof", "literal proof constructor with exact boundary adapter", "no proof cell", ("proof",)),
    AdapterObligation("A9-branch", "chart lifts and transition/deck data", "no monodromy statement", ("branch",)),
    AdapterObligation("A10-factor", "declared ring/valuation and completeness scope", "factor observable overclaimed", ("factor",)),
    AdapterObligation("A11-metric", "declared weights, units, and comparison rule", "no intrinsic cost or isometry", ("metric",)),
    AdapterObligation("A12-scope", "evidence scope and absent obligations", "promotion boundary unknown", ("all",)),
)


@dataclass(frozen=True, slots=True)
class CellAdmissionRule:
    cell_kind: str
    required_witnesses: tuple[str, ...]
    forbidden_inference: str


CELL_ADMISSION_RULES = (
    CellAdmissionRule("displayed-cover", ("base cover", "source fiber state", "typed update image"), "object counts do not make arrows"),
    CellAdmissionRule("displayed-comparison", ("supplied base comparison", "compatible lifted boundary", "semantic equality"), "base square alone does not lift a filler"),
    CellAdmissionRule("native-directed", ("source-cell token", "oriented attaching paths", "literal incidence"), "parallel endpoints do not make a native cell"),
    CellAdmissionRule("semantic", ("typed guarded composites", "common exact domain", "equality witness"), "same displayed value is insufficient"),
    CellAdmissionRule("proof", ("proof constructor", "typed boundary adapter", "source proof inventory"), "semantic equality does not make proof rank"),
    CellAdmissionRule("branch", ("local lifts", "transition maps", "composable loop or overlap witness"), "local values do not make monodromy"),
    CellAdmissionRule("integral-chain", ("oriented basis", "integer boundary", "d squared equals zero"), "rational rank is insufficient"),
    CellAdmissionRule("metric", ("length or weight declaration", "validity inequalities", "comparison convention"), "incidence does not choose geometry"),
)


@dataclass(frozen=True, slots=True)
class ControlFixture:
    identifier: str
    source_work: int
    available_evidence: str
    forbidden_conclusion: str
    reopening_witness: str


CONTROL_FIXTURES = (
    ControlFixture("work193/pairwise-not-joint", 136, "all required pair shadows", "joint source history", "literal joint-lift token"),
    ControlFixture("work193/etp-square-not-proof", 126, "parallel Peiffer derivations and semantic square", "proof comparison 2-cell", "matching proof constructor"),
    ControlFixture("work193/open-shell-not-3cell", 144, "three supplied colored squares", "three-dimensional filler", "supplied source 3-cell"),
    ControlFixture("work193/branch-label-erasure", 150, "equal local released values", "global square-root section", "chart labels and vanishing holonomy"),
    ControlFixture("work193/fold-not-iso", 184, "surjective natural EML sharing fold", "geometric isomorphism", "typed inverse preserving occurrences"),
    ControlFixture("work193/metric-fork", 189, "one incidence and unit outer boundary", "canonical center curvature", "extra metric-selection law"),
    ControlFixture("work193/hdag-image-not-exact", 166, "valid terminal image", "exact source multiplicity or joint history", "exact lineage registry"),
)


@dataclass(frozen=True, slots=True)
class ProbeLane:
    kind: ProbeKind
    work: int
    exact_question: str
    minimum_positive_evidence: str
    mandatory_control: str
    state: EvidenceState


PROBE_LANES = (
    ProbeLane(ProbeKind.DISPLAYED, 194, "does finite category-of-elements totalization lift state and morphism structure exactly?", "literal objects/arrows/projection in both panels", "no inferred lifted cell", EvidenceState.TARGET),
    ProbeLane(ProbeKind.NATIVE, 195, "can supplied non-Boolean cells share nonconstant semantic state and integral incidence?", "one connected native patch with exact chain law", "no Boolean coercion or filler inference", EvidenceState.TARGET),
    ProbeLane(ProbeKind.BRANCH, 196, "do branch transitions and jets transport around semantic routes?", "one computed deck/holonomy loop", "branch-label erasure", EvidenceState.TARGET),
    ProbeLane(ProbeKind.PROOF, 197, "which semantic boundary cycles lift to literal ETP proof cells?", "one filled and one obstructed typed boundary", "semantic square not proof", EvidenceState.TARGET),
    ProbeLane(ProbeKind.FACTOR, 198, "which valuation/Newton/tropical observables see factor structure?", "one useful invariant and one collision", "no completeness from one observable", EvidenceState.TARGET),
    ProbeLane(ProbeKind.FOLD, 199, "what topology or history is killed or created by a fold?", "one faithful and one lossy chain-level comparison", "mapping cone not universal defect", EvidenceState.TARGET),
    ProbeLane(ProbeKind.METRIC, 200, "do declared geometry, conditioning, or cost predict a representation choice?", "one correlation and one counterexample", "no canonical metric or superiority claim", EvidenceState.TARGET),
)


@dataclass(frozen=True, slots=True)
class TournamentCriterion:
    name: str
    weight: int
    scoring_rule: str


TOURNAMENT_CRITERIA = (
    TournamentCriterion("literal-interaction", 5, "number of formerly separate typed layers joined by explicit maps"),
    TournamentCriterion("exactness", 5, "proof or exact finite computation with all guards and coefficients"),
    TournamentCriterion("cross-sector-recurrence", 4, "same hypothesis in independent sectors"),
    TournamentCriterion("obstruction-quality", 4, "computable witness and named reopening datum"),
    TournamentCriterion("novelty", 3, "not a restatement of a frozen theorem"),
    TournamentCriterion("symbolic-liftability", 2, "finite observation without ambient enumeration"),
    TournamentCriterion("implementation-cost", 2, "bounded construction and verification burden"),
)


@dataclass(frozen=True, slots=True)
class PromotionRule:
    identifier: str
    requirement: str


PROMOTION_RULES = (
    PromotionRule("P1-literal-hypotheses", "identical typed hypotheses in at least two independent sectors or representations"),
    PromotionRule("P2-exact-domains", "guards, branches, coefficients, orientation, and occurrence tokens remain explicit"),
    PromotionRule("P3-independent-reconstruction", "review rebuilds the claim without importing the public report during reconstruction"),
    PromotionRule("P4-positive-and-negative", "a positive instance and a minimal falsifier are both present"),
    PromotionRule("P5-no-ontology", "a recurring theorem does not identify its sectors, carriers, or optional fields"),
    PromotionRule("P6-tournament-first", "no lane is deepened or lifted before the Work-201 evidence tournament"),
)


@dataclass(frozen=True, slots=True)
class Falsifier:
    identifier: str
    tempting_collapse: str
    rejection_evidence: str
    reopening_witness: str


FALSIFIERS = (
    Falsifier("F1-totalization-ontology", "every complex is a category of elements", "candidate is defined only for supplied state functors", "typed equivalence for another sector"),
    Falsifier("F2-base-cell-lifts", "every base cell lifts to every fiber", "lifted boundary compatibility is separately required", "literal compatible lift"),
    Falsifier("F3-endpoints-make-native-cell", "parallel semantic paths make a carrier cell", "native attachment token is absent", "supplied attaching map"),
    Falsifier("F4-semantic-makes-proof", "semantic equality makes an ETP proof cell", "Work-126 constructor is separately typed", "literal proof constructor"),
    Falsifier("F5-local-values-global-branch", "matching local EML values select a global branch", "lower overlap has deck swap", "zero holonomy plus compatible sections"),
    Falsifier("F6-valuation-complete", "one valuation determines irreducible factorization", "distinct factors may share valuation data", "complete separating family theorem"),
    Falsifier("F7-newton-complete", "Newton polytope determines factors", "coefficient and cancellation data are forgotten", "coefficient-sensitive reconstruction"),
    Falsifier("F8-fold-isomorphism", "semantic-preserving fold is invertible", "EML sharing is noninjective", "typed inverse"),
    Falsifier("F9-cone-all-defects", "one mapping cone is the universal defect", "collision, branch, proof, and metric defects have different types", "equivalence of defect theories"),
    Falsifier("F10-incidence-metric", "unit incidence determines curvature/cost", "Work-189 exact metric fork", "selection principle"),
    Falsifier("F11-hodge-invariance", "integral subdivision preserves Hodge traces", "native and subdivided traces differ", "isometric weighted chain equivalence"),
    Falsifier("F12-pointwise-interaction", "pointwise Map_N proves shared-fiber interaction", "Work-190 has zero cross-index incidence", "literal interacting incidence"),
    Falsifier("F13-egraph-superiority", "higher cells automatically compress better than e-graphs", "no bounded comparison yet", "measured common fixture"),
    Falsifier("F14-lineage-identity", "shared theorem identifies poly, factor, EML, ETP, fold, or HDAG", "targets and adapters remain differently typed", "faithful typed equivalence"),
)


@dataclass(frozen=True, slots=True)
class Work193InteractionAtlasCharterReport:
    identifier: str
    source_pins: tuple[ArtifactPin, ...]
    document_pins: tuple[DocumentPin, ...]
    fields: tuple[InteractionField, ...]
    panels: tuple[PanelSpec, ...]
    adapter_obligations: tuple[AdapterObligation, ...]
    cell_admission_rules: tuple[CellAdmissionRule, ...]
    controls: tuple[ControlFixture, ...]
    probe_lanes: tuple[ProbeLane, ...]
    tournament_criteria: tuple[TournamentCriterion, ...]
    promotion_rules: tuple[PromotionRule, ...]
    falsifiers: tuple[Falsifier, ...]
    planned_works: tuple[int, ...]
    predecessor_replay_count: int
    constructed_totalization_count: int
    constructed_interacting_patch_count: int
    computed_monodromy_count: int
    constructed_proof_filler_count: int
    promoted_factor_invariant_count: int
    selected_tournament_winner_count: int
    promoted_interaction_theorem_count: int
    ontology_claimed: bool
    governing_rule: str
    nonclaims: tuple[str, ...]
    digest: str


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    if isinstance(value, Enum):
        return value.value
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def build_work193_interaction_atlas_charter_report(
) -> Work193InteractionAtlasCharterReport:
    return _seal(Work193InteractionAtlasCharterReport(
        WORK193_IDENTIFIER, SOURCE_PINS, DOCUMENT_PINS, INTERACTION_FIELDS,
        PANELS, ADAPTER_OBLIGATIONS, CELL_ADMISSION_RULES, CONTROL_FIXTURES,
        PROBE_LANES, TOURNAMENT_CRITERIA, PROMOTION_RULES, FALSIFIERS,
        tuple(range(193, 205)), 0, 0, 0, 0, 0, 0, 0, 0, False,
        "freeze evidence, not ontology",
        (
            "the displayed/category-of-elements candidate is not a global ontology",
            "a base cell does not lift without compatible fiber data",
            "parallel semantic paths do not infer a native carrier cell",
            "semantic comparison does not infer an ETP proof filler",
            "local EML agreement does not erase domains, charts, or monodromy",
            "valuation or Newton data is not assumed factorization-complete",
            "a fold need not be faithful, Cartesian, or a chain equivalence",
            "one mapping cone is not a universal defect object",
            "incidence does not choose metric, conditioning, or hardware cost",
            "pointwise indexed laws do not imply interacting shared fibers",
            "higher cells are not assumed to outperform term or e-graph representations",
            "no probe winner or cross-layer theorem exists at charter time",
            "Theory and Ledger 10 are immutable predecessor surfaces",
            "no universal category, fibration, stack, compiler IR, or final ontology is claimed",
        ), "",
    ))


def verify_work193_interaction_atlas_charter_report(
    report: Work193InteractionAtlasCharterReport,
    *, check_files: bool = True, check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work193InteractionAtlasCharterReport:
            return False
        if report.identifier != WORK193_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if report.source_pins != SOURCE_PINS or report.document_pins != DOCUMENT_PINS:
            return False
        if report.fields != INTERACTION_FIELDS or report.panels != PANELS:
            return False
        if report.adapter_obligations != ADAPTER_OBLIGATIONS:
            return False
        if report.cell_admission_rules != CELL_ADMISSION_RULES:
            return False
        if report.controls != CONTROL_FIXTURES or report.probe_lanes != PROBE_LANES:
            return False
        if report.tournament_criteria != TOURNAMENT_CRITERIA:
            return False
        if report.promotion_rules != PROMOTION_RULES or report.falsifiers != FALSIFIERS:
            return False
        if report.planned_works != tuple(range(193, 205)):
            return False
        if (
            report.predecessor_replay_count,
            report.constructed_totalization_count,
            report.constructed_interacting_patch_count,
            report.computed_monodromy_count,
            report.constructed_proof_filler_count,
            report.promoted_factor_invariant_count,
            report.selected_tournament_winner_count,
            report.promoted_interaction_theorem_count,
        ) != (0, 0, 0, 0, 0, 0, 0, 0):
            return False
        if report.ontology_claimed:
            return False
        if report.governing_rule != "freeze evidence, not ontology":
            return False
        if len(report.source_pins) != 13 or len(report.document_pins) != 2:
            return False
        if len(report.fields) != 18 or len(report.panels) != 2:
            return False
        if len(report.adapter_obligations) != 12:
            return False
        if len(report.cell_admission_rules) != 8 or len(report.controls) != 7:
            return False
        if len(report.probe_lanes) != 7 or len(report.tournament_criteria) != 7:
            return False
        if len(report.promotion_rules) != 6 or len(report.falsifiers) != 14:
            return False
        if len(report.nonclaims) != 14:
            return False
        if sum(row.weight for row in report.tournament_criteria) != 25:
            return False
        if tuple(row.work for row in report.probe_lanes) != tuple(range(194, 201)):
            return False
        if check_files:
            for pin in report.source_pins:
                path = _root() / pin.path
                if not path.is_file():
                    return False
                if hashlib.sha256(path.read_bytes()).hexdigest() != pin.sha256:
                    return False
            for pin in report.document_pins:
                path = _root() / pin.path
                if not path.is_file() or pin.mutation_permitted:
                    return False
                if hashlib.sha256(path.read_bytes()).hexdigest() != pin.sha256:
                    return False
        return True
    except (AttributeError, KeyError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work193InteractionAtlasCharterReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work193_interaction_atlas_charter_report()
    attacks = (
        ("digest", replace(report, digest="0" * 64)),
        ("ontology", replace(report, ontology_claimed=True, digest="")),
        ("premature-totalization", replace(report, constructed_totalization_count=1, digest="")),
        ("premature-patch", replace(report, constructed_interacting_patch_count=1, digest="")),
        ("premature-monodromy", replace(report, computed_monodromy_count=1, digest="")),
        ("invented-proof", replace(report, constructed_proof_filler_count=1, digest="")),
        ("invented-factor-invariant", replace(report, promoted_factor_invariant_count=1, digest="")),
        ("premature-winner", replace(report, selected_tournament_winner_count=1, digest="")),
        ("invented-theorem", replace(report, promoted_interaction_theorem_count=1, digest="")),
        ("campaign-replay", replace(report, predecessor_replay_count=1, digest="")),
        ("missing-control", replace(report, controls=report.controls[:-1], digest="")),
        ("missing-falsifier", replace(report, falsifiers=report.falsifiers[:-1], digest="")),
        ("reweighted-tournament", replace(
            report,
            tournament_criteria=(replace(report.tournament_criteria[0], weight=6),)
            + report.tournament_criteria[1:], digest="",
        )),
        ("mutated-predecessor-policy", replace(
            report,
            document_pins=(replace(report.document_pins[0], mutation_permitted=True),)
            + report.document_pins[1:], digest="",
        )),
    )
    return tuple((name, not verify_work193_interaction_atlas_charter_report(
        candidate if name == "digest" else _seal(candidate),
        check_files=False,
    )) for name, candidate in attacks)


def self_check() -> bool:
    report = build_work193_interaction_atlas_charter_report()
    return (
        verify_work193_interaction_atlas_charter_report(report)
        and all(rejected for _, rejected in focused_attacks(report))
    )


if __name__ == "__main__":
    result = build_work193_interaction_atlas_charter_report()
    print(json.dumps(_canonical(result), indent=2, sort_keys=True))
    if not self_check():
        raise SystemExit("Work 193 interaction-atlas charter self-check failed")
