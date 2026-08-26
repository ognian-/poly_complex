"""Finite path scopes and conditional self-witnessing certificates.

This module isolates the small combinatorial theorem used in Work 137.  A
``PathScope`` has a finite directed class graph, a multiset of normalized
source intervals, and the exhaustively enumerated nonempty directed paths of
the graph.  When the graph is a DAG and the two *supports* agree, source
co-occurrence is exactly directed comparability in the final graph.

The theorem is intentionally path-specific.  A tree patch may jointly display
siblings, and equality of pair supports need not recover a path language.
Neither phenomenon is silently coerced into this API.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from itertools import combinations
from typing import Callable, Iterable

from . import operation_fold as of


__all__ = [
    "PairWitnessRow", "PathScope", "SelfWitnessingCertificate",
    "normalize_path", "path_intervals", "enumerate_directed_paths",
    "make_path_scope",
    "path_scope_valid", "derive_self_witnessing",
    "self_witnessing_certificate_valid",
]


PATH_SCOPE_KIND = "finite-DAG-directed-path-language"
SELF_WITNESSING_THEOREM = (
    "source-before iff final strict reachability; symmetrically, source "
    "co-display iff final comparability"
)
SELF_WITNESSING_ASSUMPTIONS = (
    "finite simple directed class graph",
    "acyclic and every class has its singleton path represented",
    "exhaustive enumeration of all nonempty directed quotient paths",
    "every normalized source path maps to a directed class path",
    "normalized source-interval and terminal-path supports are equal as sets",
    "pair endpoints are distinct",
)
SELF_WITNESSING_RECOVERED = (
    "ordered pair support", "unordered pair support",
)
SELF_WITNESSING_NONCLAIMS = (
    "path multiplicities and witness counts are not recovered",
    "joint display above arity two is not recovered from pair support",
    "tree or circuit sibling co-membership is outside the path theorem",
    "common descendant is not a substitute for comparability",
    "semantic equality and native higher-cell identity are not inferred",
)


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
    ):
        return False


def _nonempty(value: object) -> bool:
    return type(value) is str and bool(value)


@dataclass(frozen=True, slots=True)
class PairWitnessRow:
    left: str
    right: str
    source_witness_count: int
    terminal_path_count: int
    source_realized: bool
    terminal_codisplayed: bool
    terminal_comparable: bool
    common_descendant: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PathScope:
    identifier: str
    scope_kind: str
    vertices: tuple[str, ...]
    edges: tuple[tuple[str, str], ...]
    source_paths: tuple[tuple[str, ...], ...]
    terminal_paths: tuple[tuple[str, ...], ...]
    source_support: tuple[tuple[str, ...], ...]
    terminal_support: tuple[tuple[str, ...], ...]
    direct_ordered_pairs: tuple[tuple[str, str], ...]
    reachable_ordered_pairs: tuple[tuple[str, str], ...]
    source_before_pairs: tuple[tuple[str, str], ...]
    source_codisplay_pairs: tuple[tuple[str, str], ...]
    terminal_codisplay_pairs: tuple[tuple[str, str], ...]
    terminal_comparability_pairs: tuple[tuple[str, str], ...]
    common_descendant_pairs: tuple[tuple[str, str], ...]
    pair_rows: tuple[PairWitnessRow, ...]
    acyclic: bool
    trimmed: bool
    source_image_valid: bool
    terminal_enumerator_complete: bool
    path_set_exact: bool
    path_multiset_exact: bool
    ordered_self_witnessing: bool
    unordered_self_witnessing: bool
    digest: str


@dataclass(frozen=True, slots=True)
class SelfWitnessingCertificate:
    identifier: str
    scope_digest: str
    theorem: str
    assumptions: tuple[str, ...]
    ordered_relation_equal: bool
    unordered_relation_equal: bool
    path_multiset_required: bool
    recovered_information: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def normalize_path(path: Iterable[str]) -> tuple[str, ...]:
    """Collapse only consecutive repetitions in a class-valued path."""

    result: list[str] = []
    for vertex in path:
        if not _nonempty(vertex):
            raise ValueError("path vertices must be nonempty strings")
        if not result or result[-1] != vertex:
            result.append(vertex)
    if not result:
        raise ValueError("a path must be nonempty")
    return tuple(result)


def _acyclic(vertices: tuple[str, ...], edges: tuple[tuple[str, str], ...]) -> bool:
    indegree = {vertex: 0 for vertex in vertices}
    outgoing = {vertex: [] for vertex in vertices}
    for source, target in edges:
        outgoing[source].append(target)
        indegree[target] += 1
    queue = [vertex for vertex in vertices if indegree[vertex] == 0]
    visited = 0
    while queue:
        source = queue.pop()
        visited += 1
        for target in outgoing[source]:
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)
    return visited == len(vertices)


def path_intervals(path: Iterable[str]) -> tuple[tuple[str, ...], ...]:
    """Return the nonempty contiguous intervals of one normalized path."""

    normalized = normalize_path(path)
    return tuple(
        normalized[start:stop]
        for start in range(len(normalized))
        for stop in range(start + 1, len(normalized) + 1)
    )


def enumerate_directed_paths(
    vertices: Iterable[str], edges: Iterable[tuple[str, str]],
) -> tuple[tuple[str, ...], ...]:
    """Exhaustively enumerate all nonempty directed paths of a finite DAG."""

    verts = tuple(vertices)
    arcs = tuple(edges)
    if (
        not verts or len(set(verts)) != len(verts)
        or any(not _nonempty(vertex) for vertex in verts)
        or len(set(arcs)) != len(arcs)
        or any(type(edge) is not tuple or len(edge) != 2
               or edge[0] not in verts or edge[1] not in verts
               or edge[0] == edge[1] for edge in arcs)
        or not _acyclic(verts, arcs)
    ):
        raise ValueError("directed-path enumeration requires a finite simple DAG")
    outgoing = {vertex: [] for vertex in verts}
    for source, target in arcs:
        outgoing[source].append(target)
    for source in outgoing:
        outgoing[source].sort(key=verts.index)
    result: list[tuple[str, ...]] = []

    def visit(path: tuple[str, ...]) -> None:
        result.append(path)
        for target in outgoing[path[-1]]:
            visit(path + (target,))

    for vertex in verts:
        visit((vertex,))
    return tuple(sorted(result, key=lambda path: tuple(verts.index(v) for v in path)))


def _ordered_before(paths: Iterable[tuple[str, ...]]) -> set[tuple[str, str]]:
    return {
        (path[left], path[right])
        for path in paths
        for left in range(len(path))
        for right in range(left + 1, len(path))
        if path[left] != path[right]
    }


def _unordered_pairs(
    paths: Iterable[tuple[str, ...]], order: dict[str, int],
) -> set[tuple[str, str]]:
    return {
        tuple(sorted((left, right), key=order.__getitem__))
        for path in paths for left, right in combinations(path, 2)
        if left != right
    }


def _reachability(
    vertices: tuple[str, ...], edges: tuple[tuple[str, str], ...],
) -> set[tuple[str, str]]:
    outgoing = {vertex: [] for vertex in vertices}
    for source, target in edges:
        outgoing[source].append(target)
    result: set[tuple[str, str]] = set()
    for source in vertices:
        stack = list(outgoing[source])
        seen: set[str] = set()
        while stack:
            target = stack.pop()
            if target in seen:
                continue
            seen.add(target)
            result.add((source, target))
            stack.extend(outgoing[target])
    return result


def _path_valid(path: tuple[str, ...], vertices: set[str], edges: set[tuple[str, str]]) -> bool:
    return bool(path) and set(path).issubset(vertices) and all(
        (path[index], path[index + 1]) in edges
        for index in range(len(path) - 1)
    )


def _materialized_pair_keys(
    vertices: tuple[str, ...],
    source_pairs: set[tuple[str, str]],
    terminal_pairs: set[tuple[str, str]],
    comparable: set[tuple[str, str]],
    common_descendant: set[tuple[str, str]],
) -> tuple[tuple[str, str], ...]:
    """Keep tiny tables complete and large tables relation-sparse.

    The relation tuples on ``PathScope`` remain exhaustive.  Materializing all
    quadratic false rows is useful for the four-class theorem fixture but adds
    no evidence to the 111-class Work-44 control.
    """

    if len(vertices) <= 16:
        return tuple(combinations(vertices, 2))
    order = {vertex: index for index, vertex in enumerate(vertices)}
    return tuple(sorted(
        source_pairs | terminal_pairs | comparable | common_descendant,
        key=lambda pair: tuple(order[item] for item in pair),
    ))


def make_path_scope(
    identifier: str,
    scope_kind: str,
    vertices: Iterable[str],
    edges: Iterable[tuple[str, str]],
    source_paths: Iterable[Iterable[str]],
) -> PathScope:
    """Construct all path and pair evidence from literal finite data."""

    verts = tuple(vertices)
    arcs = tuple(edges)
    if not _nonempty(identifier) or scope_kind != PATH_SCOPE_KIND:
        raise ValueError("scope identifiers must be nonempty")
    if (
        not verts or len(set(verts)) != len(verts)
        or any(not _nonempty(vertex) for vertex in verts)
        or any(type(edge) is not tuple or len(edge) != 2 for edge in arcs)
        or len(set(arcs)) != len(arcs)
        or any(source not in verts or target not in verts or source == target
               for source, target in arcs)
    ):
        raise ValueError("invalid finite directed class graph")
    normalized = tuple(normalize_path(path) for path in source_paths)
    if not normalized:
        raise ValueError("source path multiset must be nonempty")
    is_acyclic = _acyclic(verts, arcs)
    terminal = enumerate_directed_paths(verts, arcs) if is_acyclic else ()
    source_support = tuple(sorted(set(normalized)))
    terminal_support = tuple(sorted(set(terminal)))
    order = {vertex: index for index, vertex in enumerate(verts)}
    reach = _reachability(verts, arcs)
    direct = set(arcs)
    source_before = _ordered_before(source_support)
    source_pairs = _unordered_pairs(source_support, order)
    terminal_pairs = _unordered_pairs(terminal_support, order)
    comparable = {
        tuple(sorted((left, right), key=order.__getitem__))
        for left, right in reach
    }
    reflexive_reach = {(vertex, vertex) for vertex in verts} | reach
    common_descendant = {
        tuple(sorted((left, right), key=order.__getitem__))
        for left, right in combinations(verts, 2)
        if any((left, sink) in reflexive_reach and (right, sink) in reflexive_reach
               for sink in verts)
    }
    pair_keys = _materialized_pair_keys(
        verts, source_pairs, terminal_pairs, comparable, common_descendant,
    )
    pair_rows = tuple(of._seal(PairWitnessRow(
        left, right,
        sum(left in path and right in path for path in normalized),
        sum(left in path and right in path for path in terminal),
        (left, right) in source_pairs,
        (left, right) in terminal_pairs,
        (left, right) in comparable,
        (left, right) in common_descendant,
        "",
    )) for left, right in pair_keys)
    vertex_set, edge_set = set(verts), set(arcs)
    source_image_valid = all(
        _path_valid(path, vertex_set, edge_set) for path in normalized
    )
    trimmed = bool(terminal) and set().union(*map(set, terminal)) == vertex_set
    set_exact = set(source_support) == set(terminal_support)
    multiset_exact = Counter(normalized) == Counter(terminal)
    result = of._seal(PathScope(
        identifier, scope_kind, verts, arcs, normalized, terminal,
        source_support, terminal_support,
        tuple(sorted(direct)), tuple(sorted(reach)),
        tuple(sorted(source_before)), tuple(sorted(source_pairs)),
        tuple(sorted(terminal_pairs)), tuple(sorted(comparable)),
        tuple(sorted(common_descendant)), pair_rows,
        is_acyclic, trimmed, source_image_valid, is_acyclic,
        set_exact, multiset_exact,
        source_before == reach, source_pairs == comparable, "",
    ))
    if not path_scope_valid(result):
        raise AssertionError("constructed path scope failed validation")
    return result


def path_scope_valid(scope: object) -> bool:
    def check() -> bool:
        if not (
            of._seal_valid(scope, PathScope)
            and _nonempty(scope.identifier) and scope.scope_kind == PATH_SCOPE_KIND
            and type(scope.vertices) is tuple and bool(scope.vertices)
            and len(set(scope.vertices)) == len(scope.vertices)
            and all(_nonempty(vertex) for vertex in scope.vertices)
            and type(scope.edges) is tuple and len(set(scope.edges)) == len(scope.edges)
            and all(type(edge) is tuple and len(edge) == 2
                    and edge[0] in scope.vertices and edge[1] in scope.vertices
                    and edge[0] != edge[1] for edge in scope.edges)
            and type(scope.source_paths) is tuple
            and all(type(path) is tuple and bool(path) for path in scope.source_paths)
            and all(normalize_path(path) == path for path in scope.source_paths)
            and all(of._seal_valid(row, PairWitnessRow) for row in scope.pair_rows)
            and all(type(flag) is bool for flag in (
                scope.acyclic, scope.trimmed, scope.source_image_valid,
                scope.terminal_enumerator_complete, scope.path_set_exact,
                scope.path_multiset_exact, scope.ordered_self_witnessing,
                scope.unordered_self_witnessing,
            ))
        ):
            return False
        # ``make_path_scope`` validates by calling this function, so compare
        # every derived field directly instead of recursively rebuilding.
        terminal = enumerate_directed_paths(scope.vertices, scope.edges)
        order = {vertex: index for index, vertex in enumerate(scope.vertices)}
        reach = _reachability(scope.vertices, scope.edges)
        source_pairs = _unordered_pairs(scope.source_support, order)
        terminal_pairs = _unordered_pairs(scope.terminal_support, order)
        comparable = {
            tuple(sorted(pair, key=order.__getitem__)) for pair in reach
        }
        reflexive_reach = {(vertex, vertex) for vertex in scope.vertices} | reach
        common_descendant = {
            tuple(sorted((left, right), key=order.__getitem__))
            for left, right in combinations(scope.vertices, 2)
            if any((left, sink) in reflexive_reach
                   and (right, sink) in reflexive_reach
                   for sink in scope.vertices)
        }
        pair_keys = _materialized_pair_keys(
            scope.vertices, source_pairs, terminal_pairs, comparable,
            common_descendant,
        )
        expected_rows = tuple(of._seal(PairWitnessRow(
            left, right,
            sum(left in path and right in path for path in scope.source_paths),
            sum(left in path and right in path for path in terminal),
            (left, right) in source_pairs, (left, right) in terminal_pairs,
            (left, right) in comparable, (left, right) in common_descendant, "",
        )) for left, right in pair_keys)
        return (
            scope.terminal_paths == terminal
            and scope.terminal_enumerator_complete
            and scope.acyclic
            and scope.trimmed
                == (bool(terminal)
                    and set().union(*map(set, terminal)) == set(scope.vertices))
            and scope.source_image_valid == all(
                _path_valid(path, set(scope.vertices), set(scope.edges))
                for path in scope.source_paths)
            and scope.source_support == tuple(sorted(set(scope.source_paths)))
            and scope.terminal_support == tuple(sorted(set(terminal)))
            and scope.direct_ordered_pairs == tuple(sorted(set(scope.edges)))
            and scope.reachable_ordered_pairs == tuple(sorted(reach))
            and scope.source_before_pairs
                == tuple(sorted(_ordered_before(scope.source_support)))
            and scope.source_codisplay_pairs
                == tuple(sorted(source_pairs))
            and scope.terminal_codisplay_pairs
                == tuple(sorted(terminal_pairs))
            and scope.terminal_comparability_pairs == tuple(sorted(comparable))
            and scope.common_descendant_pairs == tuple(sorted(common_descendant))
            and scope.pair_rows == expected_rows
            and scope.path_set_exact
                == (set(scope.source_support) == set(scope.terminal_support))
            and scope.path_multiset_exact
                == (Counter(scope.source_paths) == Counter(terminal))
            and scope.ordered_self_witnessing
                == (set(scope.source_before_pairs) == reach)
            and scope.unordered_self_witnessing
                == (source_pairs == comparable)
        )
    return _fails_closed(check)


def derive_self_witnessing(
    identifier: str, scope: PathScope,
) -> SelfWitnessingCertificate:
    """Issue the conditional theorem only when its literal hypotheses hold."""

    if not path_scope_valid(scope):
        raise ValueError("invalid path scope")
    assumptions = SELF_WITNESSING_ASSUMPTIONS
    if not (
        scope.acyclic and scope.trimmed and scope.terminal_enumerator_complete
        and scope.source_image_valid and scope.path_set_exact
        and scope.ordered_self_witnessing and scope.unordered_self_witnessing
    ):
        raise ValueError("conditional self-witnessing hypotheses do not hold")
    result = of._seal(SelfWitnessingCertificate(
        identifier, scope.digest,
        SELF_WITNESSING_THEOREM,
        assumptions, True, True, False,
        SELF_WITNESSING_RECOVERED, SELF_WITNESSING_NONCLAIMS, "",
    ))
    if not self_witnessing_certificate_valid(result, scope):
        raise AssertionError("constructed self-witnessing certificate is invalid")
    return result


def self_witnessing_certificate_valid(
    certificate: object, scope: PathScope,
) -> bool:
    def check() -> bool:
        return (
            of._seal_valid(certificate, SelfWitnessingCertificate)
            and path_scope_valid(scope)
            and _nonempty(certificate.identifier)
            and certificate.scope_digest == scope.digest
            and certificate.theorem == SELF_WITNESSING_THEOREM
            and certificate.assumptions == SELF_WITNESSING_ASSUMPTIONS
            and type(certificate.ordered_relation_equal) is bool
            and type(certificate.unordered_relation_equal) is bool
            and type(certificate.path_multiset_required) is bool
            and certificate.ordered_relation_equal
            and certificate.unordered_relation_equal
            and not certificate.path_multiset_required
            and certificate.recovered_information == SELF_WITNESSING_RECOVERED
            and certificate.retained_nonclaims == SELF_WITNESSING_NONCLAIMS
            and scope.acyclic and scope.trimmed
            and scope.terminal_enumerator_complete and scope.source_image_valid
            and scope.path_set_exact and scope.ordered_self_witnessing
            and scope.unordered_self_witnessing
        )
    return _fails_closed(check)
