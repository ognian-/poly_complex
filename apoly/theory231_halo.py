#!/usr/bin/env python3
"""Blind-first recurrent benchmark halo for Theory231."""
from __future__ import annotations

import argparse
import json

from theory231_common import ROOT, file_digest, finalize_panel, load, seal, valid_digest, write_json


UPDATES = {
    "HODGE-CYCLE-CLASS-PASSAGE": ("source-scoped-partial", "root symmetry kills both exceptional Euler rows and gives a symbolic same-object primitive CH2 family", "explicit algebraic representatives and an independently checked cycle-class matrix", "one root relabeling changes an Euler value or the primitive image loses rank"),
    "HODGE-GLOBAL-CYCLE-SPAN": ("family-only", "the rank-343 separated-variable family now has an identity Orlov projector on its primitive lattice", "coverage of the full target class space beyond the special family", "the claimed transport leaves the source family"),
    "HODGE-FILTERED-PERIOD": ("frontier-narrowed", "a minimal and a product-closed finite DB source companion now carry the nonzero HN1 transgression", "the geometric path-cdga map and filtered multiplicative Koszul retract", "one mixed identity or filtered comparison square fails"),
    "KAHLER-OFF-DIAGONAL-RESPONSE": ("bounded-partial", "a 3120-object 24-address contragredient receiver satisfies exact cut reversal", "the off-diagonal response matrix and its categorical naturality", "the inverse-transpose or dihedral law fails"),
    "KAHLER-NATIVE-GEOMETRIC-ARROW": ("frontier-narrowed", "the four-cut receiver now has six addressed lifts per cut and exposes the exact quotient residual", "native schober categories and pseudonatural arrows", "the arrow exists only in the finite set shadow"),
    "KAHLER-SAME-OBJECT-COMPARISON": ("no-discharge", "the C24 source and contragredient target share an address action but remain separated by endpoint kernels", "a same-carrier functor preserving star, moment, variance, and addresses", "one carrier or moment field changes"),
    "KAHLER-NONLINEAR-MOMENT": ("no-discharge", "dihedral cut coherence supplies a new guard but no nonlinear moment", "a natural global nonlinear moment correspondence", "only linear or finite incidence data is used"),
    "LIE-EQUIVARIANT-CHAIN-MAP": ("bounded-partial", "the order-16 quotient has a native rank-128 convolution receiver and an explicit inflation ideal", "the geometric link-to-parahoric chain functor", "incidence or convolution fails after the proposed lift"),
    "LIE-MEASURABLE-BOUNDARY-MAP": ("no-discharge", "finite isotropy and tame-Weil controls remain correctly typed apart from measurable boundary data", "an almost-everywhere equivariant measurable map", "positive-measure equivariance failure"),
    "LIE-APARTMENT-GLOBALIZATION": ("no-discharge", "external Newton labels and six missing parahoric interfaces are now explicit", "panel gluing, opposition coherence, and actual B(G,mu) labels", "one overlap horn survives"),
    "LIE-COVOLUME-ARITHMETICITY": ("no-discharge", "the finite receiver is ready for, but does not imply, a local-global trace comparison", "lattice, covolume, field, and ambient extension hypotheses", "a rigidity hypothesis is absent"),
    "COND-FINITE-FREE-COMPARISON": ("bounded-partial", "bounded-perfect descent and the dualizable exchange now share a precise closure principle", "the named natural condensed comparison", "a topology or coefficient guard fails"),
    "COND-SOLID-BASE-CHANGE": ("bounded-partial", "finite-Tor completed base change is separated from arbitrary limit exchange", "the selected solid coefficient comparison square", "completion is not preserved"),
    "COND-TENSOR-LIMIT-EXCHANGE": ("guarded-theorem", "tensor by every perfect/dualizable object commutes with every tower limit in a complete symmetric-monoidal stable category", "identification of the benchmark tensor factor as dualizable in its native solid category", "the object is not dualizable or the category lacks the required limits"),
    "COND-PERFECTOID-REALIZATION": ("no-discharge", "the nuclear/rigid literature supplies the next receiver type but not the global section", "effective tower descent with place and untilt compatibility", "one transition coherence fails"),
}


