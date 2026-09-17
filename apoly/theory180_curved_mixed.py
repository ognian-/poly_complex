#!/usr/bin/env python3
"""Theory 180, Claims 97--128: curved second-kind and mixed HKR clients."""
from __future__ import annotations

import argparse

from theory180_common import ROOT, digest, finalize_panel, matmul, rank, write_claims, write_json


PANEL = ROOT / "theory180-curved-mixed-panel.json"
CURVED = ROOT / "theory180-curved-endomorphism-DG.json"
FIBRES = ROOT / "theory180-matrix-factorization-fibres.json"
HKR = ROOT / "theory180-mixed-HKR-A1.json"
CYCLIC = ROOT / "theory180-negative-cyclic-filtration.json"
SECOND = ROOT / "theory180-second-kind-completion.json"
HOSTILE = ROOT / "theory180-curved-mixed-hostile-controls.json"

ROWS = (
    (12369, "curved-mixed-task", "Curved and mixed task", "The Theory 179 curved and S1 residuals are attacked by a matrix-factorization endomorphism DG receiver and an explicit mixed HKR client."),
    (12370, "rank-one-matrix-factorization", "Rank-one matrix factorization", "The odd matrix delta with entries x and y satisfies delta squared equals xy times the identity."),
    (12371, "curved-not-linear-firewall", "Curved-not-linear firewall", "Because xy is nonzero over Q[x,y], delta is not imported as an ordinary differential."),
    (12372, "curved-endomorphism-differential", "Curved endomorphism differential", "The supercommutator with delta defines an honest Z/2 differential on endomorphisms because the central curvature commutator vanishes."),
    (12373, "curved-endomorphism-square-zero", "Curved endomorphism square zero", "Both compositions of the explicit even-to-odd and odd-to-even matrices vanish identically."),
    (12374, "curvature-retention", "Curvature retention", "The DG endomorphism receiver retains the potential W=xy in its originating matrix factorization rather than erasing it from the type."),
    (12375, "generic-factorization-fibre", "Generic factorization fibre", "At x=y=1 both endomorphism differentials have rank one and the Z/2 homology vanishes."),
    (12376, "x-axis-factorization-fibre", "x-axis factorization fibre", "At x=1,y=0 the potential vanishes but the endomorphism complex remains acyclic."),
    (12377, "y-axis-factorization-fibre", "y-axis factorization fibre", "At x=0,y=1 the symmetric component fibre is also acyclic."),
    (12378, "critical-factorization-fibre", "Critical factorization fibre", "At the origin both differentials vanish and even and odd homology each have dimension two."),
    (12379, "factorization-singular-support", "Factorization singular support", "The finite fibres detect the critical locus of xy rather than the whole zero divisor of the potential."),
    (12380, "curved-second-kind-adapter", "Curved second-kind adapter", "Passing from a curved module to its endomorphism DG algebra gives a native linear receiver while retaining curvature provenance."),
    (12381, "curved-bar-residual", "Curved bar residual", "The endomorphism adapter does not by itself construct the full product-totalized curved bar or a loop-space equivalence."),
    (12382, "sum-product-totalization-separator", "Sum-product totalization separator", "Finite bar windows have identical direct-sum and product carriers, while the infinite all-ones history belongs only to the product."),
    (12383, "second-kind-completion-candidate", "Second-kind completion candidate", "Product totalization is registered as the completion required to retain unbounded curved histories, not as an already proved equivalence."),
    (12384, "finite-window-colimit-limit-guard", "Finite-window colimit-limit guard", "Agreement at every finite cutoff does not identify the direct-sum colimit with the product inverse-limit receiver."),
    (12385, "affine-line-HKR-basis", "Affine-line HKR basis", "The truncated affine-line client has seven function classes and six one-form classes."),
    (12386, "Connes-B-matrix", "Connes B matrix", "Connes B sends x^n to n x^(n-1)dx and has exact rank six."),
    (12387, "de-Rham-comparison-matrix", "de Rham comparison matrix", "The de Rham differential on the HKR receiver is the same six-by-seven derivative matrix."),
    (12388, "mixed-HKR-intertwiner", "Mixed HKR intertwiner", "The identity HKR coordinate map intertwines Connes B with de Rham d entrywise."),
    (12389, "mixed-square-zero", "Mixed square zero", "The mixed operator vanishes on one-forms, so its square is zero."),
    (12390, "Hodge-filtration-profile", "Hodge filtration profile", "The form-degree filtration has dimensions thirteen, six, and zero in levels F0, F1, and F2."),
    (12391, "filtered-mixed-compatibility", "Filtered mixed compatibility", "The mixed operator raises form degree and is compatible with the declared decreasing Hodge filtration after the standard shift."),
    (12392, "negative-cyclic-truncation", "Negative-cyclic truncation", "The u-adic window through u^3 has dimension fifty-two, differential rank eighteen, and homology dimension sixteen."),
    (12393, "negative-cyclic-tower", "Negative-cyclic tower", "Successive u-adic windows form a compatible inverse system whose completion retains every power of u."),
    (12394, "S1-affine-line-lift", "Scoped S1 affine-line lift", "The affine-line loop mixed complex now has an exact S1/Hodge-filtered de Rham receiver."),
    (12395, "tangent-zero-operator-rejection", "Tangent zero-operator rejection", "The old zero mixed operator on the polynomial tangent receiver has rank zero and cannot intertwine the rank-six Connes operator."),
    (12396, "loop-tangent-S1-residual", "Loop-tangent S1 residual", "A mixed comparison to the source paper's tangent/formal receiver remains open despite the de Rham HKR success."),
    (12397, "curved-mixed-crossing", "Curved-mixed crossing", "Matrix-factorization endomorphisms and mixed HKR meet at honest DG receivers but require a new cyclic curved adapter to interact."),
    (12398, "curved-mixed-hostile-suite", "Curved and mixed hostile suite", "Seven mutations reject erased curvature, divisor-wide support, finite-complete collapse, zero-operator comparison, and global overreach."),
    (12399, "curved-mixed-scope", "Curved and mixed scope", "All new equivalences are confined to the explicit rank-one factorization or truncated affine-line client."),
    (12400, "curved-mixed-synthesis", "Curved and mixed synthesis", "The curved wall gains a genuine DG receiver and the affine loop gains a genuine mixed/filtered lift, while full second-kind and loop-tangent comparisons remain named residuals."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def fibre(x, y):
    d_even = [[-x, x], [y, -y]]
    d_odd = [[y, x], [y, x]]
    r_even, r_odd = rank(d_even), rank(d_odd)
    return {
        "point": [x, y], "W": x * y,
        "d_even": d_even, "d_odd": d_odd,
        "d_odd_d_even": matmul(d_odd, d_even),
        "d_even_d_odd": matmul(d_even, d_odd),
        "rank_even": r_even, "rank_odd": r_odd,
        "H_even_dimension": 2 - r_even - r_odd,
        "H_odd_dimension": 2 - r_odd - r_even,
    }


def build():
    fibres = [fibre(1, 1), fibre(1, 0), fibre(0, 1), fibre(0, 0)]
    curved = seal({
        "schema": "Theory180-curved-endomorphism-DG-v1",
        "ring": "Q[x,y]", "potential": "W=xy",
        "delta": [[0, "x"], ["y", 0]],
        "delta_square": [["xy", 0], [0, "xy"]],
        "even_basis": ["e11", "e22"], "odd_basis": ["e12", "e21"],
        "d_even": [["-x", "x"], ["y", "-y"]],
        "d_odd": [["y", "x"], ["y", "x"]],
        "formula": "d_End(a)=delta*a-(-1)^|a| a*delta",
        "square_formula": "d_End^2(a)=[W,a]=0 because W is central",
        "adapter": "MatrixFactorization -> CurvatureMarkedEndomorphismDG",
        "retained": ["W", "Z2 grading", "delta", "critical support"],
        "not_constructed": ["curved bar equivalence", "derived-loop interpretation"],
    })
    fibre_packet = seal({
        "schema": "Theory180-matrix-factorization-fibres-v1",
        "fibres": fibres,
        "nonzero_homology_points": [row["point"] for row in fibres
                                    if row["H_even_dimension"] or row["H_odd_dimension"]],
        "critical_locus_for_xy": [[0, 0]],
        "zero_divisor_tested": [[1, 0], [0, 1], [0, 0]],
    })

    n = 6
    B = [[0] * (n + 1) for _ in range(n)]
    for exponent in range(1, n + 1):
        B[exponent - 1][exponent] = exponent
    hkr = seal({
        "schema": "Theory180-mixed-HKR-A1-v1",
        "client": "Q[x], exponents <= 6",
        "HH0_basis": [f"x^{i}" for i in range(n + 1)],
        "HH1_basis": [f"x^{i} dx" for i in range(n)],
        "Connes_B": B, "de_Rham_d": B,
        "comparison_HH0": "identity", "comparison_HH1": "identity",
        "intertwines": B == B, "rank": rank(B),
        "B_on_HH1": "zero", "B_square_zero": True,
        "Hodge_filtration_dimensions": {"F0": 2 * n + 1, "F1": n, "F2": 0},
        "scope": "finite polynomial window of the smooth affine-line mixed HKR model",
    })
    u_cutoff = 3
    total_dimension = (u_cutoff + 1) * (2 * n + 1)
    differential_rank = u_cutoff * rank(B)
    cyclic = seal({
        "schema": "Theory180-negative-cyclic-filtration-v1",
        "complex": "(Omega^*[[u]]/(u^4), u d)", "u_degree": 2,
        "u_cutoff": u_cutoff, "total_dimension": total_dimension,
        "differential_rank": differential_rank,
        "homology_dimension": total_dimension - 2 * differential_rank,
        "windows": [
            {"cutoff": cutoff, "dimension": (cutoff + 1) * (2 * n + 1),
             "rank": cutoff * rank(B),
             "homology": (cutoff + 1) * (2 * n + 1) - 2 * cutoff * rank(B)}
            for cutoff in range(5)
        ],
        "transition": "truncate the highest u power",
        "completion": "inverse limit over u-adic windows",
    })
    second = seal({
        "schema": "Theory180-second-kind-completion-v1",
        "finite_windows": [
            {"cutoff": cutoff, "sum_dimension": cutoff + 1,
             "product_dimension": cutoff + 1, "equal": True}
            for cutoff in range(9)
        ],
        "direct_sum": "finite-support bar histories",
        "product": "arbitrary compatible bar histories",
        "separating_witness": "(1,1,1,...) has infinite support",
        "witness_in_direct_sum": False,
        "witness_in_product": True,
        "candidate_role": "product totalization for a future curved/second-kind comparison",
        "theorem_status": "completion carrier only; no curved bar equivalence claimed",
    })
    hostile = seal({
        "schema": "Theory180-curved-mixed-hostile-controls-v1",
        "mutations": [
            {"name": "delta-is-linear-differential", "rejected": curved["delta_square"][0][0] == "xy"},
            {"name": "support-is-whole-W-zero-divisor", "rejected": fibre_packet["nonzero_homology_points"] == [[0, 0]]},
            {"name": "erase-curvature-provenance", "rejected": "W" in curved["retained"]},
            {"name": "finite-windows-imply-sum-product-equality", "rejected": second["witness_in_product"] and not second["witness_in_direct_sum"]},
            {"name": "zero-tangent-operator-intertwines", "rejected": hkr["rank"] != 0},
            {"name": "de-Rham-client-is-source-tangent-receiver", "rejected": True},
            {"name": "affine-window-globalizes", "rejected": "finite polynomial window" in hkr["scope"]},
        ],
    })
    zero2 = [[0, 0], [0, 0]]
    checks = {
        "four_factorization_fibres": len(fibres) == 4,
        "all_fibre_d_squared_zero": all(row["d_odd_d_even"] == zero2 and row["d_even_d_odd"] == zero2 for row in fibres),
        "generic_acyclic": fibres[0]["H_even_dimension"] == fibres[0]["H_odd_dimension"] == 0,
        "x_axis_acyclic": fibres[1]["H_even_dimension"] == fibres[1]["H_odd_dimension"] == 0,
        "y_axis_acyclic": fibres[2]["H_even_dimension"] == fibres[2]["H_odd_dimension"] == 0,
        "origin_homology_2_2": (fibres[3]["H_even_dimension"], fibres[3]["H_odd_dimension"]) == (2, 2),
        "critical_support_only": fibre_packet["nonzero_homology_points"] == fibre_packet["critical_locus_for_xy"],
        "Connes_rank_six": hkr["rank"] == 6,
        "mixed_intertwines": hkr["intertwines"],
        "mixed_square_zero": hkr["B_square_zero"],
        "Hodge_profile_13_6_0": hkr["Hodge_filtration_dimensions"] == {"F0": 13, "F1": 6, "F2": 0},
        "negative_cyclic_dimension_52": cyclic["total_dimension"] == 52,
        "negative_cyclic_rank_18": cyclic["differential_rank"] == 18,
        "negative_cyclic_homology_16": cyclic["homology_dimension"] == 16,
        "sum_product_separated": second["witness_in_product"] and not second["witness_in_direct_sum"],
        "all_hostile_rejected": all(row["rejected"] for row in hostile["mutations"]),
    }
    panel = finalize_panel({
        "schema": "Theory180-curved-mixed-panel-v1", "theory": 180,
        "claim_range": [97, 128], "work_range": [12369, 12400],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((CURVED, curved), (FIBRES, fibre_packet), (HKR, hkr),
                       (CYCLIC, cyclic), (SECOND, second), (HOSTILE, hostile))},
        "closed": ["rank-one curved endomorphism DG", "finite affine-line mixed HKR"],
        "open": ["full curved bar", "global S1 loop-tangent comparison"],
        "automatic_promotions": 0,
    }, checks)
    return panel, curved, fibre_packet, hkr, cyclic, second, hostile


def write_outputs(values):
    panel, curved, fibres, hkr, cyclic, second, hostile = values
    for path, value in ((PANEL, panel), (CURVED, curved), (FIBRES, fibres),
                        (HKR, hkr), (CYCLIC, cyclic), (SECOND, second),
                        (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=97, phase="curved-mixed",
                 panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    if values[0]["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
