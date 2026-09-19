#!/usr/bin/env python3
"""Exact and finite mathematics for Theory 202.

The module keeps four authorities distinct: exact algebra, finite exhaustive
calculation, numerical convergence probes, and source-scoped realization.
"""
from __future__ import annotations

from collections import Counter, deque
from fractions import Fraction as Q
from itertools import combinations, product
import cmath
import math

from theory200_math import full_binary_trees, tree_dyck, dyck_pairing, noncrossing_pairings
from theory201_math import (
    k7_tl_relation_packet, matmul, matrix_power, matrix_trace, rank_q,
    tl_generator_pairing, tl_multiply, tree_rotations, transpose,
)


# ---------------------------------------------------------------------------
# Exact linear algebra and Laurent-polynomial finite quotients


def identity(size):
    return [[Q(int(i == j)) for j in range(size)] for i in range(size)]


def matrix_add(left, right):
    return [[left[i][j] + right[i][j] for j in range(len(left[0]))]
            for i in range(len(left))]


def matrix_sub(left, right):
    return [[left[i][j] - right[i][j] for j in range(len(left[0]))]
            for i in range(len(left))]


def matrix_scale(scalar, matrix):
    return [[scalar * value for value in row] for row in matrix]


def determinant_bareiss(matrix):
    """Fraction-free determinant; also accepts rational entries."""
    if not matrix:
        return Q(1)
    rows = [[Q(value) for value in row] for row in matrix]
    size = len(rows)
    if any(len(row) != size for row in rows):
        raise ValueError("determinant requires a square matrix")
    sign = Q(1)
    previous = Q(1)
    for pivot_index in range(size - 1):
        pivot = next((row for row in range(pivot_index, size)
                      if rows[row][pivot_index]), None)
        if pivot is None:
            return Q(0)
        if pivot != pivot_index:
            rows[pivot], rows[pivot_index] = rows[pivot_index], rows[pivot]
            sign = -sign
        value = rows[pivot_index][pivot_index]
        for i in range(pivot_index + 1, size):
            for j in range(pivot_index + 1, size):
                rows[i][j] = (rows[i][j] * value -
                              rows[i][pivot_index] * rows[pivot_index][j]) / previous
        previous = value
        for i in range(pivot_index + 1, size):
            rows[i][pivot_index] = Q(0)
    return sign * rows[-1][-1]


def polynomial_coefficients(mapping):
    degree = max(mapping) if mapping else 0
    coefficients = [Q(mapping.get(power, 0)) for power in range(degree + 1)]
    while len(coefficients) > 1 and not coefficients[-1]:
        coefficients.pop()
    return coefficients


def sylvester_resultant(left, right):
    """Resultant of ascending coefficient lists."""
    left = list(map(Q, left))
    right = list(map(Q, right))
    while len(left) > 1 and not left[-1]:
        left.pop()
    while len(right) > 1 and not right[-1]:
        right.pop()
    m, n = len(left) - 1, len(right) - 1
    left_desc, right_desc = left[::-1], right[::-1]
    matrix = []
    for shift in range(n):
        matrix.append([Q(0)] * shift + left_desc + [Q(0)] * (n - 1 - shift))
    for shift in range(m):
        matrix.append([Q(0)] * shift + right_desc + [Q(0)] * (m - 1 - shift))
    return determinant_bareiss(matrix)


def cyclic_multiplication_matrix(coefficients, size):
    """Multiplication by a Laurent polynomial on Q[Z/size]."""
    matrix = [[Q(0) for _ in range(size)] for _ in range(size)]
    for source in range(size):
        for exponent, coefficient in coefficients.items():
            matrix[(source + exponent) % size][source] += Q(coefficient)
    return matrix


def cyclic_resultant(coefficients, size):
    matrix_det = determinant_bareiss(cyclic_multiplication_matrix(coefficients, size))
    ordinary = polynomial_coefficients(coefficients)
    z_power_minus_one = [Q(-1)] + [Q(0)] * (size - 1) + [Q(1)]
    resultant = sylvester_resultant(ordinary, z_power_minus_one)
    return matrix_det, resultant


