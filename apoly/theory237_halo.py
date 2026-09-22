#!/usr/bin/env python3
"""Blind-first conditioned four-client halo for Theory 237."""
from __future__ import annotations
import argparse,json
from theory237_common import ROOT,file_digest,finalize_panel,load,seal,valid_digest,write_json

UPDATES={
"HODGE-CYCLE-CLASS-PASSAGE":("unchanged-open","the new spectral counting coordinates do not construct a rational cycle-class map","same-object rational cycle-class passage","selected class is outside the rational cycle span or a comparison square fails"),
"HODGE-GLOBAL-CYCLE-SPAN":("unchanged-open","no algebraic cycle family beyond the split locus is constructed","global spanning algebraic-cycle family","a primitive Hodge direction remains uncovered"),
"HODGE-FILTERED-PERIOD":("unchanged-open","the K(pi) correction models lost derived degree but supplies no mixed-Hodge regulator","coefficient-correct filtered period/nearby comparison","filtration or monodromy square fails"),
"KAHLER-OFF-DIAGONAL-RESPONSE":("flat-local-system-strengthening","Pascal responses now form a flat local system with one-dimensional characteristic-zero circle H0 and H1","native all-cut off-diagonal response","one required entry, naturality square, or coefficient guard fails"),
"KAHLER-NATIVE-GEOMETRIC-ARROW":("unchanged-open","Work2 strictification sharpens native versus flexible replacement but constructs no paper morphism","native geometric arrow with monad and comparison data","arrow is only formal or replacement-level"),
"KAHLER-SAME-OBJECT-COMPARISON":("unchanged-open","local-system cohomology remains on the response carrier and does not identify the two paper carriers","grading- and receiver-preserving same-object functor","only numerical or local-system shadows agree"),
"KAHLER-NONLINEAR-MOMENT":("unchanged-open","no nonlinear moment correspondence is constructed","native nonlinear moment map and functorial response comparison","moment observer is not functorial on the native carrier"),
"LIE-EQUIVARIANT-CHAIN-MAP":("finite-fibre-action-chain-exact","the (F3)^4 congruence fibre now has an 81-vertex, 324-edge equivariant chain complex and a bouquet quotient chain map","affine-flag chain functor preserving incidence, stabilizers, augmentation, opposition, and fibres","one action or boundary square fails or a fibre label is erased"),
"LIE-MEASURABLE-BOUNDARY-MAP":("unchanged-open","a finite action chain contains no measurable boundary map","measurable equivariant map with controlled exceptional set","equivariance fails on positive measure"),
"LIE-APARTMENT-GLOBALIZATION":("local-chain-only","the exact fibre chain supplies a local coefficient object but no apartment overlaps or building globalization","coefficient-correct global building span","shared panel, opposition square, or congruence local system fails"),
"LIE-COVOLUME-ARITHMETICITY":("unchanged-open","no Haar covolume or arithmeticity theorem is added","ambient lattice, Haar measure, field, and rigidity extension","rank, lattice, field, or integrability hypothesis fails"),
"COND-FINITE-FREE-COMPARISON":("derived-algebraic-sentinel","K(3) derived special fibre retains H0=H1=F3 and exposes the underived Tor1 loss","instantiate the natural solid comparison on the full K(pi) complex","native receiver loses the degree-one class"),
"COND-SOLID-BASE-CHANGE":("correction-residual-exact","the algebraic correction residual is exactly one degree-one class while the completed solid square remains absent","native completed correction-sensitive square","two composites differ or correction deletion changes cohomology"),
"COND-TENSOR-LIMIT-EXCHANGE":("unchanged-open","the finite free resolution gives no arbitrary tensor-limit exchange","named completeness/nuclearity theorem on the chosen inverse limit","tensor fails to commute with that inverse limit"),
"COND-PERFECTOID-REALIZATION":("unchanged-open","no untilt- or Sen-compatible descent is constructed","untilt/place/completion/Sen-compatible realization","descent cocycle or Sen surjectivity fails"),
}

def build(write=False):
    manifest=load("benchmark-clients/manifest-v14.json");obligations=[]
    for entry in manifest["clients"]:
        spec=load(entry["path"])
        for obligation in spec["hard_obligations"]:
            status,gain,remaining,falsifier=UPDATES[obligation["id"]]
            obligations.append({"client":spec["client_id"],"obligation_id":obligation["id"],"expected_type":obligation["expected_type"],"baseline_status":obligation["status"],"conditioned_status":status,"Theory237_gain":gain,"remaining_native_input":remaining,"falsifier":falsifier,"hard_discharge":False})
    attacks=[
      {"rank":1,"client":"condensed-perfectoid","target":"native corrected K(pi) solid square","trigger":"the exact algebraic Tor1 sentinel now rejects underived false positives"},
      {"rank":2,"client":"discrete-lie","target":"lift the 81-vertex action chain to one rank-two affine-flag residue","trigger":"the fibre action and quotient residual are now explicit chain data"},
      {"rank":3,"client":"categorical-kahler","target":"native spherical-matrix response with flat transport","trigger":"flat response cohomology now separates descended value from top-response residual"},
      {"rank":4,"client":"classical-hodge","target":"filtered regulator chain map","trigger":"derived correction and multiplicity-aware coordinates sharpen what must be preserved but supply no cycle map"},]
    result=seal({"schema":"Theory237-recurrent-benchmark-halo-v1","frozen_benchmark":{"path":"benchmark-clients/manifest-v14.json","digest":manifest["digest"]},"blind_packet":{"path":"theory237-blind-baseline.md","sha256":file_digest("theory237-blind-baseline.md")},"fresh_roles":["blind Hodge/Kahler sentinel","blind discrete-Lie/condensed sentinel","blind orthogonal skeptic"],"conditioned_inputs":{"mathematics":load("theory237-mathematics.json")["digest"]},"obligations":obligations,"ranked_deep_attacks":attacks,"cross_client_synthesis":{"shared_gain":"derived degree, congruence action incidence, flat response cohomology, and spectral multiplicity are exact local separators","separator":"none supplies any benchmark native global receiver","grammar_request":"NativeComparison(local_chain, occurrence, coefficient, correction, receiver, hostile_projection)"},"hard_discharges":0,"automatic_promotions":0})
    advances=[r for r in obligations if r["conditioned_status"]!="unchanged-open"]
    checks={"manifest_valid":valid_digest(manifest),"blind_pinned":len(result["blind_packet"]["sha256"])==64,"three_blind_roles":len(result["fresh_roles"])==3,"all_fifteen_once":len(obligations)==len({r["obligation_id"] for r in obligations})==15,"falsifiers_named":all(r["falsifier"] for r in obligations),"five_local_advances":len(advances)==5,"four_attacks":[r["rank"] for r in attacks]==[1,2,3,4],"zero_hard_discharge":result["hard_discharges"]==0,"zero_promotions":result["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory237-halo-panel-v1","result_digest":result["digest"]},checks)
    if write: write_json(ROOT/"theory237-halo.json",result);write_json(ROOT/"theory237-halo-computation-panel.json",panel)
    return panel,result

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,result=build(a.write);print(json.dumps({"failures":panel["failures"],"obligations":len(result["obligations"]),"advances":sum(r["conditioned_status"]!="unchanged-open" for r in result["obligations"]),"hard_discharges":result["hard_discharges"]},indent=2));raise SystemExit(bool(panel["failures"]))
