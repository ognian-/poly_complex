"""Exact Work-122 interaction audit for fully collared all-zero Z22 moves.

The Work-109 verifier admits more proof-relevant occurrences than the fixed
Work-115 hexagon atlas displays.  In particular, overlap cardinality alone
does not manufacture an identity, Peiffer square, or pentagon.  This module
classifies exact coinitial occurrences.  Shared-triangle pairs are decided by
an exhaustive five-vertex search for simple three-step arms between the two
branch targets; proof-relevant arms and their exact target sequences remain
separate.  Bounded counterexamples record each unsafe coarse implication.

The only complete two-dimensional subpresentation retained here is the
existing fixed Work-115 reverse-collared hexagon.  Its 14 objects, 42 directed
arrows, three squares, and six pentagons are replayed exactly.  No finite panel
is promoted to an arbitrary-carrier or occurrence-complete theorem.
"""

from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
from itertools import combinations
import json
from pathlib import Path
from typing import Callable, Sequence

from . import arithmetic_macroball as am
from . import associahedral_gap as ag
from . import collared_zero_pachner as cz
from . import contextual_coherence as cc
from . import registered_reverse_localization as rr
from . import versioned_kernel_classification as vk
from .proof_recognition import MacroballSnapshot


__all__ = [
    "Z22_INTERACTION_ATLAS_IDENTIFIER",
    "WORK121_PHASE2_INTEGRATION_PATH",
    "WORK121_PHASE2_INTEGRATION_SHA256",
    "WORK122_LEAN_SOURCE_PATH",
    "WORK122_LEAN_SOURCE_SHA256",
    "Z22PairClass",
    "Z22FiveCycleMultiplicity",
    "Z22AcceptedOccurrence",
    "Z22RejectedCandidate",
    "Z22OccurrenceEnumeration",
    "Z22FiveCycleArm",
    "Z22FiveCycleSearch",
    "Z22PairCertificate",
    "SameBranchMultiplicityCounterexample",
    "Z22CounterexampleSuite",
    "FixedWork115PentagonWitness",
    "FixedWork115PentagonPanel",
    "FixedWork115AtlasSeam",
    "Work122Z22InteractionReport",
    "enumerate_z22_occurrences",
    "classify_z22_pair",
    "build_z22_counterexample_suite",
    "build_fixed_work115_pentagon_panel",
    "build_fixed_work115_atlas_seam",
    "build_z22_interaction_report",
]


Z22_INTERACTION_ATLAS_IDENTIFIER = (
    "Coh_poly/exact-Z22-interaction-classifier/v1"
)

# Work 122's formal phase augments Work 121's symmetric localization by
# supplied typed face cells.  These live commitments bind that integration;
# they do not turn the finite Python panels into arbitrary-carrier theorems.
WORK121_PHASE2_INTEGRATION_PATH = "apoly/registered_reverse_localization.py"
WORK121_PHASE2_INTEGRATION_SHA256 = (
    "70e0d26f83eb057c73d64c6a373efa6d7857daab479b627143b8fdef508c2483"
)
WORK122_LEAN_SOURCE_PATH = "env-lean/EnvLean/Z22InteractionAtlas.lean"
WORK122_LEAN_SOURCE_SHA256 = (
    "90669e55f1c646bc7367bf5fc66530428964a8318e4d5186b88af3ff4cb79425"
)

FROZEN_SOURCE_PINS = (
    (
        "apoly/arithmetic_macroball.py",
        "cfd4162f8990bf3f8c57e385f073a6e48d2d9c9025e108c4886f95cee938bd12",
    ),
    (
        "apoly/collared_zero_pachner.py",
        "6d974e733d098ec38581544130e269a022e3ba67a2cfc1260ea2eb4350245a50",
    ),
    (
        "apoly/versioned_kernel_classification.py",
        "ba32e484d6ed41d4d7782dbddcdfe07297300440643f25ae5fb5b6c3fed83aae",
    ),
    (
        "apoly/associahedral_gap.py",
        "68e63e98dbacbf6e4f1e77232ddfad95fa366fcd269f9c15b5577a7cd5d33a3b",
    ),
    (
        "apoly/contextual_coherence.py",
        "e573c714f3fdf3ed369eaf9a1a08896a2a13dd8b18e3e7d63722d0a7bc66362b",
    ),
    (
        "env-lean/EnvLean/CollaredZeroPachner.lean",
        "81d5339058e555bd58383b52477abc0c100127d386999a37aa5a546d8256966d",
    ),
    (
        "env-lean/EnvLean/ContextualCoherence.lean",
        "fa222e0bb6b8d7c9c3661e1dab941761b7ec2975288879aa985637a1f725149d",
    ),
    (
        WORK121_PHASE2_INTEGRATION_PATH,
        WORK121_PHASE2_INTEGRATION_SHA256,
    ),
    (
        "env-lean/EnvLean/RegisteredReverseLocalization.lean",
        "14287da7a4f0fb914d12d619bfe16eaa297978b5b3e8c891286b810ca3d48986",
    ),
    (
        WORK122_LEAN_SOURCE_PATH,
        WORK122_LEAN_SOURCE_SHA256,
    ),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _typed(value: object) -> object:
    """Inject Python's exact runtime types into canonical JSON syntax."""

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
            "enum",
            f"{type(value).__module__}.{type(value).__qualname__}",
            _typed(value.value),
        ]
    if is_dataclass(value):
        return [
            "dataclass",
            f"{type(value).__module__}.{type(value).__qualname__}",
            [[field.name, _typed(getattr(value, field.name))]
             for field in fields(value)],
        ]
    if type(value) is tuple:
        return ["tuple", [_typed(item) for item in value]]
    if type(value) is list:
        return ["list", [_typed(item) for item in value]]
    if type(value) in (set, frozenset):
        rows = [_typed(item) for item in value]
        rows.sort(key=lambda row: json.dumps(row, sort_keys=True))
        return [type(value).__name__, rows]
    if type(value) is dict:
        rows = [[_typed(key), _typed(item)] for key, item in value.items()]
        rows.sort(key=lambda row: json.dumps(row[0], sort_keys=True))
        return ["dict", rows]
    raise TypeError(f"unsupported canonical payload type: {type(value)!r}")


def _sha256(payload: object) -> str:
    encoded = json.dumps(
        _typed(payload), sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def _is_sha256(value: object) -> bool:
    return (
        type(value) is str
        and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


def _exact(left: object, right: object) -> bool:
    if type(left) is not type(right):
        return False
    if is_dataclass(left):
        return all(
            _exact(getattr(left, field.name), getattr(right, field.name))
            for field in fields(left)
        )
    if isinstance(left, (tuple, list)):
        return len(left) == len(right) and all(
            _exact(a, b) for a, b in zip(left, right)
        )
    if isinstance(left, dict):
        if len(left) != len(right):
            return False
        unmatched = list(right.items())
        for left_key, left_value in left.items():
            for index, (right_key, right_value) in enumerate(unmatched):
                if _exact(left_key, right_key):
                    if not _exact(left_value, right_value):
                        return False
                    unmatched.pop(index)
                    break
            else:
                return False
        return not unmatched
    return bool(left == right)


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError,
        AssertionError,
        AttributeError,
        IndexError,
        KeyError,
        OSError,
        TypeError,
        ValueError,
    ):
        return False


def _pins_verify() -> bool:
    try:
        return (
            all(
                type(relative) is str
                and _is_sha256(expected)
                and (_root() / relative).is_file()
                and hashlib.sha256(
                    (_root() / relative).read_bytes()
                ).hexdigest() == expected
                for relative, expected in FROZEN_SOURCE_PINS
            )
            and cc._pins_replay() is True
            and rr._pins_verify(rr.FROZEN_SOURCE_PINS)
            and rr._transitive_pins_verify(rr.TRANSITIVE_SOURCE_PIN_SETS)
            and rr._predecessor_pins_replay()
        )
    except (OSError, TypeError, ValueError, AttributeError):
        return False


def _is_z22_step(value: object) -> bool:
    return (
        type(value) is cz.CertifiedZeroPachnerStep
        and value.verifies()
        and value.occurrence.kind in (
            cz.ZeroPachnerKind.Z22_FORWARD,
            cz.ZeroPachnerKind.Z22_REVERSE,
        )
    )


def _macroball(
    value: am.SemanticSphere | am.Macroball | MacroballSnapshot,
) -> am.Macroball:
    if type(value) is MacroballSnapshot:
        return value.rebuild()
    if type(value) is am.SemanticSphere:
        return am.canonical_macroball(value)
    if type(value) is am.Macroball:
        return value
    raise TypeError("Z22 enumeration needs a sphere, macroball, or snapshot")


def _semantic_edges(sphere: am.SemanticSphere) -> tuple[tuple[int, int], ...]:
    return tuple(sorted({
        tuple(sorted(edge))
        for face in sphere.faces
        for edge in face.directed_edges
    }))


def _schema_reverse(kind: cz.ZeroPachnerKind) -> bool:
    if kind is cz.ZeroPachnerKind.Z22_FORWARD:
        return False
    if kind is cz.ZeroPachnerKind.Z22_REVERSE:
        return True
    raise TypeError("a residual Z22 replay needs one Z22 schema kind")


@dataclass(frozen=True)
class Z22AcceptedOccurrence:
    diagonal: tuple[int, int]
    reverse_schema: bool
    step: cz.CertifiedZeroPachnerStep
    row_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work122-accepted-Z22-occurrence-v1",
            self.diagonal,
            self.reverse_schema,
            self.step.step_digest,
        )

    def verifies(self, source: MacroballSnapshot) -> bool:
        return _fails_closed(lambda: (
            type(self) is Z22AcceptedOccurrence
            and _is_sha256(self.row_digest)
            and type(self.diagonal) is tuple
            and len(self.diagonal) == 2
            and all(type(vertex) is int for vertex in self.diagonal)
            and type(self.reverse_schema) is bool
            and _is_z22_step(self.step)
            and _exact(self.step.source, source)
            and _exact(
                self.step,
                cz.instantiate_z22(
                    source.rebuild(),
                    self.diagonal,
                    reverse_schema=self.reverse_schema,
                ),
            )
            and self.row_digest == _sha256(self.canonical_payload)
        ))


