"""Configuration constructors for nested grove substitution."""
from __future__ import annotations

from collections import Counter, defaultdict
from itertools import combinations, product

from grove_graph_common import components, grove_ensemble


def add_incidence(*vectors):
    if not vectors:
        return ()
    return tuple(sum(values) for values in zip(*vectors))


def selected_edges(vector):
    return tuple(index for index, value in enumerate(vector) if value)


def outer_rooted_forests(boundary, roots):
    outer_edges = tuple((left, right, 1) for left, right in combinations(boundary, 2))
    rows = grove_ensemble(tuple(boundary), outer_edges, tuple(roots))
    return outer_edges, tuple(tuple(outer_edges[index][:2] for index in selected_edges(bits)) for bits, _ in rows)


def left_configurations(vertices, edges, retained, intermediate):
    rank = len(intermediate) - len(retained)
    if rank < 1:
        raise ValueError("proper retained subset required")
    coarse = grove_ensemble(vertices, edges, retained)
    rooted = grove_ensemble(vertices, edges, intermediate)
    configurations = []
    for first in coarse:
        for remaining in product(rooted, repeat=rank - 1):
            layers = (first[0],) + tuple(row[0] for row in remaining)
            configurations.append({
                "side": "direct-times-rooted",
                "layers": layers,
                "monomial": add_incidence(*layers),
                "outer_forest": (),
                "factor_types": ("retained-rooted",) + ("intermediate-rooted",) * (rank - 1),
            })
    return tuple(configurations)


def right_configurations(vertices, edges, retained, intermediate):
    _, outer_forests = outer_rooted_forests(intermediate, retained)
    configurations = []
    for outer in outer_forests:
        ensembles = tuple(grove_ensemble(vertices, edges, intermediate, pair) for pair in outer)
        for choices in product(*ensembles):
            layers = tuple(row[0] for row in choices)
            configurations.append({
                "side": "outer-forest-of-marked-groves",
                "layers": layers,
                "monomial": add_incidence(*layers),
                "outer_forest": outer,
                "factor_types": tuple(f"marked-{left}-{right}" for left, right in outer),
            })
    return tuple(configurations)


def polynomial(configurations):
    return Counter(tuple(row["monomial"]) for row in configurations)


def fibres(configurations):
    answer = defaultdict(list)
    for row in configurations:
        answer[tuple(row["monomial"])].append(row)
    return {key: tuple(sorted(values, key=configuration_key)) for key, values in answer.items()}


def configuration_key(row):
    return (tuple(row["layers"]), tuple(row["outer_forest"]), tuple(row["factor_types"]))


def union_shape(vertices, edges, monomial):
    repeated = any(value > 1 for value in monomial)
    chosen = tuple(index for index, value in enumerate(monomial) if value)
    acyclic, blocks = components(vertices, edges, chosen)
    return {"repeated_occurrence": repeated, "support_acyclic": acyclic,
            "support_components": len(blocks),
            "simple_forest": not repeated and acyclic}


def fixture_rows():
    return (
        {
            "name": "diamond",
            "vertices": (0, 1, 2, 3),
            "edges": ((0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 0, 1), (0, 2, 1)),
            "retained": (0,), "intermediate": (0, 1, 2),
        },
        {
            "name": "complete-four",
            "vertices": (0, 1, 2, 3),
            "edges": tuple((left, right, 1) for left, right in combinations(range(4), 2)),
            "retained": (0,), "intermediate": (0, 1, 2),
        },
        {
            "name": "parallel-hub",
            "vertices": (0, 1, 2, 3),
            "edges": ((0, 3, 1), (0, 3, 1), (1, 3, 1), (2, 3, 1), (0, 1, 1), (1, 2, 1)),
            "retained": (0,), "intermediate": (0, 1, 2),
        },
        {
            "name": "four-port-wheel",
            "vertices": (0, 1, 2, 3, 4),
            "edges": ((0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 0, 1),
                      (0, 4, 1), (1, 4, 1), (2, 4, 1), (3, 4, 1)),
            "retained": (0,), "intermediate": (0, 1, 2),
        },
    )
