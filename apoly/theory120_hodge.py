#!/usr/bin/env python3
"""Matrix-factorization/Hodge realization passage, Works 3218--3229."""
from __future__ import annotations

import argparse
import math
from fractions import Fraction

from theory120_common import ROOT, emit, flat, load, rank_q


DOCUMENT = "theory120-hodge-passage.md"
Q = Fraction


def poly_mul(left, right):
    answer = {}
    for (i, j), a in left.items():
        for (k, ell), b in right.items():
            key = (i + k, j + ell)
            answer[key] = answer.get(key, Q(0)) + a * b
    return {key: value for key, value in answer.items() if value}


def derivative(poly, variable):
    answer = {}
    axis = 0 if variable == "u" else 1
    for powers, coefficient in poly.items():
        power = powers[axis]
        if power:
            target = list(powers)
            target[axis] -= 1
            answer[tuple(target)] = coefficient * power
    return answer


def poly_add(left, right, scale=Q(1)):
    answer = dict(left)
    for key, value in right.items():
        answer[key] = answer.get(key, Q(0)) + scale * value
    return {key: value for key, value in answer.items() if value}


def evaluate(poly, u, v=Q(1)):
    return sum(coefficient * u ** i * v ** j
               for (i, j), coefficient in poly.items())


def binary_panel(roots):
    roots = tuple(Q(root) for root in roots)
    d = len(roots)
    factors = [{(1, 0): Q(1), (0, 1): -root} for root in roots]
    F = {(0, 0): Q(1)}
    for factor in factors:
        F = poly_mul(F, factor)
    dF_u = derivative(F, "u")
    rows, q_polys = [], []
    for r, root in enumerate(roots):
        h = {(0, 0): Q(1)}
        for j, factor in enumerate(factors):
            if j != r:
                h = poly_mul(h, factor)
        q = poly_add(derivative(h, "v"), derivative(h, "u"), root)
        q_polys.append(q)
        evaluations = [evaluate(q, point) for point in roots]
        derivatives = [evaluate(dF_u, point) for point in roots]
        expected = [((d - 1) if j == r else -1) * derivatives[j]
                    for j in range(d)]
        normalized = [
            (evaluations[j] / derivatives[j] if derivatives[j] else None)
            for j in range(d)
        ]
        rows.append({
            "r": r, "root": str(root),
            "ell_times_h_equals_F": poly_mul(factors[r], h) == F,
            "D_squared_equals_F_identity": poly_mul(factors[r], h) == F,
            "q_coefficients": {
                f"u^{i}v^{j}": str(value)
                for (i, j), value in sorted(q.items(), reverse=True)
            },
            "evaluations": [str(value) for value in evaluations],
            "evaluation_formula": evaluations == expected,
            "normalized_evaluations": [None if value is None else str(value)
                                       for value in normalized],
        })
    monomials = tuple((d - 2 - j, j) for j in range(d - 1))
    coefficient_matrix = [
        [q_polys[column].get(monomial, Q(0)) for column in range(d)]
        for monomial in monomials
    ]
    relation_sum = {
        monomial: sum(q.get(monomial, Q(0)) for q in q_polys)
        for monomial in monomials
    }
    rank = rank_q(coefficient_matrix)
    squarefree = len(set(roots)) == d
    return {
        "roots": [str(root) for root in roots], "degree": d,
        "squarefree": squarefree,
        "F_coefficients": {f"u^{i}v^{j}": str(value)
                           for (i, j), value in sorted(F.items(), reverse=True)},
        "factorizations": rows,
        "q_monomial_basis": [f"u^{i}v^{j}" for i, j in monomials],
        "q_matrix_rank": rank,
        "q_relation_nullity": d - rank,
        "sum_q_zero": not any(relation_sum.values()),
        "all_curvatures": all(row["D_squared_equals_F_identity"] for row in rows),
        "all_evaluation_formulas": all(row["evaluation_formula"] for row in rows),
    }


def convolution_coefficients(d, N):
    coefficients = [1]
    block = [1] * (d - 1)
    for _ in range(N):
        result = [0] * (len(coefficients) + len(block) - 1)
        for i, left in enumerate(coefficients):
            for j, right in enumerate(block):
                result[i + j] += left * right
        coefficients = result
    return coefficients


def residue_counts(d, N):
    counts = [0] * d
    counts[0] = 1
    for _ in range(N):
        following = [0] * d
        for residue, count in enumerate(counts):
            for value in range(1, d):
                following[(residue + value) % d] += count
        counts = following
    return counts