@dataclass(frozen=True)
class Z22RejectedCandidate:
    diagonal: tuple[int, int]
    reverse_schema: bool
    exception_type: str
    exception_message: str
    row_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work122-rejected-Z22-candidate-v1",
            self.diagonal,
            self.reverse_schema,
            self.exception_type,
            self.exception_message,
        )

    def verifies(self, source: MacroballSnapshot) -> bool:
        if (
            type(self) is not Z22RejectedCandidate
            or not _is_sha256(self.row_digest)
            or type(self.diagonal) is not tuple
            or len(self.diagonal) != 2
            or any(type(vertex) is not int for vertex in self.diagonal)
            or type(self.reverse_schema) is not bool
            or type(self.exception_type) is not str
            or type(self.exception_message) is not str
            or not self.exception_type
            or not self.exception_message
            or self.row_digest != _sha256(self.canonical_payload)
        ):
            return False
        try:
            cz.instantiate_z22(
                source.rebuild(),
                self.diagonal,
                reverse_schema=self.reverse_schema,
            )
        except (
            ArithmeticError,
            AssertionError,
            IndexError,
            KeyError,
            TypeError,
            ValueError,
        ) as exc:
            return (
                self.exception_type == type(exc).__name__
                and self.exception_message == str(exc)
            )
        return False


_ENUMERATION_CACHE: dict[str, "Z22OccurrenceEnumeration"] = {}


@dataclass(frozen=True)
class Z22OccurrenceEnumeration:
    source: MacroballSnapshot
    undirected_edges: tuple[tuple[int, int], ...]
    accepted: tuple[Z22AcceptedOccurrence, ...]
    rejected: tuple[Z22RejectedCandidate, ...]
    candidate_count: int
    accepted_count: int
    rejected_count: int
    exact_occurrences_retained: bool
    finite_source_only: bool
    enumeration_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work122-exact-Z22-enumeration-v1",
            self.source.digest,
            self.undirected_edges,
            tuple(row.row_digest for row in self.accepted),
            tuple(row.row_digest for row in self.rejected),
            self.candidate_count,
            self.accepted_count,
            self.rejected_count,
            self.exact_occurrences_retained,
            self.finite_source_only,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not Z22OccurrenceEnumeration
            or not _is_sha256(self.enumeration_digest)
            or type(self.candidate_count) is not int
            or type(self.accepted_count) is not int
            or type(self.rejected_count) is not int
        ):
            return False
        cached = _ENUMERATION_CACHE.get(self.enumeration_digest)
        if cached is not None:
            return _pins_verify() and (self is cached or _exact(self, cached))
        candidate_order = tuple(
            (diagonal, reverse_schema)
            for edge in self.undirected_edges
            for diagonal in (edge, tuple(reversed(edge)))
            for reverse_schema in (False, True)
        )
        accepted_keys = tuple(
            (row.diagonal, row.reverse_schema) for row in self.accepted
        )
        rejected_keys = tuple(
            (row.diagonal, row.reverse_schema) for row in self.rejected
        )
        accepted_key_set = set(accepted_keys)
        rejected_key_set = set(rejected_keys)
        return _fails_closed(lambda: (
            _pins_verify()
            and type(self.source) is MacroballSnapshot
            and _exact(
                self.undirected_edges,
                _semantic_edges(self.source.rebuild().semantic),
            )
            and type(self.accepted) is tuple
            and type(self.rejected) is tuple
            and all(row.verifies(self.source) for row in self.accepted)
            and all(row.verifies(self.source) for row in self.rejected)
            and len(accepted_key_set) == len(accepted_keys)
            and len(rejected_key_set) == len(rejected_keys)
            and accepted_key_set.isdisjoint(rejected_key_set)
            and accepted_key_set | rejected_key_set == set(candidate_order)
            and accepted_keys == tuple(
                key for key in candidate_order if key in accepted_key_set
            )
            and rejected_keys == tuple(
                key for key in candidate_order if key in rejected_key_set
            )
            and self.candidate_count == 4 * len(self.undirected_edges)
            and self.accepted_count == len(self.accepted)
            and self.rejected_count == len(self.rejected)
            and self.candidate_count
                == self.accepted_count + self.rejected_count
            and self.exact_occurrences_retained is True
            and self.finite_source_only is True
            and self.enumeration_digest == _sha256(self.canonical_payload)
        ))