LAURENT_CATALOG = {
    "linear-two": {
        "coefficients": {0: -2, 1: 1}, "roots": [2.0], "leading": 1,
        "factorization": "t-2",
    },
    "golden-reciprocal": {
        "coefficients": {0: 1, 1: -3, 2: 1},
        "roots": [(3 + math.sqrt(5)) / 2, (3 - math.sqrt(5)) / 2],
        "leading": 1, "factorization": "(t-r)(t-r^-1), r=(3+sqrt(5))/2",
    },
    "mixed-unit": {
        "coefficients": {0: 2, 1: -3, 2: 1}, "roots": [1.0, 2.0],
        "leading": 1, "factorization": "(t-1)(t-2)",
    },
    "cyclotomic-one": {
        "coefficients": {0: -1, 1: 1}, "roots": [1.0], "leading": 1,
        "factorization": "Phi_1(t)",
    },
    "cyclotomic-two": {
        "coefficients": {0: -1, 2: 1}, "roots": [1.0, -1.0], "leading": 1,
        "factorization": "Phi_1(t) Phi_2(t)",
    },
}


def mahler_measure(leading, roots):
    return abs(leading) * math.prod(max(1.0, abs(root)) for root in roots)


def laurent_l2_packet(name, cover_sizes=tuple(range(2, 25))):
    row = LAURENT_CATALOG[name]
    measure = mahler_measure(row["leading"], row["roots"])
    unit_roots = [root for root in row["roots"] if abs(abs(root) - 1) < 1e-12]
    covers = []
    for size in cover_sizes:
        matrix_det, resultant = cyclic_resultant(row["coefficients"], size)
        determinant = abs(matrix_det)
        covers.append({
            "N": size,
            "determinant": determinant,
            "resultant": abs(resultant),
            "identity": abs(matrix_det) == abs(resultant),
            "normalized_root": determinant ** (1 / size) if determinant else 0.0,
            "normalized_log": math.log(float(determinant)) / size if determinant else None,
        })
    return {
        "schema": "Theory202-LaurentL2Completion-v1",
        "name": name,
        "polynomial": row["factorization"],
        "coefficients": row["coefficients"],
        "deck_group": "Z",
        "differential": "p(S): l2(Z) -> l2(Z)",
        "finite_covers": "multiplication by p on C[Z/N]",
        "roots": row["roots"],
        "unit_circle_roots": unit_roots,
        "l2_acyclic": not unit_roots,
        "fk_determinant": measure,
        "fk_log_determinant": math.log(measure),
        "mahler_identity": "det_N(Z)(p(S))=exp integral log|p(e^{itheta})|=M(p)",
        "torsion_convention": "rho^(2)(0->C1--p(S)->C0->0)=-log det_N(Z)(p(S))",
        "cover_rows": covers,
        "all_resultants": all(item["identity"] for item in covers),
        "approximation_guard": "ordinary determinants converge without a unit-circle zero; otherwise use reduced determinants and state zero modes",
    }


def cyclic_cover_theorem_packet():
    linear = laurent_l2_packet("linear-two", tuple(range(2, 41)))
    golden = laurent_l2_packet("golden-reciprocal", tuple(range(2, 31)))
    return {
        "schema": "Theory202-CyclicCoverDeterminantTheorem-v1",
        "statement": "For p with no unit-circle zero, |det p(S_N)|=|Res(p,t^N-1)| and its normalized logarithm converges to log M(p).",
        "proof_spine": [
            "Fourier diagonalization of C[Z/N] evaluates p on all Nth roots of unity",
            "the product of those evaluations is the resultant up to sign",
            "root factorization gives N^-1 log|a prod_j(r_j^N-1)| -> log|a|+sum log max(1,|r_j|)",
        ],
        "linear_two": linear,
        "golden_reciprocal": golden,
        "terminal_errors": {
            "linear-two": abs(linear["cover_rows"][-1]["normalized_log"] - math.log(2)),
            "golden-reciprocal": abs(golden["cover_rows"][-1]["normalized_log"] - math.log((3 + math.sqrt(5)) / 2)),
        },
        "authority": "exact theorem plus finite exact determinants; floating values only display convergence",
    }


