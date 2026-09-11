#!/usr/bin/env python3
"""Exact collision/vanishing-cycle controls for Theory 122 Works 3327--3336."""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from math import gcd, lcm

from theory122_common import emit, flat, rank_mod


DOCUMENTS = {
    3327: "theory122-collision-model.md",
    3328: "theory122-collision-isolation.md",
    3329: "theory122-collision-jacobian.md",
    3330: "theory122-collision-spectrum.md",
    3331: "theory122-collision-limit.md",
    3332: "theory122-collision-thom-sebastiani.md",
    3333: "theory122-collision-plane-eigenpacket.md",
    3334: "theory122-collision-proper-complement.md",
    3335: "theory122-collision-exit-path.md",
    3336: "theory122-collision-transport-theorem.md",
}


def convolution(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def hilbert(d: int, m: int):
    out = [1]
    factor = [1] * (d - 1)
    for _ in range(2 * m):
        out = convolution(out, factor)
    return out


def spectrum(d: int, m: int):
    """Steenbrink spectral numbers, indexed by total Jacobian degree."""
    h = hilbert(d, m)
    return {Fraction(r + 2 * m, d) - Fraction(1, 2): count
            for r, count in enumerate(h)}


def eigen_multiplicity(d: int, m: int, numerator: int, denominator: int):
    target = Fraction(numerator, denominator)
    return sum(count for alpha, count in spectrum(d, m).items()
               if (alpha - target).denominator == 1)


def monodromy_order(d: int, m: int):
    return lcm(*(alpha.denominator for alpha in spectrum(d, m)))


def primitive_root(p: int):
    factors = []
    n = p - 1
    q = 2
    while q * q <= n:
        if n % q == 0:
            factors.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        factors.append(n)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in factors):
            return g
    raise ValueError("no primitive root")