def enumerate_z22_occurrences(
    value: am.SemanticSphere | am.Macroball | MacroballSnapshot,
) -> Z22OccurrenceEnumeration:
    macroball = _macroball(value)
    source = MacroballSnapshot.from_macroball(macroball)
    edges = _semantic_edges(macroball.semantic)
    accepted: list[Z22AcceptedOccurrence] = []
    rejected: list[Z22RejectedCandidate] = []
    for edge in edges:
        for diagonal in (edge, tuple(reversed(edge))):
            for reverse_schema in (False, True):
                try:
                    step = cz.instantiate_z22(
                        macroball,
                        diagonal,
                        reverse_schema=reverse_schema,
                    )
                except (
                    ArithmeticError,
                    AssertionError,
                    IndexError,
                    KeyError,
                    TypeError,
                    ValueError,
                ) as exc:
                    provisional = Z22RejectedCandidate(
                        diagonal,
                        reverse_schema,
                        type(exc).__name__,
                        str(exc),
                        "",
                    )
                    rejected.append(replace(
                        provisional,
                        row_digest=_sha256(provisional.canonical_payload),
                    ))
                else:
                    provisional = Z22AcceptedOccurrence(
                        diagonal, reverse_schema, step, ""
                    )
                    accepted.append(replace(
                        provisional,
                        row_digest=_sha256(provisional.canonical_payload),
                    ))
    # Retain the total candidate order while keeping exact accepted/rejected
    # sorts separate: candidate keys are reconstructed in the verifier.
    ordering = tuple(
        (diagonal, reverse_schema)
        for edge in edges
        for diagonal in (edge, tuple(reversed(edge)))
        for reverse_schema in (False, True)
    )
    accepted_map = {
        (row.diagonal, row.reverse_schema): row for row in accepted
    }
    rejected_map = {
        (row.diagonal, row.reverse_schema): row for row in rejected
    }
    ordered_accepted = tuple(
        accepted_map[key] for key in ordering if key in accepted_map
    )
    ordered_rejected = tuple(
        rejected_map[key] for key in ordering if key in rejected_map
    )
    provisional = Z22OccurrenceEnumeration(
        source,
        edges,
        ordered_accepted,
        ordered_rejected,
        len(ordering),
        len(ordered_accepted),
        len(ordered_rejected),
        True,
        True,
        "",
    )
    result = replace(
        provisional,
        enumeration_digest=_sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the exact Z22 enumeration failed replay")
    _ENUMERATION_CACHE[result.enumeration_digest] = result
    return result


class Z22PairClass(str, Enum):
    EXACT_IDENTICAL = "exact-identical-occurrence"
    SAME_BRANCH_EQUAL_TARGET = "same-geometric-branch/equal-target"
    SAME_BRANCH_DISTINCT_TARGET = "same-geometric-branch/distinct-target"
    DISJOINT_PEIFFER_SQUARE = "disjoint/literal-Peiffer-square"
    DISJOINT_COMPETING = "disjoint/competing-created-diagonal"
    DISJOINT_BLOCKED = "disjoint/residual-blocked"
    DISJOINT_NONCONFLUENT = "disjoint/residual-targets-distinct"
    SHARED_TRIANGLE_UNIQUE_FIVE_CYCLE = (
        "one-shared-triangle/one-exact-five-cycle"
    )
    SHARED_TRIANGLE_MULTIPLE_FIVE_CYCLES = (
        "one-shared-triangle/multiple-exact-five-cycles"
    )
    SHARED_TRIANGLE_NO_FIVE_CYCLE = (
        "one-shared-triangle/no-exact-five-cycle"
    )
    UNEXPECTED = "unexpected-or-malformed"


class Z22FiveCycleMultiplicity(str, Enum):
    ZERO = "zero-exact-five-cycles"
    ONE = "one-exact-five-cycle"
    MULTIPLE = "multiple-exact-five-cycles"


def _diagonal(step: cz.CertifiedZeroPachnerStep) -> tuple[int, int]:
    return tuple(sorted(step.occurrence.guard.local_choice[:2]))


def _created_diagonal(
    step: cz.CertifiedZeroPachnerStep,
) -> tuple[int, int]:
    return tuple(sorted(step.occurrence.guard.local_choice[2:]))


def _selected(step: cz.CertifiedZeroPachnerStep) -> frozenset[int]:
    return frozenset(step.occurrence.source_disk.selected_face_ids)


def _residual(
    after: MacroballSnapshot,
    template: cz.CertifiedZeroPachnerStep,
) -> tuple[cz.CertifiedZeroPachnerStep | None, str]:
    ordered = template.occurrence.guard.local_choice[:2]
    try:
        result = cz.instantiate_z22(
            after.rebuild(),
            ordered,
            reverse_schema=_schema_reverse(template.occurrence.kind),
        )
    except (
        ArithmeticError,
        AssertionError,
        IndexError,
        KeyError,
        TypeError,
        ValueError,
    ) as exc:
        return None, f"{type(exc).__name__}: {exc}"
    return result, "admitted"


def _step_reconstructs(step: cz.CertifiedZeroPachnerStep) -> bool:
    return _fails_closed(lambda: (
        _is_z22_step(step)
        and _exact(
            step,
            cz.instantiate_z22(
                step.source.rebuild(),
                step.occurrence.guard.local_choice[:2],
                reverse_schema=_schema_reverse(step.occurrence.kind),
            ),
        )
    ))


def _snapshots_pairwise_distinct(
    snapshots: Sequence[MacroballSnapshot],
) -> bool:
    return all(
        not _exact(left, right)
        for left, right in combinations(snapshots, 2)
    )


@dataclass(frozen=True)
class Z22FiveCycleArm:
    left_branch_digest: str
    right_branch_digest: str
    local_vertices: tuple[int, ...]
    steps: tuple[cz.CertifiedZeroPachnerStep, ...]
    target_snapshots: tuple[MacroballSnapshot, ...]
    arm_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work122-exact-Z22-five-cycle-arm-v1",
            self.left_branch_digest,
            self.right_branch_digest,
            self.local_vertices,
            tuple(step.step_digest for step in self.steps),
            tuple(snapshot.digest for snapshot in self.target_snapshots),
        )

    def verifies(
        self,
        left: cz.CertifiedZeroPachnerStep,
        right: cz.CertifiedZeroPachnerStep,
    ) -> bool:
        if type(self) is not Z22FiveCycleArm or not _is_sha256(self.arm_digest):
            return False
        try:
            states = (
                left.source,
                left.target,
                self.steps[0].target,
                self.steps[1].target,
                right.target,
            )
        except (AttributeError, IndexError, TypeError):
            return False
        return _fails_closed(lambda: (
            _is_z22_step(left)
            and _is_z22_step(right)
            and _exact(left.source, right.source)
            and self.left_branch_digest == left.step_digest
            and self.right_branch_digest == right.step_digest
            and type(self.local_vertices) is tuple
            and len(self.local_vertices) == 5
            and tuple(sorted(set(self.local_vertices))) == self.local_vertices
            and all(type(vertex) is int for vertex in self.local_vertices)
            and self.local_vertices == tuple(sorted(set(
                left.occurrence.guard.local_choice
                + right.occurrence.guard.local_choice
            )))
            and type(self.steps) is tuple
            and len(self.steps) == 3
            and all(_step_reconstructs(step) for step in self.steps)
            and _exact(self.steps[0].source, left.target)
            and _exact(self.steps[1].source, self.steps[0].target)
            and _exact(self.steps[2].source, self.steps[1].target)
            and _exact(self.steps[2].target, right.target)
            and all(
                set(step.occurrence.guard.local_choice)
                <= set(self.local_vertices)
                for step in self.steps
            )
            and type(self.target_snapshots) is tuple
            and len(self.target_snapshots) == 3
            and _exact(
                self.target_snapshots,
                tuple(step.target for step in self.steps),
            )
            and _snapshots_pairwise_distinct(states)
            and self.arm_digest == _sha256(self.canonical_payload)
        ))


def _make_five_cycle_arm(
    left: cz.CertifiedZeroPachnerStep,
    right: cz.CertifiedZeroPachnerStep,
    local_vertices: tuple[int, ...],
    steps: tuple[cz.CertifiedZeroPachnerStep, ...],
) -> Z22FiveCycleArm:
    provisional = Z22FiveCycleArm(
        left.step_digest,
        right.step_digest,
        local_vertices,
        steps,
        tuple(step.target for step in steps),
        "",
    )
    return replace(
        provisional, arm_digest=_sha256(provisional.canonical_payload)
    )


def _target_sequence_digests(
    arms: tuple[Z22FiveCycleArm, ...],
) -> tuple[tuple[str, ...], ...]:
    representatives: list[tuple[MacroballSnapshot, ...]] = []
    for arm in arms:
        if not any(
            _exact(arm.target_snapshots, representative)
            for representative in representatives
        ):
            representatives.append(arm.target_snapshots)
    return tuple(
        tuple(snapshot.digest for snapshot in representative)
        for representative in representatives
    )


def _five_cycle_multiplicity(count: int) -> Z22FiveCycleMultiplicity:
    if type(count) is not int or count < 0:
        raise TypeError("an exact five-cycle count must be a natural integer")
    if count == 0:
        return Z22FiveCycleMultiplicity.ZERO
    if count == 1:
        return Z22FiveCycleMultiplicity.ONE
    return Z22FiveCycleMultiplicity.MULTIPLE


def _compute_five_cycle_arms(
    left: cz.CertifiedZeroPachnerStep,
    right: cz.CertifiedZeroPachnerStep,
) -> tuple[Z22FiveCycleArm, ...]:
    """Enumerate every simple three-step local arm from left to right.

    Reversing admitted outgoing steps at the right branch target enumerates
    the possible predecessor *states*.  Every final proof-relevant step is
    then enumerated forward again at its predecessor.  Thus inverse
    canonicalization cannot collapse ordered occurrence payloads.
    """

    local_vertices = tuple(sorted(set(
        left.occurrence.guard.local_choice
        + right.occurrence.guard.local_choice
    )))
    if len(local_vertices) != 5:
        return ()
    local_set = set(local_vertices)
    enumeration_cache: list[
        tuple[MacroballSnapshot, tuple[Z22AcceptedOccurrence, ...]]
    ] = []

    def accepted(
        source: MacroballSnapshot,
    ) -> tuple[Z22AcceptedOccurrence, ...]:
        for cached_source, rows in enumeration_cache:
            if _exact(source, cached_source):
                return rows
        rows = enumerate_z22_occurrences(source).accepted
        enumeration_cache.append((source, rows))
        return rows

    def is_local(step: cz.CertifiedZeroPachnerStep) -> bool:
        return (
            _is_z22_step(step)
            and set(step.occurrence.guard.local_choice) <= local_set
        )

    first_steps = tuple(
        row.step for row in accepted(left.target) if is_local(row.step)
    )
    predecessor_states: list[MacroballSnapshot] = []
    for row in accepted(right.target):
        if not is_local(row.step):
            continue
        backward = row.step
        last = cz.instantiate_inverse(backward)
        if (
            is_local(last)
            and _exact(last.target, right.target)
            and not any(
                _exact(backward.target, existing)
                for existing in predecessor_states
            )
        ):
            predecessor_states.append(backward.target)

    arms: list[Z22FiveCycleArm] = []
    for first in first_steps:
        if any(
            _exact(first.target, state)
            for state in (left.source, left.target, right.target)
        ):
            continue
        for middle_row in accepted(first.target):
            middle = middle_row.step
            if not is_local(middle) or any(
                _exact(middle.target, state)
                for state in (
                    left.source, left.target, first.target, right.target,
                )
            ):
                continue
            if not any(
                _exact(middle.target, predecessor)
                for predecessor in predecessor_states
            ):
                continue
            for last_row in accepted(middle.target):
                last = last_row.step
                if not is_local(last) or not _exact(last.target, right.target):
                    continue
                candidate = _make_five_cycle_arm(
                    left, right, local_vertices, (first, middle, last)
                )
                if (
                    candidate.verifies(left, right)
                    and not any(_exact(candidate, existing) for existing in arms)
                ):
                    arms.append(candidate)
    arms.sort(key=lambda arm: tuple(step.step_digest for step in arm.steps))
    return tuple(arms)