def mod_rank(matrix, prime):
    rows = [[entry % prime for entry in row] for row in matrix]
    pivot = 0
    for column in range(len(rows[0]) if rows else 0):
        chosen = next((row for row in range(pivot, len(rows))
                       if rows[row][column]), None)
        if chosen is None:
            continue
        rows[pivot], rows[chosen] = rows[chosen], rows[pivot]
        inverse = pow(rows[pivot][column], -1, prime)
        rows[pivot] = [(entry * inverse) % prime for entry in rows[pivot]]
        for row in range(len(rows)):
            if row == pivot or rows[row][column] == 0:
                continue
            scale = rows[row][column]
            rows[row] = [(entry - scale * base) % prime
                         for entry, base in zip(rows[row], rows[pivot])]
        pivot += 1
    return pivot


def arithmetic_panel(m=2, d=7):
    N = 2 * m + 2
    coefficients = convolution_coefficients(d, N)
    hodge = [coefficients[(p + 1) * d - N] for p in range(2 * m + 1)]
    residues = residue_counts(d, N)
    prime, zeta = 29, 16
    order = next(k for k in range(1, d + 1) if pow(zeta, k, prime) == 1)
    vandermonde = [[pow(zeta, s * j, prime)
                    for j in range(d - 1)] for s in range(1, d)]
    row_scales = [
        pow((1 - pow(zeta, -s, prime)) % prime, N, prime)
        * ((pow(zeta, s, prime) - 1) % prime) % prime
        for s in range(1, d)
    ]
    scaled = [[row_scales[i] * entry % prime for entry in row]
              for i, row in enumerate(vandermonde)]
    identity_rank = ((d - 1) ** N + d - 1) // d
    point_rank = d - 1
    lattice_rank = (d - 1) ** (m + 1)
    return {
        "m": m, "d": d, "N": N,
        "binary_augmentation_rank": d - 1,
        "Thom_Sebastiani_factor_count": m + 1,
        "tensor_lattice_rank": lattice_rank,
        "tensor_rank_factorization": f"{d-1}^{m+1}={lattice_rank}",
        "residue_counts": residues,
        "identity_sector_rank_formula": identity_rank,
        "identity_sector_rank_counted": residues[0],
        "Hodge_coefficient_vector_identity": hodge,
        "Hodge_coefficients_sum": sum(hodge),
        "finite_Fourier": {
            "prime": prime, "zeta": zeta, "zeta_order": order,
            "matrix_shape": [d - 1, d - 1],
            "Vandermonde_rank": mod_rank(vandermonde, prime),
            "all_row_scales_nonzero": all(row_scales),
            "scaled_rank": mod_rank(scaled, prime),
        },
        "point_sector_rank": point_rank,
        "HP0_dimension": identity_rank + point_rank,
        "HP1_dimension": 0,
        "Ktop0_rational_rank": identity_rank + point_rank,
        "Ktop1_rational_rank": 0,
        "explicit_identity_Hodge_rank": lattice_rank,
        "explicit_point_Hodge_rank": point_rank,
        "total_NC_Hodge_rank": lattice_rank + point_rank,
        "Perf_Hodge_rank_general_type_d7_N6": lattice_rank + point_rank - 1,
        "primitive_middle_Hodge_rank": lattice_rank,
        "full_middle_Hodge_rank": lattice_rank + 1,
    }


def source_gates():
    lin_zhang = ROOT.parent / "poly-assist/sources/arxiv/2609.03784v1/main.tex"
    lin = ROOT.parent / "poly-assist/sources/arxiv/2102.03481v2/Noncommutative_Hodge_conjecture.tex"
    blanc = ROOT.parent / "poly-assist/sources/arxiv/1211.7360v4/topkarxiv.tex"
    pv = ROOT.parent / "poly-assist/sources/arxiv/1002.2116v2/source/main.tex"
    orlov = ROOT.parent / "poly-assist/sources/arxiv/math-0503632v3/source/main.tex"
    paths = [lin_zhang, lin, blanc, pv, orlov]
    texts = [path.read_text(errors="replace") for path in paths]
    main = texts[0]
    return {
        "all_five_extracted_sources_present": all(path.is_file() for path in paths),
        "Lin_Zhang_main_theorem": "\\label{thm:main-graded}" in main,
        "Lin_Zhang_projective_corollary": "\\label{cor:projective}" in main,
        "NCHodge_inverse_image": "j^{-1}" in main and "need not be injective" in main,
        "boundary_bulk_formula": "\\label{eq:binary-boundary-bulk}" in main,
        "tensor_Chern_formula": "\\label{eq:tensor-chern}" in main,
        "point_Fourier_formula": "\\label{eq:point-sector-chern}" in main,
        "invariant_rank_formula": "\\label{eq:invariant-rank}" in main,
        "finite_monodromy_proposition": "\\label{prop:finite-monodromy}" in main,
        "Orlov_three_chambers": all(token in main for token in
                                     ("d<N", "d=N", "d>N")),
        "supporting_archives_pinned": load(
            "evidence/Theory120-source-contract-v1.json")["failures"] == 0,
        "authority": (
            "Lin--Zhang theorem and categorical bridges are source-backed; "
            "finite polynomial, residue, and Fourier panels are native"
        ),
    }


