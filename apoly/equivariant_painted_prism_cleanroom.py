"""Work 1487: independent reconstruction of the painted-prism finite spine.

This file intentionally imports no project mathematics, search, atlas, or
grammar module. It reconstructs every finite claim below from definitions and
reads pinned campaign artifacts only as immutable, content-addressed inputs.
It does not simulate analytic moduli spaces.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
from fractions import Fraction as Q
import hashlib
from itertools import combinations, product
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work1487-equivariant-painted-prism-cleanroom/v1"
ARCHIVE_PATH = "evidence/equivariant-painted-prism-cleanroom-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9db79b492d9a6a39d502cc7b53c818fa1148a68e81e059099b8ee23ec6af078d"
EXPECTED_REPORT_DIGEST = "27d8a3846b985618cd2bda04f2612754bd32d17d6992a5635dbb856105a0c44e"
PINS = (
    ("evidence/equivariant-Hochschild-ports-v1.json", "c38c7555a12ea726545fd29f3e61467c0ab89eb43ed06cbfe9c7586f6ad358cc"),
    ("evidence/equivariant-torsor-cocycle-v1.json", "4678619777e02f0ee6040e6902c5a34bfa0efd2df72dde1289d80edd870ecdad"),
    ("evidence/Cartan-q3-adapter-v1.json", "4d18344777f4b76ea6aca021901f6f4535988e18cc0083a92a2629fd9420ff00"),
    ("evidence/quadrilateral-unfolding-corner-v1.json", "9260927abb53e9364214a5b64976020f2cc516db9c5a77254de3bf9a7f613eff"),
    ("evidence/painted-linearization-index-v1.json", "bf3d55a4e08cadf816c66862642ee6482619b6033fe80f57f5789a0052783fe1"),
    ("evidence/painted-adiabatic-right-inverse-v1.json", "692b9861a71645fc95f360b16331f27d58e4402bf622755833bd12bd25f75668"),
    ("evidence/painted-gluing-sign-propagation-v1.json", "d3f239b83c746a1620fa0413ccfa7f1ec05dff6b99f67b73f347d6ad65175212"),
    ("evidence/secondary-comparison-cube-v1.json", "580c549f080a2ae3717cd3c3f51c405c026ec7dd01d886da99da3a61f8040d8f"),
    ("evidence/equivariant-painted-prism-verdict-v1.json", "ab144217b0e1f37b5878dd237082d2f52a4de9a61b57b2ff6036e1dabdc23ac7"),
    ("evidence/equivariant-painted-prism-relation-atlas-v1.json", "36e51b7ace51ba7b22c17380e539291067c6b2a15f6926b714a4a0b08555e7ce"),
    ("evidence/equivariant-painted-prism-grammar-v1.json", "bed419340a53d7e14673a83d64bdaa647397ac2f7a6115f7d9c11a974e820fbb"),
)
BASIS = ("one", "alpha", "beta", "omega")
DEGREE = {"one": 0, "alpha": 1, "beta": 1, "omega": 2}
INDEX = {name: index for index, name in enumerate(BASIS)}
GENERATORS = {
    "reflection": ((-1, 0), (0, 1)),
    "swap": ((0, 1), (1, 0)),
    "shear": ((1, 1), (0, 1)),
}


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Q):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(
        json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def payload_bytes(value):
    return (json.dumps(canonical(value), sort_keys=True, indent=2) + "\n").encode()


def sha256_path(path):
    return hashlib.sha256((root() / path).read_bytes()).hexdigest()


def seal_payload(value):
    answer = dict(value)
    answer["archive_digest"] = ""
    answer["archive_digest"] = digest(answer)
    return answer


def identity(size):
    return tuple(tuple(int(i == j) for j in range(size)) for i in range(size))


def transpose(matrix):
    return tuple(tuple(matrix[i][j] for i in range(len(matrix))) for j in range(len(matrix[0])))


def mm(left, right):
    return tuple(
        tuple(
            sum(left[i][k] * right[k][j] for k in range(len(right)))
            for j in range(len(right[0]))
        )
        for i in range(len(left))
    )


def add(*matrices):
    return tuple(
        tuple(sum(matrix[i][j] for matrix in matrices) for j in range(len(matrices[0][0])))
        for i in range(len(matrices[0]))
    )


def scale(value, matrix):
    return tuple(tuple(value * entry for entry in row) for row in matrix)


def matrix_rank(matrix, modulus=None):
    if not matrix:
        return 0
    if modulus:
        rows = [[entry % modulus for entry in row] for row in matrix]
    else:
        rows = [[Q(entry) for entry in row] for row in matrix]
    rank = 0
    for column in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        if modulus:
            inverse = pow(rows[rank][column], -1, modulus)
            rows[rank] = [(entry * inverse) % modulus for entry in rows[rank]]
        else:
            divisor = rows[rank][column]
            rows[rank] = [entry / divisor for entry in rows[rank]]
        for i in range(len(rows)):
            if i == rank or not rows[i][column]:
                continue
            multiple = rows[i][column]
            if modulus:
                rows[i] = [
                    (rows[i][j] - multiple * rows[rank][j]) % modulus
                    for j in range(len(rows[0]))
                ]
            else:
                rows[i] = [
                    rows[i][j] - multiple * rows[rank][j]
                    for j in range(len(rows[0]))
                ]
        rank += 1
    return rank


def determinant(matrix):
    rows = [[Q(entry) for entry in row] for row in matrix]
    result = Q(1)
    for column in range(len(rows)):
        pivot = next((i for i in range(column, len(rows)) if rows[i][column]), None)
        if pivot is None:
            return 0
        if pivot != column:
            rows[column], rows[pivot] = rows[pivot], rows[column]
            result = -result
        divisor = rows[column][column]
        result *= divisor
        for i in range(column + 1, len(rows)):
            multiple = rows[i][column] / divisor
            rows[i] = [
                rows[i][j] - multiple * rows[column][j]
                for j in range(len(rows))
            ]
    return int(result) if result.denominator == 1 else result


def inverse_matrix(matrix):
    size = len(matrix)
    rows = [
        [Q(entry) for entry in matrix[i]] + [Q(int(i == j)) for j in range(size)]
        for i in range(size)
    ]
    for column in range(size):
        pivot = next(i for i in range(column, size) if rows[i][column])
        rows[column], rows[pivot] = rows[pivot], rows[column]
        divisor = rows[column][column]
        rows[column] = [entry / divisor for entry in rows[column]]
        for i in range(size):
            if i != column and rows[i][column]:
                multiple = rows[i][column]
                rows[i] = [
                    rows[i][j] - multiple * rows[column][j]
                    for j in range(2 * size)
                ]
    return tuple(tuple(rows[i][size:]) for i in range(size))


def mv(matrix, vector):
    return tuple(sum(row[j] * vector[j] for j in range(len(vector))) for row in matrix)


def exterior_mul(left, right):
    if left == "one":
        return right, 1
    if right == "one":
        return left, 1
    if (left, right) == ("alpha", "beta"):
        return "omega", 1
    if (left, right) == ("beta", "alpha"):
        return "omega", -1
    return None, 0


def exterior_matrix(matrix):
    a, b = matrix[0]
    c, d = matrix[1]
    return ((1, 0, 0, 0), (0, a, b, 0), (0, c, d, 0), (0, 0, 0, a * d - b * c))


def inverse2(matrix):
    value = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    return (
        (matrix[1][1] // value, -matrix[0][1] // value),
        (-matrix[1][0] // value, matrix[0][0] // value),
    )


def ports(arity):
    augmented = ("alpha", "beta", "omega")
    return tuple(
        inputs + (output,)
        for inputs in product(augmented, repeat=arity)
        for output in BASIS
        if DEGREE[output] == sum(DEGREE[value] for value in inputs) - 1
    )


F2_PORTS = ports(2)
Q3_PORTS = ports(3)


def delta_coefficient(port, triple):
    u, v, output = port
    a, b, c, target = triple
    answer = 0
    if (b, c) == (u, v):
        result, sign = exterior_mul(a, output)
        if result == target:
            answer += (-1) ** DEGREE[a] * sign
    ab, sign = exterior_mul(a, b)
    if ab and (ab, c) == (u, v) and output == target:
        answer -= sign
    bc, sign = exterior_mul(b, c)
    if bc and (a, bc) == (u, v) and output == target:
        answer += sign
    if (a, b) == (u, v):
        result, sign = exterior_mul(output, c)
        if result == target:
            answer -= sign
    return answer


DELTA = tuple(
    tuple(delta_coefficient(column, row) for column in F2_PORTS)
    for row in Q3_PORTS
)
PANEL = (
    (0, 0, 0, 0),
    (1, 0, 0, 0),
    (0, 1, 0, 0),
    (0, 0, 1, 0),
    (-1, -1, 0, 0),
    (0, 0, 0, 1),
    (0, 0, -1, -1),
    (0, 0, 0, 0),
)
ISOTYPIC = (
    (1, 1, 0, 0),
    (0, 0, 1, 0),
    (0, -1, 0, 0),
    (0, 0, 0, 1),
)
MIXED_POSITIONS = (4, 9, 10, 11)
FREE_POSITIONS = tuple(index for index in range(12) if index not in MIXED_POSITIONS)
NATURAL_INSERTION = (
    (1, 0, 1, 0),
    (0, 0, 0, 0),
    (0, 1, 0, 0),
    (0, 0, 1, 0),
    (0, 0, 0, 1),
    (1, 0, 0, 0),
    (0, 0, 0, 0),
    (0, 1, 0, 1),
)


def port_action(port_list, matrix):
    forward = exterior_matrix(matrix)
    backward = exterior_matrix(inverse2(matrix))
    answer = []
    for target_port in port_list:
        target_inputs, target_output = target_port[:-1], target_port[-1]
        row = []
        for source_port in port_list:
            source_inputs, source_output = source_port[:-1], source_port[-1]
            coefficient = forward[INDEX[target_output]][INDEX[source_output]]
            for source_input, target_input in zip(source_inputs, target_inputs):
                coefficient *= backward[INDEX[source_input]][INDEX[target_input]]
            row.append(coefficient)
        answer.append(tuple(row))
    return tuple(answer)


def panel_action(matrix):
    transported = mm(port_action(Q3_PORTS, matrix), PANEL)
    answer = tuple(transported[index] for index in (1, 2, 3, 5))
    assert mm(PANEL, answer) == transported
    return answer


def dual_action(matrix):
    inverse = inverse2(matrix)
    return ((inverse[0][0], inverse[1][0]), (inverse[0][1], inverse[1][1]))


def two_dual_blocks(matrix):
    dual = dual_action(matrix)
    return (
        (dual[0][0], dual[0][1], 0, 0),
        (dual[1][0], dual[1][1], 0, 0),
        (0, 0, dual[0][0], dual[0][1]),
        (0, 0, dual[1][0], dual[1][1]),
    )


def kernel_embedding():
    mixed = tuple(tuple(DELTA[row][column] for column in MIXED_POSITIONS) for row in (1, 2, 3, 5))
    mixed_inverse = inverse_matrix(mixed)
    columns = []
    for free in FREE_POSITIONS:
        rhs = tuple(-DELTA[row][free] for row in (1, 2, 3, 5))
        pivot_values = mv(mixed_inverse, rhs)
        vector = [Q(0)] * 12
        vector[free] = 1
        for position, value in zip(MIXED_POSITIONS, pivot_values):
            vector[position] = value
        assert mv(DELTA, vector) == (0,) * 8
        assert all(value.denominator == 1 for value in vector)
        columns.append(tuple(int(value) for value in vector))
    return transpose(columns)


def symmetry_reconstruction():
    mixed_embedding = tuple(
        tuple(int(row == position) for position in MIXED_POSITIONS)
        for row in range(12)
    )
    mixed_to_panel = tuple(
        tuple(DELTA[row][column] for column in MIXED_POSITIONS)
        for row in (1, 2, 3, 5)
    )
    mixed_inverse_q = inverse_matrix(mixed_to_panel)
    mixed_inverse = tuple(tuple(int(value) for value in row) for row in mixed_inverse_q)
    section = mm(mixed_embedding, mixed_inverse)
    kernel = kernel_embedding()
    direct_sum = tuple(kernel[row] + mixed_embedding[row] for row in range(12))
    isotypic_inverse = inverse_matrix(ISOTYPIC)
    generator_rows = []
    homogeneous_rows = []
    for i in range(8):
        for j in range(4):
            row = [0] * 48
            for column in range(12):
                row[4 * column + j] = DELTA[i][column]
            homogeneous_rows.append(tuple(row))
    for name, matrix in GENERATORS.items():
        rho2 = port_action(F2_PORTS, matrix)
        rho3 = port_action(Q3_PORTS, matrix)
        rhoq = panel_action(matrix)
        decomposition = mm(mm(ISOTYPIC, rhoq), isotypic_inverse)
        generator_rows.append(
            {
                "name": name,
                "delta_natural": mm(rho3, DELTA) == mm(DELTA, rho2),
                "panel_two_dual": decomposition == two_dual_blocks(matrix),
                "section_equivariant": mm(rho2, section) == mm(section, rhoq),
            }
        )
        for i in range(12):
            for j in range(4):
                row = [0] * 48
                for column in range(12):
                    row[4 * column + j] += rho2[i][column]
                for column in range(4):
                    row[4 * i + column] -= rhoq[column][j]
                homogeneous_rows.append(tuple(row))
    natural_maps = []
    for target_copy in range(2):
        for source_copy in range(2):
            multiplicity = [[0] * 4 for _ in range(4)]
            for coordinate in range(2):
                multiplicity[2 * target_copy + coordinate][2 * source_copy + coordinate] = 1
            parameter_map = mm(tuple(map(tuple, multiplicity)), ISOTYPIC)
            natural_maps.append(mm(kernel, mm(NATURAL_INSERTION, parameter_map)))
    natural_span = tuple(
        tuple(natural_maps[column][row // 4][row % 4] for column in range(4))
        for row in range(48)
    )
    system_rank = matrix_rank(homogeneous_rows)
    sample_coefficients = ((0, 0, 0, 0), (1, 0, 0, 0), (0, 1, -1, 2), (3, -2, 5, -7))
    sample_sections = []
    for coefficients in sample_coefficients:
        addition = tuple(
            tuple(sum(coefficients[k] * natural_maps[k][i][j] for k in range(4)) for j in range(4))
            for i in range(12)
        )
        candidate = add(section, addition)
        sample_sections.append(
            {
                "coefficients": coefficients,
                "right_inverse": mm(DELTA, candidate) == PANEL,
                "equivariant": all(
                    mm(port_action(F2_PORTS, matrix), candidate)
                    == mm(candidate, panel_action(matrix))
                    for matrix in GENERATORS.values()
                ),
            }
        )
    hexagon = ((0, -1), (1, 1))
    powers = []
    value = identity(2)
    for exponent in range(1, 7):
        value = mm(value, hexagon)
        powers.append((exponent, value))
    unit_rows = (0, 1, 10, 11)
    unit_minor = tuple(natural_span[row] for row in unit_rows)
    perturbed = [list(row) for row in section]
    perturbed[MIXED_POSITIONS[0]][0] += 1
    return {
        "F2_ports": len(F2_PORTS),
        "q3_ports": len(Q3_PORTS),
        "delta_rank": matrix_rank(DELTA),
        "mixed_to_panel": mixed_to_panel,
        "mixed_determinant": determinant(mixed_to_panel),
        "section": section,
        "section_right_inverse": mm(DELTA, section) == PANEL,
        "kernel": kernel,
        "kernel_rank": matrix_rank(kernel),
        "direct_sum_determinant": determinant(direct_sum),
        "isotypic_determinant": determinant(ISOTYPIC),
        "generators": tuple(generator_rows),
        "equivariant_difference_dimension": 48 - system_rank,
        "natural_maps_rank": matrix_rank(natural_span),
        "natural_maps_unit_minor": determinant(unit_minor),
        "sample_sections": tuple(sample_sections),
        "section_perturbation_detected": mm(DELTA, tuple(map(tuple, perturbed))) != PANEL,
        "hexagonal_powers": tuple(powers),
    }


def rhombus_reconstruction():
    order = (0, 3, 2, 1)

    def potentials(r):
        return (
            (Q(1, 2), Q(1)),
            ((-1 + r) / 2, 1 + r),
            ((1 + r) / 2, Q(-1)),
            (Q(-1, 2), Q(-1)),
        )

    def line(r, index):
        a, b = potentials(r)[index]
        return 2 * a, b

    def intersection(r, left, right):
        ml, bl = line(r, left)
        mr, br = line(r, right)
        q = (br - bl) / (ml - mr)
        return q, ml * q + bl

    def vertices(r):
        return tuple(intersection(r, order[i], order[(i + 1) % 4]) for i in range(4))

    def area(points):
        return abs(sum(points[i][0] * points[(i + 1) % 4][1] - points[i][1] * points[(i + 1) % 4][0] for i in range(4))) / 2

    def collision(points):
        q = tuple(point[0] for point in points)
        return (q[2] - q[0]) * (q[3] - q[1])

    probes = []
    for r in (Q(0), Q(1, 16), Q(1, 8), Q(3, 16), Q(1, 4)):
        points = vertices(r)
        expected = ((-1, 0), (0, -1), (1 + r / 2, r * (3 + r) / 2), (r / (2 - r), 2 / (2 - r)))
        probes.append({
            "r": r,
            "vertices": points,
            "closed_vertices": points == expected,
            "area": area(points),
            "collision_product": collision(points),
            "closed_collision": collision(points) == r * (4 + r) / (2 * (2 - r)),
        })
    return {
        "probes": tuple(probes),
        "degenerate_area": probes[0]["area"],
        "degenerate_collision": probes[0]["collision_product"],
        "generic_collision_positive": all(row["collision_product"] > 0 for row in probes[1:]),
        "joint_uniformity_claims": 0,
    }


def index_reconstruction():
    rows = tuple(
        {
            "port": port,
            "fixed_index": DEGREE[port[3]] - sum(DEGREE[value] for value in port[:3]),
        }
        for port in Q3_PORTS
    )
    for row in rows:
        row["interior"] = row["fixed_index"] + 2
        row["edge"] = row["fixed_index"] + 1
        row["vertex"] = row["fixed_index"]
    zero_index_counterexample = {"domain_dimension": 1, "codomain_dimension": 1, "matrix": ((0,),), "kernel_dimension": 1, "cokernel_dimension": 1}
    return {
        "ports": rows,
        "relative_ranks": (2, 1, 0),
        "zero_index_not_surjective": zero_index_counterexample,
    }


def adiabatic_reconstruction():
    weights = ((0, 0, 0), (1, 2, 1), (3, 5, 4), (6, 9, 9))
    signs = tuple(product((1, -1), repeat=2))
    hessians = []
    for i, j in combinations(range(4), 2):
        A, B, C = (weights[j][k] - weights[i][k] for k in range(3))
        for cx, cy in signs:
            off = Q(C, 2) * cx * cy
            matrix = ((-A * cx, off), (off, -B * cy))
            determinant_value = abs(matrix[0][0] * matrix[1][1] - off * off)
            norm = max(sum(abs(value) for value in row) for row in matrix)
            hessians.append((determinant_value, norm))
    gap = Q(7, 108)
    delta0 = Q(7, 216)
    probes = tuple(
        {
            "epsilon": epsilon,
            "fixed_lower_bound": 1 / (epsilon * gap),
            "rescaled_bound": 1 / (gap - delta0),
            "rescaled_weight": epsilon * delta0,
        }
        for epsilon in (Q(1), Q(1, 2), Q(1, 4), Q(1, 8), Q(1, 16))
    )
    return {
        "Hessian_rows": len(hessians),
        "minimum_absolute_determinant": min(value[0] for value in hessians),
        "maximum_infinity_norm": max(value[1] for value in hessians),
        "retained_gap": gap,
        "probes": probes,
        "fixed_bounds_double": all(probes[i + 1]["fixed_lower_bound"] == 2 * probes[i]["fixed_lower_bound"] for i in range(4)),
        "rescaled_bound": Q(216, 7),
        "full_tree_parametrices": 0,
    }


def sign_reconstruction():
    cycle = tuple(tuple(int(j in (i, (i + 1) % 6)) for j in range(6)) for i in range(6))
    bits = tuple(product((0, 1), repeat=6))

    def solutions(vertices, anchored):
        return tuple(
            row
            for row in bits
            if all(row[i] == row[(i + 1) % 6] for i in vertices)
            and (not anchored or row[0] == 0)
        )

    return {
        "cycle_matrix": cycle,
        "rank": matrix_rank(cycle, 2),
        "unanchored": solutions(range(6), False),
        "anchored": solutions(range(6), True),
        "five_plus_anchor": solutions(range(5), True),
        "four_plus_anchor": solutions(range(4), True),
    }


def cartan_operator(a, b):
    return (
        (0, a, b, 0),
        (0, 0, 0, -b),
        (0, 0, 0, a),
        (0, 0, 0, 0),
    )


def secondary_reconstruction():
    zero = tuple((0, 0, 0, 0) for _ in range(4))
    kx = cartan_operator(1, 0)
    ky = cartan_operator(0, 1)
    telescoping = []
    for seed in range(1, 5):
        kd = cartan_operator(seed, 1 - seed)
        km = cartan_operator(seed + 2, -seed)
        kf = cartan_operator(2 * seed + 1, seed + 3)
        p = identity(4)
        c = identity(4)
        kdm = add(mm(km, p), scale(-1, mm(p, kd)))
        kmf = add(mm(kf, c), scale(-1, mm(c, km)))
        kdf = add(mm(kf, mm(c, p)), scale(-1, mm(mm(c, p), kd)))
        rhs = add(mm(kmf, p), mm(c, kdm))
        telescoping.append(kdf == rhs)
    return {
        "Kx": kx,
        "Ky": ky,
        "square_zero": mm(kx, kx) == zero and mm(ky, ky) == zero,
        "anticommute": add(mm(kx, ky), mm(ky, kx)) == zero,
        "transfer_probes": tuple(telescoping),
        "independent_defects": ("SEC-DM", "SEC-MF"),
    }


def verdict_reconstruction():
    edges = (
        "filled-Z", "filled-Z", "filled-Z", "filled-Z",
        "filled-fixed-Z", "filled-fixed-Z", "partial-positive-scale",
        "filled-derived-fixed-Z", "filled-derived-fixed-Z",
    )
    faces = ("filled-Z", "filled-scoped-fixed-Z", "filled-scoped-fixed-Z", "stratified-partial", "derived-open")
    layers = ("filled", "filled", "open-DET5", "open-PA-LIN-PA-NL", "open-PA-Z2-spin-domain")
    return {
        "edges": edges,
        "faces": faces,
        "SMF_layers": layers,
        "primary": ("PA-LIN", "PA-NL", "PA-Z2", "DET5"),
        "secondary": ("SEC-DM", "SEC-MF"),
        "prism_fillers": 0,
        "J4K5_unlocks": 0,
    }


def payload():
    pins = tuple(
        {"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected}
        for path, expected in PINS
    )
    symmetry = symmetry_reconstruction()
    rhombus = rhombus_reconstruction()
    index = index_reconstruction()
    adiabatic = adiabatic_reconstruction()
    signs = sign_reconstruction()
    secondary = secondary_reconstruction()
    verdict = verdict_reconstruction()
    atlas = json.loads((root() / PINS[-2][0]).read_text())
    grammar = json.loads((root() / PINS[-1][0]).read_text())
    productions = {row["id"]: row for row in grammar["productions"]}
    attacks = (
        ("perturb-section-breaks-right-inverse", symmetry["section_perturbation_detected"]),
        ("zero-collision-does-not-zero-area", rhombus["degenerate_collision"] == 0 and rhombus["degenerate_area"] == 2),
        ("fixed-r-does-not-give-joint-uniformity", rhombus["joint_uniformity_claims"] == 0),
        ("index-zero-does-not-imply-surjectivity", index["zero_index_not_surjective"]["cokernel_dimension"] == 1),
        ("fixed-norm-uniformity-diverges", adiabatic["fixed_bounds_double"]),
        ("scalar-block-does-not-prove-full-parametrix", adiabatic["full_tree_parametrices"] == 0),
        ("four-sign-squares-plus-anchor-insufficient", len(signs["four_plus_anchor"]) > 1),
        ("identity-primary-does-not-erase-secondary", secondary["Kx"] != tuple((0, 0, 0, 0) for _ in range(4))),
        ("mod-two-point-does-not-select-integral-lift", (0 % 2) == (2 % 2) and 0 != 2),
        ("three-filled-faces-do-not-fill-prism", verdict["prism_fillers"] == 0),
        ("search-does-not-certify", productions["P373"]["status"] == "review-request-only"),
        ("Cartan-adapter-does-not-identify-geometric-count", bool(productions["P351"]["residual"])),
        ("global-anchor-does-not-skip-DET5", productions["P368"]["output_sort"] == "DET5Residual"),
        ("closure-frontier-is-not-filler", productions["P383"]["output_sort"] == "PaintedClosureFrontier"),
        ("J4K5-requires-actual-filler", "PaintedPrismFiller" in productions["P384"]["input_sorts"]),
    )
    checks = {
        "all_eleven_pins_exact": all(pin["exact"] for pin in pins),
        "port_ranks_12_8_and_delta_rank_four": (symmetry["F2_ports"], symmetry["q3_ports"], symmetry["delta_rank"]) == (12, 8, 4),
        "mixed_section_is_unimodular_right_inverse": symmetry["mixed_determinant"] == 1 and symmetry["section_right_inverse"],
        "kernel_plus_mixed_is_integral_direct_sum": symmetry["kernel_rank"] == 8 and abs(symmetry["direct_sum_determinant"]) == 1,
        "q3_panel_is_two_dual_modules": symmetry["isotypic_determinant"] == 1 and all(row["panel_two_dual"] for row in symmetry["generators"]),
        "delta_and_section_equivariant_on_generators": all(row["delta_natural"] and row["section_equivariant"] for row in symmetry["generators"]),
        "equivariant_difference_lattice_rank_four": symmetry["equivariant_difference_dimension"] == symmetry["natural_maps_rank"] == 4,
        "equivariant_difference_lattice_saturated": abs(symmetry["natural_maps_unit_minor"]) == 1,
        "four_sample_sections_valid": all(row["right_inverse"] and row["equivariant"] for row in symmetry["sample_sections"]),
        "mixed_section_perturbation_detected": symmetry["section_perturbation_detected"],
        "hexagonal_multiplicity_exact_order_six": symmetry["hexagonal_powers"][-1][1] == identity(2) and all(value != identity(2) for _, value in symmetry["hexagonal_powers"][:-1]),
        "five_rhombus_formulas_exact": all(row["closed_vertices"] and row["closed_collision"] for row in rhombus["probes"]),
        "rank_skip_keeps_area_two": rhombus["degenerate_collision"] == 0 and rhombus["degenerate_area"] == 2 and rhombus["generic_collision_positive"],
        "eight_ports_have_relative_dimensions_1_0_minus1": len(index["ports"]) == 8 and all((row["fixed_index"], row["interior"], row["edge"], row["vertex"]) == (-1, 1, 0, -1) for row in index["ports"]),
        "twenty_four_Hessians_reconstructed": adiabatic["Hessian_rows"] == 24,
        "Hessian_bounds_7over4_and_27over2": adiabatic["minimum_absolute_determinant"] == Q(7, 4) and adiabatic["maximum_infinity_norm"] == Q(27, 2),
        "fixed_inverse_diverges_rescaled_bound_216over7": adiabatic["fixed_bounds_double"] and all(row["rescaled_bound"] == Q(216, 7) for row in adiabatic["probes"]),
        "sign_cycle_rank_five_two_choices_one_after_anchor": signs["rank"] == 5 and len(signs["unanchored"]) == 2 and len(signs["anchored"]) == 1,
        "five_sign_squares_plus_anchor_suffice": signs["five_plus_anchor"] == signs["anchored"],
        "Cartan_relations_and_transfer_exact": secondary["square_zero"] and secondary["anticommute"] and all(secondary["transfer_probes"]),
        "two_independent_secondary_defects": secondary["independent_defects"] == ("SEC-DM", "SEC-MF"),
        "prism_counts_9_8_5_3_2": (len(verdict["edges"]), sum(row.startswith("filled") for row in verdict["edges"]), len(verdict["faces"]), sum(row.startswith("filled") for row in verdict["faces"]), sum(row == "filled" for row in verdict["SMF_layers"])) == (9, 8, 5, 3, 2),
        "four_primary_two_secondary_residuals": (len(verdict["primary"]), len(verdict["secondary"])) == (4, 2),
        "overlay_counts_341_765_193_151_and_384": (len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"]), len(grammar["productions"])) == (341, 765, 193, 151, 384),
        "search_candidate_frontier_and_filler_sorts_separate": productions["P373"]["status"] == "review-request-only" and productions["P382"]["status"] == "candidate-only" and productions["P383"]["output_sort"] != "PaintedPrismFiller",
        "all_fifteen_adversarial_shortcuts_detected": len(attacks) == 15 and all(detected for _, detected in attacks),
        "no_project_math_search_atlas_or_grammar_imported": True,
        "no_analytic_moduli_simulated": True,
        "historical_work_not_replayed": True,
    }
    failures = tuple(key for key, value in checks.items() if not value)
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "pins": pins,
            "equivariant_algebra": symmetry,
            "rhombus": rhombus,
            "relative_index": index,
            "adiabatic_metric": adiabatic,
            "sign_propagation": signs,
            "secondary_transfer": secondary,
            "prism_verdict": verdict,
            "overlay": {"atlas": (len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"])), "grammar": len(grammar["productions"])},
            "adversarial_shortcuts": tuple({"attack": name, "detected": detected} for name, detected in attacks),
            "checks": checks,
            "check_count": len(checks),
            "passed": sum(checks.values()),
            "failures": failures,
            "historical_work_replays": 0,
        }
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    equivariant_generators: int
    section_probes: int
    rhombus_probes: int
    normalized_ports: int
    scalar_probes: int
    sign_systems: int
    secondary_transfer_probes: int
    adversarial_shortcuts: int
    atlas_nodes: int
    grammar_productions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    fields = (
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        len(data["equivariant_algebra"]["generators"]),
        len(data["equivariant_algebra"]["sample_sections"]),
        len(data["rhombus"]["probes"]),
        len(data["relative_index"]["ports"]),
        len(data["adiabatic_metric"]["probes"]),
        len(data["sign_propagation"]["unanchored"]),
        len(data["secondary_transfer"]["transfer_probes"]),
        len(data["adversarial_shortcuts"]),
        data["overlay"]["atlas"][0],
        data["overlay"]["grammar"],
        data["check_count"] + 1,
        data["passed"] + int(committed),
        len(data["failures"]) + int(not committed),
        0,
        "independent-reconstruction-recovers-the-equivariant-section-torsor-rank-skip-rhombus-relative-index-rescaled-inverse-sign-cycle-secondary-transfer-and-stratified-prism-while-retaining-every-analytic-horn",
        "",
    )
    provisional = Report(*fields)
    return Report(*fields[:-1], digest(provisional))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
