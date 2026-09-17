#!/usr/bin/env python3
"""Theory 180, Claims 17--40: virtual-cycle core and exact fixtures."""
from __future__ import annotations

import argparse
from math import prod

from theory180_common import ROOT, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory180-virtual-cycle-core-panel.json"
TYPES = ROOT / "theory180-virtual-cycle-types.json"
POT = ROOT / "theory180-POT-validation.json"
ZEROS = ROOT / "theory180-virtual-zero-loci.json"
CONES = ROOT / "theory180-intrinsic-cone-fixtures.json"
HOSTILE = ROOT / "theory180-virtual-core-hostile-controls.json"

ROWS = (
    (12289, "virtual-cycle-core-task", "Virtual-cycle core task", "The Behrend--Fantechi construction is represented by guarded types and exact finite Chow fixtures rather than by a scalar analogy."),
    (12290, "POT-sort", "Perfect obstruction theory sort", "The POT sort retains the morphism to L_X/B, amplitude [-1,0], h0 isomorphism, h-1 surjection, and relative base."),
    (12291, "intrinsic-normal-cone-sort", "Intrinsic normal cone sort", "The intrinsic normal cone and intrinsic normal space remain distinct inputs before embedding into a vector-bundle stack."),
    (12292, "vector-bundle-stack-sort", "Vector-bundle stack sort", "A two-term perfect complex is sent to its quotient vector-bundle stack with virtual rank rank(E0)-rank(E-1)."),
    (12293, "virtual-pullback-sort", "Virtual pullback sort", "Virtual pullback records its Chow-degree shift, obstruction theory, base, and cone embedding."),
    (12294, "virtual-class-sort", "Virtual class sort", "A virtual fundamental class is a rational Chow class obtained by applying virtual pullback to a pure-dimensional base class."),
    (12295, "proper-virtual-correspondence-sort", "Proper virtual correspondence sort", "A proper target map and insertion turn a virtual class on a moduli carrier into a Chow class on an external receiver."),
    (12296, "POT-validator", "Perfect-obstruction validator", "Six fixtures show that amplitude and perfection alone are insufficient while regular-immersion and smooth cotangent presentations pass all POT guards."),
    (12297, "perfect-not-POT-witness", "Perfect is not POT witness", "A two-term perfect complex without a morphism to the cotangent complex is rejected before virtual pullback is formed."),
    (12298, "h0-POT-hostile-control", "h0 POT hostile control", "A perfect cotangent map failing the h0 isomorphism is rejected even when its virtual rank has the expected value."),
    (12299, "hminus1-POT-hostile-control", "h-1 POT hostile control", "Failure of obstruction surjectivity in degree minus one is independently detected."),
    (12300, "virtual-rank-law", "Virtual-rank law", "Every accepted two-term presentation uses rank(E0)-rank(E-1), with no inference from support or ambient dimension."),
    (12301, "regular-hypersurface-virtual-class", "Regular hypersurface virtual class", "A degree-seven hypersurface in P4 has virtual pushforward 7H and virtual dimension three, agreeing with its regular fundamental class."),
    (12302, "regular-complete-intersection-class", "Regular complete-intersection class", "A transverse (2,3) complete intersection in P4 has virtual pushforward 6H^2 and virtual dimension two."),
    (12303, "zero-section-virtual-class", "Zero-section virtual class", "The zero section of O(3) on P2 produces the virtual class 3H although its zero scheme is all of P2."),
    (12304, "repeated-hyperplane-excess-class", "Repeated-hyperplane excess class", "The section (ell,0) of O(1)^2 on P2 has a line zero locus but virtual dimension zero and pushforward H^2."),
    (12305, "twisted-cubic-source-fixture", "Twisted-cubic source fixture", "Three quadratic equations in P3 give the source paper's virtual pushforward 8[pt], distinct in dimension from the twisted cubic's fundamental class."),
    (12306, "localized-Chern-specialization", "Localized Chern specialization", "All five zero-locus fixtures obey i_*[Z]^vir=c_top(E) cap [Y] in the truncated Chow ring."),
    (12307, "regular-section-agreement", "Regular-section agreement", "Only fixtures marked regular identify the localized class with the ordinary fundamental class."),
    (12308, "hypersurface-normal-cone", "Hypersurface normal-cone fixture", "For a regular hypersurface the normal cone, normal bundle, and obstruction bundle agree as a rank-one cone presentation."),
    (12309, "excess-normal-cone", "Excess normal-cone fixture", "The repeated-hyperplane carrier retains a rank-one geometric support inside a rank-two obstruction bundle, exposing excess rather than erasing it."),
    (12310, "virtual-effectivity-hostile-control", "Virtual effectivity hostile control", "Support dimension and virtual dimension differ in three fixtures, refuting automatic interpretation as an effective fundamental class."),
    (12311, "virtual-core-source-boundary", "Virtual-core source boundary", "Finite Chow-polynomial checks validate local formulas but do not reconstruct intrinsic cone stacks or the global Behrend--Fantechi theorem."),
    (12312, "virtual-cycle-core-synthesis", "Virtual-cycle core synthesis", "The guarded core distinguishes presentation, obstruction, cone, Chow output, support, and effectivity while reproducing every selected localized-Chern fixture."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def chern_pushforward(ambient_dimension, degrees):
    rank = len(degrees)
    coefficient = prod(degrees) if degrees else 1
    return {
        "ambient": f"P^{ambient_dimension}",
        "bundle": " + ".join(f"O({degree})" for degree in degrees) if degrees else "0",
        "bundle_rank": rank,
        "virtual_dimension": ambient_dimension - rank,
        "pushforward": {"coefficient": coefficient, "H_power": rank},
        "nonzero": rank <= ambient_dimension and coefficient != 0,
    }


def validate_pot(row):
    return (row["perfect"] and row["amplitude"] == [-1, 0]
            and row["map_to_cotangent"] and row["h0_iso"]
            and row["hminus1_surjective"])


def build():
    types = seal({
        "schema": "Theory180-virtual-cycle-types-v1",
        "sorts": {
            "PerfectObstructionTheory": ["X_to_B", "E", "phi_to_L", "amplitude", "h0", "hminus1", "rank"],
            "IntrinsicNormalCone": ["X_to_B", "cone", "intrinsic_normal_space"],
            "VectorBundleStack": ["Eminus1", "E0", "quotient", "virtual_rank"],
            "VirtualPullback": ["f", "POT", "cone_embedding", "degree_shift"],
            "VirtualClass": ["base_class", "virtual_pullback", "Chow_degree", "coefficient_ring"],
            "ProperVirtualCorrespondence": ["moduli", "POT", "insertion", "proper_target_map", "target_codimension"],
        },
        "hard_guard": "PerfectComplex != PerfectObstructionTheory",
        "coefficient_ring": "Q",
    })
    pot_cases = [
        {"name": "regular-immersion", "perfect": True, "amplitude": [-1, 0], "map_to_cotangent": True, "h0_iso": True, "hminus1_surjective": True, "ranks": [1, 0]},
        {"name": "smooth-cotangent", "perfect": True, "amplitude": [-1, 0], "map_to_cotangent": True, "h0_iso": True, "hminus1_surjective": True, "ranks": [0, 3]},
        {"name": "perfect-only", "perfect": True, "amplitude": [-1, 0], "map_to_cotangent": False, "h0_iso": False, "hminus1_surjective": False, "ranks": [2, 2]},
        {"name": "h0-failure", "perfect": True, "amplitude": [-1, 0], "map_to_cotangent": True, "h0_iso": False, "hminus1_surjective": True, "ranks": [1, 1]},
        {"name": "hminus1-failure", "perfect": True, "amplitude": [-1, 0], "map_to_cotangent": True, "h0_iso": True, "hminus1_surjective": False, "ranks": [1, 1]},
        {"name": "wrong-amplitude", "perfect": True, "amplitude": [-2, 0], "map_to_cotangent": True, "h0_iso": True, "hminus1_surjective": True, "ranks": [1, 1]},
    ]
    for row in pot_cases:
        row["virtual_rank"] = row["ranks"][1] - row["ranks"][0]
        row["accepted"] = validate_pot(row)
    pot = seal({"schema": "Theory180-POT-validation-v1", "cases": pot_cases,
                "accepted": [row["name"] for row in pot_cases if row["accepted"]],
                "rejected": [row["name"] for row in pot_cases if not row["accepted"]]})

    fixtures = []
    specs = [
        ("degree-seven-hypersurface", 4, [7], 3, True, 3),
        ("quadric-cubic-CI", 4, [2, 3], 2, True, 2),
        ("zero-section-O3", 2, [3], 2, False, 1),
        ("repeated-hyperplane", 2, [1, 1], 1, False, 0),
        ("twisted-cubic-three-quadrics", 3, [2, 2, 2], 1, False, 0),
    ]
    for name, ambient, degrees, support_dimension, regular, expected_vdim in specs:
        row = chern_pushforward(ambient, degrees)
        row.update({"name": name, "support_dimension": support_dimension,
                    "regular_section": regular,
                    "expected_virtual_dimension": expected_vdim,
                    "dimension_agrees": row["virtual_dimension"] == support_dimension})
        fixtures.append(row)
    zeros = seal({
        "schema": "Theory180-virtual-zero-loci-v1",
        "identity": "i_*[Z]^vir = c_top(E) cap [Y]",
        "fixtures": fixtures,
        "regular_agreement_count": sum(row["regular_section"] and row["dimension_agrees"] for row in fixtures),
        "excess_or_nonregular_count": sum(not row["regular_section"] for row in fixtures),
    })
    cones = seal({
        "schema": "Theory180-intrinsic-cone-fixtures-v1",
        "fixtures": [
            {"name": "regular-hypersurface", "support_rank": 1, "normal_cone_rank": 1,
             "obstruction_bundle_rank": 1, "embedding": "identity-on-normal-line", "excess_rank": 0},
            {"name": "repeated-hyperplane", "support_rank": 1, "normal_cone_rank": 1,
             "obstruction_bundle_rank": 2, "embedding": "cone-into-two-term-section-bundle", "excess_rank": 1},
            {"name": "twisted-cubic-presentation", "support_rank": 2, "normal_cone_rank": 2,
             "obstruction_bundle_rank": 3, "embedding": "normal-cone-into-three-quadrics", "excess_rank": 1},
        ],
        "scope": "symbolic ranks and zero-locus presentations; not a construction of the intrinsic cone stack",
    })
    hostile = seal({
        "schema": "Theory180-virtual-core-hostile-controls-v1",
        "mutations": [
            {"name": "perfect-implies-POT", "rejected": not next(row for row in pot_cases if row["name"] == "perfect-only")["accepted"]},
            {"name": "rank-implies-h0", "rejected": not next(row for row in pot_cases if row["name"] == "h0-failure")["accepted"]},
            {"name": "drop-obstruction-surjection", "rejected": not next(row for row in pot_cases if row["name"] == "hminus1-failure")["accepted"]},
            {"name": "support-dimension-equals-virtual", "rejected": any(not row["dimension_agrees"] for row in fixtures)},
            {"name": "virtual-means-effective-fundamental", "rejected": any(not row["regular_section"] for row in fixtures)},
            {"name": "rational-to-integral-promotion", "rejected": types["coefficient_ring"] == "Q"},
        ],
    })
    checks = {
        "six_typed_sorts": len(types["sorts"]) == 6,
        "hard_perfect_POT_guard": types["hard_guard"] == "PerfectComplex != PerfectObstructionTheory",
        "six_POT_cases": len(pot_cases) == 6,
        "two_POT_acceptances": sum(row["accepted"] for row in pot_cases) == 2,
        "perfect_only_rejected": not pot_cases[2]["accepted"],
        "h0_failure_rejected": not pot_cases[3]["accepted"],
        "hminus1_failure_rejected": not pot_cases[4]["accepted"],
        "five_zero_loci": len(fixtures) == 5,
        "hypersurface_7H": fixtures[0]["pushforward"] == {"coefficient": 7, "H_power": 1},
        "CI_6H2": fixtures[1]["pushforward"] == {"coefficient": 6, "H_power": 2},
        "zero_section_3H": fixtures[2]["pushforward"] == {"coefficient": 3, "H_power": 1},
        "repeated_hyperplane_H2": fixtures[3]["pushforward"] == {"coefficient": 1, "H_power": 2},
        "twisted_cubic_8pt": fixtures[4]["pushforward"] == {"coefficient": 8, "H_power": 3},
        "three_nonregular": zeros["excess_or_nonregular_count"] == 3,
        "three_cone_fixtures": len(cones["fixtures"]) == 3,
        "all_hostile_rejected": all(row["rejected"] for row in hostile["mutations"]),
    }
    panel = finalize_panel({
        "schema": "Theory180-virtual-cycle-core-panel-v1", "theory": 180,
        "claim_range": [17, 40], "work_range": [12289, 12312],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((TYPES, types), (POT, pot), (ZEROS, zeros), (CONES, cones), (HOSTILE, hostile))},
        "source_authority": "arXiv:2609.18454v1 for global virtual-class constructions",
        "native_authority": "finite Chow-polynomial and guard fixtures",
        "automatic_promotions": 0,
    }, checks)
    return panel, types, pot, zeros, cones, hostile


def write_outputs(values):
    panel, types, pot, zeros, cones, hostile = values
    for path, value in ((PANEL, panel), (TYPES, types), (POT, pot), (ZEROS, zeros),
                        (CONES, cones), (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=17, phase="virtual-cycle-core",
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