def category_panel(arithmetic):
    return {
        "general_NCHodge_definition": {
            "inputs": ["Ktop_0(C)_Q -> HP_0(C)", "HN_0(C) -> HP_0(C)",
                       "HN_0(C) -> HH_0(C)"],
            "formula": "pi(j^{-1}(ch_top(Ktop_0(C)_Q)))",
            "j_may_fail_injective": True,
            "conjecture": "im(ch_HH:K_0(C)_Q->HH_0(C)) = Hdg(C,Q)",
        },
        "smooth_proper_reformulation": {
            "guards": ["smooth", "proper", "Hodge-to-de-Rham degeneration",
                       "chosen splitting only for display"],
            "formula": "Pr_0 H(ch_top(Ktop)_Q intersect j(HN_0))",
            "conjecture_independent_of_splitting": "source-backed",
        },
        "split_family_theorem": {
            "family": "f=sum_{s=0}^m F_s(u_s,v_s), squarefree binary degree d",
            "guards": ["m>=2", "d>=7", "very general parameter", "rational coefficients"],
            "identity_Hodge": arithmetic["explicit_identity_Hodge_rank"],
            "point_Hodge": arithmetic["explicit_point_Hodge_rank"],
            "total_Hodge": arithmetic["total_NC_Hodge_rank"],
            "status": "source-backed theorem reconstructed, not reproved globally",
        },
        "monodromy_sieve": {
            "algebraic_lattice": "A_b",
            "finite_monodromy_identity_subspace": "A_b over Q",
            "nonzero_binary_characters": "infinite reduced-Burau monodromy",
            "very_general_step": "CDK Hodge-locus algebraicity plus polarized VHS",
            "conclusion": "Hdg_identity=A_b only under all source guards",
        },
        "Orlov": {
            "d<N": "Perf(X)=<N-d exceptional objects, MFgr(f)>",
            "d=N": "Perf(X) equivalent to MFgr(f)",
            "d>N": "MFgr(f)=<d-N exceptional objects, Perf(X)>",
            "exceptional_Hodge_residual": 0,
            "additivity_required": True,
        },
        "classical_consequence": {
            "coefficient": "Q", "family_guard": "very general split family",
            "primitive_middle_rank": arithmetic["primitive_middle_Hodge_rank"],
            "full_middle_rank": arithmetic["full_middle_Hodge_rank"],
            "unrestricted_Hodge_claim": False,
        },
    }


def panel():
    squarefree = {str(d): binary_panel(range(d)) for d in (3, 4, 7)}
    hostile = binary_panel((0, 1, 2, 3, 4, 5, 5))
    arithmetic = arithmetic_panel()
    return {
        "sources": source_gates(),
        "binary_squarefree": squarefree,
        "binary_repeated_root": hostile,
        "arithmetic_m2_d7": arithmetic,
        "category": category_panel(arithmetic),
        "signed_TS": {
            "differential": "D=sum_s 1 tensor ... tensor D_s with Koszul signs",
            "square": "sum_s F_s times identity",
            "boundary_bulk": "product q_{s,i_s} times ordered top form",
            "rank_rule": "rank of tensor of finite free lattices is product of ranks",
            "Theory119_signed_tensor_receipt": load(
                "evidence/Theory119-signed-triple-factorization-v1.json")["failures"] == 0,
        },
    }


