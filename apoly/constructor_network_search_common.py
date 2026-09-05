"""Constructor-only network corpus for generative nested-grove reflection."""
from __future__ import annotations

from fractions import Fraction as Q
from itertools import combinations

from boundary_partition_common import block_profile, partition_key, partition_vector, set_partitions
from grove_response_common import response


def recipe_rows():
    rows = []
    boundary = (0, 1, 2, 3)
    for missing in boundary:
        neighbours = tuple(value for value in boundary if value != missing)
        rows.append({
            "id": f"train-y-{missing}", "split": "train", "boundary_size": 4,
            "neighbours": neighbours, "spoke_weights": (2, 3, 5),
            "base_edges": ((missing, (missing + 1) % 4, 7),), "structural_degree": 3,
        })
    bases = (
        (), ((0, 1, 11), (1, 2, 13), (2, 3, 17)),
        ((0, 1, 2), (1, 2, 3), (2, 3, 5), (3, 0, 7)),
        ((0, 2, 17), (1, 3, 19)),
    )
    weights = ((2, 3, 5, 7), (3, 5, 7, 2), (5, 7, 2, 3), (7, 2, 3, 5))
    for index, (base, weight) in enumerate(zip(bases, weights)):
        rows.append({
            "id": f"train-x-{index}", "split": "train", "boundary_size": 4,
            "neighbours": boundary, "spoke_weights": weight,
            "base_edges": base, "structural_degree": 4,
        })
    boundary = (0, 1, 2, 3, 4)
    for start in boundary:
        neighbours = tuple((start + offset) % 5 for offset in range(3))
        remainder = tuple(value for value in boundary if value not in neighbours)
        rows.append({
            "id": f"holdout-y-{start}", "split": "holdout", "boundary_size": 5,
            "neighbours": neighbours, "spoke_weights": (3, 5, 11),
            "base_edges": ((remainder[0], neighbours[0], 7), (remainder[1], remainder[0], 13)),
            "structural_degree": 3,
        })
    raw_weights = (2, 5, 7, 11)
    for missing in boundary:
        neighbours = tuple(value for value in boundary if value != missing)
        rotation = missing % 4
        spoke_weights = raw_weights[rotation:] + raw_weights[:rotation]
        base = ((missing, (missing + 1) % 5, 13),)
        if missing % 2:
            base += ((missing, (missing + 2) % 5, 17),)
        rows.append({
            "id": f"holdout-x-{missing}", "split": "holdout", "boundary_size": 5,
            "neighbours": neighbours, "spoke_weights": spoke_weights,
            "base_edges": base, "structural_degree": 4,
        })
    return tuple(rows)


def build_pair(recipe):
    boundary = tuple(range(recipe["boundary_size"])); hub = recipe["boundary_size"]
    neighbours = tuple(recipe["neighbours"]); weights = tuple(map(Q, recipe["spoke_weights"]))
    pivot = sum(weights, Q(0)); base = tuple((left, right, Q(weight)) for left, right, weight in recipe["base_edges"])
    spokes = tuple((vertex, hub, weight) for vertex, weight in zip(neighbours, weights))
    fill = tuple(
        (left, right, weights[neighbours.index(left)] * weights[neighbours.index(right)] / pivot)
        for left, right in combinations(neighbours, 2)
    )
    original = (boundary + (hub,), base + spokes)
    reduced = (boundary + (hub,), base + fill + ((0, hub, pivot),))
    return boundary, original, reduced


def observer_order(boundary):
    visible_profiles = {(1,) * len(boundary), (2,) + (1,) * (len(boundary) - 2), (len(boundary),)}
    return tuple(sorted(set_partitions(boundary), key=lambda partition: (
        block_profile(partition) not in visible_profiles,
        len(boundary) - len(partition), block_profile(partition), partition_key(partition),
    )))


def evaluate_recipe(recipe):
    boundary, original, reduced = build_pair(recipe)
    original_vector = dict(partition_vector(*original, boundary))
    reduced_vector = dict(partition_vector(*reduced, boundary))
    ordered = observer_order(boundary)
    differences = tuple(partition_key(partition) for partition in ordered
                        if original_vector[partition_key(partition)] != reduced_vector[partition_key(partition)])
    selected = differences[0] if differences else None
    return {
        **recipe,
        "response_equal": response(*original, boundary) == response(*reduced, boundary),
        "partition_coordinates": len(ordered),
        "different_coordinates": len(differences),
        "selected_observer": selected,
        "selected_profile": block_profile(next(partition for partition in ordered if partition_key(partition) == selected)) if selected else None,
        "selected_values": (original_vector[selected], reduced_vector[selected]) if selected else None,
        "all_differences": differences,
        "search_candidate": bool(differences),
    }
