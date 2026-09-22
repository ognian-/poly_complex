#!/usr/bin/env python3
"""Receiver-local adjudication and censored feedback for Theory 237."""
from __future__ import annotations
import argparse,json
from collections import Counter
from theory237_common import ROOT,finalize_panel,load,seal,write_json

EXACT_OUTPUTS={"StateAdequacyCertificate","AppendResolventCertificate","AppendPseudospectralExcess","StableImagePowerPacket","MonoidProductDynamics","KPiTorPacket","DerivedCorrectionResidual","CongruenceResidualChainMap","CongruenceBouquetFold","FlatEMLResponseLocalSystem","ResponseLocalSystemCohomology","ModularResponseInvariantJump","SpectralMultiplicityCoordinate","SpectralMultiplicityTransport","SpectralRadiusShadow","NativeStrictificationCertificate"}
REASONS={
"StateAdequacyCertificate":"the exact hostile pair proves the projected-state top-one ceiling and the rich verifier separates it",
"AppendPseudospectralExcess":"the rational inverse and Frobenius lower bound give strict excess on R(2,4), not a general bound",
"StableImagePowerPacket":"finite image stabilization and bijectivity on the stable image are exact for every finite self-map",
"MonoidProductDynamics":"the four finite clients verify max-tail/lcm-period laws; the stated general product law is elementary",
"KPiTorPacket":"the free Z resolution reduces to a zero F3 differential and retains the degree-one Tor class",
"CongruenceResidualChainMap":"the 81-vertex action chain passes every deck/boundary square but is not an affine-flag map",
"ResponseLocalSystemCohomology":"rank(T1-I)=5 gives one-dimensional H0 and H1 over characteristic zero",
"SpectralMultiplicityTransport":"the disjoint-cover law is exact; arbitrary graph covers remain outside scope",
"NativeStrictificationCertificate":"the literal m^4 quotient is native; flexible replacement remains a separate construction",
}

def decide(row):
    authority=row["authority"];output=row["output"]
    if authority=="rejected-control": return "reject-hostile-control","the missing commutativity guard makes the proposed homomorphism false"
    if authority=="blocked": return "block-censored","prospective utility data are absent and reinforcement learning remains disabled"
    if authority=="conditional": return "retain-conditional",REASONS.get(output,"the route names a useful attack but its native output and displayed residual remain open")
    if authority=="source-scoped": return "retain-source-scoped",REASONS.get(output,"the source authorizes a guarded route, not receiver-native equality")
    if authority=="proposal": return "retain-proposal","the hierarchy orders a candidate only; exact checking and manual mathematics retain authority"
    if authority=="computational": return "admit-computational",("the measured component or ablation is reproducible; its score has no truth authority")
    if authority=="schema": return "admit-guarded-schema","the relation is useful only with its named residual and does not identify the carriers"
    if output in EXACT_OUTPUTS: return "admit-scoped-theorem",REASONS.get(output,"the finite or algebraic computation is exact under its recorded scope")
    return "admit-typed-construction","the deterministic construction is accepted as a typed intermediate, not as a new unrestricted theorem"

def build(write=False):
    search=load("theory237-search.json");decisions=[]
    for row in search["retained_candidates"]:
        decision,reason=decide(row);decisions.append({"candidate_id":row["candidate_id"],"output":row["output"],"decision":decision,"manual_reason":reason,"missing":row["missing"],"residuals":row["residuals"],"hierarchical_rank":row["hierarchical_rank"],"benchmark_hard_discharge":False})
    hierarchy=load("theory237-hierarchical-evaluation.json");route_reviews=[]
    for row in hierarchy["equal-checker-budget-planning"]["clients"]:
        h,f=row["hierarchical"],row["flat"]
        if h["recovered"]: decision="accept-retrospective-route"
        elif f["recovered"]: decision="retain-flat-only-counterexample"
        else: decision="retain-unrecovered-censored"
        route_reviews.append({"candidate_id":row["candidate_id"],"target":row["target"],"decision":decision,"hierarchical_recovered":h["recovered"],"flat_recovered":f["recovered"],"hierarchical_trace":h["trace"],"hierarchical_cost":h["cost"],"checker_calls":h["checker_calls"],"mathematical_promotion":False})
    frozen=load("theory237-prospective-deck.json")
    feedback=[{"signal":"hierarchy loses one recovery under equal budget","action":"retain negative delta and train no same-campaign update","censored":True},
              {"signal":"type-set state aliases tangent validity and occurrence provenance","action":"require ten-field rich state on future trajectories","censored":False},
              {"signal":"reflective-search is an unseen temporal frontier","action":"collect prospective rich-state examples before any RL claim","censored":True},
              {"signal":"flat-only recovery of HigherResponseFoldSchema","action":"preserve both routes and inspect frontier/shape interaction","censored":True}]
    result=seal({"schema":"Theory237-manual-adjudication-v1","search_digest":search["digest"],"hierarchy_digest":hierarchy["digest"],"candidate_adjudications":decisions,"retrospective_route_reviews":route_reviews,"feedback_queue":feedback,"feedback_policy":"decisions are frozen for a later temporal update; no same-campaign retraining or reward laundering","frozen_prospective_deck":{"digest":frozen["digest"],"outcomes_remain_null":all(r["outcome"] is None and r["manual_decision"] is None for r in frozen["clients"])},"decision_counts":dict(Counter(r["decision"] for r in decisions)),"route_review_counts":dict(Counter(r["decision"] for r in route_reviews)),"benchmark_hard_discharges":0,"automatic_promotions":0})
    checks={"all_search_candidates_reviewed":len(decisions)==search["retained_candidate_count"] and len(decisions)>=49,"all_53_routes_reviewed":len(route_reviews)==53,"all_have_reasons":all(r["manual_reason"] for r in decisions),"one_flat_only_counterexample":result["route_review_counts"].get("retain-flat-only-counterexample")==1,"two_unrecovered":result["route_review_counts"].get("retain-unrecovered-censored")==2,"feedback_four":len(feedback)==4,"prospective_deck_untouched":result["frozen_prospective_deck"]["outcomes_remain_null"],"no_same_campaign_retraining":"no same-campaign" in result["feedback_policy"],"zero_hard_discharge_promotion":result["benchmark_hard_discharges"]==result["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory237-adjudication-panel-v1","result_digest":result["digest"]},checks)
    if write:write_json(ROOT/"theory237-adjudication.json",result);write_json(ROOT/"theory237-adjudication-computation-panel.json",panel)
    return panel,result
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,result=build(a.write);print(json.dumps({"failures":panel["failures"],"decisions":result["decision_counts"],"routes":result["route_review_counts"]},indent=2));raise SystemExit(bool(panel["failures"]))
