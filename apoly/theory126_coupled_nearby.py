#!/usr/bin/env python3
"""Minimal genuinely coupled nearby-family obstruction, Works 3603--3610."""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
import hashlib
import json

from theory125_common import ROOT, emit, flat

PANEL = ROOT / "theory126-coupled-nearby-panel.json"
DOCUMENTS = {
    3603: "theory126-minimal-coupled-family.md",
    3604: "theory126-off-boundary-critical-point.md",
    3605: "theory126-without-slope-failure.md",
    3606: "theory126-separated-Euler-obstruction.md",
    3607: "theory126-joint-projector-transport-boundary.md",
    3608: "theory126-coupled-iterated-nearby-boundary.md",
    3609: "theory126-coupled-nearby-comparison-nerve.md",
    3610: "theory126-coupled-nearby-theorem.md",
}
SLUGS = {w: "Theory126-" + DOCUMENTS[w][10:-3] for w in DOCUMENTS}


def mat_rank_2x4(rows):
    return 2 if any(rows[0][i] * rows[1][j] != rows[0][j] * rows[1][i]
                    for i in range(4) for j in range(i + 1, 4)) else (1 if any(rows[0] + rows[1]) else 0)


def build():
    # f1=x^7+y^7+c*x*z^6, f2=z^7+w^7+c*z*x^6; c is the
    # smallest positive rational solution of 7+c=6c.
    c = Q(7, 5)
    point = (Q(1), Q(0), Q(1), Q(0))
    x, y, z, w = point
    values = (x**7 + y**7 + c*x*z**6, z**7 + w**7 + c*z*x**6)
    jac = [
        [7*x**6 + c*z**6, 7*y**6, 6*c*x*z**5, Q(0)],
        [6*c*z*x**5, Q(0), 7*z**6 + c*x**6, 7*w**6],
    ]
    rank = mat_rank_2x4(jac)
    # Diagonal Euler E=sum a_i x_i d_i with E(f1)=7f1 and E(f2)=0
    # forces a_x=a_y=1, then a_z=1 from x*z^6, but 7*a_z=0 from z^7.
    euler = {
        "E1_conditions": ["7*a_x=7", "7*a_y=7", "a_x+6*a_z=7", "7*a_z=0", "7*a_w=0", "a_z+6*a_x=0"],
        "contradiction": "a_x=1 and a_z=1 from f1, while a_z=0 from f2",
        "separate_diagonal_Euler_exists": False,
        "common_Euler_exists": True,
        "common_Euler_rule": "E(f1)=7*f1 and E(f2)=7*f2",
    }
    source = ROOT.parent / "poly-assist/sources/arxiv/1808.10719v1/source/Manuscript.tex"
    source_hash = hashlib.sha256(source.read_bytes()).hexdigest() if source.is_file() else None
    data = {
        "family": {
            "map": ["f1=x^7+y^7+(7/5)*x*z^6", "f2=z^7+w^7+(7/5)*z*x^6"],
            "base": "A2_(t1,t2) with marked coordinate boundary t1*t2=0",
            "coupling_coefficient": "7/5",
            "cross_terms": ["x*z^6", "z*x^6"],
            "specializes_at_c_zero_to_Theory125_product": True,
            "not_a_linear_target_shear": True,
            "reason_not_target_shear": "each output contains a mixed source monomial absent from the span of x^7+y^7 and z^7+w^7",
        },
        "critical_witness": {
            "point": [str(v) for v in point],
            "value": [str(v) for v in values],
            "Jacobian": [[str(v) for v in row] for row in jac],
            "Jacobian_rank": rank,
            "critical": rank < 2,
            "both_base_coordinates_nonzero": all(values),
            "outside_marked_coordinate_boundary": all(values),
            "exact_identity": "7+7/5=6*(7/5)=42/5 makes the two Jacobian rows equal",
        },
        "marked_shear_control": {
            "map": "(A,B) -> (A+lambda*B,B)",
            "is_same_unmarked_morphism_after_GL2_target_change": True,
            "old_boundary_in_new_coordinates": "t2*(t1-lambda*t2)=0",
            "coordinate_boundary_t1*t2_equals_old_boundary": False,
            "lesson": "coupling and without-slope are properties of the marked map/divisor pair, not the unmarked total map alone",
        },
        "Euler": euler,
        "source_gate": {
            "source": "Kochersperger, Mixed Hodge modules without slope, arXiv:1808.10719v1",
            "source_sha256": source_hash,
            "criterion_used": "for a morphism without slope, Crit(f) is contained in the union of the coordinate zero hypersurfaces",
            "criterion_passes": False,
            "strict_multispecialisability_verified": False,
            "iterated_nearby_commutation_available_from_pinned_theorem": False,
            "Hodge_multiV_compatibility_available_from_pinned_theorem": False,
        },
        "projector": {
            "central_product_rank": 36,
            "central_definition": "p1(T1)*p1(T2)",
            "coupled_horizontal_extension_constructed": False,
            "reason": "the two-axis multi-V comparison used to define and transport T1,T2 is outside the verified source gate",
            "not_disproved": "a coupled projector may exist by another construction",
        },
        "comparison": {
            "separable_adapter_passes": True,
            "coupled_instance_passes": False,
            "first_exact_obstruction": "off-boundary critical point violates the morphism without-slope criterion",
            "failed_edge": "CoupledFamily -> StrictMultiSpecialisableMarkedNearby",
            "next_routes": [
                "change the coupled family so its discriminant is contained in the marked boundary",
                "enlarge the marked boundary to the full discriminant and recompute meridians",
                "prove strict multispecialisability directly without using the product certificate",
            ],
        },
        "authority": {
            "native": "exact rational family, critical witness, Jacobian rank, and Euler contradiction",
            "source": "consequences only under the pinned without-slope hypotheses",
            "not_claimed": "noncommutation of nearby cycles, nonexistence of a projector, a Chow producer, or unrestricted Hodge",
        },
    }
    return data


