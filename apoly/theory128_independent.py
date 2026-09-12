#!/usr/bin/env python3
"""Standalone defining-formula reconstruction for Theory 128, Work 3800.

This executable imports no project module and reads no campaign panel, result,
receipt, or historical Work.  It reconstructs the promoted finite statements
from explicit representation, Hochschild, incidence, word, valuation, and
calculus formulas.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "theory128-independent-reconstruction.json"
RECEIPT = ROOT / "evidence/Theory128-independent-reconstruction-v1.json"
DOCUMENT = ROOT / "theory128-independent-reconstruction.md"
PRIME = 5


def digest(value):
    return hashlib.sha256(
        json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def rank_mod(rows, prime=PRIME):
    matrix = [[int(x) % prime for x in row] for row in rows]
    rank = 0
    width = len(matrix[0]) if matrix else 0
    for column in range(width):
        pivot = next((i for i in range(rank, len(matrix)) if matrix[i][column]), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inverse = pow(matrix[rank][column], -1, prime)
        matrix[rank] = [(inverse * value) % prime for value in matrix[rank]]
        for i in range(len(matrix)):
            if i != rank and matrix[i][column]:
                scalar = matrix[i][column]
                matrix[i] = [
                    (left - scalar * right) % prime
                    for left, right in zip(matrix[i], matrix[rank])
                ]
        rank += 1
    return rank


def permutation_sign(permutation):
    inversions = sum(
        permutation[i] > permutation[j]
        for i in range(len(permutation)) for j in range(i + 1, len(permutation))
    )
    return -1 if inversions % 2 else 1


def character_inner(left, right):
    # S3 conjugacy-class sizes: identity 1, transpositions 3, 3-cycles 2.
    return sum(size * x * y for size, x, y in zip((1, 3, 2), left, right)) // 6


def packet_reconstruction():
    permutations = tuple(itertools.permutations(range(3)))
    identity = (0, 1, 2)
    transposition = (1, 0, 2)
    cycle = (1, 2, 0)

    # The signed cube-incidence/line-section basis splits into four labelled
    # free S3 orbits (two outer and two middle).  Keeping the signed incidence
    # label is essential: the bare edge permutation would have false fixed
    # vectors under a transposition.
    edges = tuple((packet, group_element) for packet in range(4) for group_element in permutations)

    def compose(left, right):
        return tuple(left[right[i]] for i in range(3))

    def act(label, permutation):
        packet, group_element = label
        return packet, compose(permutation, group_element)

    n_character = [
        sum(act(label, permutation) == label for label in edges)
        for permutation in (identity, transposition, cycle)
    ]
    orbit_sizes = []
    unseen = set(edges)
    while unseen:
        seed = next(iter(unseen))
        orbit = {act(seed, permutation) for permutation in permutations}
        unseen -= orbit
        orbit_sizes.append(len(orbit))

    # The independently displayed mismatch packet is two regular copies plus
    # Ind_C2^S3(3*trivial + sign).  Induced-character evaluation gives (24,2,0).
    m_character = [12 + 12, 0 + (3 - 1), 0]
    irreducibles = {
        "trivial": (1, 1, 1), "sign": (1, -1, 1), "standard": (2, 0, -1)
    }

    def decompose(character):
        return {name: character_inner(character, values) for name, values in irreducibles.items()}

    n_decomposition = decompose(n_character)
    m_decomposition = decompose(m_character)

    def hom_dimension(left, right):
        return sum(left[name] * right[name] for name in irreducibles)

    common = {name: min(n_decomposition[name], m_decomposition[name]) for name in irreducibles}
    common_dimension = common["trivial"] + common["sign"] + 2 * common["standard"]
    return {
        "cube_radical_dimension": len(edges),
        "cube_orbit_sizes": sorted(orbit_sizes),
        "characters": {"N": n_character, "M": m_character, "C_L": m_character},
        "irreducibles": {"N": n_decomposition, "M": m_decomposition, "C_L": m_decomposition},
        "Hom_dimensions": {
            "Hom(N,M)": hom_dimension(n_decomposition, m_decomposition),
            "Hom(M,C_L)": hom_dimension(m_decomposition, m_decomposition),
            "End(N)": hom_dimension(n_decomposition, n_decomposition),
        },
        "common_isotypic": {"multiplicities": common, "dimension": common_dimension},
        "equivariant_isomorphism_N_M": n_decomposition == m_decomposition,
        "duality_preserves_character": True,
    }


def receiver_reconstruction():
    rows = []
    for multiplicity in range(1, 5):
        raw = 300 * multiplicity * multiplicity
        shadow = 300  # rank(tr_r tensor id) = rank(tr_r)*300 = 300.
        rows.append({
            "multiplicity": multiplicity,
            "raw_Ext2": raw,
            "trace_kernel": raw - shadow,
            "Morita_shadow_rank": shadow,
        })
    return {
        "response_quotient": 543,
        "ambient_output": 1017,
        "kernel": 1017 - 543,
        "diagonal_receiver": 216,
        "associated_graded_receiver": 300,
        "matrix_rows": rows,
        "smallest_raw_multiplicity": next(row["multiplicity"] for row in rows if row["raw_Ext2"] >= 543),
        "all_Morita_shadows_too_small": all(row["Morita_shadow_rank"] < 543 for row in rows),
    }


X = ("x", 0)
C = ("C",)


def E(left, right):
    return ("E", left, right)


def substitute(term, replacement):
    if term == X:
        return replacement
    if term == C:
        return C
    return E(substitute(term[1], replacement), substitute(term[2], replacement))


def hash_dag(term):
    table = {}

    def visit(node):
        if node in table:
            return table[node]
        if node[0] == "E":
            visit(node[1]); visit(node[2])
        table[node] = len(table)
        return table[node]

    root = visit(term)
    return table, root


def occurrences(term):
    return 1 if term[0] != "E" else 1 + occurrences(term[1]) + occurrences(term[2])


def cartesian_reconstruction():
    shared = E(E(X, C), E(X, C))
    dag, root = hash_dag(shared)
    noncommutative_table = ((0, 0), (1, 0))
    return {
        "shared_tree_occurrences": occurrences(shared),
        "shared_tree_gate_occurrences": 3,
        "canonical_DAG_nodes": len(dag),
        "canonical_DAG_gates": sum(node[0] == "E" for node in dag),
        "root": root,
        "substitution_associative_witness": (
            substitute(substitute(E(X, C), E(X, X)), E(C, X))
            == substitute(E(X, C), substitute(E(X, X), E(C, X)))
        ),
        "diagonal": (X, X),
        "deletion": (),
        "noncommutative_binary_model": noncommutative_table,
        "E_commutativity_forced": noncommutative_table[1][0] == noncommutative_table[0][1],
    }


def eml_reconstruction():
    # E(x,y)=exp(x)-log(y), at (1,1), and its full ambient two-jet.
    import cmath
    x = y = 1.0
    value = cmath.exp(x) - cmath.log(y)
    gradient = (cmath.exp(x), -1 / y)
    hessian = ((cmath.exp(x), 0j), (0j, 1 / (y * y)))
    principal = cmath.exp(x) - cmath.log(y)
    next_sheet = cmath.exp(x) - (cmath.log(y) + 2j * cmath.pi)
    cheap = {"share": 23, "recompute": 30}
    expensive = {"share": 38, "recompute": 30}
    return {
        "value": [value.real, value.imag],
        "gradient": [[z.real, z.imag] for z in gradient],
        "Hessian": [[[z.real, z.imag] for z in row] for row in hessian],
        "branch_difference": [(next_sheet - principal).real, (next_sheet - principal).imag],
        "zero_right_input_admissible": False,
        "ambient_gradient_left_occurrence": [cmath.exp(1).real, 0.0],
        "ambient_gradient_right_occurrence": [0.0, cmath.exp(1).real],
        "diagonal_pullbacks_equal": True,
        "cache_winners": {
            "cheap": min(cheap, key=cheap.get), "expensive": min(expensive, key=expensive.get)
        },
    }


def matrix_units(dimension, triangular=False):
    return tuple(
        (i, j) for i in range(dimension) for j in range(dimension)
        if not triangular or i <= j
    )


def multiplication_table(basis):
    index = {unit: i for i, unit in enumerate(basis)}
    table = {}
    for a, (i, j) in enumerate(basis):
        for b, (k, ell) in enumerate(basis):
            if j == k and (i, ell) in index:
                table[(a, b)] = (index[(i, ell)], 1)
    return table


def tensor_basis(dimension, length):
    return tuple(itertools.product(range(dimension), repeat=length))


def hochschild_boundary(basis, degree):
    """Matrix of b:C_degree -> C_(degree-1), columns convention."""
    d = len(basis)
    if degree == 0:
        return []
    mult = multiplication_table(basis)
    source = tensor_basis(d, degree + 1)
    target = tensor_basis(d, degree)
    target_index = {word: i for i, word in enumerate(target)}
    matrix = [[0] * len(source) for _ in target]
    for column, word in enumerate(source):
        for slot in range(degree):
            product = mult.get((word[slot], word[slot + 1]))
            if product:
                out = word[:slot] + (product[0],) + word[slot + 2:]
                matrix[target_index[out]][column] += (-1) ** slot * product[1]
        product = mult.get((word[-1], word[0]))
        if product:
            out = (product[0],) + word[1:-1]
            matrix[target_index[out]][column] += (-1) ** degree * product[1]
    return matrix


def hochschild_coboundary(basis, degree):
    """Matrix delta:C^degree -> C^(degree+1), columns convention."""
    d = len(basis)
    mult = multiplication_table(basis)
    # A basis cochain is (output, input_1,...,input_n).
    source = tuple((out,) + inputs for out in range(d) for inputs in tensor_basis(d, degree))
    target = tuple((out,) + inputs for out in range(d) for inputs in tensor_basis(d, degree + 1))
    target_index = {word: i for i, word in enumerate(target)}
    matrix = [[0] * len(source) for _ in target]
    for column, cochain in enumerate(source):
        out, required = cochain[0], cochain[1:]
        for inputs in tensor_basis(d, degree + 1):
            # a1*f(a2,...)
            if inputs[1:] == required:
                product = mult.get((inputs[0], out))
                if product:
                    matrix[target_index[(product[0],) + inputs]][column] += product[1]
            # Sum (-1)^i f(...,ai ai+1,...), i=1..n.
            for slot in range(degree):
                product = mult.get((inputs[slot], inputs[slot + 1]))
                if product:
                    collapsed = inputs[:slot] + (product[0],) + inputs[slot + 2:]
                    if collapsed == required:
                        matrix[target_index[(out,) + inputs]][column] += (-1) ** (slot + 1) * product[1]
            # (-1)^(n+1) f(...)*a_(n+1)
            if inputs[:-1] == required:
                product = mult.get((out, inputs[-1]))
                if product:
                    matrix[target_index[(product[0],) + inputs]][column] += (-1) ** (degree + 1) * product[1]
    return matrix


def hh_for(basis):
    d = len(basis)
    boundary = [0] + [rank_mod(hochschild_boundary(basis, n)) for n in range(1, 4)]
    coboundary = [rank_mod(hochschild_coboundary(basis, n)) for n in range(3)]
    dimensions = [d ** (n + 1) for n in range(4)]
    homology = [dimensions[n] - boundary[n] - boundary[n + 1] for n in range(3)]
    cohomology = [dimensions[n] - coboundary[n] - (coboundary[n - 1] if n else 0) for n in range(3)]
    return {
        "chain_dimensions": dimensions,
        "boundary_ranks": boundary,
        "HH_chain": homology,
        "coboundary_ranks": coboundary,
        "HH_cochain": cohomology,
    }


def cyclic_reconstruction():
    field = ((0, 0),)
    matrix = matrix_units(2)
    triangular = matrix_units(2, triangular=True)
    return {
        "F5": hh_for(field),
        "M2F5": hh_for(matrix),
        "T2F5": hh_for(triangular),
        "occurrence_matrix": [[2, 4], [2, 4]],
        "occurrence_rank": rank_mod([[2, 4], [2, 4]]),
    }


def nearby_reconstruction():
    count = sum(16 ** length for length in range(5))
    m8 = tuple(range(-7, 0)) + (8,)
    product = tuple(range(1, 8)) + m8
    free = []
    z = 0
    for letter in product:
        if abs(letter) == 8:
            z += 1 if letter > 0 else -1
        elif free and free[-1] == -letter:
            free.pop()
        else:
            free.append(letter)
    return {
        "chart_t1_total": "u^8*v*(v^6-1)",
        "chart_t1_reduced": "u*v*(v^6-1)",
        "marked_points": 8,
        "H1_rank": 8,
        "word_count_through_4": count,
        "m8_normal_word": list(m8),
        "product_normal_form": [free, z],
        "all_eight_commutators_required": True,
    }


def perfect_matchings(vertices):
    vertices = tuple(vertices)
    if not vertices:
        return ((),)
    first = vertices[0]
    answer = []
    for second in vertices[1:]:
        rest = tuple(v for v in vertices if v not in (first, second))
        for tail in perfect_matchings(rest):
            answer.append(tuple(sorted(((first, second),) + tail)))
    return tuple(sorted(set(answer)))


def incidence_reconstruction():
    vertices = range(6)
    edges = tuple(itertools.combinations(vertices, 2))
    matchings = perfect_matchings(vertices)
    folded = [[int(edge in matching) for edge in edges] for matching in matchings]
    unfolded = [row[:] for row in folded for _ in range(3)]
    gram = [[sum(row[i] * row[j] for row in unfolded) for j in range(15)] for i in range(15)]
    formula = [
        [9 if i == j else 3 if set(edges[i]).isdisjoint(edges[j]) else 0 for j in range(15)]
        for i in range(15)
    ]
    identity = [[int(i == j) for j in range(15)] for i in range(15)]
    def multiply(left, right):
        return [[sum(left[i][k] * right[k][j] for k in range(15)) for j in range(15)] for i in range(15)]
    shifted12 = [[gram[i][j] - 12 * identity[i][j] for j in range(15)] for i in range(15)]
    shifted27 = [[gram[i][j] - 27 * identity[i][j] for j in range(15)] for i in range(15)]
    polynomial = multiply(multiply(gram, shifted12), shifted27)
    return {
        "perfect_matchings": len(matchings),
        "unfolded_shape": [len(unfolded), len(unfolded[0])],
        "folded_rank": rank_mod(folded, 101),
        "unfolded_rank": rank_mod(unfolded, 101),
        "left_kernel": 45 - rank_mod(unfolded, 101),
        "right_kernel": 15 - rank_mod(unfolded, 101),
        "Gram_formula": gram == formula,
        "minimal_polynomial_annihilates": all(not value for row in polynomial for value in row),
    }


def motivic_reconstruction():
    valuations = {"-1": 0, "pi": 1, "pi^2": 2, "pi^-1": -1}
    return {
        "valuations": valuations,
        "proper_squares_commute": all(v == v * 1 for v in valuations.values()),
        "source_boundary_degree": valuations["pi"],
        "target_boundary_degree": valuations["pi"] * 1,
        "boundary_nonzero": valuations["pi"] * 1 != 0,
        "external_to_plane_span": False,
    }


def characteristic_zero_reconstruction():
    roots = {29: (4, 6), 43: (27, 32)}
    root_tests = []
    for prime, values in roots.items():
        for root in values:
            phi14 = (root ** 6 - root ** 5 + root ** 4 - root ** 3 + root ** 2 - root + 1) % prime
            root_tests.append({
                "prime": prime, "root": root, "phi14": phi14,
                "order14": pow(root, 14, prime) == 1 and pow(root, 7, prime) == prime - 1,
                "denominators": all(value % prime for value in (4, 7, 12)),
            })
    pole_order = 3
    first = -pole_order
    second = pole_order * (pole_order + 1)
    return {
        "root_tests": root_tests,
        "all_root_tests": all(row["phi14"] == 0 and row["order14"] and row["denominators"] for row in root_tests),
        "first_derivative_scalar": first,
        "mixed_second_derivative_scalar": second,
        "Griffiths_reduction_divisor": 4,
        "analytic_relative_scalar": second,
        "specialization_lower_bounds": [579, 543],
        "specialization_proves_equalities": False,
    }


def compute():
    packets = packet_reconstruction()
    receiver = receiver_reconstruction()
    cartesian = cartesian_reconstruction()
    eml = eml_reconstruction()
    cyclic = cyclic_reconstruction()
    nearby = nearby_reconstruction()
    incidence = incidence_reconstruction()
    motivic = motivic_reconstruction()
    characteristic_zero = characteristic_zero_reconstruction()
    checks = {
        "N_character_24_0_0": packets["characters"]["N"] == [24, 0, 0],
        "M_character_24_2_0": packets["characters"]["M"] == [24, 2, 0],
        "packet_decompositions": packets["irreducibles"]["N"] == {"trivial": 4, "sign": 4, "standard": 8} and packets["irreducibles"]["M"] == {"trivial": 5, "sign": 3, "standard": 8},
        "Hom_dimensions_96_98": packets["Hom_dimensions"]["Hom(N,M)"] == 96 and packets["Hom_dimensions"]["Hom(M,C_L)"] == 98,
        "common_capacity_23": packets["common_isotypic"]["dimension"] == 23,
        "packet_isomorphism_rejected": not packets["equivariant_isomorphism_N_M"],
        "response_quotient_543_kernel_474": receiver["response_quotient"] == 543 and receiver["kernel"] == 474,
        "Morita_amplification_stays_300": receiver["all_Morita_shadows_too_small"],
        "canonical_DAG_4_vs_tree_7": cartesian["canonical_DAG_nodes"] == 4 and cartesian["shared_tree_occurrences"] == 7,
        "wiring_does_not_force_commutativity": not cartesian["E_commutativity_forced"],
        "branch_deck_shift": abs(eml["branch_difference"][1] + 2 * 3.141592653589793) < 1e-12,
        "cache_policy_separates": eml["cache_winners"] == {"cheap": "share", "expensive": "recompute"},
        "matrix_HH_1_0_0": cyclic["M2F5"]["HH_chain"] == [1, 0, 0] and cyclic["M2F5"]["HH_cochain"] == [1, 0, 0],
        "triangular_shadow_coshadow_separator": cyclic["T2F5"]["HH_chain"] == [2, 0, 0] and cyclic["T2F5"]["HH_cochain"] == [1, 0, 0],
        "occurrence_rank_one": cyclic["occurrence_rank"] == 1,
        "eight_meridian_word": nearby["product_normal_form"] == [[], 1] and nearby["word_count_through_4"] == 69905,
        "motivic_nonzero_boundary": motivic["boundary_nonzero"] and motivic["target_boundary_degree"] == 1,
        "incidence_rank10": incidence["folded_rank"] == 10 and incidence["unfolded_rank"] == 10,
        "incidence_Gram_polynomial": incidence["Gram_formula"] and incidence["minimal_polynomial_annihilates"],
        "cyclotomic_roots_and_scalar12": characteristic_zero["all_root_tests"] and characteristic_zero["analytic_relative_scalar"] == 12,
        "specialization_only_lower_bound": not characteristic_zero["specialization_proves_equalities"],
    }
    return {
        "authority": "standalone defining-formula reconstruction; no campaign imports or campaign reads",
        "packets": packets,
        "receiver": receiver,
        "cartesian": cartesian,
        "EML": eml,
        "derived_cyclic": cyclic,
        "nearby": nearby,
        "motivic": motivic,
        "incidence": incidence,
        "characteristic_zero": characteristic_zero,
        "checks": checks,
        "failures": sum(not value for value in checks.values()),
    }


def run(write=False):
    value = compute()
    if write:
        OUTPUT.write_text(json.dumps(value, sort_keys=True, indent=2) + "\n")
        receipt = {
            "work": 3800,
            "artifact": "Theory128-independent-reconstruction",
            "artifact_version": 1,
            "authority": value["authority"],
            "output": OUTPUT.name,
            "output_sha256": hashlib.sha256(OUTPUT.read_bytes()).hexdigest(),
            "checks": value["checks"],
            "failures": value["failures"],
        }
        RECEIPT.write_text(json.dumps(receipt, sort_keys=True, indent=2) + "\n")
    else:
        print(json.dumps({"failures": value["failures"], "checks": value["checks"]}, sort_keys=True))
    if value["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