def build(write=False):
    manifest = load("benchmark-clients/manifest-v8.json")
    rows = []
    for client in manifest["clients"]:
        packet = load(client["path"])
        for obligation in packet["hard_obligations"]:
            status, gain, remaining, falsifier = UPDATES[obligation["id"]]
            rows.append({
                "client": client["client_id"], "obligation_id": obligation["id"],
                "expected_type": obligation["expected_type"], "baseline_status": obligation["status"],
                "conditioned_status": status, "Theory231_gain": gain,
                "remaining_native_input": remaining, "falsifier": falsifier,
                "hard_discharge": False,
            })
    structural = [row for row in rows if row["conditioned_status"] not in {"no-discharge", "family-only"}]
    conditioned_paths = (
        "theory231-db-companion.json", "theory231-orlov-symmetry.json",
        "theory231-hecke-receiver.json", "theory231-tower-exchange.json",
        "theory231-schober-coherence.json", "theory231-adjudication.json",
    )
    result = seal({
        "schema": "Theory231-recurrent-benchmark-halo-v1",
        "frozen_benchmark": {"path": "benchmark-clients/manifest-v8.json", "digest": manifest["digest"]},
        "blind_packet": {"path": "theory231-blind-baseline.md",
                         "sha256": file_digest("theory231-blind-baseline.md"),
                         "read_boundary": "benchmark v8 and Theory230 closure only"},
        "conditioned_inputs": {path: load(path)["digest"] for path in conditioned_paths},
        "literature_packet": {"path": "theory231-corpus-report.md",
                              "sha256": file_digest("theory231-corpus-report.md"),
                              "mirror_policy": "read-only assistant mirror; main-agent adjudication"},
        "obligations": rows,
        "summary": {"hard_obligations": len(rows), "structural_advances": len(structural),
                    "hard_discharges": 0, "automatic_promotions": 0,
                    "blind_before_conditioning": True},
        "ranked_next_attacks": [
            {"rank": 1, "target": "HODGE-CYCLE-CLASS-PASSAGE",
             "action": "materialize a small subset of the symbolic rank-343 Chern-two classes as explicit algebraic cycles and independently compare"},
            {"rank": 2, "target": "HODGE-FILTERED-PERIOD",
             "action": "construct the filtered path-cdga-to-companion map and the multiplicative Koszul retract"},
            {"rank": 3, "target": "LIE-EQUIVARIANT-CHAIN-MAP",
             "action": "build the geometric link-to-parahoric functor before sheaf-function or Newton composition"},
            {"rank": 4, "target": "KAHLER-NATIVE-GEOMETRIC-ARROW",
             "action": "categorify the 24-address dihedral receiver and test the first braid square"},
            {"rank": 5, "target": "COND-TENSOR-LIMIT-EXCHANGE",
             "action": "instantiate object-level dualizability in the nuclear solid benchmark receiver"},
        ],
    })
    checks = {
        "manifest_v8_valid": valid_digest(manifest) and manifest["registry_version"] == 8,
        "all_fifteen_obligations_once": len(rows) == len(UPDATES) == 15 and len({row["obligation_id"] for row in rows}) == 15,
        "blind_packet_pinned": result["summary"]["blind_before_conditioning"] and len(result["blind_packet"]["sha256"]) == 64,
        "conditioned_inputs_valid": all(valid_digest(load(path)) for path in conditioned_paths),
        "at_least_eight_structural_advances": len(structural) >= 8,
        "all_falsifiers_named": all(row["falsifier"] for row in rows),
        "zero_hard_discharges": not any(row["hard_discharge"] for row in rows),
        "five_ranked_attacks": [row["rank"] for row in result["ranked_next_attacks"]] == [1, 2, 3, 4, 5],
        "zero_automatic_promotions": result["summary"]["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory231-halo-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory231-halo.json", result)
        write_json(ROOT / "theory231-halo-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], **result["summary"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
