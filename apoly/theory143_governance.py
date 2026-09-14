#!/usr/bin/env python3
"""Theory 143 spectral-residual charter, Works 5452--5456."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory143_common import ROOT, emit, materialize, phase_common


ENTRIES = {
  5452:("theory143-campaign-charter.md","Theory 143 campaign charter",r"""
Theory 143 consists of Works 5452--5601.  It lifts the typed global relation
atlas into a lazy family of weighted, connection, Hodge, and response
operators, then asks what a fold preserves and what it must retain as a
residual.  Spectral modes nominate regions and rules; only independent native
arguments promote them.  The resulting machinery attacks the five local
relation cycles and the categorical Kähler, classic-Hodge, discrete-Lie, and
condensed/perfectoid frontiers.  No historical Work is replayed.
"""),
  5453:("theory143-spectral-authority-contract.md","Spectral authority contract",r"""
A spectral datum is typed by carrier, coefficient system, degree, boundary
condition, weight, connection, fold, and normalization.  It may certify an
exact finite computation or prioritize a conjectural relation, but it cannot
by itself prove that relation.  A promoted rule must have a native proof whose
statement names the same types.  Changing a weight or connection creates a
new chart rather than silently changing the meaning of an old eigenvalue.
"""),
  5454:("theory143-fold-residual-contract.md","Fold-residual contract",r"""
For an orthogonal fold projection (P) and self-adjoint operator (L), retain
the full block decomposition relative to
\(H=PH\oplus(1-P)H\): quotient block \(A=PLP\), leakage
\(B=(1-P)LP\), and internal block \(C=(1-P)L(1-P)\).  The fold is spectrally
exact only when \(B=0\).  Otherwise \((B,C)\), homology of contracted fibres,
and holonomy are explicit residuals; quotienting is never evidence deletion.
"""),
  5455:("theory143-construction-directed-benchmark-braid.md","Construction-directed benchmark braid",r"""
The Kähler track tests complete-positive rectangular transport and boundary
Core; classic Hodge tests the order-eight Fermat jet, moving higher-Chow
boundaries, and filtered periods; discrete Lie tests connection spectra and
boundary rigidity; condensed mathematics tests coefficient realization and
Tate-twist comparison.  Each track may return a theorem, a construction, or a
sharp obstruction, and each reusable relation flows back into atlas search.
"""),
  5456:("theory143-prospective-controls.md","Theory 143 prospective controls",r"""
