"""Occurrence normalization and the frozen Work-86 geometric obstruction.

Work 85 leaves no horizontal geometric generator: its final presentation is
literally ``M_total = M_v``.  This module therefore separates two statements
which would otherwise be easy to conflate.

At the algebraic occurrence level, adjacent factor swaps, adjacent occurrence
swaps, and opposite-pair birth/death give a complete coefficientwise normal
form.  The construction below returns the complete rewrite transcript; a
SymPy equality is never accepted as a substitute for that transcript.

At the geometric level the proposed universal reduction
``B ~ G(U(B))`` is false for the frozen Work-85 presentation.  Four vertical
Pachner schemas leave the semantic boundary literal, while the two equations
in ``E_geom`` are label-preserving oriented reindexings.  Hence the semantic
constant-incidence profile is invariant.  An all-zero labelled tetrahedral
sphere and ``G(())`` have the same ``U`` and ``Phi`` but profiles ``(12,0,0)``
and ``(6,6,0)``.  The exact pair is serialized here as Work 87 input.

The negative result is only about the frozen Work-85 ``M_total``.  It does not
rule out a revised finite presentation with genuine collar generators, and
the positive occurrence theorem is not promoted to geometric connectivity.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
import hashlib
import json
import sympy as sp

from . import arithmetic_macroball as am
from . import boundary_fibration as bf
from . import geometric_polygraph as gp
from . import kernel_gadgets as kg
from .proof_recognition import MacroballSnapshot


__all__ = [
    "FROZEN_WORK85_TOTAL_DIGEST",
    "FROZEN_WORK84_CANDIDATE_DIGEST",
    "OccurrenceRuleKind",
    "OrderedSignedOccurrence",
    "OccurrenceWord",
    "OccurrenceCoefficientTable",
    "OccurrenceStep",
    "OccurrencePath",
    "OccurrenceNormalFormCertificate",
    "OccurrenceConnectivityCertificate",
    "OccurrenceSeparationCertificate",
    "OccurrenceConnectivityClassification",
    "SemanticBoundaryInvariant",
    "MacroballShape",
    "FrozenWork85Census",
    "FrozenTotalInvariantTheorem",
    "NormalizationObligationKind",
    "ObligationDisposition",
    "NormalizationObstructionCertificate",
    "CancellationFamilyMember",
    "CancellationFamilyCertificate",
    "SameFibreReduction",
    "GeometricNormalizationProbe",
    "occurrence_word",
    "normalize_occurrences",
    "connect_equal_collections",
    "classify_occurrence_connectivity",
    "semantic_boundary_invariant",
    "macroball_shape",
    "all_zero_tetra_macroball",
    "frozen_total_invariant_theorem",
    "minimal_empty_occurrence_obstruction",
    "cancellation_family",
    "same_fibre_reduction",
    "build_geometric_normalization_probe",
]


FROZEN_WORK85_TOTAL_DIGEST = (
    "9c038e4f46702668735c22832a17e3d56844d2ab2ae570e46077dc1cd105eac8"
)
FROZEN_WORK84_CANDIDATE_DIGEST = (
    "3d303ba9ac4120c63d3aed3f9f33902147dbda2c834a55d0c96ac872e965f481"
)
FROZEN_HORIZONTAL_DIGEST = (
    "321c8f59cce8f0b7821d79a3f61868e813235aea83efc069c7d9b4bcc7d95b5d"
)
FROZEN_VERTICAL_IDS = (
    "Mv/v1/dim3/1->4/interior/literal-tau/inert",
    "Mv/v1/dim3/4->1/interior/literal-tau/inert",
    "Mv/v1/dim3/2->3/interior/literal-tau/inert",
    "Mv/v1/dim3/3->2/interior/literal-tau/inert",
)
FROZEN_STRUCTURAL_IDS = (
    "struct.orientation-preserving-reindex.forward",
    "struct.orientation-preserving-reindex.reverse",
)


def _sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _exact_nonnegative(value: object, noun: str) -> int:
    if type(value) is not int or value < 0:
        raise TypeError(f"{noun} must be one exact nonnegative integer")
    return value


def _occurrence_token(value: "OrderedSignedOccurrence") -> tuple[int, tuple[int, ...]]:
    return value.sign, value.atoms


class OccurrenceRuleKind(str, Enum):
    ADJACENT_FACTOR_SWAP = "adjacent-factor-swap"
    ADJACENT_OCCURRENCE_SWAP = "adjacent-occurrence-swap"
    OPPOSITE_PAIR_CANCELLATION = "opposite-pair-cancellation"
    OPPOSITE_PAIR_BIRTH = "opposite-pair-birth"


@dataclass(frozen=True, order=True)
class OrderedSignedOccurrence:
    """A signed monomial occurrence before commutative factor sorting."""

    sign: int
    atoms: tuple[int, ...] = ()

    def __post_init__(self) -> None:
        if type(self.sign) is not int or self.sign not in (-1, 1):
            raise ValueError("an ordered occurrence sign is the exact integer -1 or 1")
        if type(self.atoms) is not tuple or any(
            type(atom) is not int or atom < 0 for atom in self.atoms
        ):
            raise TypeError("ordered occurrence atoms are exact nonnegative codes")

    @classmethod
    def from_signed(cls, occurrence: am.SignedOccurrence) -> "OrderedSignedOccurrence":
        if type(occurrence) is not am.SignedOccurrence:
            raise TypeError("conversion needs one exact Work-80 SignedOccurrence")
        return cls(occurrence.sign, occurrence.atoms)

    def sorted_factors(self) -> "OrderedSignedOccurrence":
        return OrderedSignedOccurrence(self.sign, tuple(sorted(self.atoms)))

    def polynomial(self) -> sp.Expr:
        product: sp.Expr = sp.Integer(self.sign)
        for atom in self.atoms:
            product *= am.AtomicLabel.atom(atom).polynomial()
        return sp.expand(product)


@dataclass(frozen=True)
class OccurrenceWord:
    occurrences: tuple[OrderedSignedOccurrence, ...]

    def __post_init__(self) -> None:
        if type(self.occurrences) is not tuple or any(
            type(item) is not OrderedSignedOccurrence for item in self.occurrences
        ):
            raise TypeError("an occurrence word is an immutable ordered occurrence tuple")

    @classmethod
    def from_signed(
        cls, occurrences: tuple[am.SignedOccurrence, ...]
    ) -> "OccurrenceWord":
        if type(occurrences) is not tuple or any(
            type(item) is not am.SignedOccurrence for item in occurrences
        ):
            raise TypeError("signed occurrence conversion needs one exact tuple")
        return cls(tuple(OrderedSignedOccurrence.from_signed(item) for item in occurrences))

    def polynomial(self) -> sp.Expr:
        return sp.expand(sum(
            (item.polynomial() for item in self.occurrences), sp.Integer(0)
        ))

    @property
    def coefficient_table(self) -> "OccurrenceCoefficientTable":
        return OccurrenceCoefficientTable.from_word(self)


def occurrence_word(
    occurrences: OccurrenceWord
    | tuple[OrderedSignedOccurrence, ...]
    | tuple[am.SignedOccurrence, ...],
) -> OccurrenceWord:
    if type(occurrences) is OccurrenceWord:
        return occurrences
    if type(occurrences) is not tuple:
        raise TypeError("occurrence syntax must be one exact immutable tuple")
    if all(type(item) is OrderedSignedOccurrence for item in occurrences):
        return OccurrenceWord(occurrences)
    if all(type(item) is am.SignedOccurrence for item in occurrences):
        return OccurrenceWord.from_signed(occurrences)
    raise TypeError("occurrence tuples cannot mix ordered and Work-80 occurrences")


@dataclass(frozen=True)
class OccurrenceCoefficientTable:
    """Exact nonzero coefficient table keyed by sorted atom multisets."""

    entries: tuple[tuple[tuple[int, ...], int], ...]

    def __post_init__(self) -> None:
        if type(self.entries) is not tuple or any(
            type(row) is not tuple
            or len(row) != 2
            or type(row[0]) is not tuple
            or any(type(atom) is not int or atom < 0 for atom in row[0])
            or tuple(sorted(row[0])) != row[0]
            or type(row[1]) is not int
            or row[1] == 0
            for row in self.entries
        ):
            raise TypeError("coefficient entries are sorted monomial/exact-nonzero pairs")
        if tuple(sorted(self.entries)) != self.entries:
            raise ValueError("coefficient entries must be in canonical monomial order")
        if len({row[0] for row in self.entries}) != len(self.entries):
            raise ValueError("a coefficient table contains each monomial once")

    @classmethod
    def from_word(cls, word: OccurrenceWord) -> "OccurrenceCoefficientTable":
        if type(word) is not OccurrenceWord:
            raise TypeError("coefficient collection needs one OccurrenceWord")
        counts: Counter[tuple[int, ...]] = Counter()
        for occurrence in word.occurrences:
            counts[tuple(sorted(occurrence.atoms))] += occurrence.sign
        return cls(tuple(sorted(
            (monomial, coefficient)
            for monomial, coefficient in counts.items()
            if coefficient != 0
        )))

    def normal_word(self) -> OccurrenceWord:
        out: list[OrderedSignedOccurrence] = []
        for atoms, coefficient in self.entries:
            sign = 1 if coefficient > 0 else -1
            out.extend(OrderedSignedOccurrence(sign, atoms) for _ in range(abs(coefficient)))
        return OccurrenceWord(tuple(out))

    def polynomial(self) -> sp.Expr:
        return self.normal_word().polynomial()


def _valid_occurrence_word(value: object) -> bool:
    return (
        type(value) is OccurrenceWord
        and type(value.occurrences) is tuple
        and all(
            type(item) is OrderedSignedOccurrence
            and type(item.sign) is int
            and item.sign in (-1, 1)
            and type(item.atoms) is tuple
            and all(type(atom) is int and atom >= 0 for atom in item.atoms)
            for item in value.occurrences
        )
    )


def _valid_coefficient_table(value: object) -> bool:
    if type(value) is not OccurrenceCoefficientTable or type(value.entries) is not tuple:
        return False
    try:
        return OccurrenceCoefficientTable(value.entries) == value
    except (TypeError, ValueError):
        return False


@dataclass(frozen=True)
class OccurrenceStep:
    kind: OccurrenceRuleKind
    source: OccurrenceWord
    target: OccurrenceWord
    word_index: int
    factor_index: int | None = None

    def __post_init__(self) -> None:
        if type(self.kind) is not OccurrenceRuleKind:
            raise TypeError("occurrence steps use one declared finite schema")
        if type(self.source) is not OccurrenceWord or type(self.target) is not OccurrenceWord:
            raise TypeError("occurrence step endpoints are exact words")
        _exact_nonnegative(self.word_index, "occurrence-step word index")
        if self.factor_index is not None:
            _exact_nonnegative(self.factor_index, "occurrence-step factor index")

    def verifies(self) -> bool:
        if (
            type(self.kind) is not OccurrenceRuleKind
            or not _valid_occurrence_word(self.source)
            or not _valid_occurrence_word(self.target)
            or type(self.word_index) is not int
            or self.word_index < 0
            or (
                self.factor_index is not None
                and (type(self.factor_index) is not int or self.factor_index < 0)
            )
        ):
            return False
        source = self.source.occurrences
        target = self.target.occurrences
        index = self.word_index
        if self.kind is OccurrenceRuleKind.ADJACENT_FACTOR_SWAP:
            if self.factor_index is None or index >= len(source) or len(target) != len(source):
                return False
            factor = self.factor_index
            old = source[index]
            if factor + 1 >= len(old.atoms) or old.atoms[factor] == old.atoms[factor + 1]:
                return False
            atoms = list(old.atoms)
            atoms[factor], atoms[factor + 1] = atoms[factor + 1], atoms[factor]
            expected = source[:index] + (
                OrderedSignedOccurrence(old.sign, tuple(atoms)),
            ) + source[index + 1 :]
            return target == expected
        if self.kind is OccurrenceRuleKind.ADJACENT_OCCURRENCE_SWAP:
            if self.factor_index is not None or index + 1 >= len(source) or len(target) != len(source):
                return False
            if source[index] == source[index + 1]:
                return False
            expected = source[:index] + (source[index + 1], source[index]) + source[index + 2 :]
            return target == expected
        if self.kind is OccurrenceRuleKind.OPPOSITE_PAIR_CANCELLATION:
            if self.factor_index is not None or index + 1 >= len(source):
                return False
            left, right = source[index : index + 2]
            if left.atoms != right.atoms or left.sign != -right.sign:
                return False
            return target == source[:index] + source[index + 2 :]
        if self.kind is OccurrenceRuleKind.OPPOSITE_PAIR_BIRTH:
            if self.factor_index is not None or index > len(source) or len(target) != len(source) + 2:
                return False
            left, right = target[index : index + 2]
            return (
                left.atoms == right.atoms
                and left.sign == -right.sign
                and source == target[:index] + target[index + 2 :]
            )
        return False

    def reversed(self) -> "OccurrenceStep":
        kind = self.kind
        if kind is OccurrenceRuleKind.OPPOSITE_PAIR_CANCELLATION:
            kind = OccurrenceRuleKind.OPPOSITE_PAIR_BIRTH
        elif kind is OccurrenceRuleKind.OPPOSITE_PAIR_BIRTH:
            kind = OccurrenceRuleKind.OPPOSITE_PAIR_CANCELLATION
        result = OccurrenceStep(
            kind, self.target, self.source, self.word_index, self.factor_index
        )
        if not result.verifies():
            raise AssertionError("a declared occurrence rewrite lacked its literal inverse")
        return result


@dataclass(frozen=True)
class OccurrencePath:
    source: OccurrenceWord
    target: OccurrenceWord
    steps: tuple[OccurrenceStep, ...]

    def __post_init__(self) -> None:
        if type(self.source) is not OccurrenceWord or type(self.target) is not OccurrenceWord:
            raise TypeError("occurrence paths retain exact word endpoints")
        if type(self.steps) is not tuple or any(type(step) is not OccurrenceStep for step in self.steps):
            raise TypeError("occurrence paths retain an immutable typed step tuple")

    def verifies(self) -> bool:
        if (
            not _valid_occurrence_word(self.source)
            or not _valid_occurrence_word(self.target)
            or type(self.steps) is not tuple
            or any(type(step) is not OccurrenceStep for step in self.steps)
        ):
            return False
        cursor = self.source
        table = self.source.coefficient_table
        for step in self.steps:
            if (
                step.source != cursor
                or not step.verifies()
                or step.source.coefficient_table != table
                or step.target.coefficient_table != table
            ):
                return False
            cursor = step.target
        return cursor == self.target and self.target.coefficient_table == table

    def reversed(self) -> "OccurrencePath":
        result = OccurrencePath(
            self.target,
            self.source,
            tuple(step.reversed() for step in reversed(self.steps)),
        )
        if not result.verifies():
            raise AssertionError("reversing an occurrence path failed exact replay")
        return result


@dataclass(frozen=True)
class OccurrenceNormalFormCertificate:
    source: OccurrenceWord
    coefficient_table: OccurrenceCoefficientTable
    normal_form: OccurrenceWord
    path: OccurrencePath

    def verifies(self) -> bool:
        return (
            _valid_occurrence_word(self.source)
            and _valid_coefficient_table(self.coefficient_table)
            and _valid_occurrence_word(self.normal_form)
            and type(self.path) is OccurrencePath
            and self.coefficient_table == OccurrenceCoefficientTable.from_word(self.source)
            and self.normal_form == self.coefficient_table.normal_word()
            and self.normal_form.coefficient_table == self.coefficient_table
            and self.path.source == self.source
            and self.path.target == self.normal_form
            and self.path.verifies()
            and sp.expand(self.source.polynomial() - self.coefficient_table.polynomial()) == 0
        )


def _factor_sort_steps(word: OccurrenceWord) -> tuple[OccurrenceWord, list[OccurrenceStep]]:
    cursor = word
    steps: list[OccurrenceStep] = []
    for word_index in range(len(cursor.occurrences)):
        changed = True
        while changed:
            changed = False
            atoms = cursor.occurrences[word_index].atoms
            for factor_index in range(max(0, len(atoms) - 1)):
                if atoms[factor_index] > atoms[factor_index + 1]:
                    mutable = list(atoms)
                    mutable[factor_index], mutable[factor_index + 1] = (
                        mutable[factor_index + 1], mutable[factor_index]
                    )
                    old = cursor.occurrences[word_index]
                    target = OccurrenceWord(
                        cursor.occurrences[:word_index]
                        + (OrderedSignedOccurrence(old.sign, tuple(mutable)),)
                        + cursor.occurrences[word_index + 1 :]
                    )
                    step = OccurrenceStep(
                        OccurrenceRuleKind.ADJACENT_FACTOR_SWAP,
                        cursor,
                        target,
                        word_index,
                        factor_index,
                    )
                    steps.append(step)
                    cursor = target
                    changed = True
                    break
    return cursor, steps


def _occurrence_sort_steps(word: OccurrenceWord) -> tuple[OccurrenceWord, list[OccurrenceStep]]:
    cursor = word
    steps: list[OccurrenceStep] = []
    changed = True
    while changed:
        changed = False
        values = cursor.occurrences
        for index in range(max(0, len(values) - 1)):
            left_key = (values[index].atoms, values[index].sign)
            right_key = (values[index + 1].atoms, values[index + 1].sign)
            if left_key > right_key:
                target = OccurrenceWord(
                    values[:index] + (values[index + 1], values[index]) + values[index + 2 :]
                )
                step = OccurrenceStep(
                    OccurrenceRuleKind.ADJACENT_OCCURRENCE_SWAP,
                    cursor,
                    target,
                    index,
                )
                steps.append(step)
                cursor = target
                changed = True
                break
    return cursor, steps


def _cancellation_steps(word: OccurrenceWord) -> tuple[OccurrenceWord, list[OccurrenceStep]]:
    cursor = word
    steps: list[OccurrenceStep] = []
    changed = True
    while changed:
        changed = False
        values = cursor.occurrences
        for index in range(max(0, len(values) - 1)):
            left, right = values[index : index + 2]
            if left.atoms == right.atoms and left.sign == -right.sign:
                target = OccurrenceWord(values[:index] + values[index + 2 :])
                step = OccurrenceStep(
                    OccurrenceRuleKind.OPPOSITE_PAIR_CANCELLATION,
                    cursor,
                    target,
                    index,
                )
                steps.append(step)
                cursor = target
                changed = True
                break
    return cursor, steps


def normalize_occurrences(
    occurrences: OccurrenceWord
    | tuple[OrderedSignedOccurrence, ...]
    | tuple[am.SignedOccurrence, ...],
) -> OccurrenceNormalFormCertificate:
    source = occurrence_word(occurrences)
    cursor, factor_steps = _factor_sort_steps(source)
    cursor, occurrence_steps = _occurrence_sort_steps(cursor)
    cursor, cancellation_steps = _cancellation_steps(cursor)
    table = source.coefficient_table
    if cursor != table.normal_word():
        raise AssertionError("finite occurrence schemas did not reach coefficient normal form")
    path = OccurrencePath(
        source, cursor, tuple(factor_steps + occurrence_steps + cancellation_steps)
    )
    result = OccurrenceNormalFormCertificate(source, table, cursor, path)
    if not result.verifies():
        raise AssertionError("occurrence normalization transcript failed replay")
    return result


@dataclass(frozen=True)
class OccurrenceConnectivityCertificate:
    left: OccurrenceWord
    right: OccurrenceWord
    coefficient_table: OccurrenceCoefficientTable
    left_normalization: OccurrenceNormalFormCertificate
    right_normalization: OccurrenceNormalFormCertificate
    connecting_path: OccurrencePath

    def verifies(self) -> bool:
        return (
            _valid_occurrence_word(self.left)
            and _valid_occurrence_word(self.right)
            and _valid_coefficient_table(self.coefficient_table)
            and type(self.left_normalization) is OccurrenceNormalFormCertificate
            and type(self.right_normalization) is OccurrenceNormalFormCertificate
            and type(self.connecting_path) is OccurrencePath
            and self.left_normalization.verifies()
            and self.right_normalization.verifies()
            and self.left_normalization.source == self.left
            and self.right_normalization.source == self.right
            and self.left_normalization.coefficient_table
            == self.right_normalization.coefficient_table
            == self.coefficient_table
            and self.left_normalization.normal_form == self.right_normalization.normal_form
            and self.connecting_path.source == self.left
            and self.connecting_path.target == self.right
            and self.connecting_path.verifies()
        )


@dataclass(frozen=True)
class OccurrenceSeparationCertificate:
    left: OccurrenceWord
    right: OccurrenceWord
    left_table: OccurrenceCoefficientTable
    right_table: OccurrenceCoefficientTable
    invariant_statement: str = (
        "every declared occurrence step preserves the exact coefficient table"
    )

    def verifies(self) -> bool:
        return (
            _valid_occurrence_word(self.left)
            and _valid_occurrence_word(self.right)
            and _valid_coefficient_table(self.left_table)
            and _valid_coefficient_table(self.right_table)
            and type(self.invariant_statement) is str
            and self.left_table == self.left.coefficient_table
            and self.right_table == self.right.coefficient_table
            and self.left_table != self.right_table
            and self.invariant_statement
            == "every declared occurrence step preserves the exact coefficient table"
        )


def connect_equal_collections(
    left: OccurrenceWord
    | tuple[OrderedSignedOccurrence, ...]
    | tuple[am.SignedOccurrence, ...],
    right: OccurrenceWord
    | tuple[OrderedSignedOccurrence, ...]
    | tuple[am.SignedOccurrence, ...],
) -> OccurrenceConnectivityCertificate:
    left_nf = normalize_occurrences(left)
    right_nf = normalize_occurrences(right)
    if left_nf.coefficient_table != right_nf.coefficient_table:
        raise ValueError("unequal coefficient tables cannot be connected by occurrence rules")
    reverse_right = right_nf.path.reversed()
    path = OccurrencePath(
        left_nf.source,
        right_nf.source,
        left_nf.path.steps + reverse_right.steps,
    )
    result = OccurrenceConnectivityCertificate(
        left_nf.source,
        right_nf.source,
        left_nf.coefficient_table,
        left_nf,
        right_nf,
        path,
    )
    if not result.verifies():
        raise AssertionError("equal coefficient tables failed constructive connectivity")
    return result


@dataclass(frozen=True)
class OccurrenceConnectivityClassification:
    left: OccurrenceWord
    right: OccurrenceWord
    connected: bool
    connection: OccurrenceConnectivityCertificate | None
    separation: OccurrenceSeparationCertificate | None

    def __post_init__(self) -> None:
        if type(self.connected) is not bool:
            raise TypeError("occurrence connectivity decisions are exact Booleans")

    def verifies(self) -> bool:
        if (
            not _valid_occurrence_word(self.left)
            or not _valid_occurrence_word(self.right)
            or type(self.connected) is not bool
            or (
                self.connection is not None
                and type(self.connection) is not OccurrenceConnectivityCertificate
            )
            or (
                self.separation is not None
                and type(self.separation) is not OccurrenceSeparationCertificate
            )
        ):
            return False
        tables_equal = self.left.coefficient_table == self.right.coefficient_table
        if tables_equal:
            return (
                self.connected
                and type(self.connection) is OccurrenceConnectivityCertificate
                and self.connection.left == self.left
                and self.connection.right == self.right
                and self.connection.verifies()
                and self.separation is None
            )
        return (
            not self.connected
            and self.connection is None
            and type(self.separation) is OccurrenceSeparationCertificate
            and self.separation.left == self.left
            and self.separation.right == self.right
            and self.separation.verifies()
        )


def classify_occurrence_connectivity(
    left: OccurrenceWord
    | tuple[OrderedSignedOccurrence, ...]
    | tuple[am.SignedOccurrence, ...],
    right: OccurrenceWord
    | tuple[OrderedSignedOccurrence, ...]
    | tuple[am.SignedOccurrence, ...],
) -> OccurrenceConnectivityClassification:
    lhs, rhs = occurrence_word(left), occurrence_word(right)
    if lhs.coefficient_table == rhs.coefficient_table:
        result = OccurrenceConnectivityClassification(
            lhs, rhs, True, connect_equal_collections(lhs, rhs), None
        )
    else:
        result = OccurrenceConnectivityClassification(
            lhs,
            rhs,
            False,
            None,
            OccurrenceSeparationCertificate(
                lhs, rhs, lhs.coefficient_table, rhs.coefficient_table
            ),
        )
    if not result.verifies():
        raise AssertionError("occurrence connectivity classification failed replay")
    return result


@dataclass(frozen=True)
class SemanticBoundaryInvariant:
    """A label-sensitive oriented-cell invariant of a semantic sphere."""

    vertex_label_profile: tuple[tuple[str, int | None, int], ...]
    face_incidence_profile: tuple[tuple[str, int | None, int], ...]
    face_valences: tuple[int, ...]
    vertices: int
    edges: int
    faces: int

    @property
    def constant_incidence_profile(self) -> tuple[int, int, int]:
        lookup = {
            (kind, atom): count
            for kind, atom, count in self.face_incidence_profile
        }
        return (
            lookup.get((am.LabelKind.ZERO.value, None), 0),
            lookup.get((am.LabelKind.ONE.value, None), 0),
            lookup.get((am.LabelKind.NEG_ONE.value, None), 0),
        )

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.vertex_label_profile,
            self.face_incidence_profile,
            self.face_valences,
            self.vertices,
            self.edges,
            self.faces,
        )


def semantic_boundary_invariant(
    value: am.SemanticSphere | am.Macroball,
) -> SemanticBoundaryInvariant:
    if type(value) is am.Macroball:
        sphere = value.semantic
    elif type(value) is am.SemanticSphere:
        sphere = value
    else:
        raise TypeError("semantic invariants require one exact Work-80 sphere or macroball")
    labels = sphere.label_map
    vertices: Counter[tuple[str, int | None]] = Counter(
        (vertex.label.kind.value, vertex.label.atom_code) for vertex in sphere.vertices
    )
    incidences: Counter[tuple[str, int | None]] = Counter(
        (labels[identifier].kind.value, labels[identifier].atom_code)
        for face in sphere.faces
        for identifier in face.cycle
    )
    return SemanticBoundaryInvariant(
        tuple(sorted((kind, atom, count) for (kind, atom), count in vertices.items())),
        tuple(sorted((kind, atom, count) for (kind, atom), count in incidences.items())),
        tuple(sorted(len(face.cycle) for face in sphere.faces)),
        len(sphere.vertices),
        sphere.edge_count,
        len(sphere.faces),
    )


def _ground_face_incidence_profile(
    patch: gp.GroundSemanticPatch,
) -> tuple[tuple[str, int | None, int], ...]:
    """Derive the exact label incidences of one Work-84 ground patch."""

    if type(patch) is not gp.GroundSemanticPatch:
        raise TypeError("ground incidence profiles require one GroundSemanticPatch")
    labels = patch.label_map
    counts: Counter[tuple[str, int | None]] = Counter(
        (labels[vertex].kind.value, labels[vertex].atom_code)
        for face in patch.faces
        for vertex in face.cycle
    )
    return tuple(sorted(
        (kind, atom, count) for (kind, atom), count in counts.items()
    ))


def _valid_structural_incidence_payload(value: object) -> bool:
    if type(value) is not tuple:
        return False
    for row in value:
        if type(row) is not tuple or len(row) != 3 or type(row[0]) is not str:
            return False
        for profile in row[1:]:
            if type(profile) is not tuple:
                return False
            for item in profile:
                if (
                    type(item) is not tuple
                    or len(item) != 3
                    or type(item[0]) is not str
                    or (item[1] is not None and type(item[1]) is not int)
                    or type(item[2]) is not int
                    or item[2] < 0
                ):
                    return False
    return True


@dataclass(frozen=True)
class MacroballShape:
    vertices: int
    edges: int
    faces: int
    tau_triangles: int
    carrier_tetrahedra: int

    @property
    def canonical_payload(self) -> tuple[int, ...]:
        return (
            self.vertices,
            self.edges,
            self.faces,
            self.tau_triangles,
            self.carrier_tetrahedra,
        )


def macroball_shape(value: am.Macroball) -> MacroballShape:
    if type(value) is not am.Macroball:
        raise TypeError("macroball shape requires one exact Work-80 Macroball")
    return MacroballShape(
        len(value.semantic.vertices),
        value.semantic.edge_count,
        len(value.semantic.faces),
        len(am.tau(value.semantic).triangles),
        len(value.carrier.tetrahedra),
    )


@dataclass(frozen=True)
class FrozenWork85Census:
    candidate_count: int
    obstructed_count: int
    conditional_structural_count: int
    syntactic_reindexing_count: int
    orientation_refuted_count: int
    horizontal_generator_count: int
    vertical_schema_count: int

    def verifies(self) -> bool:
        if any(
            type(value) is not int or value < 0
            for value in (
                self.candidate_count,
                self.obstructed_count,
                self.conditional_structural_count,
                self.syntactic_reindexing_count,
                self.orientation_refuted_count,
                self.horizontal_generator_count,
                self.vertical_schema_count,
            )
        ):
            return False
        return _verify_frozen_work85_census(self)


@lru_cache(maxsize=None)
def _verify_frozen_work85_census(value: FrozenWork85Census) -> bool:
    probe = kg.build_kernel_gadget_probe()
    return (
        probe.verifies()
        and probe.total.total_digest == FROZEN_WORK85_TOTAL_DIGEST
        and probe.total.horizontal.candidate_digest == FROZEN_WORK84_CANDIDATE_DIGEST
        and probe.total.horizontal.mh_digest == FROZEN_HORIZONTAL_DIGEST
        and value.candidate_count == probe.candidate_count == 18
        and value.obstructed_count == probe.obstructed_count == 16
        and value.conditional_structural_count
        == probe.conditional_structural_template_count == 2
        and value.syntactic_reindexing_count
        == probe.syntactic_reindexing_count == 4
        and value.orientation_refuted_count
        == probe.orientation_refuted_reindexing_count == 2
        and value.horizontal_generator_count == probe.horizontal_generator_count == 0
        and value.vertical_schema_count == probe.vertical_schema_count == 4
    )


@dataclass(frozen=True)
class FrozenTotalInvariantTheorem:
    total_digest: str
    candidate_digest: str
    horizontal_digest: str
    vertical_schema_ids: tuple[str, ...]
    horizontal_schema_ids: tuple[str, ...]
    structural_equation_ids: tuple[str, ...]
    structural_face_incidence_profiles: tuple[
        tuple[
            str,
            tuple[tuple[str, int | None, int], ...],
            tuple[tuple[str, int | None, int], ...],
        ], ...
    ]
    census: FrozenWork85Census
    implication: str
    scope: str

    def verifies(self) -> bool:
        if (
            type(self.total_digest) is not str
            or type(self.candidate_digest) is not str
            or type(self.horizontal_digest) is not str
            or type(self.vertical_schema_ids) is not tuple
            or any(type(item) is not str for item in self.vertical_schema_ids)
            or type(self.horizontal_schema_ids) is not tuple
            or any(type(item) is not str for item in self.horizontal_schema_ids)
            or type(self.structural_equation_ids) is not tuple
            or any(type(item) is not str for item in self.structural_equation_ids)
            or not _valid_structural_incidence_payload(
                self.structural_face_incidence_profiles
            )
            or type(self.census) is not FrozenWork85Census
            or type(self.implication) is not str
            or type(self.scope) is not str
        ):
            return False
        return _verify_frozen_total_invariant(self)


@lru_cache(maxsize=None)
def _verify_frozen_total_invariant(value: FrozenTotalInvariantTheorem) -> bool:
    total = kg.build_total_move_presentation()
    structural = total.structural_theory.equations
    census_ok = value.census.verifies()
    structural_labels_preserved = all(
        row.verifies()
        and Counter(label for _, label in row.source.vertex_labels)
        == Counter(label for _, label in row.target.vertex_labels)
        for row in structural
    )
    expected_incidence_profiles = tuple(
        (
            row.identifier,
            _ground_face_incidence_profile(row.source),
            _ground_face_incidence_profile(row.target),
        )
        for row in structural
    )
    return (
        census_ok
        and value.total_digest == total.total_digest == FROZEN_WORK85_TOTAL_DIGEST
        and value.candidate_digest
        == total.horizontal.candidate_digest == FROZEN_WORK84_CANDIDATE_DIGEST
        and value.horizontal_digest
        == total.horizontal.mh_digest == FROZEN_HORIZONTAL_DIGEST
        and value.vertical_schema_ids
        == tuple(row.identifier for row in total.vertical_selection.selected_schemas)
        == FROZEN_VERTICAL_IDS
        and value.horizontal_schema_ids
        == tuple(row.identifier for row in total.horizontal.selected_schemas)
        == ()
        and value.structural_equation_ids
        == tuple(row.identifier for row in structural)
        == FROZEN_STRUCTURAL_IDS
        and structural_labels_preserved
        and value.structural_face_incidence_profiles == expected_incidence_profiles
        and all(source == target for _, source, target in expected_incidence_profiles)
        and value.implication
        == "M_total connectivity implies equality of semantic constant-incidence profiles"
        and value.scope
        == "frozen Work-85 M_total only; vertical carrier moves plus label-preserving E_geom reindexing"
    )


@lru_cache(maxsize=1)
def frozen_total_invariant_theorem() -> FrozenTotalInvariantTheorem:
    probe = kg.build_kernel_gadget_probe()
    total = probe.total
    result = FrozenTotalInvariantTheorem(
        total.total_digest,
        total.horizontal.candidate_digest,
        total.horizontal.mh_digest,
        tuple(row.identifier for row in total.vertical_selection.selected_schemas),
        tuple(row.identifier for row in total.horizontal.selected_schemas),
        tuple(row.identifier for row in total.structural_theory.equations),
        tuple(
            (
                row.identifier,
                _ground_face_incidence_profile(row.source),
                _ground_face_incidence_profile(row.target),
            )
            for row in total.structural_theory.equations
        ),
        FrozenWork85Census(
            probe.candidate_count,
            probe.obstructed_count,
            probe.conditional_structural_template_count,
            probe.syntactic_reindexing_count,
            probe.orientation_refuted_reindexing_count,
            probe.horizontal_generator_count,
            probe.vertical_schema_count,
        ),
        "M_total connectivity implies equality of semantic constant-incidence profiles",
        "frozen Work-85 M_total only; vertical carrier moves plus label-preserving E_geom reindexing",
    )
    if not result.verifies():
        raise AssertionError("frozen Work-85 semantic-invariant theorem failed inspection")
    return result


def all_zero_tetra_macroball() -> am.Macroball:
    zero = am.AtomicLabel.zero()
    sphere = am.SemanticSphere(
        tuple(am.SemanticVertex(identifier, zero) for identifier in range(4)),
        (
            am.SemanticFace(0, (1, 2, 3)),
            am.SemanticFace(1, (0, 3, 2)),
            am.SemanticFace(2, (0, 1, 3)),
            am.SemanticFace(3, (0, 2, 1)),
        ),
        "all-zero-tetrahedron",
    )
    return am.canonical_macroball(sphere, am.ConeOrigin.DIRECT)


class NormalizationObligationKind(str, Enum):
    EMPTY_OCCURRENCE_BASE = "empty-occurrence-base"
    CANCELLATION_LIFT = "opposite-pair-cancellation-lift"


class ObligationDisposition(str, Enum):
    REFUTED = "refuted"


@dataclass(frozen=True)
class SameFibreReduction:
    """The exact positive Work-82 theorem, without a manufactured path."""

    source: bf.CertifiedFibreCarrier
    canonical: bf.CertifiedFibreCarrier
    adapter: bf.AdapterResult
    statement: str = (
        "a certified carrier reduces to C(S) relative to its literal tau(S), conditional on the pinned Casali/Pachner import"
    )

    def verifies(self) -> bool:
        if (
            type(self.source) is not bf.CertifiedFibreCarrier
            or type(self.canonical) is not bf.CertifiedFibreCarrier
            or type(self.adapter) is not bf.RelativePachnerAdapter
            or type(self.statement) is not str
        ):
            return False
        try:
            return _verify_same_fibre_reduction(self)
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False


def _verify_same_fibre_reduction(value: SameFibreReduction) -> bool:
    return (
        value.source.verifies()
        and value.canonical.verifies()
        and value.canonical
        == bf.canonical_fibre_carrier(value.source.base.rebuild_semantic())
        and value.canonical.base == value.source.base
        and value.adapter.verifies()
        and value.adapter.left == value.source
        and value.adapter.right == value.canonical
        and value.statement
        == "a certified carrier reduces to C(S) relative to its literal tau(S), conditional on the pinned Casali/Pachner import"
    )


def same_fibre_reduction(source: bf.CertifiedFibreCarrier) -> SameFibreReduction:
    if type(source) is not bf.CertifiedFibreCarrier or not source.verifies():
        raise TypeError("same-fibre reduction needs one Work-82 certified fibre carrier")
    canonical, adapter = bf.canonical_relative_reduction(source)
    result = SameFibreReduction(source, canonical, adapter)
    if not result.verifies():
        raise AssertionError("Work-82 same-fibre wrapper failed exact replay")
    return result


@dataclass(frozen=True)
class NormalizationObstructionCertificate:
    obligation: NormalizationObligationKind
    disposition: ObligationDisposition
    invariant_theorem: FrozenTotalInvariantTheorem
    source: MacroballSnapshot
    target: MacroballSnapshot
    source_fibre: bf.CertifiedFibreCarrier
    target_fibre: bf.CertifiedFibreCarrier
    source_u: tuple[am.SignedOccurrence, ...]
    target_u: tuple[am.SignedOccurrence, ...]
    source_phi_srepr: str
    target_phi_srepr: str
    source_invariant: SemanticBoundaryInvariant
    target_invariant: SemanticBoundaryInvariant
    source_shape: MacroballShape
    target_shape: MacroballShape
    requested_relation: str
    failed_stage: str
    witness_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work86-normalization-obstruction-v1",
            self.obligation.value,
            self.disposition.value,
            self.invariant_theorem.total_digest,
            self.source.digest,
            self.target.digest,
            self.source_fibre.current.digest,
            self.target_fibre.current.digest,
            tuple(_occurrence_token(OrderedSignedOccurrence.from_signed(item)) for item in self.source_u),
            tuple(_occurrence_token(OrderedSignedOccurrence.from_signed(item)) for item in self.target_u),
            self.source_phi_srepr,
            self.target_phi_srepr,
            self.source_invariant.canonical_payload,
            self.target_invariant.canonical_payload,
            self.source_shape.canonical_payload,
            self.target_shape.canonical_payload,
            self.requested_relation,
            self.failed_stage,
        )

    def verifies(self) -> bool:
        if (
            type(self.obligation) is not NormalizationObligationKind
            or type(self.disposition) is not ObligationDisposition
            or type(self.invariant_theorem) is not FrozenTotalInvariantTheorem
            or type(self.source) is not MacroballSnapshot
            or type(self.target) is not MacroballSnapshot
            or type(self.source_fibre) is not bf.CertifiedFibreCarrier
            or type(self.target_fibre) is not bf.CertifiedFibreCarrier
            or type(self.source_u) is not tuple
            or any(type(item) is not am.SignedOccurrence for item in self.source_u)
            or type(self.target_u) is not tuple
            or any(type(item) is not am.SignedOccurrence for item in self.target_u)
            or type(self.source_phi_srepr) is not str
            or type(self.target_phi_srepr) is not str
            or type(self.source_invariant) is not SemanticBoundaryInvariant
            or type(self.target_invariant) is not SemanticBoundaryInvariant
            or type(self.source_shape) is not MacroballShape
            or type(self.target_shape) is not MacroballShape
            or type(self.requested_relation) is not str
            or type(self.failed_stage) is not str
            or type(self.witness_digest) is not str
        ):
            return False
        return self._verifies_well_typed()

    def _verifies_well_typed(self) -> bool:
        try:
            source = self.source.rebuild()
            target = self.target.rebuild()
            exact_target = am.G(am.U(source))
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        return (
            self.obligation is NormalizationObligationKind.EMPTY_OCCURRENCE_BASE
            and self.disposition is ObligationDisposition.REFUTED
            and self.invariant_theorem.verifies()
            and self.source == MacroballSnapshot.from_macroball(source)
            and self.target == MacroballSnapshot.from_macroball(target)
            and self.target == MacroballSnapshot.from_macroball(exact_target)
            and self.target == MacroballSnapshot.from_macroball(am.G(()))
            and self.source_fibre == bf.canonical_fibre_carrier(source)
            and self.target_fibre == bf.canonical_fibre_carrier(target)
            and self.source_fibre.verifies()
            and self.target_fibre.verifies()
            # Work 82 deliberately normalizes Macroball construction origin
            # to DIRECT in a fibre base.  Compare the literal semantic base;
            # the exact endpoint snapshots and exact fibre objects are already
            # checked separately above.
            and self.source_fibre.base.rebuild_semantic() == source.semantic
            and self.target_fibre.base.rebuild_semantic() == target.semantic
            and self.source_u == am.U(source) == ()
            and self.target_u == am.U(target) == ()
            and self.source_phi_srepr == sp.srepr(sp.expand(am.phi_semantic(source)))
            and self.target_phi_srepr == sp.srepr(sp.expand(am.phi_semantic(target)))
            and sp.expand(am.phi_semantic(source) - am.phi_semantic(target)) == 0
            and self.source_invariant == semantic_boundary_invariant(source)
            and self.target_invariant == semantic_boundary_invariant(target)
            and self.source_invariant.constant_incidence_profile == (12, 0, 0)
            and self.target_invariant.constant_incidence_profile == (6, 6, 0)
            and self.source_invariant != self.target_invariant
            and not am.oriented_isomorphic(source, target)
            and self.source_shape == macroball_shape(source) == MacroballShape(4, 6, 4, 12, 12)
            and self.target_shape == macroball_shape(target) == MacroballShape(4, 6, 4, 12, 12)
            and self.requested_relation
            == "Path_Mtotal(B,G(U(B))) for every certified arithmetic macroball B"
            and self.failed_stage
            == "EMPTY_OCCURRENCE_BASE: U(B)=() does not imply frozen-M_total connectivity to G(())"
            and self.witness_digest == _sha256(self.canonical_payload)
        )
@lru_cache(maxsize=1)
def minimal_empty_occurrence_obstruction() -> NormalizationObstructionCertificate:
    source = all_zero_tetra_macroball()
    target = am.G(am.U(source))
    source_snapshot = MacroballSnapshot.from_macroball(source)
    target_snapshot = MacroballSnapshot.from_macroball(target)
    provisional = NormalizationObstructionCertificate(
        NormalizationObligationKind.EMPTY_OCCURRENCE_BASE,
        ObligationDisposition.REFUTED,
        frozen_total_invariant_theorem(),
        source_snapshot,
        target_snapshot,
        bf.canonical_fibre_carrier(source),
        bf.canonical_fibre_carrier(target),
        am.U(source),
        am.U(target),
        sp.srepr(sp.expand(am.phi_semantic(source))),
        sp.srepr(sp.expand(am.phi_semantic(target))),
        semantic_boundary_invariant(source),
        semantic_boundary_invariant(target),
        macroball_shape(source),
        macroball_shape(target),
        "Path_Mtotal(B,G(U(B))) for every certified arithmetic macroball B",
        "EMPTY_OCCURRENCE_BASE: U(B)=() does not imply frozen-M_total connectivity to G(())",
        "",
    )
    result = NormalizationObstructionCertificate(
        provisional.obligation,
        provisional.disposition,
        provisional.invariant_theorem,
        provisional.source,
        provisional.target,
        provisional.source_fibre,
        provisional.target_fibre,
        provisional.source_u,
        provisional.target_u,
        provisional.source_phi_srepr,
        provisional.target_phi_srepr,
        provisional.source_invariant,
        provisional.target_invariant,
        provisional.source_shape,
        provisional.target_shape,
        provisional.requested_relation,
        provisional.failed_stage,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("minimal Work-86 geometric obstruction failed replay")
    return result


@dataclass(frozen=True)
class CancellationFamilyMember:
    degree: int
    source: MacroballSnapshot
    target: MacroballSnapshot
    source_u: tuple[am.SignedOccurrence, ...]
    target_u: tuple[am.SignedOccurrence, ...]
    source_invariant: SemanticBoundaryInvariant
    target_invariant: SemanticBoundaryInvariant
    source_shape: MacroballShape
    target_shape: MacroballShape
    digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work86-cancellation-family-member-v1",
            self.degree,
            self.source.digest,
            self.target.digest,
            tuple(
                _occurrence_token(OrderedSignedOccurrence.from_signed(item))
                for item in self.source_u
            ),
            tuple(
                _occurrence_token(OrderedSignedOccurrence.from_signed(item))
                for item in self.target_u
            ),
            self.source_invariant.canonical_payload,
            self.target_invariant.canonical_payload,
            self.source_shape.canonical_payload,
            self.target_shape.canonical_payload,
        )

    def verifies(self) -> bool:
        if (
            type(self.degree) is not int
            or self.degree < 0
            or type(self.source) is not MacroballSnapshot
            or type(self.target) is not MacroballSnapshot
            or type(self.source_u) is not tuple
            or any(type(item) is not am.SignedOccurrence for item in self.source_u)
            or type(self.target_u) is not tuple
            or any(type(item) is not am.SignedOccurrence for item in self.target_u)
            or type(self.source_invariant) is not SemanticBoundaryInvariant
            or type(self.target_invariant) is not SemanticBoundaryInvariant
            or type(self.source_shape) is not MacroballShape
            or type(self.target_shape) is not MacroballShape
            or type(self.digest) is not str
        ):
            return False
        try:
            source, target = self.source.rebuild(), self.target.rebuild()
            atoms = (0,) * self.degree
            expected = (
                am.SignedOccurrence(1, atoms),
                am.SignedOccurrence(-1, atoms),
            )
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        expected_shape = MacroballShape(
            2 * self.degree + 7,
            4 * self.degree + 13,
            2 * self.degree + 8,
            8 * self.degree + 26,
            8 * self.degree + 26,
        )
        return (
            type(self.degree) is int
            and self.degree >= 0
            and self.source == MacroballSnapshot.from_macroball(am.G(expected))
            and self.target == MacroballSnapshot.from_macroball(am.G(()))
            and self.source_u == am.U(source)
            and self.target_u == am.U(target) == ()
            and am.raw_occurrence_bag(self.source_u) == am.raw_occurrence_bag(expected)
            and self.source_u != self.target_u
            and sp.expand(am.phi_semantic(source)) == 0
            and sp.expand(am.phi_semantic(target)) == 0
            and self.source_invariant == semantic_boundary_invariant(source)
            and self.target_invariant == semantic_boundary_invariant(target)
            and self.source_invariant != self.target_invariant
            and self.source_shape == macroball_shape(source) == expected_shape
            and self.target_shape == macroball_shape(target) == MacroballShape(4, 6, 4, 12, 12)
            and not am.oriented_isomorphic(source, target)
            and self.digest == _sha256(self.canonical_payload)
        )


@dataclass(frozen=True)
class CancellationFamilyCertificate:
    invariant_theorem: FrozenTotalInvariantTheorem
    degrees: tuple[int, ...]
    members: tuple[CancellationFamilyMember, ...]
    certificate_digest: str
    statement: str = (
        "G([+x^n,-x^n]) and G([]) have equal Phi, distinct literal U, and distinct frozen-M_total semantic invariants"
    )

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work86-cancellation-family-v2",
            self.invariant_theorem.total_digest,
            self.degrees,
            tuple(row.digest for row in self.members),
            self.statement,
        )

    def verifies(self) -> bool:
        if (
            type(self.invariant_theorem) is not FrozenTotalInvariantTheorem
            or type(self.degrees) is not tuple
            or any(type(value) is not int or value < 0 for value in self.degrees)
            or type(self.members) is not tuple
            or any(type(row) is not CancellationFamilyMember for row in self.members)
            or type(self.certificate_digest) is not str
            or type(self.statement) is not str
        ):
            return False
        return (
            self.invariant_theorem.verifies()
            and self.invariant_theorem.total_digest == FROZEN_WORK85_TOTAL_DIGEST
            and self.degrees == tuple(sorted(set(self.degrees)))
            and tuple(row.degree for row in self.members) == self.degrees
            and all(row.verifies() for row in self.members)
            and self.statement
            == "G([+x^n,-x^n]) and G([]) have equal Phi, distinct literal U, and distinct frozen-M_total semantic invariants"
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def cancellation_family(degrees: tuple[int, ...]) -> CancellationFamilyCertificate:
    if type(degrees) is not tuple or any(type(value) is not int or value < 0 for value in degrees):
        raise TypeError("cancellation-family degrees are exact nonnegative integers")
    if degrees != tuple(sorted(set(degrees))):
        raise ValueError("cancellation-family degrees must be strictly increasing")
    target = am.G(())
    rows = []
    for degree in degrees:
        atoms = (0,) * degree
        source = am.G((am.SignedOccurrence(1, atoms), am.SignedOccurrence(-1, atoms)))
        provisional = CancellationFamilyMember(
            degree,
            MacroballSnapshot.from_macroball(source),
            MacroballSnapshot.from_macroball(target),
            am.U(source),
            am.U(target),
            semantic_boundary_invariant(source),
            semantic_boundary_invariant(target),
            macroball_shape(source),
            macroball_shape(target),
            "",
        )
        rows.append(CancellationFamilyMember(
            provisional.degree,
            provisional.source,
            provisional.target,
            provisional.source_u,
            provisional.target_u,
            provisional.source_invariant,
            provisional.target_invariant,
            provisional.source_shape,
            provisional.target_shape,
            _sha256(provisional.canonical_payload),
        ))
    theorem = frozen_total_invariant_theorem()
    provisional = CancellationFamilyCertificate(theorem, degrees, tuple(rows), "")
    result = CancellationFamilyCertificate(
        provisional.invariant_theorem,
        provisional.degrees,
        provisional.members,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("parametric cancellation-family certificate failed replay")
    return result


@dataclass(frozen=True)
class GeometricNormalizationProbe:
    occurrence_rules: tuple[OccurrenceRuleKind, ...]
    occurrence_zero_test: OccurrenceConnectivityCertificate
    occurrence_separation_test: OccurrenceSeparationCertificate
    invariant_theorem: FrozenTotalInvariantTheorem
    obstruction: NormalizationObstructionCertificate
    same_fibre: SameFibreReduction
    cancellation_panel: CancellationFamilyCertificate
    nonclaims: tuple[str, ...]
    probe_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work86-geometric-normalization-probe-v1",
            tuple(item.value for item in self.occurrence_rules),
            tuple(self.occurrence_zero_test.coefficient_table.entries),
            self.occurrence_zero_test.connecting_path.target.occurrences,
            self.occurrence_separation_test.left_table.entries,
            self.occurrence_separation_test.right_table.entries,
            self.invariant_theorem.total_digest,
            self.obstruction.witness_digest,
            self.same_fibre.source.current.digest,
            self.same_fibre.canonical.current.digest,
            self.cancellation_panel.certificate_digest,
            self.nonclaims,
        )

    def verifies(self) -> bool:
        if (
            type(self.occurrence_rules) is not tuple
            or any(type(item) is not OccurrenceRuleKind for item in self.occurrence_rules)
            or type(self.occurrence_zero_test) is not OccurrenceConnectivityCertificate
            or type(self.occurrence_separation_test) is not OccurrenceSeparationCertificate
            or type(self.invariant_theorem) is not FrozenTotalInvariantTheorem
            or type(self.obstruction) is not NormalizationObstructionCertificate
            or type(self.same_fibre) is not SameFibreReduction
            or type(self.cancellation_panel) is not CancellationFamilyCertificate
            or type(self.nonclaims) is not tuple
            or any(type(item) is not str for item in self.nonclaims)
            or type(self.probe_digest) is not str
        ):
            return False
        return (
            self.occurrence_rules == tuple(OccurrenceRuleKind)
            and self.occurrence_zero_test.verifies()
            and self.occurrence_zero_test.left.coefficient_table.entries == ()
            and self.occurrence_zero_test.right == OccurrenceWord(())
            and self.occurrence_separation_test.verifies()
            and self.invariant_theorem.verifies()
            and self.obstruction.verifies()
            and self.same_fibre.verifies()
            and self.same_fibre.source == self.obstruction.source_fibre
            and self.cancellation_panel.verifies()
            and self.cancellation_panel.degrees == (0, 1, 2, 4, 10, 37)
            and self.nonclaims == (
                "occurrence connectivity is not geometric connectivity",
                "the obstruction concerns only the frozen Work-85 M_total",
                "no conditional correction-wallet template is promoted",
                "no explicit Casali path or complexity bound is claimed",
                "repaired collars require a new presentation digest",
            )
            and self.probe_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_geometric_normalization_probe() -> GeometricNormalizationProbe:
    zero_left = OccurrenceWord((
        OrderedSignedOccurrence(1, (3, 1, 3)),
        OrderedSignedOccurrence(-1, (3, 3, 1)),
    ))
    zero_connection = connect_equal_collections(zero_left, OccurrenceWord(()))
    separated = classify_occurrence_connectivity(
        (OrderedSignedOccurrence(1, (0,)),),
        (OrderedSignedOccurrence(-1, (0,)),),
    )
    if separated.separation is None:
        raise AssertionError("unequal occurrence tables were not separated")
    obstruction = minimal_empty_occurrence_obstruction()
    same_fibre = same_fibre_reduction(obstruction.source_fibre)
    panel = cancellation_family((0, 1, 2, 4, 10, 37))
    nonclaims = (
        "occurrence connectivity is not geometric connectivity",
        "the obstruction concerns only the frozen Work-85 M_total",
        "no conditional correction-wallet template is promoted",
        "no explicit Casali path or complexity bound is claimed",
        "repaired collars require a new presentation digest",
    )
    provisional = GeometricNormalizationProbe(
        tuple(OccurrenceRuleKind),
        zero_connection,
        separated.separation,
        frozen_total_invariant_theorem(),
        obstruction,
        same_fibre,
        panel,
        nonclaims,
        "",
    )
    result = GeometricNormalizationProbe(
        provisional.occurrence_rules,
        provisional.occurrence_zero_test,
        provisional.occurrence_separation_test,
        provisional.invariant_theorem,
        provisional.obstruction,
        provisional.same_fibre,
        provisional.cancellation_panel,
        provisional.nonclaims,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("Work-86 geometric-normalization probe failed replay")
    return result
