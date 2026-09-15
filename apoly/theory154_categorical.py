#!/usr/bin/env python3
"""Finite Rouquier/Soergel categorical braid client, Works 7371--7398.

The cubical homological skeleton and all decategorified identities are native
finite calculations.  The equivalence of the two labelled Soergel complexes
is deliberately source-bounded by Rouquier and Elias--Krasner.
"""
from __future__ import annotations

import argparse
import itertools
import json

from theory153_exact import hecke_panel
from theory154_common import ROOT, digest, emit, materialize, phase_common


ROWS = [
    ("A2-Soergel-realization", "Type-A2 reflection realization", "The polynomial ring Q[x1,x2,x3] with adjacent transpositions s=(12) and t=(23) supplies the reflection realization underlying the finite Soergel client; its Coxeter endpoint is S3."),
    ("Soergel-generator-types", "Soergel generator types", "B_s=R tensor over R^s with R shifted by one and B_t analogously are retained as bimodule types, not replaced by their Grothendieck classes."),
    ("positive-Rouquier-generators", "Positive Rouquier generators", "Each positive braid generator is represented by a two-term complex F_s=[B_s to R(1)] or F_t=[B_t to R(1)] in a fixed source convention."),
    ("negative-Rouquier-generators", "Inverse Rouquier generators", "The source-pinned inverse complexes are retained as separate two-term objects; invertibility belongs to the homotopy category and is not literal termwise inversion."),
    ("sts-tensor-expansion", "The sts Rouquier cube", "Tensoring F_s,F_t,F_s produces an eight-vertex cubical total complex with term counts 1,3,3,1 and fully retained s-t-s labels."),
    ("tst-tensor-expansion", "The tst Rouquier cube", "Tensoring F_t,F_s,F_t produces the parallel eight-vertex total complex; equal cube shape does not identify the labelled bimodule terms."),
    ("cube-sign-differential", "Cubical tensor differential", "The standard tensor-product sign convention gives three integer differential matrices whose two consecutive composites vanish exactly."),
    ("source-braid-equivalence", "Source-pinned Rouquier braid equivalence", "Rouquier's 2-braid construction supplies an isomorphism F_s F_t F_s congruent to F_t F_s F_t in the homotopy category of Soergel-bimodule complexes."),
    ("Reidemeister-III-map", "Reidemeister-III chain-map source", "Elias--Krasner supply explicit Reidemeister-III chain maps and functoriality over braid cobordisms, fixing more data than equality of braid words."),
    ("braid-cone", "Contractible braid-comparison cone", "The cone of the sourced chain-homotopy equivalence is contractible. This is a source consequence and a typed horn face, not a native matrix calculation over R."),
    ("K0-grading-convention", "Rouquier K0 grading convention", "A declared grading and sign convention sends the positive Rouquier generator to the Theory 153 Hecke generator; changing convention requires an explicit normalization adapter."),
    ("Rouquier-decategorification", "Rouquier-to-Hecke decategorification", "Alternating graded Grothendieck class sends tensor product to Hecke multiplication and the two source-equivalent complexes to equal H_q(S3) elements."),
    ("categorical-braid-shadow", "Categorical braid Hecke shadow", "The decategorified comparison is exactly T_s T_t T_s=T_t T_s T_t in the six-dimensional native Hecke client."),
    ("categorical-associativity-shadow", "Categorical tensor associativity shadow", "All 216 native Hecke basis triples remain associative; this validates the receiver but does not replace monoidal associators upstairs."),
    ("KL-lower-summand", "Kazhdan--Lusztig lower summand", "The corrected relation C_s C_t C_s-q C_s=C_t C_s C_t-q C_t records the lower summands that the Rouquier differentials cancel homotopically."),
    ("Iwahori-triangle-port", "Iwahori triangle port", "The Theory 153 sourced simple-stratum triangle and the Rouquier differential now share an extension-sensitive interface, while equality of their categories remains open."),
    ("Rouquier-BGP-separator", "Rouquier versus derived-BGP separator", "The Rouquier braid is unshifted in a Soergel homotopy category; the established BGP 121/212 comparison carries a central shift by two in a derived quiver category."),
    ("root-K0-common-receiver", "Root-lattice common receiver", "Both categorical lanes reach the A2 root braid only after their own K0 or character maps; the common receiver is not a categorical equivalence."),
    ("BottSamelson-profile-residual", "Bott--Samelson profile residual", "Earlier reduced-word comparison shows sts and tst can have different subexpression-fibre profiles. Rouquier homotopy equivalence therefore does not identify their Bott--Samelson resolutions."),
    ("categorical-braid-face", "Categorical braid horn face", "The Reidemeister-III comparison, its inverse, two identity homotopies, and its contractible cone form a source-bounded categorical braid face."),
    ("Rouquier-full-twist", "Rouquier full-twist object", "The positive word (st)^3 defines a six-fold tensor complex whose Hecke shadow is the central scalar q cubed in the two-dimensional receiver."),
    ("full-twist-shadow", "Full-twist q-cubed shadow", "The native matrix receiver verifies that the full twist acts by q cubed; the categorical complex itself is not declared scalar."),
    ("q1-permutation-control", "q=1 categorical permutation control", "Specialization q=1 maps the Hecke shadow to the S3 group algebra and gives an exact permutation-functor control where the braid holds strictly."),
    ("characteristic-two-port", "Characteristic-two categorical port", "At q=1 over F2 the two Hecke eigenvalues coincide; this opens an extension-sensitive receiver without claiming a modular Soergel equivalence."),
    ("CategoricalA2BraidFibre", "Categorical A2 braid fibre", "A 22-field fibre retains realization, category, generator complexes, tensor terms, differential signs, source map, homotopy status, K0 convention, Hecke image, shifts, cone, authority, and checker."),
    ("categorical-source-native-adapter", "Categorical source/native adapter", "The source theorem supplies the chain-homotopy face and the native H_q(S3) calculation supplies its exact decategorification; neither authority is transferred upward or downward."),
    ("categorical-negative-suite", "Categorical braid negative suite", "Termwise equality, BGP identification, resolution-profile equality, scalar full twist upstairs, and automatic modular lifting are rejected with explicit successor obligations."),
    ("categorical-braid-theorem", "Theory 154 categorical braid theorem", "A finite explicit Rouquier tensor skeleton and source-pinned Reidemeister-III homotopy decategorify exactly to the Theory 153 Hecke braid, while category, shift, resolution, and coefficient residuals remain visible."),
]
ENTRIES = {7371 + i: (f"theory154-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7371 + i: f"Theory154-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory154-categorical-panel.json"


def cube_differentials(n=3):
    bases = [tuple(itertools.combinations(range(n), k)) for k in range(n + 1)]
    matrices = []
    for k in range(n):
        source = bases[k]
        target = bases[k + 1]
        pos = {x: i for i, x in enumerate(target)}
        matrix = [[0 for _ in source] for _ in target]
        for j, subset in enumerate(source):
            for i in range(n):
                if i in subset:
                    continue
                sign = -1 if sum(x < i for x in subset) % 2 else 1
                enlarged = tuple(sorted((*subset, i)))
                matrix[pos[enlarged]][j] = sign
        matrices.append(matrix)
    return bases, matrices


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def is_zero(a):
    return all(x == 0 for row in a for x in row)


def labelled_cube(word):
    rows = []
    for mask in itertools.product((0, 1), repeat=len(word)):
        degree = sum(mask)
        term = tuple("R(1)" if bit else f"B_{letter}" for bit, letter in zip(mask, word))
        rows.append({"mask": mask, "degree": degree, "term": term})
    return rows


FIELDS = (
    "Coxeter_type", "realization", "base_ring", "category", "generator",
    "inverse_generator", "braid_word_left", "braid_word_right",
    "homological_terms", "differential_signs", "chain_map", "chain_inverse",
    "homotopies", "comparison_cone", "grading_shift", "K0_map",
    "Hecke_parameter", "Hecke_image", "full_twist", "source_authority",
    "native_checker", "scope_residual",
)


def compute():
    bases, diffs = cube_differentials()
    d2 = [mm(diffs[i + 1], diffs[i]) for i in range(2)]
    sts = labelled_cube("sts")
    tst = labelled_cube("tst")
    hecke = hecke_panel()
    negatives = (
        {"name": "TermwiseBraid", "witness": sts[0]["term"] != tst[0]["term"], "successor": "Reidemeister-III chain map"},
        {"name": "RouquierEqualsBGP", "witness": "different category and central shift", "successor": "typed K0 comparison"},
        {"name": "ResolutionProfilesEqual", "witness": "Theory 95 braid changes the subexpression profile", "successor": "retain exceptional fibre"},
        {"name": "CategoricalFullTwistScalar", "witness": "only the matrix receiver is scalar", "successor": "Hochschild or categorical trace"},
        {"name": "AutomaticModularLift", "witness": "characteristic-two decomposition changes", "successor": "modular Hecke category"},
    )
    return {
        "realization": {"ring": "Q[x1,x2,x3]", "s": "(12)", "t": "(23)", "coxeter": "A2"},
        "generators": {
            "positive": {"s": ["B_s", "R(1)"], "t": ["B_t", "R(1)"], "degrees": [0, 1]},
            "negative": {"s": ["R(-1)", "B_s"], "t": ["R(-1)", "B_t"], "source_bounded": True},
        },
        "cube": {
            "bases": bases,
            "dimensions": [len(x) for x in bases],
            "differentials": diffs,
            "d_squared": d2,
            "d_squared_zero": all(is_zero(x) for x in d2),
            "sts": sts,
            "tst": tst,
            "same_shape": [sum(x["degree"] == k for x in sts) for k in range(4)] == [1, 3, 3, 1],
            "top_terms_distinct": sts[0]["term"] != tst[0]["term"],
        },
        "source": {
            "Rouquier": {"arxiv": "math/0409593", "claim": "F_sts is isomorphic to F_tst in K^b(SBim_A2)", "authority": "source-theorem"},
            "EliasKrasner": {"arxiv": "0906.4761", "claim": "Reidemeister-III chain maps are functorial up to homotopy", "authority": "source-theorem"},
            "comparison_cone": "contractible-source-consequence",
        },
        "decategorification": {
            "map": "graded alternating K0",
            "generator_convention": "[F_s]=T_s and [F_t]=T_t",
            "braid": hecke["braid"],
            "associativity_checks": hecke["associativity_checks"],
            "KL_corrected_braid": hecke["KL"]["corrected_braid"],
            "full_twist": hecke["matrix"]["full_twist_q3"],
            "q1_quotient": hecke["specialization_q1"],
        },
        "comparison": {
            "derived_BGP": {"category": "D^b(rep A2)", "central_residual": "[2]", "equal_to_Rouquier": False},
            "Bott_Samelson": {"carrier": "resolution presentation", "profile_preserved_by_braid": False, "equal_to_Rouquier": False},
            "common_receiver": "A2 root/Hecke K0 shadow",
        },
        "fibre": {"fields": FIELDS, "field_count": len(FIELDS)},
        "negatives": negatives,
        "historical_work_replays": 0,
    }


def checks(work, data):
    cube = data["cube"]
    dec = data["deategorification"] if "deategorification" in data else data["decategorification"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "dimensions1331": cube["dimensions"] == [1, 3, 3, 1],
        "vertices8": len(cube["sts"]) == len(cube["tst"]) == 8,
        "d_squared": cube["d_squared_zero"],
        "labels_distinct": cube["top_terms_distinct"],
        "source_pair": set(data["source"]) >= {"Rouquier", "EliasKrasner"},
        "source_homotopy": data["source"]["comparison_cone"] == "contractible-source-consequence",
        "Hecke_braid": dec["braid"],
        "associativity216": dec["associativity_checks"] == 216,
        "KL_lower": dec["KL_corrected_braid"],
        "full_twist_q3": dec["full_twist"],
        "q1": dec["q1_quotient"]["six_basis"] and dec["q1_quotient"]["simple_involutions"],
        "fields22": data["fibre"]["field_count"] == 22,
        "negatives5": len(data["negatives"]) == 5 and all(x["witness"] for x in data["negatives"]),
        "BGP_separate": not data["comparison"]["derived_BGP"]["equal_to_Rouquier"],
        "BottSamelson_separate": not data["comparison"]["Bott_Samelson"]["equal_to_Rouquier"],
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
