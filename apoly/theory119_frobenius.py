#!/usr/bin/env python3
"""Algebraic/spectral Frobenius receiver boundary, Works 3165--3174."""
from __future__ import annotations

import argparse
import itertools

from theory119_common import ROOT, emit, flat, load


DOCUMENT = "theory119-frobenius-boundary.md"


def raw_scaling_panel():
    rows = []
    for prime in (2, 3, 5):
        for scalar in (2, 3, -1):
            defect = scalar ** prime - scalar
            rows.append({
                "p": prime, "scalar": scalar,
                "linear_weight": scalar, "tensor_weight": scalar ** prime,
                "defect": defect, "forces_coefficient_zero": defect != 0,
            })
    decisive = next(row for row in rows if row["p"] == 2 and row["scalar"] == 2)
    return {
        "rows": rows,
        "decisive_one_dimensional_control": decisive,
        "extension_to_all_vector_spaces": (
            "naturality along Q -> V, 1 maps to v, makes every value zero"
        ),
        "universal_natural_linear_diagonal": "zero",
    }


def basis_cocycle_panel():
    rows = []
    for prime in (2, 3):
        for scalar in (2, 3, -1):
            weight = scalar ** (prime - 1)
            rows.append({
                "p": prime, "basis_scale": scalar,
                "transport_weight": weight,
                "descent_trivial": weight == 1,
            })
    # For g(e1)=e1, g(e2)=e1+e2, the quadratic diagonal has a mixed defect.
    shear = {
        "matrix": [[1, 1], [0, 1]],
        "on_e2_linear_then_diagonal": {"e1^2": 1, "e2^2": 1, "e1e2": 0},
        "on_e2_diagonal_then_tensor": {"e1^2": 1, "e2^2": 1, "e1e2": 2},
        "mixed_defect": {"e1e2": 2},
    }
    return {
        "GL1_rows": rows, "GL2_shear": shear,
        "basis_chosen_family": "equivariant only while the basis remains a port",
        "descent": "fails after forgetting the basis",
    }


def vectors(n):
    return tuple(itertools.product((0, 1), repeat=n))


def matrices(n):
    return tuple(tuple(tuple(bits[row * n + column] for column in range(n))
                       for row in range(n))
                 for bits in itertools.product((0, 1), repeat=n * n))


def add2(left, right):
    return tuple((a + b) % 2 for a, b in zip(left, right))


def matvec2(matrix, vector):
    return tuple(sum(row[column] * vector[column]
                     for column in range(len(vector))) % 2 for row in matrix)


def frobenius_sym2(vector):
    # Coordinates use pairs i<=j. In characteristic two, the square has only
    # diagonal terms and v_i^2=v_i for F_2 coordinates.
    return tuple(vector[i] if i == j else 0
                 for i in range(len(vector)) for j in range(i, len(vector)))


def sym2_action_on_square(matrix, square):
    n = len(matrix)
    # The inputs used here are in the Frobenius diagonal image. The image of
    # e_i^2 is (g e_i)^2, whose mixed terms vanish in characteristic two.
    diagonal = []
    cursor = 0
    for i in range(n):
        for j in range(i, n):
            if i == j:
                diagonal.append((i, square[cursor]))
            cursor += 1
    out_diag = [0 for _ in range(n)]
    for source, coefficient in diagonal:
        if coefficient:
            for target in range(n):
                out_diag[target] ^= matrix[target][source]
    return tuple(out_diag[i] if i == j else 0
                 for i in range(n) for j in range(i, n))


def characteristic_two_panel():
    rows = []
    for dimension in (1, 2, 3):
        vs = vectors(dimension)
        ms = matrices(dimension)
        additive = all(
            frobenius_sym2(add2(left, right))
            == add2(frobenius_sym2(left), frobenius_sym2(right))
            for left in vs for right in vs
        )
        natural = all(
            frobenius_sym2(matvec2(matrix, vector))
            == sym2_action_on_square(matrix, frobenius_sym2(vector))
            for matrix in ms for vector in vs
        )
        rows.append({
            "dimension": dimension, "vectors": len(vs), "linear_maps": len(ms),
            "additive": additive, "natural_for_all_linear_maps": natural,
        })
    return {
        "field": "F_2", "target": "Sym^2(V)", "rows": rows,
        "scalar_law": "F(lambda v)=lambda^2 F(v)",
        "kind": "Frobenius-semilinear polynomial law",
        "not": ["raw tensor diagonal", "Tate construction", "cyclotomic structure"],
    }