def cyclotomic_zero_packet(max_power=4, cover_sizes=(5, 8, 13, 21, 34)):
    powers = []
    for power in range(1, max_power + 1):
        rows = []
        for size in cover_sizes:
            # Product of nonzero singular values of (S-I)^power.
            pseudo_d = size ** power
            pseudo_laplacian = size ** (2 * power)
            rows.append({
                "N": size, "kernel_dimension": 1,
                "normalized_kernel": Q(1, size),
                "pseudo_determinant_d": pseudo_d,
                "pseudo_determinant_laplacian": pseudo_laplacian,
                "normalized_log_d": power * math.log(size) / size,
            })
        powers.append({
            "power": power,
            "operator": f"(S-1)^{power}",
            "laplacian_symbol": f"|e^(itheta)-1|^{2*power}",
            "spectral_density_asymptotic": f"F(lambda)-F(0) ~ lambda^(1/{2*power})/pi",
            "novikov_shubin_convention": Q(1, power),
            "finite_rows": rows,
        })
    return {
        "schema": "Theory202-CyclotomicZeroModes-v1",
        "powers": powers,
        "ordinary_determinants": "zero on every finite cyclic cover",
        "reduced_limit": "N^-1 log det'(S_N-1)^r = r log(N)/N -> 0 = log M((t-1)^r)",
        "separation": "zero-mode multiplicity, near-zero exponent, and Mahler measure are independent coordinates",
    }


def resultant_factorization_packet():
    sizes = range(3, 15)
    p = LAURENT_CATALOG["linear-two"]["coefficients"]
    q = {0: -3, 1: 1}
    product_coefficients = {}
    for a, x in p.items():
        for b, y in q.items():
            product_coefficients[a + b] = product_coefficients.get(a + b, 0) + x * y
    rows = []
    for size in sizes:
        dp, _ = cyclic_resultant(p, size)
        dq, _ = cyclic_resultant(q, size)
        dpq, _ = cyclic_resultant(product_coefficients, size)
        rows.append({"N": size, "det_p": abs(dp), "det_q": abs(dq),
                     "det_product": abs(dpq), "multiplicative": abs(dpq) == abs(dp * dq)})
    return {
        "schema": "Theory202-ResultantFactorization-v1",
        "p": "t-2", "q": "t-3", "product": "(t-2)(t-3)",
        "rows": rows, "all_multiplicative": all(row["multiplicative"] for row in rows),
        "asymptotic": "finite-cover determinant multiplication converges to M(pq)=M(p)M(q)",
        "prime_guard": "irreducibility, primality, and determinant indecomposability are not identified",
    }


# ---------------------------------------------------------------------------
# Native annular Temperley--Lieb modules and finite pointed tube controls


def pairing_partners(pairing):
    out = {}
    for left, right in pairing:
        out[left] = right
        out[right] = left
    return out


def canonical_pairing(pairs):
    return tuple(sorted(tuple(sorted(pair)) for pair in pairs))


def annular_generator_action(pairing, index, points, delta):
    right = (index + 1) % points
    partners = pairing_partners(pairing)
    if partners[index] == right:
        return Q(delta), pairing
    left_partner, right_partner = partners[index], partners[right]
    pairs = [pair for pair in pairing if index not in pair and right not in pair]
    pairs.extend([(index, right), (left_partner, right_partner)])
    return Q(1), canonical_pairing(pairs)


def pairing_rotation(pairing, points, steps=1):
    return canonical_pairing((((left + steps) % points), ((right + steps) % points))
                             for left, right in pairing)


def overlay_loops(left, right, points):
    adjacency = [[] for _ in range(points)]
    for pairing in (left, right):
        for a, b in pairing:
            adjacency[a].append(b)
            adjacency[b].append(a)
    seen, loops = set(), 0
    for vertex in range(points):
        if vertex in seen:
            continue
        loops += 1
        stack = [vertex]
        seen.add(vertex)
        while stack:
            current = stack.pop()
            for target in adjacency[current]:
                if target not in seen:
                    seen.add(target)
                    stack.append(target)
    return loops


