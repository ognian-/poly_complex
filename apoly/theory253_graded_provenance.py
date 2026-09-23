"""Finite-grade recursive route compiler with ordered provenance sidecars.

The commutative support polynomial is a *visibility summary*, not a quotient
of proof histories.  Zero-grade cycles are explicitly unresolved.
"""
from __future__ import annotations

from collections import Counter, defaultdict, deque
from dataclasses import dataclass
import heapq
from typing import Iterable


@dataclass(frozen=True)
class RouteEdge:
    source: str
    target: str
    tag: str
    gain: int
    address: str | None = None

    def occurrence_address(self) -> str:
        return self.address or f"{self.source}->{self.target}:{self.tag}"


def _reachable_below_target(start: str, edges: list[RouteEdge], target_grade: int) -> set[str]:
    adjacency = defaultdict(list)
    for edge in edges:
        adjacency[edge.source].append(edge)
    best, todo = {start: 0}, [(0, start)]
    while todo:
        grade, node = heapq.heappop(todo)
        if grade != best[node] or grade >= target_grade:
            continue
        for edge in adjacency[node]:
            next_grade = grade + edge.gain
            if next_grade < target_grade and next_grade < best.get(edge.target, target_grade):
                best[edge.target] = next_grade
                heapq.heappush(todo, (next_grade, edge.target))
    return set(best)


def _zero_cycle(start: str, edges: list[RouteEdge], target_grade: int) -> list[str]:
    reachable = _reachable_below_target(start, edges, target_grade)
    adjacency = defaultdict(list)
    for edge in edges:
        if edge.gain == 0 and edge.source in reachable:
            adjacency[edge.source].append(edge.target)
    active, done = set(), set()

    def dfs(node: str, path: tuple[str, ...]) -> list[str]:
        active.add(node)
        for target in sorted(adjacency[node]):
            if target in active:
                return list(path[path.index(target):] + (target,))
            if target not in done:
                result = dfs(target, path + (target,))
                if result:
                    return result
        active.remove(node)
        done.add(node)
        return []

    for node in sorted(reachable):
        if node not in done:
            result = dfs(node, (node,))
            if result:
                return result
    return []


def compile_routes(start: str, edges: Iterable[RouteEdge], *, target_grade: int,
                   route_cap: int = 10000,
                   higher_cells: Iterable[dict] = ()) -> dict:
    """Enumerate addressed routes to terminal vertices below finite grade.

    All edges with positive gain can be cut at `target_grade` without a
    manually chosen depth.  With a reachable zero-grade cycle, the output is
    explicitly partial; no-path/completeness is withheld even if the bounded
    queue happens to empty after truncation.
    """
    edges = list(edges)
    if target_grade < 1 or route_cap < 1 or any(e.gain < 0 for e in edges):
        raise ValueError("positive target/cap and nonnegative gains required")
    if len({edge.occurrence_address() for edge in edges}) != len(edges):
        raise ValueError("edge occurrence addresses must be distinct")
    adjacency = defaultdict(list)
    for edge in edges:
        if not edge.source or not edge.target or not edge.tag:
            raise ValueError("addressed edge requires source, target and tag")
        adjacency[edge.source].append(edge)
    for row in adjacency.values():
        row.sort(key=lambda e: (e.tag, e.target, e.gain))
    cycle = _zero_cycle(start, edges, target_grade)
    todo = deque([(start, 0, (), ())])
    terminal, truncated = [], []
    expanded = 0
    while todo and expanded < route_cap:
        node, grade, path, addresses = todo.popleft()
        expanded += 1
        if grade >= target_grade:
            truncated.append({"node": node, "grade": grade,
                              "ordered_tags": list(path),
                              "ordered_addresses": list(addresses)})
            continue
        if not adjacency[node]:
            terminal.append({"node": node, "grade": grade,
                             "ordered_tags": list(path),
                             "ordered_addresses": list(addresses)})
            continue
        for edge in adjacency[node]:
            todo.append((edge.target, grade + edge.gain, path + (edge.tag,),
                         addresses + (edge.occurrence_address(),)))
    # The support polynomial deliberately commutes tags, but its coefficient
    # counts routes.  The ordered sidecar above is never discarded.
    monomials = Counter(tuple(sorted(row["ordered_tags"])) for row in terminal)
    higher_cells = list(higher_cells)
    if len({row.get("id") for row in higher_cells}) != len(higher_cells):
        raise ValueError("higher cells need distinct addresses")
    complete_paths = {tuple(row["ordered_addresses"]) for row in terminal}
    for cell in higher_cells:
        if not cell.get("id") or not cell.get("boundary_address_routes") or any(
            tuple(route) not in complete_paths for route in cell["boundary_address_routes"]
        ):
            raise ValueError("higher-cell boundary is not an addressed completed route")
    positive = all(edge.gain > 0 for edge in edges)
    maximum_depth = target_grade - 1 if positive else None
    return {
        "start": start, "target_grade": target_grade,
        "terminal_ordered_routes": terminal,
        "higher_cells": higher_cells,
        "commutative_support": [
            {"monomial": list(monomial), "coefficient": count}
            for monomial, count in sorted(monomials.items())],
        "truncated_at_grade": truncated,
        "reachable_zero_grade_cycle": cycle,
        "queue_unexpanded": len(todo),
        "expanded": expanded,
        "complete_below_target": not cycle and not todo,
        "positive_gain_depth_bound": maximum_depth,
        "authority": "finite addressed search routes; no proof-history equivalence inferred",
        "automatic_promotions": 0,
    }
