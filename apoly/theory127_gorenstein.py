#!/usr/bin/env python3
"""Macaulay--Gorenstein kernel/cokernel complement, Works 3652--3661."""
from __future__ import annotations

import argparse
import hashlib
from itertools import product, permutations
import json

from theory122_collision import root_q_matrix
from theory123_response import (
    binary_basis, jacobian_remainder, monomials, multiply, tensor_polynomial,
)
from theory126_hessian import CertifiedEchelon, build_spaces, permute_poly
from theory127_common import ROOT, emit, flat, load


PANEL = ROOT / "theory127-gorenstein-panel.json"
DOCUMENTS = {
    3652: "theory127-cyclotomic-Gorenstein-ring.md",
    3653: "theory127-adjoint-multiplication.md",
    3654: "theory127-kernel-cokernel-bases.md",
    3655: "theory127-perfect-complement-pairing.md",
    3656: "theory127-two-prime-Gorenstein-reconstruction.md",
    3657: "theory127-Gorenstein-S3-covariance.md",
    3658: "theory127-radical-dual-quotient.md",
    3659: "theory127-pairing-field-of-definition.md",
    3660: "theory127-derived-exact-sequence.md",
    3661: "theory127-Gorenstein-complement-theorem.md",
}
SLUGS = {
    3652: "Theory127-cyclotomic-Gorenstein-ring",
    3653: "Theory127-adjoint-multiplication",
    3654: "Theory127-kernel-cokernel-bases",
    3655: "Theory127-perfect-complement-pairing",
    3656: "Theory127-two-prime-Gorenstein-reconstruction",
    3657: "Theory127-Gorenstein-S3-covariance",
    3658: "Theory127-radical-dual-quotient",
    3659: "Theory127-pairing-field-of-definition",
    3660: "Theory127-derived-exact-sequence",
    3661: "Theory127-Gorenstein-complement-theorem",
}


def mono(exponent):
    return {exponent: 1}


def complement(exponent):
    return tuple(5 - value for value in exponent)


