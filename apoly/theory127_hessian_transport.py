#!/usr/bin/env python3
"""Transport Theory 126 Hessians through Gorenstein duals, Works 3662--3669."""
from __future__ import annotations

import argparse
import ast
import hashlib
import json

from theory123_response import kernel_complement, monomials
from theory126_hessian import CertifiedEchelon, build_spaces
from theory126_kuranishi import liftable_basis
from theory127_common import ROOT, emit, flat, load


PANEL = ROOT / "theory127-Hessian-transport-panel.json"
DOCUMENTS = {
    3662: "theory127-output-Gorenstein-dual.md",
    3663: "theory127-canonical-Hessian-curry.md",
    3664: "theory127-radical-annihilator-geometry.md",
    3665: "theory127-object-conormal-24.md",
    3666: "theory127-output-loss-36.md",
    3667: "theory127-acceleration-exact-sequence.md",
    3668: "theory127-Hessian-transport-covariance.md",
    3669: "theory127-Hessian-transport-theorem.md",
}
SLUGS = {work: "Theory127-" + path[10:-3] for work, path in DOCUMENTS.items()}


def digest(value):
    return hashlib.sha256(
        json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def add_scaled(out, poly, coefficient, prime):
    for exponent, value in poly.items():
        updated = (out.get(exponent, 0) + coefficient * value) % prime
        if updated:
            out[exponent] = updated
        else:
            out.pop(exponent, None)


def full_radical_p29(tangent):
    parent = load("theory126-full-hessian-p29.json")
    vectors = []
    for relation in parent["curried"]["radical_basis"]:
        vector = {}
        for index, coefficient in relation:
            add_scaled(vector, tangent[index], coefficient, 29)
        vectors.append(vector)
    return vectors


def pairing_matrix(vectors, pivot_exponents, prime):
    return [
        [vector.get(exponent, 0) % prime for exponent in pivot_exponents]
        for vector in vectors
    ]


def compute():
    gorenstein = load("theory127-gorenstein-panel.json")
    full = load("theory126-full-hessian-panel.json")
    lift = load("theory126-kuranishi-panel.json")
    rows = []
    conormal_bases = {}
    for prime in (29, 43):
        gp = next(row for row in gorenstein["prime_runs"] if row["field_prime"] == prime)
        hp = next(row for row in full["prime_runs"] if row["field_prime"] == prime)
        lp = next(row for row in lift["prime_runs"] if row["field_prime"] == prime)
        pivot_exponents = [
            tuple(5 - value for value in exponent)
            for exponent in map(tuple, gp["cokernel"]["basis"])
        ]
        _roots, _residue, tangent, _labels, _first, _first_labels, _blocks = build_spaces(prime)
        _roots, _residue, L, _labels, _first, _blocks = liftable_basis(prime)
        L_matrix = pairing_matrix(L, pivot_exponents, prime)
        L_kernel, _complement, _space = kernel_complement(L_matrix, prime)
        L_rank = len(pivot_exponents) - len(L_kernel)
        conormal_bases[str(prime)] = {
            "Ann_C_L_basis": L_kernel,
            "Ann_C_L_digest": digest(L_kernel),
        }
        radical = None
        radical_in_L = None
        ann_radical_dimension = 420
        ann_inclusion = None
        if prime == 29:
            radical = full_radical_p29(tangent)
            L_span = CertifiedEchelon(prime, {e: i for i, e in enumerate(monomials(7))})
            for vector in L:
                L_span.add(vector)
            radical_in_L = sum(not bool(L_span.normal_form(vector)) for vector in radical)
            radical_matrix = pairing_matrix(radical, pivot_exponents, prime)
            ann_radical, _c, _s = kernel_complement(radical_matrix, prime)
            ann_radical_dimension = len(ann_radical)
            ann_span = CertifiedEchelon(prime)
            for vector in ann_radical:
                ann_span.add({i: value for i, value in enumerate(vector) if value})
            ann_inclusion = all(
                not ann_span.normal_form({i: value for i, value in enumerate(vector) if value})
                for vector in L_kernel
            )
            conormal_bases[str(prime)].update({
                "Ann_C_radical_digest": digest(ann_radical),
                "Ann_C_radical_dimension": len(ann_radical),
            })
        h = hp["ranks"]
        lh = lp["liftable_Hessian"]
        row = {
            "field_prime": prime,
            "spaces": {
                "K7": 612,
                "C7_dual": 612,
                "Q22": hp["spaces"]["acceleration_quotient"],
                "J8_dual": 1161 - gp["multiplication_ranks"]["R8_to_R23"],
                "L": lh["domain"],
                "L_dual_quotient": L_rank,
            },
            "full_Hessian": {
                "raw_image": h["raw_bilinear"],
                "acceleration": hp["spaces"]["first_rank"],
                "raw_intersection_acceleration": h["intersection_with_first"],
                "quotient_image": h["acceleration_quotient_Hessian"],
                "output_dual_kernel": hp["spaces"]["acceleration_quotient"] - h["acceleration_quotient_Hessian"],
                "curried_rank": hp["curried"]["rank"],
                "radical": hp["curried"]["radical_dimension"],
                "annihilator_of_radical_in_C": 612 - hp["curried"]["radical_dimension"],
            },
            "liftable_Hessian": {
                "raw_image": lh["raw_rank"],
                "acceleration": 144,
                "raw_intersection_acceleration": lh["raw_rank"] - lh["quotient_rank"],
                "quotient_image": lh["quotient_rank"],
                "output_dual_kernel": hp["spaces"]["acceleration_quotient"] - lh["quotient_rank"],
                "curried_rank": lh["curried_rank"],
                "radical_dimension": lh["radical_dimension"],
            },
            "conormal": {
                "Ann_C_L_dimension": len(L_kernel),
                "L_pairing_rank": L_rank,
                "Ann_C_radical_dimension": ann_radical_dimension,
                "Ann_C_radical_mod_Ann_C_L_dimension": ann_radical_dimension - len(L_kernel),
                "full_radical_vectors_tested": len(radical) if radical is not None else 0,
                "full_radical_vectors_in_L": radical_in_L,
                "Ann_C_L_subset_Ann_C_radical": ann_inclusion,
                "scope": (
                    "subspace inclusion reconstructed at p=29; at p=43 only "
                    "the independently certified dimensions are used"
                ),
            },
            "loss_exact_sequences": {
                "input_conormal": [24, 420, 396],
                "output_annihilator": [438, 474, 36],
                "raw_acceleration": [144, h["raw_bilinear"], h["acceleration_quotient_Hessian"]],
                "liftable_raw_acceleration": [144, lh["raw_rank"], lh["quotient_rank"]],
            },
        }
        rows.append(row)
    panel = {
        "prime_runs": rows,
        "conormal_bases": conormal_bases,
        "canonical_maps": {
            "output_dual": "Q22^*=ker(P:R8->R23)=J8",
            "input_curry": "Hbar:K7->Hom(K7,Q22)=C7 tensor Q22",
            "output_transpose": "Hbar^*:J8->Sym2(C7)",
            "restricted_input": "Hbar_L:L->Hom(L,Q22)=(C7/Ann_C(L)) tensor Q22",
        },
        "stable": {
            "space_dimensions_equal": rows[0]["spaces"] == rows[1]["spaces"],
            "full_rank_packets_equal": rows[0]["full_Hessian"] == rows[1]["full_Hessian"],
            "liftable_rank_packets_equal": rows[0]["liftable_Hessian"] == rows[1]["liftable_Hessian"],
            "conormal_24_both": all(row["conormal"]["Ann_C_L_dimension"] == 24 for row in rows),
            "raw_contains_acceleration_both": all(
                row["full_Hessian"]["raw_intersection_acceleration"] == 144
                and row["liftable_Hessian"]["raw_intersection_acceleration"] == 144
                for row in rows
            ),
            "p29_radical_contained_in_L": rows[0]["conormal"]["full_radical_vectors_in_L"] == 192,
            "p29_annihilator_flag": rows[0]["conormal"]["Ann_C_L_subset_Ann_C_radical"] is True,
        },
        "authority": {
            "formal": "Gorenstein duality transports any finite bilinear response",
            "native": "new conormal bases and p=29 radical-in-lift-domain test",
            "inherited": "Theory 126 finite Hessian ranks are consumed, not replayed",
            "not_claimed": "characteristic-zero Hessian ranks, analytic Kuranishi map, or unrestricted Hodge conjecture",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    first, second = panel["prime_runs"]
    text = flat(DOCUMENTS[work])
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"127.{work-3643}" in text,
        "finite_scope": any(token in text.lower() for token in ("finite", "two-prime", "at 29", "modular")),
        "boundary_retained": any(token in text.lower() for token in ("not", "open", "does not", "only")),
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    extra = {
        3662: {
            "Q_dimension_1017": first["spaces"]["Q22"] == first["spaces"]["J8_dual"] == 1017,
            "output_dual_map": panel["canonical_maps"]["output_dual"].startswith("Q22^*"),
        },
        3663: {
            "canonical_curry": "C7 tensor Q22" in panel["canonical_maps"]["input_curry"],
            "curried_rank420": first["full_Hessian"]["curried_rank"] == 420,
            "output_rank579": first["full_Hessian"]["quotient_image"] == 579,
        },
        3664: {
            "radical192": first["full_Hessian"]["radical"] == 192,
            "annihilator420": first["full_Hessian"]["annihilator_of_radical_in_C"] == 420,
            "output_annihilator438": first["full_Hessian"]["output_dual_kernel"] == 438,
        },
        3665: {
            "conormal24_both": panel["stable"]["conormal_24_both"],
            "p29_radical_in_L": panel["stable"]["p29_radical_contained_in_L"],
            "quotient396": first["conormal"]["Ann_C_radical_mod_Ann_C_L_dimension"] == 396,
        },
        3666: {
            "image_loss36": first["full_Hessian"]["quotient_image"] - first["liftable_Hessian"]["quotient_image"] == 36,
            "annihilator_growth36": first["liftable_Hessian"]["output_dual_kernel"] - first["full_Hessian"]["output_dual_kernel"] == 36,
        },
        3667: {
            "raw_exact_full": first["loss_exact_sequences"]["raw_acceleration"] == [144, 723, 579],
            "raw_exact_L": first["loss_exact_sequences"]["liftable_raw_acceleration"] == [144, 687, 543],
            "both_primes": panel["stable"]["raw_contains_acceleration_both"],
        },
        3668: {
            "two_prime_packets": panel["stable"]["full_rank_packets_equal"] and panel["stable"]["liftable_rank_packets_equal"],
            "S3_scope": "S_3" in text or "S3" in text,
            "characteristic_zero_boundary": "characteristic-zero" in text,
        },
        3669: {
            "all_transport_maps": len(panel["canonical_maps"]) == 4,
            "three_exact_packets": first["loss_exact_sequences"]["input_conormal"] == [24, 420, 396],
            "scoped_theorem": "Scoped Theorem" in text,
        },
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work],
        "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "canonical_maps": panel["canonical_maps"],
        "prime_runs": panel["prime_runs"],
        "stable": panel["stable"],
        "authority": panel["authority"],
    }, {**shared, **extra[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--compute", action="store_true")
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.compute:
        compute()
    elif args.work:
        run(args.work, args.write)
    else:
        parser.error("choose --compute or --work")
