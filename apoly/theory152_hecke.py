#!/usr/bin/env python3
"""Symbolic-q spherical Hecke and finite quotient, Works 7146--7175."""
from __future__ import annotations

import argparse
import json

from theory152_common import ASSIST, ROOT, digest, emit, materialize, phase_common, sha256
from theory152_hecke_exact import hecke_panel


ROWS = [
    ("spherical-Hecke-record", "Spherical Hecke typed record", "The rank-one spherical Hecke client records PGL2(F), residue cardinality q, maximal compact K, volume(K)=1, Cartan index n, convolution basis, square-root normalization, involution, vacuum state, and spectral receiver."),
    ("Cartan-double-cosets", "Rank-one Cartan double cosets", "The genuine radial basis Psi_n is the characteristic function of K diag(varpi^n,1) K. Distinct n label distinct double cosets before any quotient."),
    ("Haar-normalization", "Haar normalization", "The source fixes volume(K)=1. Changing measure rescales convolution and therefore every structure constant; the normalization is stored as part of the algebra object."),
    ("Hecke-T-recurrence", "Arithmetic Hecke recurrence", "With T_0=1 and T_1=X, the source recurrence is X T_n = T_(n+1)+q T_(n-1). The campaign reconstructs T_n exactly through degree eight over Z[q,X]."),
    ("Hecke-T-polynomials", "Symbolic Hecke polynomials", "The first terms are T_2=X^2-q and T_3=X^3-2qX. These are arithmetic Hecke elements, not the individual radial double-coset indicators."),
    ("Psi-change-basis", "Radial double-coset change of basis", "For n at least two, Psi_n=T_n-T_(n-2). This triangular change of basis is exact and exposes the exceptional boundary coefficient."),
    ("q-rho-normalization", "q-to-the-rho normalization", "Writing q=s^2, the normalized generator is C_1=X/s. Square roots are retained symbolically so no implicit real or coefficient-field choice is hidden."),
    ("character-basis", "Satake character basis", "Define C_n=s^(-n)T_n. The exact recurrence C_1 C_n=C_(n+1)+C_(n-1) is the dual-SL2 Clebsch--Gordan rule."),
    ("Chebyshev-identification", "Chebyshev identification", "The C_n are U_n(C_1/2), the Chebyshev polynomials of the second kind. This gives a compact fold for all degrees rather than materializing an infinite multiplication table."),
    ("rank-one-Satake-transform", "Rank-one Satake transform", "Substituting X=s(z+z^(-1)) sends C_n exactly to z^n+z^(n-2)+...+z^(-n). Nine symbolic checks connect the Hecke and Weyl-character clients."),
    ("Hecke-CG-coherence", "Hecke--Clebsch--Gordan coherence", "The normalized Hecke recurrence and the dual-SL2 tensor recurrence agree through degree eight. This is an exact algebra-level coherence, not a categorical Satake proof."),
    ("Phi-radial-basis", "Normalized radial basis", "The normalized radial vectors are Phi_n=s^(-n)Psi_n. They differ from the character basis C_n by a lower-degree correction."),
    ("radial-boundary-defect", "Radial boundary defect", "For n at least two, C_1 Phi_n=Phi_(n+1)+Phi_(n-1), but at n=1 the return coefficient is (q+1)/q. The root is not a bulk vertex."),
    ("Jacobi-coefficients", "Bruhat--Tits radial Jacobi coefficients", "The source-backed Jacobi data are omega_1=(q+1)/q and omega_n=1 for n at least two, with zero diagonal. The exceptional first edge carries the geometric branching information."),
    ("Kesten-moments", "Exact Kesten moment shadow", "Dyck-path folding with the Jacobi weights reconstructs the first thirteen vacuum moments; odd moments vanish and at q=2 the second and fourth moments are 3/2 and 15/4."),
    ("Kesten-spectrum", "Kesten spectral receiver", "The cited normalized infinite-tree operator has support [-2,2] and a q-dependent free-Meixner/Kesten density. The density and support are source results attached above the native moments."),
    ("finite-Jacobi-truncation", "Finite Jacobi truncation separator", "A finite path truncation shares the initial recurrence but has boundary at its far end and a finite atomic spectrum. It is an approximation receiver, never the infinite Plancherel object."),
    ("native-O-operator", "Native three-point Hecke operator", "The earlier native operator O=J-I on three points has zero diagonal, unit off-diagonal entries, spectrum 2,-1,-1, and relation O^2=O+2I."),
    ("native-minimal-polynomial", "Native operator minimal polynomial", "The exact minimal polynomial is X^2-X-2. Consequently evaluation X maps to O defines a quotient of every scalar specialization of the polynomial Hecke algebra."),
    ("q1-degenerate-quotient", "q=1 degenerate positive quotient", "At the algebraic boundary q=1, Psi_2 and Psi_1 have the same image and the tested radial positive cone remains entrywise nonnegative. Since q=1 is not a residue-field cardinality, this is a degeneration, not a p-adic realization."),
    ("q2-residue-quotient", "q=2 first-residue quotient", "At q=2, T_2 and T_1 have the same image, while Psi_2 maps to O-I. Multiplication is respected but the genuine radial positive basis already gains a negative diagonal."),
    ("positive-cone-loss", "Finite quotient positive-cone loss", "The q=2 algebra quotient is not a positive radial-basis map. This separates algebra homomorphism from based, ordered, or C-star-compatible morphism."),
    ("vacuum-functional-loss", "Finite quotient vacuum-functional loss", "A polynomial kernel relation has nonzero Psi_0 coefficient, so coefficient-at-the-identity and the spherical vacuum state do not descend to the finite quotient."),
    ("spectral-measure-loss", "Finite quotient spectral-measure loss", "The finite spectrum has two eigenvalues with atomic multiplicities, whereas the spherical receiver has continuous Kesten support. An algebra quotient does not transport the Plancherel measure."),
    ("q1-shadow-verdict", "Wave 22 q=1 shadow verdict", "The phrase q=1 shadow is now precise only for the degenerate positive-basis quotient. It is not a limit theorem, a p-adic group, or an identification of spectral receivers."),
    ("q2-shadow-verdict", "q=2 quotient verdict", "The first admissible residue cardinality aligns the symbolic recurrence with a finite algebra quotient only after collapsing arithmetic Hecke elements; positivity and vacuum semantics fail. This is the stronger hostile comparison."),
    ("Hecke-level-guard", "Spherical versus Iwahori guard", "The spherical polynomial algebra is not the Iwahori Hecke algebra with quadratic braid generators. Passing between them requires a center/idempotent construction and level data."),
    ("Hecke-object-per-degree", "Hecke object per relative degree", "Degree n supports an arithmetic T_n object, radial Psi_n object, normalized character C_n, normalized radial Phi_n, geometric IC candidate, and spectral polynomial. The change maps preserve different structures."),
    ("Hecke-fold", "Hecke recurrence as a fold", "The second-order recurrence folds arbitrarily high coweight degree into a two-state symbolic transfer. Its boundary residual omega_1 is retained, making the fold reconstructible at the vacuum receiver."),
    ("Hecke-corridor-theorem", "Scoped symbolic-q Hecke theorem", "Exact polynomial, radial, character, Satake-transform, moment, and finite-quotient clients agree where typed maps require them and separate at positivity, state, and spectrum. The native finite algebra is now connected without being misidentified."),
]