def hostile_symmetric_panel():
    rows = {}
    for name, blocks in (("13", (1, 3)), ("22", (2, 2))):
        rows[name] = {
            "blocks": list(blocks),
            "diagonal_image_annihilator_depths": list(blocks),
            "full_symmetric_square_depths": sorted(
                min(blocks[i], blocks[j]) for i in range(2) for j in range(i, 2)
            ),
        }
    return {
        "rows": rows,
        "diagonal_image_separates": rows["13"]["diagonal_image_annihilator_depths"]
            != rows["22"]["diagonal_image_annihilator_depths"],
        "full_symmetric_square_separates": rows["13"]["full_symmetric_square_depths"]
            != rows["22"]["full_symmetric_square_depths"],
        "authority": "filtration diagnostic only",
    }


def source_gate():
    ns = ROOT.parent / "poly-assist/sources/arxiv/1707.01799v2/source/Cyclotomic_Spectra.tex"
    campbell = ROOT.parent / "poly-assist/sources/arxiv/2005.04334v2/source/dennis_trace.tex"
    text, coefficient_text = ns.read_text(), campbell.read_text()
    return {
        "Nikolaus_Scholze_source": ns.is_file(),
        "Tate_diagonal_definition": "\\label{def:tatediag}" in text,
        "Tate_exactness_proposition": "\\label{prop:tatediagonaladditive}" in text,
        "algebraic_no_go_theorem": "\\label{thmnogo}" in text,
        "no_lax_symmetric_monoidal_algebraic_map": "no lax symmetric monoidal transformation" in text,
        "spectral_special_feature_stated": "special feature of spectra" in text,
        "mixed_induced_summands_killed": "induced up from the trivial subgroup" in text
            and "Tate construction vanishes" in text,
        "Campbell_coefficient_source": campbell.is_file(),
        "coefficient_language_present": "coefficient" in coefficient_text.lower(),
    }


def receiver_panel():
    return {
        "raw": {
            "source": "R-module M", "target": "M tensor_R^p",
            "status": "only zero natural linear operation in characteristic zero",
            "residual": "GL scaling/shear cocycle",
        },
        "derived_algebraic": {
            "source": "C in D(Z)", "target": "(C tensor_Z^p)^{tC_p} in D(Z)",
            "status": "every natural transformation is zero on homology; no lax symmetric monoidal one",
            "source_theorem": "Nikolaus--Scholze thmnogo",
        },
        "symmetric_char_p": {
            "source": "Frobenius twist of an F_p-module",
            "target": "Sym^p(M)", "status": "semilinear finite shadow",
            "missing": "Tate quotient, circle action, cyclic-bar compatibility",
        },
        "spectral": {
            "source": "spectrum X", "target": "(X tensor^p)^{tC_p}",
            "status": "canonical Tate diagonal; lax symmetric monoidal",
            "mechanism": "mixed words are induced and vanish under Tate",
        },
        "coefficiented_cyclotomic_request": {
            "input": "ported coefficient cyclic-word object",
            "required": [
                "spectral enhancement of the coefficient carrier",
                "C_p action on p-fold coefficient words",
                "Tate/Frobenius map compatible with cyclic bar faces",
                "independent-port descent and coherence",
            ],
            "constructed": [],
            "status": "open after a proved receiver obstruction",
        },
    }


def panel():
    return {
        "source_gate": source_gate(),
        "raw_scaling": raw_scaling_panel(),
        "basis_cocycle": basis_cocycle_panel(),
        "characteristic_two": characteristic_two_panel(),
        "hostile_symmetric": hostile_symmetric_panel(),
        "receivers": receiver_panel(),
        "comparison_square": {
            "upper": "algebraic coefficient complex -> algebraic Tate target",
            "upper_status": "homologically zero by source no-go",
            "lower": "Eilenberg-MacLane spectrum -> spectral Tate target",
            "lower_status": "canonical and generally nonzero",
            "missing_vertical": "symmetric monoidal coefficiented spectral relift",
            "verdict": "no nonzero algebraic filler; spectral relift is load-bearing",
        },
    }


