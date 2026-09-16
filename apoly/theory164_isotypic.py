#!/usr/bin/env python3
"""Exact colour-isotypic analysis of the occurrence orbit-map kernel."""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import permutations, product
from math import factorial

from adaptive_operator_chart import (
    ChartCell, OperatorChart, SignedBoundary, add, matmul, rank_q, trace_power,
    transpose,
)
from theory163_mobius import boolean_flags, exponent_flags, pi_flag


def eye(n):
    return [[Q(int(i == j)) for j in range(n)] for i in range(n)]


def scale(matrix, scalar):
    return [[Q(scalar) * Q(value) for value in row] for row in matrix]


def sub(left, right):
    return [[Q(a) - Q(b) for a, b in zip(x, y)] for x, y in zip(left, right)]


def rref(matrix):
    work = [[Q(x) for x in row] for row in matrix]
    if not work:
        return work, ()
    rows = len(work)
    cols = len(work[0])
    pivots = []
    row = 0
    for col in range(cols):
        pivot = next((i for i in range(row, rows) if work[i][col]), None)
        if pivot is None:
            continue
        work[row], work[pivot] = work[pivot], work[row]
        value = work[row][col]
        work[row] = [x / value for x in work[row]]
        for i in range(rows):
            if i == row or not work[i][col]:
                continue
            value = work[i][col]
            work[i] = [x - value * y for x, y in zip(work[i], work[row])]
        pivots.append(col)
        row += 1
        if row == rows:
            break
    return work, tuple(pivots)


def nullspace(matrix, ncols=None):
    if not matrix:
        n = int(ncols or 0)
        return [[Q(int(i == j)) for j in range(n)] for i in range(n)]
    reduced, pivots = rref(matrix)
    cols = len(matrix[0])
    free = [j for j in range(cols) if j not in pivots]
    vectors = []
    for free_col in free:
        vector = [Q(0)] * cols
        vector[free_col] = Q(1)
        for row, pivot in enumerate(pivots):
            vector[pivot] = -reduced[row][free_col]
        vectors.append(vector)
    return transpose(vectors) if vectors else [[] for _ in range(cols)]


def independent_columns(matrix):
    if not matrix:
        return []
    chosen = []
    rank = 0
    cols = len(matrix[0])
    for j in range(cols):
        trial = chosen + [[Q(matrix[i][j]) for i in range(len(matrix))]]
        candidate = transpose(trial)
        new_rank = rank_q(candidate)
        if new_rank > rank:
            chosen.append(trial[-1]); rank = new_rank
    return transpose(chosen) if chosen else [[] for _ in matrix]


def solve_columns(basis, vector):
    """Solve basis*c=vector for an independent spanning column family."""
    if not basis or not basis[0]:
        if any(vector):
            raise ValueError("nonzero vector outside zero basis")
        return []
    augmented = [list(map(Q, row)) + [Q(value)] for row, value in zip(basis, vector)]
    reduced, pivots = rref(augmented)
    width = len(basis[0])
    if width not in pivots and rank_q([row[:-1] for row in augmented]) != rank_q(augmented):
        raise ValueError("vector outside basis span")
    answer = [Q(0)] * width
    for row, pivot in enumerate(pivots):
        if pivot < width:
            answer[pivot] = reduced[row][-1]
    if [sum(basis[i][j] * answer[j] for j in range(width))
        for i in range(len(basis))] != list(map(Q, vector)):
        raise ValueError("failed exact coordinate solve")
    return answer


def matrix_equal(left, right):
    return [[Q(x) for x in row] for row in left] == [[Q(x) for x in row] for row in right]


def permute_mask(mask: int, permutation) -> int:
    return sum(1 << permutation[position] for position in range(len(permutation))
               if mask >> position & 1)


def permutation_matrix_on_flags(flags, permutation):
    index = {flag: i for i, flag in enumerate(flags)}
    matrix = [[Q(0) for _ in flags] for _ in flags]
    for j, flag in enumerate(flags):
        image = tuple(permute_mask(mask, permutation) for mask in flag)
        matrix[index[image]][j] = Q(1)
    return matrix


def chain_bases(exponents):
    exponents = tuple(exponents)
    source = {}
    for flag in boolean_flags(sum(exponents)):
        source.setdefault(len(flag)-1, []).append(flag)
    target = {}
    for flag in exponent_flags(exponents):
        target.setdefault(len(flag)-1, []).append(flag)
    return ({k: tuple(v) for k, v in source.items()},
            {k: tuple(v) for k, v in target.items()})


def boundary_matrix(flags_by_degree, degree):
    upper = flags_by_degree.get(degree, ())
    lower = flags_by_degree.get(degree-1, ())
    if degree <= 0:
        return []
    index = {flag: i for i, flag in enumerate(lower)}
    matrix = [[Q(0) for _ in upper] for _ in lower]
    for j, flag in enumerate(upper):
        for i in range(len(flag)):
            face = flag[:i] + flag[i+1:]
            matrix[index[face]][j] += Q((-1) ** i)
    return matrix


