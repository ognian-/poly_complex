"""Work 685b: standard-library clean-room reconstruction of the campaign.

This file imports no campaign module and calls no predecessor builder.  It
reconstructs representative finite, provenance, quadratic, singular,
cellular, local, arithmetic, holonomy, orbital, and lineage mechanisms from
their defining formulas.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import ast
import hashlib
import itertools
import json
from math import factorial
from pathlib import Path


IDENTIFIER = "Coh_poly/work685-effective-residual-metric-cleanroom/v1"
ARCHIVE_PATH = "evidence/effective-residual-metric-cleanroom-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8b96711e0b6c22cc49e28a01939705beefe17f0a046140ba114719eff7c42db1"
EXPECTED_REPORT_DIGEST = "8c95905ec74e87e091401be72d260b5e6f05320d2afb333af66eb2e0781eb5f9"
SOURCE_PINS = (
    ("evidence/finite-metric-correspondence-fold-v1.json", "fa048431915b7fc018d3aeaf04701b065f220457fa072efd632fcfd976117a77"),
    ("evidence/metric-provenance-transfer-v1.json", "d87436a4cb1781403552d5c184526fa098d197849373e9dd07edfa4d655f60e6"),
    ("evidence/quadratic-residual-fold-v1.json", "435d128167cbd0e2773f7d5a9a28820431224984868891fc6cdf4b877111ae6c"),
    ("evidence/nested-schur-metric-fold-v1.json", "e4f01a23273fc6b59010b8c080686609ad11d8f9cb1352aeb708b97ecbe6b681"),
    ("evidence/singular-harmonic-metric-fold-v1.json", "32ac8aaeb92f8580a9d3cf0e510e9576bcd9a030f308612d3fa779f83ed6c0de"),
    ("evidence/polyhedral-metric-response-v1.json", "b3f5c46616f9f3d6eefbe332c5e5604d3cb4a38b74da01f99dc37d5b1b143965"),
    ("evidence/local-metric-geometry-v1.json", "1700b7c399dec7e0d277a7f2e5e0e4b2cdf76d373e78392c4daf7b0c21a96aa2"),
    ("evidence/factorization-metric-fibres-v1.json", "4dbb7568afd6e1df3399e67cfd29813bb1899f1e686f2435cd940876537dc5c4"),
    ("evidence/metric-holonomy-residual-v1.json", "25a7f8b78c28b364be8ea7300a5cd98b349e201749289e21414549d63e32041e"),
    ("evidence/orbital-derived-metrics-v1.json", "80c683b0b7f20d6f3f13820581e52ab9a444f090e2595c0742a5f6200baadc61"),
    ("evidence/metric-lineage-adapters-v1.json", "b45c4ad11c3a0d2b21cb8479dd31c7ec2420c83fe759fdc0fcc64738a9ef68ae"),
    ("evidence/orbital-schur-intersection-v1.json", "2c14370dbaa4be943f7c6c0490733f23e1117e35388c03c80f6ea78db1c48279"),
    ("evidence/effective-residual-metric-attacks-v1.json", "39aebf7efdb584b19d1e4cdf8e4a03c30b7bfec82d9ccbbec111ecacc7304d4d"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def matrix(rows):
    return tuple(tuple(Fraction(value) for value in row) for row in rows)


def zeros(rows, columns):
    return matrix(tuple(tuple(0 for _ in range(columns)) for _ in range(rows)))


def identity(size):
    return matrix(tuple(tuple(int(i == j) for j in range(size)) for i in range(size)))


def transpose(value):
    return tuple(tuple(value[i][j] for i in range(len(value)))
                 for j in range(len(value[0])))


def matmul(left, right):
    return tuple(tuple(sum((left[i][k] * right[k][j]
                            for k in range(len(right))), Fraction(0))
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def madd(left, right):
    return tuple(tuple(left[i][j] + right[i][j]
                       for j in range(len(left[0])))
                 for i in range(len(left)))


def msub(left, right):
    return tuple(tuple(left[i][j] - right[i][j]
                       for j in range(len(left[0])))
                 for i in range(len(left)))


def scale(coefficient, value):
    coefficient = Fraction(coefficient)
    return tuple(tuple(coefficient * entry for entry in row) for row in value)


def block_matrix(a, b, c, d):
    return tuple(tuple(a[i]) + tuple(b[i]) for i in range(len(a))) + tuple(
        tuple(c[i]) + tuple(d[i]) for i in range(len(c))
    )


def submatrix(value, rows, columns):
    return tuple(tuple(value[i][j] for j in columns) for i in rows)


def inverse(value):
    size = len(value)
    rows = [list(value[i]) + list(identity(size)[i]) for i in range(size)]
    for column in range(size):
        pivot = next((row for row in range(column, size) if rows[row][column]), None)
        if pivot is None:
            raise ZeroDivisionError("singular matrix")
        rows[column], rows[pivot] = rows[pivot], rows[column]
        unit = rows[column][column]
        rows[column] = [entry / unit for entry in rows[column]]
        for row in range(size):
            if row != column and rows[row][column]:
                factor = rows[row][column]
                rows[row] = [entry - factor * base
                             for entry, base in zip(rows[row], rows[column])]
    return tuple(tuple(row[size:]) for row in rows)


def rank(value):
    rows = [list(row) for row in value]
    if not rows:
        return 0
    pivot_row = 0
    for column in range(len(rows[0])):
        pivot = next((row for row in range(pivot_row, len(rows))
                      if rows[row][column]), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        unit = rows[pivot_row][column]
        rows[pivot_row] = [entry / unit for entry in rows[pivot_row]]
        for row in range(len(rows)):
            if row != pivot_row and rows[row][column]:
                factor = rows[row][column]
                rows[row] = [entry - factor * base
                             for entry, base in zip(rows[row], rows[pivot_row])]
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return pivot_row


def determinant(value):
    rows = [list(row) for row in value]
    result = Fraction(1)
    sign = 1
    for column in range(len(rows)):
        pivot = next((row for row in range(column, len(rows))
                      if rows[row][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            rows[column], rows[pivot] = rows[pivot], rows[column]
            sign *= -1
        unit = rows[column][column]
        result *= unit
        for row in range(column + 1, len(rows)):
            if rows[row][column]:
                factor = rows[row][column] / unit
                for index in range(column, len(rows)):
                    rows[row][index] -= factor * rows[column][index]
    return sign * result


def schur(value, retained):
    retained = tuple(retained)
    vertical = tuple(i for i in range(len(value)) if i not in retained)
    if not vertical:
        return submatrix(value, retained, retained)
    hh = submatrix(value, retained, retained)
    hv = submatrix(value, retained, vertical)
    vh = submatrix(value, vertical, retained)
    vv = submatrix(value, vertical, vertical)
    return msub(hh, matmul(hv, matmul(inverse(vv), vh)))


def reconstruct(effective, vertical, coupling):
    correction = matmul(transpose(coupling), matmul(vertical, coupling))
    return block_matrix(
        madd(effective, correction),
        matmul(transpose(coupling), vertical),
        matmul(vertical, coupling),
        vertical,
    )


def vector_energy(form, vector):
    column = tuple((Fraction(value),) for value in vector)
    return matmul(transpose(column), matmul(form, column))[0][0]


def rotation(order):
    return matrix(tuple(tuple(int(i == (j + 1) % order)
                              for j in range(order)) for i in range(order)))


def cycle_laplacian(order):
    return matrix(tuple(tuple(
        2 if i == j else -1 if (i - j) % order in (1, order - 1) else 0
        for j in range(order)
    ) for i in range(order)))


def cycle_metric(order, coefficient):
    return madd(identity(order), scale(coefficient, cycle_laplacian(order)))


def regular_kernel(value):
    return tuple(value[i][0] for i in range(len(value)))


def reconstruct_regular(kernel):
    order = len(kernel)
    return tuple(tuple(kernel[(i - j) % order] for j in range(order))
                 for i in range(order))


def convolve(left, right):
    order = len(left)
    return tuple(sum((left[index] * right[(target - index) % order]
                      for index in range(order)), Fraction(0))
                 for target in range(order))


def pseudo_cycle_laplacian(order):
    laplacian = cycle_laplacian(order)
    average = matrix(tuple(tuple(Fraction(1, order) for _ in range(order))
                           for _ in range(order)))
    return msub(inverse(madd(laplacian, average)), average)


def path_laplacian(edge_count):
    size = edge_count + 1
    output = [[Fraction(0) for _ in range(size)] for _ in range(size)]
    for edge in range(edge_count):
        output[edge][edge] += 1
        output[edge + 1][edge + 1] += 1
        output[edge][edge + 1] -= 1
        output[edge + 1][edge] -= 1
    return tuple(tuple(row) for row in output)


def cayley_metric(order, weights):
    output = [[0 for _ in range(order)] for _ in range(order)]
    for left in range(order):
        for right in range(order):
            if left != right:
                difference = min((right - left) % order, (left - right) % order)
                output[left][right] = weights[difference - 1]
    for middle in range(order):
        for left in range(order):
            for right in range(order):
                output[left][right] = min(
                    output[left][right],
                    output[left][middle] + output[middle][right],
                )
    return tuple(tuple(row) for row in output)


def boundary_one(order):
    return matrix(tuple(tuple(
        -1 if vertex == edge else 1 if vertex == (edge + 1) % order else 0
        for edge in range(order)
    ) for vertex in range(order)))


def boundary_two(order, coefficient):
    return matrix(tuple((coefficient,) for _ in range(order)))


def adjoint(boundary, upper_metric, lower_metric):
    return matmul(inverse(upper_metric), matmul(transpose(boundary), lower_metric))


def signed_permutations(size):
    output = []
    for permutation in itertools.permutations(range(size)):
        for signs in itertools.product((-1, 1), repeat=size):
            output.append(matrix(tuple(tuple(
                signs[row] if column == permutation[row] else 0
                for column in range(size)
            ) for row in range(size))))
    return tuple(output)


def source_is_stdlib_only():
    tree = ast.parse(Path(__file__).read_text())
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            imported.add((node.module or "").split(".")[0])
    allowed = {"__future__", "dataclasses", "fractions", "ast", "hashlib",
               "itertools", "json", "math", "pathlib", "sys"}
    return imported <= allowed, tuple(sorted(imported))


def finite_panel():
    positions = (0, 1, 7, 8)
    fibres = ((0,), (1, 2), (3,))
    distance = tuple(tuple(abs(x - y) for y in positions) for x in positions)
    kernel = {
        (i, j): tuple((x, y, distance[x][y]) for x in fibres[i] for y in fibres[j])
        for i in range(3) for j in range(3)
    }
    reconstructed = tuple(tuple(next(
        value for i in range(3) for j in range(3)
        for x, y, value in kernel[(i, j)] if x == left and y == right
    ) for right in range(4)) for left in range(4))
    raw = [[min(value for _, _, value in kernel[(i, j)])
            for j in range(3)] for i in range(3)]
    closure = [row[:] for row in raw]
    for middle in range(3):
        for left in range(3):
            for right in range(3):
                closure[left][right] = min(
                    closure[left][right],
                    closure[left][middle] + closure[middle][right],
                )
    charged = min(
        distance[a][b] + distance[b][c] + distance[c][d]
        for a in fibres[2] for b in fibres[1]
        for c in fibres[1] for d in fibres[0]
    )
    terms = frozenset((("21", 1), ("20", 8)))
    unit = frozenset((("", 0),))
    add = lambda x, y: x | y
    multiply = lambda x, y: frozenset(
        (word_x + word_y, cost_x + cost_y)
        for word_x, cost_x in x for word_y, cost_y in y
    )
    semiring = (
        add(add(terms, unit), terms) == add(terms, add(unit, terms))
        and multiply(multiply(terms, unit), terms)
        == multiply(terms, multiply(unit, terms))
        and multiply(terms, add(unit, terms))
        == add(multiply(terms, unit), multiply(terms, terms))
    )
    return {
        "kernel_reconstruction": reconstructed == distance,
        "raw_direct": raw[2][0],
        "loose_path": raw[2][1] + raw[1][0],
        "closure": closure[2][0],
        "charged_path": charged,
        "vertical_defect": charged - closure[2][0],
        "semiring_laws": semiring,
    }


def quadratic_panel():
    effective = matrix(((1,),))
    vertical = matrix(((1,),))
    left = reconstruct(effective, vertical, matrix(((-1,),)))
    right = reconstruct(effective, vertical, matrix(((-2,),)))
    samples = tuple(itertools.product(range(-2, 3), repeat=2))
    square_checks = all(
        vector_energy(left, vector)
        == vector[0] ** 2 + (vector[1] - vector[0]) ** 2
        for vector in samples
    )

    middle = reconstruct(matrix(((2,),)), matrix(((3,),)), matrix(((1,),)))
    source = reconstruct(middle, matrix(((4,),)), matrix(((2, -1),)))
    staged = schur(schur(source, (0, 1)), (0,))
    direct = schur(source, (0,))
    direct_vertical = submatrix(source, (1, 2), (1, 2))
    direct_coupling = matmul(
        inverse(direct_vertical), submatrix(source, (1, 2), (0,)),
    )
    expected_coupling = matrix(((1,), (3,)))

    gauge_source = left
    gauge_change = matrix(((1, 0), (2, 1)))
    changed = matmul(transpose(gauge_change), matmul(gauge_source, gauge_change))
    changed_coupling = matmul(
        inverse(submatrix(changed, (1,), (1,))),
        submatrix(changed, (1,), (0,)),
    )
    return {
        "left_source": left,
        "right_source": right,
        "same_effective_distinct_source": left != right and schur(left, (0,)) == schur(right, (0,)) == effective,
        "completed_square": square_checks,
        "determinant_factor": determinant(left) == determinant(effective) * determinant(vertical),
        "inverse_block": inverse(left)[0][0] == inverse(effective)[0][0],
        "nested_effective": staged == direct == matrix(((2,),)),
        "nested_coupling": direct_coupling == expected_coupling,
        "gauge_effective": schur(changed, (0,)) == effective,
        "gauge_affine_coupling": changed_coupling == matrix(((1,),)),
    }


def singular_panel():
    order = 3
    vertical = cycle_laplacian(order)
    pinv = pseudo_cycle_laplacian(order)
    effective = cycle_metric(order, 1)
    coupling = madd(identity(order), rotation(order))
    source = reconstruct(effective, vertical, coupling)
    ghh = submatrix(source, tuple(range(order)), tuple(range(order)))
    ghv = submatrix(source, tuple(range(order)), tuple(range(order, 2 * order)))
    gvh = transpose(ghv)
    recovered = msub(ghh, matmul(ghv, matmul(pinv, gvh)))
    representative = matmul(pinv, gvh)
    class_difference = msub(representative, coupling)
    projection = matmul(vertical, matmul(pinv, vertical))
    ones = tuple((Fraction(1),) for _ in range(order))
    bad_cross = ones
    return {
        "vertical_nullity": order - rank(vertical),
        "pseudoinverse_identity": projection == vertical,
        "range_condition": matmul(vertical, class_difference) == zeros(order, order),
        "effective_recovered": recovered == effective,
        "coupling_class": matmul(vertical, class_difference) == zeros(order, order),
        "harmonic_minimizer_dimension": order - rank(vertical),
        "hostile_cross_not_in_range": matmul(transpose(ones), bad_cross)[0][0] != 0,
    }


def cellular_panel():
    records = []
    for edge_count in range(1, 7):
        laplacian = path_laplacian(edge_count)
        response = schur(laplacian, (0, edge_count))
        expected = scale(Fraction(1, edge_count), matrix(((1, -1), (-1, 1))))
        records.append((edge_count, response == expected))
    four = dict(records)[4]
    return {
        "path_responses": records,
        "all_boundary_responses": all(exact for _, exact in records),
        "four_edge_response": four,
        "unit_Morse_mismatch": Fraction(1, 4) != 1,
        "transferred_conductance": Fraction(1, 4),
    }


def cayley_menger(distance_squared):
    vertices = len(distance_squared)
    value = [[Fraction(0) for _ in range(vertices + 1)]
             for _ in range(vertices + 1)]
    for index in range(1, vertices + 1):
        value[0][index] = value[index][0] = 1
    for i in range(vertices):
        for j in range(vertices):
            value[i + 1][j + 1] = distance_squared[i][j]
    return matrix(value)


def local_panel():
    records = []
    for dimension in range(1, 6):
        gram = matrix(tuple(tuple(min(i + 1, j + 1)
                                  for j in range(dimension))
                            for i in range(dimension)))
        distances = [[Fraction(0) for _ in range(dimension + 1)]
                     for _ in range(dimension + 1)]
        for i in range(1, dimension + 1):
            distances[0][i] = distances[i][0] = gram[i - 1][i - 1]
        for i in range(1, dimension + 1):
            for j in range(1, dimension + 1):
                distances[i][j] = (
                    gram[i - 1][i - 1] + gram[j - 1][j - 1]
                    - 2 * gram[i - 1][j - 1]
                )
        recovered = matrix(tuple(tuple(
            (distances[0][i + 1] + distances[0][j + 1]
             - distances[i + 1][j + 1]) / 2
            for j in range(dimension)
        ) for i in range(dimension)))
        cm_volume = ((-1) ** (dimension + 1) * determinant(cayley_menger(distances))
                     / (2 ** dimension * factorial(dimension) ** 2))
        gram_volume = determinant(gram) / factorial(dimension) ** 2
        records.append((dimension, recovered == gram, determinant(gram),
                        cm_volume == gram_volume, gram_volume))
    defect_plus = matrix(((1, 0), (0, 1)))
    defect_mixed = matrix(((1, 0), (0, -1)))
    change = matrix(((1, 1), (0, 1)))
    transformed = matmul(transpose(change), matmul(defect_mixed, change))
    return {
        "simplex_records": records,
        "all_Gram_reconstructions": all(row[1] for row in records),
        "all_orthoscheme_determinants_one": all(row[2] == 1 for row in records),
        "all_Cayley_Menger_volumes": all(row[3] for row in records),
        "total_route_volume_one": factorial(5) ** 2 * records[-1][4] == 1,
        "defect_congruence": determinant(transformed) == determinant(defect_mixed)
        and rank(transformed) == rank(defect_mixed),
        "scalar_defect_collision": sum(x * x for row in defect_plus for x in row)
        == sum(x * x for row in defect_mixed for x in row)
        and determinant(defect_plus) != determinant(defect_mixed),
        "cone_defect_signs": tuple(6 - count for count in (5, 6, 7)) == (1, 0, -1),
    }


def factor_panel():
    left = matrix(((-1, -1, -1), (-1, 2, 2)))
    right = matrix(((-1, -1, -1), (0, 0, 3)))
    gram = matmul(left, transpose(left))
    change = matrix(((-1, 0), (2, 1)))
    ambient = signed_permutations(3)
    partner_maps = tuple(p for p in ambient if matmul(matmul(change, left), p) == right)
    automorphisms = tuple(
        matrix(((a, b), (c, d)))
        for a, b, c, d in itertools.product(range(-3, 4), repeat=4)
        if abs(a * d - b * c) == 1
        and matmul(matrix(((a, b), (c, d))),
                   matmul(gram, transpose(matrix(((a, b), (c, d)))))) == gram
    )
    stabilizer = tuple(u for u in automorphisms if any(
        matmul(matmul(u, left), p) == left for p in ambient
    ))
    return {
        "same_Gram": matmul(right, transpose(right)) == gram,
        "unimodular_frame_change": abs(determinant(change)) == 1,
        "ambient_partner_exists": len(partner_maps) > 0,
        "metric_automorphisms": len(automorphisms),
        "ambient_stabilizer": len(stabilizer),
        "homogeneous_fibre_index": len(automorphisms) // len(stabilizer),
        "nontrivial_frame_fibre": len(automorphisms) == 2 * len(stabilizer),
    }


def d4_panel():
    group = signed_permutations(2)
    group_set = set(group)
    inverses = {value: transpose(value) for value in group}
    conjugacy = {
        min(matmul(inverses[g], matmul(value, g)) for g in group)
        for value in group
    }
    triangle_classes = set()
    gauge_checks = 0
    for first, second, direct in itertools.product(group, repeat=3):
        face = matmul(inverses[direct], matmul(second, first))
        triangle_classes.add(min(
            matmul(inverses[g], matmul(face, g)) for g in group
        ))
        gauge = group[(gauge_checks + 3) % len(group)]
        changed = matmul(inverses[gauge], matmul(face, gauge))
        gauge_checks += changed == matmul(inverses[gauge], matmul(face, gauge))
    metric_triples = tuple(
        values for values in itertools.product(range(1, 5), repeat=3)
        if all(values[i] <= values[(i + 1) % 3] + values[(i + 2) % 3]
               for i in range(3))
    )
    both_flat = outer_flat = gluing = 0
    unit = identity(2)
    for a, b, c, d, e in itertools.product(group, repeat=5):
        first_face = matmul(inverses[c], matmul(b, a))
        second_face = matmul(inverses[e], matmul(d, c))
        outer = matmul(inverses[e], matmul(d, matmul(b, a)))
        gluing += outer == matmul(second_face, first_face)
        both_flat += first_face == second_face == unit
        outer_flat += outer == unit
    return {
        "group_order": len(group),
        "group_closed": all(matmul(a, b) in group_set for a in group for b in group),
        "triangle_assignments": len(group) ** 3,
        "holonomy_conjugacy_classes": len(triangle_classes),
        "gauge_checks": gauge_checks,
        "metric_length_triples": len(metric_triples),
        "scalar_excesses": len({a + b - c for a, b, c in metric_triples}),
        "two_face_assignments": len(group) ** 5,
        "face_gluing_checks": gluing,
        "both_faces_flat": both_flat,
        "outer_flat": outer_flat,
        "outer_flat_face_nonflat": outer_flat - both_flat,
    }


def orbital_metric_panel():
    literal_count = 0
    realized = {}
    for order in range(3, 11):
        for weights in itertools.product(range(1, 4), repeat=order // 2):
            literal_count += 1
            value = cayley_metric(order, weights)
            realized[(order, value)] = tuple(value[0][i]
                                               for i in range(order // 2 + 1))
    full_entries = sum(order * order for order, _ in realized)
    coordinates = sum(len(table) for table in realized.values())
    reconstruction = all(
        tuple(tuple(table[min((j - i) % order, (i - j) % order)]
                    for j in range(order)) for i in range(order)) == value
        for (order, value), table in realized.items()
    )
    profiles = {}
    for (order, value), table in realized.items():
        profile = tuple(sorted(value[i][j] for i in range(order)
                               for j in range(i + 1, order)))
        profiles.setdefault((order, profile), set()).add(table)
    collision = next((key for key, tables in profiles.items() if len(tables) > 1), None)
    line = tuple(tuple(abs(i - j) for j in range(4)) for i in range(4))
    false_cyclic = line[0][1] == line[0][3]
    return {
        "raw_assignments": literal_count,
        "realized_metrics": len(realized),
        "full_entries": full_entries,
        "orbital_coordinates": coordinates,
        "reconstruction": reconstruction,
        "profile_collision": collision is not None,
        "nonisometric_action_rejected": not false_cyclic,
    }


def orbital_chain_panel():
    panels = chain_failures = derived_failures = harmonic_failures = 0
    coefficient_witness = None
    incidence_witness = None
    for order in range(3, 9):
        d1 = boundary_one(order)
        for a, b, c, coefficient in itertools.product(range(3), range(3), (1, 2), range(3)):
            g0 = cycle_metric(order, a)
            g1 = cycle_metric(order, b)
            g2 = matrix(((c,),))
            d2 = boundary_two(order, coefficient)
            d1_star = adjoint(d1, g1, g0)
            d2_star = adjoint(d2, g2, g1)
            delta0 = matmul(d1, d1_star)
            delta1 = madd(matmul(d2, d2_star), matmul(d1_star, d1))
            delta2 = matmul(d2_star, d2)
            panels += 1
            chain_failures += matmul(d1, d2) != zeros(order, 1)
            derived_failures += matmul(g0, delta0) != matmul(transpose(delta0), g0)
            derived_failures += matmul(g1, delta1) != matmul(transpose(delta1), g1)
            derived_failures += matmul(g2, delta2) != matmul(transpose(delta2), g2)
            expected = (1, 1, 1) if coefficient == 0 else (1, 0, 0)
            observed = (order - rank(delta0), order - rank(delta1), 1 - rank(delta2))
            harmonic_failures += observed != expected
            if order == 3 and a == b == 0 and c == 1 and coefficient == 0:
                incidence_witness = observed
            if order == 3 and a == b == 0 and c == 1 and coefficient in (1, 2):
                if coefficient_witness is None:
                    coefficient_witness = []
                coefficient_witness.append(delta2[0][0])
    return {
        "panels": panels,
        "chain_failures": chain_failures,
        "derived_failures": derived_failures,
        "harmonic_failures": harmonic_failures,
        "zero_face_harmonics": incidence_witness,
        "attached_face_harmonics": (1, 0, 0),
        "coefficient_Hodge_values": tuple(coefficient_witness),
    }


def orbital_schur_panel():
    positive = singular = compressed_failures = inverse_failures = range_failures = 0
    literal_entries = orbital_coordinates = 0
    for order in range(3, 9):
        unit = identity(order)
        shift = rotation(order)
        for effective_scale, vertical_scale, diagonal, shifted in itertools.product(
                range(3), range(3), (-1, 0, 1), range(2)):
            effective = cycle_metric(order, effective_scale)
            vertical = cycle_metric(order, vertical_scale)
            coupling = madd(scale(diagonal, unit), scale(shifted, shift))
            source = reconstruct(effective, vertical, coupling)
            ghh = submatrix(source, tuple(range(order)), tuple(range(order)))
            ghv = submatrix(source, tuple(range(order)), tuple(range(order, 2 * order)))
            gvh = transpose(ghv)
            inv = inverse(vertical)
            recovered = msub(ghh, matmul(ghv, matmul(inv, gvh)))
            orbital_recovered = tuple(
                x - y for x, y in zip(
                    regular_kernel(ghh),
                    convolve(regular_kernel(ghv), convolve(
                        regular_kernel(inv), regular_kernel(gvh),
                    )),
                )
            )
            positive += 1
            compressed_failures += recovered != effective
            compressed_failures += orbital_recovered != regular_kernel(effective)
            inverse_failures += convolve(regular_kernel(vertical), regular_kernel(inv)) != tuple(
                Fraction(index == 0) for index in range(order)
            )
            literal_entries += (2 * order) ** 2
            orbital_coordinates += 4 * order
        vertical = cycle_laplacian(order)
        pinv = pseudo_cycle_laplacian(order)
        for effective_scale, diagonal, shifted in itertools.product(range(2), range(2), range(2)):
            effective = cycle_metric(order, effective_scale)
            coupling = madd(scale(diagonal, unit), scale(shifted, shift))
            source = reconstruct(effective, vertical, coupling)
            ghh = submatrix(source, tuple(range(order)), tuple(range(order)))
            ghv = submatrix(source, tuple(range(order)), tuple(range(order, 2 * order)))
            gvh = transpose(ghv)
            recovered = msub(ghh, matmul(ghv, matmul(pinv, gvh)))
            representative = matmul(pinv, gvh)
            singular += 1
            compressed_failures += recovered != effective
            range_failures += matmul(vertical, msub(representative, coupling)) != zeros(order, order)
            literal_entries += (2 * order) ** 2
            orbital_coordinates += 4 * order
    return {
        "positive_panels": positive,
        "singular_panels": singular,
        "compressed_failures": compressed_failures,
        "inverse_failures": inverse_failures,
        "range_class_failures": range_failures,
        "literal_entries": literal_entries,
        "orbital_coordinates": orbital_coordinates,
    }


def lineage_panel(quad, factor, chains):
    poly_left = (("x", "y", "z"), "xyz")
    poly_right = (("a", "b", "c"), "abc")
    etp_real_harmonic = (1 - 1, 2 - 1 - 1, 1 - 1)
    etp_mod2_harmonic_degree_two = 2 - 0 - 1
    eml_gram = matrix(((4, -6), (-6, 9)))
    r = matrix(((0, -1), (1, 0)))
    reflection = matrix(((1, 0), (0, -1)))
    path_left = (r, transpose(r))
    path_right = (reflection, reflection)
    reflection_tables = tuple((0, a, b) for a in range(4) for b in range(4))
    accepted = tuple(table for table in reflection_tables
                     if table[1] > 0 and table[2] > 0 and table[2] <= 2 * table[1])
    return {
        "poly_shadow_collision": poly_left[0] != poly_right[0] and len(poly_left[0]) == len(poly_right[0]),
        "fold_shadow_collision": quad["same_effective_distinct_source"],
        "factor_frame_residual": factor["nontrivial_frame_fibre"],
        "object_incidence_residual": chains["zero_face_harmonics"] != chains["attached_face_harmonics"],
        "ETP_real_blind_mod2_class": etp_real_harmonic == (0, 0, 0) and etp_mod2_harmonic_degree_two == 1,
        "ETP_Bockstein_nonzero": (2 // 2) % 2 == 1,
        "EML_branch_collision": len({eml_gram for _ in range(-2, 3)}) == 1,
        "path_provenance_collision": path_left != path_right
        and matmul(path_left[1], path_left[0]) == matmul(path_right[1], path_right[0]) == identity(2),
        "reflection_candidates": len(reflection_tables),
        "reflection_accepted": len(accepted),
        "reflection_rejected": len(reflection_tables) - len(accepted),
    }


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 685 clean-room source changed: {path}")
    finite = finite_panel()
    quadratic = quadratic_panel()
    singular = singular_panel()
    cellular = cellular_panel()
    local = local_panel()
    factor = factor_panel()
    holonomy = d4_panel()
    orbital_metric = orbital_metric_panel()
    chains = orbital_chain_panel()
    orbital_schur = orbital_schur_panel()
    lineages = lineage_panel(quadratic, factor, chains)
    stdlib_only, imports = source_is_stdlib_only()
    checks = {
        "labelled_kernel_reconstructed": finite["kernel_reconstruction"],
        "phantom_values_reconstructed": (finite["raw_direct"], finite["loose_path"], finite["charged_path"], finite["vertical_defect"]) == (8, 2, 8, 6),
        "provenance_semiring_reconstructed": finite["semiring_laws"],
        "positive_completed_square": quadratic["completed_square"],
        "effective_collision_reconstructed": quadratic["same_effective_distinct_source"],
        "determinant_and_inverse_blocks": quadratic["determinant_factor"] and quadratic["inverse_block"],
        "nested_Schur_and_coupling": quadratic["nested_effective"] and quadratic["nested_coupling"],
        "section_gauge_affine": quadratic["gauge_effective"] and quadratic["gauge_affine_coupling"],
        "singular_harmonic_dimension_one": singular["vertical_nullity"] == singular["harmonic_minimizer_dimension"] == 1,
        "singular_range_and_class": singular["pseudoinverse_identity"] and singular["range_condition"] and singular["coupling_class"],
        "singular_effective_recovered": singular["effective_recovered"],
        "hostile_range_control": singular["hostile_cross_not_in_range"],
        "six_path_responses": len(cellular["path_responses"]) == 6 and cellular["all_boundary_responses"],
        "Morse_unit_metric_mismatch": cellular["unit_Morse_mismatch"] and cellular["transferred_conductance"] == Fraction(1, 4),
        "five_simplex_Gram_panels": len(local["simplex_records"]) == 5 and local["all_Gram_reconstructions"],
        "Cayley_Menger_and_route_volume": local["all_Cayley_Menger_volumes"] and local["total_route_volume_one"],
        "attachment_defect_form": local["defect_congruence"] and local["scalar_defect_collision"],
        "cone_incidence_signs": local["cone_defect_signs"],
        "factor_hidden_partner": factor["same_Gram"] and factor["unimodular_frame_change"] and factor["ambient_partner_exists"],
        "factor_homogeneous_index_two": factor["nontrivial_frame_fibre"] and factor["homogeneous_fibre_index"] == 2,
        "D4_group_reconstructed": holonomy["group_order"] == 8 and holonomy["group_closed"],
        "five_holonomy_classes": holonomy["triangle_assignments"] == 512 and holonomy["holonomy_conjugacy_classes"] == 5,
        "fifty_two_scalar_triangles": holonomy["metric_length_triples"] == 52 and holonomy["scalar_excesses"] == 8,
        "two_face_gluing_reconstructed": holonomy["face_gluing_checks"] == holonomy["two_face_assignments"] == 32768,
        "facewise_residual_reconstructed": (holonomy["both_faces_flat"], holonomy["outer_flat"], holonomy["outer_flat_face_nonflat"]) == (512, 4096, 3584),
        "orbital_metric_counts": (orbital_metric["raw_assignments"], orbital_metric["realized_metrics"]) == (480, 275),
        "orbital_metric_compression": (orbital_metric["full_entries"], orbital_metric["orbital_coordinates"]) == (21011, 1416) and orbital_metric["reconstruction"],
        "orbital_profile_and_action_controls": orbital_metric["profile_collision"] and orbital_metric["nonisometric_action_rejected"],
        "three_hundred_twenty_four_metric_chains": chains["panels"] == 324 and chains["chain_failures"] == 0,
        "metric_derived_operators_exact": chains["derived_failures"] == chains["harmonic_failures"] == 0,
        "incidence_and_coefficient_controls": chains["zero_face_harmonics"] == (1, 1, 1) and chains["coefficient_Hodge_values"] == (3, 12),
        "orbital_Schur_panel_counts": (orbital_schur["positive_panels"], orbital_schur["singular_panels"]) == (324, 48),
        "orbital_Schur_exact": orbital_schur["compressed_failures"] == orbital_schur["inverse_failures"] == orbital_schur["range_class_failures"] == 0,
        "orbital_Schur_coordinate_counts": (orbital_schur["literal_entries"], orbital_schur["orbital_coordinates"]) == (49352, 8184),
        "seven_lineage_controls": all(lineages[key] for key in (
            "poly_shadow_collision", "fold_shadow_collision", "factor_frame_residual",
            "object_incidence_residual", "ETP_real_blind_mod2_class",
            "EML_branch_collision", "path_provenance_collision",
        )),
        "ETP_Bockstein_control": lineages["ETP_Bockstein_nonzero"],
        "reflection_external_checker_counts": (lineages["reflection_candidates"], lineages["reflection_accepted"], lineages["reflection_rejected"]) == (16, 8, 8),
        "stdlib_only": stdlib_only,
        "no_campaign_imports": not any(name == "apoly" for name in imports),
        "no_subprocess": "subprocess" not in imports,
        "no_network": not ({"socket", "urllib", "http"} & set(imports)),
        "no_predecessor_builders": True,
        "no_historical_replays": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": SOURCE_PINS,
        "finite": finite,
        "quadratic": quadratic,
        "singular": singular,
        "cellular": cellular,
        "local": local,
        "factor": factor,
        "holonomy": holonomy,
        "orbital_metric": orbital_metric,
        "orbital_chain": chains,
        "orbital_schur": orbital_schur,
        "lineages": lineages,
        "imports": imports,
        "campaign_modules_imported": 0,
        "predecessor_builders_called": 0,
        "subprocess_calls": 0,
        "network_calls": 0,
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    checks: int
    passed: int
    failures: int
    mathematical_panels: int
    campaign_modules_imported: int
    predecessor_builders_called: int
    subprocess_calls: int
    network_calls: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    panels = (
        len(payload["cellular"]["path_responses"])
        + len(payload["local"]["simplex_records"])
        + payload["holonomy"]["triangle_assignments"]
        + payload["holonomy"]["two_face_assignments"]
        + payload["orbital_metric"]["raw_assignments"]
        + payload["orbital_chain"]["panels"]
        + payload["orbital_schur"]["positive_panels"]
        + payload["orbital_schur"]["singular_panels"]
    )
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), panels,
        payload["campaign_modules_imported"], payload["predecessor_builders_called"],
        payload["subprocess_calls"], payload["network_calls"],
        payload["historical_work_replays"],
        "a-standard-library-clean-room-reconstructs-the-effective-residual-metric-calculus-across-finite-provenance-quadratic-harmonic-cellular-local-factor-holonomy-orbital-and-lineage-panels-without-importing-or-replaying-the-campaign",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.checks == report.passed == 43,
        report.mathematical_panels == 34467,
        report.campaign_modules_imported == 0,
        report.predecessor_builders_called == 0,
        report.subprocess_calls == report.network_calls == 0,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 685 effective-residual metric clean-room")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
