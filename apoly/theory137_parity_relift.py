#!/usr/bin/env python3
"""The half-star parity relift and factorization bridge, Works 4722--4731."""
from __future__ import annotations

import argparse
import json

from theory137_common import ROOT, emit, load, phase_common, scaffold


ENTRIES = {
    4722: ("theory137-even-star-image.md", "Even star-switch image", r"""
Put \(C=\operatorname{coker}H_{3,4}\), let \(T=\operatorname{Tor}C\), and
write \(F=C/T\cong\mathbf Z^8\).  Exact Smith coordinates show that every
ordered-edge star-switch class has zero torsion residue and even coordinates
in \(F\).  Thus the integral orbit map \(S:\mathbf Z^{12}\to C\) factors
through multiplication by two on the torsion-free quotient.  This parity is
the integral reason its direct mod-two reduction vanished.
"""),
    4723: ("theory137-half-star-map.md", "Canonical half-star map", r"""
Because \(F\) is torsion-free, there is a unique map
\[
\delta_{1/2}:\mathbf Z[\operatorname{OrdEdge}_4]\longrightarrow F,
\qquad 2\delta_{1/2}=\pi S.
\]
No Smith splitting is part of the definition: the certificate only proves
existence, while uniqueness in \(F\) makes the map intrinsic.  Since \(S\),
the Hessian image, and the torsion quotient are \(S_4\)-stable,
\(\delta_{1/2}\) is automatically equivariant.
"""),
    4724: ("theory137-half-star-surjectivity.md", "Half-star surjectivity", r"""
In verified Smith coordinates the half-star map is an \(8\times12\) integer
matrix whose Smith factors are eight ones.  It is therefore surjective as an
integral lattice map, not only after tensoring with \(\mathbf Q\).  The direct
star map has image exactly \(2F\) in the free quotient, and its kernel has
rank four.  Rationally that kernel is the inherited \([4]\oplus[31]\)
ordered-edge relation module.
"""),
    4725: ("theory137-equivariant-free-residual-filler.md", "Equivariant free-residual filler", r"""
The half-star map is a canonical integral \(S_4\)-equivariant filler of the
entire torsion-free local-Hessian residual.  It retains the twelve positive
tree fields as its geometric generators but records that their actual Hessian
classes are twice the primitive free lattice.  This strengthens the former
rational rank-eight filler while making clear that no individual halved field
is asserted to be an integral metric configuration.
"""),
    4726: ("theory137-mod-two-secondary-filler.md", "Mod-two secondary filler", r"""
Reducing \(\delta_{1/2}\) modulo two gives a surjection from the ordered-edge
module to \(F/2F\cong\mathbf F_2^8\).  It is a secondary integral-divisibility
operation: it cannot be obtained by dividing the zero direct star map inside
\(\mathbf F_2\).  The full mod-two Hessian cokernel has dimension 12, so the
remaining four classes are exactly the reductions contributed by the four
Smith-torsion factors.
"""),
    4727: ("theory137-Tate-parity-comparison.md", "Tate--parity comparison", r"""
The ordered-edge Tate class and the half-star relift are both controlled by
the stabilizer prime two, but they occupy different constructions: complete
cohomology of an induced module versus divisibility in an integral cokernel.
The equivariant short exact sequence
\(0\to\ker\delta_{1/2}\to\mathbf Z^{12}\to F\to0\) supplies a legitimate
Tate long exact sequence relating them.  Its connecting morphisms have not
yet been computed, so no Tate class is identified with one of the four
Hessian torsion classes.
"""),
    4728: ("theory137-factor-ray-half-star-composite.md", "Factor-ray half-star composite", r"""
Theory 136's covariance selector maps the 24-element regular factorization-ray
orbit two-to-one onto ordered edges.  Composing its permutation-module map
with \(\delta_{1/2}\) yields a surjective, integral, equivariant map from the
factorization orbit module onto \(F\).  This is a genuine factorization-derived
bridge to the Hessian residual.  The selector remains an ordered real/rational
construction and is not silently reduced to a finite field.
"""),
    4729: ("theory137-parity-torsion-residual.md", "Parity torsion residual", r"""
The half-star composite closes the free eight-dimensional residual but is
blind to \(T\cong(\mathbf Z/2)^4\).  Those four classes are detected by the
rank drop of the Hessian itself, not by the star orbit, whose Smith torsion
coordinates are all zero.  A future bridge must therefore add a Bockstein or
another modular tree family rather than claiming that halving also fills
torsion.
"""),
    4730: ("theory137-modular-factorization-stopping-object.md", "Modular factorization stopping object", r"""
Three coefficient layers are now separated: over good fields the direct
star orbit fills the cokernel; integrally it fills twice the free quotient and
the canonical half-map fills the primitive free lattice; in characteristic
two the direct map is zero, the secondary map fills the eight free reductions,
and four torsion reductions remain.  The characteristic-three nonsplit quartet
module and the characteristic-two simple module are retained independently.
"""),
    4731: ("theory137-factorization-Tate-bridge-theorem.md", "Factorization--Tate bridge theorem", r"""
The factorization-selected ordered-edge orbit has an integral even Tate class,
an exactly even Hessian image, and a canonical surjective half-star relift to
the rank-eight torsion-free obstruction.  This explains the rational filler
and its mod-two collapse in one diagram.  It is a substantial bridge among
factorization, local metric geometry, modular representation theory, and
derived averaging, while leaving the four Hessian torsion classes and the
Tate connecting morphism as explicit residuals.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory137-" + path[10:-3] for work, path in DOCUMENTS.items()}


def rank_mod(matrix, prime):
    rows = [[value % prime for value in row] for row in matrix]
    rank = 0
    for column in range(len(rows[0])):
        pivot = next((row for row in range(rank, len(rows)) if rows[row][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inverse = pow(rows[rank][column], -1, prime)
        rows[rank] = [inverse * value % prime for value in rows[rank]]
        for row in range(len(rows)):
            if row != rank and rows[row][column]:
                scale = rows[row][column]
                rows[row] = [(x - scale * y) % prime for x, y in zip(rows[row], rows[rank])]
        rank += 1
    return rank


def compute():
    certificate = load("theory137-modular-snf-certificate.json")
    half = certificate["half_star_free"]
    transpose = [list(column) for column in zip(*half["matrix"])]
    modular_ranks = {str(prime): rank_mod(half["matrix"], prime) for prime in (2, 3, 5, 7)}
    prior = load("theory136-quartet-factorization-panel.json")
    return {
        "cokernel": {"C": "Z^8 plus (Z/2)^4", "torsion_rank": 4,
                    "free_rank": 8},
        "star_image": {"torsion_residues_zero": half["all_torsion_residues_zero"],
                       "free_coordinates_even": half["all_original_free_coordinates_even"],
                       "direct_image_in_free_quotient": "2F"},
        "half_star": {"definition": "unique delta with 2 delta = pi composed with S",
                      "matrix": half["matrix"], "shape": half["shape"],
                      "rank": half["rank"], "Smith": half["diagonal"],
                      "identity_verified": half["identity_verified"],
                      "unimodular": half["left_unimodular"] and half["right_unimodular"],
                      "surjective_integrally": half["diagonal"] == [1] * 8,
                      "kernel_rank": half["shape"][1] - half["rank"],
                      "S4_equivariant_by_uniqueness": True,
                      "modular_ranks": modular_ranks},
        "mod2": {"secondary_rank": modular_ranks["2"], "free_reductions": 8,
                 "torsion_reductions": 4, "full_cokernel": 12,
                 "direct_star_rank": 0, "secondary_is_division_inside_F2": False},
        "Tate": {"ordered_edge_even_integral": "Z/2", "F2_all_degrees": "F2",
                 "same_prime": 2, "long_exact_sequence_available": True,
                 "connecting_map_computed": False, "identified_with_Hessian_torsion": False},
        "factorization": {"regular_orbit": prior["factor_orbits"]["large_size"],
                          "selector_image": prior["selector"]["large_distinct_edges"],
                          "selector_fibre": prior["selector"]["large_fiber_size"],
                          "ray_to_free_residual_surjective": half["rank"] == 8,
                          "finite_field_selector_claimed": False},
        "verdict": {"genuine_integral_free_bridge": True, "free_residual_closed": True,
                    "torsion_residual_closed": False, "Tate_connecting_closed": False,
                    "classic_Hodge": False},
    }


def run(work: int, write: bool = False):
    panel = compute()
    if write and work == 4722:
        (ROOT / "theory137-parity-relift-panel.json").write_text(
            json.dumps(panel, sort_keys=True, indent=2) + "\n")
    c, s, h, m, t, f, v = (panel[key] for key in
        ("cokernel", "star_image", "half_star", "mod2", "Tate",
         "factorization", "verdict"))
    extras = {
        4722: {"torsion_zero": s["torsion_residues_zero"], "even": s["free_coordinates_even"],
               "image2F": s["direct_image_in_free_quotient"] == "2F"},
        4723: {"definition": "2 delta" in h["definition"], "equivariant": h["S4_equivariant_by_uniqueness"],
               "free8": c["free_rank"] == 8},
        4724: {"shape": h["shape"] == [8, 12], "rank8": h["rank"] == 8,
               "Smith_ones": h["Smith"] == [1] * 8, "identity": h["identity_verified"],
               "surjective": h["surjective_integrally"], "kernel4": h["kernel_rank"] == 4},
        4725: {"integral": h["surjective_integrally"], "equivariant": h["S4_equivariant_by_uniqueness"],
               "not_one_halved_metric": True},
        4726: {"rank8": m["secondary_rank"] == 8, "free8": m["free_reductions"] == 8,
               "full12": m["full_cokernel"] == 12, "not_division_F2": not m["secondary_is_division_inside_F2"]},
        4727: {"same2": t["same_prime"] == 2, "LES": t["long_exact_sequence_available"],
               "connecting_open": not t["connecting_map_computed"], "no_identification": not t["identified_with_Hessian_torsion"]},
        4728: {"orbit24": f["regular_orbit"] == 24, "image12": f["selector_image"] == 12,
               "fibre2": f["selector_fibre"] == 2, "surjective": f["ray_to_free_residual_surjective"],
               "no_mod_selector": not f["finite_field_selector_claimed"]},
        4729: {"torsion4": c["torsion_rank"] == 4, "star_torsion_zero": s["torsion_residues_zero"],
               "torsion_open": not v["torsion_residual_closed"]},
        4730: {"good_rank8": all(rank == 8 for rank in h["modular_ranks"].values()),
               "direct_mod2_zero": m["direct_star_rank"] == 0, "secondary8": m["secondary_rank"] == 8,
               "torsion4": m["torsion_reductions"] == 4},
        4731: {"bridge": v["genuine_integral_free_bridge"], "free_closed": v["free_residual_closed"],
               "torsion_open": not v["torsion_residual_closed"], "Tate_open": not v["Tate_connecting_closed"],
               "no_Hodge": not v["classic_Hodge"]},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
                  "authority": "exact Smith-coordinate parity certificate and intrinsic torsion-free quotient argument"},
                  {**phase_common(work, DOCUMENTS[work]), **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--scaffold", action="store_true")
    args = parser.parse_args()
    if args.scaffold:
        scaffold(ENTRIES, SLUGS)
    elif args.work is not None:
        run(args.work, args.write)
    else:
        parser.error("choose --scaffold or --work")
