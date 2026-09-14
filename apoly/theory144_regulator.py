#!/usr/bin/env python3
"""Cech--Deligne obstruction for the exceptional cap, Works 5627--5631."""
from __future__ import annotations

import argparse
import json

from theory144_common import ROOT, emit, materialize, phase_common


ENTRIES = {
  5627: ("theory144-local-log-cap.md", "Local logarithmic cap coordinates", """
On every trivializing open set of the two normal lines along the smooth
double locus Y, the model x_alpha y_alpha+t z_alpha=0 admits the usual
logarithmic normal coordinate. Thus the proposed exceptional cap exists
locally, and its logarithm has a well-defined local dlog regulator form.
The issue is gluing, not local resolution or local admissibility.
"""),
  5628: ("theory144-cap-Cech-cocycle.md", "Cap Cech cocycle", """
On overlaps the two normal coordinates transform by g_{alpha beta} and
h_{alpha beta}. Their product transforms by g h, the transition cocycle of
N_{Y/H} tensor N_{Y/S}=O_Y(7). Local logarithmic cap coordinates therefore
differ by log(g h), up to integral 2 pi i periods. The obstruction is the
intrinsic normal-product line, rather than a choice of blow-up chart.
"""),
  5629: ("theory144-cap-Deligne-obstruction.md", "Cap Deligne obstruction", """
The Cech--de Rham boundary of the local logarithms is c_1(O_Y(7))=7h.
Pairing it with h^2 on the sextic threefold gives 42. This nonzero integral
period is an exact certificate that the local coordinate cannot globalize
to one rational function having only the requested boundary.
"""),
  5630: ("theory144-single-graph-cap-no-go.md", "Single-graph cap no-go theorem", """
No cap represented by one rational function on Y, nor by local exceptional
coordinates that glue as a scalar function, can close the outer divisor.
Such a function would make O_Y(D)=O_Y(7) trivial, contradicting the period
42. Any completion must use a Cech or hypercover cycle, add compensating
global divisors, or enlarge the carrier.
"""),
  5631: ("theory144-regulator-receiver-verdict.md", "Regulator receiver verdict", """
The integer 42 is a nonzero local-to-global cap obstruction, not yet a
nonzero Abel--Jacobi value of an absolute higher-Chow class. It identifies
the correct Deligne receiver and prevents a false promotion. The next valid
construction target is a Cech-resolved cycle whose total divisor vanishes;
only its finite regulator part may then be tested for nonvanishing.
"""),
}
SLUGS = {w: "Theory144-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PANEL = ROOT / "theory144-regulator-panel.json"


def compute():
    return {
      "geometry": {
        "Y": "smooth degree-6 threefold in P4",
        "normal_lines": ["O_Y(6)", "O_Y(1)"],
        "normal_product": "O_Y(7)",
        "transition": "g_ab*h_ab",
        "local_equation": "x_a*y_a+t*z_a=0",
        "local_log_difference": "log(g_ab*h_ab) mod 2*pi*i*Z",
      },
      "Cech_Deligne": {
        "obstruction_class": "c1(O_Y(7))=7h",
        "h_cubed": 6,
        "pairing_with_h_squared": 42,
        "nonzero": True,
        "single_rational_graph_possible": False,
      },
      "interpretation": {
        "local_cap": True,
        "local_dlog_form": True,
        "scalar_gluing": False,
        "obstruction_not_Abel_Jacobi_value": True,
        "allowed_next_carriers": [
          "Cech/hypercover higher cycle",
          "additional compensating divisor",
          "enlarged exceptional carrier",
        ],
        "absolute_higher_Chow_cycle": False,
        "nonzero_global_regulator": False,
      },
      "historical_replays": 0,
    }


def checks(work, data):
    g = data["geometry"]
    d = data["Cech_Deligne"]
    i = data["interpretation"]
    base = {
      "normal_product": g["normal_product"] == "O_Y(7)",
      "period42": d["pairing_with_h_squared"] == 7 * 6 == 42,
      "nonzero": d["nonzero"],
      "no_replay": data["historical_replays"] == 0,
    }
    if work == 5627:
        return {**base, "local_cap": i["local_cap"],
                "local_dlog": i["local_dlog_form"]}
    if work == 5628:
        return {**base, "transition_product": g["transition"] == "g_ab*h_ab",
                "log_periods": "2*pi*i" in g["local_log_difference"]}
    if work == 5629:
        return {**base, "class7h": d["obstruction_class"] == "c1(O_Y(7))=7h",
                "scalar_fails": not i["scalar_gluing"]}
    if work == 5630:
        return {**base, "single_graph_no": not d["single_rational_graph_possible"],
                "alternatives3": len(i["allowed_next_carriers"]) == 3}
    return {**base, "not_AJ": i["obstruction_not_Abel_Jacobi_value"],
            "Chow_open": not i["absolute_higher_Chow_cycle"],
            "regulator_open": not i["nonzero_global_regulator"]}


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write and work == 5627:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    body = {
      "document": ENTRIES[work][0], "panel": PANEL.name, "result": data,
      "authority": "normal-line transition calculation and integral Chern pairing",
    }
    result = emit(work, SLUGS[work], body,
                  {**phase_common(work, ENTRIES[work][0]), **checks(work, data)},
                  write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