_FIVE_CYCLE_SEARCH_CACHE: dict[
    tuple[str, str],
    tuple[
        cz.CertifiedZeroPachnerStep,
        cz.CertifiedZeroPachnerStep,
        "Z22FiveCycleSearch",
    ],
] = {}


@dataclass(frozen=True)
class Z22FiveCycleSearch:
    left_branch_digest: str
    right_branch_digest: str
    local_vertices: tuple[int, ...]
    arms: tuple[Z22FiveCycleArm, ...]
    exact_arm_count: int
    exact_target_sequences: tuple[tuple[str, ...], ...]
    exact_cycle_count: int
    multiplicity: Z22FiveCycleMultiplicity
    searched_arm_length: int
    simple_cycles_required: bool
    arbitrary_source_completeness_claimed: bool
    search_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work122-bounded-exact-Z22-five-cycle-search-v2",
            self.left_branch_digest,
            self.right_branch_digest,
            self.local_vertices,
            tuple(arm.arm_digest for arm in self.arms),
            self.exact_arm_count,
            self.exact_target_sequences,
            self.exact_cycle_count,
            self.multiplicity.value,
            self.searched_arm_length,
            self.simple_cycles_required,
            self.arbitrary_source_completeness_claimed,
        )

    def verifies(
        self,
        left: cz.CertifiedZeroPachnerStep,
        right: cz.CertifiedZeroPachnerStep,
    ) -> bool:
        if (
            type(self) is not Z22FiveCycleSearch
            or not _is_sha256(self.search_digest)
            or not _is_z22_step(left)
            or not _is_z22_step(right)
            or not _exact(left.source, right.source)
            or self.left_branch_digest != left.step_digest
            or self.right_branch_digest != right.step_digest
            or not _five_cycle_search_static_verifies(self, left, right)
        ):
            return False
        try:
            expected = _build_five_cycle_search(left, right)
        except (
            ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, TypeError, ValueError,
        ):
            return False
        return _pins_verify() and (
            self is expected or _exact(self, expected)
        )


def _five_cycle_search_static_verifies(
    search: Z22FiveCycleSearch,
    left: cz.CertifiedZeroPachnerStep,
    right: cz.CertifiedZeroPachnerStep,
) -> bool:
    return _fails_closed(lambda: (
        _pins_verify()
        and type(search) is Z22FiveCycleSearch
        and _is_z22_step(left)
        and _is_z22_step(right)
        and _exact(left.source, right.source)
        and _is_sha256(search.left_branch_digest)
        and _is_sha256(search.right_branch_digest)
        and search.left_branch_digest == left.step_digest
        and search.right_branch_digest == right.step_digest
        and type(search.local_vertices) is tuple
        and all(type(vertex) is int for vertex in search.local_vertices)
        and _exact(
            search.local_vertices,
            tuple(sorted(set(
                left.occurrence.guard.local_choice
                + right.occurrence.guard.local_choice
            ))),
        )
        and len(search.local_vertices) == 5
        and type(search.arms) is tuple
        and all(
            type(arm) is Z22FiveCycleArm and arm.verifies(left, right)
            for arm in search.arms
        )
        and len({arm.arm_digest for arm in search.arms}) == len(search.arms)
        and type(search.exact_arm_count) is int
        and search.exact_arm_count == len(search.arms)
        and type(search.exact_target_sequences) is tuple
        and all(
            type(sequence) is tuple
            and all(_is_sha256(digest) for digest in sequence)
            for sequence in search.exact_target_sequences
        )
        and _exact(
            search.exact_target_sequences,
            _target_sequence_digests(search.arms),
        )
        and type(search.exact_cycle_count) is int
        and search.exact_cycle_count
            == len(search.exact_target_sequences)
        and type(search.multiplicity) is Z22FiveCycleMultiplicity
        and search.multiplicity
            is _five_cycle_multiplicity(search.exact_cycle_count)
        and type(search.searched_arm_length) is int
        and search.searched_arm_length == 3
        and search.simple_cycles_required is True
        and search.arbitrary_source_completeness_claimed is False
        and search.search_digest == _sha256(search.canonical_payload)
    ))


def _build_five_cycle_search(
    left: cz.CertifiedZeroPachnerStep,
    right: cz.CertifiedZeroPachnerStep,
) -> Z22FiveCycleSearch:
    if (
        not _is_z22_step(left)
        or not _is_z22_step(right)
        or not _exact(left.source, right.source)
    ):
        raise TypeError(
            "a bounded five-cycle search needs exact coinitial Z22 branches"
        )
    key = (left.step_digest, right.step_digest)
    cached = _FIVE_CYCLE_SEARCH_CACHE.get(key)
    if cached is not None:
        cached_left, cached_right, cached_search = cached
        if not _exact(left, cached_left) or not _exact(right, cached_right):
            raise ValueError(
                "a five-cycle cache key was reused by different branches"
            )
        return cached_search
    arms = _compute_five_cycle_arms(left, right)
    local_vertices = tuple(sorted(set(
        left.occurrence.guard.local_choice
        + right.occurrence.guard.local_choice
    )))
    target_sequences = _target_sequence_digests(arms)
    provisional = Z22FiveCycleSearch(
        left.step_digest,
        right.step_digest,
        local_vertices,
        arms,
        len(arms),
        target_sequences,
        len(target_sequences),
        _five_cycle_multiplicity(len(target_sequences)),
        3,
        True,
        False,
        "",
    )
    result = replace(
        provisional, search_digest=_sha256(provisional.canonical_payload)
    )
    if not _five_cycle_search_static_verifies(result, left, right):
        raise AssertionError("the bounded exact five-cycle search failed replay")
    _FIVE_CYCLE_SEARCH_CACHE[key] = (left, right, result)
    return result


def _pair_data(
    left: cz.CertifiedZeroPachnerStep,
    right: cz.CertifiedZeroPachnerStep,
) -> dict[str, object]:
    if (
        not _is_z22_step(left)
        or not _is_z22_step(right)
        or not _exact(left.source, right.source)
    ):
        raise TypeError("Z22 interaction classification needs exact coinitial Z22 steps")
    left_faces = _selected(left)
    right_faces = _selected(right)
    intersection = tuple(sorted(left_faces & right_faces))
    left_diagonal = _diagonal(left)
    right_diagonal = _diagonal(right)
    left_created = _created_diagonal(left)
    right_created = _created_diagonal(right)
    same = _exact(left, right)
    same_target = _exact(left.target, right.target)
    disjoint_left_residual: cz.CertifiedZeroPachnerStep | None = None
    disjoint_right_residual: cz.CertifiedZeroPachnerStep | None = None
    disjoint_left_status = "not-applicable"
    disjoint_right_status = "not-applicable"
    disjoint_terminal_equal: bool | None = None
    five_cycle_search: Z22FiveCycleSearch | None = None

    if same:
        classification = Z22PairClass.EXACT_IDENTICAL
    elif left_diagonal == right_diagonal:
        classification = (
            Z22PairClass.SAME_BRANCH_EQUAL_TARGET
            if same_target
            else Z22PairClass.SAME_BRANCH_DISTINCT_TARGET
        )
    elif len(intersection) == 0:
        disjoint_left_residual, disjoint_left_status = _residual(
            left.target, right
        )
        disjoint_right_residual, disjoint_right_status = _residual(
            right.target, left
        )
        if (
            disjoint_left_residual is None
            or disjoint_right_residual is None
        ):
            classification = (
                Z22PairClass.DISJOINT_COMPETING
                if left_created == right_created
                else Z22PairClass.DISJOINT_BLOCKED
            )
        else:
            disjoint_terminal_equal = _exact(
                disjoint_left_residual.target,
                disjoint_right_residual.target,
            )
            classification = (
                Z22PairClass.DISJOINT_PEIFFER_SQUARE
                if disjoint_terminal_equal
                else Z22PairClass.DISJOINT_NONCONFLUENT
            )
    elif len(intersection) == 1:
        vertices = tuple(sorted(set(
            left.occurrence.guard.local_choice
            + right.occurrence.guard.local_choice
        )))
        if len(vertices) != 5:
            classification = Z22PairClass.UNEXPECTED
        else:
            five_cycle_search = _build_five_cycle_search(left, right)
            classification = {
                Z22FiveCycleMultiplicity.ZERO:
                    Z22PairClass.SHARED_TRIANGLE_NO_FIVE_CYCLE,
                Z22FiveCycleMultiplicity.ONE:
                    Z22PairClass.SHARED_TRIANGLE_UNIQUE_FIVE_CYCLE,
                Z22FiveCycleMultiplicity.MULTIPLE:
                    Z22PairClass.SHARED_TRIANGLE_MULTIPLE_FIVE_CYCLES,
            }[five_cycle_search.multiplicity]
    else:
        classification = Z22PairClass.UNEXPECTED
    return {
        "classification": classification,
        "intersection": intersection,
        "left_diagonal": left_diagonal,
        "right_diagonal": right_diagonal,
        "left_created": left_created,
        "right_created": right_created,
        "same": same,
        "same_target": same_target,
        "disjoint_left_residual": disjoint_left_residual,
        "disjoint_right_residual": disjoint_right_residual,
        "disjoint_left_status": disjoint_left_status,
        "disjoint_right_status": disjoint_right_status,
        "disjoint_terminal_equal": disjoint_terminal_equal,
        "five_cycle_search": five_cycle_search,
    }