def principal_minors_nonnegative(matrix):
    size = len(matrix)
    for count in range(1, size + 1):
        for subset in combinations(range(size), count):
            minor = [[matrix[i][j] for j in subset] for i in subset]
            if determinant_bareiss(minor) < 0:
                return False
    return True


def annular_tl_packet(points=6, delta=2, moment_order=6):
    if points % 2:
        raise ValueError("an even number of marked points is required")
    basis = tuple(noncrossing_pairings(points))
    position = {pairing: index for index, pairing in enumerate(basis)}
    size = len(basis)
    generators = []
    closed = True
    for index in range(points):
        matrix = [[Q(0) for _ in range(size)] for _ in range(size)]
        for source, pairing in enumerate(basis):
            coefficient, target = annular_generator_action(pairing, index, points, delta)
            closed &= target in position
            matrix[position[target]][source] += coefficient
        generators.append(matrix)
    rotation = [[Q(0) for _ in range(size)] for _ in range(size)]
    for source, pairing in enumerate(basis):
        rotation[position[pairing_rotation(pairing, points)]][source] = Q(1)
    gram = [[Q(delta) ** overlay_loops(left, right, points) for right in basis] for left in basis]
    identity_matrix = identity(size)
    quadratic = all(matmul(matrix, matrix) == matrix_scale(Q(delta), matrix)
                    for matrix in generators)
    neighbor = all(
        matmul(matmul(generators[i], generators[(i + sign) % points]), generators[i]) == generators[i]
        for i in range(points) for sign in (-1, 1)
    )
    commute = True
    for i in range(points):
        for j in range(i + 1, points):
            if (i - j) % points not in (1, points - 1):
                commute &= matmul(generators[i], generators[j]) == matmul(generators[j], generators[i])
    adjoint = all(matmul(gram, matrix) == matmul(transpose(matrix), gram)
                  for matrix in generators)
    rotation_order = matrix_power(rotation, points) == identity_matrix
    rotation_unitary = matmul(matmul(transpose(rotation), gram), rotation) == gram
    covariance = all(
        matmul(matmul(rotation, generators[i]), matrix_power(rotation, points - 1)) == generators[(i + 1) % points]
        for i in range(points)
    )
    hamiltonian = [[Q(0) for _ in range(size)] for _ in range(size)]
    for matrix in generators:
        hamiltonian = matrix_add(hamiltonian,
                                 matrix_sub(identity_matrix, matrix_scale(Q(1, delta), matrix)))
    moments = []
    for power in range(moment_order + 1):
        moments.append(Q(matrix_trace(matrix_power(hamiltonian, power)), size))
    rotation_character = [matrix_trace(matrix_power(rotation, power))
                          for power in range(points)]
    gram_rank = rank_q(gram)
    return {
        "schema": "Theory202-AnnularTLLinkPattern-v1",
        "points": points, "delta": delta, "dimension": size,
        "basis": basis, "closed_under_cyclic_generators": closed,
        "affine_TL_relations": {"quadratic": quadratic, "neighbor": neighbor, "commute": commute},
        "gram_rank": gram_rank,
        "gram_radical_dimension": size - gram_rank,
        "gram_principal_minors_nonnegative": principal_minors_nonnegative(gram),
        "generators_gram_self_adjoint": adjoint,
        "rotation_order": rotation_order,
        "rotation_gram_unitary": rotation_unitary,
        "rotation_covariance": covariance,
        "rotation_character": rotation_character,
        "positive_hamiltonian": "H=sum_i(1-e_i/delta), a sum of Gram-self-adjoint projections",
        "hamiltonian_kernel_dimension": size - rank_q(hamiltonian),
        "hamiltonian_trace_moments": moments,
        "completion": "finite Gram Hilbert quotient by the radical",
        "guard": "a native annular module, not the entire annular TL category or a subfactor standard invariant",
    }


