"""Convention helpers for tetrahedral ``6j`` edge symmetries.

The project uses edge tuples

``(g01, g02, g03, g12, g13, g23)``

and raw associator arguments

``(a,b,c,d,e,f) = (g01,g12,g23,g03,g02,g13)``.

For the compatible display ``{a b e; c d f}``, the opposite-edge columns in
argument positions are ``(a,c)``, ``(b,d)``, and ``(e,f)``.  Column
permutations together with top/bottom interchange in any two columns generate
the order-24 tetrahedral group, and its induced edge action is exactly the
geometric vertex-permutation action on a tetrahedron.
"""

from __future__ import annotations

import itertools

__all__ = [
    "TETRAHEDRON_EDGES",
    "SIXJ_ARGUMENT_TO_EDGE",
    "geometric_tetrahedral_edge_group",
    "sixj_tetrahedral_argument_group",
    "sixj_tetrahedral_edge_group",
]


TETRAHEDRON_EDGES = (
    (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)
)
SIXJ_ARGUMENT_TO_EDGE = (0, 3, 5, 2, 1, 4)
_SIXJ_COLUMNS = ((0, 2), (1, 3), (4, 5))


def _close(generators):
    group = {tuple(range(6))}
    frontier = list(group)
    while frontier:
        g = frontier.pop()
        for h in generators:
            gh = tuple(g[i] for i in h)
            if gh not in group:
                group.add(gh)
                frontier.append(gh)
    return frozenset(group)


def geometric_tetrahedral_edge_group() -> frozenset[tuple[int, ...]]:
    """The order-24 edge action induced by vertex permutations of ``K4``."""

    edge_index = {edge: i for i, edge in enumerate(TETRAHEDRON_EDGES)}
    out = set()
    for vertex_perm in itertools.permutations(range(4)):
        p = [0] * 6
        for old_i, (a, b) in enumerate(TETRAHEDRON_EDGES):
            image = tuple(sorted((vertex_perm[a], vertex_perm[b])))
            p[edge_index[image]] = old_i
        out.add(tuple(p))
    return frozenset(out)


def sixj_tetrahedral_argument_group() -> frozenset[tuple[int, ...]]:
    """The standard order-24 action on arguments ``(a,b,c,d,e,f)``."""

    def permute_columns(order):
        p = list(range(6))
        for target, source in enumerate(order):
            for row in range(2):
                p[_SIXJ_COLUMNS[target][row]] = _SIXJ_COLUMNS[source][row]
        return tuple(p)

    def swap_two_columns(i, j):
        p = list(range(6))
        for column in (i, j):
            top, bottom = _SIXJ_COLUMNS[column]
            p[top], p[bottom] = p[bottom], p[top]
        return tuple(p)

    return _close((
        permute_columns((1, 0, 2)),
        permute_columns((0, 2, 1)),
        swap_two_columns(0, 1),
    ))


def sixj_tetrahedral_edge_group() -> frozenset[tuple[int, ...]]:
    """The standard ``6j`` tetrahedral group in project edge coordinates."""

    out = set()
    for argument_perm in sixj_tetrahedral_argument_group():
        edge_perm = [0] * 6
        for i in range(6):
            edge_perm[SIXJ_ARGUMENT_TO_EDGE[i]] = (
                SIXJ_ARGUMENT_TO_EDGE[argument_perm[i]]
            )
        out.add(tuple(edge_perm))
    return frozenset(out)
