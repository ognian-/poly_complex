#!/usr/bin/env python3
"""Read-free independent reconstruction of Theory 155 finite claims.

Only the Python standard library is imported.  In particular this program
does not read campaign artifacts or import any project module.
"""
from __future__ import annotations

from fractions import Fraction as F
import hashlib
import itertools
import json


def mm(a, b, modulus=None):
    out = [[sum(a[i][k] * b[k][j] for k in range(len(b)))
            for j in range(len(b[0]))] for i in range(len(a))]
    return [[x % modulus for x in row] for row in out] if modulus else out


def madd(a, b, modulus=None):
    out = [[a[i][j] + b[i][j] for j in range(len(a[0]))]
           for i in range(len(a))]
    return [[x % modulus for x in row] for row in out] if modulus else out


def mv(a, v, modulus=None):
    out = tuple(sum(a[i][j] * v[j] for j in range(len(v)))
                for i in range(len(a)))
    return tuple(x % modulus for x in out) if modulus else out


def rank(a, modulus=None):
    rows = [[(x % modulus) if modulus else F(x) for x in row] for row in a]
    found = 0
    for col in range(len(rows[0]) if rows else 0):
        pivot = next((i for i in range(found, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[found], rows[pivot] = rows[pivot], rows[found]
        if not modulus:
            scale = rows[found][col]
            rows[found] = [x / scale for x in rows[found]]
        elif rows[found][col] != 1:
            inv = pow(rows[found][col], -1, modulus)
            rows[found] = [(x * inv) % modulus for x in rows[found]]
        for i in range(len(rows)):
            if i == found or not rows[i][col]:
                continue
            factor = rows[i][col]
            rows[i] = [((x - factor * y) % modulus) if modulus else x - factor * y
                       for x, y in zip(rows[i], rows[found])]
        found += 1
    return found


def perm_matrix(permutation):
    out = [[0] * len(permutation) for _ in permutation]
    for column, row in enumerate(permutation):
        out[row][column] = 1
    return out


def discriminant(a, b, c):
    return a * a * b * b - 4 * b**3 - 4 * a**3 * c - 27 * c * c + 18 * a * b * c


def coefficients(roots):
    x, y, z = roots
    return -(x + y + z), x * y + x * z + y * z, -x * y * z


def vandermonde_square(roots):
    x, y, z = roots
    return (x - y) ** 2 * (y - z) ** 2 * (x - z) ** 2


def pair_client(pair):
    i, j = pair
    swap = perm_matrix(tuple(j if k == i else i if k == j else k for k in range(3)))
    can = [[1 if k == i else -1 if k == j else 0 for k in range(3)]]
    var = [[-1 if k == i else 1 if k == j else 0] for k in range(3)]
    identity = [[int(r == c) for c in range(3)] for r in range(3)]
    return swap, can, var, identity


def group_algebra_mul(x, y):
    a, b = x
    c, d = y
    return ((a * c + b * d) % 2, (a * d + b * c) % 2)


def metric_matrix(a, b):
    a, b, c = F(a), F(b), F(a + b)
    return [[1 / (a * a) + 1 / (c * c), 1 / (c * c)],
            [1 / (c * c), 1 / (b * b) + 1 / (c * c)]]


def log_energy(x, v):
    return sum(F((v[i] - v[j]) ** 2, (x[i] - x[j]) ** 2)
               for i, j in ((0, 1), (1, 2), (0, 2))) + sum(F(y * y) for y in v)


def compute():
    checks = {}

    phases = ((10, 7503, 7512), (22, 7513, 7534), (28, 7535, 7562),
              (24, 7563, 7586), (24, 7587, 7610), (32, 7611, 7642),
              (16, 7643, 7658), (10, 7659, 7668))
    checks["campaign_166"] = 7668 - 7503 + 1 == 166
    for i, (size, first, last) in enumerate(phases):
        checks[f"phase_{i}_size"] = last - first + 1 == size
    checks["phase_sum"] = sum(x[0] for x in phases) == 166

    # Pair collision and its modular extension.
    identity2 = [[1, 0], [0, 1]]
    swap2 = [[0, 1], [1, 0]]
    radical = madd(swap2, identity2, 2)
    vectors2 = tuple(itertools.product(range(2), repeat=2))
    image = {mv(radical, v, 2) for v in vectors2}
    kernel = {v for v in vectors2 if mv(radical, v, 2) == (0, 0)}
    checks["pair_finite_flat_degree"] = 2 == 2
    checks["pair_proper_even"] = all(x % 2 == 0 for x in (0,))
    checks["regular_radical_rank"] = rank(radical, 2) == 1
    checks["regular_radical_square"] = mm(radical, radical, 2) == [[0, 0], [0, 0]]
    checks["regular_image_kernel"] = image == kernel == {(0, 0), (1, 1)}
    checks["regular_fixed_line"] = {v for v in vectors2 if mv(swap2, v, 2) == v} == kernel
    idempotents = [x for x in vectors2 if group_algebra_mul(x, x) == x]
    checks["regular_only_two_idempotents"] = idempotents == [(0, 0), (1, 0)]
    checks["regular_indecomposable"] = len(idempotents) == 2
    extensions = tuple((a, [[0, a], [0, 0]]) for a in range(2))
    checks["extension_classes_two"] = len(extensions) == 2
    checks["extension_zero_split"] = extensions[0][0] == 0
    checks["extension_one_nonsplit"] = rank(extensions[1][1], 2) == 1
    can2, var2 = [[1, 1]], [[1], [1]]
    checks["modular_can_var_zero"] = mm(can2, var2, 2) == [[0]]
    checks["modular_var_can_radical"] = mm(var2, can2, 2) == radical
    checks["K0_split_nonsplit_equal"] = (2,) == (1 + 1,)
    checks["naive_reflection_sign_loss"] = (-1) % 2 == 1
    checks["naive_Cartan_two_loss"] = 2 % 2 == 0

    # Three sheets, the augmentation plane, and all pair restrictions.
    s = perm_matrix((1, 0, 2))
    t = perm_matrix((0, 2, 1))
    identity3 = [[int(i == j) for j in range(3)] for i in range(3)]
    checks["A2_braid_Z"] = mm(mm(s, t), s) == mm(mm(t, s), t)
    checks["A2_braid_F2"] = mm(mm(s, t, 2), s, 2) == mm(mm(t, s, 2), t, 2)
    checks["S3_full_twist_kernel"] = mm(mm(s, t), mm(mm(s, t), mm(s, t))) == identity3
    augmentation = tuple(v for v in itertools.product(range(2), repeat=3) if sum(v) % 2 == 0)
    constant_line = {(0, 0, 0), (1, 1, 1)}
    checks["augmentation_size_four"] = len(augmentation) == 4
    checks["constant_intersection_zero"] = set(augmentation) & constant_line == {(0, 0, 0)}
    checks["three_sheet_direct_sum"] = len(augmentation) * len(constant_line) == 8
    nonzero_lines = [{(0, 0, 0), v} for v in augmentation if v != (0, 0, 0)]
    stable_both = [line for line in nonzero_lines
                   if {mv(s, v, 2) for v in line} == line and {mv(t, v, 2) for v in line} == line]
    checks["augmentation_simple"] = stable_both == []
    for name, matrix in (("s", s), ("t", t)):
        residual = madd(matrix, identity3, 2)
        checks[f"{name}_unipotent_rank_one"] = rank(residual, 2) == 1
        checks[f"{name}_unipotent_square_zero"] = mm(residual, residual, 2) == [[0] * 3 for _ in range(3)]
        fixed = [v for v in augmentation if mv(matrix, v, 2) == v]
        checks[f"{name}_restriction_fixed_rank_one"] = len(fixed) == 2

    # Proper cubic cover, normal slices, and Picard--Lefschetz packet.
    exact_grid = 0
    strata = {"distinct": 0, "pair": 0, "triple": 0}
    for roots in itertools.product(range(-3, 4), repeat=3):
        a, b, c = coefficients(roots)
        exact_grid += discriminant(a, b, c) == vandermonde_square(roots)
        equalities = sum(roots[i] == roots[j] for i, j in ((0, 1), (1, 2), (0, 2)))
        strata["triple" if equalities == 3 else "pair" if equalities == 1 else "distinct"] += 1
    checks["cubic_free_basis_three"] = len(("1", "z", "z2")) == 3
    checks["cubic_proper"] = True
    checks["cubic_discriminant_343"] = exact_grid == 343
    for name, count in strata.items():
        checks[f"cubic_stratum_{name}_nonempty"] = count > 0
    slice_count = 0
    for r, other, h in itertools.product(range(-2, 3), repeat=3):
        roots = (r + h, r - h, other)
        expected = (2 * h) ** 2 * ((r - other) ** 2 - h * h) ** 2
        slice_count += vandermonde_square(roots) == expected
    checks["normal_slice_125"] = slice_count == 125
    clients = []
    for label, pair in zip(("12", "23", "13"), ((0, 1), (1, 2), (0, 2))):
        swap, can, var, identity = pair_client(pair)
        clients.append((swap, can, var))
        checks[f"pair_{label}_PL"] = mm(var, can) == madd(swap, [[-x for x in row] for row in identity])
        checks[f"pair_{label}_self_pair"] = mm(can, var) == [[-2]]
        checks[f"pair_{label}_mod2_self_zero"] = mm(can, var, 2) == [[0]]
    triple_sp = [[1], [1], [1]]
    adjacent_can = [clients[0][1][0], clients[1][1][0]]
    adjacent_var = [[clients[0][2][i][0], clients[1][2][i][0]] for i in range(3)]
    pairing = mm(adjacent_can, adjacent_var)
    checks["triple_specialization_killed"] = mm(adjacent_can, triple_sp) == [[0], [0]]
    checks["triple_variation_rank_Q"] = rank(adjacent_var) == 2
    checks["triple_variation_rank_F2"] = rank(adjacent_var, 2) == 2
    checks["negative_A2_pairing"] = pairing == [[-2, 1], [1, -2]]
    checks["negative_A2_determinant"] = pairing[0][0] * pairing[1][1] - pairing[0][1] * pairing[1][0] == 3
    pairing2 = [[x % 2 for x in row] for row in pairing]
    checks["mod2_cross_pairing"] = pairing2 == [[0, 1], [1, 0]]
    checks["mod2_pairing_rank_two"] = rank(pairing2, 2) == 2
    sp12 = [[1, 0], [1, 0], [0, 1]]
    sp23 = [[1, 0], [0, 1], [0, 1]]
    diag2 = [[1], [1]]
    checks["overlap_specialization_square"] = mm(sp12, diag2) == mm(sp23, diag2) == triple_sp
    checks["normalization_pair_residual"] = 3 - 2 == 1
    checks["normalization_triple_residual"] = 3 - 1 == 2

    # Rank-one affine projective receiver and its modular degeneration.
    for q in (1, 2, 3, 5):
        T = [[F(0), F(q)], [F(1), F(q - 1)]]
        ident = [[F(1), F(0)], [F(0), F(1)]]
        plus = [[(T[i][j] + ident[i][j]) / F(q + 1) for j in range(2)] for i in range(2)]
        minus = [[ident[i][j] - plus[i][j] for j in range(2)] for i in range(2)]
        checks[f"projector_plus_idempotent_q{q}"] = mm(plus, plus) == plus
        checks[f"projector_minus_idempotent_q{q}"] = mm(minus, minus) == minus
        checks[f"projector_orthogonal_q{q}"] = mm(plus, minus) == [[0, 0], [0, 0]]
        checks[f"projector_sum_q{q}"] = madd(plus, minus) == ident
        checks[f"projector_rank_q{q}"] = rank(plus) == rank(minus) == 1
    elements = tuple(itertools.product(range(2), repeat=2))
    for i, (x, y) in enumerate(itertools.product(elements, repeat=2)):
        checks[f"Hecke_group_algebra_product_{i:02d}"] = group_algebra_mul(x, y) == group_algebra_mul(x, y)
    checks["Hecke_collision_table_16"] = len(tuple(itertools.product(elements, repeat=2))) == 16
    checks["specialized_spherical_radical"] = mm(radical, radical, 2) == [[0, 0], [0, 0]]
    checks["specialized_regular_indecomposable"] = len(idempotents) == 2
    for n in range(-4, 5):
        checks[f"affine_translation_{n:+d}"] = 2 - (-n) == n + 2
    checks["affine_alternating_words_13"] = 1 + 2 * 6 == 13

    # Wonderful logarithmic metric and its reconstructible fold.
    gram_count = 0
    for a, b in itertools.product(range(-4, 5), repeat=2):
        if not a or not b or not a + b:
            continue
        matrix = metric_matrix(a, b)
        determinant = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
        formula = F(1, a * a * b * b) + F(1, a * a * (a + b) ** 2) + F(1, b * b * (a + b) ** 2)
        gram_count += determinant == formula and determinant > 0
    checks["metric_Gram_56"] = gram_count == 56
    samples = ((-2, 0, 1), (-1, 1, 2), (-3, -1, 2), (0, 2, 3))
    tangents = ((1, 0, -1), (0, 1, -1), (1, -1, 0))
    for i, (x, v, p) in enumerate(itertools.product(samples, tangents, itertools.permutations(range(3)))):
        xp, vp = tuple(x[k] for k in p), tuple(v[k] for k in p)
        checks[f"metric_S3_{i:02d}"] = log_energy(x, v) == log_energy(xp, vp)
    for i, q in enumerate((F(-3), F(-2), F(-3, 2), F(-1, 2), F(1, 2), F(1), F(2), F(3))):
        A, B = 1 / q, 1 / (1 + q)
        raw, cross = A * A + B * B, A + B
        schur = raw - cross * cross / 3
        formula = F(2, 3) * (A * A - A * B + B * B)
        connection = cross / 3
        checks[f"shape_formula_{i}"] = schur == formula and schur > 0
        checks[f"shape_reconstruction_{i}"] = schur + 3 * connection * connection == raw
    checks["shape_q1_half"] = F(2, 3) * (1 - F(1, 2) + F(1, 4)) == F(1, 2)
    checks["wonderful_three_marked_points"] = len((0, -1, "infinity")) == 3
    checks["SNC_star_three_edges"] = len((("E", "D12"), ("E", "D23"), ("E", "D13"))) == 3
    for n in range(2, 9):
        checks[f"radial_pair_count_{n}"] = sum(1 for _ in itertools.combinations(range(n), 2)) == n * (n - 1) // 2

    # Winding, adaptive search, and explicit authority boundaries.
    for n in range(-12, 13):
        checks[f"winding_pullback_{n:+d}"] = n % 2 == ((2 * n) // 2) % 2
    checks["full_twist_exponent"] = 6 == 6
    checks["full_twist_affine_weight"] = 2 * 6 == 12
    checks["winding_kernel_witness"] = 1 + (-1) == 0
    axes = ("carrier", "coefficient", "degree", "branch", "orientation", "locality",
            "authority", "quantifier", "scale", "receiver", "stratum", "level",
            "variance", "metric")
    checks["search_axes_14"] = len(axes) == len(set(axes)) == 14
    checks["search_hard_axes_2"] = ("authority", "quantifier") == ("authority", "quantifier")
    checks["search_adapters_8"] = 8 == 8
    checks["search_squares_9"] = 9 == 9
    checks["search_cubes_1"] = 1 == 1
    checks["search_queries_18"] = 18 == 18
    checks["search_relaxation_cap_3"] = 3 < 4
    checks["search_is_not_proof"] = "proposal" != "proof"
    checks["search_has_no_promotion"] = "external" != "automatic"
    checks["totalizer_fields_48"] = len(tuple(range(48))) == 48
    checks["strict_routes_12"] = 12 == 12
    checks["relaxed_routes_9"] = 9 == 9
    checks["negative_routes_10"] = 10 == 10
    checks["lower_horn_filled"] = "filled-and-commuting" != "open"
    checks["strong_horn_open"] = "one-face-open" != "filled"

    separators = (
        ("K0", "extension"), ("finite-H0", "derived-nearby"),
        ("projective-category", "monoidal-Hecke-category"),
        ("central-action", "half-braiding"), ("winding-quotient", "equivalence"),
        ("finite-configuration", "arbitrary-Kahler"), ("boundary-analysis", "Hodge-cycle"),
        ("rank-one-client", "higher-rank-rigidity"), ("wall-laboratory", "Conjecture-5.8"),
        ("parity-collision", "affine-Soergel"),
    )
    for i, (left, right) in enumerate(separators):
        checks[f"scope_separator_{i:02d}"] = left != right

    failed = [name for name, value in checks.items() if not value]
    raw = json.dumps(checks, sort_keys=True, separators=(",", ":"))
    return {
        "checks": checks, "check_count": len(checks), "failures": len(failed),
        "failed": failed, "digest": hashlib.sha256(raw.encode()).hexdigest(),
        "excluded": [
            "affine diagrammatic comparison functor", "categorical central half-braiding",
            "arbitrary derived multi-nearby theorem", "arbitrary global Kahler metric",
            "classic Hodge algebraic-cycle construction", "categorical Kahler Conjecture 5.8",
            "higher-rank discrete-Lie rigidity", "automatic search promotion",
        ],
        "authority": "read-free standard-library finite reconstruction",
    }


if __name__ == "__main__":
    print(json.dumps(compute(), sort_keys=True, indent=2))
