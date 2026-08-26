"""Bounded Work-132 context adapter for the repeated ``add`` occurrence pair.

The frozen Work-135 scalar tree contains two occurrences of the normalized
coordinate ``log(x)+y``.  This module retains two independently valid quotient
endpoints -- all nine tree occurrences separate, and only ``add-left`` /
``add-right`` merged -- and places the explicit execute/skip interval between
them.  The interval is the contextual image of ``P_2``; it is not encoded by an
accepted :class:`operation_fold.MergeDecision`, because such a decision belongs
to the executed endpoint rather than to the pending one-cell.

The whole source square has a literal left/right involution.  It exchanges the
four repeated pairs, the corresponding interface ports and source incidences,
and the two multiplication input ports.  The checks below replay that action on
the source and on both quotient projections.

All sixteen choices of the four typed pair merges are retained only as a
statewise structural candidate for ``(P_2)^4``.  They do not establish joint
interchange, and the four distinct semantic coordinates must not be read as one
four-occurrence ``P_4`` fiber.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
from typing import Callable

from . import occurrence_fiber as occ
from . import operation_fold as of
from . import operation_fold_work135 as w135


__all__ = [
    "WORK132_CONTEXT_IDENTIFIER", "ContextFaceKind", "ContextEndpoint",
    "ContextFace", "ContextualP2History", "ContextSwapCertificate",
    "ColoredCandidateState", "ColoredProductCandidate",
    "Work132OccurrenceContextReport", "build_work132_occurrence_context_report",
    "verify_work132_occurrence_context_report", "self_check",
]


WORK132_CONTEXT_IDENTIFIER = "Coh_poly/work138-work132-add-context/v1"


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
    ):
        return False


def _tag(namespace: str, name: str, version: int = 1) -> of.Tag:
    result = of.Tag(namespace, name, version)
    if not result.valid():
        raise ValueError("invalid Work-132 context tag")
    return result


CONTEXT_PRESENTATION = _tag("work138", "work132-add-context", 1)

PAIR_SPECS: tuple[tuple[str, str, str], ...] = (
    ("x", "x-left", "x-right"),
    ("log", "log-left", "log-right"),
    ("y", "y-left", "y-right"),
    ("add", "add-left", "add-right"),
)

OCCURRENCE_SWAP: tuple[tuple[str, str], ...] = (
    ("x-left", "x-right"), ("x-right", "x-left"),
    ("log-left", "log-right"), ("log-right", "log-left"),
    ("y-left", "y-right"), ("y-right", "y-left"),
    ("add-left", "add-right"), ("add-right", "add-left"),
    ("mul-root", "mul-root"),
)

INTERFACE_SWAP: tuple[tuple[str, str], ...] = (
    ("x-left", "x-right"), ("x-right", "x-left"),
    ("y-left", "y-right"), ("y-right", "y-left"),
    ("result", "result"),
)

INCIDENCE_SWAP: tuple[tuple[str, str], ...] = (
    ("e00", "e06"), ("e06", "e00"),
    ("e01", "e07"), ("e07", "e01"),
    ("e02", "e08"), ("e08", "e02"),
    ("e03", "e09"), ("e09", "e03"),
    ("e04", "e10"), ("e10", "e04"),
    ("e05", "e11"), ("e11", "e05"),
    ("e12", "e12"),
)

MULTIPLICATION_PORT_SWAP: tuple[tuple[str, str], ...] = (
    ("in0", "in1"), ("in1", "in0"), ("out", "out"),
)


class ContextFaceKind(str, Enum):
    EXECUTE = "execute"
    SKIP = "skip"


@dataclass(frozen=True, slots=True)
class ContextEndpoint:
    identifier: str
    disposition: str
    focused_partition: tuple[tuple[of.OccurrenceRef, ...], ...]
    fold: of.OperationFold
    source_display: of.DisplaySnapshot
    source_occurrence_count: int
    source_incidence_count: int
    quotient_class_count: int
    quotient_incidence_count: int
    source_lift_checked: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ContextFace:
    kind: ContextFaceKind
    axis_index: int
    target_endpoint_id: str
    target_endpoint_digest: str
    target_state: occ.OccurrenceState
    coefficient: int
    digest: str


@dataclass(frozen=True, slots=True)
class ContextualP2History:
    identifier: str
    normalized_coordinate: object
    occurrence_axis: tuple[of.OccurrenceRef, of.OccurrenceRef]
    source_state: occ.OccurrenceState
    proposal: occ.Proposal
    p2_complex_digest: str
    p2_cell_digest: str
    faces: tuple[ContextFace, ContextFace]
    boundary: tuple[tuple[str, int], tuple[str, int]]
    boolean_outcome_count: int
    s2_action_checked: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ContextSwapCertificate:
    identifier: str
    occurrence_permutation: tuple[tuple[str, str], ...]
    interface_permutation: tuple[tuple[str, str], ...]
    multiplication_port_permutation: tuple[tuple[str, str], ...]
    incidence_permutation: tuple[tuple[str, str], ...]
    involution_checked: bool
    source_context_preserved: bool
    separate_endpoint_preserved: bool
    merged_endpoint_preserved: bool
    p2_history_preserved: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ColoredCandidateState:
    mask: int
    merged_coordinates: tuple[str, ...]
    class_partition: tuple[tuple[str, ...], ...]
    fold_digest: str
    quotient_class_count: int
    quotient_incidence_count: int
    source_projection_checked: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ColoredProductCandidate:
    identifier: str
    typed_profile: tuple[tuple[str, tuple[str, ...]], ...]
    multiplicity_profile: tuple[int, ...]
    states: tuple[ColoredCandidateState, ...]
    all_sixteen_statewise_quotients_valid: bool
    distinct_statewise_partitions_checked: bool
    candidate_kind: str
    p4_same_coordinate_obligation_passes: bool
    interchange_theorem_claimed: bool
    missing_obligations: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class Work132OccurrenceContextReport:
    identifier: str
    source_fixture_digest: str
    source_history_digest: str
    source_fold_digest: str
    separate_endpoint: ContextEndpoint
    merged_endpoint: ContextEndpoint
    history: ContextualP2History
    swap: ContextSwapCertificate
    colored_candidate: ColoredProductCandidate
    positive_contextual_p2_adapters: int
    positive_contextual_p4_adapters: int
    retained_nonclaims: tuple[str, ...]
    digest: str


def _maps(rows: tuple[tuple[str, str], ...]) -> dict[str, str]:
    result = dict(rows)
    if len(result) != len(rows):
        raise ValueError("context permutation has duplicate sources")
    return result


def _involution(rows: tuple[tuple[str, str], ...]) -> bool:
    mapping = _maps(rows)
    return set(mapping) == set(mapping.values()) and all(
        mapping[mapping[source]] == source for source in mapping
    )


def _source_fixture() -> tuple[w135.AdapterFixture, of.OperationFold, of.OperationHistory]:
    fixture = w135.build_work132_fixture()
    fold = fixture.certificate.fold
    if len(fold.histories) != 1:
        raise AssertionError("the frozen Work-132 tree fixture changed arity")
    return fixture, fold, fold.histories[0]


def _decision_by_coordinate(base: of.OperationFold) -> dict[str, of.MergeDecision]:
    result: dict[str, of.MergeDecision] = {}
    for name, left, right in PAIR_SPECS:
        expected = {left, right}
        matches = tuple(
            decision for decision in base.merge_decisions
            if {member.local_id for member in decision.proposed_members} == expected
        )
        if len(matches) != 1:
            raise AssertionError(f"missing frozen Work-132 merge decision for {name}")
        result[name] = matches[0]
    return result


def _class_members(
    history: of.OperationHistory, merged_coordinates: frozenset[str],
) -> tuple[tuple[str, tuple[of.OccurrenceRef, ...]], ...]:
    pair_by_left = {
        left: (name, right) for name, left, right in PAIR_SPECS
        if name in merged_coordinates
    }
    skipped_right = {
        right for name, _left, right in PAIR_SPECS if name in merged_coordinates
    }
    result: list[tuple[str, tuple[of.OccurrenceRef, ...]]] = []
    for occurrence in history.occurrences:
        local = occurrence.ref.local_id
        if local in skipped_right:
            continue
        if local in pair_by_left:
            name, right = pair_by_left[local]
            result.append((
                f"context/{name}",
                (occurrence.ref, of.OccurrenceRef(history.identifier, right)),
            ))
        else:
            result.append((f"context/{local}", (occurrence.ref,)))
    return tuple(result)


def _build_context_fold(
    base: of.OperationFold, merged_coordinates: frozenset[str], identifier: str,
) -> of.OperationFold:
    decisions = _decision_by_coordinate(base)
    selected = tuple(
        decisions[name] for name, _left, _right in PAIR_SPECS
        if name in merged_coordinates
    )
    return of.build_operation_fold(
        identifier, base.schema_version, CONTEXT_PRESENTATION, base.histories,
        base.stored_key_spec, base.candidate_key_spec,
        base.stored_assignments, base.candidate_assignments, selected,
        _class_members(base.histories[0], merged_coordinates),
        base.quotient.merge_policy_id,
    )


def _source_projection_checked(
    fold: of.OperationFold, history: of.OperationHistory,
) -> bool:
    source_occurrences = tuple(row.ref for row in history.occurrences)
    source_incidences = tuple(row.ref for row in history.incidences)
    lifted = tuple(member for row in fold.incidences for member in row.source_members)
    image_sources = tuple(source for source, _target in fold.quotient.incidence_images)
    return (
        of.operation_fold_valid(fold)
        and fold.histories == (history,)
        and fold.unfold.occurrence_refs == source_occurrences
        and fold.unfold.incidence_refs == source_incidences
        and len(lifted) == len(source_incidences)
        and set(lifted) == set(source_incidences)
        and len(image_sources) == len(source_incidences)
        and set(image_sources) == set(source_incidences)
        and all(row.source_members for row in fold.incidences)
    )


def _focused_refs(history: of.OperationHistory) -> tuple[of.OccurrenceRef, of.OccurrenceRef]:
    return (
        of.OccurrenceRef(history.identifier, "add-left"),
        of.OccurrenceRef(history.identifier, "add-right"),
    )


def _endpoint(
    identifier: str, disposition: str,
    focused_partition: tuple[tuple[of.OccurrenceRef, ...], ...],
    fold: of.OperationFold, history: of.OperationHistory,
    display_template: of.DisplaySnapshot,
) -> ContextEndpoint:
    if len(display_template.records) != 1:
        raise AssertionError("the frozen Work-132 display changed cardinality")
    template_record = display_template.records[0]
    display_record = of._seal(of.DisplayRecord(
        template_record.encoding,
        tuple(class_id for ref, class_id in fold.quotient.occurrence_classes
              if ref.history_id == history.identifier),
        (history.identifier,), history.normalized_encodings, "",
    ))
    source_display = of.make_display_snapshot(
        fold, display_template.policy, of.Completeness.EXHAUSTIVE,
        (display_record,),
    )
    return of._seal(ContextEndpoint(
        identifier, disposition, focused_partition, fold, source_display,
        len(history.occurrences), len(history.incidences), len(fold.classes),
        len(fold.incidences),
        _source_projection_checked(fold, history)
        and len(history.incidences) == len(fold.incidences) == 13
        and all(len(row.source_members) == 1 for row in fold.incidences),
        # The policy is source-lifted-only and this record names the frozen tree.
        "",
    ))


def _contextual_history(
    separate: ContextEndpoint, merged: ContextEndpoint,
    history: of.OperationHistory,
) -> ContextualP2History:
    p2 = occ.occurrence_fold_complex(2)
    one_cell = p2.cells[1][0]
    boundary = {target.state: coefficient for target, coefficient in occ.cell_boundary(one_cell)}
    execute = of._seal(ContextFace(
        ContextFaceKind.EXECUTE, 0, merged.identifier, merged.digest,
        (0, 0), boundary[(0, 0)], "",
    ))
    skip = of._seal(ContextFace(
        ContextFaceKind.SKIP, 0, separate.identifier, separate.digest,
        (0, 1), boundary[(0, 1)], "",
    ))
    transposition = (1, 0)
    s2_checked = all(
        (lambda image: image[0] == cell and image[1] == 1)(
            occ.relabel_cell(cell, transposition)
        )
        for degree_cells in p2.cells for cell in degree_cells
    )
    outcomes = occ.quotient_outcome_table((0, 1), ((0, 1),))
    return of._seal(ContextualP2History(
        "work138/work132-add-context/history", ("coordinate", "log(x)+y"),
        _focused_refs(history), (0, 1), (0, 1), p2.digest, one_cell.digest,
        (execute, skip),
        ((merged.identifier, execute.coefficient),
         (separate.identifier, skip.coefficient)),
        len({row.state for row in outcomes}), bool(s2_checked), "",
    ))


def _swap_local(local_id: str) -> str:
    return _maps(OCCURRENCE_SWAP)[local_id]


def _swap_interface(port_id: str) -> str:
    return _maps(INTERFACE_SWAP)[port_id]


def _swap_incidence(local_id: str) -> str:
    return _maps(INCIDENCE_SWAP)[local_id]


def _swap_internal_port(owner_id: str, port_id: str) -> str:
    if owner_id == "mul-root":
        return _maps(MULTIPLICATION_PORT_SWAP)[port_id]
    return port_id


def _mapped_port_ref(ref: of.PortRef) -> of.PortRef:
    if ref.is_interface:
        return of.PortRef(
            ref.history_id, "interface", _swap_interface(ref.port_id), True,
        )
    return of.PortRef(
        ref.history_id, _swap_local(ref.owner_id),
        _swap_internal_port(ref.owner_id, ref.port_id), False,
    )


def _source_context_preserved(history: of.OperationHistory) -> bool:
    occurrence_lookup = {row.ref.local_id: row for row in history.occurrences}
    interface_lookup = {row.local_id: row for row in history.interface}
    incidence_lookup = {row.ref.local_id: row for row in history.incidences}
    occurrences_ok = True
    for source in history.occurrences:
        target = occurrence_lookup[_swap_local(source.ref.local_id)]
        source_ports = {
            _swap_internal_port(source.ref.local_id, port.local_id): port
            for port in source.ports
        }
        target_ports = {port.local_id: port for port in target.ports}
        occurrences_ok = occurrences_ok and (
            source.operation == target.operation
            and source.operation_role == target.operation_role
            and source.local_state == target.local_state
            and source.guards == target.guards and source.branch == target.branch
            and source.orientation == target.orientation and source.ranks == target.ranks
            and set(source_ports) == set(target_ports)
            and all(
                source_ports[port_id].polarity == target_ports[port_id].polarity
                and source_ports[port_id].sort == target_ports[port_id].sort
                and source_ports[port_id].role == target_ports[port_id].role
                for port_id in source_ports
            )
        )
    interface_ok = all(
        (lambda target: (
            source.polarity == target.polarity and source.sort == target.sort
            and source.role == target.role
        ))(interface_lookup[_swap_interface(source.local_id)])
        for source in history.interface
    )
    incidences_ok = True
    for source in history.incidences:
        target = incidence_lookup[_swap_incidence(source.ref.local_id)]
        mapped_ends = tuple(of.IncidenceEnd(
            _mapped_port_ref(end.port), end.incidence_role, end.ordinal,
        ) for end in source.ends)
        incidences_ok = incidences_ok and (
            source.kind == target.kind and source.record == target.record
            and mapped_ends == target.ends
        )
    return bool(occurrences_ok and interface_ok and incidences_ok)


def _class_partition(fold: of.OperationFold) -> tuple[tuple[str, ...], ...]:
    return tuple(sorted(
        tuple(sorted(member.local_id for member in row.members))
        for row in fold.classes
    ))


def _mapped_class_partition(fold: of.OperationFold) -> tuple[tuple[str, ...], ...]:
    return tuple(sorted(
        tuple(sorted(_swap_local(member.local_id) for member in row.members))
        for row in fold.classes
    ))


def _mapped_incidence_ref(ref: of.IncidenceRef) -> of.IncidenceRef:
    return of.IncidenceRef(ref.history_id, _swap_incidence(ref.local_id))


def _quotient_context_preserved(fold: of.OperationFold) -> bool:
    if _class_partition(fold) != _mapped_class_partition(fold):
        return False
    class_members = {
        row.identifier: tuple(member.local_id for member in row.members)
        for row in fold.classes
    }
    class_by_members = {
        tuple(sorted(members)): identifier for identifier, members in class_members.items()
    }
    class_map = {
        identifier: class_by_members[tuple(sorted(_swap_local(local) for local in members))]
        for identifier, members in class_members.items()
    }
    incidence_by_sources = {
        tuple(sorted(row.source_members)): row for row in fold.incidences
    }

    def mapped_end(end: of.QuotientEnd) -> of.QuotientEnd:
        if end.owner_kind == "interface":
            history_id, _separator, port_id = end.owner_id.partition("::")
            mapped_port = _swap_interface(port_id)
            return of.QuotientEnd(
                "interface", f"{history_id}::{mapped_port}", mapped_port,
                end.incidence_role, end.ordinal,
            )
        members = class_members[end.owner_id]
        owner_local = members[0]
        mapped_port = _swap_internal_port(owner_local, end.port_id)
        return of.QuotientEnd(
            "class", class_map[end.owner_id], mapped_port,
            end.incidence_role, end.ordinal,
        )

    for source in fold.incidences:
        mapped_sources = tuple(sorted(_mapped_incidence_ref(ref)
                                      for ref in source.source_members))
        target = incidence_by_sources.get(mapped_sources)
        if target is None or not (
            source.kind == target.kind and source.record == target.record
            and tuple(mapped_end(end) for end in source.class_ends) == target.class_ends
        ):
            return False
    return True


def _swap_certificate(
    separate: ContextEndpoint, merged: ContextEndpoint,
    history: of.OperationHistory, p2_history: ContextualP2History,
) -> ContextSwapCertificate:
    focused = set(p2_history.occurrence_axis)
    focused_mapped = {
        of.OccurrenceRef(ref.history_id, _swap_local(ref.local_id)) for ref in focused
    }
    return of._seal(ContextSwapCertificate(
        "work138/work132-left-right-context-swap", OCCURRENCE_SWAP,
        INTERFACE_SWAP, MULTIPLICATION_PORT_SWAP, INCIDENCE_SWAP,
        _involution(OCCURRENCE_SWAP) and _involution(INTERFACE_SWAP)
        and _involution(MULTIPLICATION_PORT_SWAP) and _involution(INCIDENCE_SWAP),
        _source_context_preserved(history),
        _quotient_context_preserved(separate.fold),
        _quotient_context_preserved(merged.fold),
        focused_mapped == focused and p2_history.s2_action_checked,
        "",
    ))


def _colored_candidate(
    base: of.OperationFold, history: of.OperationHistory,
) -> ColoredProductCandidate:
    states = []
    all_valid = True
    for mask in range(16):
        merged = frozenset(
            name for index, (name, _left, _right) in enumerate(PAIR_SPECS)
            if mask & (1 << index)
        )
        fold = _build_context_fold(
            base, merged, f"work138/work132-colored-state/{mask:02x}",
        )
        valid = of.operation_fold_valid(fold) and _source_projection_checked(fold, history)
        all_valid = all_valid and valid
        states.append(of._seal(ColoredCandidateState(
            mask, tuple(name for name, _left, _right in PAIR_SPECS if name in merged),
            _class_partition(fold), fold.digest, len(fold.classes),
            len(fold.incidences), bool(valid), "",
        )))
    profile = tuple(
        (name, (left, right)) for name, left, right in PAIR_SPECS
    ) + (("mul-root", ("mul-root",)),)
    return of._seal(ColoredProductCandidate(
        "work138/work132-four-colored-pairs", profile, (2, 2, 2, 2, 1),
        tuple(states), bool(all_valid),
        len({row.class_partition for row in states}) == 16,
        "conditional-(P2)^4", False, False,
        (
            "the four pairs have four different normalized semantic coordinates",
            "no sixteen-state operation-cell registry is imported from Work 135",
            "no pairwise-square or four-axis interchange theorem is claimed",
            "no colored partition--forest theorem is imported",
        ), "",
    ))


def _endpoint_valid(
    endpoint: object, history: of.OperationHistory, disposition: str,
    expected_classes: int,
) -> bool:
    return _fails_closed(lambda: (
        of._seal_valid(endpoint, ContextEndpoint)
        and endpoint.disposition == disposition
        and of.operation_fold_valid(endpoint.fold)
        and of.display_snapshot_valid(endpoint.source_display, endpoint.fold)
        and endpoint.source_display.completeness is of.Completeness.EXHAUSTIVE
        and len(endpoint.source_display.records) == 1
        and endpoint.source_display.records[0].source_lift_ids == (history.identifier,)
        and endpoint.source_occurrence_count == len(history.occurrences) == 9
        and endpoint.source_incidence_count == len(history.incidences) == 13
        and endpoint.quotient_class_count == len(endpoint.fold.classes) == expected_classes
        and endpoint.quotient_incidence_count == len(endpoint.fold.incidences) == 13
        and type(endpoint.source_lift_checked) is bool and endpoint.source_lift_checked
        and _source_projection_checked(endpoint.fold, history)
    ))


def _history_valid(
    row: object, separate: ContextEndpoint, merged: ContextEndpoint,
) -> bool:
    return _fails_closed(lambda: (
        of._seal_valid(row, ContextualP2History)
        and row.normalized_coordinate == ("coordinate", "log(x)+y")
        and row.source_state == (0, 1) and row.proposal == (0, 1)
        and len(set(row.occurrence_axis)) == 2
        and len(row.faces) == 2
        and all(of._seal_valid(face, ContextFace) for face in row.faces)
        and row.faces[0].kind is ContextFaceKind.EXECUTE
        and row.faces[0].target_endpoint_digest == merged.digest
        and row.faces[0].target_state == (0, 0) and row.faces[0].coefficient == 1
        and row.faces[1].kind is ContextFaceKind.SKIP
        and row.faces[1].target_endpoint_digest == separate.digest
        and row.faces[1].target_state == (0, 1) and row.faces[1].coefficient == -1
        and row.boundary
            == ((merged.identifier, 1), (separate.identifier, -1))
        and row.boolean_outcome_count == 2
        and type(row.s2_action_checked) is bool and row.s2_action_checked
    ))


@lru_cache(maxsize=1)
def _assemble() -> Work132OccurrenceContextReport:
    fixture, base, source_history = _source_fixture()
    separate_fold = _build_context_fold(
        base, frozenset(), "work138/work132-add-context/separate",
    )
    merged_fold = _build_context_fold(
        base, frozenset(("add",)), "work138/work132-add-context/merged",
    )
    left, right = _focused_refs(source_history)
    separate = _endpoint(
        "endpoint/work132-add-separate", "separate", ((left,), (right,)),
        separate_fold, source_history, fixture.certificate.display,
    )
    merged = _endpoint(
        "endpoint/work132-add-merged", "add-only-merged", ((left, right),),
        merged_fold, source_history, fixture.certificate.display,
    )
    history = _contextual_history(separate, merged, source_history)
    swap = _swap_certificate(separate, merged, source_history, history)
    colored = _colored_candidate(base, source_history)
    return of._seal(Work132OccurrenceContextReport(
        WORK132_CONTEXT_IDENTIFIER, fixture.digest, source_history.digest, base.digest,
        separate, merged, history, swap, colored, 1, 0,
        (
            "the contextual add pair is only a bounded P2 adapter",
            "the four typed pairs are not one P4 semantic-coordinate family",
            "the sixteen statewise colored quotients do not supply interchange cells",
            "the explicit-copy DAG remains a different typed carrier",
            "no partition--forest torsion is transferred to Work 132",
        ), "",
    ))


def build_work132_occurrence_context_report() -> Work132OccurrenceContextReport:
    result = _assemble()
    if not verify_work132_occurrence_context_report(result):
        raise AssertionError("invalid Work-132 occurrence-context report")
    return result


def verify_work132_occurrence_context_report(report: object) -> bool:
    def check() -> bool:
        if not (
            of._seal_valid(report, Work132OccurrenceContextReport)
            and report.identifier == WORK132_CONTEXT_IDENTIFIER
            and report == _assemble()
            and report.positive_contextual_p2_adapters == 1
            and report.positive_contextual_p4_adapters == 0
            and type(report.retained_nonclaims) is tuple
            and len(report.retained_nonclaims) == 5
        ):
            return False
        _fixture, base, history = _source_fixture()
        if not (
            report.source_history_digest == history.digest
            and report.source_fold_digest == base.digest
            and _endpoint_valid(report.separate_endpoint, history, "separate", 9)
            and _endpoint_valid(report.merged_endpoint, history, "add-only-merged", 8)
            and _history_valid(
                report.history, report.separate_endpoint, report.merged_endpoint,
            )
            and of._seal_valid(report.swap, ContextSwapCertificate)
            and report.swap.involution_checked and report.swap.source_context_preserved
            and report.swap.separate_endpoint_preserved
            and report.swap.merged_endpoint_preserved
            and report.swap.p2_history_preserved
            and of._seal_valid(report.colored_candidate, ColoredProductCandidate)
            and report.colored_candidate.multiplicity_profile == (2, 2, 2, 2, 1)
            and len(report.colored_candidate.states) == 16
            and all(of._seal_valid(row, ColoredCandidateState)
                    and row.source_projection_checked
                    for row in report.colored_candidate.states)
            and report.colored_candidate.all_sixteen_statewise_quotients_valid
            and report.colored_candidate.distinct_statewise_partitions_checked
            and not report.colored_candidate.p4_same_coordinate_obligation_passes
            and not report.colored_candidate.interchange_theorem_claimed
            and bool(report.colored_candidate.missing_obligations)
        ):
            return False
        return True
    return _fails_closed(check)


def self_check() -> bool:
    return verify_work132_occurrence_context_report(
        build_work132_occurrence_context_report(),
    )


if __name__ == "__main__":
    built = build_work132_occurrence_context_report()
    print("work132-context", built.digest)
    print("endpoints", built.separate_endpoint.quotient_class_count,
          built.merged_endpoint.quotient_class_count)
    print("boundary", built.history.boundary)
    print("colored-states", len(built.colored_candidate.states))