_PAIR_CACHE: dict[str, "Z22PairCertificate"] = {}


@dataclass(frozen=True)
class Z22PairCertificate:
    left: cz.CertifiedZeroPachnerStep
    right: cz.CertifiedZeroPachnerStep
    classification: Z22PairClass
    shared_source_face_ids: tuple[int, ...]
    left_source_diagonal: tuple[int, int]
    right_source_diagonal: tuple[int, int]
    left_created_diagonal: tuple[int, int]
    right_created_diagonal: tuple[int, int]
    exact_occurrences_equal: bool
    exact_targets_equal: bool
    disjoint_left_then_right: cz.CertifiedZeroPachnerStep | None
    disjoint_right_then_left: cz.CertifiedZeroPachnerStep | None
    disjoint_left_status: str
    disjoint_right_status: str
    disjoint_terminal_equality: bool | None
    five_cycle_search: Z22FiveCycleSearch | None
    overlap_cardinality_alone_creates_filler: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work122-exact-Z22-pair-classification-v2",
            self.left.step_digest,
            self.right.step_digest,
            self.classification.value,
            self.shared_source_face_ids,
            self.left_source_diagonal,
            self.right_source_diagonal,
            self.left_created_diagonal,
            self.right_created_diagonal,
            self.exact_occurrences_equal,
            self.exact_targets_equal,
            None if self.disjoint_left_then_right is None
                else self.disjoint_left_then_right.step_digest,
            None if self.disjoint_right_then_left is None
                else self.disjoint_right_then_left.step_digest,
            self.disjoint_left_status,
            self.disjoint_right_status,
            self.disjoint_terminal_equality,
            None if self.five_cycle_search is None
                else self.five_cycle_search.search_digest,
            self.overlap_cardinality_alone_creates_filler,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not Z22PairCertificate
            or not _is_sha256(self.certificate_digest)
        ):
            return False
        cached = _PAIR_CACHE.get(self.certificate_digest)
        if cached is not None:
            return _pins_verify() and (self is cached or _exact(self, cached))
        try:
            data = _pair_data(self.left, self.right)
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        return _fails_closed(lambda: (
            _pins_verify()
            and self.classification is data["classification"]
            and _exact(self.shared_source_face_ids, data["intersection"])
            and _exact(self.left_source_diagonal, data["left_diagonal"])
            and _exact(self.right_source_diagonal, data["right_diagonal"])
            and _exact(self.left_created_diagonal, data["left_created"])
            and _exact(self.right_created_diagonal, data["right_created"])
            and self.exact_occurrences_equal is data["same"]
            and self.exact_targets_equal is data["same_target"]
            and _exact(
                self.disjoint_left_then_right,
                data["disjoint_left_residual"],
            )
            and _exact(
                self.disjoint_right_then_left,
                data["disjoint_right_residual"],
            )
            and self.disjoint_left_status
                == data["disjoint_left_status"]
            and self.disjoint_right_status
                == data["disjoint_right_status"]
            and self.disjoint_terminal_equality
                is data["disjoint_terminal_equal"]
            and _exact(self.five_cycle_search, data["five_cycle_search"])
            and (
                self.five_cycle_search is None
                or self.five_cycle_search.verifies(self.left, self.right)
            )
            and self.overlap_cardinality_alone_creates_filler is False
            and self.certificate_digest == _sha256(self.canonical_payload)
        ))


def classify_z22_pair(
    left: cz.CertifiedZeroPachnerStep,
    right: cz.CertifiedZeroPachnerStep,
) -> Z22PairCertificate:
    data = _pair_data(left, right)
    provisional = Z22PairCertificate(
        left,
        right,
        data["classification"],
        data["intersection"],
        data["left_diagonal"],
        data["right_diagonal"],
        data["left_created"],
        data["right_created"],
        data["same"],
        data["same_target"],
        data["disjoint_left_residual"],
        data["disjoint_right_residual"],
        data["disjoint_left_status"],
        data["disjoint_right_status"],
        data["disjoint_terminal_equal"],
        data["five_cycle_search"],
        False,
        "",
    )
    result = replace(
        provisional,
        certificate_digest=_sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the exact Z22 pair classifier failed replay")
    _PAIR_CACHE[result.certificate_digest] = result
    return result


@dataclass(frozen=True)
class SameBranchMultiplicityCounterexample:
    source: MacroballSnapshot
    occurrences: tuple[cz.CertifiedZeroPachnerStep, ...]
    occurrence_count: int
    target_class_count: int
    reversed_order_occurrences_distinct: bool
    reversed_order_targets_equal: bool
    schema_targets_distinct: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work122-same-branch-multiplicity-counterexample-v1",
            self.source.digest,
            tuple(row.step_digest for row in self.occurrences),
            self.occurrence_count,
            self.target_class_count,
            self.reversed_order_occurrences_distinct,
            self.reversed_order_targets_equal,
            self.schema_targets_distinct,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not SameBranchMultiplicityCounterexample
            or not _is_sha256(self.certificate_digest)
            or type(self.occurrence_count) is not int
            or type(self.target_class_count) is not int
        ):
            return False
        try:
            source = vk.all_zero_bipyramid_macroball(4)
            expected = tuple(
                cz.instantiate_z22(source, diagonal, reverse_schema=reverse)
                for diagonal, reverse in (
                    ((2, 3), False),
                    ((3, 2), False),
                    ((2, 3), True),
                    ((3, 2), True),
                )
            )
            targets = []
            for row in expected:
                if not any(_exact(row.target, value) for value in targets):
                    targets.append(row.target)
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        return _fails_closed(lambda: (
            _pins_verify()
            and _exact(
                self.source, MacroballSnapshot.from_macroball(source)
            )
            and _exact(self.occurrences, expected)
            and self.occurrence_count == len(expected) == 4
            and self.target_class_count == len(targets) == 2
            and not _exact(expected[0], expected[1])
            and not _exact(expected[2], expected[3])
            and self.reversed_order_occurrences_distinct is True
            and _exact(expected[0].target, expected[1].target)
            and _exact(expected[2].target, expected[3].target)
            and self.reversed_order_targets_equal is True
            and not _exact(expected[0].target, expected[2].target)
            and self.schema_targets_distinct is True
            and self.certificate_digest == _sha256(self.canonical_payload)
        ))


def _blocked_pentagon_macroball() -> am.Macroball:
    zero = am.AtomicLabel.zero()
    cycles = (
        (1, 2, 3),
        (1, 3, 4),
        (1, 4, 5),
        (1, 5, 2),
        (2, 6, 3),
        (3, 6, 4),
        (4, 6, 5),
        (5, 6, 2),
    )
    sphere = am.SemanticSphere(
        tuple(am.SemanticVertex(index, zero) for index in range(1, 7)),
        tuple(
            am.SemanticFace(index, cycle)
            for index, cycle in enumerate(cycles)
        ),
        "work122-shared-triangle-blocked-pentagon",
    )
    return am.canonical_macroball(sphere)


_COUNTEREXAMPLE_CACHE: dict[str, "Z22CounterexampleSuite"] = {}


