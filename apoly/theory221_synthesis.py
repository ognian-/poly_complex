#!/usr/bin/env python3
"""Theory221 synthesis and discovery-led successor frontier."""
from __future__ import annotations

import argparse
import json

from theory221_common import ROOT, finalize_panel, load, seal, write_json


def build(write=False):
    names = ("fuss-partition", "planar", "gram", "receiver", "tube-l2",
             "interfaces", "search", "benchmarks", "adjudication", "checkers", "discovery")
    artifacts = {name: load(f"theory221-{name}.json") for name in names}
    ranking = [
        {"rank": 1, "frontier": "Native Markov correction-or-impossibility theorem",
         "why": "The first 28 cap-adjoint defects are addressed and have uniform exponent -1, making a minimal correction search exact and falsifiable.",
         "guard": "A fitted weight is not a planar algebra until every generator relation and positivity condition is checked."},
        {"rank": 2, "frontier": "All-degree even-NC join and Gram factor theorem",
         "why": "Bounded closure and the discriminant-five factor suggest a structural Möbius/representation formula.",
         "guard": "Finite degree-five closure does not prove an all-degree semilattice theorem."},
        {"rank": 3, "frontier": "Shaded Fuss box-space and Bisch-Jones comparison",
         "why": "The native carrier now has enough operations to ask for an explicit trace-preserving comparison rather than a count match.",
         "guard": "Do not identify the receiver with the Bisch-Jones standard invariant without a full planar action."},
        {"rank": 4, "frontier": "Corrected planar bar complex and L2 torsion pilot",
         "why": "Rotation spectra and degreewise determinants are exact; a genuine d^2=0 differential is the isolated missing input.",
         "guard": "A list of reduced determinants is not L2 torsion."},
        {"rank": 5, "frontier": "Native symmetric envelope and tube comparison",
         "why": "The dihedral tube shadow supplies a hostile control and finite spectral target for a future genuine tube algebra.",
         "guard": "Finite action-groupoid completion is receiver-relative."},
        {"rank": 6, "frontier": "Benchmark-wall adapter foundry",
         "why": "The determinant wall and isotropy fold can test Hodge, Kahler, and discrete-Lie candidates without flattening their semantics.",
         "guard": "Controls and analogies do not discharge benchmark conjectures."},
    ]
    result = seal({
        "schema": "Theory221-native-Fuss-receiver-synthesis-v1",
        "parents": {name: row["digest"] for name, row in artifacts.items()},
        "aggregate_theorem": (
            "Full planar ternary trees are explicitly equivalent to even-block noncrossing partitions via "
            "2-Dyck profiles. The partition carrier supports rooted splice, dihedral, cap/cup, tensor, and "
            "bounded join operations. Its join-Gram forms are positive at x=4 through degree four and the "
            "degree-four determinant contains a new discriminant-five factor, but native cup/cap adjointness "
            "fails first in degree three. Thus a positive finite Fuss receiver and dihedral tube shadow are "
            "constructed while the standard invariant, symmetric envelope, and L2 torsion remain precisely obstructed."),
        "search_summary": {
            "typed_nodes": artifacts["search"]["typed_nodes"],
            "strict_total": artifacts["search"]["strict_total"],
            "one_axis_total": artifacts["search"]["one_axis_relaxed_total"],
            "two_axis_total": artifacts["search"]["two_axis_relaxed_total"],
            "fixed_point_depth": artifacts["search"]["live_recursive"]["fixed_point_depth"],
            "adjudicated_findings": len(artifacts["adjudication"]["findings"]),
        },
        "successor_ranking": ranking,
        "authority": "finite exact, formal, hostile, analogy, manual, and open claims remain distinct",
        "automatic_promotions": 0,
    })
    checks = {
        "eleven_parents": len(result["parents"]) == 11,
        "six_ranked_frontiers": [row["rank"] for row in ranking] == list(range(1, 7)),
        "all_guards_named": all(row["guard"] for row in ranking),
        "aggregate_separates_constructed_open": "remain precisely obstructed" in result["aggregate_theorem"],
        "forty_adjudications": result["search_summary"]["adjudicated_findings"] == 40,
        "search_fixed_point_recorded": result["search_summary"]["fixed_point_depth"] == 2,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory221-synthesis-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory221-synthesis.json", result)
        write_json(ROOT / "theory221-synthesis-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "search": result["search_summary"],
                      "next": result["successor_ranking"][0]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