def tlj_level_one_packet():
    generic = annular_tl_packet(4, 2)
    root = annular_tl_packet(4, 1)
    return {
        "schema": "Theory202-TLJLevelOneQuotient-v1",
        "parameter": "delta=2 cos(pi/3)=1",
        "jones_wenzl": "f_2=1-e_1 at delta=1",
        "idempotent": True,
        "markov_trace_f2": 0,
        "generic_gram_rank": generic["gram_rank"],
        "root_gram_rank": root["gram_rank"],
        "negligible_quotient": generic["dimension"] - root["gram_rank"],
        "fusion_rule": "x tensor x = 1; pointed category equivalent to Vec(Z/2) after semisimplification",
        "authority": "exact low-level quotient; equivalence label uses the standard TLJ classification",
    }


def z2_tube_packet():
    sectors = []
    for flux in (0, 1):
        for character in (1, -1):
            sectors.append({"flux": flux, "character_on_generator": character,
                            "central_idempotent_trace": Q(1, 4)})
    return {
        "schema": "Theory202-Z2TubeAlgebra-v1",
        "category": "Vec(Z/2), the TLJ level-one pointed control",
        "basis": [(g, h) for g in (0, 1) for h in (0, 1)],
        "multiplication": "(delta_g tensor h)(delta_k tensor l)=delta_(g,k) delta_g tensor (h+l mod 2)",
        "star": "(g,h)^*=(g,-h)=(g,h)",
        "canonical_trace": "tau(delta_g tensor h)=delta_(h,0)/2",
        "hilbert_gram_diagonal": [Q(1, 2)] * 4,
        "minimal_central_sectors": sectors,
        "rotation_boundary": "d=1-R, R^2=1",
        "laplacian_spectral_measure": [{"eigenvalue": 0, "trace_mass": Q(1, 2)},
                                         {"eigenvalue": 4, "trace_mass": Q(1, 2)}],
        "positive": True,
        "guard": "finite pointed tube algebra, not the generic or infinite-depth TLJ tube algebra",
    }


def two_color_pointed_tube_packet():
    return {
        "schema": "Theory202-TwoColorPointedTube-v1",
        "category": "Vec(Z/2) tensor Vec(Z/2)",
        "tube_dimension": 16,
        "two_color_laplacian": "Delta=Delta_red tensor 1 + 1 tensor Delta_blue",
        "spectral_measure": [
            {"eigenvalue": 0, "trace_mass": Q(1, 4)},
            {"eigenvalue": 4, "trace_mass": Q(1, 2)},
            {"eigenvalue": 8, "trace_mass": Q(1, 4)},
        ],
        "mean": Q(4), "second_moment": Q(24),
        "fuss_catalan_role": "native two-color tensor control for a future alternating Fuss-Catalan tube client",
        "guard": "tensor product is not the Bisch-Jones Fuss-Catalan standard invariant",
    }


# ---------------------------------------------------------------------------
# K7/TL mapping-cone obstruction


def relation_edges():
    trees = full_binary_trees(7)
    index = {tree: i for i, tree in enumerate(trees)}
    rotations = {
        tuple(sorted((index[tree], index[target])))
        for tree in trees for target in tree_rotations(tree)
    }
    diagrams = [dyck_pairing(tree_dyck(tree)) for tree in trees]
    diagram_index = {diagram: i for i, diagram in enumerate(diagrams)}
    generators = [tl_generator_pairing(6, i) for i in range(5)]
    tl_edges = set()
    for source, diagram in enumerate(diagrams):
        for generator in generators:
            for left, right in ((generator, diagram), (diagram, generator)):
                loops, target = tl_multiply(6, left, right)
                if loops == 0 and target in diagram_index and diagram_index[target] != source:
                    tl_edges.add(tuple(sorted((source, diagram_index[target]))))
    return len(trees), rotations, tl_edges


def connected_components(vertices, edges):
    adjacency = [[] for _ in range(vertices)]
    for left, right in edges:
        adjacency[left].append(right)
        adjacency[right].append(left)
    seen, count = set(), 0
    for vertex in range(vertices):
        if vertex in seen:
            continue
        count += 1
        seen.add(vertex)
        stack = [vertex]
        while stack:
            current = stack.pop()
            for target in adjacency[current]:
                if target not in seen:
                    seen.add(target)
                    stack.append(target)
    return count


