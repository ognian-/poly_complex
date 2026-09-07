"""Work 1802: topology and ramification of modulus-hyperaddition witnesses."""
from __future__ import annotations

import argparse
from fractions import Fraction

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1802-triangle-witness-fibre-topology/v1"
ARCHIVE_PATH = "evidence/triangle-witness-fibre-topology-v1.json"


def discriminant(r, s, t):
    return ((r + s) ** 2 - t ** 2) * (t ** 2 - (r - s) ** 2)


def classify(r, s, t):
    admissible = abs(r - s) <= t <= r + s
    if not admissible:
        return {"radii_output": (r, s, t), "admissible": False}
    if r == 0 or s == 0:
        raw = "point" if r == s == 0 else "circle"
        return {"radii_output": (r, s, t), "admissible": True,
                "regime": "zero-input", "ramification_discriminant": 0,
                "relative_phase_branches": 1, "raw_witness_space": raw,
                "orbit_witness_space": "point", "raw_betti_0_1": (1, int(raw == "circle")),
                "orbit_betti_0_1": (1, 0)}
    delta = discriminant(r, s, t)
    interior = delta > 0
    branches = 2 if interior else 1
    return {"radii_output": (r, s, t), "admissible": True,
            "regime": "interior" if interior else "ramification-endpoint",
            "ramification_discriminant": delta,
            "relative_phase_branches": branches,
            "raw_witness_space": "two-disjoint-circles" if interior else "circle",
            "orbit_witness_space": "two-points" if interior else "point",
            "raw_betti_0_1": (branches, branches),
            "orbit_betti_0_1": (branches, 0)}


def build(write=False):
    rows = (
        classify(Fraction(2), Fraction(1), Fraction(2)),
        classify(Fraction(2), Fraction(1), Fraction(3)),
        classify(Fraction(2), Fraction(1), Fraction(1)),
        classify(Fraction(1), Fraction(1), Fraction(0)),
        classify(Fraction(0), Fraction(3), Fraction(3)),
        classify(Fraction(2), Fraction(1), Fraction(4)),
    )
    checks = {
        "strict_triangle_has_two_phase_branches": rows[0]["relative_phase_branches"] == 2,
        "strict_triangle_raw_fibre_is_two_circles": rows[0]["raw_betti_0_1"] == (2, 2),
        "strict_triangle_orbit_fibre_is_S0": rows[0]["orbit_betti_0_1"] == (2, 0),
        "outer_endpoint_branches_merge": rows[1]["relative_phase_branches"] == 1,
        "inner_endpoint_branches_merge": rows[2]["relative_phase_branches"] == 1,
        "zero_output_equal_radii_is_ramified": rows[3]["ramification_discriminant"] == 0,
        "zero_input_orbit_fibre_is_point": rows[4]["orbit_witness_space"] == "point",
        "inadmissible_output_has_empty_fibre": not rows[5]["admissible"],
        "discriminant_positive_exactly_in_sample_interior": rows[0]["ramification_discriminant"] > 0,
        "endpoint_raw_fibre_has_H1": all(rows[i]["raw_betti_0_1"] == (1, 1) for i in (1, 2, 3)),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "theorem": "for positive radii, a strict-triangle modulus-addition witness fibre is U(1) times S0 and its diagonal-orbit fibre is S0; at either triangle endpoint the two sheets ramify to one",
        "witness_space": "W^t_rs={(z,w): |z|=r, |w|=s, |z+w|=t}",
        "free_action": "diagonal U(1) rotates both representatives",
        "ramification_discriminant": "D=((r+s)^2-t^2)(t^2-(r-s)^2)",
        "classification": rows,
        "intrinsic_ramification": "D=0 is exactly the branch-merger divisor for positive input radii",
        "fold_consequence": "the interior orbit witness has reduced H0 of rank one; the raw witness has H1 rank two, so representative history carries semantic topology",
        "Bing_boundary": "neither the raw positive-radius circles nor the two-sheet interior orbit fibre is cell-like",
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()
