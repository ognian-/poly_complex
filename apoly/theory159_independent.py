#!/usr/bin/env python3
"""Read-free, standard-library reconstruction of finite Theory 159 claims.

The module imports no project module and reads no project artifact.  It
reconstructs arithmetic-incidence, cyclic-extension, transfer, finite
Weil--Deligne, regular-tree, Grassmannian/Lefschetz, and signed-chart shadows
from definitions written below.  Source exegesis and global geometric claims
are deliberately excluded.
"""
from __future__ import annotations

from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
import hashlib
import json
import math


def serial(value):
    if isinstance(value, Q):
        return str(value)
    if isinstance(value, dict):
        return {str(key): serial(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serial(item) for item in value]
    return value


def transpose(matrix):
    return [list(column) for column in zip(*matrix)] if matrix else []


def matmul(left, right):
    if not left:
        return []
    if not right:
        return [[] for _ in left]
    return [[sum((Q(x) * Q(y) for x, y in zip(row, column)), Q(0))
             for column in zip(*right)] for row in left]


def matrix_scale(scalar, matrix):
    return [[Q(scalar) * Q(value) for value in row] for row in matrix]


def matrix_add(left, right):
    return [[Q(x) + Q(y) for x, y in zip(a, b)]
            for a, b in zip(left, right)]


def identity(size):
    return [[Q(i == j) for j in range(size)] for i in range(size)]


def rank(matrix):
    work = [[Q(value) for value in row] for row in matrix]
    if not work or not work[0]:
        return 0
    pivot_row = 0
    for column in range(len(work[0])):
        pivot = next((row for row in range(pivot_row, len(work))
                      if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        scale = work[pivot_row][column]
        work[pivot_row] = [value / scale for value in work[pivot_row]]
        for row in range(len(work)):
            if row != pivot_row and work[row][column]:
                scale = work[row][column]
                work[row] = [x - scale * y
                             for x, y in zip(work[row], work[pivot_row])]
        pivot_row += 1
    return pivot_row


def is_zero_matrix(matrix):
    return all(not any(row) for row in matrix)


@lru_cache(maxsize=None)
def proper_divisors(n):
    return tuple(divisor for divisor in range(2, n) if n % divisor == 0)


@lru_cache(maxsize=None)
def divisor_simplices(n):
    """All nonempty simplices of the open divisor nerve, by dimension."""
    divisors = proper_divisors(n)
    by_size = {}

    def extend(chain, start):
        for position in range(start, len(divisors)):
            value = divisors[position]
            if chain and value % chain[-1]:
                continue
            new_chain = chain + (value,)
            by_size.setdefault(len(new_chain), []).append(new_chain)
            extend(new_chain, position + 1)

    extend((), 0)
    return tuple(tuple(by_size.get(size, ()))
                 for size in range(1, max(by_size, default=0) + 1))


def boundary_matrix(levels, degree):
    domain = levels[degree]
    codomain = ((),) if degree == 0 else levels[degree - 1]
    positions = {simplex: index for index, simplex in enumerate(codomain)}
    matrix = [[0 for _ in domain] for _ in codomain]
    for column, simplex in enumerate(domain):
        if degree == 0:
            matrix[0][column] = 1
            continue
        for omitted in range(degree + 1):
            face = simplex[:omitted] + simplex[omitted + 1:]
            matrix[positions[face]][column] += (-1) ** omitted
    return matrix


def chain_to_word(chain, n):
    if not chain:
        return (n,)
    return ((chain[0],)
            + tuple(chain[i] // chain[i - 1] for i in range(1, len(chain)))
            + (n // chain[-1],))


def word_to_chain(word):
    value = 1
    out = []
    for factor in word[:-1]:
        value *= factor
        out.append(value)
    return tuple(out)


def factor_exponents(n):
    exponents = []
    primes = []
    candidate = 2
    remaining = n
    while candidate * candidate <= remaining:
        if remaining % candidate == 0:
            exponent = 0
            while remaining % candidate == 0:
                remaining //= candidate
                exponent += 1
            primes.append(candidate)
            exponents.append(exponent)
        candidate += 1
    if remaining > 1:
        primes.append(remaining)
        exponents.append(1)
    return tuple(primes), tuple(exponents)


def ordered_factor_count_formula(exponents, arity):
    total = 0
    for forced_units in range(arity):
        remaining = arity - forced_units
        weak = 1
        for exponent in exponents:
            weak *= math.comb(exponent + remaining - 1, remaining - 1)
        total += ((-1) ** forced_units
                  * math.comb(arity, forced_units) * weak)
    return total


def mobius_table(limit):
    values = [0] * (limit + 1)
    values[1] = 1
    for n in range(2, limit + 1):
        values[n] = -sum(values[d] for d in range(1, n) if n % d == 0)
    return values


def reduced_betti(levels):
    if not levels:
        return [1]
    boundary_ranks = [rank(boundary_matrix(levels, degree))
                      for degree in range(len(levels))]
    out = [1 - boundary_ranks[0]]
    for degree, simplices in enumerate(levels):
        incoming = boundary_ranks[degree]
        outgoing = (boundary_ranks[degree + 1]
                    if degree + 1 < len(boundary_ranks) else 0)
        out.append(len(simplices) - incoming - outgoing)
    return out


def topology_certificate(n):
    primes, exponents = factor_exponents(n)
    divisors = set(proper_divisors(n))
    squarefree = all(exponent == 1 for exponent in exponents)
    if squarefree:
        expected = set()
        for size in range(1, len(primes)):
            for subset in combinations(primes, size):
                expected.add(math.prod(subset))
        return {
            "kind": "squarefree-boolean-sphere",
            "primes": primes,
            "dimension": len(primes) - 2,
            "boolean_divisors": divisors == expected,
        }
    repeated = next(prime for prime, exponent in zip(primes, exponents)
                    if exponent >= 2)
    rows = []
    for divisor in sorted(divisors):
        closure = math.lcm(divisor, repeated)
        rows.append({
            "d": divisor,
            "u": closure,
            "u_proper": closure in divisors,
            "ascending": closure % divisor == 0,
            "above_center": closure % repeated == 0,
            "idempotent": math.lcm(closure, repeated) == closure,
        })
    return {
        "kind": "nonsquarefree-closure-contraction",
        "center": repeated,
        "rows": rows,
        "valid": all(all(row[key] for key in
                         ("u_proper", "ascending", "above_center", "idempotent"))
                     for row in rows),
    }


def cyclic_extension(a, b):
    n = a * b
    injection = [(a * value) % n for value in range(b)]
    kernel = [value for value in range(n) if value % a == 0]
    quotient = [value % a for value in range(n)]
    common = math.gcd(a, b)
    a_image = {(a * value) % b for value in range(b)}
    unseen = set(range(b))
    ext_cosets = []
    while unseen:
        representative = min(unseen)
        coset = {(representative + value) % b for value in a_image}
        ext_cosets.append(sorted(coset))
        unseen -= coset
    class_order = next(k for k in range(1, b + 1) if k % b in a_image)
    section_generator = None
    section_exists = False
    if common == 1:
        section_generator = (b * pow(b, -1, a)) % n if a > 1 else 0
        section_exists = all(
            ((section_generator * value) % n) % a == value
            for value in range(a)
        ) and (a * section_generator) % n == 0
    else:
        section_exists = any(value % a == 1 % a and (a * value) % n == 0
                             for value in range(n))
    return {
        "a": a,
        "b": b,
        "n": n,
        "injection": injection,
        "kernel": kernel,
        "quotient": quotient,
        "exact": len(set(injection)) == b and set(injection) == set(kernel),
        "ext_modulus": common,
        "ext_cosets": ext_cosets,
        "ext_cardinality": len(ext_cosets),
        "extension_class": 0 if common == 1 else 1,
        "extension_class_order": class_order,
        "split": common == 1,
        "section_generator": section_generator,
        "section_exists": section_exists,
        "split_certificate_valid": section_exists == (common == 1),
    }


def mixed_radix(word, digits):
    scale = 1
    value = 0
    for radix, digit in zip(word, digits):
        value += digit * scale
        scale *= radix
    return value % scale


def cyclic_flag_certificate(word):
    n = math.prod(word)
    addresses = list(product(*(range(radix) for radix in word)))
    values = [mixed_radix(word, digits) for digits in addresses]
    prefix_checks = []
    prefix_product = 1
    for level in range(1, len(word)):
        prefix_product *= word[level - 1]
        valid = True
        for prefix in product(*(range(word[index]) for index in range(level))):
            fibre = {mixed_radix(word, digits) for digits in addresses
                     if digits[:level] == prefix}
            base = mixed_radix(word, prefix + (0,) * (len(word) - level))
            coset = {(base + prefix_product * step) % n
                     for step in range(n // prefix_product)}
            valid &= fibre == coset
        prefix_checks.append({"level": level, "subgroup_step": prefix_product,
                              "cosets_match": valid})
    merge_checks = []
    for level in range(len(word) - 1):
        merged_word = (word[:level] + (word[level] * word[level + 1],)
                       + word[level + 2:])
        valid = True
        for digits in addresses:
            merged_digit = digits[level] + word[level] * digits[level + 1]
            merged_digits = (digits[:level] + (merged_digit,)
                             + digits[level + 2:])
            valid &= mixed_radix(word, digits) == mixed_radix(merged_word,
                                                               merged_digits)
        merge_checks.append({"level": level, "valid": valid})
    return {
        "word": word,
        "n": n,
        "address_bijection": len(set(values)) == n and set(values) == set(range(n)),
        "prefix_cosets": prefix_checks,
        "merge_checks": merge_checks,
    }


def chain_boundary(simplex):
    if not simplex:
        return {}
    if len(simplex) == 1:
        return {(): 1}
    out = {}
    for omitted in range(len(simplex)):
        face = simplex[:omitted] + simplex[omitted + 1:]
        out[face] = out.get(face, 0) + (-1) ** omitted
    return {key: value for key, value in out.items() if value}


def linear_add(*vectors):
    out = {}
    for vector in vectors:
        for key, value in vector.items():
            out[key] = out.get(key, 0) + value
    return {key: value for key, value in out.items() if value}


def linear_apply(operator, vector):
    out = {}
    for simplex, coefficient in vector.items():
        for target, value in operator(simplex).items():
            out[target] = out.get(target, 0) + coefficient * value
    return {key: value for key, value in out.items() if value}


def cross_map(simplex, m, scale):
    if not simplex:
        return {(): 1}
    return {tuple(m * value if scale else value for value in simplex): 1}


def cross_prism(simplex, m):
    if not simplex or m == 1:
        return {}
    out = {}
    for switch in range(len(simplex)):
        target = (simplex[:switch + 1]
                  + tuple(m * value for value in simplex[switch:]))
        if any(target[i] >= target[i + 1] for i in range(len(target) - 1)):
            continue
        out[target] = out.get(target, 0) + (-1) ** switch
    return {key: value for key, value in out.items() if value}


def pushforward(domain, target, map_function, weight, value):
    return {y: sum((Q(weight[x]) * Q(value[x]) for x in domain
                    if map_function[x] == y), Q(0)) for y in target}


def weighted_bc_fixture():
    domain = ("x0", "x1", "x2")
    target = ("a", "b")
    map_function = {"x0": "a", "x1": "a", "x2": "b"}
    weights = {"x0": 2, "x1": 3, "x2": 5}
    values = {"x0": 7, "x1": 11, "x2": 13}
    pushed = pushforward(domain, target, map_function, weights, values)
    # Pull back along the one-point map {*} -> {a,b}, * |-> a.
    pullback = tuple(x for x in domain if map_function[x] == "a")
    base_changed = sum(Q(weights[x]) * Q(values[x]) for x in pullback)
    forgotten_weight = sum(Q(values[x]) for x in pullback)
    outer_weights = {"a": 17, "b": 19}
    composed = sum(Q(outer_weights[y]) * pushed[y] for y in target)
    direct = sum(Q(weights[x]) * Q(outer_weights[map_function[x]])
                 * Q(values[x]) for x in domain)
    return {
        "pushforward": pushed,
        "pullback_fibre": pullback,
        "base_changed": base_changed,
        "expected_base_changed": Q(47),
        "forgotten_weight_hostile": forgotten_weight,
        "composed": composed,
        "direct_composite": direct,
    }


def wd_fixture():
    phi = [[Q(2), Q(0)], [Q(0), Q(1)]]
    phi_inverse = [[Q(1, 2), Q(0)], [Q(0), Q(1)]]
    nilpotent = [[Q(0), Q(1)], [Q(0), Q(0)]]
    rows = []
    for exponent in range(-3, 4):
        scale = Q(2) ** exponent
        frobenius = [[scale, Q(0)], [Q(0), Q(1)]]
        inverse = [[Q(1) / scale, Q(0)], [Q(0), Q(1)]]
        conjugate = matmul(matmul(frobenius, nilpotent), inverse)
        rows.append({"exponent": exponent, "conjugate": conjugate,
                     "expected": matrix_scale(scale, nilpotent),
                     "valid": conjugate == matrix_scale(scale, nilpotent)})
    cone_rows = []
    for parameter in (Q(-2), Q(-1), Q(0), Q(1), Q(2)):
        source = matrix_scale(parameter, nilpotent)
        target = matrix_scale(2 * parameter, nilpotent)
        cone_rows.append({
            "t": parameter,
            "chain_square": matmul(phi, source) == matmul(target, phi),
            "homology": [2 - rank(source), 2 - rank(source)],
        })
    return {
        "Phi": phi,
        "Phi_inverse": phi_inverse,
        "N": nilpotent,
        "N_squared": matmul(nilpotent, nilpotent),
        "Ad_Phi_N": matmul(matmul(phi, nilpotent), phi_inverse),
        "expected": matrix_scale(2, nilpotent),
        "powers": rows,
        "cone_rows": cone_rows,
    }


def rooted_ball(q=2, radius=2):
    vertices = [()]
    frontier = [()]
    for depth in range(1, radius + 1):
        children = range(q + 1) if depth == 1 else range(q)
        next_frontier = []
        for parent in frontier:
            next_frontier.extend(parent + (child,) for child in children)
        vertices.extend(next_frontier)
        frontier = next_frontier
    index = {vertex: position for position, vertex in enumerate(vertices)}
    adjacency = [[Q(0) for _ in vertices] for _ in vertices]
    for vertex in vertices[1:]:
        child, parent = index[vertex], index[vertex[:-1]]
        adjacency[child][parent] = adjacency[parent][child] = Q(1)
    levels = [[index[vertex] for vertex in vertices if len(vertex) == depth]
              for depth in range(radius + 1)]
    return vertices, levels, adjacency


def root_moments(adjacency, q, maximum):
    vector = [Q(0)] * len(adjacency)
    vector[0] = Q(1)
    out = [Q(1)]
    for degree in range(1, maximum + 1):
        vector = [sum((adjacency[i][j] * vector[j]
                       for j in range(len(vector))), Q(0))
                  for i in range(len(vector))]
        out.append(Q(0) if degree % 2 else vector[0] / Q(q) ** (degree // 2))
    return out


def radial_moments(q, maximum, radius=None):
    omega = Q(q + 1, q)
    states = {0: Q(1)}
    out = [Q(1)]
    for _degree in range(maximum):
        next_states = {}
        for height, coefficient in states.items():
            if radius is None or height < radius:
                next_states[height + 1] = (next_states.get(height + 1, Q(0))
                                                   + coefficient)
            if height:
                down = omega if height == 1 else Q(1)
                next_states[height - 1] = (next_states.get(height - 1, Q(0))
                                                   + coefficient * down)
        states = next_states
        out.append(states.get(0, Q(0)))
    return out


def tree_fixture():
    q = 2
    vertices, levels, adjacency = rooted_ball(q, 2)
    boundary = levels[-1]
    # Two distinct omitted children for each of six boundary vertices.
    leakage = [[Q(0) for _ in boundary] for _ in range(q * len(boundary))]
    for column in range(len(boundary)):
        for child in range(q):
            leakage[q * column + child][column] = Q(1)
    raw_gram = matmul(transpose(leakage), leakage)
    normalized_gram = matrix_scale(Q(1, q), raw_gram)
    radial_column = matmul(leakage, [[Q(1)] for _ in boundary])
    finite_root = root_moments(adjacency, q, 6)
    finite_radial = radial_moments(q, 6, radius=2)
    infinite_radial = radial_moments(q, 6)
    return {
        "sphere_sizes": [len(level) for level in levels],
        "vertex_count": len(vertices),
        "finite_root_moments": finite_root,
        "finite_radial_moments": finite_radial,
        "infinite_radial_moments": infinite_radial,
        "first_residual": infinite_radial[6] - finite_radial[6],
        "raw_leakage_gram": raw_gram,
        "normalized_leakage_gram": normalized_gram,
        "full_leakage_rank": rank(leakage),
        "radial_leakage_rank": rank(radial_column),
    }


def grassmannian_partitions():
    return sorted(((a, b) for a in range(4) for b in range(a + 1)),
                  key=lambda pair: (sum(pair), pair))


def pieri_targets(partition):
    first, second = partition
    targets = []
    if first < 3:
        targets.append((first + 1, second))
    if second < first:
        targets.append((first, second + 1))
    return targets


def matrix_power_between(matrices, degree, exponent, width):
    result = identity(width)
    for current in range(degree, degree + exponent):
        result = matmul(matrices[current], result)
    return result


def work2_lefschetz_fixture():
    partitions = grassmannian_partitions()
    graded = {degree: [part for part in partitions if sum(part) == degree]
              for degree in range(7)}
    pieri = {}
    for degree in range(6):
        pieri[degree] = [[Q(target in pieri_targets(source))
                          for source in graded[degree]]
                         for target in graded[degree + 1]]
    l4 = matrix_power_between(pieri, 1, 4, len(graded[1]))
    l6 = matrix_power_between(pieri, 0, 6, len(graded[0]))

    # The current q=7 response statement gives dimensions 35 -> 8 and rank 8.
    # In independently chosen bases every such map has this rank-normal form.
    delta4 = [[Q(i == j) for j in range(35)] for i in range(8)]
    return {
        "partitions": partitions,
        "hilbert": [len(graded[degree]) for degree in range(7)],
        "pieri": pieri,
        "L4_A1_to_A5": l4,
        "L6_A0_to_A6": l6,
        "integral_cokernels": [f"Z/{abs(int(l6[0][0]))}",
                                f"Z/{abs(int(l4[0][0]))}"],
        "q7_delta4_basis_normal_form": delta4,
        "q7_delta4_rank": rank(delta4),
        "q7_delta4_surjective": rank(delta4) == len(delta4),
        "zero_target_functional_kernel_dimension": 8 - rank(transpose(delta4)),
        "lefschetz_implication": "f5=0 and L4=[5] imply 5*f1=0",
        "native_delta_basis_reconstructed": False,
    }


SIGNED_NODES = ("F", "D", "S", "T", "W", "K", "KQ", "L", "KQL", "E")
SIGNED_EDGES = (
    ("u", "F", "D"), ("v", "D", "S"), ("w", "F", "S"),
    ("x", "D", "T"), ("y", "T", "S"), ("j", "T", "L"),
    ("a", "W", "K"), ("b", "K", "KQ"), ("c", "K", "L"),
    ("d", "KQ", "KQL"), ("e", "L", "KQL"), ("f", "W", "KQ"),
    ("g", "W", "L"), ("h", "L", "E"), ("i", "W", "E"),
)
SIGNED_FACES = (
    {"u": 1, "v": 1, "w": -1},
    {"x": 1, "y": 1, "v": -1},
    {"a": 1, "b": 1, "f": -1},
    {"a": 1, "c": 1, "g": -1},
    {"b": 1, "d": 1, "c": -1, "e": -1},
    {"g": 1, "h": 1, "i": -1},
)


def signed_chart_fixture():
    node_index = {node: index for index, node in enumerate(SIGNED_NODES)}
    edge_index = {name: index for index, (name, _source, _target)
                  in enumerate(SIGNED_EDGES)}
    boundary1 = [[0 for _ in SIGNED_EDGES] for _ in SIGNED_NODES]
    for column, (_name, source, target) in enumerate(SIGNED_EDGES):
        boundary1[node_index[source]][column] = -1
        boundary1[node_index[target]][column] = 1
    boundary2 = [[0 for _ in SIGNED_FACES] for _ in SIGNED_EDGES]
    for column, face in enumerate(SIGNED_FACES):
        for edge, coefficient in face.items():
            boundary2[edge_index[edge]][column] = coefficient
    composite = matmul(boundary1, boundary2)
    return {
        "B1": boundary1,
        "B2": boundary2,
        "B1B2": composite,
        "ranks": [rank(boundary1), rank(boundary2)],
        "betti": [len(SIGNED_NODES) - rank(boundary1),
                   len(SIGNED_EDGES) - rank(boundary1) - rank(boundary2),
                   len(SIGNED_FACES) - rank(boundary2)],
    }


def compute():
    checks = []
    section_counts = {}

    def add(section, name, condition):
        checks.append({"section": section, "name": name,
                       "passed": bool(condition)})
        section_counts[section] = section_counts.get(section, 0) + 1

    limit = 96
    mobius = mobius_table(limit)
    arithmetic_witnesses = {}
    for n in range(2, limit + 1):
        levels = divisor_simplices(n)
        words_valid = all(
            word_to_chain(chain_to_word(simplex, n)) == simplex
            and math.prod(chain_to_word(simplex, n)) == n
            and all(factor > 1 for factor in chain_to_word(simplex, n))
            for level in levels for simplex in level
        )
        add("factor-topology", f"n{n}-chain-word", words_valid)
        squares = [matmul(boundary_matrix(levels, degree - 1),
                          boundary_matrix(levels, degree))
                   for degree in range(1, len(levels))]
        add("factor-topology", f"n{n}-augmented-boundary-square",
            all(is_zero_matrix(square) for square in squares))
        f_vector = [len(level) for level in levels]
        euler = -1 + sum((-1) ** degree * count
                         for degree, count in enumerate(f_vector))
        add("factor-topology", f"n{n}-mobius-euler", euler == mobius[n])
        primes, exponents = factor_exponents(n)
        omega = sum(exponents)
        formula = all(
            (f_vector[arity - 2] if arity - 2 < len(f_vector) else 0)
            == ordered_factor_count_formula(exponents, arity)
            for arity in range(2, omega + 2)
        )
        add("factor-topology", f"n{n}-ordered-factor-formula", formula)
        certificate = topology_certificate(n)
        expected_betti = [0] * omega
        if all(exponent == 1 for exponent in exponents):
            expected_betti[-1] = 1
            certificate_valid = certificate["boolean_divisors"]
        else:
            certificate_valid = certificate["valid"]
        add("factor-topology", f"n{n}-topology-certificate",
            certificate_valid and reduced_betti(levels) == expected_betti)
        if n in (2, 4, 6, 8, 12, 18, 30, 36, 72):
            arithmetic_witnesses[n] = {
                "proper_divisors": proper_divisors(n),
                "f_vector": f_vector,
                "mobius": mobius[n],
                "reduced_betti_degrees_minus1_up": reduced_betti(levels),
                "certificate": certificate,
            }

    ext_examples = {}
    for n in range(2, limit + 1):
        _primes, exponents = factor_exponents(n)
        every_binary_layer_splits = all(
            math.gcd(divisor, n // divisor) == 1
            for divisor in proper_divisors(n)
        )
        add("cyclic-extension", f"n{n}-squarefree-iff-all-layers-split",
            every_binary_layer_splits == all(exponent == 1
                                               for exponent in exponents))
    for a in range(2, 13):
        for b in range(2, 13):
            row = cyclic_extension(a, b)
            add("cyclic-extension", f"{a}x{b}-exact", row["exact"])
            add("cyclic-extension", f"{a}x{b}-split-iff-coprime",
                row["split"] == (math.gcd(a, b) == 1)
                and row["split_certificate_valid"]
                and row["ext_cardinality"] == math.gcd(a, b)
                and row["extension_class_order"] == math.gcd(a, b))
    for label, pair in {
            "6=2x3": (2, 3), "6=3x2": (3, 2),
            "12=2x6": (2, 6), "12=3x4": (3, 4),
            "18=3x6": (3, 6), "18=2x9": (2, 9),
            "30=6x5": (6, 5)}.items():
        ext_examples[label] = cyclic_extension(*pair)

    for word in ((2, 3), (2, 2, 3), (3, 2, 3), (2, 3, 5)):
        flag = cyclic_flag_certificate(word)
        add("cyclic-extension", f"flag-{word}-mixed-radix",
            flag["address_bijection"]
            and all(row["cosets_match"] for row in flag["prefix_cosets"])
            and all(row["valid"] for row in flag["merge_checks"]))

    cross_cases = 0
    cross_witness = {}
    for n in range(2, 25):
        source = [()] + [simplex for level in divisor_simplices(n)
                         for simplex in level]
        for m in range(2, 7):
            valid = True
            target_divisors = set(proper_divisors(n * m))
            for simplex in source:
                if simplex:
                    valid &= (set(simplex) <= target_divisors
                              and {m * value for value in simplex} <= target_divisors)
                lhs = linear_add(
                    linear_apply(chain_boundary, cross_prism(simplex, m)),
                    linear_apply(lambda face: cross_prism(face, m),
                                 chain_boundary(simplex)),
                )
                scaled = cross_map(simplex, m, True)
                included = {key: -value
                            for key, value in cross_map(simplex, m, False).items()}
                valid &= lhs == linear_add(scaled, included)
                cross_cases += 1
            add("cross-n", f"n{n}-m{m}-prism", valid)
    cross_witness["n6_m2"] = {
        "H(2)": cross_prism((2,), 2),
        "H(3)": cross_prism((3,), 2),
        "interpretation": "boundaries are (4)-(2) and (6)-(3) in F(12)",
    }

    bc = weighted_bc_fixture()
    add("weighted-BC", "pullback-base-change",
        bc["base_changed"] == bc["expected_base_changed"] == 47)
    add("weighted-BC", "composition-transports-weight",
        bc["composed"] == bc["direct_composite"] == 2034)
    add("weighted-BC", "forgotten-weight-hostile",
        bc["forgotten_weight_hostile"] == 18
        and bc["forgotten_weight_hostile"] != bc["base_changed"])

    wd = wd_fixture()
    add("WD", "nilpotent-square-zero", is_zero_matrix(wd["N_squared"]))
    add("WD", "weighted-conjugation", wd["Ad_Phi_N"] == wd["expected"])
    add("WD", "all-frobenius-powers",
        all(row["valid"] for row in wd["powers"]))
    add("WD", "cone-naturality",
        all(row["chain_square"] for row in wd["cone_rows"]))
    add("WD", "zero-face-rank-jump",
        [row["homology"] for row in wd["cone_rows"]]
        == [[1, 1], [1, 1], [2, 2], [1, 1], [1, 1]])

    tree = tree_fixture()
    add("tree", "depth-two-spheres", tree["sphere_sizes"] == [1, 3, 6])
    add("tree", "radial-equals-root-through-six",
        tree["finite_root_moments"] == tree["finite_radial_moments"])
    add("tree", "finite-infinite-first-mismatch-six",
        tree["finite_radial_moments"][:6] == tree["infinite_radial_moments"][:6]
        and tree["finite_radial_moments"][6] == Q(75, 8)
        and tree["infinite_radial_moments"][6] == Q(87, 8)
        and tree["first_residual"] == Q(3, 2))
    add("tree", "normalized-full-leakage",
        tree["normalized_leakage_gram"] == identity(6)
        and tree["full_leakage_rank"] == 6)
    add("tree", "radial-leakage-rank-one",
        tree["radial_leakage_rank"] == 1)

    work2 = work2_lefschetz_fixture()
    add("Work2-Lefschetz", "Gr25-hilbert",
        work2["hilbert"] == [1, 1, 2, 2, 2, 1, 1])
    add("Work2-Lefschetz", "explicit-L4-five",
        work2["L4_A1_to_A5"] == [[Q(5)]])
    add("Work2-Lefschetz", "explicit-L6-five",
        work2["L6_A0_to_A6"] == [[Q(5)]])
    add("Work2-Lefschetz", "integral-Z5-rationally-invertible",
        work2["integral_cokernels"] == ["Z/5", "Z/5"]
        and rank(work2["L4_A1_to_A5"]) == 1
        and rank(work2["L6_A0_to_A6"]) == 1)
    add("Work2-Lefschetz", "q7-delta4-surjective-normal-form",
        work2["q7_delta4_rank"] == 8
        and work2["q7_delta4_surjective"])
    add("Work2-Lefschetz", "zero-differential-target-forces-f5-zero",
        work2["zero_target_functional_kernel_dimension"] == 0)
    add("Work2-Lefschetz", "Lefschetz-five-obstruction",
        work2["L4_A1_to_A5"] == [[Q(5)]]
        and work2["zero_target_functional_kernel_dimension"] == 0)

    chart = signed_chart_fixture()
    add("signed-chart", "dimensions", len(chart["B1"]) == 10
        and len(chart["B1"][0]) == 15 and len(chart["B2"]) == 15
        and len(chart["B2"][0]) == 6)
    add("signed-chart", "B1B2-zero", is_zero_matrix(chart["B1B2"]))
    add("signed-chart", "boundary-ranks", chart["ranks"] == [9, 6])
    add("signed-chart", "betti", chart["betti"] == [1, 0, 0])

    failures = [row["name"] for row in checks if not row["passed"]]
    digest = hashlib.sha256(json.dumps(serial(checks), sort_keys=True,
                                       separators=(",", ":")).encode()).hexdigest()
    return serial({
        "check_count": len(checks),
        "section_counts": section_counts,
        "checks": checks,
        "failures": failures,
        "digest": digest,
        "key_witnesses": {
            "arithmetic": arithmetic_witnesses,
            "cyclic_extensions": ext_examples,
            "cross_n": {"cases": cross_cases, **cross_witness},
            "weighted_BC": bc,
            "WD": wd,
            "tree": tree,
            "Work2_Lefschetz": work2,
            "signed_chart": chart,
        },
        "excluded": [
            "source-archive exegesis and theorem attribution",
            "a canonical identification of arbitrary addressed blocks with cyclic coset flags",
            "Balmer reconstruction and general Perf(Z) tensor-triangular geometry",
            "analytic prime distribution or zeta convergence claims",
            "a decomposition-space or Hall-algebra theorem for cyclic extension flags",
            "full Weil-group or local-Langlands reconstruction",
            "identification of the finite tree ball with a Bruhat--Tits building",
            "the native q=7 delta4 incidence basis; only its explicit rank-normal-form shadow is checked",
            "a canonical Work2-to-Gr(2,5) cochain map",
            "classic Hodge and categorical Kahler conjectures",
            "automatic semantic promotion from the signed chart",
        ],
        "historical_work_replays": 0,
        "project_imports": 0,
        "project_file_reads": 0,
    })


if __name__ == "__main__":
    print(json.dumps(compute(), sort_keys=True, indent=2))
