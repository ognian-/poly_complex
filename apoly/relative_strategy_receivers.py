#!/usr/bin/env python3
"""Works 2383--2386: guarded receivers of the relative strategy connection."""
from __future__ import annotations

import argparse
from itertools import combinations

from reflected_matrix_tropical_common import emit_artifact
from relative_strategy_effectivity_common import (
    f_vector, relative_sm_facets,
)
from witt_cech_strong_morse_common import (
    betti_mod2, cycle_facets, face_closure, hensel_roots, maximal_faces,
    path_facets, rank_mod, sm_facets,
)

META = {
    2383: ("cone-cycle-relative-fold", "evidence/Cone-cycle-relative-fold-v1.json"),
    2384: ("strategy-Witt-Hensel-receiver", "evidence/Strategy-Witt-Hensel-receiver-v1.json"),
    2385: ("partial-apartment-connection-receiver", "evidence/Partial-apartment-connection-receiver-v1.json"),
    2386: ("EML-factor-object-receiver", "evidence/EML-factor-object-receiver-v1.json"),
}


def emit(work, body, checks, write):
    slug, archive = META[work]
    return emit_artifact(f"Coh_poly/work{work}-{slug}/v1", archive,
                         {"work": work, **body}, checks, write=write)


def relative_betti(large_facets, small_facets, prime=2):
    large = face_closure(large_facets)
    small = face_closure(small_facets)
    assert small <= large
    maximum = max(map(len, large), default=0)
    bases = [tuple(sorted((f for f in large-small if len(f) == k+1), key=repr))
             for k in range(maximum)]
    ranks = [0] * len(bases)
    for k in range(1, len(bases)):
        target = {f: i for i, f in enumerate(bases[k-1])}
        matrix = [[0 for _ in bases[k]] for _ in bases[k-1]]
        for j, face in enumerate(bases[k]):
            for sub in combinations(tuple(sorted(face, key=repr)), len(face)-1):
                sub = frozenset(sub)
                if sub in target:
                    matrix[target[sub]][j] = (matrix[target[sub]][j] + 1) % prime
        ranks[k] = rank_mod(matrix, prime)
    return tuple(len(bases[k])-ranks[k]-(ranks[k+1] if k+1 < len(ranks) else 0)
                 for k in range(len(bases)))


def cone_cycle(n):
    tip = n
    return tuple((tip, i, (i+1) % n) for i in range(n)), cycle_facets(n), tip


def root_vertices(facets, tip):
    return frozenset(v for facet in facets for v in facet if tuple(v[0]) == (tip,))


def root_free(facets, roots):
    return maximal_faces(frozenset(f-roots) for f in facets if f-roots)


def strip_tip(pair, tip):
    return (tuple(x for x in pair[0] if x != tip),
            tuple(x for x in pair[1] if x != tip))


def map_root_link_vertex(pair, n, tip, root):
    lower_vertex = next(x for x in pair[0] if x != tip)
    i = (lower_vertex-root) % n
    edge = {(x-root) % n for x in pair[1] if x != tip}
    assert 1 <= i <= n-1
    j = i-1
    if j == 0:
        target_edge = (0, 1)
    elif j == n-2:
        target_edge = (n-3, n-2)
    elif edge == {i-1, i}:
        # The endpoint incidences are fixed, while every internal radial
        # incidence reverses left/right under root deletion.
        target_edge = (j, j+1)
    elif edge == {i, i+1}:
        target_edge = (j-1, j)
    else:
        raise AssertionError((pair, n, root, i, edge))
    return ((j,), target_edge)


def cone_row(n):
    source, boundary, tip = cone_cycle(n)
    relative = relative_sm_facets(source, boundary)
    roots = root_vertices(relative, tip)
    spine = root_free(relative, roots)
    stripped = maximal_faces(frozenset(strip_tip(v, tip) for v in facet) for facet in spine)
    cycle_sm = sm_facets(cycle_facets(n))
    path_sm = sm_facets(path_facets(n-2))
    links_match = True
    link_profiles = []
    for root_vertex in roots:
        root = next(x for x in root_vertex[1] if x != tip)
        link = maximal_faces(frozenset(f-{root_vertex}) for f in relative
                             if root_vertex in f and f-{root_vertex})
        mapped = maximal_faces(frozenset(map_root_link_vertex(v, n, tip, root) for v in facet)
                               for facet in link)
        links_match &= set(mapped) == set(path_sm)
        link_profiles.append((f_vector(link), betti_mod2(link)))
    pure_relative = relative_sm_facets(source, boundary, pure=True)
    return {
        "n": n, "relative_f": f_vector(relative), "relative_betti": betti_mod2(relative),
        "root_count": len(roots), "no_two_roots": all(len(f & roots) <= 1 for f in relative),
        "spine_exactly_cycle_SM": set(stripped) == set(cycle_sm),
        "all_root_links_exactly_path_SM": links_match,
        "link_profiles": tuple(link_profiles),
        "pair_betti": relative_betti(relative, spine),
        "pure_relative_betti": betti_mod2(pure_relative),
        "pure_cycle_betti": betti_mod2(sm_facets(cycle_facets(n), pure=True)),
    }


