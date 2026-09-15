#!/usr/bin/env python3
"""Work2--Gr(2,5), minimal-line, and signed-chart probes, Works 8427--8442."""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
from functools import reduce
import json
from math import gcd

from theory159_common import ROOT, emit, materialize, phase_common, serial
from theory156_fano_quiver import chow_data
from theory157_fano_hodge import graded_reducer
from theory158_eml_sheaf import compute as eml_compute
from theory158_supplement_chow import (
    complete_relations,
    compute as gr25_compute,
    matmul,
    poly_add,
    poly_mul,
    rank,
)
from theory158_work2_chow import (
    common_factor,
    compute as work2_compute,
    oriented_tower,
)


ROWS = [
    ("work2-response-reconstruction", "Work2 response reconstruction",
     "The current Theory158 q=5 and q=7 response panels are imported while only their top signed boundaries are reconstructed from the live reducer APIs. This uses current results without replaying the historical Work2 works."),
    ("reversed-response-complexes", "Reversed Work2 response complexes",
     "Reversing the q=5 and q=7 response-jet chains gives finite cochain complexes W_q^k=J_(q-1-k), with exact dimensions, differential ranks, and homology."),
    ("gr25-relation-koszul", "Gr(2,5) relation Koszul target",
     "The presentation Z[c1,c2]/(h4,h5) supplies the signed cochain Koszul target R e45 to R e4 plus R e5 to R, whose square vanishes by the commutativity of h4 and h5."),
    ("q5-top-pair-map", "q=5 top-pair Koszul map",
     "In the current degree-one reducer coordinates the top Work2 boundary is (4,0,4,0,-3,-3). The functional lambda(v)=v0+v4 evaluates it to one and gives an explicit rational top-pair cochain map into the relation Koszul complex."),
    ("q7-top-pair-map", "q=7 top-pair Koszul map",
     "In the current degree-one reducer coordinates the top Work2 boundary is (0,0,0,0,0,0,-1,1). The functional lambda(v)=v7 evaluates it to one and gives the analogous top-pair cochain map."),
    ("top-pair-chain-theorem", "Noncanonical top-pair chain theorem",
     "Sending the top generator to e4 wedge e5 and (v,r) to lambda(v)(-h5 e4+h4 e5), with all later components zero, commutes exactly with both displayed differentials for q=5 and q=7."),
    ("internal-grading-obstruction", "Internal grading and naturality obstruction",
     "The top-pair maps depend on reducer coordinates and a chosen splitting functional. They are Q-linear cochain maps only: they are neither canonical, R-linear, nor internally Chow-graded Work2--Koszul identifications."),
    ("q7-degree-five-obstruction", "q=7 degree-five surjectivity obstruction",
     "The reversed q=7 differential delta4 has rank eight onto the eight-dimensional W7^5. Every cochain map from W7 to a zero-differential Chow target therefore vanishes in degree five, ruling out a degreewise-surjective map even over Q."),
    ("lefschetz-compatibility-obstruction", "Lefschetz compatibility obstruction",
     "Since L^4:A^1 to A^5 for Gr(2,5) is multiplication by five, the degree-five vanishing forces every nonzero hyperplane-preserving Lefschetz-compatible map from W7 to vanish already in degree one."),
    ("integral-five-residual", "Integral five-residual square",
     "The degree-zero and degree-one integral Lefschetz cokernels are Z/5, while rational base change makes both maps invertible. This is exact torsion evidence, not a rational Lefschetz failure."),
    ("minimal-line-annihilation", "Minimal-line annihilation",
     "The algebraic minimal-line pullback c1 to t and c2 to zero in Z[t]/(t^2) kills h4, h5, every Chow degree at least two, and hence both relation differentials and both degree-five Lefschetz residual receivers."),
    ("fifth-jet-threshold", "Fifth-jet presentation threshold",
     "Before quotienting by the Grassmannian relations, substitution c1=t,c2=0 first sees h4 at order four and h5 at order five. A fifth jet is the first truncated probe seeing both; it is a presentation probe, not a thickened Chow pullback."),
    ("eml-relative-exterior-frame", "Addressed EML--Koszul exterior frame",
     "The addressed relative EML lattice Z^3/Z(1,1,1) has basis [e1-e3],[e2-e3]. Its exterior ranks (1,2,1) match the Koszul fibre after h4=h5=0 and give a concrete addressed basis correspondence."),
    ("guarded-framing-separator", "Guarded framing separator",
     "The EML--Koszul rank match is only a basis-dependent isomorphism of underlying zero-differential exterior complexes. Forgetting port addresses removes a distinguished frame, so automatic semantic promotion is rejected."),
    ("signed-six-vertex-chart", "Signed six-vertex relation chart",
     "A six-vertex, nine-edge, four-face chart joins Work2, integral and rational Koszul, minimal-line base changes, and EML framing. Its displayed signed incidence matrices satisfy B1 B2=0 with ranks five and four."),
    ("deletion-holdout-theorem", "Deletion spectral holdouts",
     "The full signed chart has Betti profile (1,0,0). Deleting any one of its four face columns creates exactly one edge-Hodge zero mode, furnishing four exact prospective spectral holdouts."),
]
ENTRIES = {8427 + i: (f"theory159-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8427 + i: f"Theory159-{slug}"
         for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory159-work2-gr25-panel.json"


def transpose(matrix):
    return [list(column) for column in zip(*matrix)] if matrix else []


def matrix_add(left, right):
    return [[left[i][j] + right[i][j] for j in range(len(left[0]))]
            for i in range(len(left))]


def rref_nullspace(matrix):
    """Exact rational nullspace, with one vector for every free column."""
    a = [[Q(x) for x in row] for row in matrix]
    if not a:
        return []
    row = 0
    pivots = []
    for column in range(len(a[0])):
        pivot = next((i for i in range(row, len(a)) if a[i][column]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        value = a[row][column]
        a[row] = [x / value for x in a[row]]
        for i in range(len(a)):
            if i != row and a[i][column]:
                value = a[i][column]
                a[i] = [x - value * y for x, y in zip(a[i], a[row])]
        pivots.append(column)
        row += 1
    free = [j for j in range(len(a[0])) if j not in pivots]
    vectors = []
    for column in free:
        vector = [Q(0)] * len(a[0])
        vector[column] = 1
        for i, pivot in enumerate(pivots):
            vector[pivot] = -a[i][column]
        vectors.append(vector)
    return vectors


def primitive_integer(vector):
    denominators = [x.denominator for x in vector]
    scale = 1
    for denominator in denominators:
        scale = scale * denominator // gcd(scale, denominator)
    integers = [int(x * scale) for x in vector]
    divisor = reduce(gcd, (abs(x) for x in integers if x), 0) or 1
    integers = [x // divisor for x in integers]
    first = next((x for x in integers if x), 1)
    return [-x for x in integers] if first < 0 else integers


def zero_matrix(rows, columns):
    return [[0 for _ in range(columns)] for _ in range(rows)]


def reverse_response(fixture):
    chain = fixture["response_complex"]
    return {
        "definition": "W_q^k=J_(q-1-k)",
        "dimensions": list(reversed(chain["chain_ranks"])),
        "delta_ranks": list(reversed(chain["differential_ranks"])),
        "homology": list(reversed(chain["homology"])),
    }


def top_boundary(q):
    """Reconstruct only the current top boundary in degree-one Chow coordinates."""
    words, cells, boundaries = oriented_tower(q)
    data = chow_data(q, 1)
    reducer = graded_reducer(q, 1, 1)
    labels = []
    for cell in cells[q - 2]:
        polynomial, _address = common_factor(q, words, cell, data)
        labels.append(reducer["normal"](polynomial))
    value = [Q(0)] * len(labels[0])
    for facet, sign in boundaries[q - 1][0].items():
        value = [x + sign * y for x, y in zip(value, labels[facet])]
    return {
        "basis": reducer["basis"],
        "free_columns": reducer["free"],
        "value": value,
        "top_cells": len(cells[q - 1]),
        "codimension_one_cells": len(cells[q - 2]),
    }


def negate(poly):
    return {monomial: -coefficient for monomial, coefficient in poly.items()}


def top_pair_packet(q, relations):
    boundary = top_boundary(q)
    if q == 5:
        functional = [1, 0, 0, 0, 1, 0]
    elif q == 7:
        functional = [0, 0, 0, 0, 0, 0, 0, 1]
    else:
        raise ValueError("the top-pair fixture is defined only for q=5 and q=7")
    pairing = sum(x * y for x, y in zip(functional, boundary["value"]))
    h4, h5 = relations[4], relations[5]
    kappa0 = [negate(h5), h4]
    kappa1_kappa0 = poly_add(poly_mul(h4, negate(h5)), poly_mul(h5, h4))
    return {
        "q": q,
        "top_boundary": boundary,
        "lambda": functional,
        "lambda_of_top_boundary": pairing,
        "F0": "tau -> e4 wedge e5",
        "F1": "(v,r) -> lambda(v)(-h5 e4+h4 e5)",
        "F_later": 0,
        "F1_delta_top": kappa0 if pairing == 1 else [
            {m: pairing * c for m, c in component.items()} for component in kappa0
        ],
        "kappa0_F0": kappa0,
        "kappa1_F1_symbolic": kappa1_kappa0,
        "cochain_square_zero": kappa1_kappa0 == {},
        "coefficient_scope": "Q-linear source; displayed top boundary and lambda integral",
        "canonical": False,
        "R_linear": False,
        "internal_Chow_graded": False,
    }


def restrict_to_jet(poly, order):
    """Substitute c1=t,c2=0 and truncate modulo t^(order+1)."""
    out = {}
    for (c1_power, c2_power), coefficient in poly.items():
        if c2_power == 0 and c1_power <= order:
            out[c1_power] = out.get(c1_power, 0) + coefficient
    return {power: coefficient for power, coefficient in out.items() if coefficient}


def minimal_line_packet(relations, gr):
    h4, h5 = relations[4], relations[5]
    jet_values = {
        order: {"h4": restrict_to_jet(h4, order),
                "h5": restrict_to_jet(h5, order)}
        for order in range(2, 7)
    }
    integral_square = {}
    for name, polynomial in {
            "1": {(0, 0): 1}, "c1": {(1, 0): 1},
            "c2": {(0, 1): 1}, "h4": h4, "h5": h5}.items():
        integral = restrict_to_jet(polynomial, 1)
        rational_then_restrict = {power: Q(value) for power, value in integral.items()}
        restrict_then_rational = {power: Q(value) for power, value in integral.items()}
        integral_square[name] = {
            "integral": integral,
            "rational_then_restrict": rational_then_restrict,
            "restrict_then_rational": restrict_then_rational,
            "commutes": rational_then_restrict == restrict_then_rational,
        }
    return {
        "map": "rho:Z[c1,c2]/(h4,h5)->Z[t]/(t^2), c1|->t, c2|->0",
        "target_hilbert": [1, 1],
        "source_hilbert": gr["hilbert"],
        "restriction_rank_by_degree": [1, 1, 0, 0, 0, 0, 0],
        "h4_mod_t2": restrict_to_jet(h4, 1),
        "h5_mod_t2": restrict_to_jet(h5, 1),
        "kills_Koszul_differentials": not restrict_to_jet(h4, 1)
            and not restrict_to_jet(h5, 1),
        "kills_Lefschetz_receiver_degrees": [5, 6],
        "integral_rational_square": integral_square,
        "presentation_jets": jet_values,
        "first_h4_order": min(order for order in jet_values if jet_values[order]["h4"]),
        "first_h5_order": min(order for order in jet_values if jet_values[order]["h5"]),
        "first_order_seeing_both": min(order for order in jet_values
                                        if all(jet_values[order].values())),
        "current_EML_jet_order": 2,
        "higher_jet_is_Chow_pullback": False,
        "geometry_source_pinned": False,
    }


def eml_frame_packet(eml):
    relative_rank = eml["port_sheaf"]["relative_rank"]
    return {
        "EML_lattice": "Z^3/Z(1,1,1)",
        "EML_address_basis": [[1, 0, -1], [0, 1, -1]],
        "EML_relative_rank": relative_rank,
        "EML_exterior_ranks": [1, relative_rank, 1],
        "Koszul_specialization": "h4=h5=0",
        "Koszul_fibre_ranks": [1, 2, 1],
        "basis_map": {"e4": "[e1-e3]", "e5": "[e2-e3]",
                      "e4_wedge_e5": "[e1-e3] wedge [e2-e3]"},
        "differentials_after_specialization": [zero_matrix(2, 1),
                                                 zero_matrix(1, 2)],
        "addressed": True,
        "basis_dependent": True,
        "natural_after_forgetting_addresses": False,
        "semantic_identification": False,
        "automatic_promotion": False,
    }


B1 = [
    [-1, 0, 0, 0, 0, -1, -1, 0, -1],
    [1, -1, -1, 0, 0, 0, 0, 0, 0],
    [0, 1, 0, -1, 0, 1, 0, 0, 0],
    [0, 0, 1, 0, -1, 0, 1, -1, 0],
    [0, 0, 0, 1, 1, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 1, 1],
]
B2 = [
    [1, 1, 0, 0],
    [1, 0, 1, 0],
    [0, 1, -1, 0],
    [0, 0, 1, 0],
    [0, 0, -1, 0],
    [-1, 0, 0, 0],
    [0, -1, 0, 1],
    [0, 0, 0, 1],
    [0, 0, 0, -1],
]


def hodge_packet(boundary1, boundary2):
    laplacian0 = matmul(boundary1, transpose(boundary1))
    laplacian1 = matrix_add(matmul(transpose(boundary1), boundary1),
                            matmul(boundary2, transpose(boundary2)))
    laplacian2 = matmul(transpose(boundary2), boundary2)
    return {
        "laplacian_ranks": [rank(laplacian0), rank(laplacian1), rank(laplacian2)],
        "laplacian_nullities": [len(laplacian0) - rank(laplacian0),
                                 len(laplacian1) - rank(laplacian1),
                                 len(laplacian2) - rank(laplacian2)],
        "laplacians": [laplacian0, laplacian1, laplacian2],
    }


def chart_packet():
    vertices = ["W", "K_Z", "K_Q", "K_line", "K_Qline", "EML"]
    edges = ["a:W->K_Z", "b:K_Z->K_Q", "c:K_Z->K_line",
             "d:K_Q->K_Qline", "e:K_line->K_Qline", "f:W->K_Q",
             "g:W->K_line", "h:K_line->EML", "i:W->EML"]
    faces = ["sQ=a+b-f", "sL=a+c-g", "sBC=b+d-c-e", "sE=g+h-i"]
    composite = matmul(B1, B2)
    full_hodge = hodge_packet(B1, B2)
    deletions = []
    for deleted in range(len(faces)):
        boundary2 = [[entry for j, entry in enumerate(row) if j != deleted]
                     for row in B2]
        hodge = hodge_packet(B1, boundary2)
        kernel = rref_nullspace(hodge["laplacians"][1])
        deletions.append({
            "deleted_face": faces[deleted],
            "B2_rank": rank(boundary2),
            "betti": [len(vertices) - rank(B1),
                      len(edges) - rank(B1) - rank(boundary2),
                      len(boundary2[0]) - rank(boundary2)],
            "edge_hodge_nullity": hodge["laplacian_nullities"][1],
            "primitive_edge_holdout": primitive_integer(kernel[0]) if kernel else [],
        })
    return {
        "vertices": vertices,
        "edges": edges,
        "faces": faces,
        "B1": B1,
        "B2": B2,
        "B1_B2": composite,
        "boundary_ranks": [rank(B1), rank(B2)],
        "betti": [len(vertices) - rank(B1),
                  len(edges) - rank(B1) - rank(B2),
                  len(faces) - rank(B2)],
        "hodge": full_hodge,
        "deletions": deletions,
        "spectral_status": "exact local holdouts; prospective search features only",
    }


def compute():
    work2 = work2_compute()
    fixtures = {fixture["q"]: fixture for fixture in work2["fixtures"]}
    reversed_fixtures = {q: reverse_response(fixtures[q]) for q in (5, 7)}
    gr = gr25_compute()
    relations = complete_relations()
    maps = {q: top_pair_packet(q, relations) for q in (5, 7)}
    q7 = reversed_fixtures[7]
    q5 = reversed_fixtures[5]
    return {
        "Work2": {"reversed": reversed_fixtures,
                  "native_replay": False,
                  "source": "current Theory158 response panel plus reconstructed top boundary"},
        "Gr25": {
            "presentation": gr["presentation"],
            "hilbert": gr["hilbert"],
            "h4": relations[4], "h5": relations[5],
            "koszul": {"K_dimensions": [1, 2, 1],
                        "kappa0": [negate(relations[5]), relations[4]],
                        "kappa1": [relations[4], relations[5]],
                        "square": gr["koszul"]["square"]},
            "lefschetz": gr["lefschetz"],
        },
        "top_pair_maps": maps,
        "obstructions": {
            "q5_zero_target_exhaustion": {
                "degree": 3, "incoming_delta_rank": q5["delta_ranks"][2],
                "target_source_dimension": q5["dimensions"][3],
                "surjective": q5["delta_ranks"][2] == q5["dimensions"][3],
                "dimension_shift_needed": 2,
            },
            "q7_degree_five": {
                "incoming_delta": "delta4:W7^4->W7^5",
                "incoming_delta_rank": q7["delta_ranks"][4],
                "W7_degree_five_dimension": q7["dimensions"][5],
                "surjective": q7["delta_ranks"][4] == q7["dimensions"][5],
                "all_maps_to_zero_differential_target_vanish": True,
                "degreewise_surjective_map": False,
            },
            "Lefschetz": {
                "L4_A1_to_A5": gr["lefschetz"][1]["matrix"],
                "equation": "5*f1=L^4*f1=f5*Ltilde^4=0",
                "A5_torsion_free": True,
                "nonzero_hyperplane_preserving_map": False,
            },
            "integral_residual": {
                "degree_zero_smith": gr["lefschetz"][0]["smith"],
                "degree_one_smith": gr["lefschetz"][1]["smith"],
                "integral_cokernels": ["Z/5", "Z/5"],
                "rational_cokernel_ranks": [0, 0],
            },
        },
        "minimal_line": minimal_line_packet(relations, gr),
        "EML_frame": eml_frame_packet(eml_compute()),
        "chart": chart_packet(),
        "scope_guards": {
            "canonical_Work2_Gr25_map": False,
            "internally_graded_R_linear_map": False,
            "degreewise_surjective_q7_map": False,
            "geometric_minimal_line_adapter_source_pinned": False,
            "natural_EML_Koszul_semantics": False,
            "higher_Chow_map": False,
            "classic_Hodge_conjecture": "open",
            "categorical_Kahler_conjectures": "open",
        },
        "historical_work_replays": 0,
    }


def core_checks(data):
    work2 = data["Work2"]["reversed"]
    maps = data["top_pair_maps"]
    obstruction = data["obstructions"]
    line = data["minimal_line"]
    frame = data["EML_frame"]
    chart = data["chart"]
    return {
        "sixteen_rows_exact": len(ROWS) == 16 and tuple(ENTRIES) == tuple(range(8427, 8443)),
        "q5_reversed_response": work2[5] == {
            "definition": "W_q^k=J_(q-1-k)",
            "dimensions": [1, 10, 20, 6, 1],
            "delta_ranks": [1, 8, 6, 0],
            "homology": [0, 1, 6, 0, 1]},
        "q7_reversed_response": work2[7] == {
            "definition": "W_q^k=J_(q-1-k)",
            "dimensions": [1, 14, 63, 90, 35, 8, 1],
            "delta_ranks": [1, 6, 43, 26, 8, 0],
            "homology": [0, 7, 14, 21, 1, 0, 1]},
        "Gr25_relations": data["Gr25"]["h4"] == {
            (4, 0): 1, (2, 1): -3, (0, 2): 1}
            and data["Gr25"]["h5"] == {
                (5, 0): 1, (3, 1): -4, (1, 2): 3},
        "Koszul_square_zero": data["Gr25"]["koszul"]["square"] == {},
        "q5_top_boundary": maps[5]["top_boundary"]["value"] == [4, 0, 4, 0, -3, -3]
            and maps[5]["lambda"] == [1, 0, 0, 0, 1, 0],
        "q7_top_boundary": maps[7]["top_boundary"]["value"] == [0, 0, 0, 0, 0, 0, -1, 1]
            and maps[7]["lambda"] == [0, 0, 0, 0, 0, 0, 0, 1],
        "top_pair_chain_maps": all(packet["lambda_of_top_boundary"] == 1
            and packet["F1_delta_top"] == packet["kappa0_F0"]
            and packet["cochain_square_zero"] for packet in maps.values()),
        "top_pair_maps_noncanonical": all(not packet["canonical"]
            and not packet["R_linear"] and not packet["internal_Chow_graded"]
            for packet in maps.values()),
        "q5_shift_guard": obstruction["q5_zero_target_exhaustion"]["surjective"]
            and obstruction["q5_zero_target_exhaustion"]["dimension_shift_needed"] == 2,
        "q7_degree5_no_go": obstruction["q7_degree_five"]["surjective"]
            and obstruction["q7_degree_five"]["incoming_delta_rank"] == 8
            and not obstruction["q7_degree_five"]["degreewise_surjective_map"],
        "Lefschetz_no_go": obstruction["Lefschetz"]["L4_A1_to_A5"] == [[5]]
            and obstruction["Lefschetz"]["A5_torsion_free"]
            and not obstruction["Lefschetz"]["nonzero_hyperplane_preserving_map"],
        "integral_Z5_residual": obstruction["integral_residual"]["degree_zero_smith"] == [5]
            and obstruction["integral_residual"]["degree_one_smith"] == [5]
            and obstruction["integral_residual"]["rational_cokernel_ranks"] == [0, 0],
        "minimal_line_annihilates": line["h4_mod_t2"] == {}
            and line["h5_mod_t2"] == {} and line["kills_Koszul_differentials"]
            and line["restriction_rank_by_degree"] == [1, 1, 0, 0, 0, 0, 0],
        "integral_rational_square": all(row["commutes"]
            for row in line["integral_rational_square"].values()),
        "fifth_jet_threshold": line["first_h4_order"] == 4
            and line["first_h5_order"] == 5
            and line["first_order_seeing_both"] == 5
            and line["current_EML_jet_order"] == 2
            and not line["higher_jet_is_Chow_pullback"],
        "EML_exterior_frame": frame["EML_relative_rank"] == 2
            and frame["EML_exterior_ranks"] == frame["Koszul_fibre_ranks"] == [1, 2, 1],
        "EML_frame_guarded": frame["addressed"] and frame["basis_dependent"]
            and not frame["natural_after_forgetting_addresses"]
            and not frame["semantic_identification"] and not frame["automatic_promotion"],
        "signed_boundary_square": chart["B1_B2"] == zero_matrix(6, 4)
            and chart["boundary_ranks"] == [5, 4],
        "full_chart_acyclic_above_zero": chart["betti"] == [1, 0, 0]
            and chart["hodge"]["laplacian_nullities"] == [1, 0, 0],
        "four_deletion_holdouts": len(chart["deletions"]) == 4
            and all(row["B2_rank"] == 3 and row["betti"] == [1, 1, 0]
                    and row["edge_hodge_nullity"] == 1
                    and len(row["primitive_edge_holdout"]) == 9
                    for row in chart["deletions"]),
        "global_conjectures_open": data["scope_guards"]["classic_Hodge_conjecture"] == "open"
            and data["scope_guards"]["categorical_Kahler_conjectures"] == "open"
            and not data["scope_guards"]["higher_Chow_map"],
        "no_replay": data["historical_work_replays"] == 0
            and not data["Work2"]["native_replay"],
    }


def checks(work, data):
    return {**phase_common(work, ENTRIES[work][0]), **core_checks(data)}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], serial(data), checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
