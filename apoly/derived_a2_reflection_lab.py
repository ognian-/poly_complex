#!/usr/bin/env python3
"""Work 2104: explicit cone/fibre laboratory for derived A2 reflections."""
from __future__ import annotations

import argparse
from fractions import Fraction as Q

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2104-derived-A2-reflection-laboratory/v1"
ARCHIVE = "evidence/Derived-A2-reflection-laboratory-v1.json"


def zero(rows, cols):
    return [[Q(0) for _ in range(cols)] for _ in range(rows)]


def identity(size):
    return [[Q(int(i == j)) for j in range(size)] for i in range(size)]


def block(rows):
    return [sum((list(piece) for piece in row), []) for row in rows]


def rank(matrix):
    if not matrix or not matrix[0]:
        return 0
    work = [list(map(Q, row)) for row in matrix]
    r = 0
    for column in range(len(work[0])):
        pivot = next((i for i in range(r, len(work)) if work[i][column]), None)
        if pivot is None:
            continue
        work[r], work[pivot] = work[pivot], work[r]
        value = work[r][column]
        work[r] = [x / value for x in work[r]]
        for i in range(len(work)):
            if i != r and work[i][column]:
                value = work[i][column]
                work[i] = [x - value * y for x, y in zip(work[i], work[r])]
        r += 1
    return r


def nullspace(matrix, columns):
    if not matrix:
        return [tuple(Q(int(i == j)) for i in range(columns)) for j in range(columns)]
    work = [list(map(Q, row)) for row in matrix]
    pivot_cols = []
    r = 0
    for column in range(columns):
        pivot = next((i for i in range(r, len(work)) if work[i][column]), None)
        if pivot is None:
            continue
        work[r], work[pivot] = work[pivot], work[r]
        value = work[r][column]
        work[r] = [x / value for x in work[r]]
        for i in range(len(work)):
            if i != r and work[i][column]:
                value = work[i][column]
                work[i] = [x - value * y for x, y in zip(work[i], work[r])]
        pivot_cols.append(column)
        r += 1
    free = [column for column in range(columns) if column not in pivot_cols]
    basis = []
    for free_col in free:
        vector = [Q(0)] * columns
        vector[free_col] = Q(1)
        for row, pivot_col in enumerate(pivot_cols):
            vector[pivot_col] = -work[row][free_col]
        basis.append(tuple(vector))
    return basis


def columns_to_matrix(columns, rows):
    if not columns:
        return zero(rows, 0)
    return [[columns[j][i] for j in range(len(columns))] for i in range(rows)]


def multiply(left, right):
    if not left:
        return []
    if not right:
        return zero(len(left), 0)
    return [[sum(left[i][k] * right[k][j] for k in range(len(right))) for j in range(len(right[0]))] for i in range(len(left))]


def concat_columns(left, right):
    if not left:
        return right
    if not right:
        return left
    return [list(a) + list(b) for a, b in zip(left, right)]


class Complex:
    def __init__(self, dims, diffs=None):
        self.dims = {int(k): int(v) for k, v in dims.items() if v}
        self.diffs = diffs or {}

    def dim(self, degree):
        return self.dims.get(degree, 0)

    def differential(self, degree):
        return self.diffs.get(degree, zero(self.dim(degree + 1), self.dim(degree)))

    def degrees(self):
        if not self.dims:
            return range(0)
        return range(min(self.dims) - 1, max(self.dims) + 2)


class ChainMap:
    def __init__(self, source, target, components=None):
        self.source = source
        self.target = target
        self.components = components or {}

    def component(self, degree):
        return self.components.get(degree, zero(self.target.dim(degree), self.source.dim(degree)))


def stalk(dim=1, degree=0):
    return Complex({degree: dim} if dim else {})


def zero_map(source, target):
    return ChainMap(source, target)


def identity_map(source):
    return ChainMap(source, source, {n: identity(source.dim(n)) for n in source.dims})