@dataclass(frozen=True)
class Z22CounterexampleSuite:
    same_branch: SameBranchMultiplicityCounterexample
    disjoint_competing: Z22PairCertificate
    shared_triangle_blocked: Z22PairCertificate
    bipyramid_enumeration: Z22OccurrenceEnumeration
    blocked_pentagon_enumeration: Z22OccurrenceEnumeration
    coarse_intersection_partition_exhaustive: bool
    overlap_cardinality_determines_filler: bool
    arbitrary_carrier_representations_admitted: bool
    suite_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work122-Z22-counterexample-suite-v2",
            self.same_branch.certificate_digest,
            self.disjoint_competing.certificate_digest,
            self.shared_triangle_blocked.certificate_digest,
            self.bipyramid_enumeration.enumeration_digest,
            self.blocked_pentagon_enumeration.enumeration_digest,
            self.coarse_intersection_partition_exhaustive,
            self.overlap_cardinality_determines_filler,
            self.arbitrary_carrier_representations_admitted,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not Z22CounterexampleSuite
            or not _is_sha256(self.suite_digest)
        ):
            return False
        cached = _COUNTEREXAMPLE_CACHE.get(self.suite_digest)
        if cached is not None:
            return _pins_verify() and (self is cached or _exact(self, cached))
        return _fails_closed(lambda: (
            _pins_verify()
            and self.same_branch.verifies()
            and self.disjoint_competing.verifies()
            and self.shared_triangle_blocked.verifies()
            and self.bipyramid_enumeration.verifies()
            and self.blocked_pentagon_enumeration.verifies()
            and self.disjoint_competing.classification
                is Z22PairClass.DISJOINT_COMPETING
            and self.disjoint_competing.shared_source_face_ids == ()
            and self.disjoint_competing.left_created_diagonal
                == self.disjoint_competing.right_created_diagonal == (0, 1)
            and self.shared_triangle_blocked.classification
                is Z22PairClass.SHARED_TRIANGLE_NO_FIVE_CYCLE
            and self.shared_triangle_blocked.shared_source_face_ids == (1,)
            and "opposite Z22 diagonal is already present"
                in self.disjoint_competing.disjoint_left_status
            and "opposite Z22 diagonal is already present"
                in self.disjoint_competing.disjoint_right_status
            and self.shared_triangle_blocked.five_cycle_search is not None
            and self.shared_triangle_blocked.five_cycle_search.multiplicity
                is Z22FiveCycleMultiplicity.ZERO
            and self.shared_triangle_blocked.five_cycle_search.exact_cycle_count
                == 0
            and self.shared_triangle_blocked.five_cycle_search.exact_arm_count
                == 0
            and self.shared_triangle_blocked.five_cycle_search.local_vertices
                == (1, 2, 3, 4, 5)
            and self.shared_triangle_blocked.five_cycle_search
                .arbitrary_source_completeness_claimed is False
            and self.coarse_intersection_partition_exhaustive is True
            and self.overlap_cardinality_determines_filler is False
            and self.arbitrary_carrier_representations_admitted is False
            and self.suite_digest == _sha256(self.canonical_payload)
        ))


@lru_cache(maxsize=1)
def build_z22_counterexample_suite() -> Z22CounterexampleSuite:
    bipyramid = vk.all_zero_bipyramid_macroball(4)
    same_steps = tuple(
        cz.instantiate_z22(bipyramid, diagonal, reverse_schema=reverse)
        for diagonal, reverse in (
            ((2, 3), False),
            ((3, 2), False),
            ((2, 3), True),
            ((3, 2), True),
        )
    )
    same_provisional = SameBranchMultiplicityCounterexample(
        MacroballSnapshot.from_macroball(bipyramid),
        same_steps,
        4,
        2,
        True,
        True,
        True,
        "",
    )
    same = replace(
        same_provisional,
        certificate_digest=_sha256(same_provisional.canonical_payload),
    )
    if not same.verifies():
        raise AssertionError("the same-branch counterexample failed replay")

    disjoint = classify_z22_pair(
        cz.instantiate_z22(bipyramid, (2, 3)),
        cz.instantiate_z22(bipyramid, (3, 4)),
    )
    blocked_source = _blocked_pentagon_macroball()
    shared = classify_z22_pair(
        cz.instantiate_z22(blocked_source, (1, 3)),
        cz.instantiate_z22(blocked_source, (1, 4)),
    )
    bipyramid_enumeration = enumerate_z22_occurrences(bipyramid)
    blocked_enumeration = enumerate_z22_occurrences(blocked_source)
    provisional = Z22CounterexampleSuite(
        same,
        disjoint,
        shared,
        bipyramid_enumeration,
        blocked_enumeration,
        True,
        False,
        False,
        "",
    )
    result = replace(
        provisional, suite_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the Work122 counterexample suite failed replay")
    _COUNTEREXAMPLE_CACHE[result.suite_digest] = result
    return result


def _atlas_step_for_signed_edge(
    atlas: cc.ContextualZ22Atlas,
    signed_edge: int,
) -> cz.CertifiedZeroPachnerStep:
    if type(signed_edge) is not int or signed_edge == 0:
        raise TypeError("a contextual boundary needs a signed edge identifier")
    direction = 1 if signed_edge > 0 else -1
    return atlas.arrow(abs(signed_edge) - 1, direction).step


def _fixed_pentagon_branches_and_arm(
    atlas: cc.ContextualZ22Atlas,
    boundary: cc.ContextualFacetBoundary,
) -> tuple[
    cz.CertifiedZeroPachnerStep,
    cz.CertifiedZeroPachnerStep,
    tuple[cz.CertifiedZeroPachnerStep, ...],
]:
    if type(boundary) is not cc.ContextualFacetBoundary or boundary.length != 5:
        raise TypeError("a fixed pentagon witness needs one length-five face")
    signed = boundary.signed_edges
    left = _atlas_step_for_signed_edge(atlas, signed[0])
    right = _atlas_step_for_signed_edge(atlas, -signed[-1])
    arm = tuple(
        _atlas_step_for_signed_edge(atlas, value) for value in signed[1:-1]
    )
    if len(arm) != 3:
        raise AssertionError("a pentagon interior arm must have three steps")
    return left, right, arm


@dataclass(frozen=True)
class FixedWork115PentagonWitness:
    facet_index: int
    boundary: cc.ContextualFacetBoundary
    filler: cc.ContextualPentagonFiller
    left_branch: cz.CertifiedZeroPachnerStep
    right_branch: cz.CertifiedZeroPachnerStep
    expected_atlas_arm: Z22FiveCycleArm
    pair_certificate: Z22PairCertificate
    exact_arm_count: int
    exact_cycle_count: int
    expected_atlas_arm_found: bool
    finite_panel_only: bool
    witness_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work122-fixed-Work115-pentagon-detection-v2",
            self.facet_index,
            self.boundary.boundary_digest,
            self.filler.filler_digest,
            self.left_branch.step_digest,
            self.right_branch.step_digest,
            self.expected_atlas_arm.arm_digest,
            self.pair_certificate.certificate_digest,
            self.exact_arm_count,
            self.exact_cycle_count,
            self.expected_atlas_arm_found,
            self.finite_panel_only,
        )

    def verifies(self, atlas: cc.ContextualZ22Atlas) -> bool:
        if (
            type(self) is not FixedWork115PentagonWitness
            or not _is_sha256(self.witness_digest)
            or type(self.exact_arm_count) is not int
            or type(self.exact_cycle_count) is not int
        ):
            return False
        try:
            cellular = ag.build_cellular_data()
            boundaries, _, pentagons = cc.build_contextual_fillers(atlas)
            expected_boundary = boundaries[self.facet_index]
            expected_filler = tuple(
                row for row in pentagons
                if row.facet_index == self.facet_index
            )
            left, right, expected_steps = _fixed_pentagon_branches_and_arm(
                atlas, expected_boundary
            )
            search = self.pair_certificate.five_cycle_search
        except (
            ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, TypeError, ValueError,
        ):
            return False
        return _fails_closed(lambda: (
            _pins_verify()
            and type(self.facet_index) is int
            and 0 <= self.facet_index < 9
            and cellular.facets[self.facet_index] == self.boundary.vertices
            and len(expected_filler) == 1
            and _exact(self.boundary, expected_boundary)
            and _exact(self.filler, expected_filler[0])
            and self.boundary.length == 5
            and self.filler.verifies(self.boundary)
            and _exact(self.left_branch, left)
            and _exact(self.right_branch, right)
            and self.pair_certificate.verifies()
            and _exact(self.pair_certificate.left, left)
            and _exact(self.pair_certificate.right, right)
            and search is not None
            and search.verifies(left, right)
            and search.multiplicity
                is _five_cycle_multiplicity(search.exact_cycle_count)
            and (
                (
                    search.multiplicity is Z22FiveCycleMultiplicity.ONE
                    and self.pair_certificate.classification
                        is Z22PairClass.SHARED_TRIANGLE_UNIQUE_FIVE_CYCLE
                )
                or (
                    search.multiplicity is Z22FiveCycleMultiplicity.MULTIPLE
                    and self.pair_certificate.classification
                        is Z22PairClass.SHARED_TRIANGLE_MULTIPLE_FIVE_CYCLES
                )
            )
            and len(self.pair_certificate.shared_source_face_ids) == 1
            and _exact(self.expected_atlas_arm.steps, expected_steps)
            and self.expected_atlas_arm.verifies(left, right)
            and any(
                _exact(self.expected_atlas_arm, arm) for arm in search.arms
            )
            and self.exact_arm_count == search.exact_arm_count
            and self.exact_cycle_count == search.exact_cycle_count
            and self.expected_atlas_arm_found is True
            and self.finite_panel_only is True
            and self.witness_digest == _sha256(self.canonical_payload)
        ))


