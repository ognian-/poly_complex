"""Typed homology label alphabets and the founding torus square (lineage 2).

Work 2-2 of the ``work2-*`` lineage (charter ``work2-1.md`` §2, §9) freezes
the **label contract** and realizes the **torus square** of §1.1 as certified
data in its four readings::

    vector space H_1(T^2; F_2)  <->  Cayley square of the homology group
        <->  sheet labels of the mod-2 homology cover  <->  four geometric
    cycle classes on the torus

with the symplectic intersection pairing adjoined (a "symplectic homology
space"), both multiplication tables side by side (group algebra versus cup
product), and the first algebra-comparison instance (``e_a -> 1 + alpha`` on
``T^2``, separation at ``RP^2``).

Scope guards (charter §9 nonclaims honored here):

* no ``Phi_M`` on general complexes is defined (path P6, later works);
* no move schemata, no covers of fixtures, no ``K^vee``, no embeddings
  (paths P3/P4/P8/P9);
* labels are *decoration*: nothing here claims any line of the charter §2
  dictionary as a theorem — every line remains a target.

Lineage-1 discipline inherited verbatim:

* this module only *reads* lineage-1 modules (``apoly.core``,
  ``apoly.kernel_gap.IntegerMatrixSnapshot``) and never mutates them;
* exact-matrix discipline of Work 83: boundary matrices are frozen as
  :class:`~apoly.kernel_gap.IntegerMatrixSnapshot` values with digests, the
  chain condition ``d1.d2 = 0`` is checked entry by entry, and every
  certificate is replayable from its raw payload;
* certificate typing of Work 81: fail-closed constructors, ``verifies()``
  replay, no inferred successes;
* anti-forgery gates of Work 79 adopted verbatim where applicable: no check
  consults ``Phi`` or any polynomial-equality oracle; no target-dependent
  selection rule (canonical representatives are chosen by lexicographic
  order alone); every forgery must fail closed with a raised exception, not
  a documented prohibition.

Coefficient typing (charter §2, review repair D2): ``F_2`` is the default and
the only coefficient ring used by the certificates here; the integral
intersection form ``(p,q).(r,s) = ps - qr`` is computed on abstract primitive
lattice vectors and is *orientation-sensitive* (alternating), which the
certificates record honestly rather than hide.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from hashlib import sha256
from itertools import combinations, product
import json
from typing import Iterable, Mapping, Optional, Sequence

from apoly.kernel_gap import IntegerMatrixSnapshot

__all__ = [
    "HomologyLabelError",
    "LABEL_CONTRACT_VERSION",
    "LabelContract",
    "label_contract",
    "LABEL_CONTRACT_TEXT",
    "AlphabetKind",
    "F2Basis",
    "F2Element",
    "F2BasisChange",
    "VertexKind",
    "LabelAlphabet",
    "HLabelledComplex",
    "FlatnessCertificate",
    "ExactnessCertificate",
    "ExactnessKind",
    "EdgeLambdaLabelling",
    "PotentialLabelling",
    "SimplicialSurfaceFixture",
    "torus_grid",
    "rp2_minimal",
    "F2HomologyCertificate",
    "certify_homology_f2",
    "certify_cycle_class",
    "CycleClassWitness",
    "row_loop",
    "col_loop",
    "CayleyCubeCertificate",
    "cayley_commutativity",
    "SheetActionCertificate",
    "TorusSquare",
    "lattice_intersection",
    "primitive_vectors",
    "mod2_intersection_table",
    "geometric_intersection_parity",
    "QuotientMonomialAlgebraF2",
    "torus_cohomology_f2",
    "rp2_cohomology_f2",
    "GroupAlgebraF2",
    "torus_group_algebra_f2",
    "EdgeCochain",
    "coboundary_0",
    "coboundary_1",
    "cup_aw",
    "fundamental_evaluation",
    "cochain_pairing",
    "torus_dual_cocycles",
    "TorusCupTable",
    "torus_cup_table",
    "RP2CupCertificate",
    "rp2_first_cohomology_generator",
    "AlgebraIsomorphismCertificate",
    "torus_ungraded_isomorphism",
    "SquareSpanCertificate",
    "rp2_algebra_separation",
    "intersection_consistency_gate",
    "phi_point",
    "point_regression_gate",
    "point_regression_negative_control",
]


class HomologyLabelError(ValueError):
    """Fail-closed error raised before any homology-label fact is advertised."""


LABEL_CONTRACT_VERSION = "work2-2.label-contract.v1"


# ---------------------------------------------------------------------------
# The frozen label contract (charter work2-1.md §2)
# ---------------------------------------------------------------------------


class AlphabetKind(str, Enum):
    """The three typed label alphabets of the charter."""

    A_GRP = "A_grp: g(v) in H_1(M; F_2)   (potential labels)"
    A_CUP = "A_cup: ell(v) in H^*(M; R')  (cohomology-ring labels)"
    A_ALG = "A_alg: ell(v) in R[H_1(M;F_2)] (group-ring labels)"


class VertexKind(str, Enum):
    SEMANTIC = "semantic"
    MESH = "mesh"


#: Frozen, human-auditable statement of the contract.  The object is data,
#: not prose: the corresponding executable gates are the fail-closed
#: constructors below.
LABEL_CONTRACT_TEXT = (
    "Labels attach to SEMANTIC vertices only; MESH vertices are inert "
    "(Work-80 policy) and a label on a mesh vertex is a constructor error. "
    "F_2 is the default coefficient ring; graded-commutativity signs are "
    "invisible over F_2, so face-level cup products need no ordering "
    "convention.  Z-coefficient A_cup additionally requires a closed "
    "oriented carrier plus a declared ordered-face convention (deferred to "
    "the P6 works, per charter repair D2).  Label equality is structural "
    "and alphabet-relative: two labels are equal only within one alphabet "
    "instance, and a basis change is an explicit transported certificate, "
    "never a silent identification (Work-73 trap).  No check in this module "
    "consults Phi or any polynomial-equality oracle (Work-79 gate); "
    "canonical representatives are chosen by lexicographic order alone; "
    "every forgery fails closed.  No move schema is defined here."
)


@dataclass(frozen=True)
class LabelContract:
    """The Work-2-2 label contract as frozen data."""

    version: str = LABEL_CONTRACT_VERSION
    alphabets: tuple[str, ...] = tuple(kind.value for kind in AlphabetKind)
    coefficient_default: str = "F_2"
    mesh_policy: str = "inert; labels on mesh vertices are rejected"
    anti_forgery_gates: tuple[str, ...] = (
        "no evaluator-oracle guards (Work 79)",
        "no target-dependent canonical selection (Work 79)",
        "no whole-input or list metavariables (no move schemata exist here)",
        "fail-closed constructors: forgeries raise HomologyLabelError",
        "explicit basis-change transport only (Work 73 trap)",
        "inert-mesh enforcement (Work 80 policy)",
    )
    dictionary_status: str = (
        "every line of the charter §2 dictionary (addition = chain addition, "
        "multiplication = cup/intersection, 0 = empty cycle, 1 = fundamental "
        "class, relations = manifold geometry) is a TARGET, not a theorem"
    )

    def verifies(self) -> bool:
        return (
            self.version == LABEL_CONTRACT_VERSION
            and self.coefficient_default == "F_2"
            and len(self.alphabets) == 3
            and all(kind.value in self.alphabets for kind in AlphabetKind)
            and "mesh" in self.mesh_policy
        )

    @property
    def digest(self) -> str:
        payload = (
            self.version,
            self.alphabets,
            self.coefficient_default,
            self.mesh_policy,
            self.anti_forgery_gates,
            self.dictionary_status,
            LABEL_CONTRACT_TEXT,
        )
        return sha256(json.dumps(payload).encode("utf-8")).hexdigest()


def label_contract() -> LabelContract:
    contract = LabelContract()
    if not contract.verifies():
        raise HomologyLabelError("the frozen label contract failed self-replay")
    return contract


# ---------------------------------------------------------------------------
# Named-basis F_2 vector spaces (A_grp values) — the Work-73 trap is closed
# by requiring exact basis identity for equality and for arithmetic.
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class F2Basis:
    """A *named* basis of an F_2 vector space attached to one space name."""

    names: tuple[str, ...]
    space: str

    def __post_init__(self) -> None:
        if type(self.names) is not tuple or not self.names:
            raise HomologyLabelError("an F2Basis needs a nonempty name tuple")
        if any(type(name) is not str or not name for name in self.names):
            raise HomologyLabelError("basis names must be nonempty strings")
        if len(set(self.names)) != len(self.names):
            raise HomologyLabelError("basis names must be distinct")
        if type(self.space) is not str or not self.space:
            raise HomologyLabelError("an F2Basis needs a space name")

    @property
    def rank(self) -> int:
        return len(self.names)

    def element(self, coefficients: Sequence[int]) -> "F2Element":
        return F2Element(self, tuple(coefficients))

    def zero(self) -> "F2Element":
        return F2Element(self, tuple(0 for _ in self.names))

    def from_names(self, names: Iterable[str]) -> "F2Element":
        wanted = tuple(names)
        return F2Element(self, tuple(1 if name in wanted else 0 for name in self.names))


@dataclass(frozen=True)
class F2Element:
    """An element of a *named-basis* F_2 space; equality is basis-relative.

    Two elements with identical coefficient tuples but different bases are
    NOT equal, and addition across bases is a fail-closed error.  This is
    the executable form of the Work-73 guardrail: relabelling homology
    generators is an explicitly certified transport (see
    :class:`F2BasisChange`), never notation.
    """

    basis: F2Basis
    coefficients: tuple[int, ...]

    def __post_init__(self) -> None:
        if type(self.basis) is not F2Basis:
            raise HomologyLabelError("an F2Element needs an exact F2Basis")
        if type(self.coefficients) is not tuple or len(self.coefficients) != self.basis.rank:
            raise HomologyLabelError("coefficients must match the basis rank, in a tuple")
        if any(type(value) is not int or value not in (0, 1) for value in self.coefficients):
            raise HomologyLabelError("coefficients must be exact 0/1 integers")

    def _require_same_basis(self, other: "F2Element") -> None:
        if type(other) is not F2Element or other.basis != self.basis:
            raise HomologyLabelError(
                "F_2 arithmetic is basis-relative: elements of different "
                "named bases must be transported explicitly (Work-73 trap)"
            )

    def __add__(self, other: "F2Element") -> "F2Element":
        self._require_same_basis(other)
        return F2Element(
            self.basis,
            tuple((a + b) % 2 for a, b in zip(self.coefficients, other.coefficients)),
        )

    __sub__ = __add__  # subtraction is addition over F_2

    def __neg__(self) -> "F2Element":
        return self

    def __eq__(self, other: object) -> bool:
        return (
            type(other) is F2Element
            and self.basis == other.basis
            and self.coefficients == other.coefficients
        )

    def __hash__(self) -> int:
        return hash((self.basis.names, self.basis.space, self.coefficients))

    def __repr__(self) -> str:
        if self.is_zero:
            return "0"
        return "+".join(
            name for name, value in zip(self.basis.names, self.coefficients) if value
        )

    @property
    def is_zero(self) -> bool:
        return not any(self.coefficients)

    @property
    def support_names(self) -> tuple[str, ...]:
        return tuple(name for name, value in zip(self.basis.names, self.coefficients) if value)


@dataclass(frozen=True)
class F2BasisChange:
    """An explicit change of basis as a certified F_2-linear transport.

    ``images[i]`` is the image of the i-th domain generator expressed in the
    codomain basis.  Bijectivity is verified by an exact rank check before
    the transport may be used; nothing is ever silently identified.
    """

    domain: F2Basis
    codomain: F2Basis
    images: tuple[F2Element, ...]

    def __post_init__(self) -> None:
        if type(self.domain) is not F2Basis or type(self.codomain) is not F2Basis:
            raise HomologyLabelError("a basis change needs exact F2Basis ends")
        if type(self.images) is not tuple or len(self.images) != self.domain.rank:
            raise HomologyLabelError("a basis change needs one image per domain generator")
        if any(
            type(image) is not F2Element or image.basis != self.codomain for image in self.images
        ):
            raise HomologyLabelError("images must live in the codomain basis")
        columns = [image.coefficients for image in self.images]
        if _f2_rank(columns, self.codomain.rank) != self.domain.rank:
            raise HomologyLabelError("a basis change must be F_2-linear bijective")

    def transport(self, value: F2Element) -> F2Element:
        if type(value) is not F2Element or value.basis != self.domain:
            raise HomologyLabelError("transport needs a domain element")
        out = [0] * self.codomain.rank
        for coefficient, image in zip(value.coefficients, self.images):
            if coefficient:
                out = [(a + b) % 2 for a, b in zip(out, image.coefficients)]
        return F2Element(self.codomain, tuple(out))

    def verify_round_trip(self, inverse: "F2BasisChange", probes: Sequence[F2Element]) -> bool:
        for probe in probes:
            if self.transport(inverse.transport(probe)) != probe:
                return False
        return True


# ---------------------------------------------------------------------------
# Alphabets and H-labelled complexes
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class LabelAlphabet:
    """One typed label alphabet instance (charter §2)."""

    kind: AlphabetKind
    manifold: str
    basis: Optional[F2Basis] = None
    ring: Optional["QuotientMonomialAlgebraF2"] = None
    group_algebra: Optional["GroupAlgebraF2"] = None

    def __post_init__(self) -> None:
        if type(self.kind) is not AlphabetKind:
            raise HomologyLabelError("an alphabet needs an exact AlphabetKind")
        if type(self.manifold) is not str or not self.manifold:
            raise HomologyLabelError("an alphabet needs a manifold name")
        if self.kind is AlphabetKind.A_GRP:
            if type(self.basis) is not F2Basis or "H_1(" not in self.basis.space:
                raise HomologyLabelError("A_grp needs a basis over H_1(M; F_2)")
        elif self.kind is AlphabetKind.A_CUP:
            if type(self.ring) is not QuotientMonomialAlgebraF2:
                raise HomologyLabelError("A_cup needs a presented cohomology ring")
        else:
            if type(self.group_algebra) is not GroupAlgebraF2:
                raise HomologyLabelError("A_alg needs a group algebra")

    @property
    def name(self) -> str:
        return f"{self.kind.name}/{self.manifold}"

    def accepts(self, label: object) -> bool:
        if self.kind is AlphabetKind.A_GRP:
            return type(label) is F2Element and label.basis == self.basis
        if self.kind is AlphabetKind.A_CUP:
            return type(label) is self.ring.Element  # type: ignore[union-attr]
        return type(label) is self.group_algebra.Element  # type: ignore[union-attr]


@dataclass(frozen=True)
class HLabelledComplex:
    """A carrier with typed homology labels on its semantic vertices.

    The carrier is a minimal regular-polygonal 2-complex: ``vertices`` pairs
    (id, kind), ``edges`` unordered vertex pairs, ``faces`` cyclic vertex
    tuples of length >= 3 giving polygonal boundaries in order.  MESH
    vertices are accepted as carrier data (Work-80 policy) but are inert:
    a label on one is a constructor error (gate G2).  No face evaluation is
    performed here — cup-face evaluation ``m(F) = smile ell(v)`` belongs to
    path P6 and is deliberately absent.
    """

    alphabet: LabelAlphabet
    vertices: tuple[tuple[int, VertexKind], ...]
    edges: tuple[tuple[int, int], ...]
    faces: tuple[tuple[int, ...], ...]
    labels: Mapping[int, object]

    def __post_init__(self) -> None:
        if type(self.alphabet) is not LabelAlphabet:
            raise HomologyLabelError("an H-labelled complex needs an exact alphabet")
        ids = [vid for vid, _ in self.vertices]
        if len(set(ids)) != len(ids):
            raise HomologyLabelError("vertex ids must be distinct")
        for vid, kind in self.vertices:
            if type(vid) is not int or vid < 0 or type(kind) is not VertexKind:
                raise HomologyLabelError("vertices must be (int id, VertexKind) pairs")
        normalized_labels = dict(self.labels)
        for edge in self.edges:
            if (
                type(edge) is not tuple
                or len(edge) != 2
                or edge[0] == edge[1]
                or any(vid not in ids for vid in edge)
            ):
                raise HomologyLabelError(
                    "edges must be unordered pairs of distinct vertex ids"
                )
        for face in self.faces:
            if type(face) is not tuple or len(face) < 3 or len(set(face)) != len(face):
                raise HomologyLabelError("faces must be cyclic tuples of distinct vertex ids")
            if any(vid not in ids for vid in face):
                raise HomologyLabelError("a face references an unknown vertex")
        mesh_ids = {vid for vid, kind in self.vertices if kind is VertexKind.MESH}
        for vid, label in normalized_labels.items():
            if vid not in ids:
                raise HomologyLabelError(f"label on unknown vertex {vid}")
            if vid in mesh_ids:
                raise HomologyLabelError(
                    f"mesh vertex {vid} carries a label: the inert-mesh policy "
                    "rejects labels outside semantic vertices (gate G2, Work-80 policy)"
                )
            if not self.alphabet.accepts(label):
                raise HomologyLabelError(
                    f"label {label!r} on vertex {vid} does not belong to "
                    f"alphabet {self.alphabet.name}"
                )

    def semantic_vertex_ids(self) -> tuple[int, ...]:
        return tuple(vid for vid, kind in self.vertices if kind is VertexKind.SEMANTIC)

    def verify_inert_mesh(self) -> bool:
        mesh_ids = {vid for vid, kind in self.vertices if kind is VertexKind.MESH}
        return not (set(self.labels) & mesh_ids)

    def edge_set(self) -> tuple[tuple[int, int], ...]:
        return tuple(sorted(tuple(sorted(edge)) for edge in self.edges))


# ---------------------------------------------------------------------------
# Potentials, edge differences, flatness, exactness (charter §1.3, path P2)
# ---------------------------------------------------------------------------


def _face_edges(face: tuple[int, ...]) -> tuple[tuple[int, int], ...]:
    return tuple(
        tuple(sorted((face[i], face[(i + 1) % len(face)]))) for i in range(len(face))
    )


def _f2_sum(basis: F2Basis, elements: Iterable[F2Element]) -> F2Element:
    total = basis.zero()
    for element in elements:
        total = total + element
    return total


@dataclass(frozen=True)
class FlatnessCertificate:
    """Replayable certificate that sum_{e in boundary F} lambda(e) = 0 for all F.

    One of two witness kinds: derived from explicit potentials
    (``potential_tuple`` populated, flat by telescoping) or attacking a raw
    edge labelling (``lambda_tuple`` populated, flatness actually checked).
    """

    complex_name: str
    vertices: tuple[tuple[int, str], ...]
    edges: tuple[tuple[int, int], ...]
    faces: tuple[tuple[int, ...], ...]
    potential_tuple: tuple[tuple[int, tuple[int, ...]], ...]
    basis_names: tuple[str, ...]
    basis_space: str
    face_sums: tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]
    digest: str
    lambda_tuple: tuple[tuple[tuple[int, int], tuple[int, ...]], ...] = ()

    def verifies(self) -> bool:
        basis = F2Basis(self.basis_names, self.basis_space)
        vertex_ids = [vid for vid, _ in self.vertices]
        for edge in self.edges:
            if any(vid not in vertex_ids for vid in edge):
                return False
        if self.lambda_tuple:
            lam = {edge: basis.element(value) for edge, value in self.lambda_tuple}
            if set(lam) != set(self.edges):
                return False
            for face, recorded_sum in self.face_sums:
                if not basis.element(recorded_sum).is_zero:
                    return False
                total = _f2_sum(basis, (lam[e] for e in _face_edges(face)))
                if total.coefficients != recorded_sum:
                    return False
        else:
            potential = {vid: basis.element(coeffs) for vid, coeffs in self.potential_tuple}
            for face, recorded_sum in self.face_sums:
                if not basis.element(recorded_sum).is_zero:
                    return False
                total = _f2_sum(
                    basis, (potential[u] + potential[v] for u, v in _face_edges(face))
                )
                if total.coefficients != recorded_sum:
                    return False
        return tuple(sorted(face for face, _ in self.face_sums)) == tuple(
            sorted(self.faces)
        )


class ExactnessKind(str, Enum):
    EXACT = "exact (lambda = delta g for an explicit g)"
    NON_EXACT = "flat but non-exact (lambda(z) != 0 on an explicit cycle z)"


@dataclass(frozen=True)
class ExactnessCertificate:
    """Either an explicit potential witness (exact) or an explicit cycle
    witness with a nonzero pairing (non-exact).

    Non-exactness of a flat ``lambda`` is certified by evaluating it on an
    explicit 1-cycle ``z``: a coboundary pairs to zero with every cycle, so
    a nonzero pairing is a fail-closed separation witness.  Both witness
    kinds are replayed from raw data.
    """

    kind: ExactnessKind
    complex_name: str
    basis_names: tuple[str, ...]
    basis_space: str
    g_witness: tuple[tuple[int, tuple[int, ...]], ...] = ()
    cycle_witness: tuple[tuple[int, int], ...] = ()
    cycle_value: tuple[int, ...] = ()

    def verifies_with(self, labelling) -> bool:
        """Replay against either a PotentialLabelling or an EdgeLambdaLabelling."""
        if labelling.name != self.complex_name:
            return False
        basis = labelling.basis
        if (basis.names, basis.space) != (self.basis_names, self.basis_space):
            return False
        if self.kind is ExactnessKind.EXACT:
            g = {vid: basis.element(coeffs) for vid, coeffs in self.g_witness}
            for edge in labelling.edge_set():
                want = labelling.edge_value(edge)
                have = g[edge[0]] + g[edge[1]]
                if want != have:
                    return False
            return True
        cycle_edges = {tuple(sorted(e)) for e in self.cycle_witness}
        total = basis.zero()
        for edge in labelling.edge_set():
            if edge in cycle_edges:
                total = total + labelling.edge_value(edge)
        return not total.is_zero and total.coefficients == self.cycle_value


@dataclass(frozen=True)
class EdgeLambdaLabelling:
    """A raw edge labelling ``lambda: E -> H_1(M; F_2)`` offered as flat.

    This is the object the flatness gate actually attacks: a ``lambda``
    claimed to come from potentials (charter §1.3).  Flatness —
    ``sum_{e in boundary F} lambda(e) = 0`` for every face — is a check,
    not a theorem, and fails closed (gate G1).  Exactness is then the
    question whether ``lambda = delta g`` for an explicit potential ``g``;
    non-exactness is witnessed by an explicit 1-cycle pairing nonzero.
    """

    basis: F2Basis
    vertices: tuple[tuple[int, VertexKind], ...]
    edges: tuple[tuple[int, int], ...]
    faces: tuple[tuple[int, ...], ...]
    lambda_values: tuple[tuple[tuple[int, int], tuple[int, ...]], ...]
    name: str

    def __post_init__(self) -> None:
        if type(self.basis) is not F2Basis:
            raise HomologyLabelError("an edge labelling needs an exact F2Basis")
        ids = [vid for vid, _ in self.vertices]
        if len(set(ids)) != len(ids):
            raise HomologyLabelError("vertex ids must be distinct")
        for vid, kind in self.vertices:
            if type(vid) is not int or vid < 0 or type(kind) is not VertexKind:
                raise HomologyLabelError("vertices must be (int id, VertexKind) pairs")
        for edge in self.edges:
            if (
                type(edge) is not tuple
                or len(edge) != 2
                or edge[0] == edge[1]
                or any(vid not in ids for vid in edge)
            ):
                raise HomologyLabelError("edges must be unordered pairs of distinct vertex ids")
        for face in self.faces:
            if type(face) is not tuple or len(face) < 3 or len(set(face)) != len(face):
                raise HomologyLabelError("faces must be cyclic tuples of distinct vertex ids")
        if len(dict(self.lambda_values)) != len(self.lambda_values):
            raise HomologyLabelError("lambda values must be given once per edge")
        for edge, value in self.lambda_values:
            key = tuple(sorted(edge))
            if key not in {tuple(sorted(e)) for e in self.edges}:
                raise HomologyLabelError(f"lambda given on unknown edge {edge}")
            self.basis.element(value)  # fail closed on malformed values

    # -- structure ---------------------------------------------------------
    def edge_set(self) -> tuple[tuple[int, int], ...]:
        return tuple(sorted(tuple(sorted(edge)) for edge in self.edges))

    def lam(self, edge: tuple[int, int]) -> F2Element:
        table = {tuple(sorted(e)): value for e, value in self.lambda_values}
        key = tuple(sorted(edge))
        if key not in table:
            raise HomologyLabelError(f"lambda not defined on edge {key}")
        return self.basis.element(table[key])

    def edge_value(self, edge: tuple[int, int]) -> F2Element:
        return self.lam(edge)

    # -- certificates ------------------------------------------------------
    def flatness_certificate(self) -> FlatnessCertificate:
        """Fail-closed: raises listing offending faces unless all face sums vanish."""
        bad: list[tuple[int, ...]] = []
        sums: list[tuple[tuple[int, ...], tuple[int, ...]]] = []
        for face in self.faces:
            total = _f2_sum(self.basis, (self.lam(e) for e in _face_edges(face)))
            if not total.is_zero:
                bad.append(face)
            sums.append((face, total.coefficients))
        if bad:
            raise HomologyLabelError(
                f"flatness failed on faces {bad}: a non-flat labelling cannot "
                "be certified flat (anti-forgery gate G1)"
            )
        payload = (
            self.name,
            tuple((vid, kind.value) for vid, kind in self.vertices),
            self.edge_set(),
            tuple(self.faces),
            tuple(sorted(self.lambda_values)),
            self.basis.names,
            self.basis.space,
        )
        return FlatnessCertificate(
            complex_name=self.name,
            vertices=tuple((vid, kind.value) for vid, kind in self.vertices),
            edges=self.edge_set(),
            faces=tuple(self.faces),
            potential_tuple=(),
            basis_names=self.basis.names,
            basis_space=self.basis.space,
            face_sums=tuple(sums),
            digest=sha256(json.dumps(payload).encode("utf-8")).hexdigest(),
            lambda_tuple=tuple(sorted(self.lambda_values)),
        )

    def exactness_certificate(self) -> ExactnessCertificate:
        """Exact (explicit g with delta g = lambda) or non-exact (cycle witness).

        Decomposes coordinate-wise on the named basis; each scalar system
        ``g_c(u) + g_c(v) = lambda_c(e)`` is solved by deterministic Gaussian
        elimination.  On failure, an explicit 1-cycle pairing nonzero is
        exhibited by deterministic loop enumeration.
        """
        self.flatness_certificate()  # raises unless flat (gate G1)
        edges = self.edge_set()
        vertex_ids = sorted(vid for vid, _ in self.vertices)
        columns = [tuple(1 if v in edge else 0 for edge in edges) for v in vertex_ids]
        potentials: dict[int, list[int]] = {vid: [] for vid in vertex_ids}
        for coordinate in range(self.basis.rank):
            target = tuple(self.lam(edge).coefficients[coordinate] for edge in edges)
            solution = _f2_solve(columns, target)
            if solution is None:
                return self._non_exact_certificate(edges)
            for position, vid in enumerate(vertex_ids):
                potentials[vid].append(solution[position])
        return ExactnessCertificate(
            ExactnessKind.EXACT,
            self.name,
            self.basis.names,
            self.basis.space,
            g_witness=tuple((vid, tuple(potentials[vid])) for vid in vertex_ids),
        )

    def _non_exact_certificate(self, edges: Sequence[tuple[int, int]]) -> ExactnessCertificate:
        seen: set[tuple[tuple[int, int], ...]] = set()
        for start in sorted(vid for vid, _ in self.vertices):
            for cycle in _graph_loops(edges, start):
                key = tuple(sorted(cycle))
                if key in seen:
                    continue
                seen.add(key)
                total = _f2_sum(self.basis, (self.lam(edge) for edge in cycle))
                if not total.is_zero:
                    return ExactnessCertificate(
                        ExactnessKind.NON_EXACT,
                        self.name,
                        self.basis.names,
                        self.basis.space,
                        cycle_witness=key,
                        cycle_value=total.coefficients,
                    )
        raise HomologyLabelError(
            "neither an exact potential nor a separating cycle was found; "
            "the carrier is outside the exhaustive scope of this certificate"
        )

    def as_potential_labelling(self, alphabet: LabelAlphabet) -> "PotentialLabelling":
        """Materialize the exact witness as a PotentialLabelling (fail-closed)."""
        certificate = self.exactness_certificate()
        if certificate.kind is not ExactnessKind.EXACT:
            raise HomologyLabelError("only exact edge labellings induce potentials")
        g = {vid: self.basis.element(coeffs) for vid, coeffs in certificate.g_witness}
        carrier = HLabelledComplex(
            alphabet, self.vertices, self.edges, self.faces, g
        )
        return PotentialLabelling(carrier, self.name)


@dataclass(frozen=True)
class PotentialLabelling:
    """An A_grp-labelled complex with ``lambda(e) = g(w) + g(v)`` (charter §1.3).

    Derived object: with potentials ``g`` as primitives, flatness of the
    induced ``lambda`` holds by telescoping; the flatness certificate here
    is the replay of that fact, while the gate G1 attack surface is the
    *raw* edge labelling (see :class:`EdgeLambdaLabelling`).
    """

    complex: HLabelledComplex
    name: str

    def __post_init__(self) -> None:
        if type(self.complex) is not HLabelledComplex:
            raise HomologyLabelError("a potential labelling wraps one HLabelledComplex")
        if self.complex.alphabet.kind is not AlphabetKind.A_GRP:
            raise HomologyLabelError("potential labellings need an A_grp alphabet")
        if not self.complex.verify_inert_mesh():
            raise HomologyLabelError("mesh vertices must stay inert")

    # -- structure ---------------------------------------------------------
    @property
    def alphabet(self) -> LabelAlphabet:
        return self.complex.alphabet

    @property
    def basis(self) -> F2Basis:
        basis = self.complex.alphabet.basis
        if type(basis) is not F2Basis:
            raise HomologyLabelError("A_grp alphabets carry an F2Basis")
        return basis

    def edge_set(self) -> tuple[tuple[int, int], ...]:
        return self.complex.edge_set()

    def edge_value(self, edge: tuple[int, int]) -> F2Element:
        return self.edge_difference(edge)

    def potential(self, vid: int) -> F2Element:
        label = self.complex.labels[vid]
        if type(label) is not F2Element:
            raise HomologyLabelError("potential labels must be F2Elements")
        return label

    def edge_difference(self, edge: tuple[int, int]) -> F2Element:
        u, v = edge
        return self.potential(v) + self.potential(u)

    def lambda_table(self) -> tuple[tuple[tuple[int, int], tuple[int, ...]], ...]:
        return tuple(
            (edge, self.edge_difference(edge).coefficients) for edge in self.edge_set()
        )

    # -- certificates ------------------------------------------------------
    def flatness_certificate(self) -> FlatnessCertificate:
        """Replayable certificate of the telescoping identity: all face sums 0."""
        sums: list[tuple[tuple[int, ...], tuple[int, ...]]] = []
        for face in self.complex.faces:
            total = _f2_sum(
                self.basis, (self.edge_difference(e) for e in _face_edges(face))
            )
            if not total.is_zero:
                raise HomologyLabelError(
                    "unreachable: potential-derived lambda is flat by telescoping"
                )
            sums.append((face, total.coefficients))
        payload = self._certificate_payload()
        return FlatnessCertificate(
            complex_name=self.name,
            vertices=tuple((vid, kind.value) for vid, kind in self.complex.vertices),
            edges=self.edge_set(),
            faces=tuple(self.complex.faces),
            potential_tuple=tuple(
                (vid, self.potential(vid).coefficients)
                for vid in sorted(self.complex.labels)
            ),
            basis_names=self.basis.names,
            basis_space=self.basis.space,
            face_sums=tuple(sums),
            digest=sha256(json.dumps(payload).encode("utf-8")).hexdigest(),
        )

    def exactness_certificate(self) -> ExactnessCertificate:
        """The identity labelling is exact: replay via the derived potential."""
        witness = {vid: self.potential(vid).coefficients for vid, _ in self.complex.vertices}
        certificate = ExactnessCertificate(
            ExactnessKind.EXACT,
            self.name,
            self.basis.names,
            self.basis.space,
            g_witness=tuple(sorted(witness.items())),
        )
        if not certificate.verifies_with(self):
            raise HomologyLabelError("identity exactness witness failed replay")
        return certificate

    def _certificate_payload(self) -> tuple:
        return (
            self.name,
            tuple((vid, kind.value) for vid, kind in self.complex.vertices),
            self.edge_set(),
            tuple(self.complex.faces),
            tuple(
                (vid, self.potential(vid).coefficients) for vid in sorted(self.complex.labels)
            ),
            self.basis.names,
            self.basis.space,
        )


def _graph_loops(
    edges: Sequence[tuple[int, int]], start: int
) -> list[tuple[tuple[int, int], ...]]:
    """Deterministic simple-cycle enumeration through one start vertex."""
    adjacency: dict[int, list[int]] = {}
    for u, v in edges:
        adjacency.setdefault(u, []).append(v)
        adjacency.setdefault(v, []).append(u)
    results: list[tuple[tuple[int, int], ...]] = []
    stack: list[tuple[int, set[int], list[tuple[int, int]]]] = [(start, {start}, [])]
    while stack:
        origin_state = stack.pop()
        current, visited, path = origin_state
        for nxt in sorted(adjacency.get(current, [])):
            edge = tuple(sorted((current, nxt)))
            if not path:
                if nxt <= start:
                    continue
                stack.append((nxt, {start, nxt}, [edge]))
                continue
            if nxt == start:
                # the witness must be a CLOSED cycle: include the closing
                # edge (an open path pairs nonzero with coboundaries too,
                # so it cannot witness non-exactness; Work 2-5 repair of
                # the Work 2-2 witness enumerator)
                results.append(tuple(path) + (edge,))
                continue
            if nxt in visited:
                continue
            stack.append((nxt, visited | {nxt}, path + [edge]))
    return results


# ---------------------------------------------------------------------------
# Fixtures: the grid torus and the antipodal-icosahedron RP^2
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class SimplicialSurfaceFixture:
    """A finite abstract simplicial closed surface with replayable checks.

    The closed-surface property is verified combinatorially (every edge in
    exactly two triangles, every vertex link a circle) — a *screen* in the
    corpus trust vocabulary, not a recognition theorem.  Homology is
    certified over F_2 by the exact elimination engine below; integral
    statements are cross-checked with the pinned Sage backend in the
    experiment, never inside this module.
    """

    name: str
    vertices: tuple[int, ...]
    edges: tuple[tuple[int, int], ...]
    triangles: tuple[tuple[int, int, int], ...]

    def __post_init__(self) -> None:
        if tuple(sorted(self.vertices)) != self.vertices:
            raise HomologyLabelError("vertices must be sorted")
        if any(
            type(t) is not tuple or tuple(sorted(t)) != t or len(set(t)) != 3
            for t in self.triangles
        ):
            raise HomologyLabelError("triangles must be sorted triples of distinct vertices")
        if len(set(self.triangles)) != len(self.triangles):
            raise HomologyLabelError("triangles must be distinct")
        derived = tuple(sorted({tuple(sorted(e)) for t in self.triangles for e in combinations(t, 2)}))
        if derived != self.edges:
            raise HomologyLabelError("edges must be exactly the triangle edges, sorted")

    # -- screens -----------------------------------------------------------
    def edge_triangle_counts(self) -> dict[tuple[int, int], int]:
        counts: dict[tuple[int, int], int] = {}
        for t in self.triangles:
            for e in combinations(t, 2):
                key = tuple(sorted(e))
                counts[key] = counts.get(key, 0) + 1
        return counts

    def is_closed_surface(self) -> bool:
        counts = self.edge_triangle_counts()
        return bool(counts) and all(value == 2 for value in counts.values())

    def vertex_link_is_circle(self, vid: int) -> bool:
        neighbors: set[int] = set()
        link_edges: set[tuple[int, int]] = set()
        for t in self.triangles:
            if vid in t:
                others = tuple(v for v in t if v != vid)
                neighbors.update(others)
                link_edges.add(tuple(sorted(others)))
        if not neighbors:
            return False
        degree = {v: 0 for v in neighbors}
        for a, b in link_edges:
            degree[a] += 1
            degree[b] += 1
        return len(link_edges) == len(neighbors) and all(
            value == 2 for value in degree.values()
        )

    def all_links_circles(self) -> bool:
        return all(self.vertex_link_is_circle(v) for v in self.vertices)

    def orientable(self) -> bool:
        """Try to orient all triangles consistently across shared edges.

        For a shared edge {a, b}, each triangle traverses it in a boundary
        direction determined by its cyclic order; two triangles are
        consistently oriented iff the induced directions are opposite.
        """
        edge_to_triangles: dict[tuple[int, int], list[int]] = {}
        for index, t in enumerate(self.triangles):
            for e in combinations(t, 2):
                edge_to_triangles.setdefault(tuple(sorted(e)), []).append(index)
        if not all(len(v) == 2 for v in edge_to_triangles.values()):
            return False

        def forward(triangle: tuple[int, int, int], a: int, b: int) -> bool:
            """True iff the cyclic order of `triangle` traverses a -> b."""
            return (triangle.index(b) - triangle.index(a)) % 3 == 1

        parity = {0: True}
        stack = [0]
        while stack:
            current = stack.pop()
            for a, b in combinations(self.triangles[current], 2):
                edge = tuple(sorted((a, b)))
                for other in edge_to_triangles[edge]:
                    if other == current:
                        continue
                    consistent = forward(self.triangles[current], a, b) != forward(
                        self.triangles[other], a, b
                    )
                    required = parity[current] == consistent
                    if other in parity:
                        if parity[other] != required:
                            return False
                    else:
                        parity[other] = required
                        stack.append(other)
        return len(parity) == len(self.triangles)

    def euler_characteristic(self) -> int:
        return len(self.vertices) - len(self.edges) + len(self.triangles)

    # -- exact chain data (Work-83 snapshot discipline) ---------------------
    def boundary1(self) -> IntegerMatrixSnapshot:
        rows = [[0] * len(self.edges) for _ in self.vertices]
        vertex_index = {v: i for i, v in enumerate(self.vertices)}
        for j, e in enumerate(self.edges):
            rows[vertex_index[e[0]]][j] ^= 1
            rows[vertex_index[e[1]]][j] ^= 1
        return IntegerMatrixSnapshot(
            len(self.vertices), len(self.edges), tuple(tuple(row) for row in rows)
        )

    def boundary2(self) -> IntegerMatrixSnapshot:
        edge_index = {e: i for i, e in enumerate(self.edges)}
        rows = [[0] * len(self.triangles) for _ in self.edges]
        for k, t in enumerate(self.triangles):
            for a, b in combinations(t, 2):
                rows[edge_index[tuple(sorted((a, b)))]][k] ^= 1
        return IntegerMatrixSnapshot(
            len(self.edges), len(self.triangles), tuple(tuple(row) for row in rows)
        )

    def as_chain_lists_f2(self) -> tuple[list[tuple[int, ...]], list[tuple[int, ...]]]:
        """Boundary matrices as lists of F_2 *column* vectors (per image)."""
        d1 = self.boundary1()
        d2 = self.boundary2()
        cols1 = [tuple(d1.entries[r][c] for r in range(d1.nrows)) for c in range(d1.ncols)]
        cols2 = [tuple(d2.entries[r][c] for r in range(d2.nrows)) for c in range(d2.ncols)]
        return cols1, cols2

    # -- geometric cycles ----------------------------------------------------
    def edge_subset_vector(self, edges: Iterable[tuple[int, int]]) -> tuple[int, ...]:
        index = {e: i for i, e in enumerate(self.edges)}
        vector = [0] * len(self.edges)
        for edge in edges:
            key = tuple(sorted(edge))
            if key not in index:
                raise HomologyLabelError(f"edge {key} is not an edge of the fixture")
            vector[index[key]] = 1
        return tuple(vector)

    def edges_of_vector(self, vector: Sequence[int]) -> tuple[tuple[int, int], ...]:
        return tuple(edge for edge, bit in zip(self.edges, vector) if bit)


def torus_grid(n: int = 3) -> SimplicialSurfaceFixture:
    """The flat n x n grid torus: n^2 vertices, 3n^2 edges, 2n^2 triangles.

    Vertices are (i, j) mod n with id i + n*j; every unit square is split by
    the anti-diagonal from (i+1, j) to (i, j+1), consistently.  For n >= 3 no
    simplex self-identifies, so this is a genuine abstract simplicial
    complex.  Construction asserts the closed-surface screens and chi = 0.
    """
    if type(n) is not int or n < 3:
        raise HomologyLabelError("the grid torus needs n >= 3 to stay simplicial")

    def vid(i: int, j: int) -> int:
        return (i % n) + n * (j % n)

    triangles: set[tuple[int, int, int]] = set()
    for i, j in product(range(n), repeat=2):
        a, b, c, d = vid(i, j), vid(i + 1, j), vid(i, j + 1), vid(i + 1, j + 1)
        triangles.add(tuple(sorted((a, b, c))))
        triangles.add(tuple(sorted((b, c, d))))
    fixture = SimplicialSurfaceFixture(
        name=f"grid torus T^2 ({n}x{n})",
        vertices=tuple(range(n * n)),
        edges=tuple(sorted({tuple(sorted(e)) for t in triangles for e in combinations(t, 2)})),
        triangles=tuple(sorted(triangles)),
    )
    if not (fixture.is_closed_surface() and fixture.all_links_circles()):
        raise HomologyLabelError("the grid torus failed its closed-surface screen")
    if fixture.euler_characteristic() != 0:
        raise HomologyLabelError("the grid torus must have Euler characteristic 0")
    if not fixture.orientable():
        raise HomologyLabelError("the grid torus must be orientable")
    return fixture


def rp2_minimal() -> SimplicialSurfaceFixture:
    """The 6-vertex antipodal quotient of the icosahedron boundary.

    Antipodal icosahedron vertices are never adjacent, so the quotient is an
    honest abstract simplicial complex: 6 vertices, 15 edges, 10 triangles.
    It carries the certified screens: closed surface, non-orientable,
    chi = 1.  The homeomorphism claim to RP^2 is *not* made by this module;
    the experiment records the classical classification step separately.
    """
    import sympy as sp

    phi = (1 + sp.sqrt(5)) / 2
    one = sp.Integer(1)
    points: list[tuple] = []
    for a in (one, -one):
        for b in (phi, -phi):
            points.append((sp.Integer(0), a, b))
            points.append((a, b, sp.Integer(0)))
            points.append((b, sp.Integer(0), a))
    if len(points) != 12 or len({tuple(map(str, p)) for p in points}) != 12:
        raise HomologyLabelError("icosahedron vertex construction drifted")
    adjacent: dict[int, set[int]] = {i: set() for i in range(12)}
    for i, j in combinations(range(12), 2):
        d2 = sp.expand(sum((x - y) ** 2 for x, y in zip(points[i], points[j])))
        if sp.simplify(d2 - 4) == 0:
            adjacent[i].add(j)
            adjacent[j].add(i)
    if any(len(adjacent[i]) != 5 for i in range(12)):
        raise HomologyLabelError("every icosahedron vertex must have degree 5")

    def antipode(index: int) -> int:
        target = tuple(-x for x in points[index])
        for other, q in enumerate(points):
            if all(sp.simplify(x - y) == 0 for x, y in zip(q, target)):
                return other
        raise HomologyLabelError("antipode lookup failed")

    def canonical(index: int) -> int:
        return min(index, antipode(index))

    triangles: set[tuple[int, int, int]] = set()
    for i, j, k in combinations(range(12), 3):
        if j in adjacent[i] and k in adjacent[i] and k in adjacent[j]:
            triangles.add(tuple(sorted((canonical(i), canonical(j), canonical(k)))))
    if len(triangles) != 10:
        raise HomologyLabelError(
            f"expected 10 antipodal triangle pairs, found {len(triangles)}"
        )
    vertex_ids = sorted({v for t in triangles for v in t})
    remap = {v: position for position, v in enumerate(vertex_ids)}
    fixture = SimplicialSurfaceFixture(
        name="minimal RP^2 (antipodal icosahedron boundary)",
        vertices=tuple(range(len(vertex_ids))),
        edges=tuple(sorted({tuple(sorted(e)) for t in triangles for e in combinations(t, 2)})),
        triangles=tuple(sorted(tuple(remap[v] for v in t) for t in triangles)),
    )
    if not (fixture.is_closed_surface() and fixture.all_links_circles()):
        raise HomologyLabelError("the RP^2 fixture failed its closed-surface screen")
    if fixture.euler_characteristic() != 1:
        raise HomologyLabelError("the RP^2 fixture must have Euler characteristic 1")
    if fixture.orientable():
        raise HomologyLabelError("the RP^2 fixture must be non-orientable")
    return fixture


def row_loop(n: int, j: int) -> tuple[tuple[int, int], ...]:
    """The horizontal loop at height j on the n x n grid torus."""
    return tuple(
        tuple(sorted(((i % n) + n * (j % n), ((i + 1) % n) + n * (j % n))))
        for i in range(n)
    )


def col_loop(n: int, i: int) -> tuple[tuple[int, int], ...]:
    """The vertical loop at column i on the n x n grid torus."""
    return tuple(
        tuple(sorted((i % n + n * (j % n), i % n + n * ((j + 1) % n))))
        for j in range(n)
    )


# ---------------------------------------------------------------------------
# Exact F_2 elimination engine and homology certificates
# ---------------------------------------------------------------------------


def _f2_rank(columns: Sequence[Sequence[int]], nrows: int) -> int:
    rows = [[int(bool(col[r])) for col in columns] for r in range(nrows)]
    rank = 0
    pivot_row = 0
    for col in range(len(columns)):
        pivot = next((r for r in range(pivot_row, nrows) if rows[r][col]), None)
        if pivot is None:
            continue
        rows[pivot], rows[pivot_row] = rows[pivot_row], rows[pivot]
        for r in range(nrows):
            if r != pivot_row and rows[r][col]:
                rows[r] = [a ^ b for a, b in zip(rows[r], rows[pivot_row])]
        pivot_row += 1
        rank += 1
    return rank


def _f2_matvec(columns: Sequence[Sequence[int]], vector: Sequence[int]) -> tuple[int, ...]:
    nrows = len(columns[0]) if columns else 0
    out = [0] * nrows
    for bit, col in zip(vector, columns):
        if bit:
            out = [a ^ b for a, b in zip(out, col)]
    return tuple(out)


def _f2_solve(
    columns: Sequence[Sequence[int]], target: Sequence[int]
) -> Optional[tuple[int, ...]]:
    """Deterministically solve XOR of selected columns = target over F_2.

    Pure Gaussian elimination returning a 0/1 selection tuple or None; the
    result is re-verified entry by entry before being returned.
    """
    width = len(columns)
    nrows = len(target)
    augmented = [
        [int(bool(col[r])) for col in columns] + [int(bool(target[r]))] for r in range(nrows)
    ]
    pivots: list[tuple[int, int]] = []
    pivot_row = 0
    for col in range(width):
        pivot = next((r for r in range(pivot_row, nrows) if augmented[r][col]), None)
        if pivot is None:
            continue
        augmented[pivot], augmented[pivot_row] = augmented[pivot_row], augmented[pivot]
        for r in range(nrows):
            if r != pivot_row and augmented[r][col]:
                augmented[r] = [a ^ b for a, b in zip(augmented[r], augmented[pivot_row])]
        pivots.append((pivot_row, col))
        pivot_row += 1
    for r in range(pivot_row, nrows):
        if augmented[r][width]:
            return None
    solution = [0] * width
    for pivot_row_index, col in reversed(pivots):
        solution[col] = augmented[pivot_row_index][width]
    for r in range(nrows):
        computed = sum(solution[c] * int(bool(columns[c][r])) for c in range(width)) % 2
        if computed != int(bool(target[r])):
            return None
    return tuple(solution)


@dataclass(frozen=True)
class CycleClassWitness:
    """Coordinates of one cycle in a certified basis plus a bounding 2-chain.

    Realizes the Work-83 lift discipline: ``d2 W + sum_i c_i z_i = z`` is
    replayed from raw data by the enclosing certificate.
    """

    cycle_vector: tuple[int, ...]
    coordinates: tuple[int, ...]
    bounding_chain: tuple[int, ...]


@dataclass(frozen=True)
class F2HomologyCertificate:
    """Exact F_2 homology of a surface fixture, with replayable witnesses.

    Replay re-derives every rank from the frozen boundary snapshots,
    re-checks the chain condition ``d1 . d2 = 0``, re-checks each claimed
    cycle (``d z = 0``) and each reduction witness.
    """

    fixture_name: str
    c0: int
    c1: int
    c2: int
    rank_d1: int
    rank_d2: int
    betti: tuple[int, ...]
    d1_digest: str
    d2_digest: str
    basis_cycles: tuple[tuple[str, tuple[int, ...]], ...]
    basis_class_witnesses: tuple[tuple[str, CycleClassWitness], ...]
    fundamental_cycle: tuple[int, ...]

    def verifies(self, fixture: SimplicialSurfaceFixture) -> bool:
        if fixture.name != self.fixture_name:
            return False
        cols1, cols2 = fixture.as_chain_lists_f2()
        if len(cols1) != self.c1 or len(cols2) != self.c2 or len(fixture.vertices) != self.c0:
            return False
        if fixture.boundary1().digest != self.d1_digest or fixture.boundary2().digest != self.d2_digest:
            return False
        # chain condition d1 . d2 = 0, entry by entry (Work-83 discipline)
        for column in cols2:
            if any(_f2_matvec(cols1, column)):
                return False
        if _f2_rank(cols1, self.c0) != self.rank_d1:
            return False
        if _f2_rank(cols2, self.c1) != self.rank_d2:
            return False
        b0 = self.c0 - self.rank_d1
        b1 = (self.c1 - self.rank_d1) - self.rank_d2
        b2 = self.c2 - self.rank_d2
        if (b0, b1, b2) != tuple(self.betti):
            return False
        basis_vectors = [vector for _, vector in self.basis_cycles]
        for _, vector in self.basis_cycles:
            if any(_f2_matvec(cols1, vector)):
                return False
        for _, witness in self.basis_class_witnesses:
            reduced = list(witness.cycle_vector)
            for coefficient, basis_vector in zip(witness.coordinates, basis_vectors):
                if coefficient:
                    reduced = [a ^ b for a, b in zip(reduced, basis_vector)]
            for k, bit in enumerate(witness.bounding_chain):
                if bit:
                    reduced = [a ^ b for a, b in zip(reduced, cols2[k])]
            if any(reduced):
                return False
        if any(_f2_matvec(cols2, self.fundamental_cycle)):
            return False
        return True


def certify_homology_f2(
    fixture: SimplicialSurfaceFixture,
    basis_cycles: Sequence[tuple[str, Sequence[tuple[int, int]]]],
) -> F2HomologyCertificate:
    """Certify H_*(.; F_2) and that named edge-subset cycles form an H_1 basis.

    The named cycles are explicit geometric edge subsets (no selection
    oracle).  The certificate proves: the chain condition ``d1 d2 = 0``;
    each named cycle is closed; the classes are independent (no nonempty
    sub-combination bounds — Work-83 no-lift witnesses); they span (the
    exact rank equality ``rank d2 + count = dim ker d1``); and the
    all-triangles 2-chain is the fundamental 2-cycle.  Fail-closed.
    """
    cols1, cols2 = fixture.as_chain_lists_f2()
    c0, c1, c2 = len(fixture.vertices), len(fixture.edges), len(fixture.triangles)
    for column in cols2:
        if any(_f2_matvec(cols1, column)):
            raise HomologyLabelError("chain condition d1.d2 = 0 failed")
    rank_d1 = _f2_rank(cols1, c0)
    rank_d2 = _f2_rank(cols2, c1)
    vectors: list[tuple[str, tuple[int, ...]]] = []
    for name, edges in basis_cycles:
        vector = fixture.edge_subset_vector(edges)
        if any(_f2_matvec(cols1, vector)):
            raise HomologyLabelError(f"named cycle {name!r} has nonzero boundary")
        vectors.append((name, vector))
    count = len(vectors)
    if count:
        for bits in product((0, 1), repeat=count):
            if not any(bits):
                continue
            combo = [0] * c1
            for bit, (_, vector) in zip(bits, vectors):
                if bit:
                    combo = [a ^ b for a, b in zip(combo, vector)]
            if _f2_solve(cols2, combo) is not None:
                raise HomologyLabelError(
                    "named cycle classes are dependent: a nonempty combination bounds"
                )
        if rank_d2 + count != c1 - rank_d1:
            raise HomologyLabelError("named cycles do not span H_1: rank equality failed")
    fundamental = tuple(1 for _ in fixture.triangles)
    if any(_f2_matvec(cols2, fundamental)):
        raise HomologyLabelError("the all-triangles 2-chain is not a cycle")
    witnesses = tuple(
        (
            name,
            CycleClassWitness(
                cycle_vector=vector,
                coordinates=_unit_coordinates(index, count),
                bounding_chain=tuple(0 for _ in fixture.triangles),
            ),
        )
        for index, (name, vector) in enumerate(vectors)
    )
    betti = (c0 - rank_d1, (c1 - rank_d1) - rank_d2, c2 - rank_d2)
    certificate = F2HomologyCertificate(
        fixture_name=fixture.name,
        c0=c0,
        c1=c1,
        c2=c2,
        rank_d1=rank_d1,
        rank_d2=rank_d2,
        betti=betti,
        d1_digest=fixture.boundary1().digest,
        d2_digest=fixture.boundary2().digest,
        basis_cycles=tuple(vectors),
        basis_class_witnesses=witnesses,
        fundamental_cycle=fundamental,
    )
    if not certificate.verifies(fixture):
        raise HomologyLabelError("homology certificate failed replay")
    return certificate


def _unit_coordinates(index: int, count: int) -> tuple[int, ...]:
    return tuple(1 if i == index else 0 for i in range(count))


def certify_cycle_class(
    fixture: SimplicialSurfaceFixture,
    cycle_edges: Sequence[tuple[int, int]],
    homology: F2HomologyCertificate,
) -> CycleClassWitness:
    """Reduce one explicit cycle to basis coordinates with a 2-chain witness.

    Either exhibits ``W`` with ``d2 W + sum c_i z_i = z`` (lift witness) or
    fails closed (Work-83 discipline).
    """
    cols1, cols2 = fixture.as_chain_lists_f2()
    vector = fixture.edge_subset_vector(cycle_edges)
    if any(_f2_matvec(cols1, vector)):
        raise HomologyLabelError("the supplied edge subset is not a 1-cycle")
    basis_vectors = [vector_ for _, vector_ in homology.basis_cycles]
    count = len(basis_vectors)
    for bits in product((0, 1), repeat=count):
        combo = list(vector)
        for bit, basis_vector in zip(bits, basis_vectors):
            if bit:
                combo = [a ^ b for a, b in zip(combo, basis_vector)]
        solution = _f2_solve(cols2, combo)
        if solution is not None:
            return CycleClassWitness(
                cycle_vector=vector,
                coordinates=tuple(bits),
                bounding_chain=solution,
            )
    raise HomologyLabelError("the cycle did not reduce to the certified basis")


# ---------------------------------------------------------------------------
# Cayley data (path P1)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CayleyCubeCertificate:
    """Commutativity squares of the Cayley cube of (Z/2)^r on named generators."""

    space: str
    generators: tuple[str, ...]
    squares: tuple[tuple[tuple[int, ...], str, str, tuple[int, ...]], ...]

    def verifies(self) -> bool:
        basis = F2Basis(self.generators, self.space)
        for corner, first, second, arrival in self.squares:
            g1 = basis.from_names((first,))
            g2 = basis.from_names((second,))
            start = basis.element(corner)
            if start + g1 + g2 != basis.element(arrival):
                return False
            if start + g2 + g1 != basis.element(arrival):
                return False
        return True


def cayley_commutativity(space: str, generators: Sequence[str]) -> CayleyCubeCertificate:
    """All commutativity squares of the r-cube, r = len(generators)."""
    basis = F2Basis(tuple(generators), space)
    squares: list[tuple[tuple[int, ...], str, str, tuple[int, ...]]] = []
    for bits in product((0, 1), repeat=len(generators)):
        for i, j in combinations(range(len(generators)), 2):
            corner = basis.element(bits)
            arrival = (
                corner + basis.from_names((generators[i],)) + basis.from_names((generators[j],))
            )
            squares.append((bits, generators[i], generators[j], arrival.coefficients))
    certificate = CayleyCubeCertificate(space, tuple(generators), tuple(squares))
    if not certificate.verifies():
        raise HomologyLabelError("Cayley commutativity failed replay")
    return certificate


@dataclass(frozen=True)
class SheetActionCertificate:
    """The four sheets as a regular (Z/2)^2-set — the local cover reading.

    Records the full transition table and verifies: every generator switches
    every sheet (no fixed points), and the recorded transitions are exactly
    the translations of the group on itself (regularity).  The actual
    4-sheet cover of the torus fixture is path P3 and is NOT claimed here.
    """

    space: str
    generators: tuple[str, ...]
    transitions: tuple[tuple[tuple[int, ...], str, tuple[int, ...]], ...]

    def verifies(self) -> bool:
        basis = F2Basis(self.generators, self.space)
        sheets = list(product((0, 1), repeat=len(self.generators)))
        recorded = set(self.transitions)
        for bits in sheets:
            origin = basis.element(bits)
            for name in self.generators:
                moved = origin + basis.from_names((name,))
                if moved == origin:
                    return False
                if (bits, name, moved.coefficients) not in recorded:
                    return False
        if len(recorded) != len(sheets) * len(self.generators):
            return False
        return recorded == {
            (bits, name, (basis.element(bits) + basis.from_names((name,))).coefficients)
            for bits in sheets
            for name in self.generators
        }


# ---------------------------------------------------------------------------
# The founding torus square in its four readings (charter §1.1)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class TorusSquare:
    """The square 0 -a-> a, 0 -b-> b, a -b-> a+b, b -a-> a+b, with the
    intersection pairing adjoined: the symplectic homology space of §1.1.

    All four readings are realized as certified data and re-verified by
    :meth:`verify`.
    """

    basis: F2Basis

    def __post_init__(self) -> None:
        if type(self.basis) is not F2Basis or self.basis.names != ("a", "b"):
            raise HomologyLabelError("the torus square is defined over the basis (a, b)")

    @property
    def zero(self) -> F2Element:
        return self.basis.zero()

    @property
    def a(self) -> F2Element:
        return self.basis.from_names(("a",))

    @property
    def b(self) -> F2Element:
        return self.basis.from_names(("b",))

    @property
    def apb(self) -> F2Element:
        return self.a + self.b

    def vertices(self) -> tuple[F2Element, ...]:
        return (self.zero, self.a, self.b, self.apb)

    def directed_edges(self) -> tuple[tuple[F2Element, F2Element, str], ...]:
        """(tail, head, direction) with direction in {'h', 'v'}."""
        return (
            (self.zero, self.a, "h"),
            (self.b, self.apb, "h"),
            (self.zero, self.b, "v"),
            (self.a, self.apb, "v"),
        )

    # -- reading 1: the vector space ---------------------------------------
    def addition_table(self) -> tuple[tuple[tuple[int, ...], ...], ...]:
        return tuple(
            tuple((x + y).coefficients for y in self.vertices()) for x in self.vertices()
        )

    # -- reading 2: the Cayley square ---------------------------------------
    def cayley_certificate(self) -> CayleyCubeCertificate:
        return cayley_commutativity(self.basis.space, self.basis.names)

    # -- reading 3: the sheet/cover reading ---------------------------------
    def sheet_certificate(self) -> SheetActionCertificate:
        transitions = tuple(
            (vertex.coefficients, name, (vertex + self.basis.from_names((name,))).coefficients)
            for vertex in self.vertices()
            for name in self.basis.names
        )
        certificate = SheetActionCertificate(self.basis.space, self.basis.names, transitions)
        if not certificate.verifies():
            raise HomologyLabelError("sheet action failed its regularity replay")
        return certificate

    # -- reading 4: geometric cycle classes ---------------------------------
    def cycle_reading(
        self,
        fixture: SimplicialSurfaceFixture,
        homology: F2HomologyCertificate,
        z_a: Sequence[tuple[int, int]],
        z_b: Sequence[tuple[int, int]],
    ) -> tuple[tuple[str, tuple[int, ...]], ...]:
        """(name, cycle vector) for 0, a, b, a+b with class certificates.

        The ``a+b`` reading is certified through
        :func:`certify_cycle_class`: ``z_a + z_b`` must reduce with
        coordinates (1, 1) and an explicit bounding 2-chain.
        """
        empty = tuple(0 for _ in fixture.edges)
        vector_a = fixture.edge_subset_vector(z_a)
        vector_b = fixture.edge_subset_vector(z_b)
        vector_ab = tuple(x ^ y for x, y in zip(vector_a, vector_b))
        witness = certify_cycle_class(fixture, fixture.edges_of_vector(vector_ab), homology)
        if witness.coordinates != (1, 1):
            raise HomologyLabelError(
                "z_a + z_b must have class coordinates (1, 1) in the basis (z_a, z_b)"
            )
        if witness.cycle_vector != vector_ab:
            raise HomologyLabelError("cycle witness vector drifted")
        return (
            ("0", empty),
            ("a", vector_a),
            ("b", vector_b),
            ("a+b", vector_ab),
        )

    def verify(
        self,
        fixture: Optional[SimplicialSurfaceFixture] = None,
        homology: Optional[F2HomologyCertificate] = None,
        z_a: Optional[Sequence[tuple[int, int]]] = None,
        z_b: Optional[Sequence[tuple[int, int]]] = None,
    ) -> bool:
        if not self.cayley_certificate().verifies():
            return False
        if not self.sheet_certificate().verifies():
            return False
        for tail, head, direction in self.directed_edges():
            difference = head + tail
            expected = self.a if direction == "h" else self.b
            if difference != expected:
                return False
        table = self.addition_table()
        if table[0] != tuple(v.coefficients for v in self.vertices()):
            return False
        if (self.a + self.b) != (self.b + self.a):
            return False
        if fixture is not None and homology is not None and z_a is not None and z_b is not None:
            self.cycle_reading(fixture, homology, z_a, z_b)
        return True


# ---------------------------------------------------------------------------
# Intersection (path P5): lattice, mod-2 table, geometric parity
# ---------------------------------------------------------------------------


def lattice_intersection(p: int, q: int, r: int, s: int) -> int:
    """The integral algebraic intersection (p,q).(r,s) = ps - qr on H_1(T^2; Z).

    Alternating (self-intersection 0) and orientation-sensitive: reversing
    the orientation of the carrier negates it.  Both facts are data the
    experiment records, not invariance claims.
    """
    return p * s - q * r


def primitive_vectors(bound: int = 3) -> tuple[tuple[int, int], ...]:
    from math import gcd

    out = []
    for p, q in product(range(-bound, bound + 1), repeat=2):
        if (p, q) == (0, 0):
            continue
        if gcd(abs(p), abs(q)) == 1:
            out.append((p, q))
    return tuple(sorted(out))


def mod2_intersection_table() -> tuple[tuple[int, ...], ...]:
    """The full 4x4 mod-2 intersection table on {0, a, b, a+b} (charter §1.6)."""
    vectors = {"0": (0, 0), "a": (1, 0), "b": (0, 1), "a+b": (1, 1)}
    names = ("0", "a", "b", "a+b")
    table = []
    for x in names:
        row = []
        for y in names:
            p, q = vectors[x]
            r, s = vectors[y]
            row.append(lattice_intersection(p, q, r, s) % 2)
        table.append(tuple(row))
    return tuple(table)


def geometric_intersection_parity(
    fixture: SimplicialSurfaceFixture,
    cycle1: Sequence[int],
    cycle2: Sequence[int],
) -> int:
    """Parity of intersection points of two edge-disjoint (transverse) cycles.

    Fail-closed on shared edges: sharing an edge is non-transverse, and the
    parity-of-shared-vertices count is then not an intersection number.
    """
    edges1 = {e for e, bit in zip(fixture.edges, cycle1) if bit}
    edges2 = {e for e, bit in zip(fixture.edges, cycle2) if bit}
    if edges1 & edges2:
        raise HomologyLabelError(
            "geometric intersection parity requires transverse (edge-disjoint) cycles"
        )
    verts1 = {v for e in edges1 for v in e}
    verts2 = {v for e in edges2 for v in e}
    return len(verts1 & verts2) % 2


# ---------------------------------------------------------------------------
# The two label algebras (path P7): cup ring and group ring
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class QuotientMonomialAlgebraF2:
    """F_2[gens] / (gen_i^{k_i} = 0) as an explicit finite graded algebra.

    Elements are coefficient tuples over the sorted monomial basis of
    exponent vectors e with e_i < k_i.  The product of monomials is exponent
    addition; any exponent reaching its truncation kills the term (the
    manifold relation ideal, realized here as data).
    """

    name: str
    gens: tuple[str, ...]
    truncations: tuple[int, ...]

    def __post_init__(self) -> None:
        if not self.gens or len(self.gens) != len(self.truncations):
            raise HomologyLabelError("one truncation per generator is required")
        if any(k < 2 for k in self.truncations):
            raise HomologyLabelError("truncations must satisfy gen^k = 0 with k >= 2")
        if len(set(self.gens)) != len(self.gens):
            raise HomologyLabelError("generators must be distinct")

    @property
    def monomials(self) -> tuple[tuple[int, ...], ...]:
        ranges = [range(k) for k in self.truncations]
        return tuple(sorted(product(*ranges)))

    @property
    def monomial_index(self) -> dict[tuple[int, ...], int]:
        return {mono: i for i, mono in enumerate(self.monomials)}

    @property
    def dimension(self) -> int:
        from math import prod

        return prod(self.truncations)

    @dataclass(frozen=True)
    class Element:
        algebra: "QuotientMonomialAlgebraF2"
        coefficients: tuple[int, ...]

        def __post_init__(self) -> None:
            if type(self.algebra) is not QuotientMonomialAlgebraF2:
                raise HomologyLabelError("an element needs its exact algebra")
            if len(self.coefficients) != self.algebra.dimension:
                raise HomologyLabelError("coefficient tuple length mismatch")
            if any(c not in (0, 1) for c in self.coefficients):
                raise HomologyLabelError("F_2 coefficients must be 0/1")

        def __add__(self, other: "QuotientMonomialAlgebraF2.Element") -> "QuotientMonomialAlgebraF2.Element":
            if other.algebra != self.algebra:
                raise HomologyLabelError("algebras must match exactly")
            return QuotientMonomialAlgebraF2.Element(
                self.algebra,
                tuple((a + b) % 2 for a, b in zip(self.coefficients, other.coefficients)),
            )

        def __sub__(self, other: "QuotientMonomialAlgebraF2.Element") -> "QuotientMonomialAlgebraF2.Element":
            return self.__add__(other)

        def __neg__(self) -> "QuotientMonomialAlgebraF2.Element":
            return self

        def __eq__(self, other: object) -> bool:
            return (
                type(other) is QuotientMonomialAlgebraF2.Element
                and self.algebra == other.algebra
                and self.coefficients == other.coefficients
            )

        def __hash__(self) -> int:
            return hash(
                (self.algebra.name, self.algebra.gens, self.algebra.truncations, self.coefficients)
            )

        def __repr__(self) -> str:
            terms = []
            for mono, coeff in zip(self.algebra.monomials, self.coefficients):
                if coeff:
                    factors = [
                        (gen if exp == 1 else f"{gen}^{exp}")
                        for gen, exp in zip(self.algebra.gens, mono)
                        if exp
                    ]
                    terms.append("*".join(factors) if factors else "1")
            return " + ".join(terms) if terms else "0"

        @property
        def is_zero(self) -> bool:
            return not any(self.coefficients)

        def degree(self) -> Optional[int]:
            degrees = [
                sum(mono)
                for mono, coeff in zip(self.algebra.monomials, self.coefficients)
                if coeff
            ]
            if not degrees:
                return None
            if len(set(degrees)) != 1:
                raise HomologyLabelError("degree of an inhomogeneous element is undefined")
            return degrees[0]

    def unit(self) -> "QuotientMonomialAlgebraF2.Element":
        coefficients = [0] * self.dimension
        coefficients[self.monomial_index[tuple(0 for _ in self.gens)]] = 1
        return self.Element(self, tuple(coefficients))

    def zero(self) -> "QuotientMonomialAlgebraF2.Element":
        return self.Element(self, tuple(0 for _ in range(self.dimension)))

    def generator(self, name: str) -> "QuotientMonomialAlgebraF2.Element":
        position = self.gens.index(name)
        mono = tuple(1 if i == position else 0 for i in range(len(self.gens)))
        coefficients = [0] * self.dimension
        coefficients[self.monomial_index[mono]] = 1
        return self.Element(self, tuple(coefficients))

    def multiply(
        self, x: "QuotientMonomialAlgebraF2.Element", y: "QuotientMonomialAlgebraF2.Element"
    ) -> "QuotientMonomialAlgebraF2.Element":
        if x.algebra != self or y.algebra != self:
            raise HomologyLabelError("multiplication is algebra-relative")
        result = [0] * self.dimension
        for i, mono_i in enumerate(self.monomials):
            if not x.coefficients[i]:
                continue
            for j, mono_j in enumerate(self.monomials):
                if not y.coefficients[j]:
                    continue
                summed = tuple(a + b for a, b in zip(mono_i, mono_j))
                if any(s >= k for s, k in zip(summed, self.truncations)):
                    continue
                result[self.monomial_index[summed]] ^= 1
        return self.Element(self, tuple(result))

    def all_elements(self) -> Iterable["QuotientMonomialAlgebraF2.Element"]:
        for coefficients in product((0, 1), repeat=self.dimension):
            yield self.Element(self, coefficients)

    def square_span_dimension(self) -> int:
        squares = [self.multiply(x, x) for x in self.all_elements()]
        return _f2_rank([element.coefficients for element in squares], self.dimension)

    def square_zero_count(self) -> int:
        return sum(1 for x in self.all_elements() if self.multiply(x, x).is_zero)


def torus_cohomology_f2() -> QuotientMonomialAlgebraF2:
    """H^*(T^2; F_2) = F_2[alpha, beta] / (alpha^2, beta^2) (charter §1.6)."""
    return QuotientMonomialAlgebraF2("H^*(T^2; F_2)", ("alpha", "beta"), (2, 2))


def rp2_cohomology_f2() -> QuotientMonomialAlgebraF2:
    """H^*(RP^2; F_2) = F_2[x] / (x^3), all powers nonzero (charter §1.7)."""
    return QuotientMonomialAlgebraF2("H^*(RP^2; F_2)", ("x",), (3,))


@dataclass(frozen=True)
class GroupAlgebraF2:
    """The group algebra F_2[H] of an elementary 2-group H on named generators.

    Elements are coefficient tuples indexed by group elements (bit masks over
    the generators); multiplication is XOR-convolution: ``e_g * e_h =
    e_{g+h}`` — multiplication is *addition of classes*.  This is A_alg of
    the charter, kept strictly distinct from the cohomology ring where
    multiplication is intersection (gate G4: the two are never silently
    identified).
    """

    basis: F2Basis

    def __post_init__(self) -> None:
        if type(self.basis) is not F2Basis:
            raise HomologyLabelError("a group algebra needs the H_1 basis")
        if self.basis.rank > 4:
            raise HomologyLabelError("group algebra fixtures are frozen at rank <= 4")

    @property
    def size(self) -> int:
        return 1 << self.basis.rank

    @property
    def dimension(self) -> int:
        return self.size

    @dataclass(frozen=True)
    class Element:
        algebra: "GroupAlgebraF2"
        coefficients: tuple[int, ...]

        def __post_init__(self) -> None:
            if type(self.algebra) is not GroupAlgebraF2:
                raise HomologyLabelError("an element needs its exact group algebra")
            if len(self.coefficients) != self.algebra.size:
                raise HomologyLabelError("group-algebra coefficient length mismatch")
            if any(c not in (0, 1) for c in self.coefficients):
                raise HomologyLabelError("F_2 coefficients must be 0/1")

        def __add__(self, other: "GroupAlgebraF2.Element") -> "GroupAlgebraF2.Element":
            if other.algebra != self.algebra:
                raise HomologyLabelError("group algebras must match exactly")
            return GroupAlgebraF2.Element(
                self.algebra,
                tuple((a + b) % 2 for a, b in zip(self.coefficients, other.coefficients)),
            )

        def __sub__(self, other: "GroupAlgebraF2.Element") -> "GroupAlgebraF2.Element":
            return self.__add__(other)

        def __neg__(self) -> "GroupAlgebraF2.Element":
            return self

        def __eq__(self, other: object) -> bool:
            return (
                type(other) is GroupAlgebraF2.Element
                and self.algebra == other.algebra
                and self.coefficients == other.coefficients
            )

        def __hash__(self) -> int:
            return hash((self.algebra.basis, self.coefficients))

    def unit(self) -> "GroupAlgebraF2.Element":
        coefficients = [0] * self.size
        coefficients[0] = 1
        return self.Element(self, tuple(coefficients))

    def zero(self) -> "GroupAlgebraF2.Element":
        return self.Element(self, tuple(0 for _ in range(self.size)))

    def basis_element(self, group_element: F2Element) -> "GroupAlgebraF2.Element":
        if group_element.basis != self.basis:
            raise HomologyLabelError("e_g needs g in the exact H_1 basis")
        index = sum(bit << position for position, bit in enumerate(group_element.coefficients))
        coefficients = [0] * self.size
        coefficients[index] = 1
        return self.Element(self, tuple(coefficients))

    def multiply(
        self, x: "GroupAlgebraF2.Element", y: "GroupAlgebraF2.Element"
    ) -> "GroupAlgebraF2.Element":
        if x.algebra != self or y.algebra != self:
            raise HomologyLabelError("multiplication is algebra-relative")
        result = [0] * self.size
        for i, a in enumerate(x.coefficients):
            if not a:
                continue
            for j, b in enumerate(y.coefficients):
                if not b:
                    continue
                result[i ^ j] ^= 1
        return self.Element(self, tuple(result))

    def all_elements(self) -> Iterable["GroupAlgebraF2.Element"]:
        for coefficients in product((0, 1), repeat=self.size):
            yield self.Element(self, coefficients)

    def square_span_dimension(self) -> int:
        squares = [self.multiply(x, x) for x in self.all_elements()]
        return _f2_rank([element.coefficients for element in squares], self.size)

    def square_zero_count(self) -> int:
        zero = tuple(0 for _ in range(self.size))
        return sum(1 for x in self.all_elements() if self.multiply(x, x).coefficients == zero)


def torus_group_algebra_f2() -> tuple[GroupAlgebraF2, F2Basis]:
    basis = F2Basis(("a", "b"), "H_1(T^2; F_2)")
    return GroupAlgebraF2(basis), basis


# ---------------------------------------------------------------------------
# Cochain-level cup product (Alexander-Whitney, F_2 coefficients)
# ---------------------------------------------------------------------------

EdgeCochain = tuple[int, ...]


def coboundary_0(fixture: SimplicialSurfaceFixture, f: Sequence[int]) -> EdgeCochain:
    """delta f (uv) = f(u) + f(v) for a 0-cochain f on vertices."""
    vertex_index = {v: i for i, v in enumerate(fixture.vertices)}
    return tuple(
        (f[vertex_index[u]] + f[vertex_index[v]]) % 2 for u, v in fixture.edges
    )


def coboundary_1(fixture: SimplicialSurfaceFixture, alpha: EdgeCochain) -> tuple[int, ...]:
    """delta alpha (v0v1v2) = alpha(e01) + alpha(e12) + alpha(e02)."""
    edge_index = {e: i for i, e in enumerate(fixture.edges)}
    out = []
    for v0, v1, v2 in fixture.triangles:
        value = (
            alpha[edge_index[(v0, v1)]]
            + alpha[edge_index[(v1, v2)]]
            + alpha[edge_index[(v0, v2)]]
        ) % 2
        out.append(value)
    return tuple(out)


def cup_aw(
    fixture: SimplicialSurfaceFixture, alpha: EdgeCochain, beta: EdgeCochain
) -> tuple[int, ...]:
    """(alpha smile beta)(v0 v1 v2) = alpha(v0 v1) * beta(v1 v2)  (AW, F_2)."""
    edge_index = {e: i for i, e in enumerate(fixture.edges)}
    return tuple(
        alpha[edge_index[(v0, v1)]] * beta[edge_index[(v1, v2)]]
        for v0, v1, v2 in fixture.triangles
    )


def fundamental_evaluation(cochain2: Sequence[int]) -> int:
    """<cochain, [M]> over F_2: parity of the total value on all triangles."""
    return sum(cochain2) % 2


def cochain_pairing(alpha: EdgeCochain, cycle_vector: Sequence[int]) -> int:
    return sum(a * b for a, b in zip(alpha, cycle_vector)) % 2


@dataclass(frozen=True)
class TorusCupTable:
    """The certified cup pairing on the grid torus: the fixture-level
    Poincare-duality instance of charter eq. (2).

    ``alpha`` counts row-windings, ``beta`` column-windings; the certificate
    freezes the dual-basis pairing axioms (alpha pairs 1 with z_a and 0 with
    z_b; beta dually) AND the cup values (alpha^2, beta^2, alpha.beta) =
    (0, 0, 1) on the fundamental class — the cup mirror of the intersection
    table.  The structural cocycles are dual to the grid loops exactly for
    odd n (for even n the seam edges are mispriced by the coboundary of the
    0-cochain (i, j) -> i mod 2); even n is rejected fail-closed.
    """

    fixture_name: str
    alpha: EdgeCochain
    beta: EdgeCochain
    values: tuple[int, int, int]
    z_a: tuple[int, ...]
    z_b: tuple[int, ...]

    def verifies(self, fixture: SimplicialSurfaceFixture) -> bool:
        if fixture.name != self.fixture_name:
            return False
        if any(coboundary_1(fixture, self.alpha)) or any(coboundary_1(fixture, self.beta)):
            return False
        if cochain_pairing(self.alpha, self.z_a) != 1:
            return False
        if cochain_pairing(self.alpha, self.z_b) != 0:
            return False
        if cochain_pairing(self.beta, self.z_a) != 0:
            return False
        if cochain_pairing(self.beta, self.z_b) != 1:
            return False
        if any(_f2_matvec(fixture.as_chain_lists_f2()[0], self.z_a)):
            return False
        if any(_f2_matvec(fixture.as_chain_lists_f2()[0], self.z_b)):
            return False
        for value, cochain in zip(
            self.values,
            (
                cup_aw(fixture, self.alpha, self.alpha),
                cup_aw(fixture, self.beta, self.beta),
                cup_aw(fixture, self.alpha, self.beta),
            ),
        ):
            if fundamental_evaluation(cochain) != value:
                return False
        return self.values == (0, 0, 1)


def torus_dual_cocycles(
    fixture: SimplicialSurfaceFixture, n: int
) -> tuple[EdgeCochain, EdgeCochain]:
    """The structural dual cocycles alpha (row+diagonal) and beta (col+diagonal).

    Dual to the row/column loops exactly for odd n; ``torus_cup_table``
    enforces this and the pairing axioms.
    """

    def vid(i: int, j: int) -> int:
        return (i % n) + n * (j % n)

    row_or_diag: set[tuple[int, int]] = set()
    col_or_diag: set[tuple[int, int]] = set()
    for i, j in product(range(n), repeat=2):
        a, b, c, d = vid(i, j), vid(i + 1, j), vid(i, j + 1), vid(i + 1, j + 1)
        diag = tuple(sorted((b, c)))
        row_or_diag.update({tuple(sorted((a, b))), tuple(sorted((c, d))), diag})
        col_or_diag.update({tuple(sorted((a, c))), tuple(sorted((b, d))), diag})
    alpha = tuple(1 if e in row_or_diag else 0 for e in fixture.edges)
    beta = tuple(1 if e in col_or_diag else 0 for e in fixture.edges)
    return alpha, beta


def torus_cup_table(
    fixture: SimplicialSurfaceFixture, n: int, z_a: Sequence[int], z_b: Sequence[int]
) -> TorusCupTable:
    """Certified cup table with dual-basis axioms; odd n only (fail-closed).

    For even n the structural cocycles pair trivially with the row/column
    loops (the seam edges are mispriced by delta of (i, j) -> i mod 2), so
    they are not the dual basis; constructing the certificate then is a
    forgeable claim and raises.
    """
    if n % 2 == 0:
        raise HomologyLabelError(
            "the structural dual cocycles require odd n: for even n they pair "
 "trivially with the grid loops (seam mispricing by delta of "
            "(i,j) -> i mod 2) and are not the dual basis"
        )
    alpha, beta = torus_dual_cocycles(fixture, n)
    table = TorusCupTable(
        fixture_name=fixture.name,
        alpha=alpha,
        beta=beta,
        values=(
            fundamental_evaluation(cup_aw(fixture, alpha, alpha)),
            fundamental_evaluation(cup_aw(fixture, beta, beta)),
            fundamental_evaluation(cup_aw(fixture, alpha, beta)),
        ),
        z_a=tuple(z_a),
        z_b=tuple(z_b),
    )
    if not table.verifies(fixture):
        raise HomologyLabelError("the torus cup table failed replay (expected 0,0,1)")
    return table


@dataclass(frozen=True)
class RP2CupCertificate:
    """Exhaustive certificate that the degree-1 generator squares nontrivially.

    ``x`` is the lexicographically first nonzero cocycle outside ``im(delta)``
    (canonical selection; no target-dependent rule).  The certificate replays
    coclosedness and the value
    ``<(x + delta f) smile (x + delta f), [M]> = 1`` for EVERY ``f`` in
    ``C^0`` — the entire class, not one representative.
    """

    fixture_name: str
    x: EdgeCochain
    class_value: int
    representative_count: int

    def verifies(self, fixture: SimplicialSurfaceFixture) -> bool:
        if fixture.name != self.fixture_name:
            return False
        if any(coboundary_1(fixture, self.x)):
            return False
        checked = 0
        for f in product((0, 1), repeat=len(fixture.vertices)):
            representative = tuple(
                (a + b) % 2 for a, b in zip(self.x, coboundary_0(fixture, f))
            )
            if any(coboundary_1(fixture, representative)):
                return False
            if (
                fundamental_evaluation(cup_aw(fixture, representative, representative))
                != self.class_value
            ):
                return False
            checked += 1
        return checked == self.representative_count


def rp2_first_cohomology_generator(fixture: SimplicialSurfaceFixture) -> RP2CupCertificate:
    """Find x in H^1(fixture; F_2) by exhaustive cocycle search, fail-closed."""
    coboundaries = {
        coboundary_0(fixture, f)
        for f in product((0, 1), repeat=len(fixture.vertices))
    }
    best: Optional[tuple[int, ...]] = None
    for bits in product((0, 1), repeat=len(fixture.edges)):
        if not any(bits):
            continue
        if any(coboundary_1(fixture, bits)):
            continue
        if bits in coboundaries:
            continue
        best = bits
        break
    if best is None:
        raise HomologyLabelError("no nontrivial H^1 class found on the fixture")
    certificate = RP2CupCertificate(
        fixture_name=fixture.name,
        x=best,
        class_value=fundamental_evaluation(cup_aw(fixture, best, best)),
        representative_count=1 << len(fixture.vertices),
    )
    if not certificate.verifies(fixture):
        raise HomologyLabelError("the RP^2 cup certificate failed replay")
    if certificate.class_value != 1:
        raise HomologyLabelError(
            "expected the generator square to evaluate to 1 on the fundamental class"
        )
    return certificate


# ---------------------------------------------------------------------------
# The first algebra-comparison instance (charter §9, path P7)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class AlgebraIsomorphismCertificate:
    """psi: e_a -> 1 + alpha, e_b -> 1 + beta as an ungraded F_2-algebra iso.

    Verified properties: F_2-linear bijection, unit preserved, and
    multiplicativity on every pair of elements.  The certificate states an
    *ungraded* isomorphism of the two presented finite algebras; it
    deliberately forgets the grading and the intersection form (charter P7).
    """

    group_algebra_basis_names: tuple[str, ...]
    ring_name: str
    images: tuple[tuple[int, ...], ...]
    checked_pairs: int

    def verifies(
        self, group_algebra: GroupAlgebraF2, ring: QuotientMonomialAlgebraF2
    ) -> bool:
        if group_algebra.basis.names != self.group_algebra_basis_names:
            return False
        if ring.name != self.ring_name:
            return False

        def psi(element: GroupAlgebraF2.Element) -> QuotientMonomialAlgebraF2.Element:
            total = ring.zero()
            for coefficient, image in zip(element.coefficients, self.images):
                if coefficient:
                    total = total + ring.Element(ring, image)
            return total

        domain_elements = list(group_algebra.all_elements())
        if group_algebra.size != ring.dimension:
            return False  # vector-space dimensions must match
        ring_element_count = 1 << ring.dimension
        if len(domain_elements) != ring_element_count:
            return False
        images = [psi(element) for element in domain_elements]
        if len({image.coefficients for image in images}) != len(images):
            return False
        if len({image.coefficients for image in images}) != ring_element_count:
            return False  # not surjective
        if psi(group_algebra.unit()) != ring.unit():
            return False
        checked = 0
        for left in domain_elements:
            for right in domain_elements:
                if psi(group_algebra.multiply(left, right)) != ring.multiply(
                    psi(left), psi(right)
                ):
                    return False
                checked += 1
        return checked == self.checked_pairs


def torus_ungraded_isomorphism() -> AlgebraIsomorphismCertificate:
    group_algebra, basis = torus_group_algebra_f2()
    ring = torus_cohomology_f2()
    one = ring.unit()
    one_plus = {
        "a": one + ring.generator("alpha"),
        "b": one + ring.generator("beta"),
    }
    images = []
    for group_element in (
        basis.zero(),
        basis.from_names(("a",)),
        basis.from_names(("b",)),
        basis.from_names(("a", "b")),
    ):
        image = one
        for name in basis.names:
            if name in group_element.support_names:
                image = ring.multiply(image, one_plus[name])
        images.append(image.coefficients)
    domain_elements = list(group_algebra.all_elements())
    certificate = AlgebraIsomorphismCertificate(
        group_algebra_basis_names=basis.names,
        ring_name=ring.name,
        images=tuple(images),
        checked_pairs=len(domain_elements) ** 2,
    )
    if not certificate.verifies(group_algebra, ring):
        raise HomologyLabelError("the ungraded isomorphism certificate failed replay")
    return certificate


@dataclass(frozen=True)
class SquareSpanCertificate:
    """Separation of two ungraded F_2-algebras by the span of their squares.

    ``dim_F2 span{x^2 : x in A}`` is an isomorphism invariant.  Secondary
    data: the count of square-zero elements.  Both recorded from exact
    enumeration.
    """

    left_name: str
    right_name: str
    left_dimension: int
    right_dimension: int
    left_square_span: int
    right_square_span: int
    left_square_zero_count: int
    right_square_zero_count: int

    @property
    def separated(self) -> bool:
        return self.left_square_span != self.right_square_span

    def verifies(
        self,
        left: QuotientMonomialAlgebraF2 | GroupAlgebraF2,
        right: QuotientMonomialAlgebraF2 | GroupAlgebraF2,
    ) -> bool:
        return (
            left.dimension == self.left_dimension
            and right.dimension == self.right_dimension
            and left.square_span_dimension() == self.left_square_span
            and right.square_span_dimension() == self.right_square_span
            and left.square_zero_count() == self.left_square_zero_count
            and right.square_zero_count() == self.right_square_zero_count
            and self.separated
        )


def rp2_algebra_separation() -> SquareSpanCertificate:
    """H^*(RP^2; F_2) versus F_2[Z/2]: no ungraded algebra isomorphism.

    The span of squares is 2-dimensional for the cohomology ring (1 and x^2
    are both squares, x^4 = 0) and 1-dimensional for the group algebra
    (every square is a scalar: (a + b u)^2 = a^2 + b^2 u^2 = a over F_2).
    The square-zero counts agree (2 of 8 versus 2 of 4) and are recorded
    honestly as non-separating secondary data.
    """
    ring = rp2_cohomology_f2()
    group_algebra = GroupAlgebraF2(F2Basis(("u",), "Z/2"))
    certificate = SquareSpanCertificate(
        left_name=ring.name,
        right_name="F_2[Z/2]",
        left_dimension=ring.dimension,
        right_dimension=group_algebra.dimension,
        left_square_span=ring.square_span_dimension(),
        right_square_span=group_algebra.square_span_dimension(),
        left_square_zero_count=ring.square_zero_count(),
        right_square_zero_count=group_algebra.square_zero_count(),
    )
    if not certificate.verifies(ring, group_algebra):
        raise HomologyLabelError("the RP^2 separation certificate failed replay")
    if not certificate.separated:
        raise HomologyLabelError("the RP^2 separation failed: square spans agree")
    return certificate


def intersection_consistency_gate(
    declared: Mapping[tuple[str, str], int],
    geometric_table: Sequence[Sequence[int]],
) -> None:
    """Gate G4: a table declared to realize multiplication-as-intersection
    must agree entrywise with the *independently certified* geometric mod-2
    intersection table.

    On ``T^2`` the group algebra and the cohomology ring are isomorphic as
    ungraded algebras (see :func:`torus_ungraded_isomorphism`), so no
    ungraded count can separate them; the forgery is caught semantically:
    the group-algebra table read as intersection claims ``a.a = e_0 != 0``
    while the certified geometric parity is ``a.a = 0``.  Fail-closed.
    """
    names = ("0", "a", "b", "a+b")
    for i, x in enumerate(names):
        for j, y in enumerate(names):
            claimed = declared[(x, y)]
            certified = geometric_table[i][j]
            if claimed != certified:
                raise HomologyLabelError(
                    f"gate G4: declared intersection {x}.{y} = {claimed} "
                    f"contradicts the certified geometric value {certified}"
                )


# ---------------------------------------------------------------------------
# The M = pt regression surface (charter §3)
# ---------------------------------------------------------------------------


def phi_point(K):
    """Phi_pt(K) by the A_cup contract at M = pt over Z[X].

    An *independent* re-implementation (sympy product per face; 0-vertices
    kill the face, (-1)-vertices flip the sign, 1-vertices are invisible),
    intended to be cross-checked against lineage-1 ``K.value()`` and the
    exp05 decorated cup value.  This is the descent regression surface of
    charter §3: at M = pt the cup product is the ordinary degree-0 product,
    and the label-contract evaluation must reproduce exp05's behaviour.
    """
    import sympy as sp

    total = sp.Integer(0)
    for face in K.boundary:
        sign = 1
        mono = sp.Integer(1)
        active = True
        for vid in face:
            label = K.labels[vid]
            if label == 0:
                active = False
                break
            if label == -1:
                sign = -sign
            elif label == 1:
                continue
            else:
                mono = mono * label
        if active:
            total = total + sign * sp.expand(mono)
    return sp.expand(total)


def point_regression_gate(cases: Sequence) -> tuple[str, ...]:
    """Fail-closed M = pt regression against lineage 1 (exp05 behaviour).

    For each case checks ``phi_point == K.value() ==
    apoly.topology.decorated_cup_value``.  Raises on any drift — silent
    regression is a forgery (gate G5).
    """
    from apoly.topology import decorated_cup_value

    names = []
    for name, K in cases:
        mine = phi_point(K)
        lineage = K.value()
        decorated = decorated_cup_value(K)
        if not (mine == lineage == decorated):
            raise HomologyLabelError(
                f"M = pt regression failed for {name}: phi_point={mine}, "
                f"K.value()={lineage}, decorated_cup_value={decorated} (gate G5)"
            )
        names.append(name)
    return tuple(names)


def point_regression_negative_control(cases: Sequence) -> bool:
    """Gate G5 non-vacuity: a *known-wrong* evaluator must be caught.

    The wrong evaluator drops (-1)-vertex signs.  Returns True iff the
    corruption is detected on at least one case.
    """
    import sympy as sp

    def wrong_phi_point(K):
        total = sp.Integer(0)
        for face in K.boundary:
            mono = sp.Integer(1)
            active = True
            for vid in face:
                label = K.labels[vid]
                if label == 0:
                    active = False
                    break
                if label in (-1, 1):
                    continue
                mono = mono * label
            if active:
                total = total + sp.expand(mono)
        return sp.expand(total)

    for _, K in cases:
        if wrong_phi_point(K) != K.value():
            return True
    return False