ENTRIES = {7146+i: (f"theory152-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7146+i: f"Theory152-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory152-hecke-panel.json"


def source_contract():
    path = ASSIST / "sources/arxiv/1803.02217v1/source/main.tex"
    text = path.read_text()
    return {
        "path": str(path), "sha256": sha256(path),
        "recurrence": "T(\\gp)\\circ T(\\gp^n)=T(\\gp^{n+1})+q T(\\gp^{n-1})" in text,
        "Psi_change": "\\Psi_n = T(\\gp^{n})-T(\\gp^{n-2})" in text,
        "boundary": "\\Phi_2+\\frac{q+1}{q}\\Phi_0" in text,
        "Kesten_density": "\\frac{\\sqrt{4-x^2}}{2\\pi}" in text,
        "Chebyshev": "U_n(2^{-1}T'(\\gp))" in text,
    }


def compute():
    panel = hecke_panel(8)
    panel["source_contract"] = source_contract()
    panel["hostile_rejections"] = [
        "finite quotient as p-adic group", "q=1 as residue cardinality",
        "algebra map as positive based map", "algebra map as state preserving",
        "finite atoms as Kesten measure", "Phi basis as C basis",
        "bulk recurrence at the root", "spherical as Iwahori level",
    ]
    panel["panel_digest"] = digest({k: v for k, v in panel.items() if k != "panel_digest"})
    panel["authority"] = {"algebra": "native exact", "spectrum_density": "pinned source",
                          "categorical_Satake": "not claimed"}
    return panel


def checks(work, data):
    src = data["source_contract"]
    q1 = data["finite_quotients"]["q1_degenerate_boundary"]
    q2 = data["finite_quotients"]["q2_first_residue_size"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "source_pinned": bool(src["sha256"]),
        "five_source_anchors": all(src[x] for x in ("recurrence", "Psi_change", "boundary", "Kesten_density", "Chebyshev")),
        "nine_T": len(data["T"]) == 9,
        "seven_CG": len(data["Clebsch_Gordan_recurrence"]) == 7 and all(x["equal"] for x in data["Clebsch_Gordan_recurrence"]),
        "nine_Satake": len(data["Satake_transform"]) == 9 and all(x["equal"] for x in data["Satake_transform"]),
        "six_bulk": len(data["radial_bulk_recurrence"]) == 6 and all(x["equal"] for x in data["radial_bulk_recurrence"]),
        "boundary_exact": data["radial_boundary_equal"],
        "moments": data["moments_q2"][2] == "3/2" and data["moments_q2"][4] == "15/4",
        "q1_minimal": q1["minimal_polynomial_zero"] and q1["kernel_relation_zero"],
        "q1_degeneration": q1["first_shell_collapse"] and q1["positive_cone_through_limit"],
        "q2_minimal": q2["minimal_polynomial_zero"] and q2["kernel_relation_zero"],
        "q2_arithmetic_collapse": q2["arithmetic_basis_collapse"],
        "q2_not_positive": not q2["positive_cone_through_limit"],
        "vacuum_does_not_descend": q1["multiplied_relation_zero"] and q1["unit_coefficient_of_multiplied_relation"] != 0 and not q1["vacuum_functional_descends"],
        "eight_hostiles": len(data["hostile_rejections"]) == 8,
        "category_not_claimed": data["authority"]["categorical_Satake"] == "not claimed",
    }


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2, default=str) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    p.add_argument("--write", action="store_true")
    a = p.parse_args()
    print(json.dumps(run(a.work, a.write), sort_keys=True, indent=2, default=str))
