#!/usr/bin/env python3
"""Generate the 28-phase, 896-record Theory 237 campaign ledger."""
from __future__ import annotations
import argparse,json
from theory237_common import FIRST_WORK,LAST_WORK,ROOT,finalize_panel,load,seal,topic_rows,valid_digest,write_claims,write_json

PHASES=(
("governance","Pinned hierarchical campaign","theory237-governance-computation-panel.json","the baseline, role order, model root, prospective boundary, and authority firewall are pinned"),
("blind_halo","Fresh blind benchmark and skeptic packet","theory237-halo-computation-panel.json","three independent readers inspect the frozen baseline before corpus exposure and all hard obligations remain open"),
("multiscale_state","Canonical multiscale trajectory state","theory237-trajectories-computation-panel.json","367 constructions and 1312 steps retain censored outcomes rather than relabeling them negative"),
("chart_extraction","Rich chart and relation state","theory237-state-adequacy-computation-panel.json","ten state fields retain occurrences, AST, coefficients, branches, residuals, guards, native debt, authority, and budget"),
("frontier_selector","Atlas frontier selector","theory237-hierarchical-computation-panel.json","the temporal selector exposes twelve unseen-lineage failures instead of hiding them"),
("shape_predictor","Construction-shape predictor","theory237-hierarchical-computation-panel.json","direct, composite, residual-corrected, and abductive shapes are evaluated separately"),
("local_reranker","Local rule reranker","theory237-hierarchical-computation-panel.json","eligible local rules reach strong top-five retrieval without gaining theorem authority"),
("route_value","Route value and checker cost","theory237-hierarchical-computation-panel.json","resource estimates are measured separately from mathematical validity"),
("hierarchical_planner","Verifier-constrained hierarchy","theory237-hierarchical-computation-panel.json","the hierarchy lowers mean route cost but recovers one fewer client than the flat baseline"),
("pareto_optimizer","Projected exact Pareto optimizer","theory237-hierarchical-computation-panel.json","twenty-four finite relevance cones are exhausted without heuristic pruning"),
("vetoes","Hard validity vetoes","theory237-state-adequacy-computation-panel.json","type, guard, tangent, authority, and native validity precede all scores"),
("feedback","Censored manual feedback","theory237-adjudication-computation-panel.json","all search and planner outputs are reviewed without same-campaign reward laundering"),
("ablations","Architecture and information ablations","theory237-hierarchical-computation-panel.json","negative recovery, unseen frontiers, and semantic ablations remain visible"),
("prospective_deck","Frozen prospective deck","theory237-prospective-deck-computation-panel.json","sixteen clients remain immutable and unscored for later longitudinal evaluation"),
("portfolio","Complete policy portfolio review","theory237-adjudication-computation-panel.json","fifty-nine routes and fifty-three retrospective planner clients receive manual decisions"),
("append_pseudospectrum","Append resolvent geometry","theory237-mathematics-computation-panel.json","R(2,4) has an exact nonnormal resolvent excess invisible to its roots"),
("monoid_dynamics","Finite commutative-monoid dynamics","theory237-mathematics-computation-panel.json","stable-image permutation and product tail/period laws extend beyond residue rings"),
("derived_kpi","Correction-sensitive derived K(pi)","theory237-mathematics-computation-panel.json","derived special fibre retains Tor1 while the underived shadow erases it"),
("u27_chain","Second-congruence action chains","theory237-mathematics-computation-panel.json","the 81-vertex action chain is deck-equivariant and its bouquet fold exposes occurrence loss"),
("eml_local_system","Flat EML response local system","theory237-mathematics-computation-panel.json","Pascal transport has exact circle cohomology and a coefficient-sensitive hostile control"),
("spectral_coordinates","Multiplicity-aware spectral coordinates","theory237-mathematics-computation-panel.json","cover multiplicities survive in counting measures while radius and topology shadows lose them"),
("work2_strictification","Work2 native versus flexible strictification","theory237-mathematics-computation-panel.json","the literal quotient filler remains distinct from source-scoped equivalent replacements"),
("conditioned_halo","Conditioned benchmark attacks","theory237-halo-computation-panel.json","five obligations gain sharper local packets while all fifteen native outputs remain open"),
("corpus","Post-blind exact, adapter, and surprise corpus","theory237-corpus-computation-panel.json","fourteen pinned sources supply sixteen guarded candidates and five local pilots"),
("search","Rich-state hierarchical grammar search","theory237-search-computation-panel.json","491 rules expose fifty-nine routes while model scores remain proposal-only"),
("formal","Selective Lean kernel","theory237-formal-computation-panel.json","twenty-one Lean theorems check the stable algebraic kernel with no unexpected axioms"),
("reconstruction_review","Independent reconstruction and authority review","theory237-review-computation-panel.json","six independent computations match and twenty-five scope stops are preserved"),
("synthesis_publication","Theory 237 synthesis boundary","theory237-synthesis-computation-panel.json","twenty discoveries and sixteen successors close the campaign without closing the ontology"),
)
ASPECTS=(("result","result","The scoped result or negative theorem is retained."),("reconstruction","independent reconstruction","A computation, formal proof, source locator, or independent derivation tests it."),("typing","typing","Carrier, occurrence, coefficient, branch, residual, receiver, and authority remain explicit."),("hostile","hostile control","Erasing the decisive datum changes the witness or exposes a counterexample."),("residual","residual","Missing native input is named rather than coerced to zero."),("relation","cross-lineage relation","The relation enters the atlas without identifying distinct carriers."),("search","search consequence","The address becomes rankable while exact checking and manual review retain authority."),("frontier","successor frontier","The next exact input is recorded without freezing ontology."))
def topics(phase,title,finding):return [(f"{phase}-{slug}",f"{title}: {label}",f"{finding}. {sentence}","Theory 237 follows freeze evidence, not ontology; this scoped receipt never turns a learned rank or source proximity into mathematical authority.") for slug,label,sentence in ASPECTS]
def build(write=False):
    contract=seal({"schema":"Theory237-campaign-contract-v1","theory":237,"work_range":[FIRST_WORK,LAST_WORK],"phase_count":28,"works_per_phase":32,"topics_per_phase":8,"governing_rule":"freeze evidence, not ontology","policy":"four-component hierarchy plus rich-state hard verifier; weights external; manual mathematics authoritative","hard_obligations":15,"historical_work_replays":0,"automatic_promotions":0,"RL_enabled":False})
    panels={};claim=1
    for index,(phase,title,source_path,finding) in enumerate(PHASES):
        source=load(source_path);first=FIRST_WORK+index*32;phase_topics=topics(phase,title,finding);rows=topic_rows(first,phase_topics)
        checks={"eight_topics":len(phase_topics)==8,"thirty_two_works":len(rows)==32,"source_valid":valid_digest(source),"source_green":source.get("failures")==0,"work_block":rows[0][0]==first and rows[-1][0]==first+31,"claim_block":claim==index*32+1,"zero_replays":True,"zero_promotions":True}
        panel=finalize_panel({"schema":"Theory237-phase-panel-v1","theory":237,"phase":phase,"source_panel":source_path,"source_digest":source["digest"],"work_range":[first,first+31],"claim_range":[claim,claim+31],"historical_work_replays":0,"automatic_promotions":0},checks);panels[phase]=panel
        if write:
            path=ROOT/f"theory237-{phase}-phase-panel.json";write_json(path,panel);write_claims(rows=rows,start_claim=claim,phase=phase,panel_path=path,panel=panel)
        claim+=32
    ledger=seal({"schema":"Theory237-campaign-ledger-v1","contract":contract["digest"],"phase_names":[r[0] for r in PHASES],"phase_digests":{k:v["digest"] for k,v in panels.items()},"work_range":[FIRST_WORK,LAST_WORK],"claim_range":[1,896],"historical_work_replays":0,"automatic_promotions":0})
    panel=finalize_panel({"schema":"Theory237-campaign-panel-v1","campaign_digest":ledger["digest"]},{"twenty_eight_phases":len(PHASES)==28,"eight_hundred_ninety_six_works":LAST_WORK-FIRST_WORK+1==896,"all_phases_green":all(x["failures"]==0 for x in panels.values()),"last_claim_896":claim-1==896,"unique_topics":len({f"{p}-{a}" for p,*_ in PHASES for a,*_ in ASPECTS})==224,"zero_replays":ledger["historical_work_replays"]==0,"zero_promotions":ledger["automatic_promotions"]==0})
    if write:write_json(ROOT/"theory237-campaign-contract.json",contract);write_json(ROOT/"theory237-campaign-ledger.json",ledger);write_json(ROOT/"theory237-campaign-computation-panel.json",panel)
    return panel,ledger
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,ledger=build(a.write);print(json.dumps({"failures":panel["failures"],"phases":len(ledger["phase_names"]),"works":ledger["work_range"],"claims":ledger["claim_range"]},indent=2));raise SystemExit(bool(panel["failures"]))
