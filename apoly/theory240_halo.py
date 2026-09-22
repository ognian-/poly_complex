#!/usr/bin/env python3
"""Condition the four standing benchmark clients on Theory240 evidence."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory240_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


HODGE = {
    "HODGE-CYCLE-CLASS-PASSAGE": {
        "conditioned_status": "strict-native-receiver-advance",
        "gain": "The selected rank-49 collision packet now has a native degree-eight semistable receiver; the Q_plus-Q_minus exceptional lattice has exact Gram 128(I7+J7)^tensor2 and is identified with labelled-cycle specialization.",
        "remaining": "Integral saturation, arbitrary codimension-two classes, and extension beyond the selected collision sublattice remain open.",
    },
    "HODGE-GLOBAL-CYCLE-SPAN": {
        "conditioned_status": "strict-local-replacement-candidate",
        "gain": "Nondegenerate exceptional nonlinear surface differences evade the literal-plane support picture on the semistable component; the dominance/novelty separator rules out ambient linear-section false solutions.",
        "remaining": "No degree-correct proper return correspondence or arbitrary-class cycle producer crosses the codimension-36 wall to general octics.",
    },
    "HODGE-FILTERED-PERIOD": {
        "conditioned_status": "strict-same-collision-LMHS-advance",
        "gain": "The actual quasi-homogeneous collision now carries a finite-monodromy LMHS, MHM Thom-Sebastiani receiver, deck-sign rank-49 packet, and central cohomological lift.",
        "remaining": "The algebraic specialization, filtered regulator residue, and same-receiver Chow/nearby comparison square remain unproved.",
    },
}

OTHER = {
    "categorical-kahler": {
        "receipt": "Hirano's relative LG semiorthogonal decomposition and Walker's relative MF Chern observer add orthogonal categorical infrastructure, but they do not inhabit the Kähler benchmark's response carrier.",
        "reopening": "A typed adapter from the relative LG family to the benchmark response/moment object would trigger a deep pass.",
    },
    "discrete-lie": {
        "receipt": "No action-groupoid, measurable-boundary, apartment, or arithmeticity input was constructed; finite deck monodromy is not a lattice globalization theorem.",
        "reopening": "A native group-action or building client for the semistable deck packet would trigger a deep pass.",
    },
    "condensed-perfectoid": {
        "receipt": "No finite-free condensed comparison, solid base change, tensor-limit exchange, or perfectoid realization was changed.",
        "reopening": "A condensed realization of nearby cycles on this same semistable family would trigger a deep pass.",
    },
}


def build(write=False):
    parent = load("benchmark-clients/manifest-v17.json")
    adjudication = load("theory240-adjudication.json")
    clients = []
    for entry in parent["clients"]:
        packet = load(entry["path"])
        if entry["client_id"] == "classical-hodge":
            obligations = [{**obligation, **HODGE[obligation["id"]], "hard_discharge": False}
                           for obligation in packet["hard_obligations"]]
            clients.append({"client": "classical-hodge", "conditioned_status": "strict-bounded-advance",
                            "deep_attack": True, "obligations": obligations, "hard_discharges": 0})
        else:
            clients.append({"client": entry["client_id"], "conditioned_status": "unchanged-open",
                            "deep_attack": False, "hard_discharges": 0, **OTHER[entry["client_id"]]})
    result = seal({
        "schema": "Theory240-conditioned-four-client-benchmark-halo-v1",
        "parent_manifest": parent["digest"], "adjudication_parent": adjudication["digest"],
        "clients": clients,
        "client_status_counts": dict(Counter(row["conditioned_status"] for row in clients)),
        "strict_Hodge_gains": 3,
        "decisive_input_delta": adjudication["decisive_input_status"],
        "hard_discharges": 0, "automatic_promotions": 0,
        "verdict": "one decisive input filled on a selected packet, three strict Hodge advances, four native completion interfaces still open",
    })
    hodge = clients[0]["obligations"]
    checks = {
        "parent_valid": valid_digest(parent),
        "four_clients": {row["client"] for row in clients} == {"classical-hodge", "categorical-kahler", "discrete-lie", "condensed-perfectoid"},
        "three_hodge_obligations": len(hodge) == 3 and {row["id"] for row in hodge} == set(HODGE),
        "three_strict_gains": all(row["conditioned_status"].startswith("strict-") for row in hodge),
        "all_hodge_debt_named": all(row["remaining"] for row in hodge),
        "other_three_no_change": all(not row["deep_attack"] and row["conditioned_status"] == "unchanged-open" for row in clients[1:]),
        "other_reopenings_named": all(row["reopening"] for row in clients[1:]),
        "no_hard_discharge": result["hard_discharges"] == 0 and not any(row["hard_discharges"] for row in clients),
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory240-halo-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory240-halo.json", result)
        write_json(ROOT / "theory240-halo-computation-panel.json", panel)
        lines = ["# Theory 240 conditioned benchmark halo", "", "The Hodge client received three strict but bounded advances and no universal discharge.", ""]
        for row in hodge:
            lines += [f"- **{row['id']} — {row['conditioned_status']}.** {row['gain']} Remaining: {row['remaining']}"]
        lines += ["", "The categorical-Kähler, discrete-Lie, and condensed-perfectoid clients received honest no-change sentinels. The new relative LG construction is infrastructure, not a benchmark identification.", ""]
        (ROOT / "theory240-halo.md").write_text("\n".join(lines))
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "clients": len(result["clients"]),
                      "strict_Hodge_gains": result["strict_Hodge_gains"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
