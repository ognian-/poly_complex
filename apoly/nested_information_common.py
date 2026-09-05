"""Exact sample-space utilities for nested coefficient-fibre information."""
from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as Q

from grove_information_common import inertia, rank
from nested_grove_substitution_common import (
    fibres, fixture_rows, left_configurations, right_configurations,
)


EDGE_BASE = (2, 3, 5, 7, 11, 13, 17, 19)


def product(values):
    answer = Q(1)
    for value in values:
        answer *= Q(value)
    return answer


def wheel_joint_states():
    fixture = next(row for row in fixture_rows() if row["name"] == "four-port-wheel")
    left = fibres(left_configurations(
        fixture["vertices"], fixture["edges"], fixture["retained"], fixture["intermediate"]
    ))
    right = fibres(right_configurations(
        fixture["vertices"], fixture["edges"], fixture["retained"], fixture["intermediate"]
    ))
    states = []
    for monomial in sorted(left):
        count = len(left[monomial])
        base_weight = product(Q(value) ** exponent for value, exponent in zip(EDGE_BASE, monomial)) / count
        for left_index, left_row in enumerate(left[monomial]):
            for right_index, right_row in enumerate(right[monomial]):
                history = tuple(left_row["layers"][0])
                states.append({
                    "monomial": tuple(monomial),
                    "left_history": history,
                    "edge_feature": tuple(monomial),
                    "augmented_feature": tuple(monomial) + history,
                    "left": (tuple(monomial), left_index),
                    "right": (tuple(monomial), right_index),
                    "terminal": tuple(monomial),
                    "weight": base_weight,
                })
    return tuple(states)


def zero_matrix(dimension):
    return tuple(tuple(Q(0) for _ in range(dimension)) for _ in range(dimension))


def subtract(left, right):
    return tuple(tuple(left[i][j] - right[i][j] for j in range(len(left))) for i in range(len(left)))


def add(left, right):
    return tuple(tuple(left[i][j] + right[i][j] for j in range(len(left))) for i in range(len(left)))


def covariance(rows, weights):
    dimension = len(rows[0]); total = sum(weights, Q(0))
    mean = tuple(sum((weight * row[index] for row, weight in zip(rows, weights)), Q(0)) / total
                 for index in range(dimension))
    matrix = tuple(tuple(
        sum((weight * (row[i] - mean[i]) * (row[j] - mean[j])
             for row, weight in zip(rows, weights)), Q(0)) / total
        for j in range(dimension)) for i in range(dimension))
    return mean, matrix


def conditional_information(states, feature, observation):
    weights = tuple(Q(row["weight"]) for row in states)
    features = tuple(tuple(map(Q, row[feature])) for row in states)
    total = sum(weights, Q(0)); mean, fine = covariance(features, weights)
    groups = defaultdict(list)
    for index, row in enumerate(states):
        groups[row[observation]].append(index)
    conditional = {}
    coarse = [[Q(0) for _ in mean] for _ in mean]
    within = [[Q(0) for _ in mean] for _ in mean]
    for image, indices in groups.items():
        mass = sum((weights[index] for index in indices), Q(0))
        local_rows = tuple(features[index] for index in indices)
        local_weights = tuple(weights[index] for index in indices)
        local_mean, local_covariance = covariance(local_rows, local_weights)
        conditional[image] = local_mean
        probability = mass / total
        for i in range(len(mean)):
            for j in range(len(mean)):
                coarse[i][j] += probability * (local_mean[i] - mean[i]) * (local_mean[j] - mean[j])
                within[i][j] += probability * local_covariance[i][j]
    coarse = tuple(map(tuple, coarse)); within = tuple(map(tuple, within))
    residual = subtract(fine, coarse)
    return {
        "states": len(states),
        "observations": len(groups),
        "dimension": len(mean),
        "mean": mean,
        "fine": fine,
        "coarse": coarse,
        "within": within,
        "residual": residual,
        "residual_exact": residual == within,
        "information_preserved": fine == coarse,
        "fine_rank": rank(fine),
        "coarse_rank": rank(coarse),
        "residual_rank": rank(residual),
        "residual_inertia": inertia(residual),
        "conditional_means": conditional,
    }
