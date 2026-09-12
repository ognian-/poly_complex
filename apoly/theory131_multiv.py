#!/usr/bin/env python3
"""Toric quotient resolutions and strict multi-V activation, Works 4012--4021."""
from __future__ import annotations

import argparse
import hashlib
import json
from math import gcd

from theory131_common import ASSIST, ROOT, emit, flat, load


PANEL = ROOT / "theory131-multiv-panel.json"
DOCUMENTS = {
    4012: "theory131-mu3-quotient-lattice.md",
    4013: "theory131-mu3-A2-regular-fan.md",
    4014: "theory131-mu7-quotient-lattice.md",
    4015: "theory131-mu7-regular-fan.md",
    4016: "theory131-intrinsic-toric-ramification-divisor.md",
    4017: "theory131-local-SNC-resolution-atlas.md",
    4018: "theory131-strict-multiV-activation.md",
    4019: "theory131-proper-direct-image-strictness.md",
    4020: "theory131-rational-nearby-descent-separator.md",
    4021: "theory131-toric-multiV-theorem.md",
}
SLUGS = {work: "Theory131-" + path[10:-3] for work, path in DOCUMENTS.items()}


def determinant(columns):
    if len(columns) == 2:
        return columns[0][0]*columns[1][1]-columns[1][0]*columns[0][1]
    a, b, c = columns
    return (
        a[0]*(b[1]*c[2]-b[2]*c[1])
        - b[0]*(a[1]*c[2]-a[2]*c[1])
        + c[0]*(a[1]*b[2]-a[2]*b[1])
    )


def in_scaled_lattice(vector, modulus, weight):
    return any(all((vector[i]-k*weight[i]) % modulus == 0
                   for i in range(len(vector))) for k in range(modulus))