_PENTAGON_PANEL_CACHE: dict[str, "FixedWork115PentagonPanel"] = {}


@dataclass(frozen=True)
class FixedWork115PentagonPanel:
    atlas_digest: str
    witnesses: tuple[FixedWork115PentagonWitness, ...]
    facet_indices: tuple[int, ...]
    exact_arm_counts: tuple[int, ...]
    exact_cycle_counts: tuple[int, ...]
    unique_cycle_facet_indices: tuple[int, ...]
    multiple_cycle_facet_indices: tuple[int, ...]
    all_six_expected_atlas_arms_found: bool
    all_six_have_multiple_exact_arms: bool
    finite_panel_is_universal: bool
    occurrence_complete_for_arbitrary_sources: bool
    panel_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work122-fixed-Work115-pentagon-panel-v2",
            self.atlas_digest,
            tuple(row.witness_digest for row in self.witnesses),
            self.facet_indices,
            self.exact_arm_counts,
            self.exact_cycle_counts,
            self.unique_cycle_facet_indices,
            self.multiple_cycle_facet_indices,
            self.all_six_expected_atlas_arms_found,
            self.all_six_have_multiple_exact_arms,
            self.finite_panel_is_universal,
            self.occurrence_complete_for_arbitrary_sources,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not FixedWork115PentagonPanel
            or not _is_sha256(self.panel_digest)
            or type(self.facet_indices) is not tuple
            or any(type(value) is not int for value in self.facet_indices)
            or type(self.exact_arm_counts) is not tuple
            or any(type(value) is not int for value in self.exact_arm_counts)
            or type(self.exact_cycle_counts) is not tuple
            or any(type(value) is not int for value in self.exact_cycle_counts)
            or type(self.unique_cycle_facet_indices) is not tuple
            or any(
                type(value) is not int
                for value in self.unique_cycle_facet_indices
            )
            or type(self.multiple_cycle_facet_indices) is not tuple
            or any(
                type(value) is not int
                for value in self.multiple_cycle_facet_indices
            )
        ):
            return False
        cached = _PENTAGON_PANEL_CACHE.get(self.panel_digest)
        if cached is not None:
            return _pins_verify() and (self is cached or _exact(self, cached))
        try:
            atlas = cc.build_contextual_z22_atlas()
        except (
            ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, TypeError, ValueError,
        ):
            return False
        return _fails_closed(lambda: (
            _pins_verify()
            and self.atlas_digest == atlas.atlas_digest
            and type(self.witnesses) is tuple
            and len(self.witnesses) == 6
            and all(row.verifies(atlas) for row in self.witnesses)
            and _exact(
                self.facet_indices,
                tuple(row.facet_index for row in self.witnesses),
            )
            and _exact(self.facet_indices, (0, 2, 3, 5, 6, 8))
            and _exact(
                self.exact_arm_counts,
                tuple(row.exact_arm_count for row in self.witnesses),
            )
            and _exact(self.exact_arm_counts, (8, 16, 8, 8, 8, 16))
            and _exact(
                self.exact_cycle_counts,
                tuple(row.exact_cycle_count for row in self.witnesses),
            )
            and _exact(self.exact_cycle_counts, (1, 2, 1, 1, 1, 2))
            and _exact(self.unique_cycle_facet_indices, (0, 3, 5, 6))
            and _exact(
                self.unique_cycle_facet_indices,
                tuple(
                    row.facet_index for row in self.witnesses
                    if row.pair_certificate.classification
                        is Z22PairClass.SHARED_TRIANGLE_UNIQUE_FIVE_CYCLE
                ),
            )
            and _exact(self.multiple_cycle_facet_indices, (2, 8))
            and _exact(
                self.multiple_cycle_facet_indices,
                tuple(
                    row.facet_index for row in self.witnesses
                    if row.pair_certificate.classification
                        is Z22PairClass.SHARED_TRIANGLE_MULTIPLE_FIVE_CYCLES
                ),
            )
            and self.all_six_expected_atlas_arms_found is True
            and self.all_six_have_multiple_exact_arms is True
            and self.finite_panel_is_universal is False
            and self.occurrence_complete_for_arbitrary_sources is False
            and self.panel_digest == _sha256(self.canonical_payload)
        ))


