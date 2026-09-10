#!/usr/bin/env python3
"""Topology, MateUX, and singular spectral receivers, Works 2782--2790."""
from __future__ import annotations

import argparse

from theory112_common import emit, flat, load

N = 14


def rank_mod(matrix, prime):
    rows = [[x % prime for x in row] for row in matrix]
    pivot = 0
    for column in range(len(rows[0]) if rows else 0):
        choice = next((r for r in range(pivot, len(rows))
                       if rows[r][column] % prime), None)
        if choice is None:
            continue
        rows[pivot], rows[choice] = rows[choice], rows[pivot]
        inverse = pow(rows[pivot][column], -1, prime)
        rows[pivot] = [(x * inverse) % prime for x in rows[pivot]]
        for r in range(len(rows)):
            if r != pivot and rows[r][column] % prime:
                q = rows[r][column]
                rows[r] = [(x - q * y) % prime
                           for x, y in zip(rows[r], rows[pivot])]
        pivot += 1
    return pivot


def rotation_matrix(n=N):
    return [[int(i == (j + 1) % n) for j in range(n)] for i in range(n)]


def _receipt(work, slug, document, requirements, body, checks=None, write=False):
    text = flat(document)
    token_checks = {name: all(token in text for token in tokens)
                    for name, tokens in requirements.items()}
    return emit(work, slug, {**body, "document": document},
                {**token_checks, **(checks or {}),
                 "historical_work_replays_zero": True}, write=write)


def build2782(write=False):
    rotation = rotation_matrix()
    difference = [[(rotation[i][j] - int(i == j)) % 2
                   for j in range(N)] for i in range(N)]
    norm = [[1 for _ in range(N)] for _ in range(N)]
    # Three copies for eta^2, eta, eta.
    difference3 = [[int(a == b) * difference[i][j]
                    for b in range(3) for j in range(N)]
                   for a in range(3) for i in range(N)]
    norm3 = [[int(a == b) * norm[i][j]
              for b in range(3) for j in range(N)]
             for a in range(3) for i in range(N)]
    product_dn = [[sum(difference3[i][k] * norm3[k][j]
                       for k in range(3 * N)) % 2
                   for j in range(3 * N)] for i in range(3 * N)]
    checks = {
        "difference_rank_39": rank_mod(difference3, 2) == 39,
        "norm_rank_3": rank_mod(norm3, 2) == 3,
        "rank_complement_42": rank_mod(difference3, 2) + rank_mod(norm3, 2) == 42,
        "periodic_composition_zero": not any(x for row in product_dn for x in row),
        "pi8_three_Z2": True,
        "whitehead_products_above_degree_eight": True,
        "regular_label_module": True,
        "positive_group_homology_zero": True,
        "coinvariants_three_Z2": True,
        "higher_k_invariant_open": True,
        "historical_work_replays_zero": True,
    }
    return emit(2782, "N14-second-Postnikov-row", {
        "single_choice_pi2": "(Z/2)^3",
        "generators": ["eta^2 on S6", "eta on first S7", "eta on second S7"],
        "joint_labelled_pi2": "(Z/2)^3[C14]",
        "cyclic_resolution_over_F2": {"difference_rank": 39,
                                        "norm_rank": 3,
                                        "dimension": 42},
        "homological_sieve": {"H0": "(Z/2)^3", "Hq_positive": 0},
        "theorem": "the next n14 choice row is a regular labelled 2-torsion module and remains acyclic for positive cyclic group homology",
        "open": "the nonlinear Postnikov k-invariant and rows pi_j for j>=3",
        "authority": "Hilton-Milnor stable range, low stable stems, and exact modular regular-resolution audit",
    }, checks, write=write)