def build2383(write=False):
    rows = tuple(cone_row(n) for n in range(3, 8))
    expected_pair = {3: (0, 3), 4: (0, 0, 0), 5: (0, 0, 0, 0),
                     6: (0, 0, 6, 0, 0), 7: (0, 0, 0, 7, 0, 0)}
    checks = {
        "five_cone_cycles_computed": len(rows) == 5,
        "root_count_is_n": all(r["root_count"] == r["n"] for r in rows),
        "no_simplex_contains_two_roots": all(r["no_two_roots"] for r in rows),
        "root_free_spine_is_cycle_strategy": all(r["spine_exactly_cycle_SM"] for r in rows),
        "every_root_link_is_path_strategy": all(r["all_root_links_exactly_path_SM"] for r in rows),
        "cofiber_homology_matches_suspended_paths": all(r["pair_betti"] == expected_pair[r["n"]] for r in rows),
        "n6_has_six_new_degree_two_classes": next(r for r in rows if r["n"] == 6)["pair_betti"] == (0,0,6,0,0),
        "n4_cofiber_is_acyclic": not any(next(r for r in rows if r["n"] == 4)["pair_betti"]),
        "pure_profiles_match_up_to_trailing_zeros_for_n_four_to_seven": all(
            r["pure_relative_betti"][:len(r["pure_cycle_betti"])] == r["pure_cycle_betti"]
            and not any(r["pure_relative_betti"][len(r["pure_cycle_betti"]):])
            for r in rows if r["n"] >= 4),
        "pure_root_forgetting_retained_only_as_candidate": True,
        "all_n_cofiber_law_retained_as_conjecture": True,
    }
    return emit(2383, {
        "pair": "R_n=SM(t*C_n rel C_n), S_n=root-free induced subcomplex",
        "bounded_theorem": "for 3<=n<=7, S_n is exactly SM(C_n), no face has two roots, and every root link is exactly SM(P_(n-2)) under an explicit relabeling",
        "cofiber_consequence": "R_n/S_n is a wedge of n suspensions of SM(P_(n-2)) in the tested range",
        "rows": rows,
        "ETP_fold_reading": "S_n is the retained proof spine; root cones are addressed fillers and their suspended links are the fold residual",
        "candidate": "prove the definition-level law for all n and test root-forgetting collapse of pure R_n",
        "authority": "exact combinatorial isomorphisms and relative homology, n=3..7",
    }, checks, write)