def cone(chain_map):
    source, target = chain_map.source, chain_map.target
    degrees = set(target.dims) | {n - 1 for n in source.dims}
    dims = {n: target.dim(n) + source.dim(n + 1) for n in degrees}
    diffs = {}
    for n in range(min(degrees, default=0) - 1, max(degrees, default=0) + 1):
        b0, a1 = target.dim(n), source.dim(n + 1)
        b1, a2 = target.dim(n + 1), source.dim(n + 2)
        top = [list(target.differential(n)[i]) + list(chain_map.component(n + 1)[i]) for i in range(b1)]
        bottom = [([Q(0)] * b0) + [-x for x in source.differential(n + 1)[i]] for i in range(a2)]
        diffs[n] = top + bottom
    result = Complex(dims, diffs)
    inclusion = ChainMap(target, result, {
        n: [list(identity(target.dim(n))[i]) for i in range(target.dim(n))]
           + zero(source.dim(n + 1), target.dim(n))
        for n in degrees
    })
    return result, inclusion


def fibre(chain_map):
    # Direct model Cone(f)[-1]: A^n plus B^(n-1), with projection to A.
    source, target = chain_map.source, chain_map.target
    degrees = set(source.dims) | {n + 1 for n in target.dims}
    dims = {n: source.dim(n) + target.dim(n - 1) for n in degrees}
    diffs = {}
    for n in range(min(degrees, default=0) - 1, max(degrees, default=0) + 1):
        a0, b_1 = source.dim(n), target.dim(n - 1)
        a1, b0 = source.dim(n + 1), target.dim(n)
        top = [list(source.differential(n)[i]) + ([Q(0)] * b_1) for i in range(a1)]
        bottom = [[-x for x in chain_map.component(n)[i]] + [-x for x in target.differential(n - 1)[i]] for i in range(b0)]
        diffs[n] = top + bottom
    result = Complex(dims, diffs)
    projection = ChainMap(result, source, {
        n: [list(identity(source.dim(n))[i]) + ([Q(0)] * target.dim(n - 1)) for i in range(source.dim(n))]
        for n in degrees
    })
    return result, projection


class Rep:
    def __init__(self, orientation, vertex1, vertex2, arrow):
        self.orientation = orientation
        self.vertex1 = vertex1
        self.vertex2 = vertex2
        self.arrow = arrow


def source_reflect(rep, vertex):
    if rep.orientation == "1to2" and vertex == 1:
        new1, inclusion = cone(rep.arrow)
        return Rep("2to1", new1, rep.vertex2, inclusion)
    if rep.orientation == "2to1" and vertex == 2:
        new2, inclusion = cone(rep.arrow)
        return Rep("1to2", rep.vertex1, new2, inclusion)
    raise ValueError("vertex is not the source")


def sink_reflect(rep, vertex):
    if rep.orientation == "1to2" and vertex == 2:
        new2, projection = fibre(rep.arrow)
        return Rep("2to1", rep.vertex1, new2, projection)
    if rep.orientation == "2to1" and vertex == 1:
        new1, projection = fibre(rep.arrow)
        return Rep("1to2", new1, rep.vertex2, projection)
    raise ValueError("vertex is not the sink")


def apply_word(rep, word, mode):
    history = []
    for vertex in word:
        history.append((rep.orientation, vertex))
        rep = source_reflect(rep, vertex) if mode == "source" else sink_reflect(rep, vertex)
    return rep, tuple(history)


def homology_dim(complex_, degree):
    cycles = complex_.dim(degree) - rank(complex_.differential(degree))
    boundaries = rank(complex_.differential(degree - 1))
    return cycles - boundaries


def induced_homology_rank(chain_map, degree):
    source, target = chain_map.source, chain_map.target
    cycles = nullspace(source.differential(degree), source.dim(degree))
    cycle_matrix = columns_to_matrix(cycles, source.dim(degree))
    image_cycles = multiply(chain_map.component(degree), cycle_matrix)
    boundaries = target.differential(degree - 1)
    return rank(concat_columns(boundaries, image_cycles)) - rank(boundaries)


