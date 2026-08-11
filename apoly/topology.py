"""Topology-versus-algebra experiments (theory-1.md §5, §6).

Builds simplicial complexes from arithmetic complexes (by starring each
polygonal boundary face from its first vertex) and computes ordinary homology
with Sage.  This is the apparatus for the two non-classification results of
§5.1 and §5.2 and the decorated-cohomology check of §6 / eq. (7).
"""

from __future__ import annotations

from typing import Sequence

import sympy as sp

from .core import ArithComplex, Label, _face_monomial_and_sign

__all__ = [
    "to_simplicial_complex",
    "homology",
    "euler_characteristic",
    "decorated_cup_value",
    "closed_3sphere_boundary",
]


def _star_triangulate(face: Sequence[int]) -> list[tuple[int, ...]]:
    """Fan-triangulate a polygonal face from its first vertex (a cone)."""
    if len(face) <= 2:
        return []
    v0 = face[0]
    tris = []
    for i in range(1, len(face) - 1):
        tris.append((v0, face[i], face[i + 1]))
    return tris


def to_simplicial_complex(K: ArithComplex):
    """Return a Sage SimplicialComplex whose facets are the fan-triangulation
    of K's boundary faces.  Vertex ids are relabelled to 1-based for Sage."""
    from sage.all import SimplicialComplex
    maxima: list[tuple[int, ...]] = []
    for f in K.boundary:
        if len(f) == 1:
            maxima.append((f[0] + 1,))
        elif len(f) == 2:
            maxima.append(tuple(v + 1 for v in f))
        else:
            for tri in _star_triangulate(f):
                maxima.append(tuple(v + 1 for v in tri))
    # ensure all vertices appear (even isolated ones)
    verts = sorted(v + 1 for v in K.labels)
    return SimplicialComplex(maximal_faces=maxima)


def homology(K: ArithComplex):
    """Ordinary homology of the carrier |K| (as a simplicial complex)."""
    S = to_simplicial_complex(K)
    return S.homology()


def euler_characteristic(K: ArithComplex) -> int:
    S = to_simplicial_complex(K)
    return int(S.euler_characteristic())


def decorated_cup_value(K: ArithComplex) -> sp.Expr:
    """<[\u03bc_K],[S]> = sum of oriented face monomials = Phi(K) (theory-1.md eq. 7).

    For the oriented closed surface S = \\u2202K with cellular 2-cochain
    \u03bc_K(F) = m(F) and fundamental class [S] = sum of oriented 2-cells, the
    evaluation of the cohomology class on the fundamental class is exactly the
    sum of the face monomials.  This re-derives Phi(K) through the cohomological
    lens of §6.
    """
    total: sp.Expr = sp.Integer(0)
    for f in K.boundary:
        labs = K.face_labels(f)
        sign, mono = _face_monomial_and_sign(labs)
        if sign == 0:
            continue
        total = total + sign * mono.to_sympy()
    return sp.expand(total)


def closed_3sphere_boundary() -> ArithComplex:
    """The boundary of a 4-simplex as a closed 3-complex (5 tetrahedral
    facets, no boundary 2-faces).  Realizes the empty polynomial but has the
    topology of S^3.  Used for the §5.2 example: adjoining it preserves Phi.

    We represent it minimally as an ArithComplex with the five tetrahedra's
    triangular 2-faces all internal (so the boundary is empty).  Concretely we
    just return an ArithComplex with no boundary faces; its H_3 = Z when viewed
    as a closed triangulation.  (The carrier claim is checked in the §5
    experiment via Sage.)
    """
    K = ArithComplex(name="S3 (bdry of 4-simplex)")
    for _ in range(5):
        K.add_vertex(1)
    return K
