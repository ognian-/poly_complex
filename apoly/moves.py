"""Local geometric rules, subdivision, and patch enumeration.

Implements theory-1.md §9 (context-independent replacement), §10 (why ordinary
subdivision fails), §10.3 (exact local conservation law), §11 (valid remedies).
"""

from __future__ import annotations

import itertools
from collections import Counter
from dataclasses import dataclass
from typing import Iterable, Iterator, Sequence

import sympy as sp

from .core import (
    ArithComplex,
    Label,
    Mono,
    _face_monomial_and_sign,
    defect,
    is_constant_label,
    is_valid_move,
    is_variable_label,
    lab_sort_key,
    phi,
    signature,
)

__all__ = [
    "stellar_subdivide",
    "stellar_defect",
    "barycentric_subdivide_face",
    "valid_subdivision_examples",
    "enumerate_disk_patches",
    "patch_signature",
    "Move",
    "discover_moves",
]


# ---- stellar subdivision of a single polygonal face (§10.1) -------------

def stellar_subdivide(K: ArithComplex, face_idx: int, center_label: Label,
                      in_place: bool = False) -> ArithComplex:
    """Stellar-subdivide one boundary face of K from a new central vertex.

    Replaces the chosen polygonal face (of valence n) by n triangles
    ``(center, v_i, v_{i+1})``.  The new vertex carries ``center_label``.

    Theory-1.md §10.1: the old face contributed ``prod x_i``; the new
    contribution is ``center_label * sum_i x_i x_{i+1}``.  This is generically
    *not* equal, so the move has nonzero defect (eq. 20).
    """
    K = K if in_place else K.copy()
    face = K.boundary[face_idx]
    center = K.add_vertex(center_label)
    # replace the face by triangles
    K.boundary.pop(face_idx)
    n = len(face)
    for i in range(n):
        K.boundary.append((center, face[i], face[(i + 1) % n]))
    return K


def stellar_defect(K: ArithComplex, face_idx: int, center_label: Label) -> sp.Expr:
    """Defect of stellar-subdividing one face with the given center label.

    Returns ``m(F) - center_label * sum_i x_i x_{i+1}`` as a formal polynomial
    (theory-1.md eq. 20 specialised to ``t = center_label``).
    """
    face = K.boundary[face_idx]
    labs = [K.labels[v] for v in face]
    old = sp.Integer(1)
    for l in labs:
        old = old * l
    new = sp.Integer(0)
    n = len(labs)
    for i in range(n):
        new = new + center_label * labs[i] * labs[(i + 1) % n]
    return sp.expand(old - new)


def barycentric_subdivide_face(K: ArithComplex, face_idx: int,
                               new_labels: Sequence[Label]) -> ArithComplex:
    """Replace one polygonal face by a fan from a central vertex *and* insert
    one new vertex per edge with the supplied labels.

    ``new_labels[0]`` is the central-vertex label; ``new_labels[1:]`` label the
    edge midpoints.  For a pure study of the degree obstruction (§10.2) we
    usually only need stellar subdivision; this routine is provided for
    completeness.
    """
    K = K.copy()
    face = K.boundary[face_idx]
    n = len(face)
    if len(new_labels) != n + 1:
        raise ValueError("need 1 center + n edge labels")
    center = K.add_vertex(new_labels[0])
    mid: list[int] = [K.add_vertex(new_labels[i + 1]) for i in range(n)]
    K.boundary.pop(face_idx)
    for i in range(n):
        K.boundary.append((face[i], mid[i], center, mid[(i + 1) % n]))
    return K


# ---- examples of *valid* subdivisions (§10.3) ---------------------------