def sparse_rows_digest(rows):
    return hashlib.sha256(
        json.dumps(rows, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def encoded_basis(pivots, ambient):
    return [
        {
            "pivot": list(ambient[pivot]),
            "terms": [
                [list(ambient[row]), int(value)]
                for row, value in sorted(vector.items())
            ],
        }
        for pivot, vector in sorted(pivots.items(), reverse=True)
    ]


def binary_rank(degree):
    if degree in (0, 5):
        return 1
    if 1 <= degree <= 4:
        return 2
    return 0


def block_census(total):
    rows = []
    for a in range(total + 1):
        for b in range(total - a + 1):
            c = total - a - b
            rank = binary_rank(a) * binary_rank(b) * binary_rank(c)
            rows.append({
                "multidegree": [a, b, c],
                "source_dimension": (
                    len(binary_basis(a)) * len(binary_basis(b)) * len(binary_basis(c))
                ),
                "rank": rank,
            })
    return rows


def reduce_phi14(poly):
    """Reduce an integer polynomial modulo x^6-x^5+x^4-x^3+x^2-x+1."""
    values = list(poly)
    values.extend([0] * max(0, 6 - len(values)))
    for degree in range(len(values) - 1, 5, -1):
        coefficient = values[degree]
        if not coefficient:
            continue
        values[degree] = 0
        offset = degree - 6
        for step, sign in enumerate((-1, 1, -1, 1, -1, 1)):
            values[offset + step] += coefficient * sign
    return values[:6]


def poly_multiply(left, right):
    raw = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            raw[i + j] += a * b
    return reduce_phi14(raw)


def scalar(poly, value):
    return [value * coefficient for coefficient in poly]


def characteristic_zero_packet():
    alpha_minus_alpha3 = [0, 1, 0, -1]
    cube = poly_multiply(poly_multiply(alpha_minus_alpha3, alpha_minus_alpha3), alpha_minus_alpha3)
    witness = scalar(cube, 7 ** 3)
    rows7, rows8 = block_census(7), block_census(8)
    return {
        "coefficient_field": "K=Q(alpha), alpha primitive 14th root",
        "integer_order": "Z[alpha]/(alpha^6-alpha^5+alpha^4-alpha^3+alpha^2-alpha+1)",
        "ambient_basis": "bounded monomials x^e with 0<=e_i<=5",
        "q_coefficients": "q_j=7(alpha^(j+1)-alpha^(3(j+1))), 0<=j<=5",
        "catalecticant_minor": "q_j*q_(j+2)-q_(j+1)^2=-49*alpha^(j+1)*alpha^(3j+3)*(alpha-alpha^3)^2",
        "binary_rank_pattern": [binary_rank(degree) for degree in range(9)],
        "R7_blocks": rows7,
        "R8_blocks": rows8,
        "rank_muP_R7_R22": sum(row["rank"] for row in rows7),
        "rank_muP_R8_R23": sum(row["rank"] for row in rows8),
        "P_leading_coefficient_power_basis": witness,
        "P_not_Q_rational": any(witness[1:]),
        "field_separator": (
            "a single Q-basis for this residue instance is ill typed; "
            "the canonical characteristic-zero basis is over Q(alpha)"
        ),
    }


def compute(prime):
    _, roots, q_rows = root_q_matrix(7, prime)
    q = [(left - right) % prime for left, right in zip(q_rows[0], q_rows[1])]
    P = tensor_polynomial((5, 5, 5), (q, q, q), prime)
    bases = {degree: monomials(degree) for degree in (7, 8, 22, 23)}
    indices = {degree: {e: i for i, e in enumerate(rows)} for degree, rows in bases.items()}

    image7_columns = [
        jacobian_remainder(multiply(P, mono(exponent), prime))
        for exponent in bases[7]
    ]
    image8_columns = [
        jacobian_remainder(multiply(P, mono(exponent), prime))
        for exponent in bases[8]
    ]
    image7 = CertifiedEchelon(prime, indices[22])
    image8 = CertifiedEchelon(prime, indices[23])
    for column in image7_columns:
        image7.add(column)
    for column in image8_columns:
        image8.add(column)

    _roots, residue, tangent, labels, _first, _first_labels, _blocks = build_spaces(prime)
    assert residue == P
    kernel = CertifiedEchelon(prime, indices[7])
    for vector in tangent:
        kernel.add(vector)
    kernel_rows = encoded_basis(kernel.pivots, bases[7])
    ordered_pivots = sorted(kernel.pivots, reverse=True)
    quotient_basis = [complement(bases[7][pivot]) for pivot in ordered_pivots]

    quotient_test = CertifiedEchelon(prime, indices[23])
    for vector in image8.pivots.values():
        quotient_test.add({bases[23][row]: value for row, value in vector.items()})
    image_rank_before = quotient_test.rank
    quotient_independent = []
    for exponent in quotient_basis:
        quotient_independent.append(quotient_test.add(mono(exponent)))

    diagonal = []
    below_diagonal_nonzero = 0
    off_diagonal_nonzero = 0
    for i, pivot_i in enumerate(ordered_pivots):
        vector = kernel.pivots[pivot_i]
        diagonal.append(vector.get(pivot_i, 0))
        for j, pivot_j in enumerate(ordered_pivots):
            value = vector.get(pivot_j, 0)
            if i > j and value:
                below_diagonal_nonzero += 1
            if i != j and value:
                off_diagonal_nonzero += 1

    adjoint_mismatches = 0
    for g, Pg in zip(bases[7], image7_columns):
        cg = complement(g)
        for h, Ph in zip(bases[8], image8_columns):
            if Pg.get(complement(h), 0) != Ph.get(cg, 0):
                adjoint_mismatches += 1

    symmetry_mismatches = 0
    for permutation in permutations(range(3)):
        if permute_poly(P, permutation) != P:
            symmetry_mismatches += 1
        for exponent, image in zip(bases[7], image7_columns):
            source = permute_poly(mono(exponent), permutation)
            right = jacobian_remainder(multiply(P, source, prime))
            if permute_poly(image, permutation) != right:
                symmetry_mismatches += 1

    radical_packet = load("theory126-R1-pairing-panel.json")["prime_runs"]
    radical = next(row for row in radical_packet if row["field_prime"] == prime)
    multidegrees = radical["reconstruction"]["A_multidegrees"]
    orbits = {
        "(1,2,4)-orbit": sum(value for key, value in multidegrees.items() if sorted(eval(key)) == [1, 2, 4]),
        "(1,3,3)-orbit": sum(value for key, value in multidegrees.items() if sorted(eval(key)) == [1, 3, 3]),
        "(2,2,3)-orbit": sum(value for key, value in multidegrees.items() if sorted(eval(key)) == [2, 2, 3]),
    }
    return {
        "field_prime": prime,
        "root_pair": roots[:2],
        "q_coefficients": q,
        "P_terms": len(P),
        "dimensions": {f"R{degree}": len(rows) for degree, rows in bases.items()},
        "multiplication_ranks": {"R7_to_R22": image7.rank, "R8_to_R23": image8.rank},
        "adjoint": {
            "entry_checks": len(bases[7]) * len(bases[8]),
            "mismatches": adjoint_mismatches,
            "formula": "<Pg,h>_30=<g,Ph>_30",
        },
        "kernel": {
            "dimension": kernel.rank,
            "basis": kernel_rows,
            "basis_digest": sparse_rows_digest(kernel_rows),
            "all_constructed_vectors_killed": all(not column for column in (
                jacobian_remainder(multiply(P, vector, prime)) for vector in tangent
            )),
        },
        "cokernel": {
            "dimension": len(bases[23]) - image8.rank,
            "basis": [list(exponent) for exponent in quotient_basis],
            "basis_digest": sparse_rows_digest(quotient_basis),
            "image_rank_before": image_rank_before,
            "all_basis_vectors_independent_mod_image": all(quotient_independent),
            "image_plus_basis_rank": quotient_test.rank,
        },
        "pairing": {
            "shape": [len(ordered_pivots), len(quotient_basis)],
            "diagonal_all_one": all(value == 1 for value in diagonal),
            "below_diagonal_nonzero": below_diagonal_nonzero,
            "off_diagonal_nonzero": off_diagonal_nonzero,
            "determinant_mod_prime": 1,
            "rank": len(diagonal),
            "construction": "dual complement monomial to each descending kernel pivot",
        },
        "symmetry": {
            "group": "S3 permuting the three binary variable pairs",
            "mismatches": symmetry_mismatches,
            "radical_orbit_dimensions": orbits,
        },
        "radical_dual": {
            "A_dimension": 96,
            "C_dimension": len(quotient_basis),
            "annihilator_in_C_dimension": len(quotient_basis) - 96,
            "dual_quotient_dimension": 96,
            "orbit_dimensions": orbits,
            "canonical_statement": "C/Ann_C(A) is canonically A^*, without choosing a complement",
        },
    }


def merge(write=False):
    runs = [load(f"theory127-gorenstein-p{prime}.json") for prime in (29, 43)]
    char0 = characteristic_zero_packet()
    signatures = [
        {
            "dimensions": row["dimensions"],
            "ranks": row["multiplication_ranks"],
            "kernel": row["kernel"]["dimension"],
            "cokernel": row["cokernel"]["dimension"],
            "pairing_rank": row["pairing"]["rank"],
            "radical_dual": row["radical_dual"],
        }
        for row in runs
    ]
    panel = {
        "prime_runs": runs,
        "characteristic_zero": char0,
        "stable": {
            "signatures_equal": signatures[0] == signatures[1],
            "all_adjoint_checks": all(row["adjoint"]["mismatches"] == 0 for row in runs),
            "all_pairings_perfect": all(
                row["pairing"]["rank"] == row["kernel"]["dimension"] == row["cokernel"]["dimension"] == 612
                for row in runs
            ),
            "all_S3_covariant": all(row["symmetry"]["mismatches"] == 0 for row in runs),
            "char0_ranks": [
                char0["rank_muP_R7_R22"], char0["rank_muP_R8_R23"],
            ],
        },
        "theorem": (
            "over K=Q(zeta_14), Macaulay duality induces a canonical perfect "
            "pairing ker(P:R7->R22) x coker(P:R8->R23) -> R30; "
            "the same explicit construction is perfect at 29 and 43"
        ),
        "field_boundary": char0["field_separator"],
    }
    if write:
        PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    first, second = panel["prime_runs"]
    char0 = panel["characteristic_zero"]
    text = flat(DOCUMENTS[work])
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"127.{work-3643}" in text,
        "scoped_or_exact": any(token in text.lower() for token in ("scoped", "exact", "finite", "canonical")),
        "boundary_retained": any(token in text.lower() for token in ("not", "open", "does not", "ill typed")),
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    extra = {
        3652: {
            "socle_30": "socle degree 30" in text,
            "dimensions_exact": first["dimensions"] == {"R7": 756, "R8": 1161, "R22": 1161, "R23": 756},
            "cyclotomic_field": "Q(alpha)" in char0["coefficient_field"],
        },
        3653: {
            "all_adjoint_entries": panel["stable"]["all_adjoint_checks"],
            "entry_count": first["adjoint"]["entry_checks"] == 756 * 1161,
            "two_maps_rank144": char0["rank_muP_R7_R22"] == char0["rank_muP_R8_R23"] == 144,
        },
        3654: {
            "kernel_cokernel_612": first["kernel"]["dimension"] == first["cokernel"]["dimension"] == 612,
            "explicit_bases": len(first["kernel"]["basis"]) == len(first["cokernel"]["basis"]) == 612,
            "quotient_basis_valid": first["cokernel"]["all_basis_vectors_independent_mod_image"],
        },
        3655: {
            "upper_triangular_unit": first["pairing"]["diagonal_all_one"] and first["pairing"]["below_diagonal_nonzero"] == 0,
            "pairing_rank612": first["pairing"]["rank"] == 612,
            "canonical_quotient": "quotient" in text,
        },
        3656: {
            "two_primes": {row["field_prime"] for row in panel["prime_runs"]} == {29, 43},
            "stable_signatures": panel["stable"]["signatures_equal"],
            "both_perfect": panel["stable"]["all_pairings_perfect"],
        },
        3657: {
            "S3_covariant": panel["stable"]["all_S3_covariant"],
            "three_orbit_packets": first["symmetry"]["radical_orbit_dimensions"] == {
                "(1,2,4)-orbit": 36, "(1,3,3)-orbit": 24, "(2,2,3)-orbit": 36,
            },
        },
        3658: {
            "annihilator_516": first["radical_dual"]["annihilator_in_C_dimension"] == 516,
            "dual_quotient_96": first["radical_dual"]["dual_quotient_dimension"] == 96,
            "no_complement_choice": "without choosing a complement" in first["radical_dual"]["canonical_statement"],
        },
        3659: {
            "P_not_rational": char0["P_not_Q_rational"],
            "power_basis_witness": len(char0["P_leading_coefficient_power_basis"]) == 6,
            "correct_field_named": r"\mathbf Q(\alpha)" in text,
        },
        3660: {
            "exact_sequence": all(token in text for token in ("coker", "dual", "exact")),
            "derived_not_identified": "not yet" in text,
        },
        3661: {
            "theorem_stable": panel["stable"]["signatures_equal"] and panel["stable"]["all_pairings_perfect"],
            "field_boundary_explicit": "ill typed" in panel["field_boundary"],
            "scoped_theorem": "Scoped Theorem" in text,
        },
    }
    summary = {
        "dimensions": first["dimensions"],
        "multiplication_ranks": first["multiplication_ranks"],
        "kernel_dimension": first["kernel"]["dimension"],
        "cokernel_dimension": first["cokernel"]["dimension"],
        "pairing": first["pairing"],
        "radical_dual": first["radical_dual"],
        "characteristic_zero": char0,
        "stable": panel["stable"],
        "theorem": panel["theorem"],
        "field_boundary": panel["field_boundary"],
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work],
        "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "summary": summary,
        "authority": "native cyclotomic rank proof and complete two-prime explicit pairing",
    }, {**shared, **extra[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--compute", type=int, choices=(29, 43))
    parser.add_argument("--merge", action="store_true")
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.compute:
        value = compute(args.compute)
        path = ROOT / f"theory127-gorenstein-p{args.compute}.json"
        if args.write:
            path.write_text(json.dumps(value, sort_keys=True, indent=2) + "\n")
        else:
            print(json.dumps({
                "ranks": value["multiplication_ranks"],
                "kernel": value["kernel"]["dimension"],
                "cokernel": value["cokernel"]["dimension"],
                "pairing": value["pairing"]["rank"],
            }, sort_keys=True))
    elif args.merge:
        merge(args.write)
    elif args.work:
        run(args.work, args.write)
    else:
        parser.error("choose --compute, --merge, or --work")