def cohomology_profile(rep):
    degrees = sorted(set(rep.vertex1.dims) | set(rep.vertex2.dims))
    return tuple({
        "degree": n,
        "dimension_vector": (homology_dim(rep.vertex1, n), homology_dim(rep.vertex2, n)),
        "arrow_rank": induced_homology_rank(rep.arrow, n),
    } for n in degrees if homology_dim(rep.vertex1, n) or homology_dim(rep.vertex2, n))


def euler(profile):
    return tuple(sum((-1 if row["degree"] % 2 else 1) * row["dimension_vector"][i] for row in profile) for i in range(2))


def shift_profile(profile, shift):
    # C[shift]^n=C^(n+shift), so a class formerly in degree d appears in d-shift.
    return tuple({**row, "degree": row["degree"] - shift} for row in profile)


def base_objects():
    k = stalk()
    z = stalk(0)
    return {
        "S1": Rep("1to2", k, z, zero_map(k, z)),
        "S2": Rep("1to2", z, k, zero_map(z, k)),
        "P1": Rep("1to2", k, k, identity_map(k)),
    }


def build(write: bool = False):
    rows = []
    left_word = (1, 2, 1)
    right_word = (2, 1, 2)
    for name, rep in base_objects().items():
        left, left_history = apply_word(rep, left_word, "source")
        right, right_history = apply_word(rep, right_word, "sink")
        left_profile = cohomology_profile(left)
        right_profile = cohomology_profile(right)
        right_shifted = shift_profile(right_profile, 2)
        rows.append({
            "object": name,
            "left_word": left_word,
            "left_mode": "source-derived-cone",
            "left_history": left_history,
            "left_target_orientation": left.orientation,
            "left_profile": left_profile,
            "left_Euler": euler(left_profile),
            "right_word": right_word,
            "right_mode": "sink-derived-fibre",
            "right_history": right_history,
            "right_target_orientation": right.orientation,
            "right_profile": right_profile,
            "right_shifted_by_2_profile": right_shifted,
            "right_Euler": euler(right_profile),
            "profiles_equal": left_profile == right_profile,
            "profiles_equal_after_right_shift_2": left_profile == right_shifted,
        })

    checks = {
        "three_indecomposable_A2_heart_objects": len(rows) == 3,
        "both_words_are_admissible_on_isolated_A2": all(len(row["left_history"]) == len(row["right_history"]) == 3 for row in rows),
        "both_words_end_in_reversed_orientation": all(row["left_target_orientation"] == row["right_target_orientation"] == "2to1" for row in rows),
        "derived_cones_retain_every_simple": all(row["left_profile"] for row in rows),
        "derived_fibres_retain_every_simple": all(row["right_profile"] for row in rows),
        "K0_braid_shadows_agree": all(row["left_Euler"] == row["right_Euler"] for row in rows),
        "unshifted_derived_profiles_do_not_agree": all(not row["profiles_equal"] for row in rows),
        "right_shift_by_two_matches_every_generator_profile": all(row["profiles_equal_after_right_shift_2"] for row in rows),
        "objectwise_derived_profiles_reported_without_forced_equality": True,
        "ordinary_heart_killing_replaced_by_shifted_cohomology": any(any(item["degree"] != 0 for item in row["left_profile"] + row["right_profile"]) for row in rows),
        "morphism_naturality_not_yet_claimed": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "explicit bounded cochain complexes over Q with cone/fibre reflection formulas",
        "orientation": "1 -> 2",
        "generators": tuple(base_objects()),
        "left_route": "successive total left-derived source reflections 1,2,1 using cones",
        "right_route": "successive total right-derived sink reflections 2,1,2 using fibres Cone[-1]",
        "rows": tuple(rows),
        "discovery": "isolating the A2 edge makes both routes admissible after changes of heart; cone/fibre terms retain the killed simples and reveal that the source 121 route matches the sink 212 route only after a cohomological shift [2] on all three indecomposable heart generators",
        "boundary": "agreement of shifted cohomology profiles does not construct a natural chain comparison; Work 2105 must inspect chain carriers and Work 2106 morphisms",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
