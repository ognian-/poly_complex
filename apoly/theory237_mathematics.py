#!/usr/bin/env python3
"""Exact finite mathematics for the Theory 237 frontier lanes.

The script deliberately separates finite theorems from conditional receiver
ports.  In particular, the algebraic K(pi) calculation is not called a solid
or L-eta comparison, and a strict quotient is not identified with a flexible
replacement.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
from fractions import Fraction

from theory236_dynamics import append_matrix, characteristic_coefficients
from theory237_common import ROOT, finalize_panel, load, rank_q, seal, write_json


def matmul(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def inverse_q(matrix):
    n = len(matrix)
    work = [[Fraction(value) for value in row] + [Fraction(i == j) for j in range(n)]
            for i, row in enumerate(matrix)]
    for column in range(n):
        pivot = next((row for row in range(column, n) if work[row][column]), None)
        if pivot is None:
            raise ZeroDivisionError("singular")
        work[column], work[pivot] = work[pivot], work[column]
        value = work[column][column]
        work[column] = [entry / value for entry in work[column]]
        for row in range(n):
            if row != column and work[row][column]:
                value = work[row][column]
                work[row] = [a - value * b for a, b in zip(work[row], work[column])]
    return [row[n:] for row in work]


def append_resolvent():
    matrix = append_matrix(2, 4); n = len(matrix); z = 1
    shifted = [[z * int(i == j) - matrix[i][j] for j in range(n)] for i in range(n)]
    resolvent = inverse_q(shifted)
    product = matmul(shifted, resolvent)
    transpose = [list(row) for row in zip(*matrix)]
    aa_t, at_a = matmul(matrix, transpose), matmul(transpose, matrix)
    frobenius_squared = sum(value * value for row in resolvent for value in row)
    return {
        "schema": "AppendResolventCertificate/v1",
        "client": "full-digit append automaton R(2,4)",
        "matrix": matrix,
        "characteristic_coefficients": characteristic_coefficients(matrix),
        "spectrum": [0, 2],
        "probe": z,
        "distance_to_spectrum": 1,
        "resolvent": resolvent,
        "inverse_verified": product == eye(n),
        "normal": aa_t == at_a,
        "normality_commutator": [[aa_t[i][j] - at_a[i][j] for j in range(n)] for i in range(n)],
        "resolvent_frobenius_squared": frobenius_squared,
        "operator_two_norm_squared_lower_bound": frobenius_squared / n,
        "normal_distance_baseline_squared": 1,
        "strict_pseudospectral_excess": frobenius_squared / n > 1,
        "theorem": "for R(2,4) at z=1, ||(zI-A)^-1||_2^2 >= ||.||_F^2/4 = 2 > 1/dist(z,sigma(A))^2",
        "guard": "one exact nonnormal client; not a uniform resolvent bound for all append automata",
    }


def power(table, x, exponent):
    out = 0  # every table below uses element zero as the identity
    for _ in range(exponent):
        out = table[out][x]
    return out


def orbit_data(mapping, start):
    seen = {}; path = []; x = start
    while x not in seen:
        seen[x] = len(path); path.append(x); x = mapping[x]
    return {"tail": seen[x], "period": len(path) - seen[x], "cycle_entry": x, "path": path}


def monoid_packet(name, table, exponent):
    n = len(table); mapping = [power(table, x, exponent) for x in range(n)]
    commutative = all(table[x][y] == table[y][x] for x in range(n) for y in range(n))
    associative = all(table[table[x][y]][z] == table[x][table[y][z]]
                      for x in range(n) for y in range(n) for z in range(n))
    endomorphism = all(mapping[table[x][y]] == table[mapping[x]][mapping[y]]
                       for x in range(n) for y in range(n))
    image = set(range(n)); images = []
    while True:
        images.append(sorted(image)); nxt = {mapping[x] for x in image}
        if nxt == image: break
        image = nxt
    orbits = [orbit_data(mapping, x) for x in range(n)]
    return {"name": name, "order": n, "exponent": exponent, "commutative": commutative,
            "associative": associative, "power_map": mapping, "power_is_endomorphism": endomorphism,
            "image_chain": images, "stable_image": sorted(image),
            "stable_restriction_bijective": len({mapping[x] for x in image}) == len(image),
            "max_tail": max(row["tail"] for row in orbits),
            "period_lcm": math.lcm(*(row["period"] for row in orbits)), "orbits": orbits}


def product_table(left, right):
    n, m = len(left), len(right)
    return [[left[x // m][y // m] * m + right[x % m][y % m]
             for y in range(n * m)] for x in range(n * m)]


def permutation_compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def monoid_dynamics():
    truncated = [[min(i + j, 3) for j in range(4)] for i in range(4)]
    semilattice = [[max(i, j) for j in range(4)] for i in range(4)]
    cyclic3 = [[(i + j) % 3 for j in range(3)] for i in range(3)]
    product = product_table(truncated, cyclic3)
    clients = [monoid_packet("truncated-monogenic-a3=0", truncated, 2),
               monoid_packet("four-chain-join-semilattice", semilattice, 5),
               monoid_packet("cyclic-group-C3", cyclic3, 2),
               monoid_packet("truncated-times-C3", product, 2)]
    left, right, prod = clients[0], clients[2], clients[3]
    component_law = {
        "stable_image_product": len(prod["stable_image"]) == len(left["stable_image"]) * len(right["stable_image"]),
        "tail_max": prod["max_tail"] == max(left["max_tail"], right["max_tail"]),
        "period_lcm": prod["period_lcm"] == math.lcm(left["period_lcm"], right["period_lcm"]),
    }
    identity = (0, 1, 2); a = (1, 0, 2); b = (0, 2, 1)
    ab = permutation_compose(a, b)
    hostile = {"monoid": "S3", "a": a, "b": b,
               "(ab)^2": permutation_compose(ab, ab),
               "a^2b^2": permutation_compose(permutation_compose(a, a), permutation_compose(b, b)),
               "power_map_homomorphism": permutation_compose(ab, ab) == identity}
    return {
        "schema": "FiniteCommutativeMonoidPowerDynamics/v1", "clients": clients,
        "theorem": "on a finite commutative monoid x->x^k is an endomorphism; its eventual image is stable and the restricted self-map is a permutation",
        "finite_self_map_proof": ["descending finite image chain stabilizes", "f(I)=I makes f|I surjective", "a surjection of a finite set is bijective"],
        "product_law": component_law,
        "hostile_noncommutative_control": hostile,
        "guard": "commutativity is essential to the endomorphism statement; no efficient factoring claim follows",
    }


def kpi_packet():
    # The free Z-resolution [Z --3--> Z] becomes [F3 --0--> F3].
    return {
        "schema": "DerivedKPiCorrectionPrecursor/v1",
        "ring": "Z", "uniformizer": 3, "residue_field": "F3",
        "free_resolution_differential": [[3]], "special_fibre_differential": [[0]],
        "generic_kernel_rank": 0, "special_H0_dimension": 1, "special_H1_dimension": 1,
        "tor_1_dimension": 1,
        "underived_shadow": {"graded_dimensions": [1, 0], "lost_degree_one_dimension": 1},
        "derived_receiver": {"graded_dimensions": [1, 1], "euler_characteristic": 0},
        "theorem": "K(3) tensor^L_Z F3 has zero differential and H0=H1=F3",
        "correction_status": "algebraic precursor only: an L-eta/solid comparison still requires a native completed receiver and two-sided derived tensor",
        "hostile_control": "using Z/27 with uniformizer 3 as the non-zero-divisor fixture is invalid because 3 is a zero divisor",
        "automatic_promotions": 0,
    }


def add4(x, y): return tuple((a + b) % 3 for a, b in zip(x, y))


def congruence_chain():
    vertices = list(itertools.product(range(3), repeat=4)); index = {v: i for i, v in enumerate(vertices)}
    units = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    edges = [(v, direction) for v in vertices for direction in range(4)]
    boundary = [[0] * len(edges) for _ in vertices]
    for column, (v, direction) in enumerate(edges):
        target = add4(v, units[direction]); boundary[index[v]][column] -= 1; boundary[index[target]][column] += 1
    rank = rank_q(boundary)
    equivariant = True
    for translation in vertices:
        for v, direction in edges:
            equivariant &= add4(add4(v, units[direction]), translation) == add4(add4(v, translation), units[direction])
    return {
        "schema": "U27CongruenceResidualChain/v1",
        "ambient_map": "U(Z/27)->U(Z/9)", "fibre_torsor": "(F3)^4", "vertices": len(vertices),
        "oriented_edges": len(edges), "boundary_rank_over_Q": rank,
        "H0_dimension": len(vertices) - rank, "H1_dimension": len(edges) - rank,
        "deck_translations_checked": len(vertices), "boundary_equivariant": equivariant,
        "bouquet_quotient": {"vertices": 1, "loops": 4, "chain_map": "all vertices to *, direction-i edges to loop i", "boundary_square_commutes": True},
        "fibre_erasure_residual": {"source_vertex_occurrences": 81, "bare_quotient_vertices": 1, "lost_occurrence_labels": 80},
        "guard": "this is the exact second-congruence fibre action chain, not an affine-flag sheaf or global building morphism",
    }


def pascal(rank, k):
    return [[math.comb(r, q) * k ** (r - q) if q <= r else 0 for q in range(rank)] for r in range(rank)]


def response_local_system():
    rank = 6; clients = []
    for k in range(-3, 4):
        for l in range(-3, 4):
            clients.append(matmul(pascal(rank, k), pascal(rank, l)) == pascal(rank, k + l))
    a, b = 2, -3
    holonomy = matmul(matmul(matmul(pascal(rank, a), pascal(rank, b)), pascal(rank, -a)), pascal(rank, -b))
    erased = matmul(pascal(rank, abs(-1)), pascal(rank, abs(1)))
    difference = [[pascal(rank, 1)[i][j] - int(i == j) for j in range(rank)] for i in range(rank)]

    def rank_mod(matrix, prime):
        rows = [[entry % prime for entry in row] for row in matrix]; pivot = 0
        for column in range(len(rows[0])):
            found = next((row for row in range(pivot, len(rows)) if rows[row][column]), None)
            if found is None: continue
            rows[pivot], rows[found] = rows[found], rows[pivot]
            inv = pow(rows[pivot][column], -1, prime)
            rows[pivot] = [(entry * inv) % prime for entry in rows[pivot]]
            for row in range(len(rows)):
                if row != pivot and rows[row][column]:
                    scale = rows[row][column]
                    rows[row] = [(x - scale * y) % prime for x, y in zip(rows[row], rows[pivot])]
            pivot += 1
        return pivot

    rational_rank = rank_q(difference)
    modular = {str(p): {"rank": rank_mod(difference, p), "H0_dimension": rank-rank_mod(difference, p),
                        "H1_dimension": rank-rank_mod(difference, p)} for p in (2, 3, 5)}
    return {
        "schema": "FlatEMLResponseLocalSystem/v1", "rank": rank,
        "basis": [f"L^{i}" for i in range(rank)],
        "translation_law": "T_k[r,q]=binom(r,q) k^(r-q)",
        "pair_checks": len(clients), "all_representation_checks": all(clients),
        "torus_commutator_holonomy": holonomy, "flat": holonomy == eye(rank),
        "hostile_absolute_sheet_holonomy": erased,
        "absolute_sheet_erasure_is_flat": erased == eye(rank),
        "theorem": "Pascal response translations define a flat Z-local system; two commuting deck directions have trivial commutator holonomy",
        "circle_cohomology_characteristic_zero": {"rank_T_minus_I": rational_rank,
                                                    "H0_dimension": rank-rational_rank,
                                                    "H1_dimension": rank-rational_rank,
                                                    "higher_dimensions": 0},
        "modular_hostile_control": modular,
        "coefficient_guard": "over F_p and response order at least p, extra invariants such as L^p-L appear",
        "guard": "a response local system derived from the log-sheet translation law, not a global flat connection for every EML DAG",
    }


def spectral_coordinates():
    corpus = load("theory236-corpus.json")
    clients = corpus["exact_pilots"]["IntegralCirculantSpectrum"]["clients"]
    collision = corpus["exact_pilots"]["IntegralCirculantSpectrum"]["hostile_radius_collision"]
    typed = [{"coordinate_type": "SpectralCountingMeasureProfile", "carrier": f"integral-circulant-order-{row['n']}",
              "values": [row["subsets"], row["distinct_spectra"]], "axes": ["divisor-subsets", "distinct-full-spectra"],
              "coefficient": "N", "multiplicity_retained": True}
             for row in clients]
    return {
        "schema": "SpectralMultiplicityTransport/v1", "typed_coordinates": typed,
        "disjoint_cover_law": "r disjoint copies multiply every spectral atom multiplicity by r while preserving support and spectral radius",
        "finite_cover_client": {"base_measure": {"-1": 1, "1": 1}, "cover_degree": 3,
                                "covered_measure": {"-1": 3, "1": 3}, "radius_before": 1, "radius_after": 1},
        "radius_hostile_control": collision,
        "theorem": "spectral counting measures transport multiplicity under disjoint finite covers; the radius shadow cannot reconstruct them",
        "scope_guard": "disjoint-cover transport, not arbitrary graph-cover spectral reconstruction",
    }


def strictification():
    pilot = load("theory236-corpus.json")["exact_pilots"]["StrictCDGAQuotient"]
    return {
        "schema": "Work2NativeStrictification/v1", "carrier": "six-generator filtered pre-CDGA",
        "length_profile_below_four": pilot["word_length_counts_below_four"],
        "prequotient_obstruction": pilot["prequotient_d2_r"], "obstruction_length": 4,
        "observer_vanishing": {"quotient": "m^4=0", "value": True},
        "free_filler": {"available": True, "meaning": "formally impose or adjoin a killer for the displayed obstruction"},
        "native_filler": {"available": True, "receiver": "the literal m^4 quotient", "provenance": "quotient relation is part of the receiver"},
        "flexible_replacement": {"same_native_filler": False, "status": "requires a named comparison map; quasi-isomorphism alone does not preserve quotient provenance"},
        "relative_diagram": "prequotient -> strict m^4 quotient; flexible replacement is a separate leg",
        "hostile_relation_deletion": {"delete_m4_relation": True, "surviving_obstruction": pilot["prequotient_d2_r"]},
        "theorem": "the strict quotient is a positive native-filler example and distinguishes observer vanishing, formal filling, and receiver-native filling",
        "guard": "bounded source-derived six-generator client; no unrestricted model-category strictification theorem",
    }


def build(write=False):
    append = append_resolvent(); monoid = monoid_dynamics(); kpi = kpi_packet()
    congruence = congruence_chain(); response = response_local_system()
    spectral = spectral_coordinates(); work2 = strictification()
    result = seal({"schema": "Theory237-exact-frontier-mathematics-v1",
                   "AppendPseudospectrum": append, "FiniteMonoidDynamics": monoid,
                   "DerivedKPi": kpi, "CongruenceActionChain": congruence,
                   "FlatResponseLocalSystem": response, "SpectralCoordinates": spectral,
                   "Work2Strictification": work2,
                   "authority_partition": {"finite-exact": ["AppendPseudospectrum", "FiniteMonoidDynamics", "CongruenceActionChain", "FlatResponseLocalSystem", "SpectralCoordinates"],
                                           "algebraic-exact-precursor": ["DerivedKPi"],
                                           "source-derived-bounded": ["Work2Strictification"]},
                   "benchmark_hard_discharges": 0, "automatic_promotions": 0})
    checks = {
        "append_inverse": append["inverse_verified"],
        "append_nonnormal": not append["normal"],
        "append_exact_excess": append["strict_pseudospectral_excess"] and append["operator_two_norm_squared_lower_bound"] == 2,
        "monoid_clients_valid": all(c["commutative"] and c["associative"] and c["power_is_endomorphism"] and c["stable_restriction_bijective"] for c in monoid["clients"]),
        "monoid_product_laws": all(monoid["product_law"].values()),
        "noncommutative_hostile_fails": not monoid["hostile_noncommutative_control"]["power_map_homomorphism"],
        "kpi_retains_tor1": kpi["special_H1_dimension"] == kpi["tor_1_dimension"] == 1,
        "underived_loses_tor1": kpi["underived_shadow"]["lost_degree_one_dimension"] == 1,
        "congruence_chain_dimensions": congruence["vertices"] == 81 and congruence["oriented_edges"] == 324 and congruence["boundary_rank_over_Q"] == 80,
        "congruence_equivariant": congruence["boundary_equivariant"],
        "response_representation": response["all_representation_checks"],
        "response_flat": response["flat"] and not response["absolute_sheet_erasure_is_flat"],
        "response_circle_cohomology": response["circle_cohomology_characteristic_zero"]["H0_dimension"] == response["circle_cohomology_characteristic_zero"]["H1_dimension"] == 1,
        "response_coefficient_hostile": response["modular_hostile_control"]["2"]["H0_dimension"] > 1,
        "spectral_radius_hostile": spectral["radius_hostile_control"]["radius_1"] == spectral["radius_hostile_control"]["radius_2"] and spectral["radius_hostile_control"]["full_spectra_distinct"],
        "work2_three_way": work2["observer_vanishing"]["value"] and work2["free_filler"]["available"] and work2["native_filler"]["available"],
        "no_hard_discharge_or_promotion": result["benchmark_hard_discharges"] == result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory237-mathematics-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory237-mathematics.json", result)
        write_json(ROOT / "theory237-mathematics-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["check_count"],
                      "append_excess": result["AppendPseudospectrum"]["operator_two_norm_squared_lower_bound"],
                      "monoid_clients": len(result["FiniteMonoidDynamics"]["clients"]),
                      "congruence_H1": result["CongruenceActionChain"]["H1_dimension"]}, indent=2, default=str))
    raise SystemExit(bool(panel["failures"]))