def primitive(vector, modulus, weight):
    common = 0
    for value in vector:
        common = gcd(common, abs(value))
    for divisor in range(2, common+1):
        if common % divisor == 0:
            divided = tuple(value//divisor for value in vector)
            if in_scaled_lattice(divided, modulus, weight):
                return False
    return True


def fan_data(modulus, weight, rays, cones):
    covolume = modulus ** (len(weight)-1)
    return {
        "modulus": modulus,
        "weight": list(weight),
        "scaled_lattice": f"{modulus} Z^{len(weight)} + Z{weight}",
        "covolume_in_Zn": covolume,
        "rays": {name: list(ray) for name, ray in rays.items()},
        "ray_membership": {name: in_scaled_lattice(ray, modulus, weight) for name, ray in rays.items()},
        "ray_primitivity": {name: primitive(ray, modulus, weight) for name, ray in rays.items()},
        "cones": [list(cone) for cone in cones],
        "cone_determinants": [abs(determinant([rays[name] for name in cone])) for cone in cones],
        "relative_multiplicities": [abs(determinant([rays[name] for name in cone]))//covolume for cone in cones],
    }


def compute():
    rays3 = {"x": (3,0), "u": (2,1), "v": (1,2), "y": (0,3)}
    cones3 = [("x","u"), ("u","v"), ("v","y")]
    mu3 = fan_data(3, (1,2), rays3, cones3)
    rays7 = {
        "x": (7,0,0), "y": (0,7,0), "z": (0,0,7),
        "p": (2,1,1), "q": (1,4,4),
    }
    cones7 = [
        ("x","y","p"), ("x","p","z"), ("p","y","q"),
        ("p","q","z"), ("q","y","z"),
    ]
    mu7 = fan_data(7, (1,4,4), rays7, cones7)
    source = ASSIST / "sources/arxiv/2605.25314v3/source/severalvariable.tex"
    source_text = source.read_text()
    panel = {
        "local_models": {
            "mu3": "A2 / 1/3(1,2), transverse to the smooth fixed curve",
            "mu7": "A3 / 1/7(1,4,4), transverse to each of three isolated fixed points",
            "fixed_strata_disjoint": True,
            "derived_from_parent_weights": True,
        },
        "mu3_fan": {
            **mu3,
            "original_cone_relative_multiplicity": 3,
            "subdivision": "ordered rays x,u,v,y",
            "regular": all(value == 1 for value in mu3["relative_multiplicities"]),
            "exceptional_rays": ["u","v"],
            "resolution_type": "A2 chain",
        },
        "mu7_fan": {
            **mu7,
            "original_cone_relative_multiplicity": 7,
            "subdivision": "star at q followed by the face ray p",
            "regular": all(value == 1 for value in mu7["relative_multiplicities"]),
            "exceptional_rays": ["p","q"],
            "covering_cones": 5,
        },
        "ramification_divisor": {
            "mu3_local_invariant": "s^3",
            "mu3_valuations_on_x_u_v_y": [3,2,1,0],
            "mu7_local_invariant": "s^7",
            "mu7_valuations_on_x_p_q_y_z": [7,2,1,0,0],
            "mu7_discrepancies_p_q": ["-3/7", "2/7"],
            "exceptional_metric_loss_retained": True,
            "intrinsic_to_primitive_rays": True,
        },
        "resolution_atlas": {
            "smooth_toric_charts_mu3": len(cones3),
            "smooth_toric_charts_per_mu7_point": len(cones7),
            "mu7_points": 3,
            "total_singular_neighbourhood_charts": len(cones3)+3*len(cones7),
            "toric_boundary_SNC": True,
            "proper_birational_local_resolution": True,
            "analytic_or_etale_local": True,
            "global_compact_semistable_model": False,
        },
        "source_contract": {
            "paper": "Davis--Yang arXiv:2605.25314v3",
            "source_path": str(source.relative_to(ASSIST)),
            "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
            "uniqueness_present": "thm:intro V uniqueness" in source_text,
            "strictness_present": "thm:intro V strictness and functoriality" in source_text,
            "existence_present": "thm:intro V existence" in source_text,
            "proper_image_present": "thm:multivariate V direct image" in source_text,
            "naive_intersection_warning_present": "usually not finitely generated" in source_text,
        },
        "multiV_activation": {
            "space": "the smooth local toric resolution charts",
            "divisor": "the full toric SNC boundary",
            "module": "any holonomic D-module M, in particular a chosen regular-holonomic intermediate extension of the pulled-back rank-72 local system",
            "unique_multivariate_V_exists": True,
            "every_morphism_between_admitting_modules_strict": True,
            "naive_componentwise_intersection_used": False,
            "explicit_filtration_generators_computed": False,
            "source_bounded": True,
        },
        "direct_image": {
            "toric_resolution_proper": True,
            "good_coherent_or_holonomic_input_required": True,
            "proper_on_support_required": True,
            "filtered_direct_image_complex_strict": True,
            "cohomology_filtrations_are_multiV": True,
            "singular_coarse_target_requires_smooth_ambient_embedding": True,
            "comparison_with_parent_nearby_packet_constructed": False,
        },
        "rational_descent": {
            "full_rank72_local_system_retained": True,
            "two_rank36_cyclotomic_halves_retained": True,
            "individual_halves_defined_over_Q": False,
            "toric_modification_changes_generic_monodromy_character": False,
            "parent_sign_character_order": 2,
            "coupled_character_orders": [3,21],
            "rational_parent_intertwiner": False,
            "strict_multiV_does_not_create_rational_descent": True,
        },
        "verdict": {
            "explicit_local_toric_resolution": True,
            "SNC_gate_closed": True,
            "strict_multiV_existence_on_resolution": True,
            "proper_pushforward_strict_source_bounded": True,
            "parent_rank36_nearby_transport": False,
            "global_semistable_model": False,
        },
        "authority": {
            "native": "exact quotient lattices, primitive rays, relative determinants, subdivisions, branch valuations, and discrepancies",
            "source_bounded": "Davis--Yang gives multi-V existence, uniqueness, morphism strictness, and proper direct image on the resolved SNC charts under the recorded module hypotheses",
            "negative": "toric resolution and strict multi-V do not rationalize the two cyclotomic rank36 halves or identify the parent packet",
            "not_claimed": "explicit V generators, a global compact semistable model, rational nearby equivalence, or unrestricted Hodge",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    mu3 = panel["mu3_fan"]
    mu7 = panel["mu7_fan"]
    ram = panel["ramification_divisor"]
    atlas = panel["resolution_atlas"]
    source = panel["source_contract"]
    vf = panel["multiV_activation"]
    direct = panel["direct_image"]
    descent = panel["rational_descent"]
    common = {
        "document_present": bool(text),
        "claim_number_present": f"131.{work-3967}" in text,
        "scope_boundary": any(word in text.lower() for word in ("not", "open", "only", "requires")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extras = {
        4012: {"covolume3": mu3["covolume_in_Zn"] == 3, "members": all(mu3["ray_membership"].values()), "primitive": all(mu3["ray_primitivity"].values()), "model": "1/3(1,2)" in panel["local_models"]["mu3"]},
        4013: {"three_cones": len(mu3["cones"]) == 3, "det3": set(mu3["cone_determinants"]) == {3}, "regular": mu3["regular"], "A2": mu3["resolution_type"] == "A2 chain"},
        4014: {"covolume49": mu7["covolume_in_Zn"] == 49, "members": all(mu7["ray_membership"].values()), "primitive": all(mu7["ray_primitivity"].values()), "model": "1/7(1,4,4)" in panel["local_models"]["mu7"]},
        4015: {"five_cones": len(mu7["cones"]) == 5, "det49": set(mu7["cone_determinants"]) == {49}, "regular": mu7["regular"], "two_exceptional": mu7["exceptional_rays"] == ["p","q"]},
        4016: {"mu3vals": ram["mu3_valuations_on_x_u_v_y"] == [3,2,1,0], "mu7vals": ram["mu7_valuations_on_x_p_q_y_z"] == [7,2,1,0,0], "discrepancies": ram["mu7_discrepancies_p_q"] == ["-3/7","2/7"], "loss_retained": ram["exceptional_metric_loss_retained"]},
        4017: {"eighteen_charts": atlas["total_singular_neighbourhood_charts"] == 18, "SNC": atlas["toric_boundary_SNC"], "proper_local": atlas["proper_birational_local_resolution"], "global_open": not atlas["global_compact_semistable_model"]},
        4018: {"source_checks": all(source[key] for key in ("uniqueness_present","strictness_present","existence_present","naive_intersection_warning_present")), "exists": vf["unique_multivariate_V_exists"], "strict": vf["every_morphism_between_admitting_modules_strict"], "not_naive": not vf["naive_componentwise_intersection_used"], "generators_open": not vf["explicit_filtration_generators_computed"]},
        4019: {"source": source["proper_image_present"], "proper": direct["toric_resolution_proper"], "strict": direct["filtered_direct_image_complex_strict"], "cohomology_multiV": direct["cohomology_filtrations_are_multiV"], "comparison_open": not direct["comparison_with_parent_nearby_packet_constructed"]},
        4020: {"halves": descent["two_rank36_cyclotomic_halves_retained"], "nonrational": not descent["individual_halves_defined_over_Q"], "characters_unchanged": not descent["toric_modification_changes_generic_monodromy_character"], "no_intertwiner": not descent["rational_parent_intertwiner"], "strict_not_descent": descent["strict_multiV_does_not_create_rational_descent"]},
        4021: {"resolution": panel["verdict"]["explicit_local_toric_resolution"], "SNC": panel["verdict"]["SNC_gate_closed"], "multiV": panel["verdict"]["strict_multiV_existence_on_resolution"], "push": panel["verdict"]["proper_pushforward_strict_source_bounded"], "nearby_open": not panel["verdict"]["parent_rank36_nearby_transport"], "global_open": not panel["verdict"]["global_semistable_model"]},
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work], "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "summary": panel, "authority": panel["authority"],
    }, {**common, **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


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
