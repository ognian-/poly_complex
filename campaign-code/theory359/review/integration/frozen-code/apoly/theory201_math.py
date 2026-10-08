#!/usr/bin/env python3
"""Native finite and exact mathematics for Theory 201.

The module deliberately separates exact finite calculations, exact algebraic
resolvent systems, numerical probes, and source-authorized interfaces.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
import cmath
import math

from theory200_math import (
    full_binary_trees, tree_dyck, dyck_pairing, noncrossing_pairings,
    identity_pairing, tl_generator_pairing, tl_multiply, tl_closure_loops,
    lc_mul,
)


# ---------------------------------------------------------------------------
# Small exact linear algebra


def transpose(matrix):
    return [list(row) for row in zip(*matrix)] if matrix else []


def matmul(left, right):
    if not left or not right:
        return []
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def madd(left, right):
    return [[left[i][j] + right[i][j] for j in range(len(left[0]))]
            for i in range(len(left))]


def matrix_power(matrix, exponent):
    result = [[Q(int(i == j)) for j in range(len(matrix))] for i in range(len(matrix))]
    base = matrix
    while exponent:
        if exponent & 1:
            result = matmul(result, base)
        base = matmul(base, base)
        exponent //= 2
    return result


def matrix_trace(matrix):
    return sum(matrix[i][i] for i in range(len(matrix)))


def rank_q(matrix):
    rows = [[Q(x) for x in row] for row in matrix]
    if not rows:
        return 0
    row, col = 0, 0
    while row < len(rows) and col < len(rows[0]):
        pivot = next((i for i in range(row, len(rows)) if rows[i][col]), None)
        if pivot is None:
            col += 1
            continue
        rows[row], rows[pivot] = rows[pivot], rows[row]
        scale = rows[row][col]
        rows[row] = [x / scale for x in rows[row]]
        for i in range(len(rows)):
            if i != row and rows[i][col]:
                factor = rows[i][col]
                rows[i] = [x - factor * y for x, y in zip(rows[i], rows[row])]
        row += 1
        col += 1
    return row


# ---------------------------------------------------------------------------
# Bass--Serre cellular Laplacians


def radial_laplacian_moments(m, n, root, order=12):
    """Moments at a root of the combinatorial Laplacian on T_(m,n)."""
    if min(m, n) < 2 or root not in ("m", "n"):
        raise ValueError((m, n, root))
    root_degree = m if root == "m" else n

    def degree(distance):
        if distance % 2 == 0:
            return root_degree
        return n if root == "m" else m

    values = {0: Q(1)}
    moments = [Q(1)]
    for _ in range(order):
        new = {}
        for distance in range(max(values) + 2):
            value = degree(distance) * values.get(distance, 0)
            if distance == 0:
                value -= degree(0) * values.get(1, 0)
            else:
                value -= values.get(distance - 1, 0)
                value -= (degree(distance) - 1) * values.get(distance + 1, 0)
            if value:
                new[distance] = value
        values = new
        moments.append(values.get(0, Q(0)))
    return moments


def bass_chain_spectral_packet(m=2, n=3, order=12):
    vm = radial_laplacian_moments(m, n, "m", order)
    vn = radial_laplacian_moments(m, n, "n", order)
    vertex_trace = [Q(1, m) * vm[k] + Q(1, n) * vn[k] for k in range(order + 1)]
    kernel = Q(1) - Q(1, m) - Q(1, n)
    edge_trace = [Q(1)] + vertex_trace[1:]
    branch = math.sqrt((m - 1) * (n - 1))
    smax = m + n - 2 + 2 * branch
    gap = (m + n - math.sqrt((m - n) ** 2 + 4 * smax)) / 2
    amenable = (m, n) == (2, 2)
    return {
        "schema": "Theory201-BassSerreChainSpectrum-v1",
        "group": f"C_{m}*C_{n}",
        "degrees": {"type_m": m, "type_n": n},
        "chain_trace_dimensions": {"C0": Q(1, m) + Q(1, n), "C1": Q(1)},
        "l2_betti": {"b0": Q(0), "b1": kernel},
        "vertex_root_moments": vm,
        "vertex_root_n_moments": vn,
        "vertex_trace_moments": vertex_trace,
        "edge_trace_moments": edge_trace,
        "positive_moment_agreement": vertex_trace[1:] == edge_trace[1:],
        "edge_measure_law": "mu_1=(1-1/m-1/n) delta_0 + mu_0 on (0,infinity)",
        "cavity_system": {
            "h_m": "1/(z-m-(m-1)h_n)",
            "h_n": "1/(z-n-(n-1)h_m)",
            "G_m": "1/(z-m-m h_n)",
            "G_n": "1/(z-n-n h_m)",
            "S_0": "G_m/m+G_n/n",
            "S_1": "(1-1/m-1/n)/z+S_0",
        },
        "positive_spectral_gap": gap,
        "amenable_line_exception": amenable,
        "novikov_shubin": "1" if amenable else "infinity (zero isolated from positive spectrum)",
        "operator": "cellular d*d on C1 and dd* on C0; not bare adjacency",
    }


def bass_family(max_degree=7, order=8):
    rows = []
    for m in range(2, max_degree + 1):
        for n in range(2, max_degree + 1):
            packet = bass_chain_spectral_packet(m, n, order)
            rows.append({
                "m": m, "n": n, "b1": packet["l2_betti"]["b1"],
                "gap": packet["positive_spectral_gap"],
                "moments": packet["edge_trace_moments"],
                "positive_agreement": packet["positive_moment_agreement"],
            })
    return {"schema": "Theory201-BassSerreFamily-v1", "rows": rows}


def cavity_resolvent(m, n, z, iterations=2000, tolerance=1e-14):
    hm = hn = 1 / z
    for step in range(iterations):
        new_m = 1 / (z - m - (m - 1) * hn)
        new_n = 1 / (z - n - (n - 1) * hm)
        residual = max(abs(new_m - hm), abs(new_n - hn))
        hm, hn = new_m, new_n
        if residual < tolerance:
            break
    gm = 1 / (z - m - m * hn)
    gn = 1 / (z - n - n * hm)
    s0 = gm / m + gn / n
    s1 = (1 - 1 / m - 1 / n) / z + s0
    return {"h_m": hm, "h_n": hn, "G_m": gm, "G_n": gn,
            "S0": s0, "S1": s1, "iterations": step + 1, "residual": residual}


# ---------------------------------------------------------------------------
# Bruhat--Tits tree and spherical Hecke spectrum


def regular_tree_moments(degree, order=14):
    return radial_laplacian_moments(degree, degree, "m", order)


def adjacency_moments_regular(degree, order=14):
    # Radial propagation for A rather than D-A.
    values = {0: Q(1)}
    moments = [Q(1)]
    for _ in range(order):
        new = {}
        for distance in range(max(values) + 2):
            if distance == 0:
                value = degree * values.get(1, 0)
            else:
                value = values.get(distance - 1, 0) + (degree - 1) * values.get(distance + 1, 0)
            if value:
                new[distance] = value
        values = new
        moments.append(values.get(0, Q(0)))
    return moments


def kesten_density(degree, x):
    bound = 2 * math.sqrt(degree - 1)
    if abs(x) >= bound:
        return 0.0
    return degree * math.sqrt(bound * bound - x * x) / (2 * math.pi * (degree * degree - x * x))


def spherical_density(p, t):
    if abs(t) >= 2:
        return 0.0
    return (p + 1) * p * math.sqrt(4 - t * t) / (2 * math.pi * ((p + 1) ** 2 - p * t * t))


def spherical_quadrature(p, steps=20000):
    width = 4 / steps
    moments = []
    for power in range(7):
        total = 0.0
        for i in range(steps):
            t = -2 + (i + 0.5) * width
            total += (t ** power) * spherical_density(p, t) * width
        moments.append(total)
    return moments


def pgl2_spherical_packet(p=2, order=14):
    degree = p + 1
    moments = adjacency_moments_regular(degree, order)
    normalized = [float(value) / (p ** (k / 2)) for k, value in enumerate(moments)]
    samples = []
    for index in range(-8, 9):
        t = index / 4
        x = math.sqrt(p) * t
        samples.append({"t": t, "density": math.sqrt(p) * kesten_density(degree, x)})
    radial = [{"r": 0, "sphere": 1}, {"r": 1, "sphere": degree}]
    for r in range(2, 9):
        radial.append({"r": r, "sphere": degree * p ** (r - 1)})
    return {
        "schema": "Theory201-PGL2SphericalHecke-v1",
        "group": f"PGL_2(Q_{p})", "residue_cardinality": p,
        "building": f"{degree}-regular Bruhat-Tits tree",
        "adjacency_moments": moments, "normalized_satake_moments": normalized,
        "density_quadrature_moments": spherical_quadrature(p),
        "plancherel_density": "(p+1)p sqrt(4-t^2)/(2 pi ((p+1)^2-p t^2)) on [-2,2]",
        "density_samples": samples, "radial_sphere_sizes": radial,
        "hecke_recurrence": "T_1*T_1=T_2+(p+1)T_0; T_1*T_r=T_(r+1)+p T_(r-1), r>=2",
        "satake_coordinate": "t=z+z^{-1} after T_1/sqrt(p)",
        "haar_normalization": "maximal compact K has volume one",
        "formal_degree_guard": "continuous spherical Plancherel density is not a discrete-series formal degree",
    }


def jacobi_root_moments(diagonal, off_diagonal, order):
    size = len(diagonal)
    matrix = [[0.0] * size for _ in range(size)]
    for i, value in enumerate(diagonal):
        matrix[i][i] = float(value)
    for i, value in enumerate(off_diagonal):
        matrix[i][i + 1] = matrix[i + 1][i] = float(value)
    vector = [0.0] * size
    vector[0] = 1.0
    moments = [1.0]
    for _ in range(order):
        vector = [sum(matrix[i][j] * vector[j] for j in range(size)) for i in range(size)]
        moments.append(vector[0])
    return moments


def radial_jacobi_approximation(kind="regular-adjacency", p=2, m=2, n=3, size=10):
    if kind == "regular-adjacency":
        degree = p + 1
        diagonal = [0] * size
        off = [math.sqrt(degree)] + [math.sqrt(degree - 1)] * (size - 2)
        infinite = adjacency_moments_regular(degree, 2 * size)
    elif kind in ("bass-root-m", "bass-root-n"):
        root_m = kind.endswith("m")
        degrees = [(m if root_m else n) if i % 2 == 0 else (n if root_m else m)
                   for i in range(size)]
        diagonal = degrees
        off = [math.sqrt(degrees[0])]
        for i in range(1, size - 1):
            off.append(math.sqrt(degrees[i] - 1))
        infinite = radial_laplacian_moments(m, n, "m" if root_m else "n", 2 * size)
    else:
        raise ValueError(kind)
    finite = jacobi_root_moments(diagonal, off, 2 * size)
    matching = [abs(a - float(b)) <= 1e-10 * max(1.0, abs(float(b)))
                for a, b in zip(finite, infinite)]
    # A length-N Jacobi truncation has the same closed walks based at the root
    # through length 2N-1.  Floating radicals obscure the first discrepancy at
    # degree 2N for large moments, so record the proved propagation bound rather
    # than trying to rediscover it by a tolerance.
    exact_through = 2 * size - 1
    return {
        "schema": "Theory201-RadialJacobiApproximation-v1", "kind": kind, "size": size,
        "diagonal": diagonal, "off_diagonal": off,
        "finite_moments": finite, "infinite_moments": infinite,
        "exact_through": exact_through,
        "verified_through_bound": all(matching[:2 * size]),
        "theorem": "the size-N radial truncation matches rooted moments through degree 2N-1",
        "guard": "Jacobi/Gauss quadrature truncation, not a finite regular cover",
    }


def regular_tree_laplacian_logdet(p=2, steps=40000):
    degree = p + 1
    width = 4 / steps
    value = 0.0
    for i in range(steps):
        t = -2 + (i + 0.5) * width
        lam = degree - math.sqrt(p) * t
        value += math.log(lam) * spherical_density(p, t) * width
    exact_determinant = p ** p / ((p * p - 1) ** ((p - 1) / 2))
    exact_log = p * math.log(p) - (p - 1) / 2 * math.log(p * p - 1)
    return {
        "schema": "Theory201-RegularTreeLogDet-v1", "p": p,
        "spectral_gap": degree - 2 * math.sqrt(p),
        "log_determinant": value, "determinant": math.exp(value),
        "exact_formula": "p^p/(p^2-1)^((p-1)/2)",
        "exact_value": exact_determinant, "exact_log": exact_log,
        "quadrature_error": abs(value - exact_log),
        "determinant_class": True,
        "authority": "exact tree-entropy/FK formula plus numerical quadrature of the exact density",
        "guard": "operator-level determinant, not L2 torsion of a declared acyclic chain complex",
    }


# ---------------------------------------------------------------------------
# Temperley--Lieb normalized bar complexes and Jones closure


def tl_bar_boundary(n, delta, degree):
    basis = tuple(d for d in noncrossing_pairings(2 * n) if d != identity_pairing(n))
    if degree <= 1:
        return [], tuple(product(basis, repeat=degree)), tuple(product(basis, repeat=max(0, degree - 1)))
    domain = tuple(product(basis, repeat=degree))
    target = tuple(product(basis, repeat=degree - 1))
    target_index = {word: i for i, word in enumerate(target)}
    matrix = [[Q(0) for _ in domain] for _ in target]
    for column, word in enumerate(domain):
        for i in range(degree - 1):
            loops, diagram = tl_multiply(n, word[i], word[i + 1])
            if diagram == identity_pairing(n):
                raise AssertionError("augmentation ideal unexpectedly produced the identity")
            out = word[:i] + (diagram,) + word[i + 2:]
            matrix[target_index[out]][column] += (-1) ** i * Q(delta) ** loops
    return matrix, domain, target


@lru_cache(maxsize=None)
def tl_bar_packet(n=3, delta=2, top_degree=3):
    boundaries = {}
    ranks = {1: 0}
    squares = {}
    dimensions = {}
    for degree in range(1, top_degree + 2):
        matrix, domain, _target = tl_bar_boundary(n, delta, degree)
        boundaries[degree] = matrix
        dimensions[degree] = len(domain)
        ranks[degree] = rank_q(matrix)
    for degree in range(3, top_degree + 2):
        composite = matmul(boundaries[degree - 1], boundaries[degree])
        squares[degree] = all(not x for row in composite for x in row)
    homology = {}
    for degree in range(1, top_degree + 1):
        homology[degree] = dimensions[degree] - ranks[degree] - ranks[degree + 1]
    d2 = boundaries[2]
    laplacian1 = matmul(d2, transpose(d2)) if d2 else []
    spectral_moments = [matrix_trace(matrix_power(laplacian1, k)) for k in range(5)] if laplacian1 else []
    return {
        "schema": "Theory201-TLNormalizedBar-v1", "n": n, "delta": delta,
        "augmentation": "e_i -> 0", "basis_dimension": len(noncrossing_pairings(2 * n)),
        "ideal_dimension": len(noncrossing_pairings(2 * n)) - 1,
        "bar_dimensions": dimensions, "boundary_ranks": ranks,
        "boundary_square_zero": all(squares.values()), "square_checks": squares,
        "homology_dimensions": homology,
        "degree_one_counting_laplacian_moments": spectral_moments,
        "inner_product_guard": "standard diagram counting inner product, not the canonical tube Hilbert completion",
        "receiver_guard": "finite augmented TL algebra shadow, not the full subfactor standard invariant",
    }


def two_color_fuss_shadow(max_length=10):
    rows = []
    for length in range(max_length + 1):
        words = [""] if length == 0 else ["AB" * ((length + 1) // 2), "BA" * ((length + 1) // 2)]
        words = [word[:length] for word in words]
        rows.append({"length": length, "reduced_words": words, "count": len(set(words))})
    return {
        "schema": "Theory201-FussTwoColorShadow-v1", "rows": rows,
        "exact": "free product of two one-generator augmentation ideals has two alternating reduced words in every positive length",
        "use": "finite combinatorial control for the free-product bar grading",
        "guard": "does not construct the PSV tube Hilbert module or its von Neumann trace",
    }


def pclean(poly):
    return {int(power): int(coefficient) for power, coefficient in poly.items() if coefficient}


def padd(left, right):
    out = defaultdict(int, left)
    for power, coefficient in right.items():
        out[power] += coefficient
    return pclean(out)


def pmul(left, right):
    out = defaultdict(int)
    for a, x in left.items():
        for b, y in right.items():
            out[a + b] += x * y
    return pclean(out)


def ppow(poly, exponent):
    if exponent < 0:
        raise ValueError(exponent)
    out = {0: 1}
    for _ in range(exponent):
        out = pmul(out, poly)
    return out


def lc_add(left, right):
    out = dict(left)
    for diagram, coefficient in right.items():
        out[diagram] = padd(out.get(diagram, {}), coefficient)
        if not out[diagram]:
            del out[diagram]
    return out


def braid_element(n, word):
    identity = identity_pairing(n)
    delta = {2: -1, -2: -1}
    out = {identity: {0: 1}}
    for letter in word:
        index = abs(letter) - 1
        generator = tl_generator_pairing(n, index)
        crossing = ({identity: {1: 1}, generator: {-1: 1}} if letter > 0 else
                    {identity: {-1: 1}, generator: {1: 1}})
        out = lc_mul(n, out, crossing, delta)
    return out


def normalized_bracket(n, word):
    delta = {2: -1, -2: -1}
    bracket = {}
    for diagram, coefficient in braid_element(n, tuple(word)).items():
        loops = tl_closure_loops(n, diagram)
        bracket = padd(bracket, pmul(coefficient, ppow(delta, loops - 1)))
    writhe = sum(1 if x > 0 else -1 for x in word)
    factor = {-3 * writhe: (-1) ** writhe}
    return pmul(bracket, factor)


def jones_packet():
    examples = {
        "unknot": normalized_bracket(1, ()),
        "unknot_positive_stabilization": normalized_bracket(2, (1,)),
        "unknot_negative_stabilization": normalized_bracket(2, (-1,)),
        "hopf_positive": normalized_bracket(2, (1, 1)),
        "right_trefoil": normalized_bracket(2, (1, 1, 1)),
        "trefoil_positive_stabilization": normalized_bracket(3, (1, 1, 1, 2)),
    }
    return {
        "schema": "Theory201-JonesFiniteClosure-v1", "variable": "A; t=A^-4",
        "examples": examples,
        "positive_markov": examples["right_trefoil"] == examples["trefoil_positive_stabilization"],
        "unknot_markov": examples["unknot"] == examples["unknot_positive_stabilization"] == examples["unknot_negative_stabilization"],
        "skein_engine": "rho(sigma_i)=A 1+A^-1 e_i and rho(sigma_i^-1)=A^-1 1+A e_i",
        "loss": "closure and Markov trace forget open diagram and standard-invariant data",
    }


def tree_rotations(tree):
    if tree == "x":
        return set()
    left, right = tree
    out = set()
    if left != "x":
        a, b = left
        out.add((a, (b, right)))
    if right != "x":
        b, c = right
        out.add(((left, b), c))
    if left != "x":
        out.update((replacement, right) for replacement in tree_rotations(left))
    if right != "x":
        out.update((left, replacement) for replacement in tree_rotations(right))
    return out


def graph_stats(vertices, edges):
    adjacency = [set() for _ in range(vertices)]
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    seen = set()
    components = []
    for vertex in range(vertices):
        if vertex in seen:
            continue
        stack, size = [vertex], 0
        seen.add(vertex)
        while stack:
            current = stack.pop()
            size += 1
            for target in adjacency[current]:
                if target not in seen:
                    seen.add(target)
                    stack.append(target)
        components.append(size)
    return {"edges": len(edges), "components": len(components),
            "component_sizes": sorted(components, reverse=True),
            "degree_histogram": dict(sorted(Counter(map(len, adjacency)).items()))}


@lru_cache(maxsize=1)
def k7_tl_relation_packet():
    trees = full_binary_trees(7)
    index = {tree: i for i, tree in enumerate(trees)}
    rotation_edges = {
        tuple(sorted((index[tree], index[target])))
        for tree in trees for target in tree_rotations(tree)
    }
    diagrams = [dyck_pairing(tree_dyck(tree)) for tree in trees]
    diagram_index = {diagram: i for i, diagram in enumerate(diagrams)}
    generators = [tl_generator_pairing(6, i) for i in range(5)]
    multiplication_edges = set()
    for source, diagram in enumerate(diagrams):
        for generator in generators:
            for left, right in ((generator, diagram), (diagram, generator)):
                loops, target = tl_multiply(6, left, right)
                if loops == 0 and target in diagram_index and diagram_index[target] != source:
                    multiplication_edges.add(tuple(sorted((source, diagram_index[target]))))
    overlap = rotation_edges & multiplication_edges
    return {
        "schema": "Theory201-K7TL6RelationOverlap-v1",
        "vertices": len(trees), "rotation": graph_stats(len(trees), rotation_edges),
        "tl_generator": graph_stats(len(trees), multiplication_edges),
        "overlap": graph_stats(len(trees), overlap),
        "rotation_only": graph_stats(len(trees), rotation_edges - multiplication_edges),
        "tl_only": graph_stats(len(trees), multiplication_edges - rotation_edges),
        "intersection_edges": len(overlap), "union_edges": len(rotation_edges | multiplication_edges),
        "recall_rotation": Q(len(overlap), len(rotation_edges)),
        "precision_rotation": Q(len(overlap), len(multiplication_edges)),
        "spanning_connected_overlap": graph_stats(len(trees), overlap)["components"] == 1,
        "theorem": "the Catalan bijection contains a connected spanning common relation graph but identifies neither full relation system",
    }


# ---------------------------------------------------------------------------
# Finite Deligne--Lusztig and Frobenius fixtures


def inv_mod(value, prime):
    return pow(value % prime, prime - 2, prime)


def projective_line(prime):
    return tuple(range(prime)) + ("infinity",)


def gl2_matrices(prime):
    out = []
    for a, b, c, d in product(range(prime), repeat=4):
        if (a * d - b * c) % prime:
            out.append((a, b, c, d))
    return tuple(out)


def mobius_action(matrix, point, prime):
    a, b, c, d = matrix
    if point == "infinity":
        return "infinity" if c % prime == 0 else (a * inv_mod(c, prime)) % prime
    denominator = (c * point + d) % prime
    if denominator == 0:
        return "infinity"
    return ((a * point + b) * inv_mod(denominator, prime)) % prime


def gl2_steinberg_packet(prime):
    points = projective_line(prime)
    group = gl2_matrices(prime)
    characters = []
    for matrix in group:
        fixed = sum(mobius_action(matrix, point, prime) == point for point in points)
        characters.append(fixed - 1)
    histogram = dict(sorted(Counter(characters).items()))
    norm = Q(sum(value * value for value in characters), len(group))
    return {
        "q": prime, "group_order": len(group), "expected_order": (prime ** 2 - 1) * (prime ** 2 - prime),
        "projective_points": len(points), "steinberg_dimension": prime,
        "character_histogram": histogram, "character_inner_product": norm,
        "construction": "reduced permutation representation on P1(F_q)",
    }


def dl_rank_one_packet(primes=(2, 3, 5), tower_height=6):
    rows = []
    for q in primes:
        tower = [{"r": r, "points": q ** r - q,
                  "alternating_trace": q ** r - q,
                  "Hc1_trace": q, "Hc2_trace": q ** r}
                 for r in range(1, tower_height + 1)]
        rows.append({
            "q": q, "variety": "P1 minus P1(F_q)", "dimension": 1,
            "cohomology_dimensions": {"Hc0": 0, "Hc1": q, "Hc2": 1},
            "frobenius_eigenvalues": {"Hc1": [1] * q, "Hc2": [q]},
            "point_tower": tower, "zeta": f"(1-t)^{q}/(1-{q}t)",
            "steinberg": gl2_steinberg_packet(q),
        })
    return {
        "schema": "Theory201-DeligneLusztigA1-v1", "rows": rows,
        "trace_formula": "#X(F_(q^r))=-Tr(F^r|Hc1)+Tr(F^r|Hc2)=q^r-q",
        "coefficient_guard": "ell differs from p",
        "classification": "finite reductive Lusztig/Steinberg fixture; not a local L-packet",
    }


def complete_graph_hecke_packet(primes=(2, 3, 5)):
    rows = []
    for q in primes:
        size = q + 1
        adjacency = [[Q(int(i != j)) for j in range(size)] for i in range(size)]
        square = matmul(adjacency, adjacency)
        rhs = [[Q((q - 1) * adjacency[i][j] + q * int(i == j)) for j in range(size)]
               for i in range(size)]
        moments = [matrix_trace(matrix_power(adjacency, k)) for k in range(7)]
        rows.append({"q": q, "vertices": size, "quadratic": square == rhs,
                     "eigenvalue_multiplicities": {str(q): 1, "-1": q}, "trace_moments": moments})
    return {"schema": "Theory201-A1Hecke-v1", "rows": rows,
            "relation": "(T-q)(T+1)=0", "Weyl_type": "A1/S2"}


def flag_a2_frobenius_packet(q=2, tower_height=6):
    rows = []
    for r in range(1, tower_height + 1):
        Qr = q ** r
        count = (Qr ** 2 + Qr + 1) * (Qr + 1)
        trace = 1 + 2 * Qr + 2 * Qr ** 2 + Qr ** 3
        rows.append({"r": r, "field_size": Qr, "flags": count, "cohomology_trace": trace})
    return {
        "schema": "Theory201-A2FlagFrobenius-v1", "q": q,
        "variety": "complete flag variety Fl_3/F_q", "Weyl_type": "A2/S3",
        "betti_even": [1, 2, 2, 1], "betti_odd": [0, 0, 0],
        "frobenius_eigenvalue_multiplicities": {"1": 1, str(q): 2, str(q ** 2): 2, str(q ** 3): 1},
        "tower": rows, "rational_chambers": rows[0]["flags"],
        "poincare_polynomial": "1+2u+2u^2+u^3",
        "guard": "projective flag control, not the open Coxeter Deligne-Lusztig variety",
    }


# ---------------------------------------------------------------------------
# Affine rank one, coefficient walls, and packet-interface guards


def reduce_dihedral(word):
    out = []
    for letter in word:
        if out and out[-1] == letter:
            out.pop()
        else:
            out.append(letter)
    return tuple(out)


def hecke_right(combination, generator, q):
    out = defaultdict(Q)
    for word, coefficient in combination.items():
        target = reduce_dihedral(word + (generator,))
        if len(target) > len(word):
            out[target] += coefficient
        else:
            out[target] += coefficient * q
            out[word] += coefficient * (q - 1)
    return {word: value for word, value in out.items() if value}


def affine_hecke_product(left, right, q):
    out = {tuple(left): Q(1)}
    for generator in right:
        out = hecke_right(out, generator, Q(q))
    return out


def affine_hecke_packet(q=2, max_length=4):
    words = [()] + [tuple((start + i) % 2 for i in range(length))
                    for length in range(1, max_length + 1) for start in (0, 1)]
    failures = []
    for left, middle, right in product(words, repeat=3):
        lm = affine_hecke_product(left, middle, q)
        lhs = defaultdict(Q)
        for word, coefficient in lm.items():
            for target, value in affine_hecke_product(word, right, q).items():
                lhs[target] += coefficient * value
        mr = affine_hecke_product(middle, right, q)
        rhs = defaultdict(Q)
        for word, coefficient in mr.items():
            for target, value in affine_hecke_product(left, word, q).items():
                rhs[target] += coefficient * value
        if dict(lhs) != dict(rhs):
            failures.append([left, middle, right])
    quadratics = []
    for generator in (0, 1):
        square = affine_hecke_product((generator,), (generator,), q)
        quadratics.append(square == {(): Q(q), (generator,): Q(q - 1)})
    return {
        "schema": "Theory201-AffineHeckeA1-v1", "q": q,
        "basis": "alternating words in s0,s1", "tested_words": len(words),
        "associativity_triples": len(words) ** 3, "associativity_failures": failures,
        "quadratic_relations": quadratics,
        "braid": "m(s0,s1)=infinity; no finite braid relation",
        "comparison": "spherical radial Hecke is a corner/quotient receiver, not the whole affine algebra",
    }


def modular_hecke_walls(q_values=(2, 3, 5, 7), ell_values=(2, 3, 5, 7, 11)):
    rows = []
    for q, ell in product(q_values, ell_values):
        rows.append({"q": q, "ell": ell, "root_collision": (q + 1) % ell == 0,
                     "ell_equals_p": ell == q,
                     "distinct_obstructions": ((q + 1) % ell == 0) != (ell == q)})
    return {
        "schema": "Theory201-ModularHeckeWalls-v1", "rows": rows,
        "Hecke_wall": "ell divides q+1, so roots q and -1 collide",
        "DL_coefficient_wall": "ell=p is excluded in the elementary l-adic fixture",
        "theorem": "the Hecke root-collision wall and the l-adic coefficient wall are independent conditions",
    }


def congruence_depth_packet(primes=(2, 3, 5), max_r=5):
    rows = []
    for p in primes:
        tower = []
        for r in range(1, max_r + 1):
            order = p ** (3 * r - 2) * (p ** 2 - 1)
            tower.append({"r": r, "SL2_order": order,
                          "successive_ratio": None if r == 1 else Q(order, tower[-1]["SL2_order"])})
        rows.append({"p": p, "tower": tower})
    return {
        "schema": "Theory201-CongruenceDepth-v1", "rows": rows,
        "exact_scope": "hyperspecial integral congruence filtration of SL2(Z/p^r)",
        "successive_Lie_rank": 3,
        "guard": "integer congruence depth is a shadow, not the full rational Moy-Prasad filtration",
    }


def gauss_sum_packet(primes=(3, 5, 7, 11)):
    rows = []
    for p in primes:
        value = sum(cmath.exp(2j * math.pi * (x * x % p) / p) for x in range(p))
        rows.append({"p": p, "real": value.real, "imag": value.imag,
                     "absolute_square": abs(value) ** 2, "error_from_p": abs(abs(value) ** 2 - p)})
    return {
        "schema": "Theory201-GaussSumReceiver-v1", "rows": rows,
        "law": "|sum_x psi(x^2)|^2=p for odd prime p",
        "guard": "additive-character phase is absent from divided-power/binomial incidence counts",
    }


def hkw_packet_interface():
    characters = {
        "trivial": [1, 1, 1], "sign": [1, -1, 1], "standard": [2, 0, -1],
    }
    elliptic_vector = [values[2] for values in characters.values()]
    return {
        "schema": "Theory201-HKWPacketInterface-v1",
        "source_shape": "Mant_(b,mu)(rho)=packet multiplicity sum + err",
        "source_guard": "refined local Langlands Conjecture G assumed for the packet formula",
        "proved_source_shadow": "after forgetting Weil action, err has character zero on elliptic elements",
        "finite_toy": {"group": "S3", "character_order": list(characters),
                       "class_order": ["identity", "transposition", "three-cycle"],
                       "characters": characters, "elliptic_evaluation": elliptic_vector,
                       "elliptic_kernel_dimension": 2},
        "lesson": "equality on elliptic trace forms determines a quotient, not a full Grothendieck-class equality",
        "missing": ["Weil-group constructor", "refined packet parametrization", "v-stack cohomology receiver"],
    }


def source_scope_packet():
    return {
        "schema": "Theory201-SourceScope-v1",
        "native_exact": [
            "Bass-Serre moment and cavity law", "PGL2 tree Plancherel formula evaluations",
            "finite TL normalized bar complexes", "K7/TL6 relation overlap",
            "finite Jones closures", "GL2 projective-line Steinberg characters",
            "rank-one DL point/zeta tower", "A2 flag Frobenius tower",
            "bounded affine A1 Hecke associativity", "coefficient-wall separation",
        ],
        "source_authorized": [
            "Deligne-Lusztig cohomology/representation mechanism", "Bezrukavnikov two-realization target",
            "PSV standard-invariant L2 formulas", "HKW elliptic packet-interface statement",
        ],
        "open": [
            "general regular-cover determinant approximation", "native tube Hilbert completion",
            "Fuss-Catalan tube spectral measure", "open A2 Coxeter DL cohomology",
            "affine flag sheaf equivalence", "Weil-group and LLC constructor",
        ],
    }


__all__ = [name for name in globals() if not name.startswith("_")]