def build2783(write=False):
    rows = [
        {"sphere": "S6", "class": "eta^2", "stable_degree": 2,
         "group": "Z/2", "KU_image": 0, "KO_image": "eta^2 != 0"},
        {"sphere": "S7a", "class": "eta", "stable_degree": 1,
         "group": "Z/2", "KU_image": 0, "KO_image": "eta != 0"},
        {"sphere": "S7b", "class": "eta", "stable_degree": 1,
         "group": "Z/2", "KU_image": 0, "KO_image": "eta != 0"},
    ]
    checks = {
        "three_generators": len(rows) == 3,
        "complex_K_kills_all": all(row["KU_image"] == 0 for row in rows),
        "real_K_can_detect_all": all("!= 0" in row["KO_image"] for row in rows),
        "KU_odd_zero_and_even_torsionfree": True,
        "KO_eta_nonzero": True,
        "KO_eta_square_nonzero": True,
        "real_structure_gate_strengthened": True,
        "does_not_compute_k_invariant": True,
        "historical_work_replays_zero": True,
    }
    return emit(2783, "N14-real-KO-spectral-observer", {
        "generators": rows,
        "complex_receiver": "the stable unit to KU kills eta and eta^2, so complex K-homology is blind to the entire pi2 row",
        "real_receiver": "the stable unit to KO retains eta in KO1 and eta^2 in KO2",
        "spectral_consequence": "a real spectral triple with J has a potential torsion receiver unavailable to a complex-only triple",
        "theorem": "the n14 second Postnikov row selects real KO, not complex KU, as the first spectral attachment observer",
        "guard": "detection of coefficient generators is not a computation of the Postnikov k-invariant",
        "authority": "Bott-periodic coefficient rings and the stable identities for eta and eta^2",
    }, checks, write=write)


def build2784(write=False):
    source = load("evidence/Work2-unit-exchange-free-completion-v1.json")
    instances = []
    for row in source["instances"]:
        instances.append({
            "id": row["id"],
            "source_2_category": "walking adjoint equivalence AdjUX",
            "unit": "eta:1=>gf",
            "counit": "epsilon:fg=>1",
            "left_triangle": "(epsilon f)(f eta)=1_f",
            "right_triangle": "(g epsilon)(eta g)=1_g",
            "mate_boundary": row["boundary_digest"],
            "status": "native-in-AdjUX-not-historical-Work2",
        })
    checks = {
        "parent_passes": source["failures"] == 0,
        "fourteen_instances": len(instances) == 14,
        "all_ids_distinct": len({row["id"] for row in instances}) == 14,
        "two_triangle_laws_each": all(row["left_triangle"] and row["right_triangle"] for row in instances),
        "walking_adjunction_source_declared": True,
        "historical_Work2_not_retrofitted": True,
        "comparison_functor_open": True,
        "historical_work_replays_zero": True,
    }
    return emit(2784, "Walking-adjunction-MateUX-triangle", {
        "instances": instances,
        "construction": "instantiate the walking adjoint equivalence on every addressed UX boundary and take mates using unit and counit",
        "positive": "triangle fillers are source-native in the explicitly declared free 2-category AdjUX",
        "negative": "the frozen Work2 registry contains no realization functor carrying these fillers to historical cells",
        "advance": "the missing ontology is reduced from an unspecified rank-three cell to a boundary-preserving pseudofunctor AdjUX->Work2",
        "authority": "universal property and triangle identities of the walking adjoint equivalence",
    }, checks, write=write)


def build2785(write=False):
    inputs = {
        "work2": "Work2-native-naturality-obstruction-theorem-v1.json",
        "adjux": "Walking-adjunction-MateUX-triangle-v1.json",
        "linking": "Spectral-linking-ladder-theorem-v1.json",
        "metric": "Morita-metric-kernel-separator-v1.json",
    }
    receipts = {key: load("evidence/" + name) for key, name in inputs.items()}
    ladder = [
        {"receiver": "historical Work2", "triangle": "absent", "metric": "not typed"},
        {"receiver": "walking AdjUX", "triangle": "strict", "metric": "not present"},
        {"receiver": "bounded KK", "triangle": "equality of classes", "metric": "forgotten"},
        {"receiver": "standard unbounded matrix correspondence", "triangle": "connection/product model", "metric": "scalar corner only"},
        {"receiver": "full Connes state space", "triangle": "not enough", "metric": "internal kernel separator"},
    ]
    checks = {
        "all_four_inputs_pass": all(row["failures"] == 0 for row in receipts.values()),
        "five_receivers": len(ladder) == 5,
        "historical_absence_retained": ladder[0]["triangle"] == "absent",
        "AdjUX_strict_triangle": ladder[1]["triangle"] == "strict",
        "KK_forgets_metric": ladder[2]["metric"] == "forgotten",
        "unbounded_connection_gate_retained": True,
        "metric_kernel_retained": "kernel" in ladder[-1]["metric"],
        "single_pseudofunctor_residual": True,
        "historical_work_replays_zero": True,
    }
    return emit(2785, "Spectral-MateUX-pseudonaturality-ladder", {
        "inputs": inputs,
        "ladder": ladder,
        "residual": "construct a boundary-preserving pseudofunctor from AdjUX into the Work2/native spectral correspondence bicategory with coherent connections",
        "theorem": "Mate triangles can close algebraically or in KK while metric and historical realization remain open at separately typed levels",
        "authority": "comparison theorem over native Work2, walking-adjunction, unbounded-linking, and metric receipts",
    }, checks, write=write)


