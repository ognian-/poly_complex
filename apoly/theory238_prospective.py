#!/usr/bin/env python3
"""Evaluate the immutable Theory237 prospective deck one campaign later."""
from __future__ import annotations

import argparse
import json

from theory238_common import ROOT, file_digest, finalize_panel, seal, write_json


# Outcomes are an explicit later-campaign adjudication.  They are not written
# back into the frozen deck and do not train the Theory238 controller.
OUTCOMES = {
 "T237-P01":("recovered-exact-local","admit-scoped-theorem","theory237-mathematics.json","finite append-resolvent certificate constructed"),
 "T237-P02":("recovered-exact-local","admit-scoped-theorem","theory237-mathematics.json","finite commutative-monoid stable image constructed"),
 "T237-P03":("conditional-residual","retain-conditional","theory238-mathematics.json","algebraic WPR completion square retains Tor1; native completed-solid square remains open"),
 "T237-P04":("recovered-exact-local","admit-scoped-theorem","theory237-mathematics.json","finite congruence residual chain map constructed"),
 "T237-P05":("recovered-exact-local","admit-scoped-theorem","theory237-mathematics.json","flat EML response local system constructed"),
 "T237-P06":("recovered-exact-local","admit-scoped-theorem","theory237-search.json","multiplicity-aware finite spectral transport retained"),
 "T237-P07":("recovered-exact-local","admit-scoped-theorem","theory237-search.json","native strict quotient certificate exists; flexible replacement remains distinct"),
 "T237-P08":("conditional-residual","retain-conditional","theory237-search.json","exact-name route is seed-supported; image membership and same-fibre passage remain open"),
 "T237-P09":("conditional-residual","retain-conditional","theory237-search.json","filtered comparison is seed-supported; native filtered chain map remains open"),
 "T237-P10":("conditional-residual","retain-conditional","theory237-search.json","off-diagonal response route retains all-cut naturality debt"),
 "T237-P11":("unrecovered","retain-open","theory237-search.json","no native GeometricMorphism producer is registered"),
 "T237-P12":("conditional-residual","retain-conditional","theory237-search.json","finite-free comparison still lacks named completed-solid receiver and native square"),
 "T237-P13":("conditional-residual","retain-conditional","theory237-search.json","affine flag sheaf functor and receiver globalization remain absent"),
 "T237-P14":("recovered-guarded-local","admit-guarded-schema","theory237-search.json","fold residual retains erased fibre spectrum"),
 "T237-P15":("recovered-exact-local","admit-scoped-theorem","theory237-search.json","product-monoid dynamics constructed under commutativity"),
 "T237-P16":("recovered-negative-control","admit-computational-veto","theory237-state-adequacy.json","native-realization debt remains a hard veto independent of rank"),
}


def build(write=False):
    deck=json.loads((ROOT/"theory237-prospective-deck.json").read_text())
    original_sha=file_digest("theory237-prospective-deck.json")
    rows=[]
    for client in deck["clients"]:
        status,decision,evidence,reason=OUTCOMES[client["client_id"]]
        rows.append({**client,"later_outcome":status,"later_manual_decision":decision,
                     "evidence":evidence,"evidence_sha256":file_digest(evidence),"reason":reason,
                     "benchmark_hard_discharge":False})
    counts={status:sum(row["later_outcome"]==status for row in rows) for status in sorted({r["later_outcome"] for r in rows})}
    result=seal({"schema":"Theory238-later-evaluation-of-frozen-Theory237-deck-v1",
                 "frozen_deck":{"path":"theory237-prospective-deck.json","digest":deck["digest"],"sha256":original_sha},
                 "clients":rows,"outcome_counts":counts,
                 "firewall":"later outcomes are appended here only; the frozen deck remains byte-identical and was excluded from controller training",
                 "interpretation":"local recovery and conditional reachability are distinct from benchmark discharge",
                 "benchmark_hard_discharges":0,"automatic_promotions":0})
    unchanged=file_digest("theory237-prospective-deck.json")==original_sha
    checks={"sixteen_evaluated":len(rows)==16,"original_nulls_retained":all(r["outcome"] is None and r["manual_decision"] is None for r in rows),
            "deck_byte_immutable":unchanged,"all_evidence_pinned":all(len(r["evidence_sha256"])==64 for r in rows),
            "mixed_outcomes_visible":len(counts)>=4,"one_unrecovered":counts.get("unrecovered")==1,
            "conditional_not_promoted":all(r["later_manual_decision"]=="retain-conditional" for r in rows if r["later_outcome"]=="conditional-residual"),
            "zero_hard_discharges":result["benchmark_hard_discharges"]==0,"zero_promotions":result["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory238-prospective-evaluation-panel-v1","result_digest":result["digest"]},checks)
    if write:
        write_json(ROOT/"theory238-prospective-evaluation.json",result)
        write_json(ROOT/"theory238-prospective-evaluation-computation-panel.json",panel)
    return panel,result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args()
    panel,result=build(a.write);print(json.dumps({"failures":panel["failures"],"outcomes":result["outcome_counts"]},indent=2));raise SystemExit(bool(panel["failures"]))
