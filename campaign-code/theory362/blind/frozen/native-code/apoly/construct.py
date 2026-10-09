"""Stage-I geometric constructions: monomial pyramids, gluing, convolution.

Implements theory-1.md §3 (realization theorem), §7 (addition / negation /
multiplication), §8 (distributivity).
"""

from __future__ import annotations

import itertools
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from typing import Sequence

import sympy as sp

from .core import (
    ArithComplex,
    Label,
    Mono,
    _face_monomial_and_sign,
    is_constant_label,
    is_variable_label,
    phi,
    signature,
    verts_cycle_canon,
)

__all__ = [
    "monomial_pyramid",
    "realize_disjoint",
    "realize_glued",
    "disjoint_union",
    "glue_faces",
    "zero_port_glue",
    "convolve",
    "multiply",
    "negate",
    "find_zero_port",
    "glue_chain",
]


def monomial_pyramid(variables: Sequence[sp.Symbol], sign: int = 1,
                     name: str = "", ports: int = 2) -> ArithComplex:
    """Standard monomial pyramid realizing ``sign * prod(variables)``.

    Theory-1.md §3.1.  The base polygon has cyclic labels

        [sign, x_1, ..., x_d, 1, 1, ..., 1]

    (with ``ports+1`` trailing 1-vertices, giving ``ports`` adjacent (1,1)
    pairs and hence ``ports`` distinct lateral (0,1,1) zero-ports) and is
    coned to an apex labeled 0.  The base face contributes
    ``sign * x_1 ... x_d``; every lateral face contains the 0-apex and hence
    contributes 0.  Two ports per pyramid let us chain-glue while always
    retaining a free port (Proposition 3.1).

    For a constant monomial (no variables) the base is ``[sign, 1, ...]``.
    """
    assert sign in (-1, 1)
    assert ports >= 1
    K = ArithComplex(name=name or f"pyr({sign},{''.join(v.name for v in variables)})")
    apex = K.add_vertex(0)  # 0-apex
    base_ids: list[int] = []
    base_ids.append(K.add_vertex(sign))
    for x in variables:
        base_ids.append(K.add_vertex(x))
    for _ in range(ports + 1):  # ports+1 ones => ports adjacent (1,1) pairs
        base_ids.append(K.add_vertex(1))
    K.boundary.append(tuple(base_ids))  # base polygon
    n = len(base_ids)
    for i in range(n):
        K.boundary.append((apex, base_ids[i], base_ids[(i + 1) % n]))
    return K


def disjoint_union(K: ArithComplex, L: ArithComplex, name: str = "") -> ArithComplex:
    """Disjoint union K sqcup L (theory-1.md §7.1).

    Fresh ids are minted for L's vertices; boundary faces are concatenated.
    Phi(K sqcup L) = Phi(K) + Phi(L) (eq. 9).
    """
    M = ArithComplex(name=name or f"{K.name}+{L.name}")
    # copy K
    rename_K: dict[int, int] = {}
    for vid, lbl in K.labels.items():
        rename_K[vid] = M.add_vertex(lbl)
    for f in K.boundary:
        M.boundary.append(tuple(rename_K[v] for v in f))
    # copy L with fresh ids
    rename_L: dict[int, int] = {}
    for vid, lbl in L.labels.items():
        rename_L[vid] = M.add_vertex(lbl)
    for f in L.boundary:
        M.boundary.append(tuple(rename_L[v] for v in f))
    return M


def _label_preserving_isomorphism(
    K: ArithComplex, faceK: tuple[int, ...],
    L: ArithComplex, faceL: tuple[int, ...],
) -> dict[int, int] | None:
    """Find a cyclic alignment of two equal-length faces mapping K-ids -> L-ids
    that preserves labels.  Returns None if none exists."""
    n = len(faceK)
    if len(faceL) != n:
        return None
    labK = [K.labels[v] for v in faceK]
    labL = [L.labels[v] for v in faceL]
    for shift in range(n):
        cand = labL[shift:] + labL[:shift]
        if cand == labK:
            return {faceK[i]: faceL[(i + shift) % n] for i in range(n)}
    # also reversed orientation (faces are un-oriented for the monomial)
    revL = list(reversed(labL))
    for shift in range(n):
        cand = revL[shift:] + revL[:shift]
        if cand == labK:
            rfaceL = list(reversed(faceL))
            return {faceK[i]: rfaceL[(i + shift) % n] for i in range(n)}
    return None