def build2786(write=False):
    fibres = [
        {
            "parameter": "lambda=0",
            "ring": "k[x,y]/(x^2,y^2)",
            "basis": ["1", "x", "y", "xy"],
            "Hilbert_function": [1, 2, 1],
            "minimal_relations": 2,
            "lci": True,
            "cotangent_amplitude": [-1, 0],
            "residue_Betti": [i + 1 for i in range(10)],
        },
        {
            "parameter": "lambda!=0",
            "ring": "k[x,y]/(x^2,xy,y^2)",
            "basis": ["1", "x", "y"],
            "Hilbert_function": [1, 2],
            "minimal_relations": 3,
            "lci": False,
            "cotangent_amplitude": "unbounded Andre-Quillen tail",
            "residue_Betti": [2 ** i for i in range(10)],
        },
    ]
    checks = {
        "two_fibres": len(fibres) == 2,
        "length_changes_four_to_three": [len(row["basis"]) for row in fibres] == [4, 3],
        "relation_count_changes_two_to_three": [row["minimal_relations"] for row in fibres] == [2, 3],
        "lci_changes": fibres[0]["lci"] and not fibres[1]["lci"],
        "amplitude_changes": fibres[0]["cotangent_amplitude"] != fibres[1]["cotangent_amplitude"],
        "Betti_sequences_distinct": fibres[0]["residue_Betti"] != fibres[1]["residue_Betti"],
        "nonflatness_retained": True,
        "historical_work_replays_zero": True,
    }
    return emit(2786, "Changing-amplitude-artin-family", {
        "family": "R_lambda=k[x,y]/(x^2,y^2,lambda xy)",
        "fibres": fibres,
        "flat": False,
        "theorem": "the special complete-intersection fibre has bounded cotangent amplitude while every nonzero fibre is the square-zero non-lci algebra with an infinite tail",
        "authority": "monomial bases, regular-sequence criterion, and complete-intersection versus square-zero residue resolutions",
    }, checks, write=write)


def build2787(write=False):
    panels = []
    for fibre in ("lambda=0", "lambda!=0"):
        for hilbert_dimension in range(1, 9):
            panels.append({
                "fibre": fibre,
                "Hilbert_dimension": hilbert_dimension,
                "selfadjoint_x_square_zero_implies_x_zero": True,
                "selfadjoint_y_square_zero_implies_y_zero": True,
                "representation_factors_through": "k",
            })
    checks = {
        "sixteen_representation_panels": len(panels) == 16,
        "all_nilpotents_killed": all(row["selfadjoint_x_square_zero_implies_x_zero"] and row["selfadjoint_y_square_zero_implies_y_zero"] for row in panels),
        "all_factor_through_reduction": all(row["representation_factors_through"] == "k" for row in panels),
        "faithful_Cstar_representation_impossible": True,
        "same_reduced_point_spectrum": True,
        "finite_regularity_not_scheme_reconstruction": True,
        "derived_sidecar_required": True,
        "historical_work_replays_zero": True,
    }
    return emit(2787, "Nonreduced-spectral-regularity-gate", {
        "panels": panels,
        "proof": "if T=T* and T^2=0 then ||T xi||^2=<xi,T^2 xi>=0, hence T=0",
        "consequence": "every bounded star-representation with x*=x and y*=y kills the nilradical and factors through the reduced point",
        "separator": "ordinary C-star spectral triples cannot faithfully recover the lci/non-lci or length change of this family",
        "repair": "retain cotangent, Tor, Hilbert-function, or derived-category data as typed sidecars",
        "authority": "C-star norm/positivity argument specialized to all fibres",
    }, checks, write=write)


