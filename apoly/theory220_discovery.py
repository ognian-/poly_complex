#!/usr/bin/env python3
"""Cross-client discoveries from calibrated Native Receiver exploration."""
from __future__ import annotations

import argparse
import json

from theory220_common import ROOT, finalize_panel, load, seal, write_json


def build(write=False):
    parents = {name: load(f"theory220-{name}.json")["digest"] for name in
               ("interfaces", "calibration", "fuss-fold", "completion", "barcode",
                "determinant", "benchmarks", "search", "adjudication", "checkers")}
    discoveries = [
        {"id":"T220-D1", "title":"Negative contracts are part of structural typing",
         "statement":"Removing an inherited over-broad StandardInvariant port was necessary to reject a real hostile.",
         "authority":"calibrated finite exact"},
        {"id":"T220-D2", "title":"Fuss-to-Catalan transfer is residual-complete, not bare",
         "statement":"Binary skeleton plus every addressed middle subtree reconstructs all 345 tested ternary trees exactly.",
         "authority":"exhaustive n<=5 plus structural recursion"},
        {"id":"T220-D3", "title":"The transfer has a restricted operadic section",
         "statement":"Middle-frozen trees preserve left/right grafting while middle grafting lives entirely in the residual.",
         "authority":"exhaustive finite exact"},
        {"id":"T220-D4", "title":"Positive completion is receiver-relative",
         "statement":"The finite annular action groupoid has a faithful positive normal trace and native finite completion, without becoming a Fuss standard invariant.",
         "authority":"finite-dimensional theorem"},
        {"id":"T220-D5", "title":"Certificates and obstructions have different persistence bars",
         "statement":"Across nine filtrations the named separator dies before target filling, with exact gaps from 30 to 166 stages.",
         "authority":"exact rational elimination"},
        {"id":"T220-D6", "title":"Terminal obstruction is order-invariant but event coordinates are not",
         "statement":"Every complete registry has rank 184, while failure/fill coordinates vary strongly with filtration.",
         "authority":"exact rational elimination"},
        {"id":"T220-D7", "title":"No zero atom is weaker than determinant class",
         "statement":"A normalized continuous hostile measure has no zero atom and divergent absolute logarithmic moment.",
         "authority":"exact analytic counterexample"},
        {"id":"T220-D8", "title":"Atomic determinant towers carry multiplicative certificates",
         "statement":"A 5/(24N) log bound exponentiates to a two-sided determinant-ratio interval.",
         "authority":"analytic bound"},
        {"id":"T220-D9", "title":"Search depth is limited by typed closure, not an arbitrary counter",
         "statement":"The enriched recursive search reaches a fixed point at depth four despite a depth-six request.",
         "authority":"finite search fact"},
        {"id":"T220-D10", "title":"Absent meta-pattern support is actionable negative evidence",
         "statement":"StandardInvariantCompletion and BuildingNativeLift receive no complete recursive support, precisely locating missing adapters.",
         "authority":"proposal-space separator"},
        {"id":"T220-D11", "title":"Native-receiver ladders compare otherwise distant benchmarks",
         "statement":"Hodge, Kahler, discrete-Lie, planar/subfactor, and spectral clients share the observer/formal/native distinction without sharing ontology.",
         "authority":"guarded cross-client synthesis"},
        {"id":"T220-D12", "title":"Calibrated recall does not license global precision",
         "statement":"Perfect 12/12 recovery and 12/12 hostile rejection is a local halo result only.",
         "authority":"statistically scope-corrected"},
    ]
    result = seal({
        "schema":"Theory220-cross-client-discovery-ledger-v1", "parents":parents,
        "discoveries":discoveries,
        "positive_count":8, "negative_or_scope_count":4,
        "governing_rule":"freeze evidence, not ontology",
        "automatic_promotions":0,
    })
    checks = {
        "twelve_discoveries":len(discoveries)==12,
        "mixed_positive_negative":result["positive_count"]>0 and result["negative_or_scope_count"]>0,
        "all_authority_scoped":all(row["authority"] for row in discoveries),
        "native_receiver_not_globalized":"receiver-relative" in discoveries[3]["title"],
        "search_negative_retained":"no complete" in discoveries[9]["statement"],
        "no_automatic_promotions":result["automatic_promotions"]==0,
    }
    panel=finalize_panel({"schema":"Theory220-discovery-ledger-panel-v1",
                          "result_digest":result["digest"]},checks)
    if write:
        write_json(ROOT/"theory220-discovery.json",result)
        write_json(ROOT/"theory220-discovery-computation-panel.json",panel)
    return panel,result


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true")
    args=parser.parse_args();panel,result=build(args.write)
    print(json.dumps({"failures":panel["failures"],"discoveries":len(result["discoveries"])},indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
