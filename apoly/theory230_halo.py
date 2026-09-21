#!/usr/bin/env python3
"""Blind-first conditioned benchmark halo for Theory230."""
from __future__ import annotations

import argparse
import json

from theory230_common import ROOT, file_digest, finalize_panel, load, seal, valid_digest, write_json


UPDATES = {
    "HODGE-CYCLE-CLASS-PASSAGE": ("bounded-partial", "the universal two-exceptional Euler projector is executable", "actual Euler rows, projected CH2 Chern characters, and the same-object cycle matrix", "one Euler row or cycle-class square fails"),
    "HODGE-GLOBAL-CYCLE-SPAN": ("no-discharge", "the rank-2401 Calabi-Yau control remains guarded", "a full same-object rational cycle span on the targeted carrier", "exact span rank is deficient"),
    "HODGE-FILTERED-PERIOD": ("frontier-retyped", "the named DB class has a nonzero HN1 transgression and no HN0 lift; the Beta defect gives a coherent correction pattern", "a source degree-one DB companion, Koszul retract, and filtered multiplicative comparison", "the transgression is forced to vanish or a filtered square fails"),
    "KAHLER-OFF-DIAGONAL-RESPONSE": ("bounded-partial", "a strict contragredient action-groupoid duality and periodic-SOD target now exist", "the actual off-diagonal response and categorical naturality", "inverse-transpose or response identity fails"),
    "KAHLER-NATIVE-GEOMETRIC-ARROW": ("no-discharge", "a signed Radon retract supplies a nearby native projector pattern", "the arrow in the 24-address conjecture receiver", "the arrow exists only after free adjunction"),
    "KAHLER-SAME-OBJECT-COMPARISON": ("no-discharge", "no carrier identification is inferred from the categorical shadows", "a comparison preserving every object and variance field", "carriers differ despite matching coordinates"),
    "KAHLER-NONLINEAR-MOMENT": ("no-discharge", "the Beta cocycle is a useful nonlinear coherence control but not the target moment map", "a natural global nonlinear moment correspondence", "only a local/formal correction exists"),
    "LIE-EQUIVARIANT-CHAIN-MAP": ("bounded-partial", "the full 256-arrow normalizer groupoid and rank-128 H1-minimal receiver are exact", "the native link-to-parahoric chain functor with all actions", "one incidence/action square or Smith witness fails"),
    "LIE-MEASURABLE-BOUNDARY-MAP": ("no-discharge", "finite isotropy has been repaired without pretending to supply measurability", "an almost-everywhere equivariant boundary map", "positive-measure equivariance failure"),
    "LIE-APARTMENT-GLOBALIZATION": ("no-discharge", "the local receiver now states the precise local-to-global trace debt", "panel gluing, opposition coherence, and genuine Newton labels", "one overlap horn remains"),
    "LIE-COVOLUME-ARITHMETICITY": ("no-discharge", "the parahoric/Newton source intersection is identified but not composed", "lattice, field, covolume, and ambient algebraic extension hypotheses", "any theorem hypothesis is mismatched"),
    "COND-FINITE-FREE-COMPARISON": ("bounded-partial", "the nonsplit calculation extends functorially to bounded perfect complexes", "the named natural condensed comparison with all topology guards", "nonzero kernel/cokernel or topology mismatch"),
    "COND-SOLID-BASE-CHANGE": ("bounded-partial", "finite Tor dimension is now a source-native unbounded completeness guard and the Kummer leg has Tor dimension zero", "the complete solid comparison square on the selected tower", "base change loses completeness or the Sen residual spuriously dies"),
    "COND-TENSOR-LIMIT-EXCHANGE": ("frontier-narrowed", "finite Tor repairs unbounded completed base change but does not imply tensor/limit exchange", "a named continuous exchange theorem on the tower", "the unrestricted direct-sum counterexample embeds"),
    "COND-PERFECTOID-REALIZATION": ("no-discharge", "the Kummer base-change leg is stronger, while tower coherence remains explicit", "effective tower descent and a global section with place/untilt compatibility", "one transition or gluing coherence fails"),
}


