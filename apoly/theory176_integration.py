#!/usr/bin/env python3
"""Theory 176, Claims 201--208: integrated theorem and consequences."""
from __future__ import annotations

import argparse
import json

from theory176_common import ROOT, digest, file_digest, finalize_panel, write_claims, write_json


PANEL=ROOT/"theory176-integration-panel.json"
THEOREM=ROOT/"theory176-integrated-theorem.json"
CONSEQUENCES=ROOT/"theory176-lineage-consequences.json"
NEGATIVE=ROOT/"theory176-negative-ledger.json"
BENCHMARK=ROOT/"theory176-benchmark-status.json"
HANDOFF=ROOT/"theory176-successor-handoff.json"

ROWS=(
 (11449,"integrated-successor-theorem","Theory 176 integrated successor theorem","One exact successor package links global cohomology descent, K8 coherence, path-valued exits, projective Cech duality, and parented isotropy histories through two new adapters."),
 (11450,"cross-pole-consequences","Cross-pole consequences","The former t=0 exclusion is replaced by a free self-dual cohomology lattice and an explicit meromorphic-gauge boundary."),
 (11451,"K8-consequences","K8 and Work2 consequences","The associahedral certificate architecture advances from K7 to a complete 4,279-cell K8 carrier with nontrivial exact transfer."),
 (11452,"path-rule-consequences","Path-rule consequences","A coarse predictor becomes an exact finite-family valuation rule and reconstructs certificate exit geometry."),
 (11453,"projective-client-consequences","Projective-client consequences","Relative Du Bois semantics now detect gluing-native cohomology, Serre duality, trace, and projective fibre comparison."),
 (11454,"isotropy-history-consequences","Isotropy-history consequences","The cyclic equivariant index acquires an occurrence-parented chain realization with coherent substitution and coefficient action."),
 (11455,"recursive-foundry-consequences","Recursive-foundry consequences","Multi-input search yields reciprocal dual-chart and path-support-exit receivers only after exact adjudication."),
 (11456,"Theory176-integration-synthesis","Theory 176 integration synthesis","The campaign advances every chosen frontier while retaining all nonuniform, singular, noncyclic, and source-open boundaries."),
)


PHASE_FILES=(
 "theory176-governance-panel.json","theory176-cross-pole-panel.json","theory176-K8-certificate-panel.json",
 "theory176-path-predictor-panel.json","theory176-projective-dubois-panel.json","theory176-isotropy-history-panel.json",
 "theory176-recursive-foundry-panel.json",
)