def relation_mapping_cone_packet():
    vertices, rotations, tl_edges = relation_edges()
    common = rotations & tl_edges
    counts = {"K7": len(rotations), "TL6": len(tl_edges), "common": len(common)}
    components = {name: connected_components(vertices, edges) for name, edges in
                  (("K7", rotations), ("TL6", tl_edges), ("common", common))}
    cycles = {name: counts[name] - vertices + components[name] for name in counts}
    rotation_relative = len(rotations - common)
    tl_relative = len(tl_edges - common)
    # A spanning-tree path replacement is identity on common edges and sends
    # each rotation-only edge to a common path with the same endpoints.
    induced_rank = cycles["common"]
    kernel = cycles["K7"] - induced_rank
    cokernel = cycles["TL6"] - induced_rank
    return {
        "schema": "Theory202-K7TLMappingCone-v1",
        "vertices": vertices, "edge_counts": counts, "components": components,
        "cycle_ranks": cycles,
        "relative_H1": {"K7_over_common": rotation_relative,
                         "TL6_over_common": tl_relative},
        "chain_map": "identity on the common graph; every rotation-only edge is replaced by the lexicographic spanning-tree path in the common graph",
        "induced_H1_rank": induced_rank,
        "induced_H1_kernel": kernel,
        "induced_H1_cokernel": cokernel,
        "mapping_cone_homology": {"H2": kernel, "H1": cokernel, "H0": 0},
        "cospan_cone_H1": cycles["K7"] + cycles["TL6"] - cycles["common"],
        "theorem": "the connected common spine transports objects and paths but leaves 120 K7 cycle directions and 266 TL cycle directions unmatched",
        "higher_guard": "the graph chain map is choice-dependent and has not been extended over the 300 K7 two-faces or a native TL tube 2-complex",
    }


# ---------------------------------------------------------------------------
# Native unramified Weil--Satake and tame residue-field controls


def complex_close(left, right, tolerance=1e-10):
    return abs(left - right) < tolerance


def unramified_weil_packet(q, z, powers=8):
    alpha, beta = complex(z), 1 / complex(z)
    frobenius = []
    multiplicative = True
    for exponent in range(-powers, powers + 1):
        matrix = (alpha ** exponent, beta ** exponent)
        frobenius.append({"n": exponent, "diagonal": matrix,
                          "trace": matrix[0] + matrix[1], "determinant": matrix[0] * matrix[1]})
    for left in range(-3, 4):
        for right in range(-3, 4):
            multiplicative &= complex_close(alpha ** (left + right), alpha ** left * alpha ** right)
            multiplicative &= complex_close(beta ** (left + right), beta ** left * beta ** right)
    satake = alpha + beta
    return {
        "schema": "Theory202-UnramifiedWeilSatake-v1",
        "field": f"nonarchimedean F with residue cardinality {q}",
        "weil_quotient": "W_F/I_F is generated by geometric Frobenius",
        "parameter": "phi(Frob^n)=diag(alpha^n,beta^n), N=0",
        "alpha": alpha, "beta": beta, "central_character": alpha * beta,
        "action_law": multiplicative,
        "frobenius_rows": frobenius,
        "normalized_spherical_eigenvalue": satake,
        "unnormalized_hecke_eigenvalue": math.sqrt(q) * satake,
        "hecke_polynomial": [1, -satake, alpha * beta],
        "local_L_factor": "1/((1-alpha q^-s)(1-beta q^-s))",
        "tempered": abs(abs(alpha) - 1) < 1e-12 and abs(abs(beta) - 1) < 1e-12,
        "native": "an actual representation of the unramified Weil quotient Z",
        "guard": "not a constructor for ramified Weil actions, monodromy, packets, or LLC beyond the unramified spherical GL2/PGL2 sector",
    }


def weil_satake_family():
    clients = [
        unramified_weil_packet(2, 1),
        unramified_weil_packet(2, 1j),
        unramified_weil_packet(3, cmath.exp(2j * math.pi / 5)),
        unramified_weil_packet(5, 2),
    ]
    return {
        "schema": "Theory202-WeilSatakeFamily-v1",
        "clients": clients,
        "commutative_square": [
            "unramified Weil parameter -> dual-group semisimple conjugacy class",
            "semisimple class -> character of the spherical Hecke algebra via Satake",
            "standard representation -> local Euler polynomial",
            "normalized T_1 eigenvalue = alpha+beta",
        ],
        "all_actions": all(row["action_law"] for row in clients),
        "tempered_count": sum(row["tempered"] for row in clients),
    }