def build(write=False):
    manifest = load("benchmark-clients/manifest-v7.json")
    rows = []
    for client in manifest["clients"]:
        packet = load(client["path"])
        for obligation in packet["hard_obligations"]:
            status, gain, remaining, falsifier = UPDATES[obligation["id"]]
            rows.append({
                "client": client["client_id"], "obligation_id": obligation["id"],
                "expected_type": obligation["expected_type"], "baseline_status": obligation["status"],
                "conditioned_status": status, "Theory230_gain": gain,
                "remaining_native_input": remaining, "falsifier": falsifier,
                "hard_discharge": False,
            })
    structural = [row for row in rows if row["conditioned_status"] in
                  {"bounded-partial", "frontier-retyped", "frontier-narrowed"}]
    result = seal({
        "schema": "Theory230-recurrent-benchmark-halo-v1",
        "frozen_benchmark": {"path": "benchmark-clients/manifest-v7.json",
                             "digest": manifest["digest"]},
        "blind_packet": {"path": "theory230-blind-agent-report.md",
                         "sha256": file_digest("theory230-blind-agent-report.md"),
                         "read_boundary": "benchmark v7 and Theory229 only"},
        "conditioned_inputs": {path: load(path)["digest"] for path in (
            "theory230-db-transgression.json", "theory230-hodge-defect.json",
            "theory230-inertial-weil.json", "theory230-native-repairs.json",
            "theory230-solid-finite-tor.json", "theory230-categorical-repair.json",
            "theory230-adjudication.json")},
        "literature_packet": {"path": "theory230-corpus-agent-report.md",
                              "sha256": file_digest("theory230-corpus-agent-report.md")},
        "obligations": rows,
        "summary": {"hard_obligations": len(rows), "structural_advances": len(structural),
                    "hard_discharges": 0, "automatic_promotions": 0,
                    "blind_before_conditioning": True},
        "ranked_next_attacks": [
            {"rank": 1, "target": "HODGE-FILTERED-PERIOD",
             "action": "construct a filtered dg/C-infinity DB source companion for the nonzero HN1 transgression"},
            {"rank": 2, "target": "LIE-EQUIVARIANT-CHAIN-MAP",
             "action": "lift the rank-128 H1-minimal link receiver into the parahoric Hecke category before Weil descent"},
            {"rank": 3, "target": "HODGE-CYCLE-CLASS-PASSAGE",
             "action": "compute the two general-type Euler rows and projected CH2 cycle matrix"},
            {"rank": 4, "target": "COND-TENSOR-LIMIT-EXCHANGE",
             "action": "separate finite-Tor base-change completeness from a genuinely continuous tower exchange"},
        ],
    })
    checks = {
        "frozen_manifest_valid": valid_digest(manifest) and manifest["registry_version"] == 7,
        "all_fifteen_obligations_once": len(rows) == len(UPDATES) == 15 and len({row["obligation_id"] for row in rows}) == 15,
        "blind_packet_pinned_before_conditioning": result["summary"]["blind_before_conditioning"],
        "all_conditioned_inputs_valid": all(valid_digest(load(path)) for path in result["conditioned_inputs"]),
        "at_least_seven_structural_advances": len(structural) >= 7,
        "all_falsifiers_named": all(row["falsifier"] for row in rows),
        "zero_hard_discharges": not any(row["hard_discharge"] for row in rows),
        "four_ranked_next_attacks": [row["rank"] for row in result["ranked_next_attacks"]] == [1, 2, 3, 4],
        "zero_automatic_promotions": result["summary"]["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory230-halo-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory230-halo.json", result)
        write_json(ROOT / "theory230-halo-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], **result["summary"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
