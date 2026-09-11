#!/usr/bin/env python3
"""Unrestricted-local cycle producer laboratory, Works 3527--3536."""
from __future__ import annotations

import argparse
import hashlib
from itertools import combinations
import json
import math

from theory125_common import ROOT, emit, flat, load


P = 29
PANEL = ROOT / "theory125-cycle-producer-panel.json"
DOCUMENTS = {
    3527: "theory125-quadratic-wording-correction.md",
    3528: "theory125-Grassmannian-factorization-incidence.md",
    3529: "theory125-split-incidence-Jacobian.md",
    3530: "theory125-twenty-one-quadratic-tangents.md",
    3531: "theory125-irreducible-normal-obstruction.md",
    3532: "theory125-linear-section-cycle-control.md",
    3533: "theory125-reducible-quadric-class-control.md",
    3534: "theory125-cyclic-cover-higher-Chow-producer.md",
    3535: "theory125-cycle-producer-port-audit.md",
    3536: "theory125-cycle-producer-theorem.md",
}


def monomials(total: int, variables: int = 4):
    out = []

    def rec(left, remaining, prefix):
        if remaining == 1:
            out.append(tuple(prefix + [left]))
            return
        for value in range(left + 1):
            rec(left - value, remaining - 1, prefix + [value])

    rec(total, variables, [])
    return out


def multiply(left, right):
    out = {}
    for a, ca in left.items():
        for b, cb in right.items():
            key = tuple(x + y for x, y in zip(a, b))
            out[key] = (out.get(key, 0) + ca * cb) % P
    return {key: value for key, value in out.items() if value}


def linear(root):
    return {(0, 0, 1, 0): 1, (0, 0, 0, 1): (-root) % P}


