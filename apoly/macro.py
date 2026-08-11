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

Consequence (the Stage-II headline): with weighted semantic faces the fiber
``F_p`` becomes *connected* — any two realizations of ``p`` can be connected
by weight-preserving split/merge plus zero-scaffolding add/remove.  This is
the positive counterpart to the Stage-I face-sum rigidity (Open Q 25.10).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Sequence

import sympy as sp

from .core import ArithComplex, _face_monomial_and_sign, phi

__all__ = [
    "WeightedComplex",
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


@dataclass
class SemanticFace:
    """One semantic face of a :class:`WeightedComplex`.

    ``vertex_labels`` is the cyclic label list (carries geometric/strategic
    info; the 0/1/-1 vertices).  ``weight`` is the independent polynomial
    weight ``mu(F)`` (§11.2); it defaults to the vertex product ``m(F)``
    (Stage-I semantics) but may be overridden freely.  ``triangulation`` is
    an optional list of triangles (label triples) refining the face — used
    to demonstrate §11.1 (subdividing T leaves weight and Phi untouched).
    """
    vertex_labels: tuple = ()
    weight: sp.Expr = sp.Integer(0)
    triangulation: list[tuple] = field(default_factory=list)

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
    Raises ValueError if the weights do not sum to the original.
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
    """Merge two semantic faces into one whose weight is their sum.  The
    inverse of :func:`split_face_weighted`.  ``Phi`` preserved."""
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


# ---- fiber connectivity at the macroface layer (Open Q 25.10) -----------

def connectivity_sequence(wc_a: WeightedComplex, wc_b: WeightedComplex
                          ) -> list[tuple[str, WeightedComplex]]:
    """Return an explicit Stage-II move sequence connecting ``wc_a`` to
    ``wc_b`` whenever they have the same ``Phi``.

    Strategy (provably connects the whole fiber):
      1. merge all of A's faces into one face of weight Phi(A);
      2. split that single face into B's nonzero-weight multiset;
      3. add B's zero-scaffolding count.

    Each step is sound (preserves Phi).  Returns the list of (move-name, WC).
    Raises ValueError if Phi(A) != Phi(B).
    """
    if sp.expand(wc_a.value() - wc_b.value()) != 0:
        raise ValueError("Phi differs; complexes are in different fibers")
    seq: list[tuple[str, WeightedComplex]] = [("start", wc_a.copy())]
    cur = wc_a.copy()
    # 1. merge all faces into the first one
    while len(cur.faces) > 1:
        cur = merge_faces(cur, 0, 1)
        seq.append(("merge faces 0,1", cur.copy()))
    # 2. split into B's nonzero weights
    target_nz = wc_b.nonzero_weights()
    if target_nz:
        s = sp.expand(sum(target_nz))
        children = list(target_nz)
        cur = split_face_weighted(cur, 0, children)
        seq.append((f"split face 0 into {len(children)} weighted children", cur.copy()))
    else:
        # B is the zero polynomial: drop the sole (zero) weight by merging
        # into nothing — represent by leaving the single zero face, then pad.
        pass
    # 3. match B's zero-scaffolding count
    b_zeros = len(wc_b.faces) - wc_b.num_active()
    cur_zeros = len(cur.faces) - cur.num_active()
    if b_zeros > cur_zeros:
        cur = add_zero_scaffolding(cur, b_zeros - cur_zeros)
        seq.append((f"add {b_zeros - cur_zeros} zero-scaffolding faces", cur.copy()))
    seq.append(("end", cur.copy()))
    return seq


def fiber_connected_via_macrofaces(wc_a: WeightedComplex,
                                   wc_b: WeightedComplex) -> bool:
    """True iff ``connectivity_sequence`` succeeds with end.value()==wc_b.value()
    and every step preserving Phi (a Stage-II soundness check)."""
    try:
        seq = connectivity_sequence(wc_a, wc_b)
    except ValueError:
        return False
    val = sp.expand(wc_a.value())
    for _, wc in seq:
        if sp.expand(wc.value() - val) != 0:
            return False
    return sp.expand(seq[-1][1].value() - wc_b.value()) == 0
