"""Semantic macrofaces, independent face weights, and correction complexes
(theory-1.md Stage II: §11.1, §11.2, §11.3).

Stage I (``apoly.core``) showed that active variable-carrying faces are
*rigid* under face-sum semantics: ordinary stellar/barycentric subdivision
has nonzero defect (§10) and there are no nontrivial value-preserving local
moves on variable-only regions (exp07).  The theory offers three remedies,
implemented here as first-class operations on a richer object:

§11.1  *Semantic macrofaces.*  Keep a coarse semantic complex ``S`` carrying
       the arithmetic; a triangulation ``T`` refines ``S`` for geometry.
       Subdivision alters ``T``, leaves ``S`` and ``Phi`` untouched.

§11.2  *Independent face weights.*  Each semantic face ``F`` carries an
       explicit weight ``mu(F) in ZZ[X]`` (not necessarily a vertex product).
       Subdividing ``F`` into ``F_i`` only requires ``sum mu(F_i) = mu(F)``
       (eq. 22).  This is the cohomological "transfer" view.

§11.3  *Correction complexes.*  Any subdivision defect ``M - S`` can be
       realized as a zero-port complex and attached, restoring ``Phi``.

At this weighted layer, two complexes of the same value admit a certified
path made from weight-preserving face replacements, zero-face insertion or
removal, and renaming.  The endpoint contract is
:func:`structural_endpoint_equivalent`: the name, face order, vertex labels,
and triangulations are literal, while polynomial weights are compared after
exact symbolic expansion.  This is a theorem about this deliberately broad
macroface move system, not about the Stage-I face-sum moves or the unrestricted
rewrite presentation of theory-1.md Open Q 25.10.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from numbers import Number
from typing import Iterable, Sequence

import sympy as sp

from .core import ArithComplex, _face_monomial_and_sign, phi

__all__ = [
    "SemanticFace",
    "WeightedComplex",
    "FaceSnapshot",
    "MacroMoveCertificate",
    "MergeFacesCertificate",
    "SplitFaceCertificate",
    "AddZeroFaceCertificate",
    "RemoveZeroFaceCertificate",
    "PermuteFacesCertificate",
    "RenameComplexCertificate",
    "RedecorateFaceCertificate",
    "InverseCertificate",
    "structural_endpoint_equivalent",
    "make_merge_certificate",
    "make_split_certificate",
    "make_add_zero_certificate",
    "make_remove_zero_certificate",
    "make_permutation_certificate",
    "make_rename_certificate",
    "make_redecoration_certificate",
    "replay_certificates",
    "replay_certificate_trace",
    "invert_certificates",
    "verify_connectivity_certificate",
    "certified_connectivity_sequence",
    "from_arith",
    "barycentric_subdivide_triangulation",
    "split_face_weighted",
    "merge_faces",
    "add_zero_scaffolding",
    "attach_correction",
    "realize_weighted",
    "connectivity_sequence",
    "fiber_connected_via_macrofaces",
]


def _freeze_label_data(value):
    """Canonicalize supported label data to a recursively immutable value.

    Stage-I labels are integers or SymPy symbols.  The macroface layer also
    permits textual decoration and finite tuple/list composites used by the
    experiments.  Lists are copied to tuples recursively; unsupported custom
    mutable objects are rejected instead of being aliased into a supposedly
    frozen inverse witness.
    """
    if value is None or isinstance(value, (str, bytes, sp.Basic)):
        return value
    # Built-in numeric scalars are immutable.  Other Number implementations
    # (NumPy/Sage numbers, for example) are accepted only after SymPy turns
    # them into a known immutable Basic value.  Returning an arbitrary Number
    # subclass by identity would let mutable state alias into a frozen witness.
    if isinstance(value, (bool, int, float, complex)):
        return value
    if isinstance(value, Number):
        try:
            frozen = sp.sympify(value)
        except (TypeError, ValueError, sp.SympifyError) as exc:
            raise TypeError("numeric face label is not exactly canonicalizable") from exc
        if not isinstance(frozen, sp.Basic):
            raise TypeError("numeric face label did not canonicalize immutably")
        return frozen
    if isinstance(value, (tuple, list)):
        return tuple(_freeze_label_data(item) for item in value)
    raise TypeError(
        "semantic-face labels must be immutable scalar data or finite "
        f"tuple/list composites; got {type(value).__name__}"
    )


@dataclass
class SemanticFace:
    """One semantic face of a :class:`WeightedComplex`.

    ``vertex_labels`` is the cyclic label list (carries geometric/strategic
    info; the 0/1/-1 vertices).  Scalar/text labels and finite tuple/list
    composites are canonicalized recursively to immutable data.  ``weight``
    is the independent polynomial
    weight ``mu(F)`` (§11.2); it defaults to the vertex product ``m(F)``
    (Stage-I semantics) but may be overridden freely.  ``triangulation`` is
    an optional list of triangles (label triples) refining the face — used
    to demonstrate §11.1 (subdividing T leaves weight and Phi untouched).
    """
    vertex_labels: tuple = ()
    weight: sp.Expr = sp.Integer(0)
    triangulation: list[tuple] = field(default_factory=list)

    def __post_init__(self) -> None:
        # Keep the triangulation container mutable for refinement operations,
        # but ensure every stored label atom is recursively immutable.  This
        # also detaches a face from mutable lists supplied by its caller.
        self.vertex_labels = tuple(
            _freeze_label_data(label) for label in self.vertex_labels
        )
        self.weight = sp.expand(sp.sympify(self.weight))
        self.triangulation = [
            tuple(_freeze_label_data(label) for label in triangle)
            for triangle in self.triangulation
        ]

    def product_value(self) -> sp.Expr:
        """The Stage-I vertex-product value ``m(F) = prod ell(v)``."""
        out: sp.Expr = sp.Integer(1)
        for lbl in self.vertex_labels:
            out = out * lbl
        return sp.expand(out)


@dataclass
class WeightedComplex:
    """A semantic macroface complex (§11.1, §11.2).

    ``Phi(WC) = sum_F mu(F)`` over semantic faces.  Operations below are
    each *sound*: they preserve ``Phi``.
    """
    faces: list[SemanticFace] = field(default_factory=list)
    name: str = ""

    def value(self) -> sp.Expr:
        total: sp.Expr = sp.Integer(0)
        for f in self.faces:
            total = total + f.weight
        return sp.expand(total)

    def num_active(self) -> int:
        return sum(1 for f in self.faces if sp.expand(f.weight) != 0)

    def nonzero_weights(self) -> list[sp.Expr]:
        return sorted((sp.expand(f.weight) for f in self.faces
                       if sp.expand(f.weight) != 0),
                      key=lambda e: str(e))

    def copy(self) -> "WeightedComplex":
        return WeightedComplex(
            faces=[SemanticFace(vertex_labels=f.vertex_labels,
                                weight=sp.expand(f.weight),
                                triangulation=list(f.triangulation))
                   for f in self.faces],
            name=self.name,
        )


# ---- exact endpoint contract and reversible move certificates -----------

def _weight_equal(left: sp.Expr, right: sp.Expr) -> bool:
    """Exact equality for the polynomial weights used by this module."""
    return sp.expand(sp.sympify(left) - sp.sympify(right)) == 0


@dataclass(frozen=True)
class FaceSnapshot:
    """Immutable, replay-safe snapshot of a semantic face.

    Move certificates store snapshots rather than mutable
    :class:`SemanticFace` objects.  Thus a caller cannot accidentally destroy
    the data needed to undo a merge, split, or zero-face removal by mutating a
    face after the certificate has been issued.
    """

    vertex_labels: tuple = ()
    weight: sp.Expr = sp.Integer(0)
    triangulation: tuple[tuple, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "vertex_labels",
            tuple(_freeze_label_data(label) for label in self.vertex_labels),
        )
        object.__setattr__(self, "weight", sp.expand(sp.sympify(self.weight)))
        object.__setattr__(
            self,
            "triangulation",
            tuple(
                tuple(_freeze_label_data(label) for label in triangle)
                for triangle in self.triangulation
            ),
        )

    @classmethod
    def from_face(cls, face: SemanticFace) -> "FaceSnapshot":
        if not isinstance(face, SemanticFace):
            raise TypeError("a face snapshot requires a SemanticFace")
        return cls(
            vertex_labels=face.vertex_labels,
            weight=face.weight,
            triangulation=face.triangulation,
        )

    def to_face(self) -> SemanticFace:
        return SemanticFace(
            vertex_labels=tuple(self.vertex_labels),
            weight=sp.expand(self.weight),
            triangulation=[tuple(tri) for tri in self.triangulation],
        )

    def equivalent_to_face(self, face: SemanticFace) -> bool:
        if not isinstance(face, SemanticFace):
            return False
        try:
            return self.equivalent(FaceSnapshot.from_face(face))
        except (TypeError, ValueError):
            return False

    def equivalent(self, other: "FaceSnapshot") -> bool:
        if not isinstance(other, FaceSnapshot):
            return False
        return (
            self.vertex_labels == other.vertex_labels
            and _weight_equal(self.weight, other.weight)
            and self.triangulation == other.triangulation
        )


def structural_endpoint_equivalent(left: WeightedComplex,
                                   right: WeightedComplex) -> bool:
    """Return whether two weighted complexes have the same endpoint data.

    This is the public Work-47 endpoint contract.  It requires:

    * literal equality of the complex name;
    * the same number and order of semantic faces;
    * literal equality of each face's vertex-label tuple and triangulation;
    * exact polynomial equality of corresponding weights after expansion.

    In particular this predicate does *not* identify permutations, renamings,
    or redecoration merely because ``Phi`` agrees.  Those changes require
    explicit certified moves below.
    """
    return (
        left.name == right.name
        and len(left.faces) == len(right.faces)
        and all(
            FaceSnapshot.from_face(a).equivalent(FaceSnapshot.from_face(b))
            for a, b in zip(left.faces, right.faces)
        )
    )


class MacroMoveCertificate(ABC):
    """A typed, replayable, reversible certificate for one macroface move."""

    @property
    @abstractmethod
    def description(self) -> str:
        """Human-readable move name used in experiment traces."""

    @abstractmethod
    def apply(self, source: WeightedComplex) -> WeightedComplex:
        """Replay the move after checking its required local witness."""

    @abstractmethod
    def undo(self, target: WeightedComplex) -> WeightedComplex:
        """Replay the inverse, rejecting an endpoint that differs."""

    def inverse(self) -> "MacroMoveCertificate":
        """Return a typed certificate whose forward direction is ``undo``."""
        return InverseCertificate(self)


def _require_face(source: WeightedComplex, index: int,
                  expected: FaceSnapshot, role: str) -> None:
    _require_snapshot(expected, f"{role} witness")
    if index < 0 or index >= len(source.faces):
        raise ValueError(f"{role} face index {index} is out of range")
    if not expected.equivalent_to_face(source.faces[index]):
        raise ValueError(f"{role} face at index {index} does not match certificate")


def _require_snapshot(value, role: str) -> None:
    if not isinstance(value, FaceSnapshot):
        raise TypeError(f"{role} must be a FaceSnapshot")


def _require_conservation(before: Iterable[FaceSnapshot],
                          after: Iterable[FaceSnapshot]) -> None:
    before_items = tuple(before)
    after_items = tuple(after)
    for face in before_items:
        _require_snapshot(face, "pre-move face")
    for face in after_items:
        _require_snapshot(face, "post-move face")
    before_weight = sp.expand(
        sum((face.weight for face in before_items), sp.Integer(0))
    )
    after_weight = sp.expand(
        sum((face.weight for face in after_items), sp.Integer(0))
    )
    if not _weight_equal(before_weight, after_weight):
        raise ValueError(
            "certificate violates weight conservation: "
            f"before={before_weight}, after={after_weight}"
        )


@dataclass(frozen=True)
class MergeFacesCertificate(MacroMoveCertificate):
    """Merge two faces while retaining both discarded decorated faces."""

    low_index: int
    high_index: int
    low_face: FaceSnapshot
    high_face: FaceSnapshot
    merged_face: FaceSnapshot

    @property
    def description(self) -> str:
        return f"merge faces {self.low_index},{self.high_index}"

    def _validate(self) -> None:
        if self.low_index < 0 or self.high_index <= self.low_index:
            raise ValueError("merge certificate requires 0 <= low_index < high_index")
        _require_conservation((self.low_face, self.high_face), (self.merged_face,))

    def apply(self, source: WeightedComplex) -> WeightedComplex:
        self._validate()
        _require_face(source, self.low_index, self.low_face, "merge low")
        _require_face(source, self.high_index, self.high_face, "merge high")
        out = source.copy()
        out.faces[self.low_index] = self.merged_face.to_face()
        out.faces.pop(self.high_index)
        return out

    def undo(self, target: WeightedComplex) -> WeightedComplex:
        self._validate()
        _require_face(target, self.low_index, self.merged_face, "inverse merge")
        if self.high_index > len(target.faces):
            raise ValueError("inverse merge insertion index is out of range")
        out = target.copy()
        out.faces[self.low_index] = self.low_face.to_face()
        out.faces.insert(self.high_index, self.high_face.to_face())
        return out


@dataclass(frozen=True)
class SplitFaceCertificate(MacroMoveCertificate):
    """Replace one face by an ordered tuple, retaining its exact parent."""

    index: int
    parent: FaceSnapshot
    children: tuple[FaceSnapshot, ...]

    @property
    def description(self) -> str:
        return f"split face {self.index} into {len(self.children)} decorated children"

    def _validate(self) -> None:
        if self.index < 0:
            raise ValueError("split certificate index must be nonnegative")
        _require_snapshot(self.parent, "split parent")
        if not isinstance(self.children, tuple):
            raise TypeError("split children must be a tuple of FaceSnapshot values")
        if not self.children:
            raise ValueError("use RemoveZeroFaceCertificate for an empty split")
        _require_conservation((self.parent,), self.children)

    def apply(self, source: WeightedComplex) -> WeightedComplex:
        self._validate()
        _require_face(source, self.index, self.parent, "split parent")
        out = source.copy()
        out.faces[self.index:self.index + 1] = [child.to_face()
                                                  for child in self.children]
        return out

    def undo(self, target: WeightedComplex) -> WeightedComplex:
        self._validate()
        end = self.index + len(self.children)
        if end > len(target.faces):
            raise ValueError("inverse split child range is out of range")
        actual = target.faces[self.index:end]
        if not all(expected.equivalent_to_face(face)
                   for expected, face in zip(self.children, actual)):
            raise ValueError("inverse split children do not match certificate")
        out = target.copy()
        out.faces[self.index:end] = [self.parent.to_face()]
        return out


@dataclass(frozen=True)
class AddZeroFaceCertificate(MacroMoveCertificate):
    """Insert one fully recorded zero-weight face."""

    index: int
    face: FaceSnapshot

    @property
    def description(self) -> str:
        return f"add zero face at {self.index}"

    def _validate(self) -> None:
        if self.index < 0:
            raise ValueError("zero-face insertion index must be nonnegative")
        _require_snapshot(self.face, "zero-face insertion witness")
        if not _weight_equal(self.face.weight, 0):
            raise ValueError("only a zero-weight face is zero scaffolding")

    def apply(self, source: WeightedComplex) -> WeightedComplex:
        self._validate()
        if self.index > len(source.faces):
            raise ValueError("zero-face insertion index is out of range")
        out = source.copy()
        out.faces.insert(self.index, self.face.to_face())
        return out

    def undo(self, target: WeightedComplex) -> WeightedComplex:
        self._validate()
        _require_face(target, self.index, self.face, "inverse zero insertion")
        out = target.copy()
        out.faces.pop(self.index)
        return out


@dataclass(frozen=True)
class RemoveZeroFaceCertificate(MacroMoveCertificate):
    """Remove one zero-weight face while retaining all discarded decoration."""

    index: int
    face: FaceSnapshot

    @property
    def description(self) -> str:
        return f"remove zero face at {self.index}"

    def _validate(self) -> None:
        if self.index < 0:
            raise ValueError("zero-face removal index must be nonnegative")
        _require_snapshot(self.face, "zero-face removal witness")
        if not _weight_equal(self.face.weight, 0):
            raise ValueError("cannot remove a nonzero-weight face as scaffolding")

    def apply(self, source: WeightedComplex) -> WeightedComplex:
        self._validate()
        _require_face(source, self.index, self.face, "zero removal")
        out = source.copy()
        out.faces.pop(self.index)
        return out

    def undo(self, target: WeightedComplex) -> WeightedComplex:
        self._validate()
        if self.index > len(target.faces):
            raise ValueError("inverse zero removal insertion index is out of range")
        out = target.copy()
        out.faces.insert(self.index, self.face.to_face())
        return out


@dataclass(frozen=True)
class PermuteFacesCertificate(MacroMoveCertificate):
    """Reorder faces explicitly; ``order[k]`` is the old index at new ``k``."""

    before: tuple[FaceSnapshot, ...]
    order: tuple[int, ...]

    @property
    def description(self) -> str:
        return f"permute faces by {self.order}"

    def _validate(self) -> None:
        if not isinstance(self.before, tuple):
            raise TypeError("permutation witness must be a tuple of snapshots")
        for face in self.before:
            _require_snapshot(face, "permutation witness")
        if not isinstance(self.order, tuple):
            raise TypeError("face order must be a tuple")
        if sorted(self.order) != list(range(len(self.before))):
            raise ValueError("face order is not a permutation")

    def _after(self) -> tuple[FaceSnapshot, ...]:
        return tuple(self.before[index] for index in self.order)

    @staticmethod
    def _matches(source: WeightedComplex,
                 snapshots: tuple[FaceSnapshot, ...]) -> bool:
        return len(source.faces) == len(snapshots) and all(
            snapshot.equivalent_to_face(face)
            for snapshot, face in zip(snapshots, source.faces)
        )

    def apply(self, source: WeightedComplex) -> WeightedComplex:
        self._validate()
        if not self._matches(source, self.before):
            raise ValueError("permutation source does not match certificate")
        out = source.copy()
        out.faces = [snapshot.to_face() for snapshot in self._after()]
        return out

    def undo(self, target: WeightedComplex) -> WeightedComplex:
        self._validate()
        if not self._matches(target, self._after()):
            raise ValueError("inverse permutation source does not match certificate")
        out = target.copy()
        out.faces = [snapshot.to_face() for snapshot in self.before]
        return out


@dataclass(frozen=True)
class RenameComplexCertificate(MacroMoveCertificate):
    """Record a literal change of the complex name."""

    before: str
    after: str

    @property
    def description(self) -> str:
        return f"rename complex {self.before!r} to {self.after!r}"

    def apply(self, source: WeightedComplex) -> WeightedComplex:
        if source.name != self.before:
            raise ValueError("rename source name does not match certificate")
        out = source.copy()
        out.name = self.after
        return out

    def undo(self, target: WeightedComplex) -> WeightedComplex:
        if target.name != self.after:
            raise ValueError("inverse rename source name does not match certificate")
        out = target.copy()
        out.name = self.before
        return out


@dataclass(frozen=True)
class RedecorateFaceCertificate(MacroMoveCertificate):
    """Change labels/triangulation explicitly while retaining the old face."""

    index: int
    before: FaceSnapshot
    after: FaceSnapshot

    @property
    def description(self) -> str:
        return f"redecorate face {self.index}"

    def _validate(self) -> None:
        if self.index < 0:
            raise ValueError("redecoration index must be nonnegative")
        _require_snapshot(self.before, "redecoration source")
        _require_snapshot(self.after, "redecoration target")
        _require_conservation((self.before,), (self.after,))

    def apply(self, source: WeightedComplex) -> WeightedComplex:
        self._validate()
        _require_face(source, self.index, self.before, "redecoration")
        out = source.copy()
        out.faces[self.index] = self.after.to_face()
        return out

    def undo(self, target: WeightedComplex) -> WeightedComplex:
        self._validate()
        _require_face(target, self.index, self.after, "inverse redecoration")
        out = target.copy()
        out.faces[self.index] = self.before.to_face()
        return out


@dataclass(frozen=True)
class InverseCertificate(MacroMoveCertificate):
    """The inverse direction of an existing certificate."""

    forward: MacroMoveCertificate

    @property
    def description(self) -> str:
        if not isinstance(self.forward, MacroMoveCertificate):
            raise TypeError("inverse witness must be a MacroMoveCertificate")
        return f"inverse({self.forward.description})"

    def apply(self, source: WeightedComplex) -> WeightedComplex:
        if not isinstance(self.forward, MacroMoveCertificate):
            raise TypeError("inverse witness must be a MacroMoveCertificate")
        return self.forward.undo(source)

    def undo(self, target: WeightedComplex) -> WeightedComplex:
        if not isinstance(self.forward, MacroMoveCertificate):
            raise TypeError("inverse witness must be a MacroMoveCertificate")
        return self.forward.apply(target)

    def inverse(self) -> MacroMoveCertificate:
        return self.forward


def make_merge_certificate(wc: WeightedComplex, i: int,
                           j: int) -> MergeFacesCertificate:
    """Construct a merge certificate for the current decorated faces."""
    if i == j:
        raise ValueError("cannot merge a face with itself")
    low, high = sorted((i, j))
    if low < 0 or high >= len(wc.faces):
        raise IndexError("merge face index is out of range")
    low_face = FaceSnapshot.from_face(wc.faces[low])
    high_face = FaceSnapshot.from_face(wc.faces[high])
    merged = FaceSnapshot(
        vertex_labels=(1,),
        weight=sp.expand(low_face.weight + high_face.weight),
        triangulation=(),
    )
    return MergeFacesCertificate(low, high, low_face, high_face, merged)


def make_split_certificate(wc: WeightedComplex, index: int,
                           children: Sequence[SemanticFace | FaceSnapshot]
                           ) -> SplitFaceCertificate:
    """Construct a conserving decorated split certificate."""
    if index < 0 or index >= len(wc.faces):
        raise IndexError("split face index is out of range")
    snapshots = tuple(
        child if isinstance(child, FaceSnapshot) else FaceSnapshot.from_face(child)
        for child in children
    )
    cert = SplitFaceCertificate(index, FaceSnapshot.from_face(wc.faces[index]),
                                snapshots)
    cert._validate()
    return cert


def make_add_zero_certificate(wc: WeightedComplex, face: SemanticFace,
                              index: int | None = None
                              ) -> AddZeroFaceCertificate:
    """Construct a certificate inserting ``face`` at ``index`` (or the end)."""
    position = len(wc.faces) if index is None else index
    cert = AddZeroFaceCertificate(position, FaceSnapshot.from_face(face))
    cert._validate()
    if position > len(wc.faces):
        raise IndexError("zero-face insertion index is out of range")
    return cert


def make_remove_zero_certificate(wc: WeightedComplex,
                                 index: int) -> RemoveZeroFaceCertificate:
    """Construct a certificate removing and retaining one zero face."""
    if index < 0 or index >= len(wc.faces):
        raise IndexError("zero-face removal index is out of range")
    cert = RemoveZeroFaceCertificate(index, FaceSnapshot.from_face(wc.faces[index]))
    cert._validate()
    return cert


def make_permutation_certificate(wc: WeightedComplex,
                                 order: Sequence[int]
                                 ) -> PermuteFacesCertificate:
    """Construct a certificate for an explicit face permutation."""
    cert = PermuteFacesCertificate(
        tuple(FaceSnapshot.from_face(face) for face in wc.faces), tuple(order)
    )
    cert._validate()
    return cert


def make_rename_certificate(wc: WeightedComplex,
                            new_name: str) -> RenameComplexCertificate:
    """Construct a certificate recording an explicit name change."""
    return RenameComplexCertificate(wc.name, new_name)


def make_redecoration_certificate(wc: WeightedComplex, index: int,
                                  face: SemanticFace
                                  ) -> RedecorateFaceCertificate:
    """Construct an exact weight-preserving face redecoration certificate."""
    if index < 0 or index >= len(wc.faces):
        raise IndexError("redecoration face index is out of range")
    cert = RedecorateFaceCertificate(
        index, FaceSnapshot.from_face(wc.faces[index]), FaceSnapshot.from_face(face)
    )
    cert._validate()
    return cert


def replay_certificates(source: WeightedComplex,
                        certificates: Iterable[MacroMoveCertificate]
                        ) -> WeightedComplex:
    """Replay ``certificates`` in order and return the final complex."""
    current = source.copy()
    for certificate in certificates:
        if not isinstance(certificate, MacroMoveCertificate):
            raise TypeError("all macro moves must be MacroMoveCertificate instances")
        current = certificate.apply(current)
    return current


def replay_certificate_trace(source: WeightedComplex,
                             certificates: Iterable[MacroMoveCertificate]
                             ) -> list[tuple[str, WeightedComplex]]:
    """Replay certificates and return ``[(\"start\", source), ...]`` states."""
    current = source.copy()
    trace = [("start", current.copy())]
    for certificate in certificates:
        if not isinstance(certificate, MacroMoveCertificate):
            raise TypeError("all macro moves must be MacroMoveCertificate instances")
        current = certificate.apply(current)
        trace.append((certificate.description, current.copy()))
    return trace


def invert_certificates(certificates: Iterable[MacroMoveCertificate]
                        ) -> tuple[MacroMoveCertificate, ...]:
    """Return the reverse-ordered, individually inverted certificate path."""
    items = tuple(certificates)
    return tuple(certificate.inverse() for certificate in reversed(items))


# ---- lifting from Stage-I complexes --------------------------------------

def from_arith(K: ArithComplex) -> WeightedComplex:
    """Lift a Stage-I :class:`ArithComplex` to a :class:`WeightedComplex` by
    giving each boundary face its vertex-product weight ``m(F)``.

    ``Phi`` is preserved exactly (the weight *is* the face monomial)."""
    wc = WeightedComplex(name=K.name)
    for face in K.boundary:
        labels = K.face_labels(face)
        sign, mono = _face_monomial_and_sign(labels)
        if sign == 0:
            w = sp.Integer(0)
        else:
            w = sp.expand(sign * mono.to_sympy())
        wc.faces.append(SemanticFace(vertex_labels=tuple(labels), weight=w))
    return wc


def realize_weighted(wc: WeightedComplex) -> ArithComplex:
    """Round-trip: realize a :class:`WeightedComplex` as a Stage-I
    :class:`ArithComplex` of monomial pyramids (one glued pyramid per unit
    of |coefficient| over all face weights).  ``Phi`` preserved."""
    from .construct import realize_glued
    return realize_glued(wc.value(), name=wc.name)


# ---- §11.1  barycentric subdivision of the triangulation -----------------

def _fan_triangulate(labels: tuple) -> list[tuple]:
    """Minimal fan triangulation of a polygon from its first vertex."""
    n = len(labels)
    if n < 3:
        return [labels] if n >= 2 else []
    return [tuple(labels) ] if n == 3 else \
        [(labels[0], labels[i], labels[i + 1]) for i in range(1, n - 1)]


def barycentric_subdivide_triangulation(wc: WeightedComplex) -> WeightedComplex:
    """§11.1 remedy.  Refine every face's triangulation by stellar
    subdivision from a fresh 1-vertex centre (a concrete barycentric-style
    refinement).  The *semantic* faces and their weights ``mu(F)`` are
    untouched, so ``Phi`` is unchanged.

    Concretely each face's triangulation is replaced by a finer fan; this
    models the situation "we needed a finer mesh for computation, but the
    arithmetic lives on the coarse faces" — the cleanest of the §11 remedies.
    """
    out = wc.copy()
    for f in out.faces:
        if not f.triangulation:
            f.triangulation = _fan_triangulate(f.vertex_labels)
        # refine: star each triangle from a 1-labelled centre (1 is invisible
        # to vertex products, so even if weights were recomputed they'd match)
        new_tris: list[tuple] = []
        for tri in f.triangulation:
            if len(tri) == 3:
                new_tris.append((1, tri[0], tri[1]))
                new_tris.append((1, tri[1], tri[2]))
                new_tris.append((1, tri[2], tri[0]))
            else:
                new_tris.append(tri)
        f.triangulation = new_tris
    return out


# ---- §11.2  independent face weights (split / merge) --------------------

def split_face_weighted(wc: WeightedComplex, idx: int,
                        child_weights: Sequence[sp.Expr]) -> WeightedComplex:
    """§11.2 remedy.  Replace semantic face ``idx`` by ``len(child_weights)``
    new semantic faces whose weights are exactly the supplied polynomials,
    required to sum to the original weight (eq. 22):

        mu(F) = sum_i mu(F_i).

    The new faces' vertex geometry is arbitrary scaffolding (we use a single
    1-vertex each — invisible to weights).  ``Phi`` preserved by construction.
    Raises ValueError if the weights do not sum to the original.  This legacy
    state-only helper discards the parent decoration; use
    :func:`make_split_certificate` when inverse replay is required.
    """
    orig = sp.expand(wc.faces[idx].weight)
    s = sp.expand(sum(child_weights))
    if sp.expand(s - orig) != 0:
        raise ValueError(
            f"weighted split violates conservation: sum(children)={s} != "
            f"mu(F)={orig}")
    out = wc.copy()
    out.faces.pop(idx)
    for j, w in enumerate(child_weights):
        out.faces.insert(idx + j, SemanticFace(vertex_labels=(1,),
                                               weight=sp.expand(w)))
    return out


def merge_faces(wc: WeightedComplex, i: int, j: int) -> WeightedComplex:
    """Merge two semantic faces into one whose weight is their sum.

    This is a value-level counterpart of :func:`split_face_weighted`, but the
    returned state alone has forgotten both input decorations and therefore
    is not an inverse certificate.  Use :func:`make_merge_certificate` for a
    replayable reversible move.  ``Phi`` is preserved.
    """
    if i == j:
        raise ValueError("cannot merge a face with itself")
    lo, hi = sorted((i, j))
    out = wc.copy()
    w = sp.expand(out.faces[lo].weight + out.faces[hi].weight)
    out.faces[lo] = SemanticFace(vertex_labels=(1,), weight=w)
    out.faces.pop(hi)
    return out


def add_zero_scaffolding(wc: WeightedComplex, n: int = 1) -> WeightedComplex:
    """Append ``n`` zero-weight semantic faces (scaffolding).  ``Phi``
    unchanged.  Models attaching (0,1,1)-style ports or any killed region."""
    out = wc.copy()
    for _ in range(n):
        out.faces.append(SemanticFace(vertex_labels=(0, 1), weight=sp.Integer(0)))
    return out


# ---- §11.3  correction complexes ----------------------------------------

def attach_correction(wc: WeightedComplex, defect: sp.Expr) -> WeightedComplex:
    """§11.3 remedy.  Suppose a geometric operation changed some face's
    contribution by ``-defect`` (so ``Phi`` dropped by ``defect``).  Attaching
    a correction complex realizing ``defect`` restores ``Phi``.

    At the weighted-macroface level this is simply: append one semantic face
    whose weight is ``defect``.  ``Phi`` is restored exactly.  The geometric
    cost (vertices / active faces) is reported by :func:`realize_weighted` +
    Stage-I counters.
    """
    out = wc.copy()
    out.faces.append(SemanticFace(vertex_labels=(1,), weight=sp.expand(defect)))
    return out


# ---- certified connectivity in the deliberately broad macroface layer ---

def certified_connectivity_sequence(
        wc_a: WeightedComplex, wc_b: WeightedComplex
        ) -> tuple[MacroMoveCertificate, ...]:
    """Construct reversible certificates from ``wc_a`` to ``wc_b``.

    The construction is target-dependent, by design.  When the two endpoints
    have the same multiset of weights it emits an explicit permutation and
    individual redecoration certificates.  Otherwise it merges the source to
    one decorated accumulator and replaces that accumulator by the target's
    *ordered exact face snapshots*.  A zero accumulator is explicitly
    inserted or removed when one endpoint is the empty zero presentation.  A
    final name change is an explicit rename certificate.

    Consequently replay reaches :func:`structural_endpoint_equivalent` to the
    requested target, including repeated weights, zero faces, geometry,
    triangulations, face order, and name.  Every move preserves ``Phi`` and
    every inverse retains the discarded data.  Raises ``ValueError`` when the
    two values differ.

    This broad macroface result does not establish connectivity for the
    Stage-I face-sum moves or for an unrestricted rewrite presentation.
    """
    if not _weight_equal(wc_a.value(), wc_b.value()):
        raise ValueError("Phi differs; complexes are in different fibers")

    current = wc_a.copy()
    certificates: list[MacroMoveCertificate] = []

    def append(certificate: MacroMoveCertificate) -> None:
        nonlocal current
        current = certificate.apply(current)
        certificates.append(certificate)

    target_faces = tuple(FaceSnapshot.from_face(face) for face in wc_b.faces)

    # Deterministically match repeated weights by taking the least unused
    # source index.  Geometry is intentionally *not* part of this matching:
    # any subsequent geometry change is exposed as a redecoration move.
    weight_order: tuple[int, ...] | None = None
    if len(current.faces) == len(target_faces):
        unused = list(range(len(current.faces)))
        matched: list[int] = []
        for target_face in target_faces:
            match = next(
                (index for index in unused
                 if _weight_equal(current.faces[index].weight,
                                  target_face.weight)),
                None,
            )
            if match is None:
                break
            matched.append(match)
            unused.remove(match)
        if len(matched) == len(target_faces):
            weight_order = tuple(matched)

    if weight_order is not None:
        identity = tuple(range(len(current.faces)))
        if weight_order != identity:
            append(make_permutation_certificate(current, weight_order))
        for index, target_face in enumerate(target_faces):
            current_face = FaceSnapshot.from_face(current.faces[index])
            if not current_face.equivalent(target_face):
                append(RedecorateFaceCertificate(index, current_face,
                                                 target_face))
    else:
        # The empty source needs an explicit zero accumulator before it can
        # split into a nonempty zero-sum target.
        if not current.faces and target_faces:
            append(make_add_zero_certificate(
                current,
                SemanticFace(vertex_labels=(), weight=sp.Integer(0),
                             triangulation=[]),
                0,
            ))

        # Merge all source faces into a single accumulator.  Repeatedly
        # merging indices 0 and 1 keeps certificate indices stable and
        # retains all discarded decorations for reverse replay.
        while len(current.faces) > 1:
            append(make_merge_certificate(current, 0, 1))

        if not target_faces:
            if current.faces:
                # Equal endpoint value forces the sole accumulator to have
                # weight zero: this is a literal zero-face removal.
                append(make_remove_zero_certificate(current, 0))
        elif len(target_faces) == 1:
            target_face = target_faces[0]
            current_face = FaceSnapshot.from_face(current.faces[0])
            if not current_face.equivalent(target_face):
                append(RedecorateFaceCertificate(0, current_face, target_face))
        else:
            append(make_split_certificate(current, 0, target_faces))

    if current.name != wc_b.name:
        append(make_rename_certificate(current, wc_b.name))

    if not structural_endpoint_equivalent(current, wc_b):
        # This is an internal contract check, not a value-only fallback.
        raise AssertionError("certified macroface construction missed its endpoint")
    return tuple(certificates)


def connectivity_sequence(wc_a: WeightedComplex, wc_b: WeightedComplex
                          ) -> list[tuple[str, WeightedComplex]]:
    """Compatibility state trace for :func:`certified_connectivity_sequence`.

    The historical return shape ``[(move_name, WeightedComplex), ...]`` is
    retained.  Unlike the pre-Work-47 implementation, the final state is
    structurally endpoint-equivalent to the requested ``wc_b``, rather than
    merely having the same value and nonzero-weight multiset.
    """
    certificates = certified_connectivity_sequence(wc_a, wc_b)
    trace = replay_certificate_trace(wc_a, certificates)
    trace.append(("end", trace[-1][1].copy()))
    return trace


def verify_connectivity_certificate(
        wc_a: WeightedComplex, wc_b: WeightedComplex,
        certificates: Iterable[MacroMoveCertificate]) -> bool:
    """Check exact value preservation, endpoint, and two-way replay.

    Malformed certificates return ``False`` rather than leaking a partial
    replay.  The inverse path must return to the precise structural source.
    """
    try:
        moves = tuple(certificates)
        trace = replay_certificate_trace(wc_a, moves)
        value = wc_a.value()
        if any(not _weight_equal(state.value(), value) for _, state in trace):
            return False
        endpoint = trace[-1][1]
        if not structural_endpoint_equivalent(endpoint, wc_b):
            return False
        returned = replay_certificates(endpoint, invert_certificates(moves))
        return structural_endpoint_equivalent(returned, wc_a)
    except (AttributeError, IndexError, TypeError, ValueError):
        return False


def fiber_connected_via_macrofaces(wc_a: WeightedComplex,
                                   wc_b: WeightedComplex) -> bool:
    """Check the certified path for this broad weighted-macroface move set."""
    try:
        certificates = certified_connectivity_sequence(wc_a, wc_b)
    except ValueError:
        return False
    return verify_connectivity_certificate(wc_a, wc_b, certificates)
