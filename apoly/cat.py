"""Categorification of the face polynomial Phi (theory §25.9).

Theory-1.md §25.9 asks for a chain complex (or higher object) ``C(K)`` with

    chi(C(K)) = Phi(K),

invariant up to chain homotopy under a chosen complete family of arithmetic
moves, and asks whether the resulting *homology* can distinguish complexes with
equal polynomials but different rewrite / incidence / knot structure.  This
module builds the first such object on the work-7 carrier and answers the
distinguishing question positively.

The construction — a multigraded face-resolution complex ``CatPhi(K)``.
Recall (theory eq. before (1), eq. 3) that

    Phi(K) = sum_{F in dK} prod_{v in F} ell(v) = sum_F face_value(F),

a sum over boundary 2-faces of the product of vertex labels (with a 0-vertex
killing the face and a -1-vertex flipping the sign).  Categorify each *vertex
label* as a one-generator bigraded free abelian group:

    ell = 0   ->  0                          (the face is killed)
    ell = +1  ->  Z<g> in bidegree (h=0, q=0)      chi-factor +1
    ell = -1  ->  Z<g> in bidegree (h=1, q=0)      chi-factor -1
    ell = x_i ->  Z<g> in bidegree (h=0, q=e_i)    chi-factor x_i

(h is the *homological* grading, q the *multigrading* by monomial exponent).
Tensor over the vertices of a face and sum over faces:

    CatFace(F) = tensor_{v in F} CatLabel(ell(v))      (one generator)
    CatPhi(K)  = direct sum_{F in dK} CatFace(F)       (bigraded free module)

Then ``CatPhi(K)`` is a chain complex with zero differential (concentrated in
homological degree ``h = #{-1-vertices of F}``, multidegree ``q =`` the face
monomial), and its multigraded Euler characteristic is *exactly*

    chi(CatPhi(K)) = sum_F (-1)^{h(F)} X^{q(F)} = sum_F face_value(F) = Phi(K).

So ``Phi`` is the Euler characteristic of a bigraded free module — it is
*decategorified* by taking chi.  The *categorified* invariant is the multigraded
Betti table

    beta_{h, alpha}(K) = #{boundary faces F : #{-1 in F} = h,  monomial(F) = X^alpha},

which refines ``Phi``: ``Phi = sum_{h,alpha} (-1)^h beta_{h,alpha} X^alpha``.
Two carriers with equal ``Phi`` but different face decompositions have
different Betti tables, so the categorification distinguishes them (§25.9,
answered positively — see :func:`distinguishes_equal_phi`).

Honest scope.  The differential here is zero — this is the *minimal*
categorification (it lifts ``Phi`` from a polynomial to a bigraded module / chain
complex, the strongest statement that is canonical from the carrier alone).  A
nonzero Khovanov-style differential (from a chosen resolution structure on
variable-vertices, or from carrier edge-incidence) is the natural refinement
that would make the *homology* a finer still invariant; it does not change
``chi = Phi`` (Euler characteristic is a chain-homotopy invariant) and is
flagged as the next step.  Even with zero differential, the multigraded module
already refines ``Phi`` and distinguishes equal-``Phi`` carriers.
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
    """The categorified face polynomial: a multigraded free abelian module.

    Represented as a multiset (``Counter``) of bigrades ``(h, q)`` over the
    boundary faces; ``count`` is the rank of the free module in that bidegree.
    With zero differential this is simultaneously the chain complex ``C(K)`` and
    its homology, and ``chi = Phi``.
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

    ``{h: {monomial-string: rank}}``; this is the *categorified* invariant that
    refines ``Phi`` (``Phi = sum (-1)^h beta X^alpha``)."""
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
    """Do ``K1``, ``K2`` have equal ``Phi`` but different categorifications?

    Returns ``(phi_equal, cat_equal, report)``.  ``phi_equal and not cat_equal``
    is the §25.9 distinguishing case: the categorification refines ``Phi``.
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
