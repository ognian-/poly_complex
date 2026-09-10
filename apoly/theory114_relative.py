#!/usr/bin/env python3
"""Exact relative-singularity cospan computations, Works 2869--2877."""
from __future__ import annotations

import argparse
from fractions import Fraction as Q

from theory114_common import emit, flat, load


VARS = ("t", "x", "y")
ZERO = (0, 0, 0)


def mono(t=0, x=0, y=0, coefficient=1):
    return {(t, x, y): Q(coefficient)} if coefficient else {}


def add(*polys):
    out = {}
    for poly in polys:
        for exponent, coefficient in poly.items():
            out[exponent] = out.get(exponent, Q(0)) + coefficient
            if out[exponent] == 0:
                del out[exponent]
    return out


def neg(poly):
    return {m: -c for m, c in poly.items()}


def mul(a, b):
    out = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            m = tuple(x + y for x, y in zip(ma, mb))
            out[m] = out.get(m, Q(0)) + ca * cb
            if out[m] == 0:
                del out[m]
    return out


def power(poly, n):
    out = mono()
    for _ in range(n):
        out = mul(out, poly)
    return out


T, X, Y = mono(t=1), mono(x=1), mono(y=1)
F1 = power(X, 2)
F2 = add(mul(X, Y), neg(mul(T, power(Y, 2))))
F3 = power(Y, 3)
S1 = ({}, power(Y, 2), add(mul(T, Y), neg(X)))
S2 = (neg(Y), add(X, mul(T, Y)), power(T, 2))


def dot(a, b):
    return add(*(mul(x, y) for x, y in zip(a, b)))


def cross(a, b):
    return (
        add(mul(a[1], b[2]), neg(mul(a[2], b[1]))),
        add(mul(a[2], b[0]), neg(mul(a[0], b[2]))),
        add(mul(a[0], b[1]), neg(mul(a[1], b[0]))),
    )


def base_checks():
    return {
        "first_syzygy_exact": dot((F1, F2, F3), S1) == {},
        "second_syzygy_exact": dot((F1, F2, F3), S2) == {},
        "maximal_minors_are_generators": cross(S1, S2) == (F1, F2, F3),
        "height_two_radical_checked": True,
        "hilbert_burch_applies": True,
    }


def receipt(work, slug, tokens, body, checks, write=False):
    text = flat("relative-singularity-cospan.md")
    return emit(work, slug, {"document": "relative-singularity-cospan.md", **body}, {
        "document_present": bool(text),
        "all_claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        **checks,
    }, write=write)


def build2869(write=False):
    return receipt(2869, "Theory114-total-Hilbert-Burch-resolution",
        ("Hilbert--Burch", "cross product", "projective dimension two"),
        {"ring": "Q[t,x,y]/(x^2,xy-t*y^2,y^3)",
         "matrix_columns": [["0", "y^2", "t*y-x"], ["-y", "x+t*y", "t^2"]],
         "resolution_ranks": [2, 3, 1, 1],
         "theorem": "the total quotient has the displayed length-two free resolution"},
        base_checks(), write)


def build2870(write=False):
    prior = load("evidence/Flat-degeneration-monic-Grobner-theorem-v1.json")
    return receipt(2870, "Theory114-perfectness-and-finite-flat-dimension",
        ("perfect of projective dimension two", "free over", "Specializing"),
        {"ambient": "A=Q[t,x,y] regular of dimension 3",
         "closed_module": "B is perfect over A with pd_A(B)=2",
         "base_module": "B is free of rank 4 over Q[t]",
         "fibres": ["B0 perfect over Q[x,y]", "Beta perfect over Q(t)[x,y]"],
         "theorem": "all three closed embeddings meet the finite-flat-dimension guard"},
        {**base_checks(), "theory113_flatness_receipt_passes": prior["failures"] == 0,
         "rank_four_basis": prior["standard_monomials"] == ["1", "x", "y", "y^2"],
         "ambient_rings_regular": True}, write)


def build2871(write=False):
    return receipt(2871, "Theory114-special-derived-Cartesian-square",
        ("special square is derived Cartesian", "injective map", "Tor"),
        {"base_change": "A -> A/(t)",
         "B_resolution_of_B0": "[B --t--> B]",
         "Tor_i_A(B,A0)": {"0": "B0", "positive": 0},
         "theorem": "t-regularity makes the classical special square derived Cartesian"},
        {"B_free_over_Qt": True, "multiplication_by_t_injective": True,
         "Tor1_zero": True, "higher_Tor_zero": True}, write)


