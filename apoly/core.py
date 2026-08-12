"""Core scalar-face primitives: labels, monomials, signature, Phi, normal forms.

Implements the algebraic core of theory-1.md §1–§2, §4.1, §9, §13.
The representation is *boundary-face only*: an :class:`ArithComplex` is a vertex
labelling together with a list of external 2-faces (each a tuple of vertex ids).
That is exactly the data the signature (eq. 2) and Phi (eq. 3) need, and it is
the natural unit for the Stage-I constructions of §3, §7, §9.
"""

from __future__ import annotations

import itertools
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from typing import Iterable, Mapping, Sequence

import sympy as sp

# A label is either a python int in {-1,0,1} or a sympy.Symbol.
Label = object  # alias for readability; runtime check via isinstance below.

__all__ = [
    "Label",
    "Mono",
    "ArithComplex",
    "face_value",
    "signature",
    "phi",
    "normal_form",
    "coeff_l1_norm",
    "is_valid_move",
    "defect",
    "is_constant_label",
    "is_variable_label",
    "make_vars",
]


def is_constant_label(lbl) -> bool:
    return isinstance(lbl, int) and lbl in (-1, 0, 1)


def is_variable_label(lbl) -> bool:
    return isinstance(lbl, sp.Symbol)


def lab_sort_key(lbl):
    """Total-order sort key on labels (constants before variables).

    Avoids SymPy's refusal to compare ``Symbol < int``.  Canonical ordering:
    -1 < 0 < 1 < <variables by name>.
    """
    if is_constant_label(lbl):
        return (0, lbl, "")
    return (1, 0, lbl.name)


def make_vars(names: str | Sequence[str]) -> tuple[sp.Symbol, ...]:
    """Convenience: create sympy variables, e.g. ``make_vars("a b c")``."""
    if isinstance(names, str):
        names = names.split()
    return tuple(sp.Symbol(n, integer=True) for n in names)


@dataclass(frozen=True)
class Mono:
    """A monomial in ZZ[X]: an immutable, hashable exponent vector.

    Stored canonically as a tuple of ``(Symbol, positive-int)`` pairs sorted by
    variable name, so equality/hashing is canonical (theory-1.md §13 step 4).
    """

    exps: tuple[tuple[sp.Symbol, int], ...] = ()

    @classmethod
    def from_counter(cls, c: Mapping[sp.Symbol, int] | Counter) -> "Mono":
        items = tuple(sorted(((v, int(n)) for v, n in c.items() if n),
                             key=lambda vc: vc[0].name))
        return cls(items)

    @classmethod
    def from_iter(cls, pairs: Iterable[tuple[sp.Symbol, int]]) -> "Mono":
        d: Counter = Counter()
        for v, n in pairs:
            d[v] += n
        return cls.from_counter(d)

    @property
    def total_degree(self) -> int:
        return sum(n for _, n in self.exps)

    def to_sympy(self) -> sp.Expr:
        out: sp.Expr = sp.Integer(1)
        for v, n in self.exps:
            out = out * (v ** n)
        return out

    def __add__(self, other: "Mono") -> "Mono":
        # exponent-vector addition — used by convolution (§7.5)
        d: Counter = Counter(dict(self.exps))
        for v, n in other.exps:
            d[v] += n
        return Mono.from_counter(d)

    def _cmp_key(self) -> tuple:
        return tuple((v.name, n) for v, n in self.exps)

    def __lt__(self, other: "Mono") -> bool:
        return self._cmp_key() < other._cmp_key()

    def __repr__(self) -> str:
        if not self.exps:
            return "1"
        return "*".join(f"{v.name}^{n}" if n > 1 else v.name for v, n in self.exps)


def _face_monomial_and_sign(labels_seq: Sequence[Label]) -> tuple[int, Mono]:
    """Return ``(sign, monomial)`` for one face.

    ``sign == 0`` iff the face contains a 0-vertex (face killed).
    Otherwise ``sign in {+1,-1}`` with sign = ``(-1)^{#(-1)-vertices}``.
    The monomial ignores ±1 vertices entirely (§2.1).
    """
    sign = 1
    exps: Counter = Counter()
    for lbl in labels_seq:
        if is_constant_label(lbl):
            if lbl == 0:
                return 0, Mono()
            if lbl == -1:
                sign = -sign
            # 1 is a no-op
        elif is_variable_label(lbl):
            exps[lbl] += 1
        else:
            raise TypeError(f"bad label {lbl!r}")
    return sign, Mono.from_counter(exps)


def face_value(labels_seq: Sequence[Label]) -> sp.Expr:
    """Direct monomial value ``m(F) = prod ell(v)`` of a face (eq. before (1))."""
    out: sp.Expr = sp.Integer(1)
    for lbl in labels_seq:
        out = out * lbl  # ints and symbols both multiply
    return sp.expand(out)


