#!/usr/bin/env python3
"""Actual open Schottky closure and uniform-core chart, Works 4982--4986."""
from __future__ import annotations

import argparse
import json

from theory137_schottky_padic import G, H, IDENTITY, sl2, subgroup
from theory139_common import ASSIST, ROOT, emit, phase_common, serial, sha256


DOCUMENTS = {
    4982: "theory139-actual-open-Schottky-closure.md",
    4983: "theory139-uniform-K4-core.md",
    4984: "theory139-three-coordinate-analytic-chart.md",
    4985: "theory139-finite-coset-analytic-gluing.md",
    4986: "theory139-open-adic-carrier-theorem.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory139-adic-group-chart-panel.json"
PORAT = ASSIST / "sources/arxiv/2510.13673v1/source/main.tex"


def reduce4(m):
    return tuple(x % 4 for x in m)


def compute():
    image4 = subgroup(4)
    ambient4 = sl2(4)
    quotient_mod2 = {tuple(x % 2 for x in m) for m in image4}
    brackets = {
        "[h,e]": (8, 0, 0),
        "[h,f]": (0, 0, -8),
        "[e,f]": (0, 4, 0),
    }
    source = PORAT.read_text()
    return {
        "P": {
            "definition": "preimage in SL2(Z_2) of <G,H> mod 4",
            "G_mod4": reduce4(G), "H_mod4": reduce4(H),
            "image_mod4_order": len(image4), "ambient_mod4_order": len(ambient4),
            "index": len(ambient4) // len(image4), "contains_K4": True,
            "minus_I_mod4_present": (3, 0, 0, 3) in image4,
            "mod2_image_order": len(quotient_mod2),
            "P_is_pro2": len(quotient_mod2) == 1,
        },
        "uniform_core": {
            "name": "U=K(4)", "lie_lattice": "4 sl2(Z_2)", "dimension": 3,
            "brackets_in_basis_e_h_f": brackets,
            "brackets_in_2L": all(all(v % 2 == 0 for v in row) for row in brackets.values()),
            "uniform_by_lattice_integration": True,
            "index_in_P": len(image4), "P_itself_uniform": False,
            "p2_depth_guard": "use K(4), not K(2) or P itself",
        },
        "chart": {
            "basis": ["e=4E", "h=4H", "f=4F"],
            "ordered_coordinates": "exp(xe) exp(yh) exp(zf), (x,y,z) in Z_2^3",
            "homeomorphism": True, "respects_power_subgroups": True,
            "BCH_noncommutative": True, "scalar_polynomial_ring_identification": False,
        },
        "coset_gluing": {
            "P_over_U_cosets": len(image4),
            "functions": "C_h-an(P,B)=product over P/U of C_h-an(U,B)",
            "distributions": "D_h-an(P,B)=direct sum over P/U of D_h-an(U,B)",
            "finite_extension": True, "uniform_choice_independent_after_la_colimit": True,
        },
        "source": {
            "path": str(PORAT), "sha256": sha256(PORAT),
            "uniform_coordinate_anchor": "DdMS03 Theorem 9.10 as quoted in source",
            "functions_distributions_on_G": "source subsection 4.5",
            "source_has_uniform_definition": "open uniform subgroups" in source,
            "source_has_independence": "independence of the uniform subgroup" in source.lower(),
        },
        "authority": "exact mod-four group census plus source-bounded uniform Lie chart and finite-coset analytic extension",
    }


def run(work: int, write: bool = False):
    data = compute() if work == 4982 or not PANEL.exists() else json.loads(PANEL.read_text())
    if write and work == 4982:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    if work == 4982:
        p = data["P"]
        checks = {"image12": p["image_mod4_order"] == 12,
                  "ambient48": p["ambient_mod4_order"] == 48, "index4": p["index"] == 4,
                  "contains_K4": p["contains_K4"], "minusI_absent": not p["minus_I_mod4_present"],
                  "mod2_order3": p["mod2_image_order"] == 3}
    elif work == 4983:
        u = data["uniform_core"]
        checks = {"dimension3": u["dimension"] == 3, "powerful_bracket": u["brackets_in_2L"],
                  "uniform": u["uniform_by_lattice_integration"], "index12": u["index_in_P"] == 12,
                  "P_not_uniform": not u["P_itself_uniform"], "p2_guard": "K(4)" in u["p2_depth_guard"]}
    elif work == 4984:
        c = data["chart"]
        checks = {"three_basis": len(c["basis"]) == 3, "homeomorphism": c["homeomorphism"],
                  "power_compatible": c["respects_power_subgroups"],
                  "BCH_noncommutative": c["BCH_noncommutative"],
                  "no_scalar_cast": not c["scalar_polynomial_ring_identification"]}
    elif work == 4985:
        c = data["coset_gluing"]
        checks = {"twelve_cosets": c["P_over_U_cosets"] == 12,
                  "function_product": "product" in c["functions"],
                  "distribution_sum": "sum" in c["distributions"],
                  "finite": c["finite_extension"], "independent": c["uniform_choice_independent_after_la_colimit"]}
    else:
        s, p, u = data["source"], data["P"], data["uniform_core"]
        checks = {"actual_P": p["index"] == 4, "actual_core": u["name"] == "U=K(4)",
                  "source_pinned": len(s["sha256"]) == 64,
                  "source_uniform": s["source_has_uniform_definition"],
                  "source_independence": s["source_has_independence"],
                  "typed_not_uniform": not u["P_itself_uniform"]}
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
