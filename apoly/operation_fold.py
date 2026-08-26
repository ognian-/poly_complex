"""Generic witnessed operation-fold substrate.

This module deliberately contains no ETP, EML, polynomial, carrier, or Work2
ontology.  It records typed open operation histories, their occurrence-rich
coproduct, an explicit occurrence quotient, source-derived quotient incidence,
versioned display snapshots, and independently scoped exactness claims.

The central discipline is that a candidate key proposes a merge, a stored key
guards the declared local structure, and a merge decision supplies the actual
authority.  Neither equal syntax, equal endpoints, nor equal denotation merges
anything by itself.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
import hashlib
import json
from typing import Callable, Iterable


__all__ = [
    "PortPolarity", "KeyRole", "AdmissionMode", "Completeness", "Verdict",
    "Tag", "OccurrenceRef", "IncidenceRef", "PortDecl", "PortRef",
    "IncidenceEnd", "NormalizedEncoding", "Occurrence", "Incidence",
    "OperationHistory", "OccurrenceUnfold", "KeySpec", "KeyAssignment",
    "MergeDecision", "ClassPort", "FoldClass", "PortImage", "QuotientEnd",
    "FoldIncidence", "QuotientMap", "OperationFold", "Fingerprint",
    "DisplayPolicy", "DisplayRecord", "DisplaySnapshot", "ExactnessClaim",
    "ExactnessVector", "EvidenceRef", "FoldCertificate", "make_history",
    "build_unfold", "make_key_assignments", "build_operation_fold",
    "make_fingerprint", "make_display_snapshot", "history_valid",
    "unfold_valid", "operation_fold_valid", "display_snapshot_valid",
    "exactness_vector_valid", "fold_certificate_valid",
]


class PortPolarity(str, Enum):
    INPUT = "input"
    OUTPUT = "output"
    BOUNDARY = "boundary"
    ATTACHING = "attaching"


class KeyRole(str, Enum):
    STORED = "stored"
    CANDIDATE = "candidate"


class AdmissionMode(str, Enum):
    ALL_TYPED = "all-typed"
    SOURCE_LIFTED_ONLY = "source-lifted-only"
    PAIRWISE_WITNESSED = "pairwise-witnessed"
    JOINTLY_WITNESSED = "jointly-witnessed"


class Completeness(str, Enum):
    EXHAUSTIVE = "exhaustive"
    SYMBOLICALLY_COMPLETE = "symbolically-complete"
    SAMPLED = "sampled"
    INCOMPLETE = "incomplete"


class Verdict(str, Enum):
    CERTIFIED_TRUE = "certified-true"
    CERTIFIED_FALSE = "certified-false"
    FROZEN_TRUE = "frozen-true"
    NOT_CLAIMED = "not-claimed"
    NOT_APPLICABLE = "not-applicable"


def _canonical_value_valid(value: object) -> bool:
    if value is None or type(value) in (bool, int, str) or isinstance(value, Tag):
        return True
    return type(value) is tuple and all(_canonical_value_valid(item) for item in value)


def _typed(value: object) -> object:
    if value is None:
        return ["none"]
    if type(value) is bool:
        return ["bool", value]
    if type(value) is int:
        return ["int", str(value)]
    if type(value) is str:
        return ["str", value]
    if isinstance(value, Enum):
        return [
            "enum", f"{type(value).__module__}.{type(value).__qualname__}",
            _typed(value.value),
        ]
    if is_dataclass(value):
        return [
            "dataclass", f"{type(value).__module__}.{type(value).__qualname__}",
            [[field.name, _typed(getattr(value, field.name))] for field in fields(value)],
        ]
    if type(value) in (tuple, list):
        return [type(value).__name__, [_typed(item) for item in value]]
    raise TypeError(f"unsupported canonical operation-fold value: {type(value)!r}")


def _canonical_json(value: object) -> str:
    return json.dumps(_typed(value), sort_keys=True, separators=(",", ":"))


def _sha256(value: object) -> str:
    return hashlib.sha256(_canonical_json(value).encode("utf-8")).hexdigest()


def _is_sha256(value: object) -> bool:
    return (
        type(value) is str and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


def _seal(value: object) -> object:
    provisional = replace(value, digest="")
    return replace(provisional, digest=_sha256(provisional))


def _seal_valid(value: object, expected: type) -> bool:
    return (
        type(value) is expected and _is_sha256(value.digest)
        and value.digest == _sha256(replace(value, digest=""))
    )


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
class Tag:
    namespace: str
    name: str
    version: int

    def valid(self) -> bool:
        return (
            _nonempty(self.namespace) and _nonempty(self.name)
            and type(self.version) is int and self.version >= 1
        )


@dataclass(frozen=True, slots=True, order=True)
class OccurrenceRef:
    history_id: str
    local_id: str

    def valid(self) -> bool:
        return _nonempty(self.history_id) and _nonempty(self.local_id)


@dataclass(frozen=True, slots=True, order=True)
class IncidenceRef:
    history_id: str
    local_id: str

    def valid(self) -> bool:
        return _nonempty(self.history_id) and _nonempty(self.local_id)


@dataclass(frozen=True, slots=True, order=True)
class PortDecl:
    local_id: str
    polarity: PortPolarity
    sort: Tag
    role: Tag
    ordinal: int

    def valid(self) -> bool:
        return (
            _nonempty(self.local_id) and type(self.polarity) is PortPolarity
            and type(self.sort) is Tag and self.sort.valid()
            and type(self.role) is Tag and self.role.valid()
            and type(self.ordinal) is int and self.ordinal >= 0
        )


@dataclass(frozen=True, slots=True, order=True)
class PortRef:
    history_id: str
    owner_id: str
    port_id: str
    is_interface: bool

    def valid(self) -> bool:
        return (
            _nonempty(self.history_id) and _nonempty(self.owner_id)
            and _nonempty(self.port_id) and type(self.is_interface) is bool
        )


@dataclass(frozen=True, slots=True, order=True)
class IncidenceEnd:
    port: PortRef
    incidence_role: Tag
    ordinal: int

    def valid(self) -> bool:
        return (
            type(self.port) is PortRef and self.port.valid()
            and type(self.incidence_role) is Tag and self.incidence_role.valid()
            and type(self.ordinal) is int and self.ordinal >= 0
        )


@dataclass(frozen=True, slots=True)
class NormalizedEncoding:
    normalizer_id: Tag
    payload: object

    def valid(self) -> bool:
        return (
            type(self.normalizer_id) is Tag and self.normalizer_id.valid()
            and _canonical_value_valid(self.payload)
        )


@dataclass(frozen=True, slots=True)
class Occurrence:
    ref: OccurrenceRef
    operation: Tag
    operation_role: Tag
    ports: tuple[PortDecl, ...]
    local_state: object
    guards: tuple[object, ...]
    branch: object
    orientation: Tag | None
    ranks: tuple[object, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class Incidence:
    ref: IncidenceRef
    kind: Tag
    ends: tuple[IncidenceEnd, ...]
    record: object
    digest: str


@dataclass(frozen=True, slots=True)
class OperationHistory:
    identifier: str
    carrier_kind: Tag
    presentation: Tag
    adapter_id: Tag
    interface: tuple[PortDecl, ...]
    occurrences: tuple[Occurrence, ...]
    incidences: tuple[Incidence, ...]
    normalized_encodings: tuple[NormalizedEncoding, ...]
    evidence_refs: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class OccurrenceUnfold:
    history_ids: tuple[str, ...]
    history_digests: tuple[str, ...]
    occurrence_refs: tuple[OccurrenceRef, ...]
    incidence_refs: tuple[IncidenceRef, ...]
    identity_fingerprint: str
    normalized_support_fingerprint: str
    normalized_multiset_fingerprint: str
    digest: str


@dataclass(frozen=True, slots=True)
class KeySpec:
    identifier: Tag
    role: KeyRole
    adapter_id: Tag
    normalizer_id: Tag
    preserved_facets: tuple[Tag, ...]
    configuration: object
    digest: str


@dataclass(frozen=True, slots=True)
class KeyAssignment:
    occurrence: OccurrenceRef
    key_spec_id: Tag
    value: object
    digest: str


@dataclass(frozen=True, slots=True)
class MergeDecision:
    identifier: str
    proposed_members: tuple[OccurrenceRef, ...]
    candidate_key_id: Tag
    accepted: bool
    newly_combinable_patches: tuple[str, ...]
    witness_ids: tuple[str, ...]
    witness_history_ids: tuple[str, ...]
    checked_pairwise_only: bool
    rejection_code: Tag | None
    digest: str


@dataclass(frozen=True, slots=True, order=True)
class ClassPort:
    local_id: str
    polarity: PortPolarity
    sort: Tag
    role: Tag
    ordinal: int


@dataclass(frozen=True, slots=True)
class FoldClass:
    identifier: str
    members: tuple[OccurrenceRef, ...]
    class_ports: tuple[ClassPort, ...]
    stored_key_value: object
    candidate_key_value: object
    source_history_ids: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True, order=True)
class PortImage:
    occurrence: OccurrenceRef
    source_port_id: str
    class_id: str
    class_port_id: str


@dataclass(frozen=True, slots=True, order=True)
class QuotientEnd:
    owner_kind: str
    owner_id: str
    port_id: str
    incidence_role: Tag
    ordinal: int


@dataclass(frozen=True, slots=True)
class FoldIncidence:
    identifier: str
    kind: Tag
    class_ends: tuple[QuotientEnd, ...]
    record: object
    source_members: tuple[IncidenceRef, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class QuotientMap:
    unfold_digest: str
    occurrence_classes: tuple[tuple[OccurrenceRef, str], ...]
    port_images: tuple[PortImage, ...]
    incidence_images: tuple[tuple[IncidenceRef, str], ...]
    stored_key_spec_id: Tag
    candidate_key_spec_id: Tag
    merge_policy_id: Tag
    digest: str


@dataclass(frozen=True, slots=True)
class OperationFold:
    identifier: str
    schema_version: Tag
    presentation: Tag
    histories: tuple[OperationHistory, ...]
    unfold: OccurrenceUnfold
    stored_key_spec: KeySpec
    candidate_key_spec: KeySpec
    stored_assignments: tuple[KeyAssignment, ...]
    candidate_assignments: tuple[KeyAssignment, ...]
    merge_decisions: tuple[MergeDecision, ...]
    classes: tuple[FoldClass, ...]
    incidences: tuple[FoldIncidence, ...]
    quotient: QuotientMap
    digest: str


@dataclass(frozen=True, slots=True)
class Fingerprint:
    kind: Tag
    schema_id: Tag
    normalizer_id: Tag | None
    policy_id: Tag | None
    item_count: int
    completeness: Completeness
    sha256: str
    digest: str


@dataclass(frozen=True, slots=True)
class DisplayPolicy:
    identifier: Tag
    carrier_kind: Tag
    adapter_id: Tag
    enumerator_id: Tag
    normalizer_id: Tag
    admission: AdmissionMode
    patch_scope: tuple[Tag, ...]
    maximum_arity: int | None
    multiplicity_sensitive: bool
    configuration: object
    digest: str


@dataclass(frozen=True, slots=True)
class DisplayRecord:
    encoding: object
    class_trace: object
    source_lift_ids: tuple[str, ...]
    semantic_encodings: tuple[NormalizedEncoding, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class DisplaySnapshot:
    fold_digest: str
    policy: DisplayPolicy
    completeness: Completeness
    records: tuple[DisplayRecord, ...]
    support_fingerprint: Fingerprint
    multiset_fingerprint: Fingerprint
    digest: str


@dataclass(frozen=True, slots=True)
class ExactnessClaim:
    axis: Tag
    verdict: Verdict
    scope: object
    display_policy_id: Tag | None
    normalizer_id: Tag | None
    evidence_ids: tuple[str, ...]
    missing_obligations: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class ExactnessVector:
    claims: tuple[ExactnessClaim, ...]
    certified_implication_ids: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class EvidenceRef:
    identifier: str
    disposition: Tag
    scope: Tag
    source_refs: tuple[str, ...]
    statement: str
    input_fingerprints: tuple[Fingerprint, ...]
    output_fingerprints: tuple[Fingerprint, ...]
    verifier_id: Tag
    verifier_source_sha256: str
    missing_obligations: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class FoldCertificate:
    identifier: str
    fold: OperationFold
    display: DisplaySnapshot
    exactness: ExactnessVector
    evidence: tuple[EvidenceRef, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _occurrence_valid(row: object, history_id: str) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(row, Occurrence)
        and row.ref.history_id == history_id and row.ref.valid()
        and type(row.operation) is Tag and row.operation.valid()
        and type(row.operation_role) is Tag and row.operation_role.valid()
        and type(row.ports) is tuple and len({port.local_id for port in row.ports}) == len(row.ports)
        and all(type(port) is PortDecl and port.valid() for port in row.ports)
        and len({(port.polarity, port.ordinal) for port in row.ports}) == len(row.ports)
        and _canonical_value_valid(row.local_state)
        and type(row.guards) is tuple and all(_canonical_value_valid(value) for value in row.guards)
        and _canonical_value_valid(row.branch)
        and (row.orientation is None or (type(row.orientation) is Tag and row.orientation.valid()))
        and type(row.ranks) is tuple and all(_canonical_value_valid(value) for value in row.ranks)
    ))


def _incidence_valid(row: object, history: OperationHistory) -> bool:
    def check() -> bool:
        if not (
            _seal_valid(row, Incidence) and row.ref.history_id == history.identifier
            and row.ref.valid() and type(row.kind) is Tag and row.kind.valid()
            and type(row.ends) is tuple and len(row.ends) >= 1
            and all(type(end) is IncidenceEnd and end.valid() for end in row.ends)
            and len({end.ordinal for end in row.ends}) == len(row.ends)
            and _canonical_value_valid(row.record)
        ):
            return False
        occurrences = {item.ref.local_id: item for item in history.occurrences}
        interface = {port.local_id: port for port in history.interface}
        for end in row.ends:
            ref = end.port
            if ref.history_id != history.identifier:
                return False
            if ref.is_interface:
                if ref.owner_id != "interface" or ref.port_id not in interface:
                    return False
            else:
                if ref.owner_id not in occurrences:
                    return False
                if ref.port_id not in {port.local_id for port in occurrences[ref.owner_id].ports}:
                    return False
        return True
    return _fails_closed(check)


def history_valid(history: object) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(history, OperationHistory)
        and _nonempty(history.identifier)
        and type(history.carrier_kind) is Tag and history.carrier_kind.valid()
        and type(history.presentation) is Tag and history.presentation.valid()
        and type(history.adapter_id) is Tag and history.adapter_id.valid()
        and type(history.interface) is tuple
        and len({port.local_id for port in history.interface}) == len(history.interface)
        and all(type(port) is PortDecl and port.valid() for port in history.interface)
        and type(history.occurrences) is tuple and bool(history.occurrences)
        and len({row.ref for row in history.occurrences}) == len(history.occurrences)
        and all(_occurrence_valid(row, history.identifier) for row in history.occurrences)
        and type(history.incidences) is tuple
        and len({row.ref for row in history.incidences}) == len(history.incidences)
        and all(_incidence_valid(row, history) for row in history.incidences)
        and type(history.normalized_encodings) is tuple and bool(history.normalized_encodings)
        and all(type(row) is NormalizedEncoding and row.valid() for row in history.normalized_encodings)
        and len({row.normalizer_id for row in history.normalized_encodings})
            == len(history.normalized_encodings)
        and type(history.evidence_refs) is tuple
        and all(_nonempty(value) for value in history.evidence_refs)
    ))


def make_history(
    identifier: str, carrier_kind: Tag, presentation: Tag, adapter_id: Tag,
    interface: Iterable[PortDecl], occurrences: Iterable[Occurrence],
    incidences: Iterable[Incidence], normalized_encodings: Iterable[NormalizedEncoding],
    evidence_refs: Iterable[str],
) -> OperationHistory:
    result = _seal(OperationHistory(
        identifier, carrier_kind, presentation, adapter_id, tuple(interface),
        tuple(occurrences), tuple(incidences), tuple(normalized_encodings),
        tuple(evidence_refs), "",
    ))
    if not history_valid(result):
        raise ValueError("invalid typed operation history")
    return result


def _normal_payloads(histories: tuple[OperationHistory, ...]) -> tuple[str, ...]:
    return tuple(
        _canonical_json(encoding.payload)
        for history in histories for encoding in history.normalized_encodings[:1]
    )


def build_unfold(histories: Iterable[OperationHistory]) -> OccurrenceUnfold:
    rows = tuple(histories)
    if not rows or not all(history_valid(row) for row in rows):
        raise ValueError("an unfold needs valid source histories")
    if len({row.identifier for row in rows}) != len(rows):
        raise ValueError("source histories must have distinct identities")
    occurrences = tuple(row.ref for history in rows for row in history.occurrences)
    incidences = tuple(row.ref for history in rows for row in history.incidences)
    payloads = _normal_payloads(rows)
    support = tuple(sorted(set(payloads)))
    multiset = tuple(sorted(Counter(payloads).items()))
    result = _seal(OccurrenceUnfold(
        tuple(row.identifier for row in rows), tuple(row.digest for row in rows),
        occurrences, incidences,
        _sha256(("operation-fold/unfold-identity/v1", occurrences, incidences)),
        _sha256(("operation-fold/history-support/v1", support)),
        _sha256(("operation-fold/history-multiset/v1", multiset)), "",
    ))
    if not unfold_valid(result, rows):
        raise AssertionError("invalid occurrence unfold")
    return result


def unfold_valid(unfold: object, histories: tuple[OperationHistory, ...]) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(unfold, OccurrenceUnfold)
        and type(histories) is tuple and bool(histories)
        and all(history_valid(row) for row in histories)
        and _unfold_compare(unfold, histories)
    ))


def _unfold_compare(unfold: object, histories: tuple[OperationHistory, ...]) -> bool:
    if type(unfold) is not OccurrenceUnfold or not _seal_valid(unfold, OccurrenceUnfold):
        return False
    payloads = _normal_payloads(histories)
    expected_occ = tuple(row.ref for history in histories for row in history.occurrences)
    expected_inc = tuple(row.ref for history in histories for row in history.incidences)
    return (
        unfold.history_ids == tuple(row.identifier for row in histories)
        and unfold.history_digests == tuple(row.digest for row in histories)
        and unfold.occurrence_refs == expected_occ
        and unfold.incidence_refs == expected_inc
        and len(set(expected_occ)) == len(expected_occ)
        and len(set(expected_inc)) == len(expected_inc)
        and unfold.identity_fingerprint
            == _sha256(("operation-fold/unfold-identity/v1", expected_occ, expected_inc))
        and unfold.normalized_support_fingerprint
            == _sha256(("operation-fold/history-support/v1", tuple(sorted(set(payloads)))))
        and unfold.normalized_multiset_fingerprint
            == _sha256(("operation-fold/history-multiset/v1",
                        tuple(sorted(Counter(payloads).items()))))
    )


def _key_spec_valid(row: object, role: KeyRole) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(row, KeySpec) and row.role is role
        and type(row.identifier) is Tag and row.identifier.valid()
        and type(row.adapter_id) is Tag and row.adapter_id.valid()
        and type(row.normalizer_id) is Tag and row.normalizer_id.valid()
        and type(row.preserved_facets) is tuple and bool(row.preserved_facets)
        and all(type(tag) is Tag and tag.valid() for tag in row.preserved_facets)
        and _canonical_value_valid(row.configuration)
    ))


def make_key_assignments(
    histories: tuple[OperationHistory, ...], spec: KeySpec,
    values: Iterable[tuple[OccurrenceRef, object]],
) -> tuple[KeyAssignment, ...]:
    known = {row.ref for history in histories for row in history.occurrences}
    rows = tuple(_seal(KeyAssignment(ref, spec.identifier, value, ""))
                 for ref, value in values)
    if (
        not _key_spec_valid(spec, spec.role) or len(rows) != len(known)
        or {row.occurrence for row in rows} != known
        or any(not _canonical_value_valid(row.value) for row in rows)
        or any(not _seal_valid(row, KeyAssignment) for row in rows)
    ):
        raise ValueError("key assignments must cover the unfold exactly")
    return rows


def _lookup_occurrences(histories: tuple[OperationHistory, ...]) -> dict[OccurrenceRef, Occurrence]:
    return {row.ref: row for history in histories for row in history.occurrences}


def _class_ports(occurrence: Occurrence) -> tuple[ClassPort, ...]:
    return tuple(ClassPort(
        port.local_id, port.polarity, port.sort, port.role, port.ordinal,
    ) for port in occurrence.ports)


def _quotient_projection(
    histories: tuple[OperationHistory, ...], classes: tuple[FoldClass, ...],
) -> tuple[
    tuple[PortImage, ...], tuple[FoldIncidence, ...],
    tuple[tuple[IncidenceRef, str], ...],
]:
    occurrence_to_class = {
        member: row.identifier for row in classes for member in row.members
    }
    lookup = _lookup_occurrences(histories)
    port_images = tuple(sorted(
        PortImage(ref, port.local_id, occurrence_to_class[ref], port.local_id)
        for ref, occurrence in lookup.items() for port in occurrence.ports
    ))
    groups: dict[str, tuple[Tag, tuple[QuotientEnd, ...], object, list[IncidenceRef]]] = {}
    for history in histories:
        for incidence in history.incidences:
            ends: list[QuotientEnd] = []
            for end in incidence.ends:
                source = end.port
                if source.is_interface:
                    owner_kind = "interface"
                    owner_id = f"{source.history_id}::{source.port_id}"
                else:
                    owner_kind = "class"
                    owner_id = occurrence_to_class[OccurrenceRef(
                        source.history_id, source.owner_id,
                    )]
                ends.append(QuotientEnd(
                    owner_kind, owner_id, source.port_id,
                    end.incidence_role, end.ordinal,
                ))
            key_payload = (incidence.kind, tuple(ends), incidence.record)
            key = _canonical_json(key_payload)
            if key not in groups:
                groups[key] = (incidence.kind, tuple(ends), incidence.record, [])
            groups[key][3].append(incidence.ref)
    folded: list[FoldIncidence] = []
    images: list[tuple[IncidenceRef, str]] = []
    for index, key in enumerate(sorted(groups)):
        kind, ends, record, members = groups[key]
        identifier = f"qinc/{index:04d}"
        row = _seal(FoldIncidence(
            identifier, kind, ends, record, tuple(sorted(members)), "",
        ))
        folded.append(row)
        images.extend((member, identifier) for member in sorted(members))
    return port_images, tuple(folded), tuple(sorted(images))


def _decision_valid(row: object, candidate_spec: KeySpec) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(row, MergeDecision) and _nonempty(row.identifier)
        and type(row.proposed_members) is tuple and len(row.proposed_members) >= 2
        and len(set(row.proposed_members)) == len(row.proposed_members)
        and all(type(ref) is OccurrenceRef and ref.valid() for ref in row.proposed_members)
        and row.candidate_key_id == candidate_spec.identifier
        and type(row.accepted) is bool
        and type(row.newly_combinable_patches) is tuple
        and all(_nonempty(value) for value in row.newly_combinable_patches)
        and type(row.witness_ids) is tuple and all(_nonempty(value) for value in row.witness_ids)
        and type(row.witness_history_ids) is tuple
        and all(_nonempty(value) for value in row.witness_history_ids)
        and type(row.checked_pairwise_only) is bool
        and (row.rejection_code is None
             or (type(row.rejection_code) is Tag and row.rejection_code.valid()))
        and ((row.accepted and row.rejection_code is None and bool(row.witness_ids))
             or (not row.accepted and row.rejection_code is not None))
    ))


def build_operation_fold(
    identifier: str, schema_version: Tag, presentation: Tag,
    histories: tuple[OperationHistory, ...], stored_key_spec: KeySpec,
    candidate_key_spec: KeySpec,
    stored_assignments: tuple[KeyAssignment, ...],
    candidate_assignments: tuple[KeyAssignment, ...],
    merge_decisions: tuple[MergeDecision, ...],
    class_members: tuple[tuple[str, tuple[OccurrenceRef, ...]], ...],
    merge_policy_id: Tag,
) -> OperationFold:
    unfold = build_unfold(histories)
    if not (_key_spec_valid(stored_key_spec, KeyRole.STORED)
            and _key_spec_valid(candidate_key_spec, KeyRole.CANDIDATE)):
        raise ValueError("invalid stored or candidate key specification")
    known = set(unfold.occurrence_refs)
    stored = {row.occurrence: row.value for row in stored_assignments}
    candidate = {row.occurrence: row.value for row in candidate_assignments}
    if set(stored) != known or set(candidate) != known:
        raise ValueError("key assignments do not cover the unfold")
    lookup = _lookup_occurrences(histories)
    classes: list[FoldClass] = []
    for class_id, members in class_members:
        if not _nonempty(class_id) or not members:
            raise ValueError("fold classes are nonempty and named")
        first = members[0]
        if any(stored[member] != stored[first] for member in members):
            raise ValueError("a fold class violates its stored key")
        if any(candidate[member] != candidate[first] for member in members):
            raise ValueError("an accepted class leaves its candidate bucket")
        ports = _class_ports(lookup[first])
        if any(_class_ports(lookup[member]) != ports for member in members):
            raise ValueError("a fold class changes its ordered typed ports")
        classes.append(_seal(FoldClass(
            class_id, members, ports, stored[first], candidate[first],
            tuple(sorted({member.history_id for member in members})), "",
        )))
    classes_tuple = tuple(classes)
    partition = tuple(member for row in classes_tuple for member in row.members)
    if set(partition) != known or len(partition) != len(known):
        raise ValueError("fold classes must partition the unfold exactly")
    accepted = {frozenset(row.proposed_members) for row in merge_decisions if row.accepted}
    required = {frozenset(row.members) for row in classes_tuple if len(row.members) > 1}
    if accepted != required or not all(_decision_valid(row, candidate_key_spec)
                                       for row in merge_decisions):
        raise ValueError("every nontrivial class needs one exact admitted decision")
    port_images, incidences, incidence_images = _quotient_projection(histories, classes_tuple)
    occurrence_classes = tuple(sorted(
        (member, row.identifier) for row in classes_tuple for member in row.members
    ))
    quotient = _seal(QuotientMap(
        unfold.digest, occurrence_classes, port_images, incidence_images,
        stored_key_spec.identifier, candidate_key_spec.identifier,
        merge_policy_id, "",
    ))
    result = _seal(OperationFold(
        identifier, schema_version, presentation, histories, unfold,
        stored_key_spec, candidate_key_spec, stored_assignments,
        candidate_assignments, merge_decisions, classes_tuple, incidences,
        quotient, "",
    ))
    if not operation_fold_valid(result):
        raise AssertionError("constructed operation fold did not validate")
    return result


def operation_fold_valid(fold: object) -> bool:
    def check() -> bool:
        if not (
            _seal_valid(fold, OperationFold) and _nonempty(fold.identifier)
            and type(fold.schema_version) is Tag and fold.schema_version.valid()
            and type(fold.presentation) is Tag and fold.presentation.valid()
            and type(fold.histories) is tuple and bool(fold.histories)
            and all(history_valid(row) for row in fold.histories)
            and unfold_valid(fold.unfold, fold.histories)
            and _key_spec_valid(fold.stored_key_spec, KeyRole.STORED)
            and _key_spec_valid(fold.candidate_key_spec, KeyRole.CANDIDATE)
            and type(fold.merge_decisions) is tuple
            and all(_decision_valid(row, fold.candidate_key_spec)
                    for row in fold.merge_decisions)
            and type(fold.classes) is tuple and bool(fold.classes)
            and all(_seal_valid(row, FoldClass) for row in fold.classes)
            and type(fold.quotient) is QuotientMap
            and _seal_valid(fold.quotient, QuotientMap)
        ):
            return False
        known = set(fold.unfold.occurrence_refs)
        stored_rows = fold.stored_assignments
        candidate_rows = fold.candidate_assignments
        if not (
            all(_seal_valid(row, KeyAssignment) for row in (*stored_rows, *candidate_rows))
            and all(_canonical_value_valid(row.value)
                    for row in (*stored_rows, *candidate_rows))
            and {row.occurrence for row in stored_rows} == known
            and {row.occurrence for row in candidate_rows} == known
            and len(stored_rows) == len(known) and len(candidate_rows) == len(known)
            and all(row.key_spec_id == fold.stored_key_spec.identifier for row in stored_rows)
            and all(row.key_spec_id == fold.candidate_key_spec.identifier for row in candidate_rows)
        ):
            return False
        stored = {row.occurrence: row.value for row in stored_rows}
        candidate = {row.occurrence: row.value for row in candidate_rows}
        lookup = _lookup_occurrences(fold.histories)
        members = tuple(member for row in fold.classes for member in row.members)
        if set(members) != known or len(members) != len(known):
            return False
        if len({row.identifier for row in fold.classes}) != len(fold.classes):
            return False
        for row in fold.classes:
            first = row.members[0]
            if not (
                _nonempty(row.identifier) and bool(row.members)
                and row.stored_key_value == stored[first]
                and row.candidate_key_value == candidate[first]
                and all(stored[member] == stored[first] for member in row.members)
                and all(candidate[member] == candidate[first] for member in row.members)
                and all(_class_ports(lookup[member]) == row.class_ports
                        for member in row.members)
                and row.source_history_ids
                    == tuple(sorted({member.history_id for member in row.members}))
            ):
                return False
        accepted = {frozenset(row.proposed_members) for row in fold.merge_decisions
                    if row.accepted}
        required = {frozenset(row.members) for row in fold.classes if len(row.members) > 1}
        history_ids = {row.identifier for row in fold.histories}
        if (
            accepted != required
            or len({row.identifier for row in fold.merge_decisions})
                != len(fold.merge_decisions)
            or sum(row.accepted for row in fold.merge_decisions) != len(required)
            or any(not set(row.proposed_members).issubset(known)
                   or not set(row.witness_history_ids).issubset(history_ids)
                   or (row.accepted and not {
                       member.history_id for member in row.proposed_members
                   }.issubset(set(row.witness_history_ids)))
                   for row in fold.merge_decisions)
        ):
            return False
        expected_ports, expected_incidences, expected_images = _quotient_projection(
            fold.histories, fold.classes,
        )
        expected_occurrence_classes = tuple(sorted(
            (member, row.identifier) for row in fold.classes for member in row.members
        ))
        quotient = fold.quotient
        return (
            all(_seal_valid(row, FoldIncidence) for row in fold.incidences)
            and fold.incidences == expected_incidences
            and quotient.unfold_digest == fold.unfold.digest
            and quotient.occurrence_classes == expected_occurrence_classes
            and quotient.port_images == expected_ports
            and quotient.incidence_images == expected_images
            and quotient.stored_key_spec_id == fold.stored_key_spec.identifier
            and quotient.candidate_key_spec_id == fold.candidate_key_spec.identifier
            and type(quotient.merge_policy_id) is Tag and quotient.merge_policy_id.valid()
            and {class_id for _member, class_id in quotient.occurrence_classes}
                == {row.identifier for row in fold.classes}
            and {source for source, _target in quotient.incidence_images}
                == set(fold.unfold.incidence_refs)
            and len(quotient.incidence_images) == len(fold.unfold.incidence_refs)
        )
    return _fails_closed(check)


def make_fingerprint(
    kind: Tag, schema_id: Tag, normalizer_id: Tag | None,
    policy_id: Tag | None, items: tuple[object, ...], completeness: Completeness,
) -> Fingerprint:
    if not all(_canonical_value_valid(item) for item in items):
        raise TypeError("fingerprint items must be canonical exact values")
    result = _seal(Fingerprint(
        kind, schema_id, normalizer_id, policy_id, len(items), completeness,
        _sha256(("operation-fold/fingerprint-domain/v1", kind, schema_id,
                 normalizer_id, policy_id, items)), "",
    ))
    if not _fingerprint_valid(result):
        raise AssertionError("invalid fingerprint")
    return result


def _fingerprint_valid(row: object) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(row, Fingerprint)
        and type(row.kind) is Tag and row.kind.valid()
        and type(row.schema_id) is Tag and row.schema_id.valid()
        and (row.normalizer_id is None
             or (type(row.normalizer_id) is Tag and row.normalizer_id.valid()))
        and (row.policy_id is None
             or (type(row.policy_id) is Tag and row.policy_id.valid()))
        and type(row.item_count) is int and row.item_count >= 0
        and type(row.completeness) is Completeness and _is_sha256(row.sha256)
    ))


def _display_policy_valid(row: object) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(row, DisplayPolicy)
        and all(type(tag) is Tag and tag.valid() for tag in (
            row.identifier, row.carrier_kind, row.adapter_id,
            row.enumerator_id, row.normalizer_id,
        ))
        and type(row.admission) is AdmissionMode
        and type(row.patch_scope) is tuple
        and all(type(tag) is Tag and tag.valid() for tag in row.patch_scope)
        and (row.maximum_arity is None
             or (type(row.maximum_arity) is int and row.maximum_arity >= 1))
        and type(row.multiplicity_sensitive) is bool
        and _canonical_value_valid(row.configuration)
    ))


def make_display_snapshot(
    fold: OperationFold, policy: DisplayPolicy, completeness: Completeness,
    records: Iterable[DisplayRecord],
) -> DisplaySnapshot:
    rows = tuple(records)
    if not operation_fold_valid(fold) or not _display_policy_valid(policy):
        raise ValueError("display snapshots require a valid fold and policy")
    if not all(_display_record_valid(row, policy) for row in rows):
        raise ValueError("invalid display record")
    encodings = tuple(_canonical_json(row.encoding) for row in rows)
    support_items = tuple(sorted(set(encodings)))
    multiset_items = tuple(sorted(Counter(encodings).items()))
    schema = Tag("operation-fold", "display-fingerprint", 1)
    support = make_fingerprint(
        Tag("operation-fold", "display-support", 1), schema,
        policy.normalizer_id, policy.identifier, support_items, completeness,
    )
    multiset = make_fingerprint(
        Tag("operation-fold", "display-multiset", 1), schema,
        policy.normalizer_id, policy.identifier, multiset_items, completeness,
    )
    result = _seal(DisplaySnapshot(
        fold.digest, policy, completeness, rows, support, multiset, "",
    ))
    if not display_snapshot_valid(result, fold):
        raise AssertionError("invalid display snapshot")
    return result


def display_snapshot_valid(snapshot: object, fold: OperationFold) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(snapshot, DisplaySnapshot)
        and operation_fold_valid(fold) and snapshot.fold_digest == fold.digest
        and _display_policy_valid(snapshot.policy)
        and type(snapshot.completeness) is Completeness
        and _display_compare(snapshot, fold)
    ))


def _display_record_valid(row: object, policy: DisplayPolicy) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(row, DisplayRecord)
        and _canonical_value_valid(row.encoding)
        and _canonical_value_valid(row.class_trace)
        and type(row.source_lift_ids) is tuple
        and all(_nonempty(value) for value in row.source_lift_ids)
        and (policy.admission is not AdmissionMode.SOURCE_LIFTED_ONLY
             or bool(row.source_lift_ids))
        and type(row.semantic_encodings) is tuple
        and all(type(value) is NormalizedEncoding and value.valid()
                for value in row.semantic_encodings)
    ))


def _display_compare(snapshot: object, fold: OperationFold) -> bool:
    if type(snapshot) is not DisplaySnapshot or not _seal_valid(snapshot, DisplaySnapshot):
        return False
    if snapshot.fold_digest != fold.digest or not _display_policy_valid(snapshot.policy):
        return False
    rows = snapshot.records
    if not all(_display_record_valid(row, snapshot.policy) for row in rows):
        return False
    encodings = tuple(_canonical_json(row.encoding) for row in rows)
    support_items = tuple(sorted(set(encodings)))
    multiset_items = tuple(sorted(Counter(encodings).items()))
    schema = Tag("operation-fold", "display-fingerprint", 1)
    expected_support = make_fingerprint(
        Tag("operation-fold", "display-support", 1), schema,
        snapshot.policy.normalizer_id, snapshot.policy.identifier,
        support_items, snapshot.completeness,
    )
    expected_multiset = make_fingerprint(
        Tag("operation-fold", "display-multiset", 1), schema,
        snapshot.policy.normalizer_id, snapshot.policy.identifier,
        multiset_items, snapshot.completeness,
    )
    return snapshot.support_fingerprint == expected_support and snapshot.multiset_fingerprint == expected_multiset


def exactness_vector_valid(vector: object) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(vector, ExactnessVector)
        and type(vector.claims) is tuple and bool(vector.claims)
        and len({row.axis for row in vector.claims}) == len(vector.claims)
        and all(
            _seal_valid(row, ExactnessClaim)
            and type(row.axis) is Tag and row.axis.valid()
            and type(row.verdict) is Verdict and _canonical_value_valid(row.scope)
            and (row.display_policy_id is None
                 or (type(row.display_policy_id) is Tag and row.display_policy_id.valid()))
            and (row.normalizer_id is None
                 or (type(row.normalizer_id) is Tag and row.normalizer_id.valid()))
            and type(row.evidence_ids) is tuple
            and all(_nonempty(value) for value in row.evidence_ids)
            and type(row.missing_obligations) is tuple
            and all(_nonempty(value) for value in row.missing_obligations)
            and (row.verdict in (Verdict.NOT_CLAIMED, Verdict.NOT_APPLICABLE)
                 or bool(row.evidence_ids))
            for row in vector.claims
        )
        and type(vector.certified_implication_ids) is tuple
        and all(_nonempty(value) for value in vector.certified_implication_ids)
    ))


def _evidence_valid(row: object) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(row, EvidenceRef) and _nonempty(row.identifier)
        and type(row.disposition) is Tag and row.disposition.valid()
        and type(row.scope) is Tag and row.scope.valid()
        and type(row.source_refs) is tuple and bool(row.source_refs)
        and all(_nonempty(value) for value in row.source_refs)
        and _nonempty(row.statement)
        and type(row.input_fingerprints) is tuple
        and type(row.output_fingerprints) is tuple
        and all(_fingerprint_valid(value)
                for value in (*row.input_fingerprints, *row.output_fingerprints))
        and type(row.verifier_id) is Tag and row.verifier_id.valid()
        and _is_sha256(row.verifier_source_sha256)
        and type(row.missing_obligations) is tuple
        and all(_nonempty(value) for value in row.missing_obligations)
    ))


def fold_certificate_valid(certificate: object) -> bool:
    return _fails_closed(lambda: (
        _seal_valid(certificate, FoldCertificate)
        and _nonempty(certificate.identifier)
        and operation_fold_valid(certificate.fold)
        and display_snapshot_valid(certificate.display, certificate.fold)
        and exactness_vector_valid(certificate.exactness)
        and type(certificate.evidence) is tuple and bool(certificate.evidence)
        and all(_evidence_valid(row) for row in certificate.evidence)
        and type(certificate.retained_nonclaims) is tuple
        and all(_nonempty(value) for value in certificate.retained_nonclaims)
    ))
