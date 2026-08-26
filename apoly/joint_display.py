"""Patch lifts and witness-labelled lineage nerves for operation folds.

The Work-135 quotient records where occurrences and incidences were folded.
This module records the complementary local-to-global evidence: a quotient
patch, its literal occurrence/incidence lifts into one source history, the
restriction maps between such patches, and the semi-simplicial shadow formed
by jointly occurring quotient classes.

It intentionally says "registry" and "semi-simplicial lineage nerve", not
"sheaf".  No site, gluing axiom, or unique-gluing theorem is assumed.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, replace
from itertools import combinations
from typing import Callable, Iterable

from . import operation_fold as of


__all__ = [
    "PatchSlot", "PatchSeam", "PatchBoundaryPort", "PatchRecord", "OccurrenceLift",
    "IncidenceLift", "PatchLift", "PatchRestriction", "PatchLiftRegistry",
    "LineageSimplex", "LineageFace", "LineageShadow", "LineageNerve",
    "make_patch_record", "make_patch_lift", "make_patch_registry",
    "patch_record_valid", "patch_lift_valid", "patch_registry_valid",
    "build_lineage_nerve", "lineage_nerve_valid", "lineage_shadow",
]


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
    ):
        return False


def _nonempty(value: object) -> bool:
    return type(value) is str and bool(value)


@dataclass(frozen=True, slots=True, order=True)
class PatchSlot:
    position: int
    class_id: str


@dataclass(frozen=True, slots=True, order=True)
class PatchSeam:
    position: int
    source_slot: int
    source_port_id: str
    target_slot: int
    target_port_id: str
    quotient_incidence_id: str


@dataclass(frozen=True, slots=True, order=True)
class PatchBoundaryPort:
    slot_position: int
    port_id: str
    polarity: of.PortPolarity
    sort: of.Tag
    role: of.Tag
    ordinal: int


@dataclass(frozen=True, slots=True)
class PatchRecord:
    identifier: str
    fold_digest: str
    patch_kind: of.Tag
    slots: tuple[PatchSlot, ...]
    seams: tuple[PatchSeam, ...]
    open_boundary: tuple[PatchBoundaryPort, ...]
    normalized_encoding: object
    digest: str


@dataclass(frozen=True, slots=True, order=True)
class OccurrenceLift:
    slot_position: int
    occurrence: of.OccurrenceRef


@dataclass(frozen=True, slots=True, order=True)
class IncidenceLift:
    seam_position: int
    incidence: of.IncidenceRef


@dataclass(frozen=True, slots=True)
class PatchLift:
    identifier: str
    patch_id: str
    source_history_id: str
    occurrence_lifts: tuple[OccurrenceLift, ...]
    incidence_lifts: tuple[IncidenceLift, ...]
    witness_arity: int
    normalized_encoding: object
    digest: str


@dataclass(frozen=True, slots=True)
class PatchRestriction:
    identifier: str
    parent_patch_id: str
    child_patch_id: str
    retained_parent_slots: tuple[int, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class PatchLiftRegistry:
    identifier: str
    fold_digest: str
    enumerator_id: of.Tag
    normalizer_id: of.Tag
    completeness: of.Completeness
    patches: tuple[PatchRecord, ...]
    lifts: tuple[PatchLift, ...]
    restrictions: tuple[PatchRestriction, ...]
    patch_support_fingerprint: str
    lifted_support_fingerprint: str
    lift_multiset_fingerprint: str
    restriction_closed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class LineageSimplex:
    identifier: str
    dimension: int
    patch_id: str
    patch_lift_id: str
    source_history_id: str
    ordered_classes: tuple[str, ...]
    occurrence_lifts: tuple[of.OccurrenceRef, ...]
    incidence_lifts: tuple[of.IncidenceRef, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class LineageFace:
    identifier: str
    parent_simplex_id: str
    omitted_index: int
    restriction_id: str
    face_simplex_id: str
    digest: str


@dataclass(frozen=True, slots=True)
class LineageShadow:
    arity: int
    class_support: tuple[tuple[str, ...], ...]
    multiplicities: tuple[tuple[tuple[str, ...], int], ...]
    support_fingerprint: str
    multiset_fingerprint: str
    digest: str


@dataclass(frozen=True, slots=True)
class LineageNerve:
    identifier: str
    fold_digest: str
    registry_digest: str
    maximum_arity: int
    completeness: of.Completeness
    simplices: tuple[LineageSimplex, ...]
    faces: tuple[LineageFace, ...]
    f_vector: tuple[int, ...]
    support_f_vector: tuple[int, ...]
    semi_simplicial_identities: bool
    degeneracy_operators_admitted: bool
    digest: str


def _class_end_ids(incidence: of.FoldIncidence) -> tuple[str, ...]:
    return tuple(end.owner_id for end in incidence.class_ends
                 if end.owner_kind == "class")


def _expected_open_boundary(
    patch: PatchRecord, fold: of.OperationFold,
) -> tuple[PatchBoundaryPort, ...]:
    class_map = {row.identifier: row for row in fold.classes}
    occupied = {
        (seam.source_slot, seam.source_port_id) for seam in patch.seams
    } | {
        (seam.target_slot, seam.target_port_id) for seam in patch.seams
    }
    return tuple(sorted(
        PatchBoundaryPort(
            slot.position, port.local_id, port.polarity, port.sort,
            port.role, port.ordinal,
        )
        for slot in patch.slots
        for port in class_map[slot.class_id].class_ports
        if (slot.position, port.local_id) not in occupied
    ))


def patch_record_valid(patch: object, fold: of.OperationFold) -> bool:
    def check() -> bool:
        if not (
            of._seal_valid(patch, PatchRecord) and of.operation_fold_valid(fold)
            and _nonempty(patch.identifier) and patch.fold_digest == fold.digest
            and type(patch.patch_kind) is of.Tag and patch.patch_kind.valid()
            and type(patch.slots) is tuple and bool(patch.slots)
            and tuple(row.position for row in patch.slots)
                == tuple(range(len(patch.slots)))
            and all(type(row) is PatchSlot and _nonempty(row.class_id)
                    for row in patch.slots)
            and all(row.class_id in {item.identifier for item in fold.classes}
                    for row in patch.slots)
            and type(patch.seams) is tuple
            and tuple(row.position for row in patch.seams)
                == tuple(range(len(patch.seams)))
            and all(type(row) is PatchSeam for row in patch.seams)
            and type(patch.open_boundary) is tuple
            and all(type(row) is PatchBoundaryPort for row in patch.open_boundary)
            and of._canonical_value_valid(patch.normalized_encoding)
        ):
            return False
        incidences = {row.identifier: row for row in fold.incidences}
        for seam in patch.seams:
            if not (
                type(seam.source_slot) is int and type(seam.target_slot) is int
                and 0 <= seam.source_slot < len(patch.slots)
                and 0 <= seam.target_slot < len(patch.slots)
                and seam.source_slot != seam.target_slot
                and _nonempty(seam.source_port_id)
                and _nonempty(seam.target_port_id)
                and seam.quotient_incidence_id in incidences
            ):
                return False
            source = patch.slots[seam.source_slot].class_id
            target = patch.slots[seam.target_slot].class_id
            class_ends = tuple(
                (end.owner_id, end.port_id)
                for end in incidences[seam.quotient_incidence_id].class_ends
                if end.owner_kind == "class"
            )
            # This first production patch language is explicitly binary and
            # ordered.  Containment would silently accept a reversed seam or
            # a projection of a higher-arity incidence.
            if class_ends != (
                (source, seam.source_port_id),
                (target, seam.target_port_id),
            ):
                return False
        return patch.open_boundary == _expected_open_boundary(patch, fold)
    return _fails_closed(check)


def make_patch_record(
    identifier: str, fold: of.OperationFold, patch_kind: of.Tag,
    class_ids: Iterable[str],
    seams: Iterable[tuple[int, str, int, str, str]],
    normalized_encoding: object,
) -> PatchRecord:
    slots = tuple(PatchSlot(index, class_id)
                  for index, class_id in enumerate(class_ids))
    seam_rows = tuple(PatchSeam(
        index, source, source_port, target, target_port, incidence,
    ) for index, (source, source_port, target, target_port, incidence)
        in enumerate(seams))
    provisional = PatchRecord(
        identifier, fold.digest, patch_kind, slots, seam_rows, (),
        normalized_encoding, "",
    )
    provisional = replace(
        provisional, open_boundary=_expected_open_boundary(provisional, fold),
    )
    result = of._seal(provisional)
    if not patch_record_valid(result, fold):
        raise ValueError("invalid typed quotient patch")
    return result


def _fold_maps(fold: of.OperationFold) -> tuple[dict[of.OccurrenceRef, str],
                                                dict[of.IncidenceRef, str]]:
    return dict(fold.quotient.occurrence_classes), dict(fold.quotient.incidence_images)


def _expected_lift_encoding(
    patch: PatchRecord, source_history_id: str,
    occurrence_refs: tuple[of.OccurrenceRef, ...],
    incidence_refs: tuple[of.IncidenceRef, ...],
) -> object:
    return (
        "joint-display/source-patch-lift/v1", patch.identifier,
        source_history_id,
        tuple((row.history_id, row.local_id) for row in occurrence_refs),
        tuple((row.history_id, row.local_id) for row in incidence_refs),
    )


def patch_lift_valid(
    lift: object, patch: PatchRecord, fold: of.OperationFold,
) -> bool:
    def check() -> bool:
        if not (
            of._seal_valid(lift, PatchLift) and patch_record_valid(patch, fold)
            and _nonempty(lift.identifier) and lift.patch_id == patch.identifier
            and _nonempty(lift.source_history_id)
            and lift.source_history_id in {row.identifier for row in fold.histories}
            and type(lift.occurrence_lifts) is tuple
            and tuple(row.slot_position for row in lift.occurrence_lifts)
                == tuple(range(len(patch.slots)))
            and all(type(row) is OccurrenceLift for row in lift.occurrence_lifts)
            and type(lift.incidence_lifts) is tuple
            and tuple(row.seam_position for row in lift.incidence_lifts)
                == tuple(range(len(patch.seams)))
            and all(type(row) is IncidenceLift for row in lift.incidence_lifts)
            and type(lift.witness_arity) is int
            and lift.witness_arity == len(patch.slots)
            and of._canonical_value_valid(lift.normalized_encoding)
        ):
            return False
        occurrence_map, incidence_map = _fold_maps(fold)
        occurrence_refs = tuple(row.occurrence for row in lift.occurrence_lifts)
        incidence_refs = tuple(row.incidence for row in lift.incidence_lifts)
        if (
            len(set(occurrence_refs)) != len(occurrence_refs)
            or len(set(incidence_refs)) != len(incidence_refs)
            or any(ref.history_id != lift.source_history_id for ref in occurrence_refs)
            or any(ref.history_id != lift.source_history_id for ref in incidence_refs)
            or any(ref not in occurrence_map for ref in occurrence_refs)
            or any(ref not in incidence_map for ref in incidence_refs)
            or lift.normalized_encoding != _expected_lift_encoding(
                patch, lift.source_history_id, occurrence_refs, incidence_refs,
            )
        ):
            return False
        if any(
            occurrence_map[row.occurrence] != patch.slots[row.slot_position].class_id
            for row in lift.occurrence_lifts
        ):
            return False
        if any(
            incidence_map[row.incidence]
                != patch.seams[row.seam_position].quotient_incidence_id
            for row in lift.incidence_lifts
        ):
            return False
        history = next(row for row in fold.histories
                       if row.identifier == lift.source_history_id)
        source_incidences = {row.ref: row for row in history.incidences}
        slot_occurrences = {
            row.slot_position: row.occurrence for row in lift.occurrence_lifts
        }
        for row in lift.incidence_lifts:
            seam = patch.seams[row.seam_position]
            incidence = source_incidences.get(row.incidence)
            if incidence is None:
                return False
            source_ends = tuple(
                (of.OccurrenceRef(end.port.history_id, end.port.owner_id),
                 end.port.port_id, end.incidence_role, end.ordinal)
                for end in incidence.ends if not end.port.is_interface
            )
            quotient_incidence = next(
                item for item in fold.incidences
                if item.identifier == seam.quotient_incidence_id
            )
            quotient_ends = tuple(
                (end.port_id, end.incidence_role, end.ordinal)
                for end in quotient_incidence.class_ends
                if end.owner_kind == "class"
            )
            if source_ends != (
                (slot_occurrences[seam.source_slot], seam.source_port_id,
                 quotient_ends[0][1], quotient_ends[0][2]),
                (slot_occurrences[seam.target_slot], seam.target_port_id,
                 quotient_ends[1][1], quotient_ends[1][2]),
            ):
                return False
        selected = set(occurrence_refs)
        induced_internal = {
            incidence.ref for incidence in history.incidences
            if not any(end.port.is_interface for end in incidence.ends)
            and {
                of.OccurrenceRef(end.port.history_id, end.port.owner_id)
                for end in incidence.ends
            }.issubset(selected)
        }
        if set(incidence_refs) != induced_internal:
            return False
        return True
    return _fails_closed(check)


def make_patch_lift(
    identifier: str, patch: PatchRecord, fold: of.OperationFold,
    source_history_id: str, occurrence_refs: Iterable[of.OccurrenceRef],
    incidence_refs: Iterable[of.IncidenceRef],
) -> PatchLift:
    occurrence_rows = tuple(occurrence_refs)
    incidence_rows = tuple(incidence_refs)
    occurrence_lifts = tuple(OccurrenceLift(index, ref)
                             for index, ref in enumerate(occurrence_rows))
    incidence_lifts = tuple(IncidenceLift(index, ref)
                            for index, ref in enumerate(incidence_rows))
    result = of._seal(PatchLift(
        identifier, patch.identifier, source_history_id, occurrence_lifts,
        incidence_lifts, len(patch.slots),
        _expected_lift_encoding(
            patch, source_history_id, occurrence_rows, incidence_rows,
        ), "",
    ))
    if not patch_lift_valid(result, patch, fold):
        raise ValueError("invalid source patch lift")
    return result


def _restriction_valid(
    row: object, patch_map: dict[str, PatchRecord],
) -> bool:
    if not (
        of._seal_valid(row, PatchRestriction) and _nonempty(row.identifier)
        and row.parent_patch_id in patch_map and row.child_patch_id in patch_map
        and row.parent_patch_id != row.child_patch_id
        and type(row.retained_parent_slots) is tuple
        and bool(row.retained_parent_slots)
        and tuple(sorted(set(row.retained_parent_slots))) == row.retained_parent_slots
    ):
        return False
    parent = patch_map[row.parent_patch_id]
    child = patch_map[row.child_patch_id]
    if any(index < 0 or index >= len(parent.slots)
           for index in row.retained_parent_slots):
        return False
    if tuple(parent.slots[index].class_id for index in row.retained_parent_slots) != tuple(
        slot.class_id for slot in child.slots
    ):
        return False
    old_to_new = {
        old: new for new, old in enumerate(row.retained_parent_slots)
    }
    expected_seams = tuple(PatchSeam(
        position, old_to_new[seam.source_slot], seam.source_port_id,
        old_to_new[seam.target_slot], seam.target_port_id,
        seam.quotient_incidence_id,
    ) for position, seam in enumerate(
        seam for seam in parent.seams
        if seam.source_slot in old_to_new and seam.target_slot in old_to_new
    ))
    return child.seams == expected_seams


def _expected_restriction_keys(
    patches: tuple[PatchRecord, ...],
) -> set[tuple[str, str, tuple[int, ...]]]:
    expected: set[tuple[str, str, tuple[int, ...]]] = set()
    for parent in patches:
        if len(parent.slots) == 1:
            continue
        for omitted in range(len(parent.slots)):
            retained = tuple(index for index in range(len(parent.slots))
                             if index != omitted)
            candidates = []
            for child in patches:
                provisional = of._seal(PatchRestriction(
                    "expected-restriction", parent.identifier,
                    child.identifier, retained, "",
                ))
                if _restriction_valid(
                    provisional, {parent.identifier: parent,
                                  child.identifier: child},
                ):
                    candidates.append(child.identifier)
            if len(candidates) != 1:
                raise ValueError(
                    "each nonempty codimension-one patch face must occur once"
                )
            expected.add((parent.identifier, candidates[0], retained))
    return expected


def _restriction_lifts(
    restriction: PatchRestriction, patch_map: dict[str, PatchRecord],
    lifts_by_patch: dict[str, tuple[PatchLift, ...]],
) -> bool:
    parent = patch_map[restriction.parent_patch_id]
    child = patch_map[restriction.child_patch_id]
    child_lifts = lifts_by_patch.get(child.identifier, ())
    for parent_lift in lifts_by_patch.get(parent.identifier, ()):
        expected_occurrences = tuple(
            parent_lift.occurrence_lifts[index].occurrence
            for index in restriction.retained_parent_slots
        )
        retained = set(restriction.retained_parent_slots)
        old_to_new = {
            old: new for new, old in enumerate(restriction.retained_parent_slots)
        }
        expected_incidence: list[of.IncidenceRef] = []
        for seam_lift in parent_lift.incidence_lifts:
            seam = parent.seams[seam_lift.seam_position]
            if seam.source_slot in retained and seam.target_slot in retained:
                source = old_to_new[seam.source_slot]
                target = old_to_new[seam.target_slot]
                if any(
                    child_seam.source_slot == source
                    and child_seam.target_slot == target
                    for child_seam in child.seams
                ):
                    expected_incidence.append(seam_lift.incidence)
        matches = tuple(
            lift.source_history_id == parent_lift.source_history_id
            and tuple(row.occurrence for row in lift.occurrence_lifts)
                == expected_occurrences
            and tuple(row.incidence for row in lift.incidence_lifts)
                == tuple(expected_incidence)
            for lift in child_lifts
        )
        if sum(matches) != 1:
            return False
    return True


def make_patch_registry(
    identifier: str, fold: of.OperationFold, enumerator_id: of.Tag,
    normalizer_id: of.Tag, completeness: of.Completeness,
    patches: Iterable[PatchRecord], lifts: Iterable[PatchLift],
    restrictions: Iterable[PatchRestriction],
) -> PatchLiftRegistry:
    patch_rows = tuple(patches)
    lift_rows = tuple(lifts)
    restriction_rows = tuple(restrictions)
    patch_encodings = tuple(sorted(of._canonical_json(row.normalized_encoding)
                                   for row in patch_rows))
    lifted = tuple(sorted({
        of._canonical_json(next(
            patch.normalized_encoding for patch in patch_rows
            if patch.identifier == lift.patch_id
        )) for lift in lift_rows
    }))
    patch_map = {row.identifier: row for row in patch_rows}
    lift_multiset = tuple(sorted(Counter(
        of._canonical_json(patch_map[lift.patch_id].normalized_encoding)
        for lift in lift_rows
    ).items()))
    provisional = PatchLiftRegistry(
        identifier, fold.digest, enumerator_id, normalizer_id, completeness,
        patch_rows, lift_rows, restriction_rows,
        of._sha256(("joint-display/patch-support/v1", patch_encodings)),
        of._sha256(("joint-display/lifted-support/v1", lifted)),
        of._sha256(("joint-display/lift-multiset/v1", lift_multiset)),
        True, "",
    )
    result = of._seal(provisional)
    if not patch_registry_valid(result, fold):
        raise ValueError("invalid patch-lift registry")
    return result


def patch_registry_valid(registry: object, fold: of.OperationFold) -> bool:
    def check() -> bool:
        if not (
            of._seal_valid(registry, PatchLiftRegistry)
            and of.operation_fold_valid(fold)
            and _nonempty(registry.identifier) and registry.fold_digest == fold.digest
            and type(registry.enumerator_id) is of.Tag and registry.enumerator_id.valid()
            and type(registry.normalizer_id) is of.Tag and registry.normalizer_id.valid()
            and type(registry.completeness) is of.Completeness
            and type(registry.patches) is tuple and bool(registry.patches)
            and len({row.identifier for row in registry.patches}) == len(registry.patches)
            and len({of._canonical_json(row.normalized_encoding)
                     for row in registry.patches}) == len(registry.patches)
            and all(patch_record_valid(row, fold) for row in registry.patches)
            and type(registry.lifts) is tuple
            and len({row.identifier for row in registry.lifts}) == len(registry.lifts)
            and type(registry.restrictions) is tuple
            and len({row.identifier for row in registry.restrictions})
                == len(registry.restrictions)
            and type(registry.restriction_closed) is bool
            and registry.restriction_closed
        ):
            return False
        patch_map = {row.identifier: row for row in registry.patches}
        if not all(
            row.patch_id in patch_map
            and patch_lift_valid(row, patch_map[row.patch_id], fold)
            for row in registry.lifts
        ):
            return False
        if not all(_restriction_valid(row, patch_map)
                   for row in registry.restrictions):
            return False
        expected_restrictions = _expected_restriction_keys(registry.patches)
        actual_restrictions = {
            (row.parent_patch_id, row.child_patch_id, row.retained_parent_slots)
            for row in registry.restrictions
        }
        if (
            len(actual_restrictions) != len(registry.restrictions)
            or actual_restrictions != expected_restrictions
        ):
            return False
        lift_keys = tuple(
            (row.patch_id, row.source_history_id,
             tuple(item.occurrence for item in row.occurrence_lifts),
             tuple(item.incidence for item in row.incidence_lifts))
            for row in registry.lifts
        )
        if len(set(lift_keys)) != len(lift_keys):
            return False
        lifts_by_patch = {
            patch_id: tuple(row for row in registry.lifts if row.patch_id == patch_id)
            for patch_id in patch_map
        }
        if not all(_restriction_lifts(row, patch_map, lifts_by_patch)
                   for row in registry.restrictions):
            return False
        patch_encodings = tuple(sorted(of._canonical_json(row.normalized_encoding)
                                       for row in registry.patches))
        lifted = tuple(sorted({
            of._canonical_json(patch_map[row.patch_id].normalized_encoding)
            for row in registry.lifts
        }))
        lift_multiset = tuple(sorted(Counter(
            of._canonical_json(patch_map[row.patch_id].normalized_encoding)
            for row in registry.lifts
        ).items()))
        return (
            registry.patch_support_fingerprint
                == of._sha256(("joint-display/patch-support/v1", patch_encodings))
            and registry.lifted_support_fingerprint
                == of._sha256(("joint-display/lifted-support/v1", lifted))
            and registry.lift_multiset_fingerprint
                == of._sha256(("joint-display/lift-multiset/v1", lift_multiset))
        )
    return _fails_closed(check)


def _semi_simplicial_identities(
    simplices: tuple[LineageSimplex, ...], faces: tuple[LineageFace, ...],
) -> bool:
    simplex_map = {row.identifier: row for row in simplices}
    face_map = {(row.parent_simplex_id, row.omitted_index): row.face_simplex_id
                for row in faces}
    for simplex in simplices:
        if simplex.dimension < 2:
            continue
        for left in range(simplex.dimension):
            for right in range(left + 1, simplex.dimension + 1):
                first_right = face_map[(simplex.identifier, right)]
                left_after = face_map[(first_right, left)]
                first_left = face_map[(simplex.identifier, left)]
                right_after = face_map[(first_left, right - 1)]
                if left_after != right_after:
                    return False
                if (
                    simplex_map[left_after].patch_lift_id
                        != simplex_map[right_after].patch_lift_id
                    or simplex_map[left_after].occurrence_lifts
                        != simplex_map[right_after].occurrence_lifts
                    or simplex_map[left_after].incidence_lifts
                        != simplex_map[right_after].incidence_lifts
                ):
                    return False
    return True


def _restricted_lift(
    restriction: PatchRestriction, parent_lift: PatchLift,
    patch_map: dict[str, PatchRecord], lifts: tuple[PatchLift, ...],
) -> PatchLift:
    parent = patch_map[restriction.parent_patch_id]
    child = patch_map[restriction.child_patch_id]
    expected_occurrences = tuple(
        parent_lift.occurrence_lifts[index].occurrence
        for index in restriction.retained_parent_slots
    )
    retained = set(restriction.retained_parent_slots)
    expected_incidence = tuple(
        seam_lift.incidence for seam_lift in parent_lift.incidence_lifts
        if parent.seams[seam_lift.seam_position].source_slot in retained
        and parent.seams[seam_lift.seam_position].target_slot in retained
    )
    matches = tuple(
        lift for lift in lifts
        if lift.patch_id == child.identifier
        and lift.source_history_id == parent_lift.source_history_id
        and tuple(row.occurrence for row in lift.occurrence_lifts)
            == expected_occurrences
        and tuple(row.incidence for row in lift.incidence_lifts)
            == expected_incidence
    )
    if len(matches) != 1:
        raise ValueError("a lifted face must restrict to one literal child lift")
    return matches[0]


def _lineage_components(
    registry: PatchLiftRegistry, maximum_arity: int,
) -> tuple[tuple[LineageSimplex, ...], tuple[LineageFace, ...]]:
    patch_map = {row.identifier: row for row in registry.patches}
    eligible = tuple(row for row in registry.lifts
                     if row.witness_arity <= maximum_arity)
    simplices = tuple(of._seal(LineageSimplex(
        f"simplex/{index:05d}", lift.witness_arity - 1,
        lift.patch_id, lift.identifier, lift.source_history_id,
        tuple(slot.class_id for slot in patch_map[lift.patch_id].slots),
        tuple(row.occurrence for row in lift.occurrence_lifts),
        tuple(row.incidence for row in lift.incidence_lifts), "",
    )) for index, lift in enumerate(eligible))
    simplex_by_lift = {row.patch_lift_id: row for row in simplices}
    restrictions = {
        (row.parent_patch_id, row.retained_parent_slots): row
        for row in registry.restrictions
    }
    lift_map = {row.identifier: row for row in eligible}
    faces: list[LineageFace] = []
    for simplex in simplices:
        if simplex.dimension == 0:
            continue
        parent_lift = lift_map[simplex.patch_lift_id]
        for omitted in range(simplex.dimension + 1):
            retained = tuple(index for index in range(simplex.dimension + 1)
                             if index != omitted)
            restriction = restrictions[(simplex.patch_id, retained)]
            child_lift = _restricted_lift(
                restriction, parent_lift, patch_map, registry.lifts,
            )
            child_simplex = simplex_by_lift[child_lift.identifier]
            faces.append(of._seal(LineageFace(
                f"face/{len(faces):06d}", simplex.identifier, omitted,
                restriction.identifier, child_simplex.identifier, "",
            )))
    return simplices, tuple(faces)


def build_lineage_nerve(
    identifier: str, fold: of.OperationFold, registry: PatchLiftRegistry,
    maximum_arity: int,
) -> LineageNerve:
    if not (
        of.operation_fold_valid(fold)
        and patch_registry_valid(registry, fold)
        and registry.fold_digest == fold.digest
        and type(maximum_arity) is int and maximum_arity >= 1
    ):
        raise ValueError("a lineage nerve needs one valid registry and finite arity")
    simplices, faces = _lineage_components(registry, maximum_arity)
    f_vector = tuple(sum(row.dimension == dimension for row in simplices)
                     for dimension in range(maximum_arity))
    support_f = tuple(len({row.ordered_classes for row in simplices
                           if row.dimension == dimension})
                      for dimension in range(maximum_arity))
    result = of._seal(LineageNerve(
        identifier, fold.digest, registry.digest, maximum_arity,
        registry.completeness, simplices, faces, f_vector, support_f,
        _semi_simplicial_identities(simplices, faces), False, "",
    ))
    if not lineage_nerve_valid(result, fold, registry):
        raise AssertionError("invalid witness-labelled lineage nerve")
    return result


def lineage_nerve_valid(
    nerve: object, fold: of.OperationFold, registry: PatchLiftRegistry,
) -> bool:
    def check() -> bool:
        if not (
            of._seal_valid(nerve, LineageNerve) and of.operation_fold_valid(fold)
            and _nonempty(nerve.identifier) and nerve.fold_digest == fold.digest
            and patch_registry_valid(registry, fold)
            and nerve.registry_digest == registry.digest
            and type(nerve.maximum_arity) is int and nerve.maximum_arity >= 1
            and type(nerve.completeness) is of.Completeness
            and nerve.completeness is registry.completeness
            and type(nerve.simplices) is tuple
            and len({row.identifier for row in nerve.simplices}) == len(nerve.simplices)
            and all(
                of._seal_valid(row, LineageSimplex)
                and row.dimension == len(row.ordered_classes) - 1
                and row.dimension == len(row.occurrence_lifts) - 1
                and _nonempty(row.patch_id) and _nonempty(row.patch_lift_id)
                and 0 <= row.dimension < nerve.maximum_arity
                and type(row.incidence_lifts) is tuple
                and all(ref.history_id == row.source_history_id
                        for ref in row.occurrence_lifts)
                and all(ref.history_id == row.source_history_id
                        for ref in row.incidence_lifts)
                for row in nerve.simplices
            )
            and type(nerve.faces) is tuple
            and len({row.identifier for row in nerve.faces}) == len(nerve.faces)
            and all(of._seal_valid(row, LineageFace) for row in nerve.faces)
            and type(nerve.degeneracy_operators_admitted) is bool
            and nerve.degeneracy_operators_admitted is False
        ):
            return False
        occurrence_map = dict(fold.quotient.occurrence_classes)
        simplex_map = {row.identifier: row for row in nerve.simplices}
        expected_simplices, expected_faces_rows = _lineage_components(
            registry, nerve.maximum_arity,
        )
        if nerve.simplices != expected_simplices or nerve.faces != expected_faces_rows:
            return False
        if any(
            ref not in occurrence_map or occurrence_map[ref] != class_id
            for row in nerve.simplices
            for ref, class_id in zip(row.occurrence_lifts, row.ordered_classes, strict=True)
        ):
            return False
        for face in nerve.faces:
            if face.parent_simplex_id not in simplex_map or face.face_simplex_id not in simplex_map:
                return False
            parent = simplex_map[face.parent_simplex_id]
            child = simplex_map[face.face_simplex_id]
            if not (0 <= face.omitted_index <= parent.dimension):
                return False
            expected_occurrences = tuple(
                ref for index, ref in enumerate(parent.occurrence_lifts)
                if index != face.omitted_index
            )
            if (
                child.source_history_id != parent.source_history_id
                or child.occurrence_lifts != expected_occurrences
                or not _nonempty(face.restriction_id)
            ):
                return False
        expected_faces = sum((row.dimension + 1) for row in nerve.simplices
                             if row.dimension >= 1)
        expected_f = tuple(sum(row.dimension == dimension for row in nerve.simplices)
                           for dimension in range(nerve.maximum_arity))
        expected_support = tuple(len({row.ordered_classes for row in nerve.simplices
                                      if row.dimension == dimension})
                                 for dimension in range(nerve.maximum_arity))
        return (
            len(nerve.faces) == expected_faces
            and nerve.f_vector == expected_f
            and nerve.support_f_vector == expected_support
            and nerve.semi_simplicial_identities
            and _semi_simplicial_identities(nerve.simplices, nerve.faces)
        )
    return _fails_closed(check)


def lineage_shadow(nerve: LineageNerve, arity: int) -> LineageShadow:
    if type(nerve) is not LineageNerve or type(arity) is not int or not 1 <= arity <= nerve.maximum_arity:
        raise ValueError("lineage shadow arity leaves the nerve")
    rows = tuple(row.ordered_classes for row in nerve.simplices
                 if row.dimension == arity - 1)
    support = tuple(sorted(set(rows)))
    multiset = tuple(sorted(Counter(rows).items()))
    return of._seal(LineageShadow(
        arity, support, multiset,
        of._sha256(("lineage-shadow/support/v1", arity, support)),
        of._sha256(("lineage-shadow/multiset/v1", arity, multiset)), "",
    ))