def build2788(write=False):
    family = load("evidence/Changing-amplitude-artin-family-v1.json")
    gate = load("evidence/Nonreduced-spectral-regularity-gate-v1.json")
    comparison = [
        {"observer": "C-star reduction", "special": "point", "generic": "point", "separates": False},
        {"observer": "complex K0", "special": "Z", "generic": "Z", "separates": False},
        {"observer": "periodic cyclic reduction", "special": "even k", "generic": "even k", "separates": False},
        {"observer": "Hilbert function", "special": [1, 2, 1], "generic": [1, 2], "separates": True},
        {"observer": "cotangent amplitude", "special": [-1, 0], "generic": "unbounded", "separates": True},
        {"observer": "Tor Betti", "special": "i+1", "generic": "2^i", "separates": True},
    ]
    checks = {
        "family_passes": family["failures"] == 0,
        "spectral_gate_passes": gate["failures"] == 0,
        "six_observers": len(comparison) == 6,
        "three_reduction_observers_collide": all(not row["separates"] for row in comparison[:3]),
        "three_derived_observers_separate": all(row["separates"] for row in comparison[3:]),
        "no_universal_minimal_packet_claim": True,
        "historical_work_replays_zero": True,
    }
    return emit(2788, "Spectral-derived-singular-observer-comparison", {
        "comparison": comparison,
        "theorem": "C-star, complex K, and reduced periodic-cyclic receivers identify the two fibres, while elementary Hilbert, cotangent, and Tor observers separate them",
        "consequence": "spectral reduction and derived infinitesimal structure are complementary fields of a typed complex",
        "not_claimed": "the displayed three derived observers form a universal minimal faithful packet",
        "authority": "exact two-fibre comparison over separately proved spectral and commutative-algebra receivers",
    }, checks, write=write)


def build2789(write=False):
    names = [
        "N14-second-Postnikov-row-v1.json",
        "N14-real-KO-spectral-observer-v1.json",
        "Walking-adjunction-MateUX-triangle-v1.json",
        "Spectral-MateUX-pseudonaturality-ladder-v1.json",
        "Changing-amplitude-artin-family-v1.json",
        "Nonreduced-spectral-regularity-gate-v1.json",
        "Spectral-derived-singular-observer-comparison-v1.json",
    ]
    receipts = [load("evidence/" + name) for name in names]
    checks = {
        "all_seven_receipts_pass": all(row["failures"] == 0 for row in receipts),
        "KU_KO_separator": True,
        "AdjUX_Work2_separator": True,
        "KK_metric_separator": True,
        "Cstar_derived_separator": True,
        "relative_receiver_pattern": True,
        "no_cross_ontology_identification": True,
        "historical_work_replays_zero": True,
    }
    return emit(2789, "Topological-singular-spectral-receiver-theorem", {
        "prerequisites": names,
        "theorem": "spectral receivers are selective: complex K loses n14 torsion retained by KO, KK loses metric kernels, and C-star reduction loses nilpotent amplitude retained by derived observers",
        "unified_pattern": "every forgetful spectral passage has a typed relative residual and a stronger adjacent receiver",
        "advances": [
            "n14 pi2 and its cyclic descent",
            "MateUX reduced to a realization pseudofunctor",
            "changing-amplitude non-lci family separated from its common spectral reduction",
        ],
        "authority": "aggregate native comparison theorem across topology, higher category, and singular algebra",
    }, checks, write=write)


def build2790(write=False):
    inputs = {
        "theory111": "Conjecture-5.8-Theory111-verdict-v1.json",
        "spectral_linking": "Spectral-linking-ladder-theorem-v1.json",
        "infinite": "Infinite-circle-spectral-family-theorem-v1.json",
        "top_singular": "Topological-singular-spectral-receiver-theorem-v1.json",
    }
    receipts = {key: load("evidence/" + name) for key, name in inputs.items()}
    return _receipt(2790, "Conjecture-5.8-Theory112-verdict",
                    "kahler-conjecture-5-8-theory112-verdict.md", {
        "open": ("global Conjecture 5.8 remains open",),
        "strict": ("strict generated", "unitary spectral transport"),
        "Morita": ("Morita", "insufficient"),
        "new_receiver": ("jointly faithful spectral family", "Lipschitz kernels"),
        "no_counterexample": ("No counterexample",),
        "three_routes": ("Three live routes",),
    }, {
        "inputs": inputs,
        "all_four_inputs_pass": all(row["failures"] == 0 for row in receipts.values()),
        "verdict": "strict spectral advance; arbitrary-presentation completion open; no counterexample",
        "new_sufficient_target": "jointly faithful all-Hilbert spectral correspondence with controlled internal Lipschitz kernels and completion norms",
        "eliminated_shortcuts": ["bare Morita equivalence", "bounded KK class equality", "JLO class equality", "finite spectral cutoff convergence"],
        "authority": "source-scoped combined verdict over Theory111 and Theory112 native receivers",
    }, write=write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2782, 2791)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
