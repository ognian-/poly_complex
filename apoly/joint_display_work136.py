"""Work 136: joint-display nerves and finite phantom controls.

The production fixture is the checkerboard decomposition of the boundary of
the octahedron ``K_{2,2,2}``.  Its even- and odd-parity ensembles have the
same typed quotient, the same vertex and edge witness multiplicities, and
complementary jointly witnessed triangles.  This is a finite falsifier for
the idea that pairwise witnesses determine joint display.

The Work-44 adapter is deliberately secondary.  It translates the 83 native
bounded two-cell diagrams into occurrence-rich histories and freezes two
different phenomena:

* exact-edge folding creates 48 paths which are native in ``F_x`` but absent
  from the selected cell-arm lineage; and
* the hypothetical pair language induced by broader local-germ identification
  contains 151 length-three words which are not composable native paths.

No Sage topology is replayed here.  Native two-cell identity remains separate
from the lineage nerve, and constant polynomial value is a negative control,
not evidence that a fabricated rewrite word is valid.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
from typing import Callable, Iterable

from . import joint_display as jd
from . import operation_fold as of
from . import polygraph as pg


__all__ = [
    "WORK136_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "LineageStatus",
    "SemanticStatus", "ParityFixture", "TriangleAssessment",
    "ParityComparison", "NativeCellRecord", "PathPhantomCensus",
    "LocalGermCensus", "NativeBoundaryControl", "Work44Adapter",
    "Work136JointDisplayReport", "build_parity_fixture",
    "build_parity_comparison", "build_work44_adapter",
    "build_work136_joint_display_report", "verify_parity_fixture",
    "verify_work44_adapter", "verify_work136_joint_display_report",
    "self_check",
]


WORK136_IDENTIFIER = "Coh_poly/work136-joint-display/v1"
EXPECTED_REPORT_DIGEST = "8aae3b11a47c68a7397c8a87b540bad46f8385e719b06add16def2e24c63627c"


def _tag(namespace: str, name: str, version: int = 1) -> of.Tag:
    result = of.Tag(namespace, name, version)
    if not result.valid():
        raise ValueError("invalid Work-136 qualified tag")
    return result


SCHEMA = _tag("operation-fold", "schema", 1)
NORMALIZER = _tag("work136", "literal-joint-display-normalizer", 1)
STORED_KEY = _tag("work136", "full-local-operation-key", 1)
CANDIDATE_KEY = _tag("work136", "semantic-slot-bucket", 1)
MERGE_POLICY = _tag("work136", "explicit-equal-slot-bit-witness", 1)
WIRE = _tag("work136", "typed-internal-wire", 1)
PRODUCER = _tag("work136", "producer-end", 1)
CONSUMER = _tag("work136", "consumer-end", 1)
ARGUMENT = _tag("work136", "argument-port", 1)
RESULT = _tag("work136", "result-port", 1)

PARITY_ADAPTER = _tag("work136", "parity-triangle-adapter", 1)
PARITY_CARRIER = _tag("work136", "parity-triangle-carrier", 1)
PARITY_PRESENTATION = _tag("work136", "slot-labelled-binary-triangle", 1)
PARITY_SORT = _tag("work136", "abstract-wire-value", 1)
PARITY_ROLE = _tag("work136", "slot-operation", 1)
PARITY_PATCH = _tag("work136", "induced-internal-class-patch", 1)
PARITY_ENUMERATOR = _tag("work136", "all-one-per-slot-patches-through-arity-3", 1)

WORK44_ADAPTER = _tag("work44", "bounded-cell-history-adapter", 1)
WORK44_CARRIER = _tag("work44", "bounded-cell-diagram", 1)
WORK44_PRESENTATION = _tag("work44", "U4,3-Fx-four-laws", 1)
WORK44_SORT = _tag("work44", "Fx-state", 1)
WORK44_REWRITE_ROLE = _tag("work44", "native-rewrite-occurrence", 1)
WORK44_EDGE_KEY = _tag("work44", "exact-native-edge-key", 1)
WORK44_GERM_KEY = _tag("work44", "local-rewrite-germ-candidate", 1)


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
    ):
        return False


def _port(
    local_id: str, polarity: of.PortPolarity, sort: of.Tag,
    role: of.Tag, ordinal: int,
) -> of.PortDecl:
    result = of.PortDecl(local_id, polarity, sort, role, ordinal)
    if not result.valid():
        raise ValueError("invalid Work-136 port")
    return result


def _end(
    history_id: str, owner: str, port_id: str, role: of.Tag, ordinal: int,
    *, interface: bool = False,
) -> of.IncidenceEnd:
    return of.IncidenceEnd(
        of.PortRef(history_id, owner, port_id, interface), role, ordinal,
    )


def _incidence(
    history_id: str, local_id: str,
    source_owner: str, source_port: str,
    target_owner: str, target_port: str,
    record: object,
    *, source_interface: bool = False, target_interface: bool = False,
) -> of.Incidence:
    return of._seal(of.Incidence(
        of.IncidenceRef(history_id, local_id), WIRE,
        (
            _end(history_id, source_owner, source_port, PRODUCER, 0,
                 interface=source_interface),
            _end(history_id, target_owner, target_port, CONSUMER, 1,
                 interface=target_interface),
        ),
        record, "",
    ))


def _occurrence(
    history_id: str, local_id: str, operation: of.Tag,
    role: of.Tag, ports: tuple[of.PortDecl, ...], local_state: object,
    *, guards: tuple[object, ...] = (), branch: object = (),
    ranks: tuple[object, ...] = (),
) -> of.Occurrence:
    return of._seal(of.Occurrence(
        of.OccurrenceRef(history_id, local_id), operation, role, ports,
        local_state, guards, branch, _tag("work136", "forward", 1), ranks, "",
    ))


def _key_specs(
    adapter: of.Tag, *, stored_id: of.Tag = STORED_KEY,
    candidate_id: of.Tag = CANDIDATE_KEY,
    candidate_facets: tuple[of.Tag, ...] | None = None,
) -> tuple[of.KeySpec, of.KeySpec]:
    stored = of._seal(of.KeySpec(
        stored_id, of.KeyRole.STORED, adapter, NORMALIZER,
        tuple(_tag("operation-fold", name, 1) for name in (
            "carrier", "presentation", "operation", "role", "ordered-ports",
            "local-state", "guards", "branch", "orientation", "ranks",
        )), (), "",
    ))
    candidate = of._seal(of.KeySpec(
        candidate_id, of.KeyRole.CANDIDATE, adapter, NORMALIZER,
        candidate_facets or (
            _tag("operation-fold", "operation", 1),
            _tag("operation-fold", "semantic-coordinate", 1),
        ),
        ("bucketing-only",), "",
    ))
    return stored, candidate


def _stored_value(
    history: of.OperationHistory, occurrence: of.Occurrence,
) -> object:
    return (
        history.carrier_kind, history.presentation, occurrence.operation,
        occurrence.operation_role,
        tuple((port.local_id, port.polarity.value, port.sort, port.role, port.ordinal)
              for port in occurrence.ports),
        occurrence.local_state, occurrence.guards, occurrence.branch,
        occurrence.orientation, occurrence.ranks,
    )


def _assignments(
    histories: tuple[of.OperationHistory, ...], adapter: of.Tag,
    candidate_value: Callable[[of.Occurrence], object],
    *, candidate_id: of.Tag = CANDIDATE_KEY,
    candidate_facets: tuple[of.Tag, ...] | None = None,
) -> tuple[of.KeySpec, of.KeySpec,
           tuple[of.KeyAssignment, ...], tuple[of.KeyAssignment, ...]]:
    stored_spec, candidate_spec = _key_specs(
        adapter, candidate_id=candidate_id,
        candidate_facets=candidate_facets,
    )
    history_map = {row.identifier: row for row in histories}
    occurrences = tuple(row for history in histories for row in history.occurrences)
    stored = of.make_key_assignments(
        histories, stored_spec,
        ((row.ref, _stored_value(history_map[row.ref.history_id], row))
         for row in occurrences),
    )
    candidate = of.make_key_assignments(
        histories, candidate_spec,
        ((row.ref, candidate_value(row)) for row in occurrences),
    )
    return stored_spec, candidate_spec, stored, candidate


def _merge_decision(
    identifier: str, members: tuple[of.OccurrenceRef, ...],
    candidate_key: of.Tag, witness: str,
    patches: tuple[str, ...],
) -> of.MergeDecision:
    return of._seal(of.MergeDecision(
        identifier, members, candidate_key, True, patches, (witness,),
        tuple(sorted({row.history_id for row in members})), True, None, "",
    ))


class LineageStatus(str, __import__("enum").Enum):
    JOINTLY_LIFTED = "jointly-lifted"
    CERTIFIED_LINEAGE_PHANTOM = "certified-lineage-phantom"
    NO_REGISTERED_LIFT_UNKNOWN = "no-registered-lift-unknown"


class SemanticStatus(str, __import__("enum").Enum):
    NOT_EVALUATED = "not-evaluated"
    SOURCE_EQUIVALENT = "source-equivalent"
    UNDEFINED = "undefined"
    NOVEL_DENOTATION = "novel-denotation"
    OBLIGATION_VIOLATION = "obligation-violation"


@dataclass(frozen=True, slots=True)
class TriangleAssessment:
    classes: tuple[str, str, str]
    pair_lift_counts: tuple[int, int, int]
    joint_lift_count: int
    lineage_status: LineageStatus
    semantic_status: SemanticStatus
    digest: str

    @property
    def semantic_phantom(self) -> bool:
        return (
            self.lineage_status is LineageStatus.CERTIFIED_LINEAGE_PHANTOM
            and self.semantic_status in (
                SemanticStatus.UNDEFINED,
                SemanticStatus.NOVEL_DENOTATION,
                SemanticStatus.OBLIGATION_VIOLATION,
            )
        )


@dataclass(frozen=True, slots=True)
class ParityFixture:
    identifier: str
    parity: str
    fold: of.OperationFold
    registry: jd.PatchLiftRegistry
    nerve: jd.LineageNerve
    quotient_shape_fingerprint: str
    pair_table: tuple[tuple[tuple[str, str], int], ...]
    triangles: tuple[TriangleAssessment, ...]
    complete_display_support: tuple[tuple[str, str, str], ...]
    complete_display: of.DisplaySnapshot
    complete_display_fingerprint: str
    witness_arity: int
    digest: str


@dataclass(frozen=True, slots=True)
class ParityComparison:
    identifier: str
    quotient_shape_equal: bool
    l0_support_equal: bool
    l0_multiset_equal: bool
    l1_support_equal: bool
    l1_multiset_equal: bool
    l2_support_equal: bool
    l2_multiset_equal: bool
    complete_display_equal: bool
    even_only_triangles: tuple[tuple[str, str, str], ...]
    odd_only_triangles: tuple[tuple[str, str, str], ...]
    pairwise_admitted_each: int
    jointly_admitted_each: int
    certified_lineage_phantoms_each: int
    certified_semantic_phantoms_each: int
    unevaluated_lineage_phantoms_each: int
    family_witness_arity: int
    digest: str


@dataclass(frozen=True, slots=True)
class NativeCellRecord:
    cell_id: int
    history_id: str
    kind: str
    left_edge_ids: tuple[int, ...]
    right_edge_ids: tuple[int, ...]
    common_target: int
    digest: str


@dataclass(frozen=True, slots=True)
class PathPhantomCensus:
    maximum_path_length: int
    quotient_support_by_length: tuple[tuple[int, int], ...]
    source_lifted_by_length: tuple[tuple[int, int], ...]
    lineage_phantoms_by_length: tuple[tuple[int, int], ...]
    quotient_support: int
    source_lifted: int
    lineage_phantoms: int
    lineage_phantom_paths: tuple[tuple[int, ...], ...]
    native_replay_lifted_phantoms: int
    semantic_native_replay_phantoms: int
    local_window_mismatch_by_arity: tuple[tuple[int, int], ...]
    least_contiguous_window_arity: int
    residual_at_arity_three: tuple[tuple[int, ...], ...]
    digest: str


@dataclass(frozen=True, slots=True)
class LocalGermCensus:
    candidate_key_id: of.Tag
    disposition: str
    maximum_word_length: int
    germ_classes: int
    pair_support: int
    pairwise_generated_triples: int
    source_lifted_triples: int
    lineage_only_native_triples: int
    native_invalid_triples: int
    largest_strong_component: int
    cyclic_candidate_language: bool
    unbounded_pair_closure_infinite: bool
    native_lineage_edge_path_example: tuple[int, ...]
    native_invalid_examples: tuple[tuple[object, ...], ...]
    semantic_mode: str
    digest: str


@dataclass(frozen=True, slots=True)
class NativeBoundaryControl:
    forward_generators: int
    reverse_generators: int
    native_cells: int
    one_letter_generator_boundaries_forward: int
    missing_one_letter_boundaries_forward: int
    one_letter_generator_boundaries_reverse: int
    missing_one_letter_boundaries_reverse: int
    digest: str


@dataclass(frozen=True, slots=True)
class Work44Adapter:
    identifier: str
    fold: of.OperationFold
    native_cells: tuple[NativeCellRecord, ...]
    orphan_edge_ids: tuple[int, ...]
    source_granularity: str
    patch_granularity: str
    source_histories: int
    source_occurrences: int
    exact_edge_classes: int
    nontrivial_classes: int
    singleton_classes: int
    source_incidences: int
    quotient_incidences: int
    pair_closure_inventory_paths: int
    path_census: PathPhantomCensus
    germ_census: LocalGermCensus
    boundary_control: NativeBoundaryControl
    retained_nonclaims: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class Work136JointDisplayReport:
    identifier: str
    even: ParityFixture
    odd: ParityFixture
    comparison: ParityComparison
    work44: Work44Adapter
    positive_cross_component_arrows: int
    retained_nonclaims: tuple[str, ...]
    digest: str


_SLOT_PORTS = {
    "A": (
        _port("to-B", of.PortPolarity.OUTPUT, PARITY_SORT, RESULT, 0),
        _port("to-C", of.PortPolarity.OUTPUT, PARITY_SORT, RESULT, 1),
    ),
    "B": (
        _port("to-A", of.PortPolarity.INPUT, PARITY_SORT, ARGUMENT, 0),
        _port("to-C", of.PortPolarity.OUTPUT, PARITY_SORT, RESULT, 1),
    ),
    "C": (
        _port("to-A", of.PortPolarity.INPUT, PARITY_SORT, ARGUMENT, 0),
        _port("to-B", of.PortPolarity.INPUT, PARITY_SORT, ARGUMENT, 1),
    ),
}

_PAIR_PORTS = {
    ("A", "B"): ("to-B", "to-A"),
    ("A", "C"): ("to-C", "to-A"),
    ("B", "C"): ("to-C", "to-B"),
}


def _parity_words(parity: str) -> tuple[tuple[int, int, int], ...]:
    wanted = 0 if parity == "even" else 1
    if parity not in ("even", "odd"):
        raise ValueError("parity is even or odd")
    return tuple(bits for bits in product((0, 1), repeat=3)
                 if sum(bits) % 2 == wanted)


def _parity_history(parity: str, bits: tuple[int, int, int]) -> of.OperationHistory:
    word = "".join(map(str, bits))
    identifier = f"work136/{parity}/{word}"
    occurrences = tuple(_occurrence(
        identifier, slot, _tag("work136", f"slot-{slot}", 1), PARITY_ROLE,
        _SLOT_PORTS[slot], ("semantic-slot", slot, "bit", bit),
        ranks=(("operation-rank", 0),),
    ) for slot, bit in zip(("A", "B", "C"), bits, strict=True))
    incidences = tuple(_incidence(
        identifier, left + right, left, source_port, right, target_port,
        ("slot-pair", left, right),
    ) for (left, right), (source_port, target_port) in _PAIR_PORTS.items())
    normal = of.NormalizedEncoding(
        NORMALIZER,
        ("work136/assignment", ("A", bits[0]), ("B", bits[1]), ("C", bits[2])),
    )
    return of.make_history(
        identifier, PARITY_CARRIER, PARITY_PRESENTATION, PARITY_ADAPTER,
        (), occurrences, incidences, (normal,),
        (f"work136/{parity}-checkerboard-source",),
    )


@lru_cache(maxsize=2)
def _build_parity_fold(parity: str) -> of.OperationFold:
    histories = tuple(_parity_history(parity, bits) for bits in _parity_words(parity))
    stored_spec, candidate_spec, stored, candidate = _assignments(
        histories, PARITY_ADAPTER,
        lambda row: ("slot-bit", row.local_state[1], row.local_state[3]),
    )
    classes: list[tuple[str, tuple[of.OccurrenceRef, ...]]] = []
    decisions: list[of.MergeDecision] = []
    for slot in ("A", "B", "C"):
        for bit in (0, 1):
            members = tuple(
                row.ref for history in histories for row in history.occurrences
                if row.ref.local_id == slot and row.local_state[3] == bit
            )
            class_id = f"{slot}{bit}"
            classes.append((class_id, members))
            decisions.append(_merge_decision(
                f"merge/{class_id}", members, candidate_spec.identifier,
                f"work136/equal-semantic-slot-bit/{class_id}",
                (f"class/{class_id}",),
            ))
    return of.build_operation_fold(
        f"work136/{parity}-checkerboard-fold", SCHEMA, PARITY_PRESENTATION,
        histories, stored_spec, candidate_spec, stored, candidate,
        tuple(decisions), tuple(classes), MERGE_POLICY,
    )


def _qinc_for_pair(fold: of.OperationFold, left: str, right: str) -> str:
    source_port, target_port = _PAIR_PORTS[(left[0], right[0])]
    wanted = {(left, source_port), (right, target_port)}
    matches = tuple(
        row.identifier for row in fold.incidences
        if {(end.owner_id, end.port_id) for end in row.class_ends
            if end.owner_kind == "class"} == wanted
    )
    if len(matches) != 1:
        raise AssertionError("parity quotient must have one exact pair incidence")
    return matches[0]


def _patch_id(classes: tuple[str, ...]) -> str:
    return "patch/" + "-".join(classes)


def _patch_encoding(classes: tuple[str, ...]) -> object:
    return (
        "work136/induced-slot-patch", PARITY_PATCH,
        tuple((class_id[0], class_id) for class_id in classes),
        tuple((left, right) for left, right in combinations(classes, 2)
              if left[0] != right[0]),
    )


@lru_cache(maxsize=2)
def _parity_registry(fold: of.OperationFold) -> jd.PatchLiftRegistry:
    patches: list[jd.PatchRecord] = []
    patch_map: dict[tuple[str, ...], jd.PatchRecord] = {}
    choices = tuple((f"{slot}{bit}",) for slot in ("A", "B", "C") for bit in (0, 1))
    class_sets: list[tuple[str, ...]] = list(choices)
    class_sets.extend(
        tuple(f"{slot}{bit}" for slot, bit in zip(slots, bits, strict=True))
        for slots in combinations(("A", "B", "C"), 2)
        for bits in product((0, 1), repeat=2)
    )
    class_sets.extend(tuple(f"{slot}{bit}" for slot, bit in zip(("A", "B", "C"), bits, strict=True))
                      for bits in product((0, 1), repeat=3))
    for classes in class_sets:
        seams = []
        for left_index, right_index in combinations(range(len(classes)), 2):
            left, right = classes[left_index], classes[right_index]
            if left[0] == right[0]:
                continue
            source_port, target_port = _PAIR_PORTS[(left[0], right[0])]
            seams.append((left_index, source_port, right_index, target_port,
                          _qinc_for_pair(fold, left, right)))
        patch = jd.make_patch_record(
            _patch_id(classes), fold, PARITY_PATCH, classes, seams,
            _patch_encoding(classes),
        )
        patches.append(patch)
        patch_map[classes] = patch

    occurrence_class = dict(fold.quotient.occurrence_classes)
    incidence_image = dict(fold.quotient.incidence_images)
    lifts: list[jd.PatchLift] = []
    for history in fold.histories:
        occurrence_by_class = {
            occurrence_class[row.ref]: row.ref for row in history.occurrences
        }
        for arity in range(1, 4):
            for selected_rows in combinations(history.occurrences, arity):
                classes = tuple(occurrence_class[row.ref] for row in selected_rows)
                patch = patch_map[classes]
                selected_refs = {row.ref for row in selected_rows}
                induced = tuple(
                    incidence.ref for incidence in history.incidences
                    if {
                        of.OccurrenceRef(end.port.history_id, end.port.owner_id)
                        for end in incidence.ends if not end.port.is_interface
                    }.issubset(selected_refs)
                )
                # Patch seams use the same semantic pair order as the source
                # history, so induced incidence order maps position-for-position.
                if tuple(incidence_image[row] for row in induced) != tuple(
                    seam.quotient_incidence_id for seam in patch.seams
                ):
                    raise AssertionError("parity seam order left the source order")
                lifts.append(jd.make_patch_lift(
                    f"lift/{history.identifier.rsplit('/', 1)[-1]}/{'-'.join(classes)}",
                    patch, fold, history.identifier,
                    tuple(occurrence_by_class[class_id] for class_id in classes),
                    induced,
                ))

    restrictions: list[jd.PatchRestriction] = []
    for parent_classes, parent in patch_map.items():
        if len(parent_classes) == 1:
            continue
        for omitted in range(len(parent_classes)):
            retained = tuple(index for index in range(len(parent_classes))
                             if index != omitted)
            child_classes = tuple(parent_classes[index] for index in retained)
            restrictions.append(of._seal(jd.PatchRestriction(
                f"restriction/{'-'.join(parent_classes)}/d{omitted}",
                parent.identifier, patch_map[child_classes].identifier,
                retained, "",
            )))
    return jd.make_patch_registry(
        f"work136/{fold.identifier.split('/')[1]}-patch-registry", fold,
        PARITY_ENUMERATOR, NORMALIZER, of.Completeness.EXHAUSTIVE,
        patches, lifts, restrictions,
    )


def _quotient_shape(fold: of.OperationFold) -> object:
    return (
        tuple((row.identifier, row.class_ports, row.stored_key_value,
               row.candidate_key_value) for row in fold.classes),
        tuple(sorted((row.kind, row.class_ends, row.record)
                     for row in fold.incidences)),
    )


def _pair_table(nerve: jd.LineageNerve) -> tuple[tuple[tuple[str, str], int], ...]:
    counts = Counter(
        tuple(sorted(row.ordered_classes)) for row in nerve.simplices
        if row.dimension == 1
    )
    classes = tuple(sorted({class_id for row in nerve.simplices
                            if row.dimension == 0 for class_id in row.ordered_classes}))
    return tuple((pair, counts[pair]) for pair in combinations(classes, 2))


def _triangle_assessments(
    registry: jd.PatchLiftRegistry,
) -> tuple[TriangleAssessment, ...]:
    patch_by_classes = {
        tuple(slot.class_id for slot in patch.slots): patch
        for patch in registry.patches
    }
    lift_count = Counter(row.patch_id for row in registry.lifts)
    rows: list[TriangleAssessment] = []
    for bits in product((0, 1), repeat=3):
        classes = tuple(f"{slot}{bit}" for slot, bit in zip(("A", "B", "C"), bits, strict=True))
        patch = patch_by_classes[classes]
        pair_counts = tuple(
            lift_count[patch_by_classes[tuple(classes[index] for index in pair)].identifier]
            for pair in combinations(range(3), 2)
        )
        joint = lift_count[patch.identifier]
        lineage = (
            LineageStatus.JOINTLY_LIFTED if joint
            else LineageStatus.CERTIFIED_LINEAGE_PHANTOM
            if registry.completeness is of.Completeness.EXHAUSTIVE
            else LineageStatus.NO_REGISTERED_LIFT_UNKNOWN
        )
        rows.append(of._seal(TriangleAssessment(
            classes, pair_counts, joint, lineage,
            SemanticStatus.NOT_EVALUATED, "",
        )))
    return tuple(rows)


def _complete_display(
    fold: of.OperationFold, registry: jd.PatchLiftRegistry,
    assessments: tuple[TriangleAssessment, ...],
) -> of.DisplaySnapshot:
    policy = of._seal(of.DisplayPolicy(
        _tag("work136", "jointly-witnessed-triangle-display", 1),
        PARITY_CARRIER, PARITY_ADAPTER, PARITY_ENUMERATOR, NORMALIZER,
        of.AdmissionMode.JOINTLY_WITNESSED, (PARITY_PATCH,), 3, True,
        ("one exact incidence-bearing source patch lift is required",), "",
    ))
    patch_by_classes = {
        tuple(slot.class_id for slot in patch.slots): patch
        for patch in registry.patches
    }
    lifts_by_patch = defaultdict(list)
    for lift in registry.lifts:
        lifts_by_patch[lift.patch_id].append(lift)
    records = []
    for assessment in assessments:
        if assessment.lineage_status is not LineageStatus.JOINTLY_LIFTED:
            continue
        patch = patch_by_classes[assessment.classes]
        lifts = tuple(lifts_by_patch[patch.identifier])
        if len(lifts) != 1:
            raise AssertionError("each parity triangle has zero or one source lift")
        records.append(of._seal(of.DisplayRecord(
            ("work136/assignment",) + tuple(
                (class_id[0], int(class_id[1]))
                for class_id in assessment.classes
            ),
            assessment.classes, (lifts[0].identifier,), (), "",
        )))
    return of.make_display_snapshot(
        fold, policy, of.Completeness.EXHAUSTIVE, records,
    )


@lru_cache(maxsize=2)
def build_parity_fixture(parity: str) -> ParityFixture:
    fold = _build_parity_fold(parity)
    registry = _parity_registry(fold)
    nerve = jd.build_lineage_nerve(
        f"work136/{parity}-lineage-nerve", fold, registry, 3,
    )
    assessments = _triangle_assessments(registry)
    support = tuple(row.classes for row in assessments
                    if row.lineage_status is LineageStatus.JOINTLY_LIFTED)
    display = _complete_display(fold, registry, assessments)
    result = of._seal(ParityFixture(
        f"fixture/work136-{parity}-checkerboard", parity, fold, registry, nerve,
        of._sha256(("work136/quotient-shape/v1", _quotient_shape(fold))),
        _pair_table(nerve), assessments, support, display,
        display.support_fingerprint.sha256,
        3, "",
    ))
    if not verify_parity_fixture(result):
        raise AssertionError("invalid Work-136 parity fixture")
    return result


def verify_parity_fixture(fixture: object) -> bool:
    def check() -> bool:
        expected_fold = _build_parity_fold(fixture.parity)
        expected_registry = _parity_registry(expected_fold)
        expected_nerve = jd.build_lineage_nerve(
            f"work136/{fixture.parity}-lineage-nerve",
            expected_fold, expected_registry, 3,
        )
        expected_triangles = _triangle_assessments(expected_registry)
        expected_display = _complete_display(
            expected_fold, expected_registry, expected_triangles,
        )
        if not (
            of._seal_valid(fixture, ParityFixture)
            and fixture.parity in ("even", "odd")
            and fixture.identifier
                == f"fixture/work136-{fixture.parity}-checkerboard"
            and fixture.fold == expected_fold
            and fixture.registry == expected_registry
            and fixture.nerve == expected_nerve
            and of.operation_fold_valid(fixture.fold)
            and jd.patch_registry_valid(fixture.registry, fixture.fold)
            and jd.lineage_nerve_valid(
                fixture.nerve, fixture.fold, fixture.registry,
            )
            and fixture.fold.digest == fixture.registry.fold_digest
            and fixture.fold.digest == fixture.nerve.fold_digest
            and fixture.registry.completeness is of.Completeness.EXHAUSTIVE
            and len(fixture.fold.histories) == 4
            and len(fixture.fold.unfold.occurrence_refs) == 12
            and len(fixture.fold.classes) == 6
            and all(len(row.members) == 2 for row in fixture.fold.classes)
            and len(fixture.fold.unfold.incidence_refs) == 12
            and len(fixture.fold.incidences) == 12
            and len(fixture.registry.patches) == 26
            and len(fixture.registry.restrictions) == 48
            and len(fixture.registry.lifts) == 28
            and fixture.nerve.f_vector == (12, 12, 4)
            and fixture.nerve.support_f_vector == (6, 12, 4)
            and len(fixture.pair_table) == 15
            and fixture.pair_table == _pair_table(expected_nerve)
            and Counter(count for _pair, count in fixture.pair_table)
                == Counter({1: 12, 0: 3})
            and len(fixture.triangles) == 8
            and all(of._seal_valid(row, TriangleAssessment)
                    for row in fixture.triangles)
            and fixture.triangles == expected_triangles
            and fixture.complete_display == expected_display
            and of.display_snapshot_valid(fixture.complete_display, fixture.fold)
            and fixture.complete_display.completeness is of.Completeness.EXHAUSTIVE
            and sum(row.joint_lift_count == 1 for row in fixture.triangles) == 4
            and sum(row.joint_lift_count == 0 for row in fixture.triangles) == 4
            and all(row.pair_lift_counts == (1, 1, 1)
                    for row in fixture.triangles)
            and all(row.semantic_status is SemanticStatus.NOT_EVALUATED
                    and not row.semantic_phantom for row in fixture.triangles)
            and fixture.witness_arity == 3
        ):
            return False
        return (
            fixture.quotient_shape_fingerprint
                == of._sha256(("work136/quotient-shape/v1", _quotient_shape(fixture.fold)))
            and fixture.complete_display_support == tuple(
                row.classes for row in fixture.triangles
                if row.lineage_status is LineageStatus.JOINTLY_LIFTED
            )
            and fixture.complete_display_fingerprint
                == fixture.complete_display.support_fingerprint.sha256
        )
    return _fails_closed(check)


def build_parity_comparison(
    even: ParityFixture | None = None, odd: ParityFixture | None = None,
) -> ParityComparison:
    even = build_parity_fixture("even") if even is None else even
    odd = build_parity_fixture("odd") if odd is None else odd
    shadows_even = tuple(jd.lineage_shadow(even.nerve, arity) for arity in (1, 2, 3))
    shadows_odd = tuple(jd.lineage_shadow(odd.nerve, arity) for arity in (1, 2, 3))
    even_support = set(even.complete_display_support)
    odd_support = set(odd.complete_display_support)
    first_distinguishing_arity = next(
        arity for arity, (left, right) in enumerate(
            zip(shadows_even, shadows_odd, strict=True), start=1
        )
        if (left.support_fingerprint, left.multiset_fingerprint)
            != (right.support_fingerprint, right.multiset_fingerprint)
    )
    pairwise_admitted = tuple(sum(all(count > 0 for count in row.pair_lift_counts)
                                    for row in fixture.triangles)
                                for fixture in (even, odd))
    jointly_admitted = tuple(sum(row.joint_lift_count > 0 for row in fixture.triangles)
                             for fixture in (even, odd))
    lineage_phantoms = tuple(sum(
        row.lineage_status is LineageStatus.CERTIFIED_LINEAGE_PHANTOM
        for row in fixture.triangles
    ) for fixture in (even, odd))
    semantic_phantoms = tuple(sum(row.semantic_phantom for row in fixture.triangles)
                              for fixture in (even, odd))
    unevaluated_lineage = tuple(sum(
        row.lineage_status is LineageStatus.CERTIFIED_LINEAGE_PHANTOM
        and row.semantic_status is SemanticStatus.NOT_EVALUATED
        for row in fixture.triangles
    ) for fixture in (even, odd))
    if not (len(set(pairwise_admitted)) == len(set(jointly_admitted))
            == len(set(lineage_phantoms)) == len(set(semantic_phantoms))
            == len(set(unevaluated_lineage)) == 1):
        raise AssertionError("the parity fixtures lost their symmetric counts")
    result = of._seal(ParityComparison(
        "comparison/work136-checkerboard-parity",
        even.quotient_shape_fingerprint == odd.quotient_shape_fingerprint,
        shadows_even[0].support_fingerprint == shadows_odd[0].support_fingerprint,
        shadows_even[0].multiset_fingerprint == shadows_odd[0].multiset_fingerprint,
        shadows_even[1].support_fingerprint == shadows_odd[1].support_fingerprint,
        shadows_even[1].multiset_fingerprint == shadows_odd[1].multiset_fingerprint,
        shadows_even[2].support_fingerprint == shadows_odd[2].support_fingerprint,
        shadows_even[2].multiset_fingerprint == shadows_odd[2].multiset_fingerprint,
        even.complete_display_fingerprint == odd.complete_display_fingerprint,
        tuple(sorted(even_support - odd_support)), tuple(sorted(odd_support - even_support)),
        pairwise_admitted[0], jointly_admitted[0], lineage_phantoms[0],
        semantic_phantoms[0], unevaluated_lineage[0],
        first_distinguishing_arity, "",
    ))
    if not (
        result.quotient_shape_equal and result.l0_support_equal
        and result.l0_multiset_equal and result.l1_support_equal
        and result.l1_multiset_equal and not result.l2_support_equal
        and not result.l2_multiset_equal and not result.complete_display_equal
        and len(result.even_only_triangles) == 4
        and len(result.odd_only_triangles) == 4
    ):
        raise AssertionError("parity comparison did not falsify pairwise sufficiency")
    return result


def _work44_ports() -> tuple[of.PortDecl, ...]:
    return (
        _port("in", of.PortPolarity.INPUT, WORK44_SORT, ARGUMENT, 0),
        _port("out", of.PortPolarity.OUTPUT, WORK44_SORT, RESULT, 0),
    )


def _edge_signature(fiber: pg.EvaluationFiber, edge: pg.RewriteEdge) -> object:
    return (
        "native-edge", edge.id, edge.source, edge.target, edge.redex.rule,
        edge.redex.node_path, edge.redex.slot,
        fiber.vertices[edge.source], fiber.vertices[edge.target],
    )


def _edge_local_germ(fiber: pg.EvaluationFiber, edge: pg.RewriteEdge) -> object:
    before = pg.subterm(fiber.vertices[edge.source], edge.redex.node_path)
    local = pg.OccurrenceRedex(edge.redex.rule, (), edge.redex.slot)
    after = pg.apply_redex(before, local)
    return edge.redex.rule, before, after


def _work44_occurrence(
    history_id: str, local_id: str, fiber: pg.EvaluationFiber,
    edge: pg.RewriteEdge,
) -> of.Occurrence:
    return _occurrence(
        history_id, local_id, _tag("work44", edge.redex.rule, 1),
        WORK44_REWRITE_ROLE, _work44_ports(), _edge_signature(fiber, edge),
        branch=("redex-placement", edge.redex.node_path, edge.redex.slot),
        ranks=(("rewrite-rank", 1),),
    )


def _work44_cell_history(
    fiber: pg.EvaluationFiber, cell: pg.RewriteTwoCell,
) -> of.OperationHistory:
    identifier = f"work44/cell-{cell.id}"
    interface = (
        _port("source", of.PortPolarity.INPUT, WORK44_SORT, ARGUMENT, 0),
        _port("target", of.PortPolarity.OUTPUT, WORK44_SORT, RESULT, 0),
    )
    occurrence_rows: list[of.Occurrence] = []
    incidences: list[of.Incidence] = []
    for side, edge_ids in (("left", cell.left), ("right", cell.right)):
        local_ids = tuple(f"{side}-{index}" for index in range(len(edge_ids)))
        occurrence_rows.extend(
            _work44_occurrence(identifier, local_id, fiber, fiber.edges[edge_id])
            for local_id, edge_id in zip(local_ids, edge_ids, strict=True)
        )
        incidences.append(_incidence(
            identifier, f"{side}-source", "interface", "source",
            local_ids[0], "in", ("arm-boundary", side, "source"),
            source_interface=True,
        ))
        incidences.extend(_incidence(
            identifier, f"{side}-wire-{index}", local_ids[index], "out",
            local_ids[index + 1], "in", ("arm-adjacency",),
        ) for index in range(len(local_ids) - 1))
        incidences.append(_incidence(
            identifier, f"{side}-target", local_ids[-1], "out",
            "interface", "target", ("arm-boundary", side, "target"),
            target_interface=True,
        ))
    occurrences = tuple(occurrence_rows)
    incidence_rows = tuple(incidences)
    normal = of.NormalizedEncoding(NORMALIZER, (
        "work44/native-cell", cell.id, cell.kind, cell.left, cell.right,
        cell.common_target,
    ))
    return of.make_history(
        identifier, WORK44_CARRIER, WORK44_PRESENTATION, WORK44_ADAPTER,
        interface, occurrences, incidence_rows, (normal,),
        (f"work44/native-two-cell/{cell.id}",),
    )


def _work44_singleton_history(
    fiber: pg.EvaluationFiber, edge_id: int,
) -> of.OperationHistory:
    identifier = f"work44/orphan-edge-{edge_id}"
    interface = (
        _port("source", of.PortPolarity.INPUT, WORK44_SORT, ARGUMENT, 0),
        _port("target", of.PortPolarity.OUTPUT, WORK44_SORT, RESULT, 0),
    )
    occurrence = _work44_occurrence(identifier, "edge", fiber, fiber.edges[edge_id])
    incidences = (
        _incidence(identifier, "source", "interface", "source", "edge", "in",
                   ("singleton-boundary", "source"), source_interface=True),
        _incidence(identifier, "target", "edge", "out", "interface", "target",
                   ("singleton-boundary", "target"), target_interface=True),
    )
    return of.make_history(
        identifier, WORK44_CARRIER, WORK44_PRESENTATION, WORK44_ADAPTER,
        interface, (occurrence,), incidences,
        (of.NormalizedEncoding(NORMALIZER, ("work44/orphan-edge", edge_id)),),
        (f"work44/native-edge/{edge_id}",),
    )


def _work44_edge_id(occurrence: of.Occurrence) -> int:
    return occurrence.local_state[1]


def _build_work44_fold(
    fiber: pg.EvaluationFiber, cells: tuple[pg.RewriteTwoCell, ...],
) -> tuple[of.OperationFold, tuple[NativeCellRecord, ...], tuple[int, ...]]:
    used = {edge_id for cell in cells for arm in (cell.left, cell.right) for edge_id in arm}
    orphans = tuple(edge.id for edge in fiber.edges if edge.id not in used)
    histories = tuple(_work44_cell_history(fiber, cell) for cell in cells) + tuple(
        _work44_singleton_history(fiber, edge_id) for edge_id in orphans
    )
    stored_spec, candidate_spec, stored, candidate = _assignments(
        histories, WORK44_ADAPTER,
        lambda row: ("native-edge-id", _work44_edge_id(row)),
        candidate_id=WORK44_EDGE_KEY,
        candidate_facets=(
            _tag("work44", "native-edge-identity", 1),
            _tag("work44", "exact-redex-placement", 1),
        ),
    )
    classes: list[tuple[str, tuple[of.OccurrenceRef, ...]]] = []
    decisions: list[of.MergeDecision] = []
    members_by_edge = {
        edge.id: tuple(
            row.ref for history in histories for row in history.occurrences
            if _work44_edge_id(row) == edge.id
        ) for edge in fiber.edges
    }
    for edge in fiber.edges:
        members = members_by_edge[edge.id]
        class_id = f"edge/{edge.id:03d}"
        classes.append((class_id, members))
        if len(members) > 1:
            decisions.append(_merge_decision(
                f"merge/edge-{edge.id:03d}", members, candidate_spec.identifier,
                f"work44/exact-native-edge/{edge.id}",
                (),
            ))
    fold = of.build_operation_fold(
        "work136/work44-exact-edge-fold", SCHEMA, WORK44_PRESENTATION,
        histories, stored_spec, candidate_spec, stored, candidate,
        tuple(decisions), tuple(classes),
        _tag("work44", "exact-native-edge-identity", 1),
    )
    records = tuple(of._seal(NativeCellRecord(
        cell.id, f"work44/cell-{cell.id}", cell.kind, cell.left, cell.right,
        cell.common_target, "",
    )) for cell in cells)
    return fold, records, orphans


def _all_native_paths(fiber: pg.EvaluationFiber) -> set[tuple[int, ...]]:
    paths: set[tuple[int, ...]] = set()
    for edge in fiber.edges:
        stack = [(edge.target, (edge.id,))]
        while stack:
            vertex, path = stack.pop()
            if path in paths:
                continue
            paths.add(path)
            stack.extend((fiber.edges[next_id].target, path + (next_id,))
                         for next_id in fiber.outgoing[vertex])
    return paths


def _source_path_support(
    cells: tuple[pg.RewriteTwoCell, ...], orphan_ids: tuple[int, ...],
) -> set[tuple[int, ...]]:
    result = {(edge_id,) for edge_id in orphan_ids}
    for cell in cells:
        for arm in (cell.left, cell.right):
            result.update(tuple(arm[start:stop])
                          for start in range(len(arm))
                          for stop in range(start + 1, len(arm) + 1))
    return result


def _pair_closure_paths(
    fiber: pg.EvaluationFiber, source_support: set[tuple[int, ...]],
) -> set[tuple[int, ...]]:
    singles = {path[0] for path in source_support if len(path) == 1}
    pairs = {path for path in source_support if len(path) == 2}
    adjacency: dict[int, tuple[int, ...]] = {
        edge_id: tuple(sorted(right for left, right in pairs if left == edge_id))
        for edge_id in singles
    }
    result: set[tuple[int, ...]] = set()
    for edge_id in sorted(singles):
        stack = [(edge_id,)]
        while stack:
            path = stack.pop()
            if path in result:
                continue
            result.add(path)
            stack.extend(path + (right,) for right in adjacency[path[-1]])
    # Work44 is acyclic under exact native edges.  Assert pair closure did not
    # manufacture a non-native path before using it as a lineage census.
    if not result.issubset(_all_native_paths(fiber)):
        raise AssertionError("exact-edge pair closure left native F_x")
    return result


def _path_census(
    fiber: pg.EvaluationFiber, cells: tuple[pg.RewriteTwoCell, ...],
    orphan_ids: tuple[int, ...],
) -> PathPhantomCensus:
    source = _source_path_support(cells, orphan_ids)
    quotient = _pair_closure_paths(fiber, source)
    phantoms = quotient - source
    by_length = lambda rows: tuple(sorted(Counter(map(len, rows)).items()))
    mismatches: list[tuple[int, int]] = []
    for arity in range(1, 6):
        locally_admitted = {
            path for path in quotient
            if all(tuple(path[start:start + min(arity, len(path))]) in source
                   for start in range(len(path) - min(arity, len(path)) + 1))
        }
        mismatches.append((arity, len(locally_admitted - source)))
    residual = tuple(sorted(
        path for path in quotient - source if len(path) > 3
        and all(tuple(path[start:start + 3]) in source
                for start in range(len(path) - 2))
    ))
    return of._seal(PathPhantomCensus(
        max(map(len, quotient)), by_length(quotient), by_length(source),
        by_length(phantoms), len(quotient), len(source), len(phantoms),
        tuple(sorted(phantoms)), len(phantoms), 0,
        tuple(mismatches), 4, residual, "",
    ))


def _tarjan_largest(vertices: set[object], edges: set[tuple[object, object]]) -> int:
    adjacency = {vertex: [] for vertex in vertices}
    for source, target in edges:
        adjacency[source].append(target)
    index = 0
    indices: dict[object, int] = {}
    low: dict[object, int] = {}
    stack: list[object] = []
    on_stack: set[object] = set()
    sizes: list[int] = []

    def visit(vertex: object) -> None:
        nonlocal index
        indices[vertex] = low[vertex] = index
        index += 1
        stack.append(vertex)
        on_stack.add(vertex)
        for target in adjacency[vertex]:
            if target not in indices:
                visit(target)
                low[vertex] = min(low[vertex], low[target])
            elif target in on_stack:
                low[vertex] = min(low[vertex], indices[target])
        if low[vertex] == indices[vertex]:
            size = 0
            while True:
                member = stack.pop()
                on_stack.remove(member)
                size += 1
                if member == vertex:
                    break
            sizes.append(size)

    for vertex in sorted(vertices, key=repr):
        if vertex not in indices:
            visit(vertex)
    return max(sizes, default=0)


def _local_germ_census(
    fiber: pg.EvaluationFiber, cells: tuple[pg.RewriteTwoCell, ...],
) -> LocalGermCensus:
    germ = {edge.id: _edge_local_germ(fiber, edge) for edge in fiber.edges}
    source_words = {
        tuple(germ[edge_id] for edge_id in arm[start:stop])
        for cell in cells for arm in (cell.left, cell.right)
        for start in range(len(arm)) for stop in range(start + 1, len(arm) + 1)
    }
    # Candidate classes range over the complete 111-edge fiber, including the
    # five exact-edge singleton controls which occur in no native cell arm.
    vertices = set(germ.values())
    pairs = {word for word in source_words if len(word) == 2}
    triples = {(left, middle, right)
               for left, middle in pairs for middle2, right in pairs
               if middle == middle2}
    source_triples = {word for word in source_words if len(word) == 3}
    native_triples = {
        tuple(germ[edge_id] for edge_id in path)
        for path in _all_native_paths(fiber) if len(path) == 3
    }
    lineage_only = (triples & native_triples) - source_triples
    native_invalid = triples - native_triples
    native_lineage_edge_path = (3, 25, 26)
    if tuple(germ[edge_id] for edge_id in native_lineage_edge_path) not in lineage_only:
        raise AssertionError("named Work44 lineage-only native path disappeared")
    first, second = germ[55], germ[25]
    examples = ((first, second, first), (second, first, second))
    if not set(examples).issubset(native_invalid):
        raise AssertionError("cell-42 ABA/BAB native-invalid control disappeared")
    largest = _tarjan_largest(vertices, pairs)
    return of._seal(LocalGermCensus(
        WORK44_GERM_KEY,
        "hypothetical finite candidate-key pair language; no fold is admitted",
        3, len(vertices), len(pairs), len(triples), len(source_triples),
        len(lineage_only), len(native_invalid), largest, largest > 1,
        largest > 1, native_lineage_edge_path, examples,
        "native-rewrite-replay; polynomial value alone is a negative control",
        "",
    ))


def _boundary_control(
    fiber: pg.EvaluationFiber, cells: tuple[pg.RewriteTwoCell, ...],
) -> NativeBoundaryControl:
    forward = pg.fundamental_presentation(fiber, cells, reverse_tree=False)
    reverse = pg.fundamental_presentation(fiber, cells, reverse_tree=True)

    def one_letter_count(presentation: pg.Presentation) -> int:
        present = {abs(word[0]) for word in presentation.relators if len(word) == 1}
        return len(present)

    forward_one = one_letter_count(forward)
    reverse_one = one_letter_count(reverse)
    return of._seal(NativeBoundaryControl(
        forward.n_generators, reverse.n_generators, len(cells),
        forward_one, forward.n_generators - forward_one,
        reverse_one, reverse.n_generators - reverse_one,
        "",
    ))


@lru_cache(maxsize=1)
def _assemble_work44_adapter() -> Work44Adapter:
    fiber = pg.build_x_fiber()
    cells, unresolved = pg.build_branching_cells(fiber)
    if unresolved:
        raise AssertionError("Work44 frozen bounded fiber gained unresolved branches")
    fold, records, orphans = _build_work44_fold(fiber, cells)
    path_census = _path_census(fiber, cells, orphans)
    result = of._seal(Work44Adapter(
        "adapter/work136-work44-native-cells", fold, records, orphans,
        "83 native two-arm bounded-cell diagrams plus five singleton edges",
        "contiguous patches inside one named arm plus five singleton orphan patches; arms remain in their cell history",
        len(fold.histories), len(fold.unfold.occurrence_refs), len(fold.classes),
        sum(len(row.members) > 1 for row in fold.classes),
        sum(len(row.members) == 1 for row in fold.classes),
        len(fold.unfold.incidence_refs), len(fold.incidences),
        len(path_census.lineage_phantom_paths), path_census,
        _local_germ_census(fiber, cells), _boundary_control(fiber, cells),
        (
            "native RewriteTwoCell identity is not inferred from boundary words",
            "the 48 exact-edge lineage phantoms are not semantic phantoms under constant polynomial value",
            "the local-germ language is frozen only through word length three",
            "no Work44 Sage or homology result is replayed",
        ), "",
    ))
    return result


@lru_cache(maxsize=1)
def build_work44_adapter() -> Work44Adapter:
    result = _assemble_work44_adapter()
    if not verify_work44_adapter(result):
        raise AssertionError("invalid Work44 joint-display adapter")
    return result


def verify_work44_adapter(adapter: object) -> bool:
    def check() -> bool:
        expected = _assemble_work44_adapter()
        return (
        of._seal_valid(adapter, Work44Adapter) and adapter == expected
        and of.operation_fold_valid(adapter.fold)
        and len(adapter.native_cells) == 83
        and all(of._seal_valid(row, NativeCellRecord) for row in adapter.native_cells)
        and adapter.orphan_edge_ids == (39, 40, 41, 68, 96)
        and adapter.source_granularity
            == "83 native two-arm bounded-cell diagrams plus five singleton edges"
        and adapter.patch_granularity
            == "contiguous patches inside one named arm plus five singleton orphan patches; arms remain in their cell history"
        and adapter.source_histories == 88
        and adapter.source_occurrences == 262
        and adapter.exact_edge_classes == 111
        and adapter.nontrivial_classes == 74
        and adapter.singleton_classes == 37
        and adapter.source_incidences == 433
        and adapter.quotient_incidences == 413
        and adapter.pair_closure_inventory_paths == 48
        and all(row.checked_pairwise_only for row in adapter.fold.merge_decisions)
        and all(not row.newly_combinable_patches
                for row in adapter.fold.merge_decisions)
        and adapter.fold.candidate_key_spec.identifier == WORK44_EDGE_KEY
        and adapter.path_census.maximum_path_length == 5
        and of._seal_valid(adapter.path_census, PathPhantomCensus)
        and adapter.path_census.quotient_support_by_length
            == ((1, 111), (2, 71), (3, 35), (4, 13), (5, 6))
        and adapter.path_census.source_lifted_by_length
            == ((1, 111), (2, 71), (3, 6))
        and adapter.path_census.lineage_phantoms_by_length
            == ((3, 29), (4, 13), (5, 6))
        and adapter.path_census.quotient_support == 236
        and adapter.path_census.source_lifted == 188
        and adapter.path_census.lineage_phantoms == 48
        and len(adapter.path_census.lineage_phantom_paths) == 48
        and adapter.path_census.native_replay_lifted_phantoms == 48
        and adapter.path_census.semantic_native_replay_phantoms == 0
        and adapter.path_census.local_window_mismatch_by_arity
            == ((1, 48), (2, 48), (3, 2), (4, 0), (5, 0))
        and adapter.path_census.least_contiguous_window_arity == 4
        and adapter.path_census.residual_at_arity_three
            == ((85, 87, 55, 24), (85, 87, 55, 25))
        and adapter.germ_census.germ_classes == 49
        and of._seal_valid(adapter.germ_census, LocalGermCensus)
        and adapter.germ_census.candidate_key_id == WORK44_GERM_KEY
        and adapter.germ_census.disposition
            == "hypothetical finite candidate-key pair language; no fold is admitted"
        and adapter.germ_census.pair_support == 58
        and adapter.germ_census.pairwise_generated_triples == 180
        and adapter.germ_census.source_lifted_triples == 6
        and adapter.germ_census.lineage_only_native_triples == 23
        and adapter.germ_census.native_invalid_triples == 151
        and adapter.germ_census.largest_strong_component == 11
        and adapter.germ_census.unbounded_pair_closure_infinite
        and adapter.boundary_control.forward_generators == 62
        and of._seal_valid(adapter.boundary_control, NativeBoundaryControl)
        and adapter.boundary_control.reverse_generators == 62
        and adapter.boundary_control.native_cells == 83
        and adapter.boundary_control.one_letter_generator_boundaries_forward == 27
        and adapter.boundary_control.missing_one_letter_boundaries_forward == 35
        and adapter.boundary_control.one_letter_generator_boundaries_reverse == 27
        and adapter.boundary_control.missing_one_letter_boundaries_reverse == 35
        )
    return _fails_closed(check)


@lru_cache(maxsize=1)
def build_work136_joint_display_report() -> Work136JointDisplayReport:
    even = build_parity_fixture("even")
    odd = build_parity_fixture("odd")
    comparison = build_parity_comparison(even, odd)
    work44 = build_work44_adapter()
    result = of._seal(Work136JointDisplayReport(
        WORK136_IDENTIFIER, even, odd, comparison, work44, 0,
        (
            "no sheaf, site, locality, or unique-gluing theorem",
            "no interface-collar or open-patch exactness theorem",
            "no degeneracies or full simplicial-set structure",
            "no global finite witness arity",
            "no semantic phantom without named semantic evidence",
            "no topology, metric, Hodge, ETP-to-EML, or cross-carrier promotion",
        ), "",
    ))
    if not verify_work136_joint_display_report(result, check_expected=False):
        raise AssertionError("invalid Work-136 joint-display report")
    return result


def verify_work136_joint_display_report(
    report: object, *, check_expected: bool = True,
) -> bool:
    return _fails_closed(lambda: (
        of._seal_valid(report, Work136JointDisplayReport)
        and report.identifier == WORK136_IDENTIFIER
        and verify_parity_fixture(report.even)
        and verify_parity_fixture(report.odd)
        and report.comparison == build_parity_comparison(report.even, report.odd)
        and verify_work44_adapter(report.work44)
        and report.positive_cross_component_arrows == 0
        and bool(report.retained_nonclaims)
        and (not check_expected or report.digest == EXPECTED_REPORT_DIGEST)
    ))


def self_check() -> bool:
    return verify_work136_joint_display_report(build_work136_joint_display_report())


if __name__ == "__main__":
    report = build_work136_joint_display_report()
    print("work136", report.digest)
    print("parity", report.even.nerve.f_vector, report.odd.nerve.f_vector,
          report.comparison.family_witness_arity)
    print("work44", report.work44.path_census.quotient_support,
          report.work44.path_census.lineage_phantoms,
          report.work44.germ_census.native_invalid_triples)