def valid_subdivision_examples() -> list[tuple[str, tuple[Label, ...],
                                               list[tuple[Label, ...]]]]:
    """Return a small catalogue of face-subdivisions that satisfy the exact
    local conservation law (eq. 21): m(F) = sum m(child).

    Each entry is ``(name, parent_labels, child_label_lists)``.  These are the
    'valid examples' listed in §10.3.
    """
    a, b, c, d = (sp.Symbol(s, integer=True) for s in "abcd")
    examples: list[tuple[str, tuple[Label, ...], list[tuple[Label, ...]]]] = []

    # (1) Subdividing a zero face into faces that all contain a 0-vertex.
    examples.append((
        "zero-face stays zero",
        (a, b, 0),
        [(a, 0, 1), (b, 0, 1)],   # both children killed by 0
    ))

    # (2) Inserting a 1-vertex along the boundary without splitting semantics:
    #     a single face (a,b) split into one triangle (a,b,1) plus a zero face.
    examples.append((
        "pad with 1, kill the rest",
        (a, b),
        [(a, b, 1), (1, 0, 1)],
    ))

    # (3) Insert two -1 vertices into a face boundary: net sign unchanged.
    examples.append((
        "two -1 vertices, sign preserved",
        (a, b),
        [(a, b, -1, -1), (1, 0, 1)],
    ))

    # (4) Keep one child carrying the full monomial, kill all others.
    examples.append((
        "one child keeps monomial",
        (a, b, c, d),
        [(a, b, c, d), (0, 1, 1), (0, 1, 1)],
    ))

    # (5) Insert a cancelling pair alongside a child that keeps the monomial:
    #     parent value ab = ab + (c^2) + (-c^2).
    examples.append((
        "signed cancellation pair",
        (a, b),
        [(a, b, 1), (c, c, 1), (c, c, -1)],
    ))

    return examples


def check_conservation(parent_labels: Sequence[Label],
                       child_label_lists: Sequence[Sequence[Label]]) -> sp.Expr:
    """Return m(parent) - sum m(children); 0 means the conservation law (21)
    holds and the subdivision is universally valid."""
    parent = sp.Integer(1)
    for l in parent_labels:
        parent = parent * l
    children = sp.Integer(0)
    for ch in child_label_lists:
        term = sp.Integer(1)
        for l in ch:
            term = term * l
        children = children + term
    return sp.expand(parent - children)


# ---- patch enumeration for rule discovery (§9.2) ------------------------

def patch_signature(boundary_labels: Sequence[Label],
                    face_label_lists: Sequence[Sequence[Label]]) -> dict[Mono, int]:
    """Relative signature of a disk patch.

    ``boundary_labels`` are the labels on the outer interface cycle; they are
    *not* summed (they parametrise the move, §9.1).  ``face_label_lists`` are
    the exposed internal faces of the patch, each a tuple of labels of any
    valence >= 2.  The relative value Phi_rel(P) sums the monomials of those
    exposed faces.
    """
    c: Counter = Counter()
    for face in face_label_lists:
        sign, mono = _face_monomial_and_sign(face)
        if sign == 0:
            continue
        c[mono] += sign
    return {m: s for m, s in c.items() if s != 0}


@dataclass
class Move:
    """A discovered local move: replacement P <-> Q on a fixed interface."""
    interface: tuple[Label, ...]
    P_faces: tuple[tuple[Label, ...], ...]
    Q_faces: tuple[tuple[Label, ...], ...]

    def signature_P(self) -> dict[Mono, int]:
        return patch_signature(self.interface, self.P_faces)

    def signature_Q(self) -> dict[Mono, int]:
        return patch_signature(self.interface, self.Q_faces)

    def is_valid(self) -> bool:
        return self.signature_P() == self.signature_Q()

    def describe(self) -> str:
        def fmt(faces):
            return "+".join(
                "".join(("·" if l == 1 else ("∅" if l == 0 else
                          ("-" if l == -1 else l.name))) for l in f)
                for f in faces)
        return f"[{fmt(self.P_faces)}] <-> [{fmt(self.Q_faces)}]"


def enumerate_disk_patches(interface: Sequence[Label],
                           aux_label_set: Sequence[Label],
                           n_internal_verts: int) -> Iterator[tuple[tuple[Label, ...], ...]]:
    """Enumerate triangulations of a disk whose boundary is the given
    interface cycle, using at most ``n_internal_verts`` auxiliary vertices
    labeled from ``aux_label_set``.

    A 'triangulation of a disk' here means a set of triangles whose union is a
    topological disk with the prescribed boundary, i.e. every interface edge
    appears in exactly one triangle and every other edge appears in exactly
    two triangles.  For small interfaces this is a finite, enumerable set.

    For Stage-I rule discovery we restrict to *minimal* triangulations of
    an n-gon (n-2 triangles, no interior vertices) plus optionally a single
    interior vertex (n triangles, coned fan).  These already expose the
    meaningful rule structure.
    """
    n = len(interface)
    # Strategy: enumerate triangulations via ear-clipping recursion on the
    # boundary polygon, assigning labels only from the interface (the ears
    # are interface triples).  Interior vertices added via a central fan.
    if n < 3:
        return

    # (A) triangulations using only boundary vertices (no aux vertices)
    if n_internal_verts == 0:
        yield from _triangulate_polygon(tuple(range(n)), 0, n - 1,
                                         label_lookup=lambda i: interface[i])
        return

    # (B) one interior vertex coned to every boundary edge; its label ranges
    #     over aux_label_set.
    if n_internal_verts == 1:
        for lab in aux_label_set:
            tris: list[tuple[Label, ...]] = []
            for i in range(n):
                tris.append((lab, interface[i], interface[(i + 1) % n]))
            yield tuple(tris)
        return


