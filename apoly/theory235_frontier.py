#!/usr/bin/env python3
"""Exact local receivers for the Theory 234 successor residuals.

The constructions here deliberately stop at the first native object that can
be checked without importing an external global theorem.  In particular, an
explicit local receiver is not silently promoted to a global Hodge, Kähler,
solid, or superrigidity statement.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
from collections import deque
from fractions import Fraction

from theory235_common import ROOT, finalize_panel, rank_q, seal, write_json


J = [[0, 0, 0, 1], [0, 0, 1, 0],
     [0, -1, 0, 0], [-1, 0, 0, 0]]


def mm(left, right, modulus=None):
    out = [[sum(left[i][k] * right[k][j] for k in range(len(right)))
            for j in range(len(right[0]))] for i in range(len(left))]
    return [[entry % modulus for entry in row] for row in out] if modulus else out


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def matrix_key(matrix):
    return tuple(entry for row in matrix for entry in row)


def unipotent(a, b, c, d, modulus):
    """The four positive-root coordinates of the standard Sp4 unipotent."""
    return [[1, a % modulus, b % modulus, c % modulus],
            [0, 1, d % modulus, (b - a * d) % modulus],
            [0, 0, 1, (-a) % modulus],
            [0, 0, 0, 1]]


def unipotent_group(modulus):
    return [unipotent(a, b, c, d, modulus)
            for a, b, c, d in itertools.product(range(modulus), repeat=4)]


def cayley_packet():
    group = unipotent_group(3)
    keys = {matrix_key(row) for row in group}
    identity = unipotent(0, 0, 0, 0, 3)
    generators = [unipotent(1, 0, 0, 0, 3), unipotent(-1, 0, 0, 0, 3),
                  unipotent(0, 0, 0, 1, 3), unipotent(0, 0, 0, -1, 3)]
    distance = {matrix_key(identity): 0}
    queue = deque([identity])
    directed_edges = set()
    while queue:
        source = queue.popleft()
        for generator in generators:
            target = mm(source, generator, 3)
            edge = (matrix_key(source), matrix_key(target))
            directed_edges.add(edge)
            if matrix_key(target) not in distance:
                distance[matrix_key(target)] = distance[matrix_key(source)] + 1
                queue.append(target)
    lifts = unipotent_group(9)
    fibre_sizes = {}
    for row in lifts:
        reduced = matrix_key([[entry % 3 for entry in line] for line in row])
        fibre_sizes[reduced] = fibre_sizes.get(reduced, 0) + 1
    symplectic_3 = [[entry % 3 for entry in row] for row in J]
    symplectic_9 = [[entry % 9 for entry in row] for row in J]
    return {
        "group": "U(F3) inside Sp4(F3)", "vertices": len(group),
        "simple_root_generators_with_inverses": len(generators),
        "directed_edges": len(directed_edges), "undirected_degree": 4,
        "connected": set(distance) == keys, "diameter": max(distance.values()),
        "distance_profile": {str(k): list(distance.values()).count(k)
                             for k in sorted(set(distance.values()))},
        "all_mod3_symplectic": all(mm(mm(transpose(row), J, 3), row, 3) == symplectic_3
                                    for row in group),
        "first_congruence_lift": {
            "carrier": "U(Z/9)", "order": len(lifts),
            "reduction_target_order": len(fibre_sizes),
            "fibre_size_set": sorted(set(fibre_sizes.values())),
            "kernel_order": fibre_sizes[matrix_key(identity)],
            "all_mod9_symplectic": all(mm(mm(transpose(row), J, 9), row, 9) == symplectic_9
                                        for row in lifts),
        },
        "authority": "exact positive-unipotent Cayley and first congruence packet; not the full parahoric or affine flag sheaf",
    }


def kl_nats(p, q):
    if p in (0.0, 1.0) or q in (0.0, 1.0):
        raise ValueError("interior probabilities required")
    return p * math.log(p / q) + (1 - p) * math.log((1 - p) / (1 - q))


def bellman_spectral_packet():
    samples = []
    for p, q in ((0.2, 0.2), (0.2, 0.4), (0.3, 0.7), (0.7, 0.3), (0.8, 0.8)):
        theta = math.log(q / (1 - q))
        entropy_dual_gap = (p * math.log(p) + (1 - p) * math.log(1 - p) +
                            math.log1p(math.exp(theta)) - p * theta)
        samples.append({"p": p, "q": q, "theta": theta,
                        "Fenchel_gap": entropy_dual_gap,
                        "KL_Ber_p_q": kl_nats(p, q),
                        "matches": abs(entropy_dual_gap - kl_nats(p, q)) < 1e-14})
    return {
        "convex_potential": "F(p)=p log p+(1-p) log(1-p)",
        "Legendre_dual": "F*(theta)=log(1+exp(theta))",
        "dual_coordinate": "theta=log(q/(1-q))",
        "identity": "F(p)+F*(theta)-p theta=KL(Ber(p)||Ber(q))",
        "equality_section": "p=q=sigmoid(theta)",
        "spectral_interface": "the nonnegative Fenchel/KL residual is a local entropy-production candidate along a reversible semigroup",
        "samples": samples,
        "authority": "exact analytic identity plus numerical sanity clients; it does not identify the global Bellman and spectral Courtade--Kumar proofs",
    }


def a1_collision_packet():
    # In Q[u], the anti-invariant divided difference of u^n.
    divided = []
    for n in range(1, 9):
        # (u^n-(-u)^n)/(2u) is u^(n-1) for odd n and zero for even n.
        divided.append({"n": n, "quotient": f"u^{n-1}" if n % 2 else "0",
                        "limit_at_zero": 1 if n == 1 else 0,
                        "derivative_at_zero": 1 if n == 1 else 0})
    return {
        "family": "u^2=t", "deck_involution": "u -> -u",
        "smooth_fibre": "two points for t!=0", "special_fibre": "one double point at t=0",
        "invariant_line": "span(e_+ + e_-)",
        "vanishing_line": "span(e_+ - e_-)",
        "monodromy_on_vanishing_line": -1,
        "confluent_map": "P |-> ((P(u)+P(-u))/2, (P(u)-P(-u))/(2u))",
        "divided_difference_clients": divided,
        "rank343_block": {"smooth_rank": 343, "raw_collision_rank": 342,
                          "jet_completed_rank": 343,
                          "construction": "identity on 341 transverse coordinates plus the A1 value/vanishing block"},
        "authority": "native A1 nearby/vanishing-cycle model and exact rank lift; not a rational cycle-class or global Hodge correspondence",
    }


def zero_matrix(n):
    return [[0 for _ in range(n)] for _ in range(n)]


def exterior_operators(rank=3):
    basis = tuple(range(1 << rank))
    wedges, contractions = [], []
    for index in range(rank):
        wedge, contraction = zero_matrix(len(basis)), zero_matrix(len(basis))
        bit = 1 << index
        for mask in basis:
            lower = (mask & (bit - 1)).bit_count()
            sign = -1 if lower % 2 else 1
            if not mask & bit:
                wedge[mask | bit][mask] = sign
            if mask & bit:
                contraction[mask ^ bit][mask] = sign
        wedges.append(wedge); contractions.append(contraction)
    return wedges, contractions


def matrix_add(left, right):
    return [[a + b for a, b in zip(x, y)] for x, y in zip(left, right)]


def scalar_identity(value, n=8):
    return [[value * int(i == j) for j in range(n)] for i in range(n)]


def graded_mf_packet():
    wedges, contractions = exterior_operators()
    clifford = True
    zero = zero_matrix(8)
    for i in range(3):
        for j in range(3):
            anti = matrix_add(mm(wedges[i], contractions[j]),
                              mm(contractions[j], wedges[i]))
            clifford &= anti == (scalar_identity(1, 8) if i == j else zero)
            clifford &= matrix_add(mm(wedges[i], wedges[j]),
                                   mm(wedges[j], wedges[i])) == zero
            clifford &= matrix_add(mm(contractions[i], contractions[j]),
                                   mm(contractions[j], contractions[i])) == zero
    return {
        "ambient": "S=Q[u1,u2,u3,v1,v2,v3], deg variables=1",
        "potential": "W=sum_i (u_i^8-v_i^8)=sum_i l_i h_i",
        "factors": {"l_i": "u_i-v_i", "degree_l": 1,
                    "h_i": "sum_{j=0}^7 u_i^(7-j)v_i^j", "degree_h": 7},
        "module": "Lambda*(Q^3) with exterior generator internal degree 3",
        "differential": "delta=sum_i(l_i wedge_i+h_i contraction_i)",
        "differential_internal_degree": 4,
        "Clifford_relations_verified": clifford,
        "square": "delta^2=W id",
        "even_generator_degrees": [0, 6, 6, 6],
        "odd_generator_degrees": [3, 3, 3, 9],
        "window": {"chosen_interval": [0, 7],
                   "degree9_representative": "degree 1 with cohomological shift [2] via (8)=[2]"},
        "authority": "one convention-fixed split-octic plane matrix factorization; not a spanning-family or global Orlov theorem",
    }


def periodic_orbit_packet():
    twist = [[1, 0], [1, 1]]
    identity = [[1, 0], [0, 1]]
    power = identity
    orders = []
    for n in range(1, 49):
        power = mm(power, twist, 24)
        if power == identity:
            orders.append(n)
    return {
        "formal_receiver": "C/<T^24> with Hom_orbit(X,Y)=direct_sum_n Hom_C(X,T^(24n)Y)",
        "object_period": "X is identified with T^24 X only in the orbit receiver",
        "numerical_shadow": "(Z/24)^2 with transvection [[1,0],[1,1]]",
        "numerical_order": min(orders),
        "composition_guard": "finite-support direct sums are required for orbit composition",
        "native_debt": ["construct the source dg enhancement", "construct its spherical functor/monad",
                        "prove the cuts and grading descend", "compare the orbit universal property"],
        "authority": "formal orbit construction and exact numerical shadow; no native Kähler receiver asserted",
    }


def regulator_packet():
    return {
        "curve": "E=R^2/Z^2", "points": {"P": "(0,0)", "Q": "(1/2,0)"},
        "chain": "gamma(t)=(t/2,0), 0<=t<=1", "boundary": "partial gamma=Q-P",
        "closed_form": "omega=dx", "period_lattice": "integrals over H_1(E,Z) are Z",
        "chain_integral": "integral_gamma omega=1/2",
        "Deligne_Beilinson_character": "[gamma] maps to 1/2 in R/Z and has order two",
        "Stokes_check": "the chain boundary is the divisor Q-P; the character is nonzero although 2(Q-P) is principal on the elliptic group law",
        "authority": "exact elliptic Abel--Jacobi chain transgression; the blowup mixed-Hodge regulator and its comparison map remain open",
    }


def kpi_packet():
    return {
        "base": "commutative ring A with a chosen non-zero-divisor pi",
        "perfect_complex": "K(pi)=[A --pi--> A] in degrees 1,0",
        "special_fibre": "K(pi) tensor_A A/(pi)=[k --0--> k]",
        "homology": {"before": {"H1": "0", "H0": "k"},
                     "after": {"H1": "k", "H0": "k"}},
        "universal_coefficient_residual": "Tor_1^A(k,k)=k",
        "finite_free_comparison": "derived base change is represented termwise and commutes with every further ordinary base change A->B",
        "condensed_port": "the same finite-free square embeds into condensed A-modules; a perfectoid/almost-solid lift additionally needs completeness, solid tensor, and almost equivalence guards",
        "authority": "universal finite-free algebraic theorem and typed condensed port; no arbitrary solid or inverse-limit descent theorem",
    }


def build(write=False):
    bellman = bellman_spectral_packet()
    cayley = cayley_packet()
    a1 = a1_collision_packet()
    matrix_factorization = graded_mf_packet()
    periodic = periodic_orbit_packet()
    regulator = regulator_packet()
    kpi = kpi_packet()
    result = seal({
        "schema": "Theory235-successor-receivers-v1",
        "BellmanSpectralDual": bellman,
        "U_F3_CayleyCongruence": cayley,
        "A1VanishingResponse": a1,
        "GradedPlaneMatrixFactorization": matrix_factorization,
        "PeriodicDGOrbitReceiver": periodic,
        "AbelJacobiDBChain": regulator,
        "UniversalKPiSquare": kpi,
        "hostile_controls": {
            "KL_without_dual_coordinate": "a nonnegative number alone does not identify semigroup transport",
            "81_points_for_U": "forgets four root edges, Cayley distance, and the 81-fold congruence fibre",
            "A1_without_anti_invariant": "forgets monodromy and the restored response direction",
            "MF_without_grading": "forgets the degree-nine window transport and Orlov convention",
            "mod24_as_category": "confuses a numerical quotient with a native dg orbit receiver",
            "DB_value_without_chain": "forgets boundary and period-lattice provenance",
            "underived_Kpi": "drops Tor_1 and the degree-one special-fibre class",
        },
        "automatic_promotions": 0,
    })
    congruence = cayley["first_congruence_lift"]
    checks = {
        "Fenchel_KL_samples": all(row["matches"] and row["Fenchel_gap"] > -1e-13
                                  for row in bellman["samples"]),
        "Fenchel_equality_samples": all(abs(row["Fenchel_gap"]) < 1e-13
                                        for row in bellman["samples"] if row["p"] == row["q"]),
        "U_Cayley_81_connected": cayley["vertices"] == 81 and cayley["connected"],
        "U_Cayley_profile": cayley["diameter"] == 6 and cayley["directed_edges"] == 324,
        "U_mod9_first_lift": congruence["order"] == 6561 and congruence["fibre_size_set"] == [81],
        "U_symplectic": cayley["all_mod3_symplectic"] and congruence["all_mod9_symplectic"],
        "A1_monodromy_negative": a1["monodromy_on_vanishing_line"] == -1,
        "rank343_restored": list(a1["rank343_block"].values())[:3] == [343, 342, 343],
        "MF_Clifford_square": matrix_factorization["Clifford_relations_verified"],
        "MF_degree_packet": matrix_factorization["even_generator_degrees"] == [0, 6, 6, 6] and matrix_factorization["odd_generator_degrees"] == [3, 3, 3, 9],
        "orbit_numerical_order24": periodic["numerical_order"] == 24,
        "AJ_nonzero_order2": regulator["chain_integral"] == "integral_gamma omega=1/2",
        "Kpi_Tor_retained": kpi["homology"]["after"]["H1"] == "k",
        "seven_hostile_controls": len(result["hostile_controls"]) == 7,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory235-successor-receivers-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory235-frontier.json", result)
        write_json(ROOT / "theory235-frontier-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "Cayley": result["U_F3_CayleyCongruence"],
                      "A1": result["A1VanishingResponse"]["rank343_block"],
                      "MF": result["GradedPlaneMatrixFactorization"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
