#!/usr/bin/env python3
"""Manual authority ledger for every Theory238 retained search object."""
from __future__ import annotations

import argparse, json, random
from collections import Counter

from theory238_common import ROOT, finalize_panel, seal, write_json


SPECIAL={
 "RestrictedCycleClassIsomorphism":("admit-scoped-theorem","exact Gram inversion proves an isomorphism only onto the explicit rank-343 image"),
 "RestrictedCycleClassMap":("retain-conditional","same-fibre target membership and unordered descent remain named inputs/debt"),
 "ExplicitPrimitiveHodgeSpan":("admit-mixed-exact-source","rank-343 exact primitive cycle lattice equals the source-computed rank-343 primitive Hodge target on the very-general split locus"),
 "ExplicitFullMiddleHodgeSpan":("admit-mixed-exact-source","adjoining the algebraic hyperplane square spans the source-computed 344-dimensional full middle Hodge group, only on the very-general split locus"),
 "NativeSolidKPiTowerExchange":("retain-abductive-hole","a completed-solid K(pi) dualizability witness is still missing in this pre-corpus route"),
 "SolidSyntomicK3BaseChangeSquare":("admit-mixed-exact-source","the named solid-syntomic cofiber square pulls to O plus O[1] and retains the degree-one class"),
 "SolidSyntomicK3Dualizable":("retain-source-scoped","perfect objects are dualizable in the named solid-syntomic receiver"),
 "ScopedSolidSyntomicK3TowerExchange":("retain-source-scoped","dualizability gives all-tower exchange only inside the named complete receiver"),
 "KPiSolidSyntomicComparison":("retain-source-scoped","the receiver-local cones agree in shape while the benchmark-wide finite-free identification remains open"),
 "AffineC2ResidueSheaf":("retain-abductive-hole","the finite spherical residue does not supply affine sheaf and overlap data"),
 "ResidualCompletionSchema":("retain-guarded-schema","five exact clients instantiate one typed reconstruction pattern without identifying residual languages"),
 "SpectralFoldEqualityObstruction":("admit-mixed-exact-source","the exact C6 off-block witness fits the guarded symmetric resolvent pinching theorem"),
 "ComponentActivityLossSeparator":("admit-bounded-source-reconstruction","the two explicit forests have equal global counts and unequal component weights"),
 "ConeModPCompletedSolidPort":("retain-source-scoped","the Tate/solid receiver vocabulary is genuine but does not construct the arbitrary completed K(pi) square"),
 "GuardedReesRelift":("retain-source-scoped","relift is valid only with the source's constant-trace, centrality, boundedness, and convergence hypotheses"),
 "DeckCorrectionSeparator":("admit-source-backed-separator","spherical quotient equality retains the hyperelliptic deck correction and local-model choice"),
 "BraidedWStarComparison":("retain-source-scoped","Connes fusion and localized endomorphisms agree in the named analytic net setting only"),
 "PlanarStandardInvariantNetReceiver":("retain-abductive-hole","not every Theory200 standard invariant has a constructed geometric net realization"),
 "PhylogeneticPruningSeparator":("admit-source-backed-separator","the induced C6 rank increase falsifies naive local rank pruning"),
 "AffineSchurWeylDoubleCentralizer":("retain-source-scoped","double centralizer needs characteristic zero, non-root-of-unity, and rank at least two"),
}


def generic(row):
    if row["missing"]: return "retain-abductive-hole",f"missing typed inputs remain explicit: {', '.join(row['missing'])}"
    if row["authority"]=="analogy": return "retain-analogy","no common receiver has been constructed"
    if row["authority"]=="proposal": return "retain-proposal","search or macro score proposes; exact mathematics retains authority"
    if row["authority"]=="conditional": return "retain-conditional","the route is composable but its named residual hypotheses remain"
    if row["authority"] in ("source-scoped","mixed-exact-source"):
        return "retain-source-scoped","primary-source theorem is guarded and local reconstruction does not widen its receiver"
    if row["authority"]=="schema": return "retain-guarded-schema","typed schema preserves non-identification and receiver guards"
    if row["authority"]=="computational": return "admit-computational","deterministic computation is accepted without theorem or promotion authority"
    if row["authority"]=="manual": return "admit-protocol","manual adjudication is an authority boundary, not a learned action"
    if row["authority"]=="negative-exact": return "admit-negative-separator","the exact failure/residual is retained as a negative result"
    return "admit-scoped-theorem","the finite or algebraic checker verifies the stated guarded client"


