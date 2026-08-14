"""Presentation-level graded data with Euler characteristic ``Phi``.

Theory §25.9 asks for a chain complex ``C(K)`` with ``chi(C(K)) = Phi(K)``
that is invariant, up to chain homotopy, under a specified family of arithmetic
moves.  This module provides only the historical first half of that request.

For every active boundary face it places one generator in homological degree
equal to the number of ``-1`` labels and multidegree equal to the face
monomial.  The direct sum over faces is ``CatPhi``.  Its differential is zero,
and its multigraded Euler characteristic is exactly ``Phi``.

Audit-2 scope correction.  ``CatPhi`` depends on the chosen signed face
presentation.  Inserting a positive and a negative copy of the same monomial
preserves ``Phi`` but changes the zero-differential homology.  Thus the table is
useful presentation data and an Euler-characteristic target; it is not a
move-invariant categorification and does not answer the distinguishing part of
§25.9.  Explicit chain maps and homotopies for a chosen generating move family
are a separate obligation assigned to work 46.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
from typing import Sequence

import sympy as sp

from .core import ArithComplex, Label, is_constant_label, is_variable_label

__all__ = [
    "CatPhi",
    "cat_label",
    "cat_face",
    "cat_phi",
    "euler_characteristic",
    "betti_table",
    "total_degree_specialization",
    "distinguishes_equal_phi",
    "POLY_ZERO",
]

POLY_ZERO = sp.Integer(0)


@dataclass(frozen=True)
class CatLabel:
    """The categorified vertex label as a single bigraded generator (or none).

    Attributes
    ----------
    present : bool
        False iff the label is 0 (the face is killed; no generator).
    h : int
        Homological degree of the generator (0 for +1 / variables, 1 for -1).
    q : tuple[int, ...]
        Multigrading (monomial exponent vector); the zero vector for constants.
    """
    present: bool
    h: int
    q: tuple[int, ...]

    @classmethod
    def of(cls, lbl: Label, axis: dict | None = None) -> "CatLabel":
        if is_constant_label(lbl):
            if lbl == 0:
                return cls(False, 0, ())
            if lbl == 1:
                return cls(True, 0, ())
            if lbl == -1:
                return cls(True, 1, ())
            raise ValueError(f"bad constant label {lbl!r}")
        if is_variable_label(lbl):
            ax = (axis or {}).get(lbl.name)
            if ax is None:
                raise ValueError(f"variable {lbl.name} has no axis; pass axis=...")
            e = tuple(0 for _ in range(ax)) + (1,) + tuple(0 for _ in range(ax + 1, 0))
            # build full zero vector with a 1 at position ax (len from axis dict)
            n = len(axis) if axis else ax + 1
            vec = [0] * n
            vec[ax] = 1
            return cls(True, 0, tuple(vec))
        raise TypeError(f"bad label {lbl!r}")


def cat_label(lbl: Label, axis: dict | None = None) -> CatLabel:
    """Categorified vertex label (one bigraded generator, or none for 0)."""
    return CatLabel.of(lbl, axis)


def _var_axis_and_syms(obj) -> tuple[dict[str, int], dict[str, sp.Symbol]]:
    """Map every variable name labelling a vertex to a stable axis index and
    to its actual :class:`sympy.Symbol` object (preserving assumptions such as
    ``integer=True``, so that the rebuilt monomials compare equal to the
    originals)."""
    cyclic, _ids, labels = _face_cycles_labels(obj)
    names = sorted({lbl.name for lbl in labels.values() if is_variable_label(lbl)})
    axis = {nm: i for i, nm in enumerate(names)}
    syms = {lbl.name: lbl for lbl in labels.values() if is_variable_label(lbl)}
    return axis, syms


def _face_cycles_labels(obj) -> tuple[list[tuple], list, dict]:
    """(cyclic_face_list, face_id_list, labels) — same convention as morse."""
    if hasattr(obj, "cells") and hasattr(obj, "_face_index"):
        from .cell import boundary_faces
        bf = boundary_faces(obj)
        return ([tuple(obj.faces[fid]) for fid in bf], list(bf), dict(obj.labels))
    if isinstance(obj, ArithComplex):
        return ([tuple(f) for f in obj.boundary], list(range(len(obj.boundary))),
                dict(obj.labels))
    raise TypeError(f"cannot read boundary from {type(obj).__name__}")


def cat_face(face_verts: Sequence[int], labels: dict,
             axis: dict[str, int]) -> CatLabel | None:
    """Categorified face = tensor over vertices.  Returns ``None`` if any
    vertex label is 0 (the face is killed)."""
    h = 0
    q = [0] * len(axis)
    for v in face_verts:
        cl = cat_label(labels[v], axis)
        if not cl.present:
            return None
        h += cl.h
        if cl.q:
            for i in range(len(q)):
                q[i] += cl.q[i]
    return CatLabel(True, h, tuple(q))


@dataclass
class CatPhi:
    """Presentation-level multigraded free abelian module for the face sum.

    Represented as a multiset (``Counter``) of bigrades ``(h, q)`` over the
    boundary faces; ``count`` is the rank of the free module in that bidegree.
    With zero differential it is simultaneously a chain complex and its
    homology, and ``chi = Phi``.  No move invariance is asserted.
    """
    counts: Counter          # (h, q: tuple) -> int (rank)
    axis: dict               # variable-name -> axis index
    symbols: dict            # variable-name -> sympy.Symbol (original assumptions)
    n_faces: int             # number of boundary faces (incl. zero/killed)
    n_active: int            # number of faces contributing a generator

    def rank(self, h: int, q: tuple) -> int:
        return self.counts.get((h, q), 0)

    def total_rank(self) -> int:
        return sum(self.counts.values())


def cat_phi(obj) -> CatPhi:
    """Build ``CatPhi(K)`` from a carrier/complex (theory §25.9)."""
    cyclic, _ids, labels = _face_cycles_labels(obj)
    axis, syms = _var_axis_and_syms(obj)
    counts: Counter = Counter()
    n_active = 0
    for f in cyclic:
        cl = cat_face(f, labels, axis)
        if cl is None:
            continue
        counts[(cl.h, cl.q)] += 1
        n_active += 1
    return CatPhi(counts=counts, axis=axis, symbols=syms,
                  n_faces=len(cyclic), n_active=n_active)


def euler_characteristic(cat: CatPhi) -> sp.Expr:
    """The multigraded Euler characteristic ``chi(CatPhi) = sum (-1)^h rank X^q``.

    Equals ``Phi(K)`` exactly (verified in the experiment)."""
    # group by multidegree q, summing (-1)^h * rank
    by_q: dict[tuple, sp.Expr] = defaultdict(lambda: sp.Integer(0))
    for (h, q), rank in cat.counts.items():
        coef = sp.Integer((-1) ** h * rank)
        mon = _monomial_from_q(q, cat)
        by_q[q] = sp.expand(by_q[q] + coef * mon)
    terms = [v for v in by_q.values() if v != 0]
    return sp.expand(sp.Add(*terms)) if terms else sp.Integer(0)


def _monomial_from_q(q: tuple, cat: CatPhi) -> sp.Expr:
    """Rebuild the monomial ``X^q`` from a multigrading vector (inverse axis).

    Uses the *original* :class:`sympy.Symbol` objects (with their assumptions,
    e.g. ``integer=True``) so the result compares equal to the face values and
    to ``Phi``."""
    inv = {i: nm for nm, i in cat.axis.items()}
    out = sp.Integer(1)
    for i, e in enumerate(q):
        if e:
            out = out * cat.symbols[inv[i]] ** e
    return out


def betti_table(cat: CatPhi) -> dict:
    """Multigraded Betti numbers ``beta_{h, alpha}`` as a nested dict.

    ``{h: {monomial-string: rank}}``; this is presentation data whose
    alternating sum is ``Phi = sum (-1)^h beta X^alpha``."""
    out: dict[int, dict[str, int]] = defaultdict(dict)
    for (h, q), rank in sorted(cat.counts.items()):
        mon = str(_monomial_from_q(q, cat))
        out[h][mon] = out[h].get(mon, 0) + rank
    return {h: dict(d) for h, d in sorted(out.items())}


def total_degree_specialization(cat: CatPhi) -> dict:
    """The bigraded Betti table specialized to (homological h, total q-degree).

    Collapses the multigrading to total monomial degree, giving the
    ``(h, j)``-graded ranks familiar from bigraded (Khovanov-style) homology."""
    out: dict = defaultdict(lambda: defaultdict(int))
    for (h, q), rank in cat.counts.items():
        out[h][sum(q)] += rank
    return {h: dict(d) for h, d in sorted(out.items())}


def distinguishes_equal_phi(K1, K2) -> tuple[bool, bool, str]:
    """Do ``K1``, ``K2`` have equal ``Phi`` but different graded tables?

    Returns ``(phi_equal, cat_equal, report)``.  ``phi_equal and not cat_equal``
    witnesses presentation dependence; it is not a move-invariant distinction.
    """
    from .morse import arithmetic_cocycle
    mu1 = arithmetic_cocycle(K1)
    mu2 = arithmetic_cocycle(K2)
    phi1 = sp.expand(sum(mu1.values()))
    phi2 = sp.expand(sum(mu2.values()))
    c1 = cat_phi(K1)
    c2 = cat_phi(K2)
    phi_equal = sp.expand(phi1 - phi2) == 0
    cat_equal = c1.counts == c2.counts
    report = (f"Phi(K1)={phi1}  Phi(K2)={phi2}  Phi-equal={phi_equal}; "
              f"CatPhi-equal={cat_equal}  "
              f"(beta1={dict(c1.counts)} beta2={dict(c2.counts)})")
    return phi_equal, cat_equal, report