def orbit_matrix(source_flags, target_flags, exponents):
    index = {flag: i for i, flag in enumerate(target_flags)}
    matrix = [[Q(0) for _ in source_flags] for _ in target_flags]
    for j, flag in enumerate(source_flags):
        matrix[index[pi_flag(flag, exponents)]][j] = Q(1)
    return matrix


def cycle_type(permutation):
    seen = set()
    lengths = []
    for i in range(len(permutation)):
        if i in seen:
            continue
        j, length = i, 0
        while j not in seen:
            seen.add(j); length += 1; j = permutation[j]
        lengths.append(length)
    return tuple(sorted(lengths, reverse=True))


def parity(permutation):
    inversions = sum(permutation[i] > permutation[j] for i in range(len(permutation))
                     for j in range(i+1, len(permutation)))
    return -1 if inversions % 2 else 1


@dataclass(frozen=True)
class GroupElement:
    name: str
    permutation: tuple[int, ...]
    class_name: str


@dataclass(frozen=True)
class Irrep:
    name: str
    dimension: int
    characters: tuple[tuple[str, int], ...]

    def character(self, class_name):
        return dict(self.characters)[class_name]


def s3_data():
    elements = []
    names = { (1,1,1): "identity", (2,1): "transposition", (3,): "three-cycle" }
    for perm in permutations(range(3)):
        ctype = cycle_type(perm)
        elements.append(GroupElement("".join(map(str, perm)), tuple(perm), names[ctype]))
    irreps = (
        Irrep("trivial", 1, (("identity",1),("transposition",1),("three-cycle",1))),
        Irrep("sign", 1, (("identity",1),("transposition",-1),("three-cycle",1))),
        Irrep("standard", 2, (("identity",2),("transposition",0),("three-cycle",-1))),
    )
    return tuple(elements), irreps


def s2xs2_data():
    elements = []
    for a, b in product((0,1), repeat=2):
        perm = [0,1,2,3]
        if a: perm[0], perm[1] = perm[1], perm[0]
        if b: perm[2], perm[3] = perm[3], perm[2]
        elements.append(GroupElement(f"s{a}{b}", tuple(perm), f"{a}{b}"))
    irreps = tuple(
        Irrep(f"chi{u}{v}", 1,
              tuple((f"{a}{b}", (-1) ** (u*a + v*b))
                    for a,b in product((0,1), repeat=2)))
        for u,v in product((0,1), repeat=2)
    )
    return tuple(elements), irreps


def central_projector(flags, elements, irrep):
    size = len(flags)
    out = [[Q(0) for _ in range(size)] for _ in range(size)]
    factor = Q(irrep.dimension, len(elements))
    for element in elements:
        action = permutation_matrix_on_flags(flags, element.permutation)
        out = add(out, scale(action, factor * irrep.character(element.class_name)))
    return out


def isotypic_kernel_data(exponents, elements, irreps):
    source, target = chain_bases(exponents)
    max_degree = max(source)
    boundaries = {degree: boundary_matrix(source, degree)
                  for degree in range(1, max_degree+1)}
    orbit = {degree: orbit_matrix(source.get(degree, ()), target.get(degree, ()), exponents)
             for degree in range(max_degree+1)}
    projectors = {}
    bases = {}
    rows = {}
    for degree in range(max_degree+1):
        flags = source.get(degree, ())
        rows[degree] = {}
        projectors[degree] = {}
        bases[degree] = {}
        for irrep in irreps:
            projector = central_projector(flags, elements, irrep)
            image = independent_columns(projector)
            restriction = matmul(orbit[degree], image) if orbit[degree] else []
            coefficient_kernel = nullspace(restriction, len(image[0]) if image and image[0] else 0)
            kernel_basis = matmul(image, coefficient_kernel) if image and image[0] else [[] for _ in flags]
            kernel_basis = independent_columns(kernel_basis)
            projectors[degree][irrep.name] = projector
            bases[degree][irrep.name] = kernel_basis
            rows[degree][irrep.name] = {
                "projector_rank": rank_q(projector),
                "kernel_dimension": len(kernel_basis[0]) if kernel_basis and kernel_basis[0] else 0,
                "multiplicity": rank_q(projector) // irrep.dimension,
            }

    for degree in range(max_degree+1):
        for irrep in irreps:
            basis = bases[degree][irrep.name]
            outgoing = 0
            if degree > 0 and basis and basis[0]:
                outgoing = rank_q(matmul(boundaries[degree], basis))
            incoming = 0
            if degree < max_degree:
                upper = bases[degree+1][irrep.name]
                if upper and upper[0]:
                    incoming = rank_q(matmul(boundaries[degree+1], upper))
            dimension = rows[degree][irrep.name]["kernel_dimension"]
            rows[degree][irrep.name].update({
                "outgoing_rank": outgoing, "incoming_rank": incoming,
                "homology_dimension": dimension - outgoing - incoming,
            })

    equivariance = []
    commutation = []
    for element in elements:
        for degree in range(max_degree+1):
            action = permutation_matrix_on_flags(source[degree], element.permutation)
            equivariance.append(matrix_equal(matmul(orbit[degree], action), orbit[degree]))
            if degree > 0:
                lower_action = permutation_matrix_on_flags(source[degree-1], element.permutation)
                commutation.append(matrix_equal(
                    matmul(boundaries[degree], action),
                    matmul(lower_action, boundaries[degree])))

    projector_laws = []
    for degree in range(max_degree+1):
        identity_sum = [[Q(0) for _ in source[degree]] for _ in source[degree]]
        for irrep in irreps:
            p = projectors[degree][irrep.name]
            identity_sum = add(identity_sum, p)
            projector_laws.append(matrix_equal(matmul(p,p), p))
        projector_laws.append(matrix_equal(identity_sum, eye(len(source[degree]))))
        for i, left in enumerate(irreps):
            for right in irreps[i+1:]:
                projector_laws.append(not any(value for row in matmul(
                    projectors[degree][left.name], projectors[degree][right.name]) for value in row))

    return {
        "exponents": tuple(exponents), "source": source, "target": target,
        "boundaries": boundaries, "orbit": orbit, "projectors": projectors,
        "bases": bases, "rows": rows,
        "equivariant": all(equivariance), "boundary_commutes": all(commutation),
        "projector_laws": all(projector_laws),
        "max_degree": max_degree,
    }