@dataclass
class ArithComplex:
    """An arithmetic polyhedral complex, boundary-face representation.

    Attributes
    ----------
    labels : dict[int, Label]
        Vertex id -> label.
    boundary : list[tuple[int, ...]]
        External 2-faces, each a cyclic tuple of vertex ids.  A face may have
        any valence >= 2 (polygonal semantic faces are allowed, §4.2).
    name : str
        Optional human-readable tag.
    """

    labels: dict[int, Label] = field(default_factory=dict)
    boundary: list[tuple[int, ...]] = field(default_factory=list)
    name: str = ""
    _id_counter: itertools.count = field(
        default_factory=lambda: itertools.count(0), repr=False, compare=False
    )

    def __post_init__(self) -> None:
        # make sure id counter is past any existing id
        if self.labels:
            start = max(self.labels) + 1
        else:
            start = 0
        object.__setattr__(self, "_id_counter", itertools.count(start))

    # -- vertex management -------------------------------------------------
    def add_vertex(self, label: Label) -> int:
        vid = next(self._id_counter)
        self.labels[vid] = label
        return vid

    def add_face(self, vids: Sequence[int]) -> None:
        self.boundary.append(tuple(verts_cycle_canon(vids)))

    # -- introspection -----------------------------------------------------
    def face_labels(self, face: Sequence[int]) -> tuple[Label, ...]:
        return tuple(self.labels[v] for v in face)

    def num_vertices(self) -> int:
        return len(self.labels)

    def num_boundary_faces(self) -> int:
        return len(self.boundary)

    def num_active_faces(self) -> int:
        """Count of boundary faces with nonzero monomial (§4.1)."""
        return sum(1 for f in self.boundary
                   if _face_monomial_and_sign(self.face_labels(f))[0] != 0)

    def copy(self) -> "ArithComplex":
        return ArithComplex(
            labels=dict(self.labels),
            boundary=list(self.boundary),
            name=self.name,
        )

    # -- the invariant -----------------------------------------------------
    def signature(self) -> dict[Mono, int]:
        """Signed monomial signature c_K (theory-1.md eq. 2)."""
        c: dict[Mono, int] = defaultdict(int)
        for f in self.boundary:
            sign, mono = _face_monomial_and_sign(self.face_labels(f))
            if sign == 0:
                continue
            c[mono] += sign
        # drop zero entries (cancellation, §13 step 6)
        return {m: s for m, s in c.items() if s != 0}

    def value(self) -> sp.Expr:
        """Polynomial value Phi(K) (eq. 3)."""
        return phi(self.signature())


def verts_cycle_canon(verts: Sequence[int]) -> tuple[int, ...]:
    """Canonical cyclic ordering of a polygon's vertex list.

    Rotation- and reversal-invariant: returns the lexicographically smallest
    cyclic reading of the vertex tuple, taken over both directions.  Orientation
    is irrelevant for the unsigned face monomial m(F), so this canonical form
    identifies a face up to rotation and reversal.
    """
    n = len(verts)
    if n == 0:
        return ()
    if n == 1:
        return (verts[0],)
    if n == 2:
        return tuple(sorted(verts))
    start = min(range(n), key=lambda i: verts[i])
    a = tuple(verts[(start + i) % n] for i in range(n))
    b = tuple(verts[(start - i) % n] for i in range(n))
    return min(a, b)


def signature(complex_or_faces) -> dict[Mono, int]:
    """Signature from either an :class:`ArithComplex` or an iterable of faces."""
    if isinstance(complex_or_faces, ArithComplex):
        return complex_or_faces.signature()
    # iterable of label-sequences
    c: dict[Mono, int] = defaultdict(int)
    for labels_seq in complex_or_faces:
        sign, mono = _face_monomial_and_sign(labels_seq)
        if sign == 0:
            continue
        c[mono] += sign
    return {m: s for m, s in c.items() if s != 0}


def phi(sig: dict[Mono, int]) -> sp.Expr:
    """Reconstruct the polynomial from a signature (eq. 3)."""
    terms: list[sp.Expr] = []
    for mono, coeff in sig.items():
        if coeff == 0:
            continue
        terms.append(sp.Integer(coeff) * mono.to_sympy())
    if not terms:
        return sp.Integer(0)
    return sp.expand(sp.Add(*terms))


def normal_form(K: ArithComplex) -> dict[Mono, int]:
    """Expanded semantic normal form N(K) (theory-1.md §13).

    Exactly the signature after deleting zero faces, dropping 1-labels,
    reducing -1 mod 2, sorting, collecting, and cancelling — which is just
    ``K.signature()`` with the canonical Mono representation.  Eq. 23:
    N(K) == N(L)  iff  Phi(K) == Phi(L).
    """
    return K.signature()


def coeff_l1_norm(p: sp.Expr) -> int:
    """``|p|_{coeff,1} = sum_alpha |[X^alpha] p|`` (theory-1.md eq. 6).

    The minimal number of active boundary faces over all realizations
    (Proposition 4.1).
    """
    poly = sp.Poly(sp.expand(p), *sorted(p.free_symbols, key=lambda s: s.name))
    return sum(abs(c) for c in poly.coeffs())


# ---- local-move validity (§9) -------------------------------------------

def defect(P: ArithComplex, Q: ArithComplex) -> sp.Expr:
    """Defect ``D_{P,Q} = Phi_rel(P) - Phi_rel(Q)`` of a proposed move (eq. 18).

    The replacement P <-> Q is universally value-preserving iff this is 0.
    """
    return sp.expand(phi(P.signature()) - phi(Q.signature()))


def is_valid_move(P: ArithComplex, Q: ArithComplex) -> bool:
    """``D_{P,Q} == 0`` as a formal polynomial (Theorem 9.1)."""
    return sp.expand(defect(P, Q)) == 0