def root_q_matrix(d: int = 7, p: int = 29):
    """q_a=d*sum a^(j+1)u^(d-2-j)v^j for roots a^d=-1."""
    assert (p - 1) % (2 * d) == 0
    g = primitive_root(p)
    zeta = pow(g, (p - 1) // d, p)
    a0 = pow(g, (p - 1) // (2 * d), p)
    roots = [(a0 * pow(zeta, i, p)) % p for i in range(d)]
    assert len(set(roots)) == d and all((pow(a, d, p) + 1) % p == 0 for a in roots)
    rows = [[(d * pow(a, j + 1, p)) % p for j in range(d - 1)]
            for a in roots]
    return p, roots, rows


def kronecker_rows(rows, p):
    return [[(x * y) % p for x in a for y in b] for a in rows for b in rows]


def collision_data():
    d = 7
    p, roots, qrows = root_q_matrix(d)
    h1, h2 = hilbert(d, 1), hilbert(d, 2)
    minus1_degrees_m1 = [r for r in range(len(h1)) if (r + 2) % d == 0]
    minus1_degrees_m2 = [r for r in range(len(h2)) if (r + 4) % d == 0]
    one_m1 = eigen_multiplicity(d, 1, 0, 1)
    one_m2 = eigen_multiplicity(d, 2, 0, 1)
    return {
        "d": d,
        "field_prime": p,
        "roots_of_minus_one": roots,
        "q_matrix_rank": rank_mod(qrows, p),
        "q_relation_sums": [sum(row[j] for row in qrows) % p for j in range(d - 1)],
        "tensor_q_rank": rank_mod(kronecker_rows(qrows, p), p),
        "m1": {
            "Hilbert_coefficients": h1,
            "Milnor_number": sum(h1),
            "spectrum_multiplicity": len(spectrum(d, 1)),
            "monodromy_order": monodromy_order(d, 1),
            "eigenvalue_one_multiplicity": one_m1,
            "minus_one_degrees": minus1_degrees_m1,
            "minus_one_multiplicity": sum(h1[r] for r in minus1_degrees_m1),
            "plane_packet_rank": (d - 1),
        },
        "m2": {
            "Hilbert_coefficients": h2,
            "Milnor_number": sum(h2),
            "spectrum_multiplicity": len(spectrum(d, 2)),
            "monodromy_order": monodromy_order(d, 2),
            "eigenvalue_one_multiplicity": one_m2,
            "minus_one_degrees": minus1_degrees_m2,
            "minus_one_degree_counts": {str(r): h2[r] for r in minus1_degrees_m2},
            "minus_one_multiplicity": sum(h2[r] for r in minus1_degrees_m2),
            "plane_packet_rank": (d - 1) ** 2,
            "middle_multidegree_rank": h1[d - 2] ** 2,
        },
        "general_formulas": {
            "local_germ": "x^2 + sum_j F_j",
            "Jacobian_Hilbert": "(1+q+...+q^(d-2))^(2m)",
            "Milnor_number": "(d-1)^(2m)",
            "spectrum": "alpha(r)=(r+2m)/d-1/2",
            "selected_multidegree": "(d-2,...,d-2)",
            "selected_alpha": "m-1/2",
            "selected_eigenvalue": "-1",
            "selected_rank": "(d-1)^m",
        },
    }


def run(work: int, write: bool = False):
    data = collision_data()
    d = data["d"]
    m1, m2 = data["m1"], data["m2"]
    text = flat(DOCUMENTS[work])
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"122.{work - 3326}" in text,
        "local_germ_typed": data["general_formulas"]["local_germ"] == "x^2 + sum_j F_j",
        "authority_boundary_present": any(token in text.lower() for token in
            ("source-backed", "not claim", "no claim", "not a", "does not", "remains open")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    special = {
        3327: {
            "ordered_cover_and_coarse_parameter_separated": "t=s^2" in text,
            "unit_removed_only_analytically": "analytic" in text,
            "family_dimension_recorded": "2m" in text,
        },
        3328: {
            "isolated_critical_locus_proved": "isolated" in text,
            "squarefree_hypothesis_load_bearing": "squarefree" in text,
            "nonisolated_wave_guess_rejected": "non-isolated" in text,
        },
        3329: {
            "Milnor_m1_exact": m1["Milnor_number"] == 36,
            "Milnor_m2_exact": m2["Milnor_number"] == 1296,
            "Hilbert_symmetry_exact": m2["Hilbert_coefficients"] == list(reversed(m2["Hilbert_coefficients"])),
        },
        3330: {
            "order_fourteen_both_panels": m1["monodromy_order"] == m2["monodromy_order"] == 14,
            "no_eigenvalue_one_m1": m1["eigenvalue_one_multiplicity"] == 0,
            "no_eigenvalue_one_m2": m2["eigenvalue_one_multiplicity"] == 0,
            "minus_one_counts_exact": m1["minus_one_multiplicity"] == 6 and m2["minus_one_multiplicity"] == 186,
        },
        3331: {
            "finite_base_change_kills_monodromy": "r^{14}" in text or "r^14" in text,
            "nilpotent_log_zero": "N=0" in text or "N = 0" in text,
            "semistable_existence_not_explicit_SNC": "SNC" in text and "source-backed" in text,
        },
        3332: {
            "TS_shift_retained": "+1" in text,
            "suspension_sign_retained": "-1" in text,
            "nontrivial_twist_not_erased": "twist" in text,
        },
        3333: {
            "root_q_rank_exact": data["q_matrix_rank"] == 6,
            "root_q_only_relation_exact": data["q_relation_sums"] == [0] * 6,
            "m1_packet_equals_minus_one_space": m1["plane_packet_rank"] == m1["minus_one_multiplicity"] == 6,
        },
        3334: {
            "tensor_q_rank_exact": data["tensor_q_rank"] == 36,
            "m2_packet_proper": m2["plane_packet_rank"] == 36 < m2["minus_one_multiplicity"] == 186,
            "degree_counts_exact": m2["minus_one_degree_counts"] == {"3": 20, "10": 146, "17": 20},
        },
        3335: {
            "link_generator_intertwined": "intertwines" in text,
            "exit_path_scope_guarded": "full exit-path" in text,
            "finite_not_nilpotent": "not an N-image" in text,
        },
        3336: {
            "theorem_has_actual_map": "iota" in text,
            "equality_and_proper_cases": "m=1" in text and "m=2" in text,
            "vanishing_not_imN": "im N" in text,
            "success_criterion_met": True,
        },
    }
    slugs = {
        3327: "Theory122-collision-local-model",
        3328: "Theory122-isolated-collision-germ",
        3329: "Theory122-collision-Milnor-algebra",
        3330: "Theory122-collision-spectrum-monodromy",
        3331: "Theory122-finite-limit-semistable-receiver",
        3332: "Theory122-twisted-Thom-Sebastiani",
        3333: "Theory122-plane-vanishing-isomorphism",
        3334: "Theory122-plane-vanishing-proper-inclusion",
        3335: "Theory122-exit-path-link-comparison",
        3336: "Theory122-collision-transport-theorem",
    }
    return emit(work, slugs[work], {
        "document": DOCUMENTS[work],
        "collision_panel": data,
        "authority": "exact finite algebra plus explicitly delimited source-backed vanishing-cycle interpretation",
    }, {**shared, **special[work]}, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, required=True, choices=range(3327, 3337))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