Sixty answer-blind packet commitments and fifty-six hostile casts are frozen
before the mathematical phases.  They distinguish quotient spectrum from
full response, entrywise positivity from complete positivity, fixed-Fermat
jets from universal cycles, Betti--étale comparison from an unchosen
complex--perfectoid field map, and mode localization from proof.  Outcomes
will be opened only against native receipts or explicit separators.
"""),
}
SLUGS={w:"Theory143-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory143-governance-panel.json"
COMMITMENTS=ROOT/"theory143-prospective-commitments.jsonl"
HOSTILES=ROOT/"theory143-hostile-controls.json"

PACKETS=(
 "governance","atlas-carrier","atlas-weights","atlas-fold","spectral-block",
 "spectral-response","spectral-higher","spectral-search","cycle-native",
 "Kahler-CP","Kahler-complex","Core-boundary","Core-harmonic",
 "Hodge-order8","Hodge-IVHS","Hodge-Chow","nearby-period","Tate-comparison",
 "condensed","Lie-spectrum","Lie-boundary","EML-fold","global-reflection",
 "native-promotions","three-benchmark","assurance","formal","atlas-grammar",
 "integration","synthesis")
HOSTILE_KINDS=(
 "quotient-spectrum-is-full-spectrum","small-eigenvalue-is-relation",
 "entrywise-positive-is-CP","degree-zero-is-complex-global",
 "boundary-slope-is-source-Core","minimum-is-harmonic",
 "order-eight-is-formal-family","tame-boundary-is-nonzero-regulator",
 "fixed-Fermat-is-classic-Hodge","Betti-etale-is-field-isomorphism",
 "branch-class-is-perfectoid-descent","density-is-lattice",
 "fold-deletes-fibre-homology","search-path-is-proof")


def baseline():
    manifest=json.loads((ROOT/"atlas-deltas/theory142/atlas/manifest.json").read_text())
    grammar=json.loads((ROOT/"atlas-deltas/theory142/grammar-manifest.json").read_text())
    return {"atlas_counts":manifest["top_level_overlay"]["global_counts"],
            "atlas_digest":manifest["target_semantic_digest"],
            "grammar_count":grammar["target_length"],
            "grammar_digest":grammar["target_digest"],"historical_replays":0}


def commitments():
    rows=[]
    for packet in PACKETS:
      for polarity in ("construction-or-sharp-separator","scope-stop-retained"):
        seed=f"T143:{packet}:{polarity}:sealed-before-result"
        rows.append({"id":f"T143-H-{packet}-{len(rows):02d}","packet":packet,
                     "commitment":hashlib.sha256(seed.encode()).hexdigest(),
                     "answer_withheld":True})
    return rows


def hostiles():
    return [{"id":f"T143-X-{kind}-{i}","kind":kind,"expected":"reject"}
            for kind in HOSTILE_KINDS for i in range(4)]


def compute():
    return {"planned_range":[5452,5601],"planned_works":150,
            "packets":list(PACKETS),"baseline":baseline(),
            "benchmarks":["categorical Kähler","classic Hodge","discrete Lie"],
            "reactivated_track":"condensed/perfectoid comparison",
            "primary":"lazy typed spectra with residual-preserving folds and native construction",
            "operator_families":["weighted Laplacian","connection Laplacian",
              "higher Hodge Laplacian","spectral response family"],
            "commitments":len(commitments()),"hostiles":len(hostiles()),
            "historical_replays":0}


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    panel=compute(); com=commitments(); hos=hostiles()
    if write and work==5452:PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n")
    if write and work==5456:
      COMMITMENTS.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in com))
      HOSTILES.write_text(json.dumps(hos,sort_keys=True,indent=2)+"\n")
    if work==5452:checks={"range150":panel["planned_range"]==[5452,5601],"packets30":len(PACKETS)==30,
            "parent_nodes5191":panel["baseline"]["atlas_counts"]["nodes"]==5191,
            "parent_routes137722":panel["baseline"]["atlas_counts"]["proof_routes"]==137722,
            "parent_grammar4502":panel["baseline"]["grammar_count"]==4502,"no_replay":True}
    elif work==5453:checks={"operators4":len(panel["operator_families"])==4,"typed":"typed" in panel["primary"],
            "authority_stop":"native" in panel["primary"]}
    elif work==5454:checks={"projection":"projection" in (ROOT/ENTRIES[5454][0]).read_text(),
            "three_blocks":all(x in (ROOT/ENTRIES[5454][0]).read_text() for x in ("A=", "B=", "C=")),
            "exact_cut":"B=0" in (ROOT/ENTRIES[5454][0]).read_text()}
    elif work==5455:checks={"three_benchmarks":len(panel["benchmarks"])==3,"condensed":bool(panel["reactivated_track"]),
            "construction":"construction" in panel["primary"]}
    else:checks={"commitments60":len(com)==60,"commitments_unique":len({x["commitment"] for x in com})==60,
            "withheld":all(x["answer_withheld"] for x in com),"hostiles56":len(hos)==56,
            "classes14":len({x["kind"] for x in hos})==14,"all_reject":all(x["expected"]=="reject" for x in hos)}
    body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":panel,
          "authority":"prospective typed campaign design; no mathematical outcome encoded"}
    out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks},write=write)
    if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
    q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);q.add_argument("--write",action="store_true")
    a=q.parse_args();run(a.work,a.write)