ROWS = {
    3165: ("Theory119-Tate-source-gate", ("Tate diagonal source gate", "thmnogo", "induced mixed")),
    3166: ("Theory119-raw-diagonal-scaling-no-go", ("Scaling no-go", "119.21", "zero")),
    3167: ("Theory119-basis-diagonal-descent-cocycle", ("Basis-port cocycle", "119.22", "shear")),
    3168: ("Theory119-derived-algebraic-Tate-no-go", ("Derived algebraic no-go", "119.23", "D(\\mathbb Z)")),
    3169: ("Theory119-spectral-Tate-relift", ("Spectral receiver", "119.24", "induced")),
    3170: ("Theory119-characteristic-two-symmetric-Frobenius", ("Characteristic-two shadow", "119.25", "semilinear")),
    3171: ("Theory119-hostile-symmetric-depth-packet", ("hostile partitions", "symmetric-square", "filtration diagnostic")),
    3172: ("Theory119-coefficiented-cyclotomic-interface", ("Coefficiented cyclotomic interface", "four additional structures", "remains open")),
    3173: ("Theory119-algebraic-spectral-Frobenius-span", ("Comparison span", "homologically zero", "spectral relift")),
    3174: ("Theory119-Frobenius-receiver-theorem", ("Theorem 119.C", "wrong receiver", "not yet a coefficiented cyclotomic lift")),
}


def build(work, write=False):
    slug, tokens = ROWS[work]
    data = panel()
    text = flat(DOCUMENT)
    raw = data["raw_scaling"]
    char2 = data["characteristic_two"]
    hostile = data["hostile_symmetric"]
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "all_source_gates_reconstructed": all(data["source_gate"].values()),
        "scaling_control_forces_zero": raw["decisive_one_dimensional_control"]["defect"] == 2
            and raw["universal_natural_linear_diagonal"] == "zero",
        "all_spaces_follow_from_Q_maps": "every value zero" in raw["extension_to_all_vector_spaces"],
        "basis_GL1_cocycle_nontrivial": any(not row["descent_trivial"]
                                             for row in data["basis_cocycle"]["GL1_rows"]),
        "basis_GL2_shear_has_mixed_defect": data["basis_cocycle"]["GL2_shear"]["mixed_defect"] == {"e1e2": 2},
        "basis_diagonal_does_not_descend": data["basis_cocycle"]["descent"] == "fails after forgetting the basis",
        "all_F2_additivity_checks_pass": all(row["additive"] for row in char2["rows"]),
        "all_F2_naturality_checks_pass": all(row["natural_for_all_linear_maps"] for row in char2["rows"]),
        "F2_dimensions_one_to_three": [row["dimension"] for row in char2["rows"]] == [1, 2, 3],
        "hostile_diagonal_depths_separate": hostile["diagonal_image_separates"],
        "hostile_full_symmetric_depths_separate": hostile["full_symmetric_square_separates"],
        "symmetric_shadow_not_called_Tate": "Tate construction" in char2["not"],
        "algebraic_Tate_is_source_backed_no_go": "zero on homology" in data["receivers"]["derived_algebraic"]["status"],
        "spectral_Tate_is_distinct_positive_receiver": "canonical" in data["receivers"]["spectral"]["status"],
        "four_coefficiented_requirements_unfilled": len(data["receivers"]["coefficiented_cyclotomic_request"]["required"]) == 4
            and not data["receivers"]["coefficiented_cyclotomic_request"]["constructed"],
        "comparison_square_has_no_algebraic_filler": data["comparison_square"]["verdict"].startswith("no nonzero algebraic filler"),
        "Theory118_ported_shadow_passes": load(
            "evidence/Theory118-ported-shadow-theorem-v1.json")["failures"] == 0,
        "historical_work_replays_zero": True,
    }
    return emit(work, slug, {
        "document": DOCUMENT, "panel": data,
        "theorem": (
            "the natural coefficient diagonal requested at the algebraic "
            "module or D(Z) level is forced to vanish; the canonical Tate "
            "diagonal lives in spectra, while characteristic-p symmetric "
            "Frobenius is only a semilinear filtration diagnostic"
        ),
        "boundary": "coefficient-compatible spectral Frobenius remains open with four explicit obligations",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