def glue_faces(K: ArithComplex, faceK: tuple[int, ...],
               L: ArithComplex, faceL: tuple[int, ...],
               name: str = "") -> ArithComplex:
    """Glue K and L along two label-preserving-isomorphic boundary faces.

    Theory-1.md §7.2.  The two faces are identified and *removed* from the
    external boundary (they become internal).  Returns the glued complex.
    The caller is responsible for the gluing preserving labels; if the two
    faces are not label-isomorphic a ValueError is raised.

    The correction term of eq. (10) is handled by the caller via
    :func:`apoly.core.defect` if needed; here we implement the raw operation.
    """
    vmap = _label_preserving_isomorphism(K, faceK, L, faceL)
    if vmap is None:
        raise ValueError("faces are not label-preserving isomorphic; cannot glue")

    M = ArithComplex(name=name or f"{K.name}~{L.name}")
    # Bring in all of K (fresh ids in M)
    renK: dict[int, int] = {}
    for vid, lbl in K.labels.items():
        renK[vid] = M.add_vertex(lbl)
    # Bring in L, but L-vertices that appear in faceL merge with the
    # corresponding K-vertex (via vmap).  Other L-vertices get fresh ids.
    renL: dict[int, int] = {}
    inv_vmap = {lvid: kvid for kvid, lvid in vmap.items()}
    for vid, lbl in L.labels.items():
        if vid in inv_vmap:
            renL[vid] = renK[inv_vmap[vid]]
        else:
            renL[vid] = M.add_vertex(lbl)
    # add faces, skipping the two glued faces
    fK_set = {faceK}
    fL_set = {faceL}
    for f in K.boundary:
        if f in fK_set:
            continue
        M.boundary.append(tuple(renK[v] for v in f))
    for f in L.boundary:
        # canonicalise L-face to compare against faceL
        fc = verts_cycle_canon(f)
        if fc in {verts_cycle_canon(faceL)}:
            continue
        M.boundary.append(tuple(renL[v] for v in f))
    return M


def _lab_sort_key(lbl):
    """Sort key that orders constants before variables without comparing them."""
    if is_constant_label(lbl):
        return (0, lbl)
    return (1, lbl.name)


def find_zero_port(K: ArithComplex) -> tuple[int, ...] | None:
    """Return a boundary face of K whose labels are exactly {0,1,1} (the
    standard zero port, theory-1.md §3.1), or None."""
    for f in K.boundary:
        labs = sorted((K.labels[v] for v in f), key=_lab_sort_key)
        if labs == [0, 1, 1]:
            return f
    return None


def zero_port_glue(K: ArithComplex, L: ArithComplex, name: str = "") -> ArithComplex:
    """Glue K and L through their standard (0,1,1) zero ports (§3.2, §7.1).

    Because the glued port faces each contribute 0, the value is additive
    (eq. 9).  This realizes a *connected* sum-of-pyramids carrier (a 3-ball,
    Proposition 3.1).
    """
    pK = find_zero_port(K)
    pL = find_zero_port(L)
    if pK is None or pL is None:
        raise ValueError("both complexes need a (0,1,1) zero port")
    return glue_faces(K, pK, L, pL, name=name)


def glue_chain(complexes: Sequence[ArithComplex], name: str = "") -> ArithComplex:
    """Successively zero-port-glue a list of complexes left-to-right."""
    if not complexes:
        return ArithComplex(name=name)
    acc = complexes[0]
    for K in complexes[1:]:
        acc = zero_port_glue(acc, K)
    if name:
        acc.name = name
    return acc


# ---- realization of arbitrary polynomials (§3.2) ------------------------