@lru_cache(maxsize=1)
def build_fixed_work115_pentagon_panel() -> FixedWork115PentagonPanel:
    atlas = cc.build_contextual_z22_atlas()
    boundaries, _, pentagons = cc.build_contextual_fillers(atlas)
    filler_by_index = {row.facet_index: row for row in pentagons}
    witnesses: list[FixedWork115PentagonWitness] = []
    for boundary in boundaries:
        if boundary.length != 5:
            continue
        left, right, expected_steps = _fixed_pentagon_branches_and_arm(
            atlas, boundary
        )
        pair = classify_z22_pair(left, right)
        search = pair.five_cycle_search
        if search is None:
            raise AssertionError("a fixed pentagon did not launch its search")
        matches = tuple(
            arm for arm in search.arms if _exact(arm.steps, expected_steps)
        )
        if len(matches) != 1:
            raise AssertionError(
                "the fixed atlas arm was not retained exactly once"
            )
        provisional = FixedWork115PentagonWitness(
            boundary.facet_index,
            boundary,
            filler_by_index[boundary.facet_index],
            left,
            right,
            matches[0],
            pair,
            search.exact_arm_count,
            search.exact_cycle_count,
            True,
            True,
            "",
        )
        witness = replace(
            provisional,
            witness_digest=_sha256(provisional.canonical_payload),
        )
        if not witness.verifies(atlas):
            raise AssertionError("a fixed Work115 pentagon failed detection")
        witnesses.append(witness)
    witness_tuple = tuple(witnesses)
    provisional_panel = FixedWork115PentagonPanel(
        atlas.atlas_digest,
        witness_tuple,
        tuple(row.facet_index for row in witness_tuple),
        tuple(row.exact_arm_count for row in witness_tuple),
        tuple(row.exact_cycle_count for row in witness_tuple),
        tuple(
            row.facet_index for row in witness_tuple
            if row.pair_certificate.classification
                is Z22PairClass.SHARED_TRIANGLE_UNIQUE_FIVE_CYCLE
        ),
        tuple(
            row.facet_index for row in witness_tuple
            if row.pair_certificate.classification
                is Z22PairClass.SHARED_TRIANGLE_MULTIPLE_FIVE_CYCLES
        ),
        True,
        True,
        False,
        False,
        "",
    )
    result = replace(
        provisional_panel,
        panel_digest=_sha256(provisional_panel.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the fixed Work115 pentagon panel failed replay")
    _PENTAGON_PANEL_CACHE[result.panel_digest] = result
    return result


_ATLAS_CACHE: dict[str, "FixedWork115AtlasSeam"] = {}


@dataclass(frozen=True)
class FixedWork115AtlasSeam:
    atlas: cc.ContextualZ22Atlas
    boundaries: tuple[cc.ContextualFacetBoundary, ...]
    squares: tuple[cc.ContextualSquareFiller, ...]
    pentagons: tuple[cc.ContextualPentagonFiller, ...]
    diagonals: tuple[tuple[int, int], ...]
    clusters: tuple[tuple[tuple[int, int], ...], ...]
    undirected_edges: tuple[tuple[int, int], ...]
    facets: tuple[tuple[int, ...], ...]
    facet_lengths: tuple[int, ...]
    object_count: int
    directed_arrow_count: int
    square_count: int
    pentagon_count: int
    complete_for_fixed_reverse_collared_hexagon: bool
    occurrence_complete_for_arbitrary_sources: bool
    arbitrary_carrier_complete: bool
    finite_panel_is_universal: bool
    seam_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work122-fixed-Work115-atlas-seam-v1",
            self.atlas.atlas_digest,
            tuple(row.boundary_digest for row in self.boundaries),
            tuple(row.filler_digest for row in self.squares),
            tuple(row.filler_digest for row in self.pentagons),
            self.diagonals,
            self.clusters,
            self.undirected_edges,
            self.facets,
            self.facet_lengths,
            self.object_count,
            self.directed_arrow_count,
            self.square_count,
            self.pentagon_count,
            self.complete_for_fixed_reverse_collared_hexagon,
            self.occurrence_complete_for_arbitrary_sources,
            self.arbitrary_carrier_complete,
            self.finite_panel_is_universal,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not FixedWork115AtlasSeam
            or not _is_sha256(self.seam_digest)
            or type(self.facet_lengths) is not tuple
            or any(type(value) is not int for value in self.facet_lengths)
            or type(self.object_count) is not int
            or type(self.directed_arrow_count) is not int
            or type(self.square_count) is not int
            or type(self.pentagon_count) is not int
        ):
            return False
        cached = _ATLAS_CACHE.get(self.seam_digest)
        if cached is not None:
            return _pins_verify() and (self is cached or _exact(self, cached))
        try:
            cellular = ag.build_cellular_data()
            atlas = cc.build_contextual_z22_atlas()
            boundaries, squares, pentagons = cc.build_contextual_fillers(atlas)
        except (
            ArithmeticError,
            AssertionError,
            AttributeError,
            IndexError,
            KeyError,
            TypeError,
            ValueError,
        ):
            return False
        return _fails_closed(lambda: (
            _pins_verify()
            and self.atlas.verifies()
            and _exact(self.atlas, atlas)
            and _exact(self.boundaries, boundaries)
            and _exact(self.squares, squares)
            and _exact(self.pentagons, pentagons)
            and _exact(self.diagonals, cellular.diagonals)
            and _exact(self.clusters, cellular.clusters)
            and _exact(self.undirected_edges, cellular.edges)
            and _exact(self.facets, cellular.facets)
            and _exact(
                self.facet_lengths,
                tuple(len(row) for row in cellular.facets),
            )
            and _exact(
                self.facet_lengths,
                (5, 4, 5, 5, 4, 5, 5, 4, 5),
            )
            and self.object_count == len(self.clusters) == 14
            and len(self.undirected_edges) == 21
            and self.directed_arrow_count == len(self.atlas.arrows) == 42
            and self.square_count == len(self.squares) == 3
            and self.pentagon_count == len(self.pentagons) == 6
            and all(row.step.verifies() for row in self.atlas.arrows)
            and self.complete_for_fixed_reverse_collared_hexagon is True
            and self.occurrence_complete_for_arbitrary_sources is False
            and self.arbitrary_carrier_complete is False
            and self.finite_panel_is_universal is False
            and self.seam_digest == _sha256(self.canonical_payload)
        ))


@lru_cache(maxsize=1)
def build_fixed_work115_atlas_seam() -> FixedWork115AtlasSeam:
    cellular = ag.build_cellular_data()
    atlas = cc.build_contextual_z22_atlas()
    boundaries, squares, pentagons = cc.build_contextual_fillers(atlas)
    provisional = FixedWork115AtlasSeam(
        atlas,
        boundaries,
        squares,
        pentagons,
        cellular.diagonals,
        cellular.clusters,
        cellular.edges,
        cellular.facets,
        tuple(len(row) for row in cellular.facets),
        len(cellular.clusters),
        len(atlas.arrows),
        len(squares),
        len(pentagons),
        True,
        False,
        False,
        False,
        "",
    )
    result = replace(
        provisional, seam_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the fixed Work115 atlas seam failed replay")
    _ATLAS_CACHE[result.seam_digest] = result
    return result


_REPORT_CACHE: dict[str, "Work122Z22InteractionReport"] = {}


@dataclass(frozen=True)
class Work122Z22InteractionReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    work121_phase2_path: str
    work121_phase2_sha256: str
    taxonomy: tuple[Z22PairClass, ...]
    counterexamples: Z22CounterexampleSuite
    fixed_pentagons: FixedWork115PentagonPanel
    fixed_atlas: FixedWork115AtlasSeam
    public_occurrence_enumerator_constructed: bool
    exact_pair_classifier_constructed: bool
    bounded_five_cycle_search_constructed: bool
    coarse_intersection_partition_exhaustive: bool
    overlap_cardinality_determines_interaction: bool
    fixed_work115_pentagons_detected: bool
    fixed_atlas_complete: bool
    finite_panels_are_universal: bool
    arbitrary_carriers_covered: bool
    global_square_pentagon_schemas_constructed: bool
    work121_phase2_integrated: bool
    concrete_lean_atlas_adapter_constructed: bool
    report_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work122-Z22-interaction-report-v2",
            self.identifier,
            self.source_pins,
            self.work121_phase2_path,
            self.work121_phase2_sha256,
            tuple(row.value for row in self.taxonomy),
            self.counterexamples.suite_digest,
            self.fixed_pentagons.panel_digest,
            self.fixed_atlas.seam_digest,
            self.public_occurrence_enumerator_constructed,
            self.exact_pair_classifier_constructed,
            self.bounded_five_cycle_search_constructed,
            self.coarse_intersection_partition_exhaustive,
            self.overlap_cardinality_determines_interaction,
            self.fixed_work115_pentagons_detected,
            self.fixed_atlas_complete,
            self.finite_panels_are_universal,
            self.arbitrary_carriers_covered,
            self.global_square_pentagon_schemas_constructed,
            self.work121_phase2_integrated,
            self.concrete_lean_atlas_adapter_constructed,
        )

    def verifies(self) -> bool:
        if (
            type(self) is not Work122Z22InteractionReport
            or not _is_sha256(self.report_digest)
        ):
            return False
        cached = _REPORT_CACHE.get(self.report_digest)
        if cached is not None:
            return _pins_verify() and (self is cached or _exact(self, cached))
        return _fails_closed(lambda: (
            _pins_verify()
            and self.identifier == Z22_INTERACTION_ATLAS_IDENTIFIER
            and _exact(self.source_pins, FROZEN_SOURCE_PINS)
            and self.work121_phase2_path
                == WORK121_PHASE2_INTEGRATION_PATH
            and self.work121_phase2_sha256
                == WORK121_PHASE2_INTEGRATION_SHA256
            and _is_sha256(self.work121_phase2_sha256)
            and (
                self.work121_phase2_path,
                self.work121_phase2_sha256,
            ) in self.source_pins
            and (
                WORK122_LEAN_SOURCE_PATH,
                WORK122_LEAN_SOURCE_SHA256,
            ) in self.source_pins
            and _exact(self.taxonomy, tuple(Z22PairClass))
            and self.counterexamples.verifies()
            and self.fixed_pentagons.verifies()
            and self.fixed_atlas.verifies()
            and self.public_occurrence_enumerator_constructed is True
            and self.exact_pair_classifier_constructed is True
            and self.bounded_five_cycle_search_constructed is True
            and self.coarse_intersection_partition_exhaustive is True
            and self.overlap_cardinality_determines_interaction is False
            and self.fixed_work115_pentagons_detected is True
            and self.fixed_pentagons.atlas_digest
                == self.fixed_atlas.atlas.atlas_digest
            and self.fixed_atlas_complete is True
            and self.finite_panels_are_universal is False
            and self.arbitrary_carriers_covered is False
            and self.global_square_pentagon_schemas_constructed is False
            and self.work121_phase2_integrated is True
            and self.concrete_lean_atlas_adapter_constructed is True
            and self.report_digest == _sha256(self.canonical_payload)
        ))


@lru_cache(maxsize=1)
def build_z22_interaction_report() -> Work122Z22InteractionReport:
    counterexamples = build_z22_counterexample_suite()
    fixed_pentagons = build_fixed_work115_pentagon_panel()
    fixed_atlas = build_fixed_work115_atlas_seam()
    provisional = Work122Z22InteractionReport(
        Z22_INTERACTION_ATLAS_IDENTIFIER,
        FROZEN_SOURCE_PINS,
        WORK121_PHASE2_INTEGRATION_PATH,
        WORK121_PHASE2_INTEGRATION_SHA256,
        tuple(Z22PairClass),
        counterexamples,
        fixed_pentagons,
        fixed_atlas,
        True,
        True,
        True,
        True,
        False,
        True,
        True,
        False,
        False,
        False,
        True,
        True,
        "",
    )
    result = replace(
        provisional, report_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the Work122 Z22 interaction report failed replay")
    _REPORT_CACHE[result.report_digest] = result
    return result