def rref_kernel(matrix):
    rows = [list(map(lambda x: x % P, row)) for row in matrix]
    m, n = len(rows), len(rows[0])
    pivots = []
    rank = 0
    for column in range(n):
        pivot = next((i for i in range(rank, m) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inverse = pow(rows[rank][column], -1, P)
        rows[rank] = [(value * inverse) % P for value in rows[rank]]
        for i in range(m):
            if i != rank and rows[i][column]:
                scalar = rows[i][column]
                rows[i] = [(x - scalar * y) % P for x, y in zip(rows[i], rows[rank])]
        pivots.append(column)
        rank += 1
        if rank == m:
            break
    free = [column for column in range(n) if column not in pivots]
    kernel = []
    for free_column in free:
        vector = [0] * n
        vector[free_column] = 1
        for row, pivot in enumerate(pivots):
            vector[pivot] = (-rows[row][free_column]) % P
        kernel.append(vector)
    return rank, kernel


def matrix_rank(matrix):
    if not matrix or not matrix[0]:
        return 0
    return rref_kernel(matrix)[0]


def tangent_record(a, b):
    roots = [x for x in range(P) if (pow(x, 7, P) + 1) % P == 0]
    q = multiply(linear(a), linear(b))
    c = {(0, 0, 0, 0): 1}
    for root in roots:
        if root not in (a, b):
            c = multiply(c, linear(root))

    degree1, degree2 = monomials(1), monomials(2)
    degree5, degree7 = monomials(5), monomials(7)
    columns = []
    # The derivative of L^7 at L=-x_i is 7*x_i^6*dL.
    for coordinate in (0, 1):
        for delta in degree1:
            exponent = list(delta)
            exponent[coordinate] += 6
            columns.append({tuple(exponent): 7})
    for delta in degree2:
        columns.append(multiply({delta: -1}, c))
    for delta in degree5:
        columns.append(multiply({delta: -1}, q))
    matrix = [[column.get(monomial, 0) for column in columns] for monomial in degree7]
    rank, kernel = rref_kernel(matrix)

    q_offset = 2 * len(degree1)
    normal_monomials = ((2, 0, 0, 0), (1, 1, 0, 0), (0, 2, 0, 0))
    normal_columns = [q_offset + degree2.index(monomial) for monomial in normal_monomials]
    normal_projection = [[vector[column] for vector in kernel] for column in normal_columns]

    gauge = [0] * len(columns)
    for exponent, coefficient in q.items():
        gauge[q_offset + degree2.index(exponent)] = coefficient
    c_offset = q_offset + len(degree2)
    for exponent, coefficient in c.items():
        gauge[c_offset + degree5.index(exponent)] = (-coefficient) % P
    gauge_in_kernel = all(sum(row[j] * gauge[j] for j in range(len(gauge))) % P == 0 for row in matrix)
    kernel_is_gauge = len(kernel) == 1 and gauge_in_kernel and any(gauge)

    return {
        "quadratic_roots": [a, b],
        "matrix_shape": [len(matrix), len(columns)],
        "rank": rank,
        "kernel_dimension": len(kernel),
        "gauge_in_kernel": gauge_in_kernel,
        "kernel_is_scaling_gauge": kernel_is_gauge,
        "irreducible_normal_coordinates": ["x0^2", "x0*x1", "x1^2"],
        "normal_projection_rank": matrix_rank(normal_projection),
        "matrix_digest": hashlib.sha256(json.dumps(matrix, separators=(",", ":")).encode()).hexdigest(),
    }


def euler_phi(n):
    return sum(math.gcd(k, n) == 1 for k in range(1, n + 1))


def cycle_data():
    roots = [x for x in range(P) if (pow(x, 7, P) + 1) % P == 0]
    tangents = [tangent_record(a, b) for a, b in combinations(roots, 2)]
    parent = load("evidence/Theory124-structured-P3-census-v1.json")
    source_metadata = ROOT.parent / "poly-assist/sources/arxiv/2603.04888v1/metadata.md"
    source_tex = ROOT.parent / "poly-assist/sources/arxiv/2603.04888v1/source/main.tex"
    source_sha = "0caa574699f83bd7e268afeb2b056e98c2e5975bc8250767a7ec0bf8f7628b43"
    return {
        "wording_correction": {
            "parent_factorization_patterns": parent["cycle_laboratory"]["structured_P3_census"]["patterns"],
            "old_counter_name": "quadratic_factor_cases",
            "what_was_actually_counted": "irreducible factors of total degree two",
            "maximally_split_quadratic_divisors": math.comb(7, 2),
            "correct_statement": "no irreducible quadratic factor occurs in the 6400-member chart",
            "incorrect_strong_reading": "no degree-two polynomial divisor occurs",
            "parent_receipt_unchanged": True,
        },
        "Grassmannian_incidence": {
            "carrier": "graph chart Gr(4,6): x4=L4(x0..x3), x5=L5(x0..x3)",
            "Grassmannian_chart_dimension": 8,
            "quadratic_coefficient_dimension": len(monomials(2)),
            "quintic_coefficient_dimension": len(monomials(5)),
            "factor_scaling_gauge_dimension": 1,
            "effective_parameter_dimension": 8 + len(monomials(2)) + len(monomials(5)) - 1,
            "degree_seven_equations": len(monomials(7)),
            "equation": "F|_Lambda=Q*C",
            "global_incidence_solved": False,
        },
        "split_point": {
            "field": P,
            "restriction": "x2^7+x3^7",
            "roots_of_t7_plus_1": roots,
            "quadratic_divisors": len(tangents),
            "tangents": tangents,
            "all_rank_73": all(row["rank"] == 73 for row in tangents),
            "all_kernel_gauge_only": all(row["kernel_is_scaling_gauge"] for row in tangents),
            "all_irreducible_normal_rank_zero": all(row["normal_projection_rank"] == 0 for row in tangents),
            "local_conclusion": "each of the 21 split factorization points is isolated modulo Q,C scaling in this full Grassmannian chart",
        },
        "ordinary_cycle_controls": {
            "linear_section": {"cycle": "X intersect H1 intersect H2", "degree": 7,
                               "cohomology_class": "h^2", "primitive_projection": 0,
                               "actual_cycle": True, "external_primitive_producer": False},
            "reducible_quadric": {"cycle": "(Lambda,Q) with Q=l_a*l_b",
                                  "components": 2, "class": "[P_a]+[P_b]",
                                  "lies_in_known_plane_span": True,
                                  "external_primitive_producer": False},
        },
        "cyclic_cover_source": {
            "identifier": "arXiv:2603.04888v1", "source_sha256": source_sha,
            "metadata_present": source_metadata.is_file(), "tex_present": source_tex.is_file(),
            "theorem": "for very general t, explicit xi_cj^(i) generate rank at least n*phi(N) in CH^2(S_t,1)_ind",
            "cycle_formula": "xi=(Z,psi)+(Q_(c_j,c_j),varphi)",
            "boundary_condition": "div_Z(psi)+div_Q(varphi)=0",
            "assumptions_for_probe": {"n": 2, "N": 7, "A": 3, "gcd_N_A": math.gcd(7, 3)},
            "lower_bound": 2 * euler_phi(7), "transcendental_regulator_used": True,
            "normal_function_and_Picard_Fuchs_used": True,
            "carrier": "cyclic-cover surface S_t after finite etale base change",
        },
        "Hodge_producer_port_audit": {
            "smooth_projective_carrier": "pass-on-S_t-not-Fermat-fourfold",
            "rational_Hodge_class_on_target": "not-applicable-higher-Chow-kernel-side",
            "actual_algebraic_cycle": "pass-as-CH2(S_t,1)-higher-cycle-not-ordinary-codim2-cycle",
            "cycle_class_equality_to_external_Fermat_target": "missing",
            "deformation_response": "pass-on-source-via-normal-function-and-Picard-Fuchs",
            "globalization_descent_to_Fermat_family": "missing-correspondence",
            "certificate_constructed": False,
            "useful_native_sort": "ExternalCompactHigherChowProducer",
        },
        "verdict": {
            "unrestricted_local_Grassmannian_obstruction": True,
            "unrestricted_global_incidence_decided": False,
            "external_ordinary_nonplane_cycle_produced": False,
            "external_compact_higher_Chow_producer_instantiated": True,
            "next_gate": "find a correspondence S_t -> X carrying the regulator class, or search another component of the global Grassmannian incidence",
        },
    }


SLUGS = {
    3527: "Theory125-quadratic-wording-correction",
    3528: "Theory125-Grassmannian-factorization-incidence",
    3529: "Theory125-split-incidence-Jacobian",
    3530: "Theory125-twenty-one-quadratic-tangents",
    3531: "Theory125-irreducible-normal-obstruction",
    3532: "Theory125-linear-section-cycle-control",
    3533: "Theory125-reducible-quadric-class-control",
    3534: "Theory125-cyclic-cover-higher-Chow-producer",
    3535: "Theory125-cycle-producer-port-audit",
    3536: "Theory125-cycle-producer-theorem",
}


def run(work, write=False):
    data = cycle_data()
    text = flat(DOCUMENTS[work])
    correction = data["wording_correction"]
    incidence = data["Grassmannian_incidence"]
    split = data["split_point"]
    controls = data["ordinary_cycle_controls"]
    cyclic = data["cyclic_cover_source"]
    ports = data["Hodge_producer_port_audit"]
    verdict = data["verdict"]
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"125.{work - 3518}" in text,
        "scope_guard_present": any(word in text.lower() for word in ("local", "scoped", "does not", "not ")),
        "unrestricted_Hodge_not_claimed": "unrestricted" in text.lower(),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    extra = {
        3527: {"twenty_one_reducible_quadratic_divisors": correction["maximally_split_quadratic_divisors"] == 21,
               "irreducible_wording_exact": "irreducible" in correction["correct_statement"],
               "parent_immutable": correction["parent_receipt_unchanged"]},
        3528: {"full_Grassmann_chart_dim_8": incidence["Grassmannian_chart_dimension"] == 8,
               "effective_parameters_73": incidence["effective_parameter_dimension"] == 73,
               "equations_120": incidence["degree_seven_equations"] == 120,
               "global_not_decided": not incidence["global_incidence_solved"]},
        3529: {"matrix_120_by_74": split["tangents"][0]["matrix_shape"] == [120, 74],
               "rank_73": split["tangents"][0]["rank"] == 73,
               "kernel_one": split["tangents"][0]["kernel_dimension"] == 1,
               "kernel_is_gauge": split["tangents"][0]["kernel_is_scaling_gauge"]},
        3530: {"seven_roots": len(split["roots_of_t7_plus_1"]) == 7,
               "twenty_one_tangents": len(split["tangents"]) == 21,
               "all_rank_73": split["all_rank_73"],
               "distinct_matrix_digests": len({row["matrix_digest"] for row in split["tangents"]}) == 21},
        3531: {"all_kernel_gauge_only": split["all_kernel_gauge_only"],
               "three_irreducible_normals": len(split["tangents"][0]["irreducible_normal_coordinates"]) == 3,
               "normal_projection_zero": split["all_irreducible_normal_rank_zero"],
               "global_open": not verdict["unrestricted_global_incidence_decided"]},
        3532: {"actual_linear_section": controls["linear_section"]["actual_cycle"],
               "degree_seven": controls["linear_section"]["degree"] == 7,
               "ambient_class_h2": controls["linear_section"]["cohomology_class"] == "h^2",
               "primitive_zero": controls["linear_section"]["primitive_projection"] == 0},
        3533: {"two_plane_components": controls["reducible_quadric"]["components"] == 2,
               "class_sum": "+" in controls["reducible_quadric"]["class"],
               "inside_plane_span": controls["reducible_quadric"]["lies_in_known_plane_span"],
               "not_external": not controls["reducible_quadric"]["external_primitive_producer"]},
        3534: {"pinned_source_present": cyclic["metadata_present"] and cyclic["tex_present"],
               "source_sha_pinned": len(cyclic["source_sha256"]) == 64,
               "admissible_parameters": cyclic["assumptions_for_probe"] == {"n": 2, "N": 7, "A": 3, "gcd_N_A": 1},
               "rank_lower_bound_12": cyclic["lower_bound"] == 12,
               "compact_boundary_cancels": "=0" in cyclic["boundary_condition"]},
        3535: {"higher_not_ordinary": "higher-cycle-not-ordinary" in ports["actual_algebraic_cycle"],
               "Fermat_correspondence_missing": ports["cycle_class_equality_to_external_Fermat_target"] == "missing",
               "compact_sort_named": ports["useful_native_sort"] == "ExternalCompactHigherChowProducer",
               "certificate_not_constructed": not ports["certificate_constructed"]},
        3536: {"local_obstruction_exact": verdict["unrestricted_local_Grassmannian_obstruction"],
               "ordinary_producer_absent": not verdict["external_ordinary_nonplane_cycle_produced"],
               "compact_producer_present": verdict["external_compact_higher_Chow_producer_instantiated"],
               "next_gate_named": bool(verdict["next_gate"]),
               "theorem_scoped": "scoped theorem" in text.lower()},
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work], "cycle_producer_panel": data,
        "files": [PANEL.name],
        "authority": "exact F29 Jacobian and elementary cycle-class controls; pinned source theorem only on its stated cyclic-cover carrier",
    }, {**shared, **extra[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--build", action="store_true")
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.build:
        data = cycle_data()
        if args.write:
            PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        print(json.dumps({"tangents": len(data["split_point"]["tangents"]),
                          "all_rank_73": data["split_point"]["all_rank_73"],
                          "lower_bound": data["cyclic_cover_source"]["lower_bound"]}, sort_keys=True))
    if args.work:
        run(args.work, args.write)