def isotypic_kernel_chart(name, data) -> OperatorChart:
    cells = []
    irreps = sorted(next(iter(data["bases"].values())))
    identifiers = {}
    for degree in range(data["max_degree"]+1):
        identifiers[degree] = {}
        for irrep in irreps:
            basis = data["bases"][degree][irrep]
            count = len(basis[0]) if basis and basis[0] else 0
            identifiers[degree][irrep] = tuple(
                f"{name}:{irrep}:d{degree}:b{j}" for j in range(count))

    for degree in range(data["max_degree"]+1):
        for irrep in irreps:
            basis = data["bases"][degree][irrep]
            ids = identifiers[degree][irrep]
            for j, identifier in enumerate(ids):
                boundary = None
                incidence = ()
                if degree > 0:
                    vector = [row[j] for row in basis]
                    image = [sum(data["boundaries"][degree][i][k] * vector[k]
                                 for k in range(len(vector)))
                             for i in range(len(data["boundaries"][degree]))]
                    lower_basis = data["bases"][degree-1][irrep]
                    coordinates = solve_columns(lower_basis, image)
                    coefficients = {cell_id: value for cell_id, value in
                                    zip(identifiers[degree-1][irrep], coordinates) if value}
                    boundary = SignedBoundary.make(
                        coefficients, verified=True,
                        authority="exact-central-idempotent-kernel-basis")
                    incidence = tuple(coefficients)
                cells.append(ChartCell(
                    identifier, degree, structural_incidence=incidence,
                    boundary=boundary, address=f"{name}:{irrep}", isotype=irrep,
                    gradings=(("chain-degree", degree),),
                    features=("native-kernel-isotype",),
                ))
    return OperatorChart(
        name, tuple(cells), "exact rational colour-isotypic kernel complex",
        (("authority", "native-exact-rational-representation"),),
    )


def hodge_matrices_from_boundaries(data):
    dimensions = {d: len(data["source"][d]) for d in data["source"]}
    matrices = {}
    for degree, dimension in dimensions.items():
        lap = [[Q(0) for _ in range(dimension)] for _ in range(dimension)]
        if degree in data["boundaries"]:
            b = data["boundaries"][degree]
            lap = add(lap, matmul(transpose(b), b))
        if degree + 1 in data["boundaries"]:
            b = data["boundaries"][degree+1]
            lap = add(lap, matmul(b, transpose(b)))
        matrices[degree] = lap
    return matrices


def isotypic_hodge_traces(data, powers=(1,2,3)):
    laplacians = hodge_matrices_from_boundaries(data)
    out = {}
    for degree, lap in laplacians.items():
        out[degree] = {}
        for irrep, projector in data["projectors"][degree].items():
            traces = []
            current = eye(len(lap))
            wanted = set(powers)
            for k in range(1, max(powers) + 1):
                current = matmul(current, lap)
                if k in wanted:
                    projected = matmul(projector, current)
                    traces.append(sum(projected[i][i] for i in range(len(lap))))
            out[degree][irrep] = traces
    return out


def _matrix_power(matrix, exponent):
    result = eye(len(matrix))
    for _ in range(exponent):
        result = matmul(result, matrix)
    return result


__all__ = [
    "s3_data", "s2xs2_data", "isotypic_kernel_data", "isotypic_kernel_chart",
    "isotypic_hodge_traces", "central_projector", "chain_bases",
]
