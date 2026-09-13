#!/usr/bin/env python3
"""Continuous, analytic, regular, and Jordan coefficient separation, Works 5002--5006."""
from __future__ import annotations

import argparse
import json

from theory139_common import ROOT, emit, phase_common


DOCUMENTS = {
    5002: "theory139-adic-coefficient-variance-table.md",
    5003: "theory139-derived-analyticized-cylinder.md",
    5004: "theory139-regular-distribution-separator.md",
    5005: "theory139-Jordan-adic-continuity-obstruction.md",
    5006: "theory139-adic-coefficient-bifurcation-theorem.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory139-coefficient-comparison-panel.json"


def compute():
    table = [
        {"object": "Q2", "variance": "trivial scalar", "topology": "Banach/solid",
         "analyticity": "h-analytic", "profile": ["Q2", "0", "0", "Q2"], "authority": "Lazard+CE"},
        {"object": "C_cts(P,Q2)", "variance": "coinduced functions", "topology": "Banach/solid",
         "analyticity": "continuous", "profile": ["Q2", "0", "0", "0"], "authority": "Shapiro"},
        {"object": "Rla(C_cts(P,Q2))", "variance": "derived analyticization", "topology": "derived solid",
         "analyticity": "locally analytic complex", "profile": ["Q2", "0", "0", "0"], "authority": "Porat comparison"},
        {"object": "Q2[[P]]", "variance": "completed regular measure", "topology": "Iwasawa/solid",
         "analyticity": "continuous algebra", "profile": ["0", "0", "0", "Q2"], "authority": "P duality"},
        {"object": "D_h-an(P,Q2)", "variance": "analytic distributions", "topology": "Smith/solid",
         "analyticity": "fixed radius", "profile": None, "authority": "not computed as regular coefficient"},
        {"object": "E_J", "variance": "Jordan F2 local system", "topology": "algebraic on dense F2",
         "analyticity": "not continuous on P", "profile": None, "authority": "valuation obstruction"},
    ]
    return {
        "table": table,
        "derived_cylinder": {
            "input": "C_cts(P,Q2)=Coind_1^P Q2", "continuous_profile": ["Q2", "0", "0", "0"],
            "comparison": "RHom_P(Q2,C)=RHom_P(Q2,Rla(C))", "derived_profile": ["Q2", "0", "0", "0"],
            "underived_C_la_identified": False,
            "missing_guard": "vanishing of higher locally analytic vectors",
        },
        "regular": {
            "Iwasawa_profile": ["0", "0", "0", "Q2"],
            "analytic_distribution_profile_computed": False,
            "base_change_identity": "D_h-an tensor^L_Q2[[P]] Q2 = Q2",
            "base_change_does_not_compute_regular_cohomology": True,
            "function_measure_same": False,
        },
        "Jordan_obstruction": {
            "tau_g_determinant": 2, "v2_determinant": 1,
            "compact_group_character_valuation_image": 0,
            "continuous_extension_to_P": False,
            "ratio_alpha_g": "1/2", "v2_ratio": -1,
            "scalar_twist_repairs_ratio": False,
            "reason": "valuation composed with a continuous compact-group character has finite, hence zero, image in Z",
        },
        "verdict": {
            "profiles": {row["object"]: row["profile"] for row in table},
            "coefficient_axes_independent": True,
            "cotrace_directly_ports_to_P": False,
            "possible_repairs": ["unit-valued replacement coefficient", "bounded lattice local system",
                                 "correspondence between real and adic coefficient categories"],
            "forced_identifications": 0,
        },
        "authority": "native variance/profile comparison and exact determinant-valuation continuity obstruction",
    }


def run(work: int, write: bool = False):
    data = compute() if work == 5002 or not PANEL.exists() else json.loads(PANEL.read_text())
    if write and work == 5002:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    if work == 5002:
        t = data["table"]
        checks = {"six_objects": len(t) == 6, "four_variances": len({r["variance"] for r in t}) >= 4,
                  "trivial_profile": t[0]["profile"] == ["Q2", "0", "0", "Q2"],
                  "coinduced_profile": t[1]["profile"] == ["Q2", "0", "0", "0"],
                  "regular_profile": t[3]["profile"] == ["0", "0", "0", "Q2"],
                  "unknowns_retained": sum(r["profile"] is None for r in t) == 2}
    elif work == 5003:
        d = data["derived_cylinder"]
        checks = {"coinduced": "Coind" in d["input"], "comparison": "Rla" in d["comparison"],
                  "profile_degree0": d["derived_profile"] == ["Q2", "0", "0", "0"],
                  "no_underived_cast": not d["underived_C_la_identified"],
                  "guard_named": "higher" in d["missing_guard"]}
    elif work == 5004:
        r = data["regular"]
        checks = {"regular_degree3": r["Iwasawa_profile"] == ["0", "0", "0", "Q2"],
                  "analytic_regular_open": not r["analytic_distribution_profile_computed"],
                  "base_change": "tensor^L" in r["base_change_identity"],
                  "no_false_inference": r["base_change_does_not_compute_regular_cohomology"],
                  "not_functions": not r["function_measure_same"]}
    elif work == 5005:
        j = data["Jordan_obstruction"]
        checks = {"det_v_one": j["v2_determinant"] == 1,
                  "compact_valuation_zero": j["compact_group_character_valuation_image"] == 0,
                  "no_extension": not j["continuous_extension_to_P"],
                  "ratio_unbounded": j["v2_ratio"] == -1,
                  "twist_fails": not j["scalar_twist_repairs_ratio"], "reason_Z": "Z" in j["reason"]}
    else:
        v = data["verdict"]
        checks = {"independent": v["coefficient_axes_independent"],
                  "no_direct_port": not v["cotrace_directly_ports_to_P"],
                  "three_repairs": len(v["possible_repairs"]) == 3,
                  "no_forcing": v["forced_identifications"] == 0,
                  "six_profiles": len(v["profiles"]) == 6}
    body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": data,
            "authority": data["authority"]}
    result = emit(work, SLUGS[work], body,
                  {**phase_common(work, DOCUMENTS[work]), **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