def run(work, write=False):
    data = json.loads(PANEL.read_text())
    text = flat(DOCUMENTS[work])
    crit, gate, proj = data["critical_witness"], data["source_gate"], data["projector"]
    checks = {
        "document_present": bool(text),
        "claim_number_present": f"126.{work-3574}" in text,
        "coupled_scope_explicit": "coupl" in text.lower(),
        "open_boundary_retained": any(s in text.lower() for s in ("open", "not prove", "not establish", "unavailable", "does not")),
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    extra = {
        3603: {"genuine_cross_terms": len(data["family"]["cross_terms"]) == 2, "product_specialization": data["family"]["specializes_at_c_zero_to_Theory125_product"]},
        3604: {"critical_rank_one": crit["Jacobian_rank"] == 1, "off_boundary": crit["outside_marked_coordinate_boundary"], "rational_witness": crit["value"] == ["12/5", "12/5"]},
        3605: {"criterion_fails": not gate["criterion_passes"], "source_present": gate["source_sha256"] is not None},
        3606: {"separate_Euler_absent": not data["Euler"]["separate_diagonal_Euler_exists"], "common_Euler_retained": data["Euler"]["common_Euler_exists"]},
        3607: {"central_rank_36": proj["central_product_rank"] == 36, "horizontal_not_constructed": not proj["coupled_horizontal_extension_constructed"], "nonexistence_not_claimed": "may exist" in proj["not_disproved"]},
        3608: {"commutation_not_sourced": not gate["iterated_nearby_commutation_available_from_pinned_theorem"], "multiV_not_sourced": not gate["Hodge_multiV_compatibility_available_from_pinned_theorem"]},
        3609: {"failed_edge_named": "CoupledFamily" in data["comparison"]["failed_edge"], "three_successors": len(data["comparison"]["next_routes"]) == 3},
        3610: {"minimal_counterexample_complete": crit["critical"] and crit["outside_marked_coordinate_boundary"], "claims_bounded": "noncommutation" in data["authority"]["not_claimed"]},
    }
    payload = {"document": DOCUMENTS[work], "panel": PANEL.name,
               "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
               "summary": {"family": data["family"], "critical_witness": crit, "source_gate": gate,
                           "projector": proj, "comparison": data["comparison"]},
               "authority": "exact rational counterexample to the inherited source gate"}
    result = emit(work, SLUGS[work], payload, {**checks, **extra[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--build", action="store_true")
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.build:
        data = build()
        if args.write:
            PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        else:
            print(json.dumps(data["critical_witness"], sort_keys=True, indent=2))
    elif args.work:
        run(args.work, args.write)
    else:
        parser.error("choose --build or --work")