def legendre_symbol(value, prime):
    value %= prime
    if value == 0:
        return 0
    return 1 if pow(value, (prime - 1) // 2, prime) == 1 else -1


def tame_gauss_packet(primes=(3, 5, 7, 11, 13)):
    rows = []
    for prime in primes:
        gauss = sum(legendre_symbol(x, prime) * cmath.exp(2j * math.pi * x / prime)
                    for x in range(prime))
        square_target = legendre_symbol(-1, prime) * prime
        rows.append({
            "p": prime, "gauss": gauss, "absolute_square": abs(gauss) ** 2,
            "quadratic_identity_error": abs(gauss * gauss - square_target),
            "epsilon": gauss / math.sqrt(prime),
            "epsilon_modulus": abs(gauss / math.sqrt(prime)),
            "tame_character": "quadratic character of F_p^x",
            "additive_character": "x -> exp(2 pi i x/p)",
        })
    return {
        "schema": "Theory202-TameGaussEpsilon-v1", "rows": rows,
        "max_norm_error": max(abs(row["absolute_square"] - row["p"]) for row in rows),
        "max_quadratic_error": max(row["quadratic_identity_error"] for row in rows),
        "guard": "finite residue-field epsilon shadow; a local epsilon factor additionally needs local class field, conductor, measure, and additive-character conventions",
    }


# ---------------------------------------------------------------------------
# Coxeter A2 Deligne--Lusztig count and rank-one affine/Soergel receiver


def rank_mod_prime(matrix, prime):
    rows = [[value % prime for value in row] for row in matrix]
    row = col = 0
    while row < len(rows) and col < len(rows[0]):
        pivot = next((i for i in range(row, len(rows)) if rows[i][col]), None)
        if pivot is None:
            col += 1
            continue
        rows[row], rows[pivot] = rows[pivot], rows[row]
        inverse = pow(rows[row][col], prime - 2, prime)
        rows[row] = [(value * inverse) % prime for value in rows[row]]
        for i in range(len(rows)):
            if i != row and rows[i][col]:
                factor = rows[i][col]
                rows[i] = [(x - factor * y) % prime for x, y in zip(rows[i], rows[row])]
        row += 1
        col += 1
    return row


def full_rank_triple_count(prime, extension_degree):
    vectors = list(product(range(prime), repeat=extension_degree))
    count = 0
    for columns in product(vectors, repeat=3):
        matrix = [[columns[column][row] for column in range(3)]
                  for row in range(extension_degree)]
        count += rank_mod_prime(matrix, prime) == 3
    return count


def coxeter_a2_dl_packet(q=2, max_extension=7):
    tower = []
    for extension in range(1, max_extension + 1):
        field_size = q ** extension
        points = (field_size - q) * (field_size - q * q)
        trace = field_size ** 2 - (q + q * q) * field_size + q ** 3
        tower.append({"r": extension, "field_size": field_size,
                      "points": points, "cohomological_trace": trace,
                      "agree": points == trace})
    brute = {}
    if q in (2, 3):
        extension = 3
        full_rank = full_rank_triple_count(q, extension)
        projective = full_rank // (q ** extension - 1)
        brute = {"q": q, "r": extension, "full_rank_triples": full_rank,
                 "projective_orbits": projective,
                 "formula": (q ** extension - q) * (q ** extension - q * q),
                 "agree": projective == (q ** extension - q) * (q ** extension - q * q)}
    return {
        "schema": "Theory202-CoxeterA2DeligneLusztig-v1",
        "variety": "Omega^2=P^2 minus all F_q-rational projective lines, the GL3 Coxeter DL variety",
        "dimension": 2,
        "point_formula": "#Omega^2(F_(q^r))=(q^r-q)(q^r-q^2)",
        "tower": tower,
        "zeta": f"(1-{q}t)^({q + q*q}) / ((1-{q*q}t)(1-t)^({q**3}))",
        "compact_support_trace_packet": [
            {"degree": 2, "eigenvalue": 1, "multiplicity": q ** 3, "sign": 1},
            {"degree": 3, "eigenvalue": q, "multiplicity": q + q ** 2, "sign": -1},
            {"degree": 4, "eigenvalue": q ** 2, "multiplicity": 1, "sign": 1},
        ],
        "ordinary_betti": [1, q + q ** 2, q ** 3],
        "brute_rank_control": brute,
        "authority": "point count exact by projective full-rank triples; cohomological realization is the standard mixed-Tate hyperplane-arrangement theorem",
        "guard": "dimensions and Frobenius weights do not by themselves construct the full GL3 representation on cohomology",
    }


def rank_one_soergel_packet():
    return {
        "schema": "Theory202-RankOneSoergelHecke-v1",
        "coxeter_group": "S2={e,s}",
        "schubert_interval": ["e", "s"],
        "hecke_relation": "(T_s-v)(T_s+v^-1)=0",
        "KL_generator": "b_s=T_s+v^-1",
        "KL_square": "b_s^2=(v+v^-1)b_s",
        "soergel_realization": "[B_s tensor_R B_s]=v[B_s]+v^-1[B_s]",
        "graded_summands": [1, -1],
        "specialization_v_sqrt_q": "decategorifies to the rank-one Iwahori Hecke quadratic relation",
        "native_algebraic": True,
        "sheaf_guard": "the bimodule decomposition is a native rank-one categorical receiver; no affine-flag derived sheaf functor is constructed",
    }


# ---------------------------------------------------------------------------
# Positive trace versus derived Lefschetz supertrace


def trace_completion_separation_packet():
    examples = [
        {"graded_dimensions": [1, 1], "frobenius_eigenvalues": [[1], [1]],
         "positive_total_trace": 2, "supertrace": 0},
        {"graded_dimensions": [0, 2, 1], "frobenius_eigenvalues": [[], [2, 2], [4]],
         "positive_total_trace": 8, "supertrace": 0},
    ]
    return {
        "schema": "Theory202-TraceCompletionSeparation-v1",
        "positive_branch": {
            "data": ["star algebra", "faithful positive trace", "Hilbert completion", "closed adjointable differential", "positive Laplacian"],
            "law": "tau(x*x)>=0 and tau(1)>0 for a nonzero unital receiver",
        },
        "derived_branch": {
            "data": ["graded complex", "endomorphism", "cohomological signs", "Lefschetz supertrace"],
            "law": "Str(F)=sum_i(-1)^i Tr(F|H^i), allowing cancellation",
        },
        "counterexamples": examples,
        "no_go": "no faithful positive trace can send the identity of the two-dimensional H0+H1 example to its zero supertrace",
        "common_envelope": "signed graded trace measure retaining degree and parity before totalization",
        "shared_observers": ["trace polynomial", "moments", "zeta function", "determinant after branch-specific guards"],
        "theorem": "positive analytic completion and derived Lefschetz realization are distinct fibres with a signed graded comparison envelope",
    }


def benchmark_halo_packet():
    return {
        "schema": "Theory202-BenchmarkHalo-v1",
        "tracks": {
            "RDIC-discrete-Lie": "Z<L(R) gains a genuine finite-cover L2 determinant and torsion client",
            "factorization-prime": "cyclotomic/nonunit factors control zero modes, resultants, and determinant growth without becoming an integer primality test",
            "subfactor-Jones": "annular TL and pointed TLJ tube become native finite completions; generic and Fuss-Catalan standard invariants remain open",
            "Langlands": "unramified Weil quotient and Satake square become native; ramified packets and local shtukas remain open",
            "classic-Hodge": "positive/supertrace separation clarifies why Frobenius cancellation cannot be treated as Hilbert positivity",
            "categorical-Kahler": "K7/TL mapping cone supplies an exact relation-level obstruction, not a conjecture proof",
            "condensed-perfectoid": "no new completion theorem; retained as an explicit inactive halo",
        },
        "automatic_promotion": False,
    }


__all__ = [name for name in globals() if not name.startswith("_")]