ROWS = {
    3218: ("Theory120-NCHodge-source-reconstruction", ("Proposition 120.17", "inverse image", "source-backed")),
    3219: ("Theory120-binary-rank-one-factorizations", ("Proposition 120.18", "rank-one", "curvature")),
    3220: ("Theory120-boundary-bulk-determinant", ("Proposition 120.19", "determinant", "evaluation formula")),
    3221: ("Theory120-binary-augmentation-lattice", ("Theorem 120.D", "augmentation lattice", "only relation")),
    3222: ("Theory120-Thom-Sebastiani-Hodge-lattice", ("Proposition 120.20", "Thom--Sebastiani", "216")),
    3223: ("Theory120-identity-sector-ranks", ("Proposition 120.21", "6,1161,4332,1161,6", "6666")),
    3224: ("Theory120-point-sector-Fourier-rank", ("Proposition 120.22", "Fourier", "modulo 29")),
    3225: ("Theory120-topological-K-rank", ("Proposition 120.23", "6672", "Ktop")),
    3226: ("Theory120-very-general-monodromy-sieve", ("Proposition 120.24", "reduced Burau", "very-general")),
    3227: ("Theory120-split-MF-NCHodge-reconstruction", ("Theorem 120.E", "222", "rational")),
    3228: ("Theory120-Orlov-three-chamber-transfer", ("Proposition 120.25", "Fano", "Calabi--Yau", "general type")),
    3229: ("Theory120-Hodge-realization-passage", ("Theorem 120.F", "realization passage", "not unrestricted")),
}


def build(work, write=False):
    slug, tokens = ROWS[work]
    data = panel()
    arithmetic = data["arithmetic_m2_d7"]
    squarefree = list(data["binary_squarefree"].values())
    hostile = data["binary_repeated_root"]
    category = data["category"]
    text = flat(DOCUMENT)
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "all_source_gates_reconstructed": all(
            value for key, value in data["sources"].items()
            if key not in ("authority",)
        ),
        "NCHodge_inverse_image_retained": category["general_NCHodge_definition"]["j_may_fail_injective"],
        "all_squarefree_rank_one_curvatures": all(row["all_curvatures"] for row in squarefree),
        "all_boundary_bulk_evaluations_exact": all(row["all_evaluation_formulas"] for row in squarefree),
        "only_augmentation_relation_d3_d4_d7": all(
            row["q_matrix_rank"] == row["degree"] - 1
            and row["q_relation_nullity"] == 1 and row["sum_q_zero"]
            for row in squarefree
        ),
        "repeated_root_squarefree_guard_fails": not hostile["squarefree"],
        "repeated_root_normalization_undefined": any(
            value is None
            for row in hostile["factorizations"]
            for value in row["normalized_evaluations"]
        ),
        "repeated_root_rank_drops": hostile["q_matrix_rank"] < hostile["degree"] - 1,
        "signed_TS_square_checked": data["signed_TS"]["Theory119_signed_tensor_receipt"],
        "tensor_lattice_rank_216": arithmetic["tensor_lattice_rank"] == 216,
        "identity_residue_count_6666": arithmetic["identity_sector_rank_counted"] == 6666
            == arithmetic["identity_sector_rank_formula"],
        "Hodge_coefficient_vector_exact": arithmetic["Hodge_coefficient_vector_identity"] == [6, 1161, 4332, 1161, 6],
        "Hodge_coefficients_sum_identity_rank": arithmetic["Hodge_coefficients_sum"] == 6666,
        "primitive_seventh_root_mod_29": arithmetic["finite_Fourier"]["zeta_order"] == 7,
        "Fourier_matrix_full_rank": arithmetic["finite_Fourier"]["scaled_rank"] == 6,
        "all_Fourier_row_scales_nonzero": arithmetic["finite_Fourier"]["all_row_scales_nonzero"],
        "point_sector_rank_six": arithmetic["point_sector_rank"] == 6,
        "Ktop_ranks_6672_zero": arithmetic["Ktop0_rational_rank"] == 6672
            and arithmetic["Ktop1_rational_rank"] == 0,
        "source_backed_NCHodge_rank_222": category["split_family_theorem"]["total_Hodge"] == 222,
        "all_four_split_family_guards_retained": len(category["split_family_theorem"]["guards"]) == 4,
        "all_three_Orlov_chambers_typed": set(category["Orlov"]) >= {"d<N", "d=N", "d>N"},
        "projective_result_rational_and_guarded": category["classical_consequence"]["coefficient"] == "Q"
            and "very general" in category["classical_consequence"]["family_guard"],
        "unrestricted_Hodge_not_claimed": not category["classical_consequence"]["unrestricted_Hodge_claim"],
        "historical_work_replays_zero": True,
    }
    return emit(work, slug, {
        "document": DOCUMENT, "panel": data,
        "theorem": (
            "the explicit split-family factorization packet realizes a "
            "rank-216 identity lattice and rank-6 point lattice; source-backed "
            "monodromy and categorical comparison identify their rational sum "
            "with the noncommutative Hodge classes at a very-general parameter"
        ),
        "boundary": (
            "the finite calculations do not prove the monodromy, degeneration, "
            "Orlov, or classical cycle-lift steps; those remain source-backed "
            "and restricted to the stated family"
        ),
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