def _expand_to_signed_monoms(p: sp.Expr) -> list[tuple[Mono, int]]:
    """Decompose a polynomial into a list of (monomial, signed-coefficient)
    atoms, one per unit of |coefficient| (so coefficient -3 -> three copies
    of the negative monomial)."""
    p = sp.expand(p)
    if p == 0:
        return []
    syms = sorted(p.free_symbols, key=lambda s: s.name)
    if not syms:
        # nonzero constant
        c = int(p)
        sign = 1 if c > 0 else -1
        return [(Mono(), sign)] * abs(c)
    poly = sp.Poly(p, *syms)
    out: list[tuple[Mono, int]] = []
    for monom, coeff in zip(poly.monoms(), poly.coeffs()):
        pairs = [(g, int(e)) for g, e in zip(poly.gens, monom) if e]
        m = Mono(tuple(sorted(pairs, key=lambda pe: pe[0].name)))
        c = int(coeff)
        sign = 1 if c > 0 else -1
        out.extend([(m, sign)] * abs(c))
    return out


def realize_disjoint(p: sp.Expr, name: str = "") -> ArithComplex:
    """Realize polynomial p as a disjoint union of monomial pyramids (§3.2).

    Uses |c_alpha| copies of each monomial pyramid with the appropriate sign.
    """
    atoms = _expand_to_signed_monoms(p)
    if not atoms:
        return ArithComplex(name=name or "empty")
    pyramids = [
        monomial_pyramid([v for v, n in mono.exps for _ in range(n)], sign)
        for mono, sign in atoms
    ]
    acc = pyramids[0]
    for pyr in pyramids[1:]:
        acc = disjoint_union(acc, pyr)
    if name:
        acc.name = name
    return acc


def realize_glued(p: sp.Expr, name: str = "") -> ArithComplex:
    """Realize polynomial p as a *connected* complex (PL 3-ball) by gluing
    monomial pyramids through zero ports (Proposition 3.1)."""
    atoms = _expand_to_signed_monoms(p)
    if not atoms:
        return ArithComplex(name=name or "empty")
    pyramids = [
        monomial_pyramid([v for v, n in mono.exps for _ in range(n)], sign)
        for mono, sign in atoms
    ]
    acc = glue_chain(pyramids)
    if name:
        acc.name = name
    return acc


# ---- arithmetic on signatures (§7.4, §7.5) ------------------------------

def negate(K: ArithComplex, name: str = "") -> ArithComplex:
    """Return a complex realizing -Phi(K) by flipping the sign of each
    pyramid copy.  Concretely: relabel every face's first strategic constant
    by adding one extra -1 vertex to each external face would change geometry;
    the clean signature-level negation is done by negating the signature.
    For a geometric representative we rebuild from -Phi(K) via monomial
    pyramids (§7.4)."""
    return realize_glued(-K.value(), name=name or f"-{K.name}")


def convolve(cK: dict[Mono, int], cL: dict[Mono, int]) -> dict[Mono, int]:
    """Convolution of two signatures (theory-1.md eq. 13).

    (cK * cL)(alpha) = sum_{beta+gamma=alpha} cK(beta) cL(gamma).

    Satisfies Phi(cK*cL) = Phi(cK) * Phi(cL) (eq. 14).  Addition of monomials
    is exponent-vector addition.
    """
    out: dict[Mono, int] = defaultdict(int)
    for b, cb in cK.items():
        if cb == 0:
            continue
        for g, cg in cL.items():
            if cg == 0:
                continue
            out[b + g] += cb * cg
    return {m: s for m, s in out.items() if s != 0}


def multiply(K: ArithComplex, L: ArithComplex, name: str = "") -> ArithComplex:
    """Geometric product K (x) L: realize the convolution cK * cL by glued
    monomial pyramids (theory-1.md §7.5).

    Phi(K (x) L) = Phi(K) * Phi(L) (eq. 14).
    """
    c = convolve(K.signature(), L.signature())
    p = phi(c)
    return realize_glued(p, name=name or f"{K.name}(x){L.name}")
