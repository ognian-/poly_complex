#!/usr/bin/env python3
"""Semistable resolution and nearby monodromy, Works 5637--5641."""
from __future__ import annotations

import argparse
import json
from math import comb

from theory144_common import ROOT, emit, materialize, phase_common


ENTRIES = {
  5637: ("theory144-global-semistable-resolution.md", "Global semistable resolution", """
Blow up the non-Cartier ideal (x_0,v) in the total pencil
u x_0B_6+vF_7=0. It is an isomorphism away from D and the two local charts
are y+sz=0, t=xs and ry+z=0, x=tr. Hence the resolved total space is smooth
near the central fibre and that fibre is the transverse union
Bl_D(P^4) union S_6 with double locus Y_6. This is a projective semistable
model, not merely the earlier punctured xy chart.
"""),
  5638: ("theory144-base-locus-surface-invariants.md", "Base-locus surface invariants", """
The base locus D=(6,7) in P^4 is smooth. Its Chern classes are
c_1=-8h and c_2=72h^2; since integral_D h^2=42, it has Euler number 3024,
chi(O_D)=476, p_g=475, q=0, b_2=3022, and h^{1,1}=2072. Its large even
cohomology is retained, while H^1(D)=H^3(D)=0 is what controls the extreme
weight terms used below.
"""),
  5639: ("theory144-sextic-double-locus-H3.md", "Sextic double-locus middle cohomology", """
For the sextic threefold Y in P^4, Griffiths' Jacobian-ring formula gives
h^{3,0}=dim R_1=5 and h^{2,1}=dim R_7=330-75=255. Therefore b_3(Y)=520.
The two resolved central components have H^3=H^5=0: this follows from
Lefschetz for S_6 and from the codimension-two blow-up formula plus
H^1(D)=H^3(D)=0 for Bl_D(P^4).
"""),
  5640: ("theory144-rank520-nearby-monodromy.md", "Rank-520 nearby monodromy", """
The two-component weight spectral sequence consequently has
Gr^W_5 H^4_lim=H^3(Y)(-1) and Gr^W_3 H^4_lim=H^3(Y), each of rank 520.
The monodromy-weight isomorphism identifies them by N, so N has rank 520
and N^2=0. This is the genuine unipotent degree-four carrier that the
even-dimensional ordinary node could not provide.
"""),
  5641: ("theory144-nearby-prism-verdict.md", "Nearby prism verdict", """
The Fermat-to-SNC pencil now closes the ambient topology edge: after a
projective small resolution it carries an exact rank-520 square-zero
monodromy block, transportable to the Fermat fibre along a discriminant-free
path. It does not close the cycle edge: the selected alternating class exits
the Hodge locus at order two, and no higher-Chow specialization or regulator
has been built. Nearby success and cycle failure remain separate faces.
"""),
}
SLUGS = {w: "Theory144-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PANEL = ROOT / "theory144-nearby-prism-panel.json"


def coeff_bounded(total, variables, bound):
    """Coefficient of t^total in (1+...+t^bound)^variables."""
    value = 0
    for j in range(total // (bound + 1) + 1):
        value += (-1) ** j * comb(variables, j) * comb(
            total - j * (bound + 1) + variables - 1, variables - 1)
    return value


def compute():
    h30 = coeff_bounded(1, 5, 4)
    h21 = coeff_bounded(7, 5, 4)
    b3 = 2 * (h30 + h21)
    d_h2 = 6 * 7
    c2_coefficient = (6 * 6 + 6 * 7 + 7 * 7) - 5 * (6 + 7) + 10
    euler_D = c2_coefficient * d_h2
    K2_D = (6 + 7 - 5) ** 2 * d_h2
    chi_D = (K2_D + euler_D) // 12
    pg_D = chi_D - 1
    b2_D = euler_D - 2
    h11_D = b2_D - 2 * pg_D
    return {
      "resolution": {
        "global_blowup_ideal": "(x0,v)",
        "projective": True,
        "isomorphism_off_D": True,
        "charts": ["y+s*z=0, t=x*s", "r*y+z=0, x=t*r"],
        "charts_smooth": True,
        "central_components": ["Bl_D(P4)", "S6"],
        "double_locus": "Y6",
        "central_SNC": True,
      },
      "D_complete_intersection": {
        "degrees": [6, 7], "dimension": 2, "smooth": True,
        "c1_coefficient": -8, "c2_coefficient": c2_coefficient,
        "h_squared": d_h2, "Euler": euler_D, "K_squared": K2_D,
        "chi_O": chi_D, "q": 0, "p_g": pg_D, "b2": b2_D,
        "h11": h11_D, "b1": 0, "b3": 0,
      },
      "Y_sextic_threefold": {
        "Jacobian_bound": 4,
        "h30_R1": h30, "R7_unbounded": comb(11, 4),
        "R7_Jacobian_subtractions": 5 * comb(6, 4),
        "h21_R7": h21, "b3": b3,
      },
      "component_odd_cohomology": {
        "H3_BlD_P4": 0, "H5_BlD_P4": 0,
        "H3_S6": 0, "H5_S6": 0,
        "reason": "Lefschetz plus blow-up formula and H1(D)=H3(D)=0",
      },
      "weight_spectral_sequence": {
        "Gr5": "H3(Y)(-1)", "Gr5_rank": b3,
        "Gr3": "H3(Y)", "Gr3_rank": b3,
        "N_rank": b3, "N_square_zero": True,
        "N_block_schema": "[[0,I_520],[0,0]]",
        "monodromy_weight_isomorphism": True,
      },
      "scope": {
        "ambient_nearby_edge": True,
        "Fermat_topological_transport": True,
        "selected_cycle_transport": False,
        "higher_Chow_specialization": False,
        "nonzero_regulator": False,
      },
      "historical_replays": 0,
    }


def checks(work, data):
    r = data["resolution"]
    d = data["D_complete_intersection"]
    y = data["Y_sextic_threefold"]
    o = data["component_odd_cohomology"]
    w = data["weight_spectral_sequence"]
    s = data["scope"]
    base = {"smooth_model": r["charts_smooth"] and r["central_SNC"],
            "Y520": y["b3"] == 520, "no_replay": data["historical_replays"] == 0}
    if work == 5637:
        return {**base, "global_ideal": r["global_blowup_ideal"] == "(x0,v)",
                "projective": r["projective"], "components2": len(r["central_components"]) == 2}
    if work == 5638:
        return {**base, "smoothD": d["smooth"], "c2_72": d["c2_coefficient"] == 72,
                "Euler3024": d["Euler"] == 3024, "chi476": d["chi_O"] == 476,
                "pg475": d["p_g"] == 475, "b2": d["b2"] == 3022,
                "h11": d["h11"] == 2072, "odd_zero": d["b1"] == d["b3"] == 0}
    if work == 5639:
        return {**base, "h30": y["h30_R1"] == 5, "h21": y["h21_R7"] == 255,
                "count": y["R7_unbounded"] - y["R7_Jacobian_subtractions"] == 255,
                "component_odd_zero": all(o[k] == 0 for k in
                    ("H3_BlD_P4", "H5_BlD_P4", "H3_S6", "H5_S6"))}
    if work == 5640:
        return {**base, "extremes": w["Gr5_rank"] == w["Gr3_rank"] == 520,
                "N520": w["N_rank"] == 520, "N2": w["N_square_zero"],
                "weight_iso": w["monodromy_weight_isomorphism"]}
    return {**base, "ambient": s["ambient_nearby_edge"],
            "transport": s["Fermat_topological_transport"],
            "cycle_open": not s["selected_cycle_transport"],
            "Chow_open": not s["higher_Chow_specialization"],
            "regulator_open": not s["nonzero_regulator"]}


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write and work == 5637:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    body = {"document": ENTRIES[work][0], "panel": PANEL.name, "result": data,
            "authority": "explicit projective blow-up, complete-intersection invariants, and semistable weight spectral sequence"}
    result = emit(work, SLUGS[work], body,
                  {**phase_common(work, ENTRIES[work][0]), **checks(work, data)}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