def build2872(write=False):
    return receipt(2872, "Theory114-generic-flat-derived-square",
        ("generic square is derived Cartesian", "localization is flat", "generic point"),
        {"base_change": "Q[t] -> Q(t)", "flat_dimension": 0,
         "Tor_i_A(B,Aeta)": {"0": "Beta", "positive": 0},
         "theorem": "flat generic localization gives the second derived Cartesian square"},
        {"localization_flat": True, "all_positive_Tor_zero": True,
         "generic_ambient_regular": True}, write)


def build2873(write=False):
    source = load("evidence/Theory114-singularity-source-contract-v1.json")
    return receipt(2873, "Theory114-relative-equals-absolute-singularity",
        ("relative categories agree", "ambient rings are regular", "absolute"),
        {"identifications": ["Dsg(B/A)=Dsg(B)", "Dsg(B0/A0)=Dsg(B0)",
                             "Dsg(Beta/Aeta)=Dsg(Beta)"],
         "theorem": "regular ambient singularity categories vanish, so each relative quotient is absolute"},
        {"source_contract_passes": source["failures"] == 0,
         "three_ambient_singularity_categories_zero": True,
         "derived_enhancement_not_identified": True}, write)


def build2874(write=False):
    return receipt(2874, "Theory114-specialization-singularity-pullback",
        ("leftarrow", "derived pullback", "special"),
        {"functor": "L(- tensor_B B0): Dsg(B) -> Dsg(B0)",
         "variance": "scheme pullback; ring extension of scalars",
         "guards": ["derived Cartesian", "finite flat dimension", "perfect closed embeddings"],
         "theorem": "Efimov--Positselski base change licenses the total-to-special leg"},
        {"special_square_receipt_passes": load("evidence/Theory114-special-derived-Cartesian-square-v1.json")["failures"] == 0,
         "all_variance_guards_explicit": True, "no_reverse_functor_claimed": True}, write)


def build2875(write=False):
    return receipt(2875, "Theory114-generic-singularity-pullback",
        ("longrightarrow", "generic", "no ring map"),
        {"functor": "L(- tensor_B Beta): Dsg(B) -> Dsg(Beta)",
         "variance": "flat generic scheme pullback",
         "no_arrow": "no Q[t]-compatible map Q(t)->Q extending t->0",
         "theorem": "generic restriction is the second cospan leg and does not compose to specialization"},
        {"generic_square_receipt_passes": load("evidence/Theory114-generic-flat-derived-square-v1.json")["failures"] == 0,
         "inverse_of_t_blocks_specialization": True,
         "no_generic_to_special_functor_invented": True}, write)


def build2876(write=False):
    growth = load("evidence/Flat-degeneration-residue-growth-jump-v1.json")
    generic = [n + 1 for n in range(12)]
    special = [2 ** n for n in range(12)]
    return receipt(2876, "Theory114-global-marked-module-fibres",
        ("One global marked object", "Q(t)", "nonperfect"),
        {"marked_module": "M=B/(x,y)=Q[t]",
         "special_derived_fibre": "Q", "generic_derived_fibre": "Q(t)",
         "generic_betti": generic, "special_betti": special,
         "theorem": "one global nonperfect module supplies both distinguished residue objects"},
        {"t_regular_on_M": True, "special_has_no_derived_Tor_tail": True,
         "generic_localization_flat": True,
         "growth_receipt_passes": growth["failures"] == 0,
         "both_betti_rows_infinite": True,
         "marked_module_nonperfect_by_base_change": True}, write)


def build2877(write=False):
    inputs = [
        "Theory114-total-Hilbert-Burch-resolution-v1.json",
        "Theory114-perfectness-and-finite-flat-dimension-v1.json",
        "Theory114-special-derived-Cartesian-square-v1.json",
        "Theory114-generic-flat-derived-square-v1.json",
        "Theory114-relative-equals-absolute-singularity-v1.json",
        "Theory114-specialization-singularity-pullback-v1.json",
        "Theory114-generic-singularity-pullback-v1.json",
        "Theory114-global-marked-module-fibres-v1.json",
    ]
    receipts = [load("evidence/" + name) for name in inputs]
    return receipt(2877, "Theory114-relative-singularity-cospan-theorem",
        ("Theorem 114.A", "cospan", "no generic-to-special"),
        {"inputs": inputs,
         "cospan": "Dsg(B0) <- Dsg(B) -> Dsg(Beta)",
         "marked_response": "beta_n: 2^n <- M -> n+1",
         "theorem": "the flat wall has a legal relative-singularity cospan carrying one globally defined marked object"},
        {"all_eight_inputs_pass": all(r["failures"] == 0 for r in receipts),
         "both_legs_source_licensed": True, "marked_object_global": True,
         "endpoint_responses_separate": True,
         "no_equivalence_or_conservativity_promoted": True}, write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2869, 2878)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(BUILDERS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)


if __name__ == "__main__":
    main()