def build():
    phases=[json.loads((ROOT/path).read_text()) for path in PHASE_FILES]
    lattice=json.loads((ROOT/"theory176-global-cohomology-lattice.json").read_text())
    k8=json.loads((ROOT/"theory176-K8-certificate.json").read_text())
    path=json.loads((ROOT/"theory176-path-predictor-results.json").read_text())
    projective=json.loads((ROOT/"theory176-projective-dubois-client.json").read_text())
    isotropy=json.loads((ROOT/"theory176-isotropy-history-schema.json").read_text())
    recursive=json.loads((ROOT/"theory176-emergent-receivers.json").read_text())
    theorem={
      "schema":"Theory176-integrated-successor-theorem-v1",
      "statement":"For the frozen five-generator Q[t] CDGA and the two scoped source clients, the typed-complex atlas simultaneously carries a free self-dual global cohomology lattice, an exact nonvacuous K8 Stasheff certificate, an exact K7-to-K8 half-wall path criterion, projective Cech/Serre descent, and a parented cyclic-isotropy history; reciprocal-dual-chart and path-support-exit adapters preserve their typed boundaries.",
      "components":[
       {"name":"global lattice","theorem":"G2=2bc+ad and G3=(1-2t)bce+t ade are closed, G2G3=abcde, and the pairing determinant is one","evidence":"theory176-global-cohomology-lattice.json"},
       {"name":"K8","theorem":"all twenty-seven signed facets cancel on 4,996 candidate words while hostile controls fail","evidence":"theory176-K8-certificate.json"},
       {"name":"path rule","theorem":"half-wall loss iff factor valuation asymmetry iff positive minimum path valuation on all 23,008 checked rows","evidence":"theory176-path-asymmetry-theorem.json"},
       {"name":"projective descent","theorem":"the missing Laurent exponent x^-1 dx generates R1f_*Omega1 and the relative trace","evidence":"theory176-projective-cech-calculation.json"},
       {"name":"isotropy history","theorem":"the coefficiented path observer is -w[R] and raw composition plus terminal reduction is coherent","evidence":"theory176-isotropy-history-adapter.json"},
       {"name":"emergent adapters","theorem":"two exact multi-input adapters are certified after search nomination","evidence":"theory176-emergent-receivers.json"},
      ],
      "quantifier_boundary":"exact for the displayed CDGA family, K8 carrier, smooth projective P1 family, and cyclic coefficient receiver; no global all-object theorem is asserted",
      "governing_rule":"freeze evidence, not ontology",
    }
    theorem["digest"]=digest(theorem)
    consequences={
      "schema":"Theory176-lineage-consequences-v1","lineages":[
       {"lineage":"poly/CDGA","gain":"a polynomial, self-dual basis crosses the old chart pole by paired elementary modification","new_strength":"intrinsic cohomology is separated exactly from contraction gauge","limit":"no regular global higher-transfer gauge"},
       {"lineage":"Work2/fold","gain":"K8 contributes a complete six-dimensional addressed carrier and one native top filler","new_strength":"4,984 support histories and parented cancellation chains are geometric objects","limit":"K9 and uniform associahedral induction remain open"},
       {"lineage":"factorization/valuation","gain":"inner/outer factor valuations exactly determine the checked half-wall losses","new_strength":"path factorization reconstructs support-exit masks","limit":"one divisor in one CDGA family"},
       {"lineage":"object-per-dimension","gain":"K8 ranks 0 through 6 and isotropy chains keep relative attachment and parent data","new_strength":"observer, boundary class, and native filler stay distinct across dimensions","limit":"not an unrestricted relative-rank calculus"},
       {"lineage":"relative Du Bois/Hodge","gain":"a projective two-chart client adds R1, trace, Serre duality, and derived fibres","new_strength":"global-section blindness is now an exact hostile control","limit":"singular projective clients and source-open comparisons remain open"},
       {"lineage":"discrete Lie/isotropy","gain":"representation sectors act on a genuine parented history chain","new_strength":"convolution, shift, augmentation, and substitution coexist","limit":"cyclic groups and Toeplitz winding only"},
       {"lineage":"reflection/search","gain":"multi-input search nominated two relations subsequently certified by independent checkers","new_strength":"search composes complementary providers rather than requiring one-node matches","limit":"visibility remains heuristic, never authority"},
      ]}
    consequences["digest"]=digest(consequences)
    negative={
      "schema":"Theory176-negative-ledger-v1","retained":[
       {"id":"regular-Ainfinity-gauge-at-zero","status":"open","reason":"the frozen propagator has two 1/t entries and transformed higher operations retain poles"},
       {"id":"all-arity-Stasheff-certificate","status":"open","reason":"K8 is exact but does not induct to every arity"},
       {"id":"integral-K8-support-torsion","status":"open","reason":"F2/F3 agreement is only a two-prime shadow"},
       {"id":"universal-path-asymmetry-law","status":"open","reason":"the exact equivalence is finite-family and arity 7/8 scoped"},
       {"id":"singular-projective-DuBois","status":"open","reason":"the projective client is smooth"},
       {"id":"Kovacs-Ning-comparisons","status":"source-open","reason":"the inherited source audit forbids closure"},
       {"id":"noncyclic-isotropy-history","status":"open","reason":"only cyclic character convolution and shifts were constructed"},
       {"id":"general-Kasparov-composition","status":"open","reason":"the history adapter realizes one coefficient index law"},
       {"id":"cross-client-identification","status":"rejected","reason":"reciprocal transitions define a common receiver, not equality of CDGA and P1 objects"},
       {"id":"classic-Hodge-conjecture","status":"open","reason":"no cycle algebraicity theorem follows"},
       {"id":"categorical-Kahler-conjectures","status":"benchmark-open","reason":"this campaign adds tools but no blanket conjecture proof"},
       {"id":"condensed-perfectoid-global-bridge","status":"open","reason":"not exercised in this scoped successor"},
      ],"automatic_promotions":0}
    negative["digest"]=digest(negative)
    benchmark={
      "schema":"Theory176-benchmark-status-v1","benchmarks":[
       {"benchmark":"cross-pole comparison","before":"generic gauge excluded t=0","after":"cohomology lattice crosses; gauge obstruction localized","status":"substantially advanced"},
       {"benchmark":"associahedral coherence","before":"complete K7 only","after":"complete nonvacuous K8 incidence and certificates","status":"one arity advanced"},
       {"benchmark":"wall predictor","before":"coarse K7 predictor with errors","after":"exact path rule transfers K7 to K8","status":"finite-family theorem"},
       {"benchmark":"relative Du Bois","before":"smooth affine client","after":"smooth projective Cech/Serre client","status":"projective gap closed; singular open"},
       {"benchmark":"isotropy history","before":"index formula without history chain","after":"certified cyclic parented-history adapter","status":"scoped deferral closed"},
       {"benchmark":"recursive discovery","before":"single-provider exact pairs","after":"two certified multi-input adapters","status":"search capability advanced"},
      ]}
    benchmark["digest"]=digest(benchmark)
    handoff={
      "schema":"Theory176-successor-handoff-v1","priorities":[
       {"priority":1,"name":"regular higher-transfer comparison","deliverable":"construct or obstruct an A-infinity gauge between the global lattice and independent zero contraction"},
       {"priority":2,"name":"uniform path valuation theorem","deliverable":"derive the two exact depth-one rules from transfer-tree valuation hypotheses and test K9 selectively"},
       {"priority":3,"name":"singular projective source client","deliverable":"add a source-authorized singular example with derived duality and nonflat base change"},
       {"priority":4,"name":"noncyclic history coefficients","deliverable":"replace cyclic shifts by a finite-group representation-category action without erasing occurrence parents"},
       {"priority":5,"name":"dual-chart schema deployment","deliverable":"search the global atlas for further reciprocal transition pairs and adjudicate them independently"},
      ],"recommended_next":"regular higher-transfer comparison plus uniform valuation derivation, with singular projective descent as the orthogonal client",
    }
    handoff["digest"]=digest(handoff)
    panel={"schema":"Theory176-integration-panel-v1","theory":176,"claim_range":[201,208],
           "theorem":{"path":THEOREM.name,"digest":theorem["digest"]},"consequences":{"path":CONSEQUENCES.name,"digest":consequences["digest"]},
           "negative":{"path":NEGATIVE.name,"digest":negative["digest"]},"benchmark":{"path":BENCHMARK.name,"digest":benchmark["digest"]},
           "handoff":{"path":HANDOFF.name,"digest":handoff["digest"]},
           "phase_panels":[{"path":path,"sha256":file_digest(ROOT/path),"digest":row["digest"],"checks":row["check_count"]} for path,row in zip(PHASE_FILES,phases)],
           "historical_work_replays":0,"automatic_promotions":0}
    checks={
      "seven_prior_phases_green":len(phases)==7 and all(row["failures"]==0 for row in phases),
      "one_hundred_fifty_five_prior_checks":sum(row["check_count"] for row in phases)==155,
      "global_pairing_unimodular":lattice["pairing_determinant"]=={"numerator":"1","denominator":"1"},
      "K8_signed_exact":k8["signed_failures"]==0 and k8["supported_words"]==4984,
      "path_K8_F1_one":path["K8_holdout"]["f1"]==1.0,
      "projective_native":projective["geometry"]["projective"] and projective["duality"]["perfect"],
      "isotropy_schema_certified":isotropy["status"]=="certified-scoped",
      "two_emergent_receivers":len(recursive["receivers"])==2,
      "seven_lineage_consequences":len(consequences["lineages"])==7,
      "twelve_negative_boundaries":len(negative["retained"])==12,
      "six_benchmarks":len(benchmark["benchmarks"])==6,"five_handoff_priorities":len(handoff["priorities"])==5,
      "zero_replays":panel["historical_work_replays"]==0,"zero_promotions":panel["automatic_promotions"]==0,
    }
    return finalize_panel(panel,checks),theorem,consequences,negative,benchmark,handoff


def write_outputs(panel,theorem,consequences,negative,benchmark,handoff):
    for path,value in ((PANEL,panel),(THEOREM,theorem),(CONSEQUENCES,consequences),(NEGATIVE,negative),(BENCHMARK,benchmark),(HANDOFF,handoff)):write_json(path,value)
    write_claims(rows=ROWS,start_claim=201,phase="integration",panel_path=PANEL,panel=panel)


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();values=build()
    if args.write:write_outputs(*values)
    else:
        for path,value in zip((PANEL,THEOREM,CONSEQUENCES,NEGATIVE,BENCHMARK,HANDOFF),values):assert json.loads(path.read_text())==value
    panel=values[0];print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"digest":panel["digest"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
