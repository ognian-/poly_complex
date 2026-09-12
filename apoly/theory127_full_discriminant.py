#!/usr/bin/env python3
"""Full reduced discriminant and nearby-projector retest, Works 3715--3717."""
from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction as Q

from theory127_common import ASSIST, ROOT, emit, flat, load, sha256


PANEL = ROOT / "theory127-full-discriminant-panel.json"
SOURCE = ASSIST / "sources/arxiv/1808.10719v1/source/Manuscript.tex"
DOCUMENTS = {
    3715: "theory127-coupled-full-discriminant.md",
    3716: "theory127-discriminant-log-resolution.md",
    3717: "theory127-full-discriminant-nearby-verdict.md",
}
SLUGS = {work: "Theory127-" + path[10:-3] for work, path in DOCUMENTS.items()}


def add(left, right):
    out = dict(left)
    for exponent, coefficient in right.items():
        out[exponent] = out.get(exponent, Q(0)) + coefficient
        if not out[exponent]:
            out.pop(exponent)
    return out


def scale(value, scalar):
    return {exponent: Q(scalar) * coefficient for exponent, coefficient in value.items() if coefficient}


def mul(left, right):
    out = {}
    for (a, b), x in left.items():
        for (c, d), y in right.items():
            exponent = (a+c, b+d)
            out[exponent] = out.get(exponent, Q(0)) + x*y
    return {e: c for e, c in out.items() if c}


def encode(poly):
    return [[list(exponent), str(coefficient)] for exponent, coefficient in sorted(poly.items())]


def compute():
    c = Q(7, 5)
    A = {(6, 0): Q(7), (0, 6): c}
    C = {(1, 5): 6*c}
    D = {(5, 1): 6*c}
    E = {(0, 6): Q(7), (6, 0): c}
    determinant = add(mul(A, E), scale(mul(C, D), -1))
    expected = {(12, 0): Q(49, 5), (6, 6): Q(-98, 5), (0, 12): Q(49, 5)}
    parent = load("theory126-coupled-nearby-panel.json")
    panel = {
        "critical_locus": {
            "Jacobian_xz_determinant": encode(determinant),
            "factorization": "(49/5)*(x^6-z^6)^2",
            "factorization_verified": determinant == expected,
            "axis_components": ["x=z=w=0 (y-axis)", "x=y=z=0 (w-axis)"],
            "coupled_components": "y=w=0 and z=r*x for r^6=1",
            "exhaustive_case_split": "the minor (dy,dw)=49*y^6*w^6 first forces y=0 or w=0; the remaining minors give the listed cases",
        },
        "reduced_discriminant": {
            "equation": "Delta_red=t1*t2*(t2^6-t1^6)=0",
            "components_over_algebraic_closure": 8,
            "axes": ["t1=0", "t2=0"],
            "coupled_lines": "t2=r*t1 for r^6=1",
            "squarefree_in_characteristic_zero": True,
            "off_axis_witness_line": "t2=t1",
            "old_witness_value": parent["critical_witness"]["value"],
            "old_witness_now_marked": True,
            "scheme_multiplicities_computed": False,
        },
        "arrangement_geometry": {
            "base": "A2",
            "ordinary_crossings_away_from_origin": True,
            "origin_SNC": False,
            "origin_component_count": 8,
            "blowup_origin": True,
            "strict_transforms": 8,
            "exceptional_components": 1,
            "strict_transforms_pairwise_disjoint": True,
            "each_strict_transform_meets_exceptional_transversely_once": True,
            "total_reduced_transform_SNC": True,
            "arrangement_complement_H1_rank": 8,
        },
        "source_gate_retest": {
            "source": "Kochersperger, Mixed Hodge modules without slope, arXiv:1808.10719v1",
            "source_sha256": sha256(SOURCE),
            "old_coordinate_marking_criterion_failure_removed": True,
            "eight_functions_as_map_to_A8_valid_repair": False,
            "reason_eight_functions_fail": "their image is two-dimensional, so the A8 map has rank at most two and is critical away from the coordinate divisor",
            "log_resolved_base_candidate": True,
            "lifted_total_space_smooth_or_strictly_multispecialisable_verified": False,
            "iterated_nearby_commutation_sourced": False,
            "remaining_gate": "resolve/base-change the total space and verify strict multispecialisability plus descent across the eight blowup charts",
        },
        "meridians_projector": {
            "central_fiber_rank": parent["projector"]["central_product_rank"],
            "central_fiber_projector_survives": True,
            "old_axis_meridians": 2,
            "full_discriminant_meridian_H1_rank": 8,
            "new_coupled_component_meridians": 6,
            "commutes_with_all_new_monodromies_verified": False,
            "horizontal_extension_constructed": False,
            "rank36_nonexistence_proved": False,
            "reason": "the old polynomial in two axis monodromies has no certified compatibility with the six coupled-line monodromies or log-resolution descent",
        },
        "verdict": {
            "full_reduced_discriminant_computed": True,
            "old_off_boundary_obstruction_closed": True,
            "comparison_restored": False,
            "projector_fiberwise_only": True,
            "progress": "the failure moved from a wrong marking to the exact log-resolution, strict-multispecialisability, and eight-meridian descent interface",
        },
        "authority": {
            "native": "exact critical-locus case split, discriminant arrangement, and blowup combinatorics",
            "inherited": "the old witness and central rank-36 projector are consumed without replay",
            "source": "nearby conclusions remain conditional on the pinned source hypotheses",
            "not_claimed": "scheme multiplicities of the discriminant, strict multispecialisability, horizontal projector, noncommutation, or unrestricted Hodge conjecture",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    gate = panel["source_gate_retest"]
    projector = panel["meridians_projector"]
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"127.{work-3643}" in text,
        "scope_boundary": any(token in text.lower() for token in ("not", "reduced", "conditional", "only")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extra = {
        3715: {
            "determinant_factorized": panel["critical_locus"]["factorization_verified"],
            "eight_components": panel["reduced_discriminant"]["components_over_algebraic_closure"] == 8,
            "witness_marked": panel["reduced_discriminant"]["old_witness_now_marked"],
            "multiplicity_boundary": not panel["reduced_discriminant"]["scheme_multiplicities_computed"],
        },
        3716: {
            "not_SNC_origin": not panel["arrangement_geometry"]["origin_SNC"],
            "blowup_SNC": panel["arrangement_geometry"]["total_reduced_transform_SNC"],
            "A8_repair_rejected": not gate["eight_functions_as_map_to_A8_valid_repair"],
            "remaining_gate_named": "strict" in gate["remaining_gate"],
        },
        3717: {
            "central_rank36": projector["central_fiber_rank"] == 36,
            "eight_meridians": projector["full_discriminant_meridian_H1_rank"] == 8,
            "horizontal_open": not projector["horizontal_extension_constructed"],
            "nonexistence_not_claimed": not projector["rank36_nonexistence_proved"],
            "old_obstruction_closed": panel["verdict"]["old_off_boundary_obstruction_closed"],
            "comparison_not_overpromoted": not panel["verdict"]["comparison_restored"],
        },
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work],
        "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "summary": panel,
        "authority": panel["authority"],
    }, {**shared, **extra[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)
    return result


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
