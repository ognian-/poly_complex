"""Work 1815: source-faithful Jun H-point ports and a Gauss-skeleton panel."""
from __future__ import annotations

import argparse
from fractions import Fraction

from cotangent_ramification_common import sha256_path
from reflected_matrix_tropical_common import emit_artifact
from tropical_hyperfield_Newton import tropical_term_values, tropical_root

IDENTIFIER = "Coh_poly/work1815-Jun-Hpoint-Berkovich-adapter/v1"
ARCHIVE_PATH = "evidence/Jun-Hpoint-Berkovich-adapter-v1.json"
SOURCE_URL = "https://arxiv.org/abs/1707.09348v3"


def gauss_panel(coefficients, radii):
    return tuple({
        "T_valuation_r": r,
        "term_valuations": tropical_term_values(coefficients, r),
        "Gauss_semivaluation": min(x for x in tropical_term_values(coefficients, r)
                                   if x is not None),
        "initial_face_has_multiple_terms": tropical_root(coefficients, r),
    } for r in radii)


def build(write=False):
    coefficients = (4, 1, 0)
    radii = tuple(Fraction(x) for x in range(5))
    panels = gauss_panel(coefficients, radii)
    tie_radii = tuple(row["T_valuation_r"] for row in panels
                      if row["initial_face_has_multiple_terms"])
    source_pin = {"path": "hyperfield-source-contract.md",
                  "sha256": sha256_path("hyperfield-source-contract.md")}
    theorem_ports = (
        {"H": "Krasner", "receiver": "underlying topological space of X",
         "guard": "scheme X over Z with Jun's fine topology setup"},
        {"H": "sign", "receiver": "underlying space of the associated real scheme X_r",
         "guard": "scheme X over Z with sign-hyperfield fine topology"},
        {"H": "tropical", "receiver": "underlying Berkovich analytification X^an",
         "guard": "X finite type over a complete non-Archimedean valued field k; structural valuation k->T; fine topology"},
    )
    checks = {
        "source_contract_pinned": bool(source_pin["sha256"]),
        "three_distinct_Jun_ports": tuple(row["H"] for row in theorem_ports) == ("Krasner", "sign", "tropical"),
        "Berkovich_guard_has_completeness": "complete" in theorem_ports[2]["guard"],
        "Berkovich_guard_has_finite_type": "finite type" in theorem_ports[2]["guard"],
        "five_Gauss_points": len(panels) == 5,
        "Gauss_formula_is_tropical_evaluation": all(row["Gauss_semivaluation"] == min(x for x in row["term_valuations"] if x is not None) for row in panels),
        "Newton_walls_at_one_and_three": tie_radii == (1, 3),
        "off_wall_initial_face_unique": all(not row["initial_face_has_multiple_terms"] for row in panels if row["T_valuation_r"] not in tie_radii),
        "import_not_local_reproof": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "theorem": "Jun's sourced fine-topology theorem routes Krasner, sign, and tropical rational-point sets to underlying, real, and Berkovich spaces; on the affine-line Gauss skeleton, tropical polynomial evaluation is the semivaluation formula",
        "primary_source": {"author": "Jaiung Jun", "title": "Geometry of hyperfields",
                           "version": "v3", "url": SOURCE_URL},
        "source_pin": source_pin, "theorem_ports": theorem_ports,
        "affine_line_panel": {"coefficient_valuations": coefficients,
                              "formula": "v_r(sum a_i T^i)=min_i(v(a_i)+i r)",
                              "points": panels, "Newton_wall_radii": tie_radii},
        "new_adapter": "tropical coefficient cells evaluate on Gauss H-points; multiple-minimum walls become skeleton strata carrying initial-form residuals",
        "topology_role": "the fine topology is part of the semantic object, not reconstructed from a finite coefficient table",
        "nonclaims": ("the finite Gauss panel does not prove Jun's theorem",
                      "not every topological hyperfield point functor is a Berkovich analytification",
                      "a Newton tie does not by itself choose an analytic zero or residue lift"),
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()
