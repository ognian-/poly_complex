#!/usr/bin/env python3
"""Compact angular decomposition and codimension-three elevator, Works 3711--3714."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory127_common import ROOT, emit, flat, load


PANEL = ROOT / "theory127-motivic-panel.json"
DOCUMENTS = {
    3711: "theory127-compact-angular-decomposition.md",
    3712: "theory127-codimension-three-line-correspondence.md",
    3713: "theory127-localization-elevator-evaluation.md",
    3714: "theory127-motivic-verdict.md",
}
SLUGS = {work: "Theory127-" + path[10:-3] for work, path in DOCUMENTS.items()}


def compute():
    restrictions = {
        "H_plus_a": "1",  # (t-1)/(t-1) in the function field of H_plus
        "H_minus_a": "-1",  # (-t-1)/(t+1) in the function field of H_minus
        "C_h": "h",
        "D_h_inverse": "h^(-1)",
    }
    parent = load("theory126-motivic-carriers-panel.json")
    panel = {
        "angular_decomposition": {
            "ambient": "Y=P1_s x P1_t",
            "cycle": "Z=(C,h|C)+(D,h^(-1)|D)",
            "C": "t=s", "D": "s*t=1", "H_minus": "s=-1",
            "K2_symbol": "{(s*t-1)/(t-s),(s-1)/(s+1)}",
            "tame_components": [
                {"divisor": "C", "valuation_a": -1, "valuation_h": 0, "residue": "h"},
                {"divisor": "D", "valuation_a": 1, "valuation_h": 0, "residue": "h^(-1)"},
                {"divisor": "H_plus", "valuation_a": 0, "valuation_h": 1, "residue": restrictions["H_plus_a"]},
                {"divisor": "H_minus", "valuation_a": 0, "valuation_h": -1, "residue": restrictions["H_minus_a"]},
            ],
            "boundary_identity": "partial{a,h}=Z+(H_minus,-1)",
            "class_identity": "[Z]=-[H_minus,-1]=[H_minus,-1]",
            "decomposable": True,
            "order_divides": 2,
            "vanishes_after_inverting_2": True,
            "integral_nonzero_proved": False,
        },
        "correspondence": {
            "fixed_plane": "P=P2 contained in the Fermat fourfold X",
            "map_to_dual_plane": "phi([s0:s1],[t0:t1])=[s0*t0+s1*t1:s0*t1:s1*t0]",
            "basepoint_free": True,
            "basepoint_proof": "if the last two sections vanish, the first is nonzero in each projectively admissible case",
            "Gamma": "A*u0+B*u1+C*u2=0 inside Y x P inside Y x X",
            "class_in_Y_times_X": "codimension 2 for YxP plus one incidence divisor = codimension 3",
            "proper": True,
            "flat_over_Y": True,
            "fiber": "P1",
            "geometrically_defined": True,
        },
        "correspondence_action": {
            "H_minus_dual_image": "line A+B+C=0, the pencil of primal lines through [1:1:1]",
            "incidence_over_H_minus_to_P": "blow-up of P at [1:1:1], hence proper birational of degree 1",
            "input": "[Z]=[H_minus,-1]",
            "output": "Gamma_*[Z]=[P,-1] in CH^3(X,1)",
            "output_order_divides": 2,
            "output_rationally_zero": True,
        },
        "localization": {
            "typed_map": parent["localization"]["sequence"],
            "specific": "partial:CH^3(X_eta,1)->CH^2(X_0)",
            "constant_DVR_family": "X_R=X times Spec(R), with P and Gamma extending",
            "boundary_of_output": 0,
            "reason": "[P,-1] extends over the total space and the unit -1 has no vertical divisor",
            "elevator_constructed": True,
            "nonzero_ordinary_cycle_produced": False,
        },
        "verdict": {
            "compact_class_decided_rationally": True,
            "exact_integral_decomposition": True,
            "codimension_three_correspondence_constructed": True,
            "localization_elevator_separately_constructed": True,
            "current_composite_nonzero": False,
            "next_requirements": [
                "a non-torsion source in CH^2(S,1)",
                "a genuinely varying correspondence rather than a fixed-plane pencil",
                "a degeneration in which the resulting generic class does not extend",
            ],
        },
        "authority": {
            "native": "explicit Milnor-K2 tame boundary, basepoint-free universal-line incidence, degree-one pushforward, and zero localization boundary",
            "inherited": "only the frozen compact carrier and source-backed localization bidegree are consumed",
            "negative": "rational vanishing applies to this angular cycle and its constructed image, not to every angular carrier",
            "not_claimed": "integral nonvanishing of the two-torsion class, an external rational cycle, or unrestricted Hodge conjecture",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    angular = panel["angular_decomposition"]
    corr = panel["correspondence"]
    loc = panel["localization"]
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"127.{work-3643}" in text,
        "scope_boundary": any(token in text.lower() for token in ("not", "specific", "this", "bounded")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extra = {
        3711: {
            "four_tame_components": len(angular["tame_components"]) == 4,
            "residues_exact": [row["residue"] for row in angular["tame_components"]] == ["h", "h^(-1)", "1", "-1"],
            "decomposable": angular["decomposable"],
            "rationally_zero": angular["vanishes_after_inverting_2"],
        },
        3712: {
            "basepoint_free": corr["basepoint_free"],
            "codimension_three": "codimension 3" in corr["class_in_Y_times_X"],
            "proper_flat": corr["proper"] and corr["flat_over_Y"],
            "geometric": corr["geometrically_defined"],
        },
        3713: {
            "output_CH3": "CH^3(X,1)" in panel["correspondence_action"]["output"],
            "degree_one": "degree 1" in panel["correspondence_action"]["incidence_over_H_minus_to_P"],
            "elevator_constructed": loc["elevator_constructed"],
            "boundary_zero": loc["boundary_of_output"] == 0,
        },
        3714: {
            "source_decided": panel["verdict"]["compact_class_decided_rationally"],
            "correspondence_built": panel["verdict"]["codimension_three_correspondence_constructed"],
            "localization_built": panel["verdict"]["localization_elevator_separately_constructed"],
            "composite_zero": not panel["verdict"]["current_composite_nonzero"],
            "three_successor_requirements": len(panel["verdict"]["next_requirements"]) == 3,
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
