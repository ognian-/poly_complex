"""Work 147 minimal experiment record for composable typed adapters.

The module records what evidence an adapter experiment actually has.  It is
not a category of all computations: an arrow is present only when a literal
map has been supplied, and an unknown composition triangle does not commute
by default.  The five continuation lanes are frozen as cheap feasibility
screens so later works can replace ``unbuilt`` evidence with constructions
without rewriting the source and target types.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from enum import Enum
import hashlib
import json
from pathlib import Path


__all__ = [
    "WORK147_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "ArtifactPin", "Lane",
    "EvidenceKind", "Readiness", "ArrowState", "TypedObject",
    "AdapterProbe", "CompositionCandidate", "AbsentArrow",
    "Work147ComposableAdapterAtlasReport", "SOURCE_PINS", "TYPED_OBJECTS",
    "ADAPTER_PROBES", "COMPOSITION_CANDIDATES", "ABSENT_ARROWS",
    "build_work147_composable_adapter_atlas_report",
    "verify_work147_composable_adapter_atlas_report", "focused_attacks",
    "self_check",
]


WORK147_IDENTIFIER = "Coh_poly/work147-composable-adapter-atlas/v1"
EXPECTED_REPORT_DIGEST = "defbe6c7fb9c1bea348999fc2e8b87c0545fcb8885f23b7c681ba14fe4c9d764"


@dataclass(frozen=True, slots=True)
class ArtifactPin:
    work: int
    path: str
    sha256: str
    report_identifier: str
    report_digest: str


SOURCE_PINS = (
    ArtifactPin(
        132, "apoly/scalar_jet_kernel.py",
        "799898c20f7babf79ec49ad3405f07c9ad897231d797c9f6dab0add9ae32417f",
        "Coh_poly/work132-scalar-jet-kernel/v1",
        "92ca400cd56cbb10e97993c26a39cd735b6e92460387040d5f9b9da16bca4f08",
    ),
    ArtifactPin(
        137, "apoly/path_self_witness_work137.py",
        "14bc436793fe058021a8b2e25afb65e9d6b415a78f4f02e47850a12275d694cf",
        "Coh_poly/work137-path-self-witnessing/v1",
        "6711798b2392c88c0737c6264aee3204a7f726cf5f99c0cb8b7d613e471b7e7e",
    ),
    ArtifactPin(
        138, "apoly/occurrence_fiber_work138.py",
        "94b1f0b818090aec93b0ec0105d7acaa77c830a788c7eb25e9e87eaaa00a476c",
        "Coh_poly/work138-occurrence-partition-fiber/v1",
        "c439ba43876ebaadf276082b6ee63f6c2c8b2e7002b2c989a29379656089d1fd",
    ),
    ArtifactPin(
        144, "apoly/colored_factorization_fibers.py",
        "0500aa629c9d7825b04c8daed1c5f8c3440371e88b213e6070a7e323a7d61951",
        "Coh_poly/work144-colored-factorization-fibers/v1",
        "646848640044ec50d5dfdf2027ba061ce5ee6475e3198e71a4aaabaf7552a505",
    ),
    ArtifactPin(
        145, "apoly/guarded_history_adapter.py",
        "d11dba9fa28e29103126caa44d44c06e5db04949c4cb7483b9a7fca37e9a703c",
        "Coh_poly/work145-guarded-history-adapter/v1",
        "3e4628e8cb47c85386a00143ae0ef921c1baa0785ac771771c98d1be1bc57817",
    ),
    ArtifactPin(
        146, "apoly/typed_defect_ladder.py",
        "6239d7922790487868bcf66b1785f2adf509a0670ac22f7b8d388a187a0c5582",
        "Coh_poly/work146-typed-defect-ladder/v1",
        "432fc251102ebc94b67932ed1a5ce8b0f22a9a14f60f0159f0fecaf118b58549",
    ),
)


class Lane(str, Enum):
    CALIBRATION = "work146-calibration"
    P4 = "colored-p4"
    ROOT_EML = "root-eml"
    FACTORIZATION = "factorization-chain-tensor"
    WORK2_CURRENT = "work2-current"
    BRANCHING = "branching-reconstruction"


class EvidenceKind(str, Enum):
    CHAIN_MAP = "literal-chain-map"
    SEMANTIC_COSPAN = "semantic-cospan"
    COVER_SPAN = "cover-span-candidate"
    COEFFICIENT_SPAN = "coefficient-span-candidate"
    RECONSTRUCTION = "reconstruction-implication"


class Readiness(str, Enum):
    CALIBRATED = "calibrated-existing-adapter"
    READY_TO_BUILD = "chain-ready-source-missing"
    NEEDS_SHARED_COVER = "needs-shared-branch-cover"
    NEEDS_CHAIN_REALIZATION = "needs-chain-or-tensor-realization"
    MISSING_COEFFICIENT_MAP = "missing-nontrivial-coefficient-map"
    NEEDS_RESTRICTED_HYPOTHESIS = "needs-restricted-reconstruction-hypothesis"


class ArrowState(str, Enum):
    PRESENT = "present"
    UNBUILT = "unbuilt"
    ABSENT = "absent-on-frozen-evidence"


@dataclass(frozen=True, slots=True)
class TypedObject:
    identifier: str
    carrier_kind: str
    coefficient_object: str
    operations: tuple[str, ...]
    chain_degrees: tuple[int, ...]
    domain: str | None
    branch_policy: str | None
    provenance: str
    constructed: bool


TYPED_OBJECTS = (
    TypedObject(
        "work146-colored-triangle", "finite-free-chain-complex", "Z",
        ("boundary", "forget-color"), (0, 1, 2), None, None,
        "Work144/146 literal matrices", True,
    ),
    TypedObject(
        "work146-neutral-p3", "partition-forest-chain-complex", "Z",
        ("boundary",), (0, 1, 2), None, None,
        "Work138/146 literal matrices", True,
    ),
    TypedObject(
        "neutral-p4", "partition-forest-chain-complex", "Z",
        ("boundary",), (0, 1, 2, 3), None, None,
        "Work138 exact P4 with H2=Z/2", True,
    ),
    TypedObject(
        "fine-colored-p4-candidate", "colored-occurrence-chain-candidate", "Z",
        ("boundary", "forget-color"), (0, 1, 2, 3), None, None,
        "Work148 construction target", False,
    ),
    TypedObject(
        "coarse-colored-p4-candidate", "colored-occurrence-chain-candidate", "Z",
        ("boundary", "forget-color"), (0, 1, 2, 3), None, None,
        "Work149 intermediate target", False,
    ),
    TypedObject(
        "quadratic-root-relation", "relation-valued-algebraic-fiber", "C",
        ("square", "subtract", "relation"), (), "C", "no selected branch",
        "Work144 relation pattern; Work150 new fixture", False,
    ),
    TypedObject(
        "root-branch-cover", "two-sheeted-local-cover", "C",
        ("projection", "deck-swap"), (), "C minus discriminant",
        "local two-sheet policy", "Work150 construction target", False,
    ),
    TypedObject(
        "eml-root-macro", "analytic-circuit", "C",
        ("exp", "log", "copy"), (), "named chart only",
        "chart-local log branch", "Work150 construction target", False,
    ),
    TypedObject(
        "work144-distributivity-circuits", "typed-circuit-family", "Z[x,y,z]",
        ("add", "mul", "copy"), (), None, None,
        "Work144 exact circuit semantics", True,
    ),
    TypedObject(
        "factor-chain-tensor-candidate", "factor-graph-or-tensor-chain", "Z",
        ("boundary-or-contraction",), (), None, None,
        "Work151 construction target", False,
    ),
    TypedObject(
        "work2-history-weight", "guarded-history", "F2^4",
        ("xor",), (), None, None, "frozen Work2 projection", True,
    ),
    TypedObject(
        "current-v4-history-weight", "guarded-history", "Z^3",
        ("addition",), (), None, None, "Work145 fresh exact diamond", True,
    ),
    TypedObject(
        "common-history-coefficient-candidate", "coefficient-span-target", "unfixed",
        ("unfixed",), (), None, None, "Work152 construction target", False,
    ),
    TypedObject(
        "branching-terminal-carrier", "finite-rooted-dag", "none",
        ("reachability",), (), None, None, "Work137 branching control", True,
    ),
    TypedObject(
        "joint-witness-display", "proof-relevant-hypergraph", "none",
        ("joint-display",), (), None, None, "Work153 reconstruction target", False,
    ),
)


@dataclass(frozen=True, slots=True)
class AdapterProbe:
    identifier: str
    lane: Lane
    source: str
    target: str
    evidence_kind: EvidenceKind
    readiness: Readiness
    arrow_state: ArrowState
    coefficient_map: str | None
    domain_map: str | None
    branch_map: str | None
    degree_map_count: int
    shared_semantic_codomain: bool
    chain_square_checked: bool
    kernel_computed: bool
    connecting_computed: bool
    preserves_composition: bool
    preserves_reverses: bool
    discriminates_nonzero: bool
    supplied_higher_cell_count: int
    exact_evidence: tuple[str, ...]
    missing_obligations: tuple[str, ...]
    next_work: int


ADAPTER_PROBES = (
    AdapterProbe(
        "work146-colored-neutral-calibration", Lane.CALIBRATION,
        "work146-colored-triangle", "work146-neutral-p3",
        EvidenceKind.CHAIN_MAP, Readiness.CALIBRATED, ArrowState.PRESENT,
        "id_Z", None, None, 3, False, True, True, True, True, False, True, 0,
        ("degreewise-surjective chain map", "kernel ranks (0,3,0)",
         "connecting column (1,-1,1)"), (), 147,
    ),
    AdapterProbe(
        "colored-p4-forgetting-candidate", Lane.P4,
        "fine-colored-p4-candidate", "neutral-p4", EvidenceKind.CHAIN_MAP,
        Readiness.READY_TO_BUILD, ArrowState.UNBUILT, "id_Z", None, None, 0,
        False, False, False, False, False, False, False, 0,
        ("neutral P4 is an exact integral complex", "neutral H2 is Z/2"),
        ("construct colored source", "construct signed degree maps",
         "check chain squares", "compute lift defect"), 148,
    ),
    AdapterProbe(
        "root-relation-eml-cover-candidate", Lane.ROOT_EML,
        "quadratic-root-relation", "eml-root-macro", EvidenceKind.COVER_SPAN,
        Readiness.NEEDS_SHARED_COVER, ArrowState.UNBUILT, "id_C", None, None, 0,
        False, False, False, False, False, False, False, 0,
        ("relations and EML macros are separately typed",),
        ("construct common branch cover", "name patch maps", "check jets",
         "check deck transport"), 150,
    ),
    AdapterProbe(
        "factorization-chain-tensor-candidate", Lane.FACTORIZATION,
        "work144-distributivity-circuits", "factor-chain-tensor-candidate",
        EvidenceKind.SEMANTIC_COSPAN, Readiness.NEEDS_CHAIN_REALIZATION,
        ArrowState.UNBUILT, None, "shared polynomial denotation", None, 0, True,
        False, False, False, True, False, True, 0,
        ("factored/shared/fresh circuits have equal typed polynomial value",),
        ("construct chain or tensor target", "construct representation maps",
         "compute fibers"), 151,
    ),
    AdapterProbe(
        "work2-current-coefficient-span-candidate", Lane.WORK2_CURRENT,
        "work2-history-weight", "current-v4-history-weight",
        EvidenceKind.COEFFICIENT_SPAN, Readiness.MISSING_COEFFICIENT_MAP,
        ArrowState.ABSENT, None, None, None, 0, False, False, False, False,
        False, False, False, 0,
        ("both sides have typed weighted histories",),
        ("find common coefficient object", "preserve composition and reverses",
         "distinguish a nonzero operation"), 152,
    ),
    AdapterProbe(
        "branching-terminal-display-candidate", Lane.BRANCHING,
        "branching-terminal-carrier", "joint-witness-display",
        EvidenceKind.RECONSTRUCTION, Readiness.NEEDS_RESTRICTED_HYPOTHESIS,
        ArrowState.ABSENT, None, None, None, 0, False, False, False, False,
        False, False, False, 0,
        ("unique paths self-witness", "common descendants fail for siblings"),
        ("find sufficient restricted hypothesis", "freeze minimal counterexamples"),
        153,
    ),
)


@dataclass(frozen=True, slots=True)
class CompositionCandidate:
    identifier: str
    lane: Lane
    source: str
    middle: str
    target: str
    first_arrow: ArrowState
    second_arrow: ArrowState
    direct_arrow: ArrowState
    coefficients_compatible: bool
    domains_compatible: bool | None
    branches_compatible: bool | None
    commutes: bool | None
    connecting_naturality_checked: bool
    supplied_comparison_cell_count: int
    missing_obligations: tuple[str, ...]


COMPOSITION_CANDIDATES = (
    CompositionCandidate(
        "fine-coarse-neutral-p4", Lane.P4, "fine-colored-p4-candidate",
        "coarse-colored-p4-candidate", "neutral-p4", ArrowState.UNBUILT,
        ArrowState.UNBUILT, ArrowState.UNBUILT, True, None, None, None, False,
        0, ("three signed chain maps", "composition equality",
            "kernel extension", "connecting naturality"),
    ),
    CompositionCandidate(
        "relation-cover-eml-root", Lane.ROOT_EML, "quadratic-root-relation",
        "root-branch-cover", "eml-root-macro", ArrowState.UNBUILT,
        ArrowState.UNBUILT, ArrowState.ABSENT, True, False, False, None, False,
        0, ("common named patches", "branch transitions", "jet compatibility"),
    ),
)


@dataclass(frozen=True, slots=True)
class AbsentArrow:
    identifier: str
    source: str
    target: str
    reason: str
    next_work: int
    permanent_impossibility: bool


ABSENT_ARROWS = (
    AbsentArrow("p4-fine-to-coarse", "fine-colored-p4-candidate",
                "coarse-colored-p4-candidate", "degree maps are unbuilt", 149, False),
    AbsentArrow("p4-coarse-to-neutral", "coarse-colored-p4-candidate", "neutral-p4",
                "degree maps are unbuilt", 149, False),
    AbsentArrow("root-relation-to-cover", "quadratic-root-relation", "root-branch-cover",
                "no branch-aware incidence map is supplied", 150, False),
    AbsentArrow("cover-to-eml-root", "root-branch-cover", "eml-root-macro",
                "no named-patch compiler is supplied", 150, False),
    AbsentArrow("circuit-to-factor-chain", "work144-distributivity-circuits",
                "factor-chain-tensor-candidate", "no chain/tensor realization exists", 151, False),
    AbsentArrow("work2-to-common-coefficients", "work2-history-weight",
                "common-history-coefficient-candidate", "no nontrivial homomorphism selected", 152, False),
    AbsentArrow("current-to-common-coefficients", "current-v4-history-weight",
                "common-history-coefficient-candidate", "no nontrivial homomorphism selected", 152, False),
    AbsentArrow("terminal-to-joint-display", "branching-terminal-carrier",
                "joint-witness-display", "common-descendant data is insufficient", 153, False),
    AbsentArrow("candidate-boundary-to-higher-cell", "unfilled adapter square",
                "comparison cell", "higher cells must be supplied", 154, False),
)


RETAINED_NONCLAIMS = (
    "The experiment record is not a global category or ontology.",
    "Unbuilt arrows are not zero maps and absent arrows are not permanent impossibilities.",
    "A shared coefficient label does not supply degree maps or chain squares.",
    "A shared semantic codomain does not supply a carrier map.",
    "An unfilled composition triangle does not commute.",
    "No candidate boundary supplies a higher comparison cell.",
    "The P4 torsion class is not yet attributed to color forgetting.",
    "No root branch, EML compiler, Work2/current coefficient span, or branching converse is claimed.",
)


@dataclass(frozen=True, slots=True)
class Work147ComposableAdapterAtlasReport:
    identifier: str
    source_pins: tuple[ArtifactPin, ...]
    objects: tuple[TypedObject, ...]
    probes: tuple[AdapterProbe, ...]
    composition_candidates: tuple[CompositionCandidate, ...]
    absent_arrows: tuple[AbsentArrow, ...]
    retained_nonclaims: tuple[str, ...]
    priority_order: tuple[Lane, ...]
    new_literal_arrow_count: int
    supplied_new_higher_cell_count: int
    protocol_is_global_category: bool
    candidate_corpus_claimed_complete: bool
    digest: str


def _canonical(value: object) -> object:
    if isinstance(value, Enum):
        return value.value
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"),
                         ensure_ascii=True).encode("ascii")
    return hashlib.sha256(payload).hexdigest()


def _seal(report: Work147ComposableAdapterAtlasReport) -> Work147ComposableAdapterAtlasReport:
    return replace(report, digest=_digest(replace(report, digest="")))


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _pins_valid(pins: object) -> bool:
    return (
        type(pins) is tuple and pins == SOURCE_PINS
        and all(hashlib.sha256((_root() / row.path).read_bytes()).hexdigest()
                == row.sha256 for row in pins)
    )


def build_work147_composable_adapter_atlas_report() -> Work147ComposableAdapterAtlasReport:
    report = Work147ComposableAdapterAtlasReport(
        WORK147_IDENTIFIER, SOURCE_PINS, TYPED_OBJECTS, ADAPTER_PROBES,
        COMPOSITION_CANDIDATES, ABSENT_ARROWS, RETAINED_NONCLAIMS,
        (Lane.P4, Lane.ROOT_EML, Lane.FACTORIZATION,
         Lane.WORK2_CURRENT, Lane.BRANCHING),
        0, 0, False, False, "",
    )
    sealed = _seal(report)
    if not verify_work147_composable_adapter_atlas_report(
        sealed, replay_sources=False, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work147 adapter-atlas report")
    return sealed


def verify_work147_composable_adapter_atlas_report(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work147ComposableAdapterAtlasReport:
            return False
        if report != _seal(replace(report, digest="")):
            return False
        if require_frozen_digest and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if report.identifier != WORK147_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if replay_sources and not _pins_valid(report.source_pins):
            return False
        if report.objects != TYPED_OBJECTS or report.probes != ADAPTER_PROBES:
            return False
        if report.composition_candidates != COMPOSITION_CANDIDATES:
            return False
        if report.absent_arrows != ABSENT_ARROWS or report.retained_nonclaims != RETAINED_NONCLAIMS:
            return False
        if report.protocol_is_global_category or report.candidate_corpus_claimed_complete:
            return False
        if report.new_literal_arrow_count != 0 or report.supplied_new_higher_cell_count != 0:
            return False
        probes = {row.lane: row for row in report.probes}
        if set(probes) != set(Lane):
            return False
        calibration = probes[Lane.CALIBRATION]
        if not (
            calibration.arrow_state is ArrowState.PRESENT
            and calibration.readiness is Readiness.CALIBRATED
            and calibration.coefficient_map == "id_Z"
            and calibration.degree_map_count == 3
            and calibration.chain_square_checked and calibration.kernel_computed
            and calibration.connecting_computed and calibration.preserves_composition
            and calibration.discriminates_nonzero
        ):
            return False
        p4 = probes[Lane.P4]
        if not (
            p4.readiness is Readiness.READY_TO_BUILD
            and p4.arrow_state is ArrowState.UNBUILT
            and p4.coefficient_map == "id_Z"
            and "neutral H2 is Z/2" in p4.exact_evidence
            and not p4.chain_square_checked and not p4.connecting_computed
        ):
            return False
        root = probes[Lane.ROOT_EML]
        if root.branch_map is not None or root.readiness is not Readiness.NEEDS_SHARED_COVER:
            return False
        factor = probes[Lane.FACTORIZATION]
        if not factor.shared_semantic_codomain or factor.chain_square_checked:
            return False
        history = probes[Lane.WORK2_CURRENT]
        if not (
            history.readiness is Readiness.MISSING_COEFFICIENT_MAP
            and history.arrow_state is ArrowState.ABSENT
            and history.coefficient_map is None and not history.discriminates_nonzero
        ):
            return False
        branching = probes[Lane.BRANCHING]
        if branching.arrow_state is not ArrowState.ABSENT or branching.preserves_composition:
            return False
        if report.priority_order != (
            Lane.P4, Lane.ROOT_EML, Lane.FACTORIZATION,
            Lane.WORK2_CURRENT, Lane.BRANCHING,
        ):
            return False
        if any(row.commutes is not None or row.supplied_comparison_cell_count
               for row in report.composition_candidates):
            return False
        if len(report.absent_arrows) != 9 or any(row.permanent_impossibility
                                                  for row in report.absent_arrows):
            return False
        if tuple(sorted({row.next_work for row in report.probes if row.lane is not Lane.CALIBRATION})) != (148, 150, 151, 152, 153):
            return False
        return True
    except (AttributeError, KeyError, OSError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work147ComposableAdapterAtlasReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work147_composable_adapter_atlas_report()
    probes = list(report.probes)

    def changed_probe(lane: Lane, **updates: object) -> tuple[AdapterProbe, ...]:
        return tuple(replace(row, **updates) if row.lane is lane else row for row in probes)

    first_square = replace(report.composition_candidates[0], commutes=True)
    first_absence = replace(report.absent_arrows[0], permanent_impossibility=True)
    candidates = (
        ("promote protocol to global category", _seal(replace(
            report, protocol_is_global_category=True, digest=""))),
        ("claim candidate corpus complete", _seal(replace(
            report, candidate_corpus_claimed_complete=True, digest=""))),
        ("invent colored P4 chain map", _seal(replace(
            report, probes=changed_probe(Lane.P4, arrow_state=ArrowState.PRESENT,
                                         degree_map_count=4,
                                         chain_square_checked=True), digest=""))),
        ("select root branch", _seal(replace(
            report, probes=changed_probe(Lane.ROOT_EML, branch_map="principal"),
            digest=""))),
        ("invent factorization chain realization", _seal(replace(
            report, probes=changed_probe(Lane.FACTORIZATION,
                                         chain_square_checked=True), digest=""))),
        ("invent Work2/current coefficient map", _seal(replace(
            report, probes=changed_probe(Lane.WORK2_CURRENT,
                                         coefficient_map="zero-map",
                                         discriminates_nonzero=True), digest=""))),
        ("promote branching converse", _seal(replace(
            report, probes=changed_probe(Lane.BRANCHING,
                                         arrow_state=ArrowState.PRESENT,
                                         preserves_composition=True), digest=""))),
        ("invent supplied higher cell", _seal(replace(
            report, supplied_new_higher_cell_count=1, digest=""))),
        ("declare unbuilt square commuting", _seal(replace(
            report, composition_candidates=(first_square,) + report.composition_candidates[1:],
            digest=""))),
        ("freeze absence permanently", _seal(replace(
            report, absent_arrows=(first_absence,) + report.absent_arrows[1:],
            digest=""))),
        ("erase absence registry", _seal(replace(
            report, absent_arrows=(), digest=""))),
    )
    return tuple((name, not verify_work147_composable_adapter_atlas_report(
        candidate, replay_sources=False, require_frozen_digest=False,
    )) for name, candidate in candidates)


def self_check(*, replay_sources: bool = True) -> Work147ComposableAdapterAtlasReport:
    report = build_work147_composable_adapter_atlas_report()
    if not verify_work147_composable_adapter_atlas_report(
        report, replay_sources=replay_sources, require_frozen_digest=True,
    ):
        raise AssertionError("Work147 report verification failed")
    if not all(passed for _name, passed in focused_attacks(report)):
        raise AssertionError("Work147 mutation attack was accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print(built.digest)
    print("focused-attacks", len(focused_attacks(built)))
