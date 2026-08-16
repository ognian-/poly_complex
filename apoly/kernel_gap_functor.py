"""Exact transition maps for the bounded integral kernel-gap calculation.

This module is deliberately narrower than an FI-module construction.  It
checks actual maps between explicitly supplied finite presentations.  For a
map ``s -> t`` the matrix convention is

``f_occurrence : Occ_s -> Occ_t``
``f_evaluation : Eval_s -> Eval_t``
``f_move       : Move_s -> Move_t``.

Consequently the two required squares are checked literally as

``dPhi_t f_occurrence = f_evaluation dPhi_s`` and
``f_occurrence dMove_s = dMove_t f_move``.

Only after both squares commute does the implementation solve integrally for
the map on ``ker_Z(dPhi)`` and descend it through the Smith presentations of
the two gap groups.  A finite collection of such maps is called a
``BoundPosetPersistence`` object.  The separately typed FI audit records why
selected finite maps are not an FI functor or representation-stability data.

SageMath is used only for exact integer linear algebra.  All stored matrices
are immutable :class:`~apoly.kernel_gap.IntegerMatrixSnapshot` values.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import permutations
from typing import Iterable, Sequence

from .kernel_gap import (
    IntegerMatrixSnapshot,
    IntegralGapCertificate,
    LocalityBound,
    OuterInterface,
    PresentationParameter,
)


__all__ = [
    "FiniteLabelSet",
    "LabelInjection",
    "GapTowerObject",
    "BasisImageCertificate",
    "StabilizerRetentionCertificate",
    "GapGroupProfile",
    "InducedGapHomomorphism",
    "TransitionObstruction",
    "GapTransitionCertificate",
    "BoundPosetPersistence",
    "LayerRelabellingWitness",
    "LabelledGapMap",
    "FIObstruction",
    "FIPromotionAudit",
    "TransitionBasisCovariance",
    "GapFunctorProbe",
    "build_gap_tower_object",
    "attempt_gap_transition",
    "certify_gap_transition",
    "identity_gap_transition",
    "compose_gap_transitions",
    "build_bound_poset_persistence",
    "certify_labelled_gap_map",
    "audit_fi_promotion",
    "certify_transition_basis_covariance",
    "build_gap_functor_probe",
]


MAP_KINDS = (
    "coordinate-inclusion",
    "label-coordinate-map",
    "signed-permutation-basis-change",
)

DISTINGUISHED_CONSTANTS = ("-1", "0", "1")


def _snapshot(value: object) -> IntegerMatrixSnapshot:
    """Return an exact immutable snapshot, rejecting nonintegral entries."""

    if type(value) is IntegerMatrixSnapshot:
        return value
    if isinstance(value, (tuple, list)):
        rows = tuple(tuple(row) for row in value)
        if any(any(type(entry) is not int for entry in row) for row in rows):
            raise TypeError(
                "matrix rows require exact Python integers; Boolean and rational aliases are forbidden"
            )
    try:
        return IntegerMatrixSnapshot.from_sage(value)  # type: ignore[attr-defined]
    except AttributeError:
        from sage.all import ZZ, matrix

        try:
            converted = matrix(ZZ, value)
        except (ArithmeticError, TypeError, ValueError) as error:
            raise TypeError("an exact integer matrix is required") from error
        return IntegerMatrixSnapshot(
            int(converted.nrows()),
            int(converted.ncols()),
            tuple(
                tuple(int(converted[row, column])
                      for column in range(converted.ncols()))
                for row in range(converted.nrows())
            ),
        )


def _sage(value: IntegerMatrixSnapshot):
    if type(value) is not IntegerMatrixSnapshot:
        raise TypeError("the stored matrix must be an IntegerMatrixSnapshot")
    return value.sage_matrix()


def _identity_snapshot(rank: int) -> IntegerMatrixSnapshot:
    return IntegerMatrixSnapshot(
        rank,
        rank,
        tuple(tuple(int(row == column) for column in range(rank))
              for row in range(rank)),
    )


def _is_zero(value: IntegerMatrixSnapshot) -> bool:
    return all(entry == 0 for row in value.entries for entry in row)


def _subtract(left: IntegerMatrixSnapshot,
              right: IntegerMatrixSnapshot) -> IntegerMatrixSnapshot:
    if (left.nrows, left.ncols) != (right.nrows, right.ncols):
        raise ValueError("cannot subtract matrices of different shapes")
    return IntegerMatrixSnapshot(
        left.nrows,
        left.ncols,
        tuple(
            tuple(left.entries[row][column] - right.entries[row][column]
                  for column in range(left.ncols))
            for row in range(left.nrows)
        ),
    )


def _multiply(left: IntegerMatrixSnapshot,
              right: IntegerMatrixSnapshot) -> IntegerMatrixSnapshot:
    if left.ncols != right.nrows:
        raise ValueError("matrix-product dimensions do not match")
    return _snapshot(_sage(left) * _sage(right))


def _basis_keys(value: object) -> tuple[str, ...]:
    """Extract stable displayed keys without coercing coordinate-layer types."""

    raw = value
    # OccurrenceModule -> TypedBasis -> tuple is a two-step unwrap, whereas
    # tuples of ExactMove records expose their keys entrywise.
    for _ in range(3):
        if hasattr(raw, "basis"):
            raw = getattr(raw, "basis")
            continue
        if hasattr(raw, "keys"):
            raw = getattr(raw, "keys")
            continue
        break
    if not isinstance(raw, tuple):
        try:
            raw = tuple(raw)  # type: ignore[arg-type]
        except TypeError as error:
            raise TypeError("a coordinate module must expose an immutable basis") from error
    answer = []
    for entry in raw:
        key = getattr(entry, "key", entry)
        answer.append(key if isinstance(key, str) else repr(key))
    if len(set(answer)) != len(answer):
        raise ValueError("displayed coordinate keys must be distinct")
    return tuple(answer)


def _occurrence_records(certificate: IntegralGapCertificate) -> tuple[object, ...]:
    module = certificate.occurrences
    records = getattr(module, "occurrences", None)
    if records is None:
        records = getattr(module, "records", None)
    if records is None:
        raise TypeError("the occurrence module does not expose occurrence records")
    return tuple(records)


def _stabilizer_signature(stabilizer: object) -> tuple[int, tuple[str, ...]]:
    degree = getattr(stabilizer, "degree", None)
    elements = getattr(stabilizer, "elements", None)
    if type(degree) is not int or elements is None:
        raise TypeError("each occurrence must retain an explicit stabilizer")
    verifier = getattr(stabilizer, "verifies_group", None)
    if verifier is None:
        verifier = getattr(stabilizer, "verifies", None)
    if not callable(verifier) or not verifier():
        raise ValueError("an occurrence stabilizer failed replay")
    return degree, tuple(repr(element) for element in elements)


def _core_label_atoms(value: object) -> tuple[str, ...] | None:
    """Return an honest atomic alphabet, or ``None`` for rename-orbit input."""

    kind = getattr(value, "kind", None)
    if getattr(kind, "value", None) == "canonical-rename-orbits":
        return None
    for attribute in ("atomic_tokens", "atoms", "labels"):
        raw = getattr(value, attribute, None)
        if raw is not None and isinstance(raw, tuple):
            return tuple(str(item) for item in raw)
    if isinstance(value, tuple) and all(isinstance(item, str) for item in value):
        return value
    return None


def _signed_coordinate_images(value: IntegerMatrixSnapshot, *,
                              require_positive: bool = False,
                              require_bijection: bool = False
                              ) -> tuple[tuple[int, int], ...] | None:
    """Decode a signed coordinate injection, returning ``(row, sign)``."""

    images: list[tuple[int, int]] = []
    used: set[int] = set()
    for column in range(value.ncols):
        nonzero = tuple(
            (row, value.entries[row][column])
            for row in range(value.nrows)
            if value.entries[row][column] != 0
        )
        if len(nonzero) != 1 or nonzero[0][1] not in ((1,) if require_positive else (-1, 1)):
            return None
        row, sign = nonzero[0]
        if row in used:
            return None
        used.add(row)
        images.append((row, sign))
    if require_bijection and (value.nrows != value.ncols
                              or used != set(range(value.nrows))):
        return None
    return tuple(images)


def _is_unimodular(value: IntegerMatrixSnapshot) -> bool:
    return (value.nrows == value.ncols
            and (value.nrows == 0 or abs(int(_sage(value).det())) == 1))


@dataclass(frozen=True)
class FiniteLabelSet:
    """One honest finite set of atomic labels.

    These labels are not structural occurrence paths.  The constants
    ``-1,0,1`` are distinguished and fixed outside this set, so an injection
    can never permute arithmetic constants.  Rename-orbit panels may still be
    bound-poset objects, but cannot be put in this type until a finite atomic
    representative set has actually been supplied.
    """

    name: str
    labels: tuple[str, ...]

    def __post_init__(self) -> None:
        if type(self.name) is not str or not self.name:
            raise ValueError("a finite label set needs a nonempty name")
        if (type(self.labels) is not tuple
                or any(type(label) is not str or not label for label in self.labels)):
            raise TypeError("finite atomic labels must be nonempty strings")
        if len(set(self.labels)) != len(self.labels):
            raise ValueError("finite atomic labels must be distinct")
        if any(label in DISTINGUISHED_CONSTANTS for label in self.labels):
            raise ValueError("the distinguished constants -1,0,1 are not atomic labels")

    @property
    def cardinality(self) -> int:
        return len(self.labels)


@dataclass(frozen=True)
class LabelInjection:
    """A total injection between two displayed finite label sets."""

    source: FiniteLabelSet
    target: FiniteLabelSet
    images: tuple[str, ...]

    def __post_init__(self) -> None:
        if type(self.source) is not FiniteLabelSet \
                or type(self.target) is not FiniteLabelSet:
            raise TypeError("a label injection needs two FiniteLabelSet objects")
        if type(self.images) is not tuple or len(self.images) != self.source.cardinality:
            raise TypeError("a label injection needs one image per source label")
        if any(image not in self.target.labels for image in self.images):
            raise ValueError("a label image lies outside the target finite set")
        if len(set(self.images)) != len(self.images):
            raise ValueError("label images must be injective")

    def apply(self, label: str) -> str:
        try:
            return self.images[self.source.labels.index(label)]
        except ValueError as error:
            raise ValueError("the label is outside the injection source") from error

    @classmethod
    def identity(cls, labels: FiniteLabelSet) -> "LabelInjection":
        return cls(labels, labels, labels.labels)

    def then(self, following: "LabelInjection") -> "LabelInjection":
        if type(following) is not LabelInjection or self.target != following.source:
            raise ValueError("label injections are not composable")
        return LabelInjection(
            self.source,
            following.target,
            tuple(following.apply(image) for image in self.images),
        )


@dataclass(frozen=True)
class GapTowerObject:
    """A verified integral gap certificate viewed as a functor object."""

    name: str
    certificate: IntegralGapCertificate
    finite_labels: FiniteLabelSet | None
    presentation_family: str
    evaluation_label_words: tuple[tuple[str, ...], ...] | None

    @property
    def bound(self) -> LocalityBound:
        return self.certificate.bound

    @property
    def interface(self) -> OuterInterface:
        return self.certificate.interface

    @property
    def presentation(self) -> PresentationParameter:
        return self.certificate.presentation

    @property
    def occurrence_keys(self) -> tuple[str, ...]:
        return _basis_keys(self.certificate.occurrences)

    @property
    def evaluation_keys(self) -> tuple[str, ...]:
        return _basis_keys(self.certificate.evaluation_basis)

    @property
    def move_keys(self) -> tuple[str, ...]:
        return _basis_keys(self.certificate.moves)

    @property
    def occurrence_label_words(self) -> tuple[tuple[str, ...], ...]:
        return tuple(
            tuple(record.patch.vertex_labels)
            for record in _occurrence_records(self.certificate)
        )

    @property
    def move_label_words(self) -> tuple[tuple[str, ...], ...]:
        records = {
            record.key: record for record in _occurrence_records(self.certificate)
        }
        return tuple(
            tuple(records[move.source_patch_key].patch.vertex_labels)
            + ("0",)
            + tuple(records[move.target_patch_key].patch.vertex_labels)
            for move in self.certificate.moves
        )

    def label_words(self, layer: str) -> tuple[tuple[str, ...], ...]:
        if layer == "occurrence":
            return self.occurrence_label_words
        if layer == "evaluation":
            if self.evaluation_label_words is None:
                raise ValueError("this object has no finite-label evaluation annotation")
            return self.evaluation_label_words
        if layer == "move":
            return self.move_label_words
        raise ValueError("unknown coordinate layer")

    @property
    def ranks(self) -> tuple[int, int, int]:
        return (
            self.certificate.d_phi.ncols,
            self.certificate.d_phi.nrows,
            self.certificate.d_move.ncols,
        )

    def verifies(self) -> bool:
        if type(self.name) is not str or not self.name:
            return False
        if type(self.presentation_family) is not str or not self.presentation_family:
            return False
        if type(self.certificate) is not IntegralGapCertificate:
            return False
        verifier = getattr(self.certificate, "verifies", None)
        if not callable(verifier) or not verifier():
            return False
        try:
            occurrence_keys = self.occurrence_keys
            evaluation_keys = self.evaluation_keys
            move_keys = self.move_keys
            records = _occurrence_records(self.certificate)
            signatures = tuple(
                _stabilizer_signature(getattr(record, "stabilizer"))
                for record in records
            )
        except (AttributeError, TypeError, ValueError):
            return False
        if (len(occurrence_keys) != self.certificate.d_phi.ncols
                or len(occurrence_keys) != self.certificate.d_move.nrows
                or len(evaluation_keys) != self.certificate.d_phi.nrows
                or len(move_keys) != self.certificate.d_move.ncols
                or len(records) != len(occurrence_keys)
                or len(signatures) != len(occurrence_keys)):
            return False
        atoms = _core_label_atoms(self.certificate.labels)
        if self.finite_labels is not None:
            if type(self.finite_labels) is not FiniteLabelSet:
                return False
            if atoms is None or self.finite_labels.labels != atoms:
                return False
            if (type(self.evaluation_label_words) is not tuple
                    or len(self.evaluation_label_words) != len(evaluation_keys)
                    or any(type(word) is not tuple for word in self.evaluation_label_words)
                    or any(
                        type(label) is not str
                        or (label not in self.finite_labels.labels
                            and label not in DISTINGUISHED_CONSTANTS)
                        for word in self.evaluation_label_words for label in word
                    )):
                return False
            allowed = set(self.finite_labels.labels) | set(DISTINGUISHED_CONSTANTS)
            if any(label not in allowed
                   for word in self.occurrence_label_words + self.move_label_words
                   for label in word):
                return False
        elif self.evaluation_label_words is not None:
            return False
        return True


def build_gap_tower_object(
    name: str,
    certificate: IntegralGapCertificate,
    *,
    finite_labels: FiniteLabelSet | None = None,
    presentation_family: str | None = None,
    evaluation_label_words: Sequence[Sequence[str]] | None = None,
) -> GapTowerObject:
    if presentation_family is None:
        presentation = certificate.presentation
        presentation_family = (
            f"{presentation.kind.value}:{presentation.name}:{presentation.digest}"
        )
    frozen_words = (None if evaluation_label_words is None else
                    tuple(tuple(word) for word in evaluation_label_words))
    result = GapTowerObject(
        name, certificate, finite_labels, presentation_family, frozen_words
    )
    if not result.verifies():
        raise ValueError("the proposed gap-tower object failed exact replay")
    return result


@dataclass(frozen=True)
class BasisImageCertificate:
    """Literal signed coordinate images for one typed free module."""

    layer: str
    source_keys: tuple[str, ...]
    target_keys: tuple[str, ...]
    images: tuple[tuple[int, int], ...]
    matrix: IntegerMatrixSnapshot

    def verifies(self) -> bool:
        if self.layer not in ("occurrence", "evaluation", "move"):
            return False
        if (len(self.source_keys) != self.matrix.ncols
                or len(self.target_keys) != self.matrix.nrows
                or len(set(self.source_keys)) != len(self.source_keys)
                or len(set(self.target_keys)) != len(self.target_keys)):
            return False
        return self.images == _signed_coordinate_images(self.matrix)


@dataclass(frozen=True)
class StabilizerRetentionCertificate:
    """The full stabilizer of every mapped occurrence remains visible."""

    images: tuple[tuple[int, int], ...]
    source_signatures: tuple[tuple[int, tuple[str, ...]], ...]
    target_image_signatures: tuple[tuple[int, tuple[str, ...]], ...]
    relation: str

    def verifies(self, source: GapTowerObject, target: GapTowerObject,
                 f_occurrence: IntegerMatrixSnapshot) -> bool:
        if self.relation != "full stabilizers retained exactly on basis images":
            return False
        decoded = _signed_coordinate_images(f_occurrence)
        if decoded is None or self.images != decoded:
            return False
        try:
            source_records = _occurrence_records(source.certificate)
            target_records = _occurrence_records(target.certificate)
            source_signatures = tuple(
                _stabilizer_signature(getattr(record, "stabilizer"))
                for record in source_records
            )
            target_signatures = tuple(
                _stabilizer_signature(getattr(target_records[row], "stabilizer"))
                for row, _sign in decoded
            )
        except (AttributeError, IndexError, TypeError, ValueError):
            return False
        return (
            self.source_signatures == source_signatures
            and self.target_image_signatures == target_signatures
            and source_signatures == target_signatures
        )


@dataclass(frozen=True)
class GapGroupProfile:
    """Basis-independent invariant factors of one integral gap group."""

    kernel_rank: int
    relation_rank: int
    free_rank: int
    torsion_invariants: tuple[int, ...]
    smith_generator_rows: tuple[int, ...]


def _group_profile(certificate: IntegralGapCertificate) -> GapGroupProfile:
    witness = certificate.relation_smith
    if not witness.verifies():
        raise ValueError("the quotient relation Smith witness failed replay")
    diagonal = witness.diagonal
    limit = min(diagonal.nrows, diagonal.ncols)
    values = tuple(diagonal.entries[index][index] for index in range(limit))
    rank = sum(value != 0 for value in values)
    torsion_rows = tuple(index for index, value in enumerate(values) if value > 1)
    free_rows = tuple(range(rank, diagonal.nrows))
    torsion = tuple(values[index] for index in torsion_rows)
    return GapGroupProfile(
        kernel_rank=diagonal.nrows,
        relation_rank=rank,
        free_rank=diagonal.nrows - rank,
        torsion_invariants=torsion,
        smith_generator_rows=torsion_rows + free_rows,
    )


def _reduced_displayed_map(
    smith_map: IntegerMatrixSnapshot,
    source: GapGroupProfile,
    target: GapGroupProfile,
) -> IntegerMatrixSnapshot:
    rows = target.smith_generator_rows
    columns = source.smith_generator_rows
    entries = []
    target_torsion_count = len(target.torsion_invariants)
    for displayed_row, raw_row in enumerate(rows):
        modulus = (target.torsion_invariants[displayed_row]
                   if displayed_row < target_torsion_count else None)
        row = []
        for raw_column in columns:
            value = smith_map.entries[raw_row][raw_column]
            row.append(value % modulus if modulus is not None else value)
        entries.append(tuple(row))
    return IntegerMatrixSnapshot(len(rows), len(columns), tuple(entries))


@dataclass(frozen=True)
class InducedGapHomomorphism:
    """An integral quotient map tied to full source and target Smith bases."""

    source_profile: GapGroupProfile
    target_profile: GapGroupProfile
    kernel_coordinate_map: IntegerMatrixSnapshot
    smith_coordinate_map: IntegerMatrixSnapshot
    smith_relation_transport: IntegerMatrixSnapshot
    displayed_generator_map: IntegerMatrixSnapshot
    interpretation: str

    def verifies(self, source: GapTowerObject, target: GapTowerObject,
                 f_move: IntegerMatrixSnapshot) -> bool:
        try:
            source_profile = _group_profile(source.certificate)
            target_profile = _group_profile(target.certificate)
            source_smith = source.certificate.relation_smith
            target_smith = target.certificate.relation_smith
            us = _sage(source_smith.left)
            ut = _sage(target_smith.left)
            vs = _sage(source_smith.right)
            vt = _sage(target_smith.right)
            h = _sage(self.kernel_coordinate_map)
            expected_smith = _snapshot(ut * h * us.inverse())
            expected_transport = _snapshot(vt.inverse() * _sage(f_move) * vs)
            relation_square = (
                _sage(expected_smith) * _sage(source_smith.diagonal)
                == _sage(target_smith.diagonal) * _sage(expected_transport)
            )
            displayed = _reduced_displayed_map(
                expected_smith, source_profile, target_profile,
            )
        except (ArithmeticError, AttributeError, TypeError, ValueError, ZeroDivisionError):
            return False
        return (
            self.source_profile == source_profile
            and self.target_profile == target_profile
            and self.smith_coordinate_map == expected_smith
            and self.smith_relation_transport == expected_transport
            and relation_square
            and self.displayed_generator_map == displayed
            and self.interpretation
            == "based homomorphism ker_Z(dPhi)/im_Z(dM), with full Smith transports"
        )


@dataclass(frozen=True)
class TransitionObstruction:
    """Typed reason that proposed finite matrices do not define a gap map."""

    code: str
    source_name: str
    target_name: str
    detail: str
    residual: IntegerMatrixSnapshot | None = None
    ranks_alone_ignored: bool = True

    def verifies(self) -> bool:
        return (
            type(self.code) is str
            and bool(self.code)
            and type(self.source_name) is str
            and bool(self.source_name)
            and type(self.target_name) is str
            and bool(self.target_name)
            and type(self.detail) is str
            and bool(self.detail)
            and (self.residual is None
                 or type(self.residual) is IntegerMatrixSnapshot)
            and type(self.ranks_alone_ignored) is bool
            and self.ranks_alone_ignored is True
        )


@dataclass(frozen=True)
class GapTransitionCertificate:
    """Two literal chain squares and their induced integral quotient map."""

    source: GapTowerObject
    target: GapTowerObject
    map_kind: str
    f_occurrence: IntegerMatrixSnapshot
    f_evaluation: IntegerMatrixSnapshot
    f_move: IntegerMatrixSnapshot
    occurrence_images: BasisImageCertificate
    evaluation_images: BasisImageCertificate
    move_images: BasisImageCertificate
    stabilizers: StabilizerRetentionCertificate
    evaluation_square_residual: IntegerMatrixSnapshot
    move_square_residual: IntegerMatrixSnapshot
    induced: InducedGapHomomorphism
    matrices_checked_entrywise: bool
    quotient_formed_after_squares: bool

    def verifies(self) -> bool:
        if (type(self.matrices_checked_entrywise) is not bool
                or self.matrices_checked_entrywise is not True
                or type(self.quotient_formed_after_squares) is not bool
                or self.quotient_formed_after_squares is not True):
            return False
        rebuilt = attempt_gap_transition(
            self.source,
            self.target,
            self.f_occurrence,
            self.f_evaluation,
            self.f_move,
            map_kind=self.map_kind,
        )
        return isinstance(rebuilt, GapTransitionCertificate) and rebuilt == self


def _obstruction(source: GapTowerObject, target: GapTowerObject, code: str,
                 detail: str,
                 residual: IntegerMatrixSnapshot | None = None
                 ) -> TransitionObstruction:
    return TransitionObstruction(code, source.name, target.name, detail, residual)


def _make_basis_image(layer: str, source_keys: tuple[str, ...],
                      target_keys: tuple[str, ...],
                      value: IntegerMatrixSnapshot) -> BasisImageCertificate | None:
    images = _signed_coordinate_images(value)
    if images is None:
        return None
    result = BasisImageCertificate(layer, source_keys, target_keys, images, value)
    return result if result.verifies() else None


def _integral_kernel_coordinates(target_basis: IntegerMatrixSnapshot,
                                 image: IntegerMatrixSnapshot
                                 ) -> IntegerMatrixSnapshot | None:
    try:
        solution = _sage(target_basis).solve_right(_sage(image))
    except (ArithmeticError, TypeError, ValueError, ZeroDivisionError):
        return None
    try:
        from sage.all import ZZ, matrix

        if any(entry not in ZZ for entry in solution.list()):
            return None
        integral = matrix(ZZ, solution)
    except (ArithmeticError, TypeError, ValueError):
        return None
    result = _snapshot(integral)
    return result if _multiply(target_basis, result) == image else None


def attempt_gap_transition(
    source: GapTowerObject,
    target: GapTowerObject,
    f_occurrence: object,
    f_evaluation: object,
    f_move: object,
    *,
    map_kind: str = "coordinate-inclusion",
) -> GapTransitionCertificate | TransitionObstruction:
    """Attempt an actual map, returning typed debt instead of rank heuristics."""

    if type(source) is not GapTowerObject or type(target) is not GapTowerObject:
        raise TypeError("gap transitions need two GapTowerObject values")
    if not source.verifies() or not target.verifies():
        return _obstruction(source, target, "invalid-object",
                            "a source or target gap certificate failed replay")
    if map_kind not in MAP_KINDS:
        return _obstruction(source, target, "unknown-map-kind",
                            f"map_kind must be one of {MAP_KINDS!r}")
    if source.interface != target.interface:
        return _obstruction(source, target, "mixed-interface",
                            "outer interfaces differ exactly")
    if (source.presentation.kind is not target.presentation.kind
            or source.presentation_family != target.presentation_family
            or (source.presentation.kind.value == "final"
                and source.presentation.digest != target.presentation.digest)):
        return _obstruction(
            source, target, "mixed-presentation-parameter",
            "seed, final, and all-exact presentation families never share an arrow",
        )
    if map_kind == "coordinate-inclusion":
        if not source.bound.leq(target.bound):
            return _obstruction(source, target, "bound-not-increasing",
                                "the locality bound is not coordinatewise increasing")
        if source.certificate.labels != target.certificate.labels:
            return _obstruction(source, target, "label-object-changed",
                                "a bound arrow must keep its label object fixed")
    elif (map_kind == "label-coordinate-map"
          and source.bound.coordinates != target.bound.coordinates):
        return _obstruction(source, target, "bound-changed-by-relabeling",
                            "a pure label relabelling must keep the bound fixed")
    elif map_kind == "signed-permutation-basis-change":
        if (source.bound != target.bound
                or source.certificate.labels != target.certificate.labels):
            return _obstruction(source, target, "basis-change-object-mismatch",
                                "a basis change cannot change bounds or labels")

    try:
        fo = _snapshot(f_occurrence)
        fe = _snapshot(f_evaluation)
        fm = _snapshot(f_move)
    except (ArithmeticError, TypeError, ValueError) as error:
        return _obstruction(source, target, "nonintegral-matrix", str(error))
    expected_shapes = (
        (target.ranks[0], source.ranks[0]),
        (target.ranks[1], source.ranks[1]),
        (target.ranks[2], source.ranks[2]),
    )
    if ((fo.nrows, fo.ncols), (fe.nrows, fe.ncols), (fm.nrows, fm.ncols)) \
            != expected_shapes:
        return _obstruction(
            source, target, "dimension-mismatch",
            "transition matrices do not have target-rank by source-rank shapes",
        )
    require_bijection = map_kind == "signed-permutation-basis-change"
    decoded = tuple(
        _signed_coordinate_images(value, require_bijection=require_bijection)
        for value in (fo, fe, fm)
    )
    if any(value is None for value in decoded):
        return _obstruction(
            source, target, "not-a-coordinate-map",
            "each displayed basis vector must have one signed, injective image",
        )
    if require_bijection and not all(_is_unimodular(value) for value in (fo, fe, fm)):
        return _obstruction(source, target, "nonunimodular-basis-change",
                            "a basis change must be a signed permutation")

    occurrence_images = _make_basis_image(
        "occurrence", source.occurrence_keys, target.occurrence_keys, fo
    )
    evaluation_images = _make_basis_image(
        "evaluation", source.evaluation_keys, target.evaluation_keys, fe
    )
    move_images = _make_basis_image(
        "move", source.move_keys, target.move_keys, fm
    )
    if occurrence_images is None or evaluation_images is None or move_images is None:
        return _obstruction(source, target, "basis-image-failure",
                            "a typed basis-image certificate could not be formed")

    occurrence_decoded = occurrence_images.images
    try:
        source_records = _occurrence_records(source.certificate)
        target_records = _occurrence_records(target.certificate)
        source_signatures = tuple(
            _stabilizer_signature(getattr(record, "stabilizer"))
            for record in source_records
        )
        target_signatures = tuple(
            _stabilizer_signature(getattr(target_records[row], "stabilizer"))
            for row, _sign in occurrence_decoded
        )
    except (AttributeError, IndexError, TypeError, ValueError) as error:
        return _obstruction(source, target, "lost-stabilizer", str(error))
    stabilizers = StabilizerRetentionCertificate(
        occurrence_decoded,
        source_signatures,
        target_signatures,
        "full stabilizers retained exactly on basis images",
    )
    if not stabilizers.verifies(source, target, fo):
        return _obstruction(
            source, target, "stabilizer-not-retained",
            "a mapped occurrence changed or dropped its full stabilizer",
        )

    try:
        evaluation_residual = _subtract(
            _multiply(target.certificate.d_phi, fo),
            _multiply(fe, source.certificate.d_phi),
        )
        move_residual = _subtract(
            _multiply(fo, source.certificate.d_move),
            _multiply(target.certificate.d_move, fm),
        )
    except ValueError as error:
        return _obstruction(source, target, "square-dimension-mismatch", str(error))
    if not _is_zero(evaluation_residual):
        return _obstruction(
            source, target, "evaluation-square-failed",
            "dPhi_target*f_occurrence differs entrywise from f_evaluation*dPhi_source",
            evaluation_residual,
        )
    if not _is_zero(move_residual):
        return _obstruction(
            source, target, "move-square-failed",
            "f_occurrence*dMove_source differs entrywise from dMove_target*f_move",
            move_residual,
        )

    kernel_image = _multiply(fo, source.certificate.kernel_basis)
    kernel_map = _integral_kernel_coordinates(
        target.certificate.kernel_basis, kernel_image
    )
    if kernel_map is None:
        return _obstruction(
            source, target, "nonintegral-kernel-map",
            "the image lies only in a rational span, not the target integral kernel basis",
        )
    source_relations = source.certificate.move_kernel_coordinates
    target_relations = target.certificate.move_kernel_coordinates
    relation_residual = _subtract(
        _multiply(kernel_map, source_relations),
        _multiply(target_relations, fm),
    )
    if not _is_zero(relation_residual):
        return _obstruction(
            source, target, "quotient-relation-square-failed",
            "the kernel-coordinate map does not carry move relations integrally",
            relation_residual,
        )

    try:
        source_smith = source.certificate.relation_smith
        target_smith = target.certificate.relation_smith
        smith_map = _snapshot(
            _sage(target_smith.left) * _sage(kernel_map)
            * _sage(source_smith.left).inverse()
        )
        relation_transport = _snapshot(
            _sage(target_smith.right).inverse() * _sage(fm)
            * _sage(source_smith.right)
        )
        smith_residual = _subtract(
            _multiply(smith_map, source_smith.diagonal),
            _multiply(target_smith.diagonal, relation_transport),
        )
        if not _is_zero(smith_residual):
            return _obstruction(
                source, target, "smith-relation-square-failed",
                "the based Smith-coordinate quotient square failed",
                smith_residual,
            )
        source_profile = _group_profile(source.certificate)
        target_profile = _group_profile(target.certificate)
        displayed = _reduced_displayed_map(
            smith_map, source_profile, target_profile
        )
    except (ArithmeticError, AttributeError, TypeError, ValueError, ZeroDivisionError) as error:
        return _obstruction(source, target, "smith-descent-failed", str(error))

    induced = InducedGapHomomorphism(
        source_profile,
        target_profile,
        kernel_map,
        smith_map,
        relation_transport,
        displayed,
        "based homomorphism ker_Z(dPhi)/im_Z(dM), with full Smith transports",
    )
    if not induced.verifies(source, target, fm):
        return _obstruction(source, target, "induced-map-replay-failed",
                            "the integral quotient map failed independent replay")
    return GapTransitionCertificate(
        source,
        target,
        map_kind,
        fo,
        fe,
        fm,
        occurrence_images,
        evaluation_images,
        move_images,
        stabilizers,
        evaluation_residual,
        move_residual,
        induced,
        matrices_checked_entrywise=True,
        quotient_formed_after_squares=True,
    )


def certify_gap_transition(
    source: GapTowerObject,
    target: GapTowerObject,
    f_occurrence: object,
    f_evaluation: object,
    f_move: object,
    *,
    map_kind: str = "coordinate-inclusion",
) -> GapTransitionCertificate:
    result = attempt_gap_transition(
        source, target, f_occurrence, f_evaluation, f_move,
        map_kind=map_kind,
    )
    if isinstance(result, TransitionObstruction):
        raise ValueError(f"{result.code}: {result.detail}")
    return result


def identity_gap_transition(value: GapTowerObject) -> GapTransitionCertificate:
    occurrence, evaluation, moves = value.ranks
    return certify_gap_transition(
        value,
        value,
        _identity_snapshot(occurrence),
        _identity_snapshot(evaluation),
        _identity_snapshot(moves),
    )


def compose_gap_transitions(
    first: GapTransitionCertificate,
    second: GapTransitionCertificate,
) -> GapTransitionCertificate:
    """Return ``second o first`` after replaying the shared object."""

    if not first.verifies() or not second.verifies():
        raise ValueError("only verified transitions may be composed")
    if first.target != second.source:
        raise ValueError("the two gap transitions are not composable")
    if first.map_kind != second.map_kind:
        raise ValueError("composition cannot silently change its map kind")
    return certify_gap_transition(
        first.source,
        second.target,
        _multiply(second.f_occurrence, first.f_occurrence),
        _multiply(second.f_evaluation, first.f_evaluation),
        _multiply(second.f_move, first.f_move),
        map_kind=first.map_kind,
    )


@dataclass(frozen=True)
class BoundPosetPersistence:
    """The strict finite chain of bounds actually supplied by Work 83."""

    objects: tuple[GapTowerObject, ...]
    transitions: tuple[GapTransitionCertificate, ...]
    arrows: tuple[tuple[int, int], ...]
    identity_laws: tuple[bool, ...]
    composition_laws: tuple[bool, ...]
    all_chain_squares_commute: bool
    actual_category: str
    fi_module_claimed: bool
    representation_stability_claimed: bool

    @property
    def map_by_arrow(self) -> dict[tuple[int, int], GapTransitionCertificate]:
        return dict(zip(self.arrows, self.transitions))

    def map_for(self, source_index: int,
                target_index: int) -> GapTransitionCertificate:
        try:
            return self.map_by_arrow[(source_index, target_index)]
        except KeyError as error:
            raise ValueError("the requested arrow is outside the proved bound chain") from error

    def verifies(self) -> bool:
        if (type(self.all_chain_squares_commute) is not bool
                or self.all_chain_squares_commute is not True
                or type(self.fi_module_claimed) is not bool
                or type(self.representation_stability_claimed) is not bool
                or any(type(value) is not bool for value in self.identity_laws)
                or any(type(value) is not bool for value in self.composition_laws)
                or not self.objects
                or any(type(value) is not GapTowerObject or not value.verifies()
                       for value in self.objects)):
            return False
        expected_arrows = tuple(
            (source, target)
            for source in range(len(self.objects))
            for target in range(source, len(self.objects))
        )
        if self.arrows != expected_arrows or len(self.transitions) != len(expected_arrows):
            return False
        by_arrow = self.map_by_arrow
        for (source_index, target_index), transition in by_arrow.items():
            if (transition.source != self.objects[source_index]
                    or transition.target != self.objects[target_index]
                    or not transition.verifies()):
                return False
        identity_laws = tuple(
            by_arrow[(index, index)] == identity_gap_transition(value)
            for index, value in enumerate(self.objects)
        )
        composition_laws = tuple(
            compose_gap_transitions(by_arrow[(left, middle)],
                                    by_arrow[(middle, right)])
            == by_arrow[(left, right)]
            for left in range(len(self.objects))
            for middle in range(left, len(self.objects))
            for right in range(middle, len(self.objects))
        )
        return (
            self.identity_laws == identity_laws
            and self.composition_laws == composition_laws
            and all(identity_laws)
            and all(composition_laws)
            and self.all_chain_squares_commute
            and all(_is_zero(item.evaluation_square_residual)
                    and _is_zero(item.move_square_residual)
                    for item in self.transitions)
            and self.actual_category
            == "finite thin bound-poset chain on explicitly supplied locality bounds"
            and not self.fi_module_claimed
            and not self.representation_stability_claimed
        )


def build_bound_poset_persistence(
    objects: Sequence[GapTowerObject],
    consecutive: Sequence[GapTransitionCertificate],
) -> BoundPosetPersistence:
    object_tuple = tuple(objects)
    adjacent = tuple(consecutive)
    if not object_tuple:
        raise ValueError("a persistence chain needs at least one object")
    if len(adjacent) != len(object_tuple) - 1:
        raise ValueError("supply exactly one transition between consecutive objects")
    if any(not object_tuple[index].bound.leq(object_tuple[index + 1].bound)
           for index in range(len(object_tuple) - 1)):
        raise ValueError("the displayed locality bounds do not form an increasing chain")
    for index, transition in enumerate(adjacent):
        if (not transition.verifies()
                or transition.map_kind != "coordinate-inclusion"
                or transition.source != object_tuple[index]
                or transition.target != object_tuple[index + 1]):
            raise ValueError("a consecutive bound transition is absent or invalid")
    maps: dict[tuple[int, int], GapTransitionCertificate] = {}
    for index, value in enumerate(object_tuple):
        maps[(index, index)] = identity_gap_transition(value)
        running = maps[(index, index)]
        for target in range(index + 1, len(object_tuple)):
            running = compose_gap_transitions(running, adjacent[target - 1])
            maps[(index, target)] = running
    arrows = tuple(
        (source, target)
        for source in range(len(object_tuple))
        for target in range(source, len(object_tuple))
    )
    transitions = tuple(maps[arrow] for arrow in arrows)
    identities = tuple(
        maps[(index, index)] == identity_gap_transition(value)
        for index, value in enumerate(object_tuple)
    )
    compositions = tuple(
        compose_gap_transitions(maps[(left, middle)], maps[(middle, right)])
        == maps[(left, right)]
        for left in range(len(object_tuple))
        for middle in range(left, len(object_tuple))
        for right in range(middle, len(object_tuple))
    )
    result = BoundPosetPersistence(
        object_tuple,
        transitions,
        arrows,
        identities,
        compositions,
        all_chain_squares_commute=all(
            _is_zero(item.evaluation_square_residual)
            and _is_zero(item.move_square_residual)
            for item in transitions
        ),
        actual_category=(
            "finite thin bound-poset chain on explicitly supplied locality bounds"
        ),
        fi_module_claimed=False,
        representation_stability_claimed=False,
    )
    if not result.verifies():
        raise AssertionError("the finite bound-poset persistence laws failed")
    return result


@dataclass(frozen=True)
class LayerRelabellingWitness:
    """Label words prove that one displayed coordinate map is a relabelling."""

    layer: str
    source_words: tuple[tuple[str, ...], ...]
    target_words: tuple[tuple[str, ...], ...]
    images: tuple[tuple[int, int], ...]

    def verifies(self, injection: LabelInjection,
                 basis: BasisImageCertificate,
                 source_annotations: tuple[tuple[str, ...], ...],
                 target_annotations: tuple[tuple[str, ...], ...]) -> bool:
        if (self.layer != basis.layer
                or len(self.source_words) != len(basis.source_keys)
                or len(self.target_words) != len(basis.target_keys)
                or self.images != basis.images
                or self.source_words != source_annotations
                or self.target_words != target_annotations):
            return False
        if any(any(label not in injection.source.labels
                   and label not in DISTINGUISHED_CONSTANTS for label in word)
               for word in self.source_words):
            return False
        if any(any(label not in injection.target.labels
                   and label not in DISTINGUISHED_CONSTANTS for label in word)
               for word in self.target_words):
            return False
        def apply(label: str) -> str:
            return label if label in DISTINGUISHED_CONSTANTS else injection.apply(label)
        return all(
            tuple(apply(label) for label in self.source_words[column])
            == self.target_words[row]
            for column, (row, _sign) in enumerate(self.images)
        )


@dataclass(frozen=True)
class LabelledGapMap:
    """One honest finite-label injection with actual degreewise matrices."""

    injection: LabelInjection
    transition: GapTransitionCertificate
    occurrence_words: LayerRelabellingWitness
    evaluation_words: LayerRelabellingWitness
    move_words: LayerRelabellingWitness
    scope: str

    def verifies(self) -> bool:
        if (self.transition.map_kind != "label-coordinate-map"
                or not self.transition.verifies()
                or self.transition.source.finite_labels != self.injection.source
                or self.transition.target.finite_labels != self.injection.target):
            return False
        if any(
            sign != 1
            for basis in (
                self.transition.occurrence_images,
                self.transition.evaluation_images,
                self.transition.move_images,
            )
            for _row, sign in basis.images
        ):
            return False
        source_records = _occurrence_records(self.transition.source.certificate)
        target_records = _occurrence_records(self.transition.target.certificate)

        def relabel(label: str) -> str:
            return (label if label in DISTINGUISHED_CONSTANTS
                    else self.injection.apply(label))

        for source_index, (target_index, _sign) in enumerate(
                self.transition.occurrence_images.images):
            source_patch = source_records[source_index].patch
            target_patch = target_records[target_index].patch
            if (
                source_patch.boundary_vertex_count
                != target_patch.boundary_vertex_count
                or source_patch.cells != target_patch.cells
                or source_patch.outer_interface_cells
                != target_patch.outer_interface_cells
                or tuple(relabel(label) for label in source_patch.vertex_labels)
                != target_patch.vertex_labels
                or source_records[source_index].orientation
                != target_records[target_index].orientation
            ):
                return False
        occurrence_key_images = {
            self.transition.source.occurrence_keys[source_index]:
            self.transition.target.occurrence_keys[target_index]
            for source_index, (target_index, _sign) in enumerate(
                self.transition.occurrence_images.images)
        }
        for source_index, (target_index, _sign) in enumerate(
                self.transition.move_images.images):
            source_move = self.transition.source.certificate.moves[source_index]
            target_move = self.transition.target.certificate.moves[target_index]
            if (
                occurrence_key_images[source_move.source_patch_key]
                != target_move.source_patch_key
                or occurrence_key_images[source_move.target_patch_key]
                != target_move.target_patch_key
                or source_move.schema_key != target_move.schema_key
                or source_move.inverse_schema_key != target_move.inverse_schema_key
            ):
                return False
        return (
            self.occurrence_words.verifies(
                self.injection,
                self.transition.occurrence_images,
                self.transition.source.label_words("occurrence"),
                self.transition.target.label_words("occurrence"),
            )
            and self.evaluation_words.verifies(
                self.injection,
                self.transition.evaluation_images,
                self.transition.source.label_words("evaluation"),
                self.transition.target.label_words("evaluation"),
            )
            and self.move_words.verifies(
                self.injection,
                self.transition.move_images,
                self.transition.source.label_words("move"),
                self.transition.target.label_words("move"),
            )
            and self.scope
            == "one declared finite-label injection; no extension to arbitrary FI morphisms"
        )


def certify_labelled_gap_map(
    injection: LabelInjection,
    source: GapTowerObject,
    target: GapTowerObject,
    f_occurrence: object,
    f_evaluation: object,
    f_move: object,
    occurrence_words: LayerRelabellingWitness,
    evaluation_words: LayerRelabellingWitness,
    move_words: LayerRelabellingWitness,
) -> LabelledGapMap:
    if source.finite_labels != injection.source \
            or target.finite_labels != injection.target:
        raise ValueError("the label injection does not match the gap objects")
    transition = certify_gap_transition(
        source, target, f_occurrence, f_evaluation, f_move,
        map_kind="label-coordinate-map",
    )
    result = LabelledGapMap(
        injection,
        transition,
        occurrence_words,
        evaluation_words,
        move_words,
        "one declared finite-label injection; no extension to arbitrary FI morphisms",
    )
    if not result.verifies():
        raise ValueError("the declared matrices are not induced by the label injection")
    return result


@dataclass(frozen=True)
class FIObstruction:
    """Small typed debt blocking promotion of selected maps to an FI functor."""

    code: str
    source: FiniteLabelSet | None
    target: FiniteLabelSet | None
    missing_images: tuple[str, ...] | None
    detail: str
    generic_identity_law_proved: bool
    generic_composition_law_proved: bool
    every_finite_set_object_constructed: bool
    every_injection_map_constructed: bool


@dataclass(frozen=True)
class FIPromotionAudit:
    """Distinguish declared labelled maps from the category FI."""

    labelled_maps: tuple[LabelledGapMap, ...]
    checked_identity_laws: tuple[bool, ...]
    checked_composition_laws: tuple[bool, ...]
    obstruction: FIObstruction
    surviving_category: str
    fi_functor_claimed: bool
    representation_stability_claimed: bool

    def verifies(self) -> bool:
        if any(not value.verifies() for value in self.labelled_maps):
            return False
        if (any(type(value) is not bool for value in self.checked_identity_laws)
                or any(type(value) is not bool for value in self.checked_composition_laws)
                or type(self.fi_functor_claimed) is not bool
                or type(self.representation_stability_claimed) is not bool
                or any(type(getattr(self.obstruction, name)) is not bool for name in (
                    "generic_identity_law_proved",
                    "generic_composition_law_proved",
                    "every_finite_set_object_constructed",
                    "every_injection_map_constructed",
                ))):
            return False
        expected = audit_fi_promotion(self.labelled_maps)
        return self == expected


def _injection_signature(value: LabelInjection) \
        -> tuple[FiniteLabelSet, FiniteLabelSet, tuple[str, ...]]:
    return value.source, value.target, value.images


def _all_injections(source: FiniteLabelSet,
                    target: FiniteLabelSet) -> tuple[tuple[str, ...], ...]:
    if source.cardinality > target.cardinality:
        return tuple()
    return tuple(permutations(target.labels, source.cardinality))


def audit_fi_promotion(
    labelled_maps: Iterable[LabelledGapMap],
) -> FIPromotionAudit:
    maps = tuple(labelled_maps)
    if any(type(value) is not LabelledGapMap or not value.verifies() for value in maps):
        raise ValueError("the FI audit accepts only verified labelled gap maps")
    label_objects = tuple(sorted(
        {item.injection.source for item in maps}
        | {item.injection.target for item in maps},
        key=lambda item: (item.cardinality, item.name, item.labels),
    ))
    signatures = {_injection_signature(item.injection): item for item in maps}
    if len(signatures) != len(maps):
        raise ValueError("a finite labelled subcategory cannot duplicate one injection")
    identities = []
    for labels in label_objects:
        found = signatures.get((labels, labels, labels.labels))
        identities.append(bool(
            found is not None
            and found.transition.source == found.transition.target
            and found.transition.f_occurrence
            == _identity_snapshot(found.transition.source.ranks[0])
            and found.transition.f_evaluation
            == _identity_snapshot(found.transition.source.ranks[1])
            and found.transition.f_move
            == _identity_snapshot(found.transition.source.ranks[2])
        ))
    compositions = []
    for first in maps:
        for second in maps:
            if first.injection.target != second.injection.source:
                continue
            composite = first.injection.then(second.injection)
            found = signatures.get(_injection_signature(composite))
            if (found is None
                    or first.transition.target != second.transition.source):
                compositions.append(False)
                continue
            expected = compose_gap_transitions(
                first.transition, second.transition
            )
            compositions.append(found.transition == expected)

    missing: tuple[FiniteLabelSet, FiniteLabelSet, tuple[str, ...]] | None = None
    for source in label_objects:
        for target in label_objects:
            for images in _all_injections(source, target):
                if (source, target, images) not in signatures:
                    missing = (source, target, images)
                    break
            if missing is not None:
                break
        if missing is not None:
            break
    if not label_objects:
        obstruction = FIObstruction(
            "no-honest-label-object",
            None,
            None,
            None,
            "the bound presentations expose no declared finite atomic label maps",
            False,
            False,
            False,
            False,
        )
    elif missing is not None:
        obstruction = FIObstruction(
            "missing-injection-map",
            missing[0],
            missing[1],
            missing[2],
            "a finite-set injection between displayed objects has no degreewise map",
            False,
            False,
            False,
            False,
        )
    else:
        obstruction = FIObstruction(
            "finite-subcategory-only",
            label_objects[-1],
            None,
            None,
            "all displayed finite maps still give no generic object or morphism law for FI",
            False,
            False,
            False,
            False,
        )
    return FIPromotionAudit(
        maps,
        tuple(identities),
        tuple(compositions),
        obstruction,
        "only the explicitly checked finite-label subcategory, separate from bound persistence",
        fi_functor_claimed=False,
        representation_stability_claimed=False,
    )


@dataclass(frozen=True)
class TransitionBasisCovariance:
    """A commuting conjugacy square prevents basis-dependent map claims."""

    original: GapTransitionCertificate
    rebased: GapTransitionCertificate
    source_change: GapTransitionCertificate
    target_change: GapTransitionCertificate
    occurrence_square: IntegerMatrixSnapshot
    evaluation_square: IntegerMatrixSnapshot
    move_square: IntegerMatrixSnapshot
    kernel_square: IntegerMatrixSnapshot
    smith_square: IntegerMatrixSnapshot
    invariant_profiles_unchanged: bool
    interpretation: str

    def verifies(self) -> bool:
        if (type(self.invariant_profiles_unchanged) is not bool
                or self.invariant_profiles_unchanged is not True
                or any(not item.verifies() for item in (
                self.original, self.rebased, self.source_change,
                self.target_change))):
            return False
        if (self.source_change.map_kind != "signed-permutation-basis-change"
                or self.target_change.map_kind
                != "signed-permutation-basis-change"):
            return False
        if (self.source_change.source != self.original.source
                or self.source_change.target != self.rebased.source
                or self.target_change.source != self.original.target
                or self.target_change.target != self.rebased.target):
            return False
        expected = _basis_covariance_residuals(
            self.original, self.rebased, self.source_change, self.target_change
        )
        invariant = (
            self.original.induced.source_profile
            == self.rebased.induced.source_profile
            and self.original.induced.target_profile
            == self.rebased.induced.target_profile
        )
        return (
            (self.occurrence_square, self.evaluation_square, self.move_square,
             self.kernel_square, self.smith_square) == expected
            and all(_is_zero(item) for item in expected)
            and self.invariant_profiles_unchanged == invariant
            and invariant
            and self.interpretation
            == "the quotient homomorphism is invariant up to the displayed integral basis isomorphisms"
        )


def _basis_covariance_residuals(
    original: GapTransitionCertificate,
    rebased: GapTransitionCertificate,
    source_change: GapTransitionCertificate,
    target_change: GapTransitionCertificate,
) -> tuple[IntegerMatrixSnapshot, ...]:
    raw = tuple(
        _subtract(
            _multiply(rebased.__dict__[name], source_change.__dict__[name]),
            _multiply(target_change.__dict__[name], original.__dict__[name]),
        )
        for name in ("f_occurrence", "f_evaluation", "f_move")
    )
    kernel = _subtract(
        _multiply(rebased.induced.kernel_coordinate_map,
                  source_change.induced.kernel_coordinate_map),
        _multiply(target_change.induced.kernel_coordinate_map,
                  original.induced.kernel_coordinate_map),
    )
    smith = _subtract(
        _multiply(rebased.induced.smith_coordinate_map,
                  source_change.induced.smith_coordinate_map),
        _multiply(target_change.induced.smith_coordinate_map,
                  original.induced.smith_coordinate_map),
    )
    return raw + (kernel, smith)


def certify_transition_basis_covariance(
    original: GapTransitionCertificate,
    rebased: GapTransitionCertificate,
    source_change: GapTransitionCertificate,
    target_change: GapTransitionCertificate,
) -> TransitionBasisCovariance:
    residuals = _basis_covariance_residuals(
        original, rebased, source_change, target_change
    )
    result = TransitionBasisCovariance(
        original,
        rebased,
        source_change,
        target_change,
        *residuals,
        invariant_profiles_unchanged=(
            original.induced.source_profile == rebased.induced.source_profile
            and original.induced.target_profile == rebased.induced.target_profile
        ),
        interpretation=(
            "the quotient homomorphism is invariant up to the displayed integral basis isomorphisms"
        ),
    )
    if not result.verifies():
        raise ValueError("the proposed basis covariance square failed")
    return result


@dataclass(frozen=True)
class GapFunctorProbe:
    """Deterministic exact probes for every public Work-83 functor seam."""

    seed_persistence: BoundPosetPersistence
    all_exact_persistence: BoundPosetPersistence
    labelled_identity: LabelledGapMap
    fi_audit: FIPromotionAudit
    basis_covariance: TransitionBasisCovariance
    wrong_square: TransitionObstruction
    mixed_presentation: TransitionObstruction
    exact_nonclaims: tuple[str, ...]

    def verifies(self) -> bool:
        if (not self.seed_persistence.verifies()
                or not self.all_exact_persistence.verifies()):
            return False
        seed_source = self.seed_persistence.objects[0]
        seed_target = self.seed_persistence.objects[1]
        all_source = self.all_exact_persistence.objects[0]
        expected_wrong = attempt_gap_transition(
            seed_source,
            seed_target,
            _identity_snapshot(seed_source.ranks[0]),
            IntegerMatrixSnapshot.from_rows(((-1,),)),
            _identity_snapshot(seed_source.ranks[2]),
        )
        expected_mixed = attempt_gap_transition(
            seed_source,
            all_source,
            _identity_snapshot(seed_source.ranks[0]),
            _identity_snapshot(seed_source.ranks[1]),
            IntegerMatrixSnapshot.zero(all_source.ranks[2], seed_source.ranks[2]),
        )
        return (
            self.labelled_identity.verifies()
            and self.fi_audit.verifies()
            and self.fi_audit.obstruction.code == "finite-subcategory-only"
            and not self.fi_audit.fi_functor_claimed
            and not self.fi_audit.representation_stability_claimed
            and self.basis_covariance.verifies()
            and self.wrong_square.verifies()
            and self.wrong_square == expected_wrong
            and self.mixed_presentation.verifies()
            and self.mixed_presentation == expected_mixed
            and self.exact_nonclaims == (
                "three nested bounds are a finite persistence object, not an FI functor",
                "basis-dependent Smith coordinates carry their complete transport witnesses",
                "finite gap vanishing does not prove global finite generation",
                "seed, final, and AllExact presentation parameters remain distinct",
                "no representation-stability or unbounded-stabilization claim is made",
            )
        )


def _identity_for_ranks(source: GapTowerObject,
                        target: GapTowerObject) -> GapTransitionCertificate:
    if source.ranks != target.ranks:
        raise ValueError("the deterministic fixture expected literally equal module ranks")
    occurrence, evaluation, moves = source.ranks
    return certify_gap_transition(
        source,
        target,
        _identity_snapshot(occurrence),
        _identity_snapshot(evaluation),
        _identity_snapshot(moves),
    )


def _fixture_basis_automorphism(value: GapTowerObject) \
        -> GapTransitionCertificate:
    # The first two occurrence coordinates have the same evaluation value.
    # Swapping them exchanges and negates the two parity-move columns.
    occurrence = IntegerMatrixSnapshot.from_rows((
        (0, 1, 0, 0),
        (1, 0, 0, 0),
        (0, 0, 1, 0),
        (0, 0, 0, 1),
    ))
    evaluation = _identity_snapshot(1)
    moves = IntegerMatrixSnapshot.from_rows(((0, -1), (-1, 0)))
    return certify_gap_transition(
        value,
        value,
        occurrence,
        evaluation,
        moves,
        map_kind="signed-permutation-basis-change",
    )


def build_gap_functor_probe() -> GapFunctorProbe:
    """Build the core panel and independently certify both finite towers.

    The kernel module owns the finite presentations.  This module constructs
    every arrow explicitly; it never asks the kernel module for a functor or
    infers a transition from equal ranks.
    """

    from .kernel_gap import build_kernel_gap_fixture_panel

    panel = build_kernel_gap_fixture_panel()
    if not panel.verifies():
        raise AssertionError("the core kernel-gap fixture failed before functor replay")
    labels = FiniteLabelSet("fixture atomic labels", panel.bounds[0].labels.atomic_tokens)
    seed_objects = tuple(
        build_gap_tower_object(
            f"seed-bound-{index}",
            gap,
            finite_labels=labels,
            presentation_family="fixture-seed-tower",
            evaluation_label_words=((),),
        )
        for index, gap in enumerate(panel.seed_gaps)
    )
    all_objects = tuple(
        build_gap_tower_object(
            f"all-exact-bound-{index}",
            gap,
            finite_labels=labels,
            presentation_family="fixture-all-exact-tower",
            evaluation_label_words=((),),
        )
        for index, gap in enumerate(panel.all_exact_gaps)
    )
    seed_adjacent = tuple(
        _identity_for_ranks(seed_objects[index], seed_objects[index + 1])
        for index in range(2)
    )
    all_adjacent = tuple(
        _identity_for_ranks(all_objects[index], all_objects[index + 1])
        for index in range(2)
    )
    seed_persistence = build_bound_poset_persistence(seed_objects, seed_adjacent)
    all_persistence = build_bound_poset_persistence(all_objects, all_adjacent)

    first = seed_objects[0]
    identity_injection = LabelInjection.identity(labels)
    identity_transition = certify_gap_transition(
        first,
        first,
        _identity_snapshot(first.ranks[0]),
        _identity_snapshot(first.ranks[1]),
        _identity_snapshot(first.ranks[2]),
        map_kind="label-coordinate-map",
    )
    occurrence_words = first.occurrence_label_words
    occurrence_witness = LayerRelabellingWitness(
            "occurrence", occurrence_words, occurrence_words,
            identity_transition.occurrence_images.images,
        )
    evaluation_witness = LayerRelabellingWitness(
            "evaluation", first.label_words("evaluation"),
            first.label_words("evaluation"),
            identity_transition.evaluation_images.images,
        )
    move_witness = LayerRelabellingWitness(
            "move", first.label_words("move"), first.label_words("move"),
            identity_transition.move_images.images,
        )
    labelled_identity = certify_labelled_gap_map(
        identity_injection,
        first,
        first,
        identity_transition.f_occurrence,
        identity_transition.f_evaluation,
        identity_transition.f_move,
        occurrence_witness,
        evaluation_witness,
        move_witness,
    )
    fi_audit = audit_fi_promotion((labelled_identity,))

    original = seed_adjacent[0]
    source_change = _fixture_basis_automorphism(seed_objects[0])
    target_change = _fixture_basis_automorphism(seed_objects[1])
    basis_covariance = certify_transition_basis_covariance(
        original, original, source_change, target_change
    )

    bad_evaluation = IntegerMatrixSnapshot.from_rows(((-1,),))
    wrong_square = attempt_gap_transition(
        seed_objects[0],
        seed_objects[1],
        _identity_snapshot(first.ranks[0]),
        bad_evaluation,
        _identity_snapshot(first.ranks[2]),
    )
    if (not isinstance(wrong_square, TransitionObstruction)
            or not wrong_square.verifies()):
        raise AssertionError("the equal-rank wrong-square attack was accepted")
    mixed_presentation = attempt_gap_transition(
        seed_objects[0],
        all_objects[0],
        _identity_snapshot(first.ranks[0]),
        _identity_snapshot(first.ranks[1]),
        IntegerMatrixSnapshot.zero(all_objects[0].ranks[2], first.ranks[2]),
    )
    if (not isinstance(mixed_presentation, TransitionObstruction)
            or not mixed_presentation.verifies()):
        raise AssertionError("seed and AllExact presentations acquired an arrow")

    result = GapFunctorProbe(
        seed_persistence,
        all_persistence,
        labelled_identity,
        fi_audit,
        basis_covariance,
        wrong_square,
        mixed_presentation,
        (
            "three nested bounds are a finite persistence object, not an FI functor",
            "basis-dependent Smith coordinates carry their complete transport witnesses",
            "finite gap vanishing does not prove global finite generation",
            "seed, final, and AllExact presentation parameters remain distinct",
            "no representation-stability or unbounded-stabilization claim is made",
        ),
    )
    if not result.verifies():
        raise AssertionError("the deterministic gap-functor probe failed replay")
    return result