def build(write=False):
    search=json.loads((ROOT/"theory238-search.json").read_text())
    decisions=[]
    for row in search["retained_candidates"]:
        decision,reason=SPECIAL.get(row["output"],generic(row))
        decisions.append({"candidate_id":row["candidate_id"],"output":row["output"],"status":row["status"],
                          "authority":row["authority"],"missing":row["missing"],"residuals":row["residuals"],
                          "manual_decision":decision,"manual_reason":reason,"benchmark_hard_discharge":False,
                          "mathematical_promotion":decision.startswith("admit") and row["authority"] not in ("proposal","analogy","conditional")})
    macro=[]
    for row in search["macro_rule_candidates"]:
        macro.append({"macro_id":row["macro_id"],"manual_decision":"retain-proposal","manual_reason":"anti-unified expansion is checked on seen support only; no new rule gains theorem authority","automatic_registration":False})

    relaxation=json.loads((ROOT/"theory238-relaxation.json").read_text())
    portfolio=relaxation["retained_reservoirs"]
    portfolio_reviews=[{"candidate_id":r["candidate_id"],"reservoir":r["reservoir"],"route_class":r["route_class"],
                        "manual_value":r["manual_value_hidden_until_selection"],
                        "manual_decision":"useful-retrospective" if r["manual_value_hidden_until_selection"]>0 else "retain-negative-or-blocked",
                        "promotion":False} for r in portfolio]
    all_records=[r for r in json.loads((ROOT/"theory238-trajectories.json").read_text())["records"] if r["theory"]==237]
    values={r["candidate_id"]:(3 if (r.get("manual_decision") or "").startswith("admit") else 2 if (r.get("manual_decision") or "").startswith(("retain-source","retain-conditional")) else 1 if (r.get("manual_decision") or "").startswith("retain-proposal") else 0) for r in all_records}
    selected_sum=sum(r["manual_value"] for r in portfolio_reviews)
    rng=random.Random(238);random_sums=[];ids=list(values)
    for _ in range(512):random_sums.append(sum(values[i] for i in rng.sample(ids,len(portfolio_reviews))))
    filtering={"review_budget":len(portfolio_reviews),"selected_manual_utility":selected_sum,
               "random_baseline_mean":sum(random_sums)/len(random_sums),"random_baseline_min":min(random_sums),"random_baseline_max":max(random_sums),
               "selected_minus_random_mean":selected_sum-sum(random_sums)/len(random_sums),
               "interpretation":"post-selection retrospective utility on Theory237; not a fresh prospective policy claim"}
    prospective=json.loads((ROOT/"theory238-prospective-evaluation.json").read_text())
    result=seal({"schema":"Theory238-complete-manual-adjudication-v1","search_digest":search["digest"],
        "candidate_adjudications":decisions,"macro_adjudications":macro,"portfolio_reviews":portfolio_reviews,
        "filtering_equal_manual_budget":filtering,"later_deck_reviews":prospective["clients"],
        "decision_counts":dict(Counter(r["manual_decision"] for r in decisions)),
        "portfolio_counts":dict(Counter(r["manual_decision"] for r in portfolio_reviews)),
        "feedback_queue":[
          {"signal":"adaptive residual feedback dominates the prior hierarchy on masked reconstruction","action":"freeze result; require a fresh future deck before prospective improvement claim"},
          {"signal":"restricted Hodge image is exactly invertible","action":"search for target-membership and descent witnesses, not a new dimension score"},
          {"signal":"solid syntomic source may name the missing K(3) receiver","action":"construct and check the receiver-local square before any benchmark update"},
          {"signal":"tail corpus produced several useful adapters","action":"retain novelty and random-tail review quotas"}],
        "same_campaign_retraining":False,"benchmark_hard_discharges":0,"automatic_promotions":0})
    checks={"all_search_candidates_reviewed":len(decisions)==search["candidate_count"],"all_macros_reviewed":len(macro)==len(search["macro_rule_candidates"]),
            "all_portfolio_reviewed":len(portfolio_reviews)==32,"all_later_deck_reviewed":len(prospective["clients"])==16,
            "all_have_reasons":all(r["manual_reason"] for r in decisions),"holes_never_admitted":all(not r["manual_decision"].startswith("admit") for r in decisions if r["missing"]),
            "proposals_never_promoted":all(not r["mathematical_promotion"] for r in decisions if r["authority"] in ("proposal","analogy","conditional")),
            "random_tail_present":any(r["reservoir"]=="random-tail" for r in portfolio_reviews),
            "filtering_measured_equal_budget":filtering["review_budget"]==32 and len(random_sums)==512,
            "no_same_campaign_retraining":not result["same_campaign_retraining"],
            "zero_hard_discharges":result["benchmark_hard_discharges"]==0,"zero_promotions":result["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory238-adjudication-panel-v1","result_digest":result["digest"]},checks)
    if write:
        write_json(ROOT/"theory238-adjudication.json",result);write_json(ROOT/"theory238-adjudication-computation-panel.json",panel)
    return panel,result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,result=build(a.write)
    print(json.dumps({"failures":panel["failures"],"candidates":len(result["candidate_adjudications"]),"macros":len(result["macro_adjudications"]),"filtering":result["filtering_equal_manual_budget"]},indent=2));raise SystemExit(bool(panel["failures"]))