def _triangulate_polygon(verts, lo, hi, label_lookup):
    """Recursive ear-clip enumeration of triangulations of polygon
    verts[lo..hi].  Yields tuples of label-triples."""
    if hi - lo + 1 < 3:
        yield tuple()
        return
    if hi - lo + 1 == 3:
        tri = (label_lookup(verts[lo]), label_lookup(verts[lo + 1]),
               label_lookup(verts[hi]))
        yield (tri,)
        return
    # fix edge (lo, hi); choose third vertex k in (lo, hi)
    for k in range(lo + 1, hi):
        tri = (label_lookup(verts[lo]), label_lookup(verts[k]), label_lookup(verts[hi]))
        lefts = list(_triangulate_polygon(verts, lo, k, label_lookup))
        rights = list(_triangulate_polygon(verts, k, hi, label_lookup))
        for l in lefts:
            for r in rights:
                yield (tri,) + l + r


def discover_moves(interface: Sequence[Label],
                   aux_label_set: Sequence[Label],
                   max_internal: int = 1) -> list[Move]:
    """Discover all valid moves on a given interface (§9.2).

    Enumerates all disk patches with the given outer interface (and up to
    ``max_internal`` auxiliary interior vertices labeled from aux_label_set),
    computes each patch's relative signature, and returns every pair
    (P, Q) of distinct patches with equal signature — i.e. every context-
    independent value-preserving replacement (Theorem 9.1).
    """
    patches: list[tuple[tuple[Label, ...], ...]] = []
    for nint in range(0, max_internal + 1):
        patches.extend(enumerate_disk_patches(interface, aux_label_set, nint))
    return _pair_equal_signatures(interface, patches)


def discover_subdivision_moves(parent_labels: Sequence[Label],
                               aux_label_set: Sequence[Label],
                               max_internal: int = 1) -> list[Move]:
    """Discover value-preserving subdivisions of a single polygonal face.

    This is the most natural Stage-I move setting (theory-1.md §9.1, §10.3):
    the patch P is the parent face itself (one n-gon, value ``prod(parent)``),
    and Q ranges over triangulations / internal-vertex fans of the same disk.
    A move is valid iff ``prod(parent) == sum m(child)`` (eq. 21).

    Returns every nontrivial valid subdivision.
    """
    parent = tuple(parent_labels)
    patches: list = [parent]  # the trivial patch (the parent face as one face)
    for nint in range(0, max_internal + 1):
        patches.extend(enumerate_disk_patches(parent, aux_label_set, nint))
    moves = _pair_equal_signatures(parent, patches)
    # drop the identity (P == Q as label-multisets)
    moves = [m for m in moves if m.P_faces != m.Q_faces]
    return moves


def _pair_equal_signatures(interface, patches) -> list[Move]:
    # normalise and dedupe patches by canonical label-key
    seen = set()
    uniq: list[tuple[tuple[Label, ...], ...]] = []
    for p in patches:
        p_norm = p if isinstance(p[0], tuple) else (tuple(p),)
        key = tuple(sorted(
            tuple(sorted((lab_sort_key(l) for l in f))) for f in p_norm
        ))
        if key in seen:
            continue
        seen.add(key)
        uniq.append(p_norm)
    # group by signature
    by_sig: dict[tuple, list[tuple[tuple[Label, ...], ...]]] = {}
    for p in uniq:
        sig = patch_signature(interface, p)
        key = tuple(sorted((m, c) for m, c in sig.items()))
        by_sig.setdefault(key, []).append(p)
    moves: list[Move] = []
    for key, group in by_sig.items():
        if len(group) < 2:
            continue
        for i in range(len(group)):
            for j in range(i + 1, len(group)):
                moves.append(Move(interface=tuple(interface),
                                  P_faces=group[i],
                                  Q_faces=group[j]))
    return moves