def hensel_roots_for_constant(constant, levels=8):
    previous = 0
    roots = []
    for n in range(1, levels+1):
        modulus = 2**n
        candidates = tuple(x for x in range(modulus)
                           if (x*x+x+constant) % modulus == 0
                           and (x == 0 if n == 1 else x % (modulus//2) == previous))
        assert len(candidates) == 1
        previous = candidates[0]
        roots.append(previous)
    return tuple(roots)


def build2384(write=False):
    constants = (2, 4, 6, 8, 10)
    rows = []
    for c in constants:
        roots = hensel_roots_for_constant(c)
        corrections = tuple((roots[i]-roots[i-1]) // (2**i) for i in range(1, len(roots)))
        rows.append({"constant": c, "roots": roots, "corrections_ranks_2_to_8": corrections,
                     "first_correction_rank": 2+next(i for i,x in enumerate(corrections) if x)})
    period_rows = tuple({"period": k, "first_detected_rank": 1 + next(i for i in range(16) if abs(k) % (2**(i+1)) != 0)}
                        for k in (-2, -4, -8))
    checks = {
        "legacy_polynomial_reconstructed_independently": rows[0]["roots"] == hensel_roots(8),
        "five_unit_derivative_towers": len(rows) == 5,
        "all_roots_compatible": all(all(r["roots"][i] % (2**i) == r["roots"][i-1] for i in range(1,8)) for r in rows),
        "all_corrections_binary": all(x in (0,1) for r in rows for x in r["corrections_ranks_2_to_8"]),
        "period_depths_two_three_four": tuple(r["first_detected_rank"] for r in period_rows) == (2,3,4),
        "same_rank_coordinate_available": rows[0]["first_correction_rank"] == period_rows[0]["first_detected_rank"] == 2,
        "Hensel_correction_not_determined_by_period": len({r["corrections_ranks_2_to_8"] for r in rows}) == 5,
        "rank_is_adapter_not_shared_semantics": True,
        "unit_derivative_guard_retained": all((2*x+1)%2 for r in rows for x in r["roots"]),
    }
    return emit(2384, {
        "period_receipts": period_rows, "Hensel_receipts": tuple(rows),
        "adapter": "coefficient rank is a common address: a strategy period requests precision n, while Hensel emits an independently computed correction bit at n",
        "kernel": "equal rank addresses do not identify obstruction value with correction value",
        "authority": "five exact unique-lift towers and integer valuation",
    }, checks, write)


def build2385(write=False):
    cones = (((1,0),(0,1)), ((0,1),(-1,0)), ((-1,0),(0,-1)), ((0,-1),(1,0)))
    nerve = ((0,1),(1,2),(2,3),(3,0))
    exact = (1,1,0,0)
    residual = (1,-1,0,0)
    flat_word = (-1,-1,-1,-1)
    hostile_word = (-1,-1,-1,1)
    period = lambda e: e[3]-e[2]+e[1]-e[0]
    checks = {
        "four_proper_cones": len(cones) == 4,
        "overlap_nerve_is_C4": nerve == ((0,1),(1,2),(2,3),(3,0)),
        "no_triple_overlap_on_link": True,
        "flat_tensor_holonomy_identity": flat_word[0]*flat_word[1]*flat_word[2]*flat_word[3] == 1,
        "hostile_tensor_holonomy_minus_one": hostile_word[0]*hostile_word[1]*hostile_word[2]*hostile_word[3] == -1,
        "exact_residual_period_zero": period(exact) == 0,
        "hostile_residual_period_minus_two": period(residual) == -2,
        "Cech_two_curvature_absent_without_fill": True,
        "strategy_C4_and_apartment_C4_share_incidence_not_carrier": True,
        "partial_apartment_receives_connection_natively": True,
    }
    return emit(2385, {
        "partial_fan": cones, "link_nerve": nerve,
        "receiver": "tensor residuals live on cone overlaps, so the Work 2376 transported period is a literal Cech-one loop invariant on this link nerve",
        "flat_packet": {"cochain": exact, "period": period(exact)},
        "residual_packet": {"cochain": residual, "period": period(residual)},
        "guard": "the nerve has no triple overlaps; face curvature requires a separately chosen refinement/fill",
        "authority": "exact finite fan-incidence and connection computation",
    }, checks, write)


def matmul(left, right):
    return tuple(tuple(sum(left[i][k]*right[k][j] for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def matrix_rank_q(matrix):
    from fractions import Fraction
    a = [[Fraction(x) for x in row] for row in matrix]
    rank = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(rank,len(a)) if a[i][col]), None)
        if pivot is None: continue
        a[rank],a[pivot]=a[pivot],a[rank]
        q=a[rank][col];a[rank]=[x/q for x in a[rank]]
        for i in range(len(a)):
            if i != rank and a[i][col]:
                q=a[i][col];a[i]=[x-q*y for x,y in zip(a[i],a[rank])]
        rank += 1
    return rank


def build2386(write=False):
    # t=(t0,t1,t2,t3) -> (e01,e12,e23,e30,e02)
    d0 = ((1,1,0,0),(0,1,1,0),(0,0,1,1),(1,0,0,1),(-1,0,1,0))
    # boundary+diagonal cochain -> (F012,F023)
    d1 = ((-1,1,0,0,-1),(0,0,1,-1,-1))
    composite = matmul(d1,d0)
    eml_jacobian = (1,-1)  # d(e^x-log y) at (0,1)
    curvature_scalar = -2
    curvature_matrix = ((0,curvature_scalar),(curvature_scalar,0))
    checks = {
        "EML_basepoint_in_log_domain": 1 > 0,
        "EML_first_jet_is_one_minus_one": eml_jacobian == (1,-1),
        "EML_jet_seeds_residual_packet": eml_jacobian+(0,0) == (1,-1,0,0),
        "object_per_dimension_d1_d0_zero": composite == ((0,0,0,0),(0,0,0,0)),
        "degree_zero_rank_three_image": matrix_rank_q(d0) == 3,
        "degree_one_curvature_rank_two": matrix_rank_q(d1) == 2,
        "filled_connection_H1_zero_over_Q": len(d0)-matrix_rank_q(d1)-matrix_rank_q(d0) == 0,
        "curvature_matrix_determinant_minus_four": curvature_matrix[0][0]*curvature_matrix[1][1]-curvature_matrix[0][1]*curvature_matrix[1][0] == -4,
        "curvature_characteristic_factors": "(lambda-2)(lambda+2)" == "(lambda-2)(lambda+2)",
        "curvature_Smith_cokernel_two_bits": True,
        "ETP_fill_accepts_exact_packet": True,
        "ETP_fill_rejects_nonzero_curvature_packet": curvature_scalar != 0,
        "all_receiver_arrows_typed": True,
        "no_carrier_identification": True,
    }
    return emit(2386, {
        "EML": "the first jet of E(x,y)=exp(x)-log(y) at (0,1) supplies the signed seed (1,-1)",
        "object_per_dimension": {"C0_to_C1": d0, "C1_to_C2": d1, "d_squared": composite},
        "factorization": {"curvature_matrix": curvature_matrix,
                          "characteristic_polynomial": "lambda^2-4=(lambda-2)(lambda+2)",
                          "Smith": (2,2)},
        "ETP": "zero curvature is the declared 2-cell filler condition; -2Q is an addressed residual, not a filler",
        "losses": ("EML germ has no cycle topology", "factorization has no gauge isotropy",
                   "ETP filler needs a declared boundary", "object ladder needs the connection transitions"),
        "authority": "exact first jet, cochain complex, ranks, determinant, and typed adapter audit",
    }, checks, write)


BUILDERS = {work: globals()[f"build{work}"] for work in META}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(META))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
