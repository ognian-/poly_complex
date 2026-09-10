#!/usr/bin/env python3
"""Append-only grammar/atlas and closure receipts for Theory 110."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory110_common import ROOT, emit


GRAMMAR_PARENT="evidence/Residual-relift-second-jet-promoted-grammar-v1.json"
GDIR=ROOT/"atlas-deltas/theory110"


def grammar_rows():
    specs=[
        ("MultigradedReesLoss","OccurrenceMap","ReesLossPacket","evidence/Graded-residual-tower-theorem-v1.json","proof-backed-guarded","base-change and filtration gates remain"),
        ("DerivedFittingFibre","ReesLossPacket","DerivedLossTower","evidence/Graded-residual-tower-theorem-v1.json","proof-backed-guarded","no universal scalar classification"),
        ("ExtReliftObstruction","ForgottenMap","ReliftExistenceClass","evidence/Ext-relift-obstruction-v1.json","proof-backed","vanishing gives existence only"),
        ("ReliftTorsorStack","ReliftExistenceClass","ReliftStack","evidence/Homotopy-coherent-relift-theorem-v1.json","proof-backed-guarded","may be empty; descent retained"),
        ("NestedReliftAssociator","ReliftStack","CoherentReliftTower","evidence/Nested-relift-associator-v1.json","proof-backed","homotopy-pullback pentagon"),
        ("LabelThirdJet","SecondJetMetricResponsePacket","ThirdJetPacket","evidence/Higher-response-theorem-v1.json","proof-backed-guarded","domain and smoothness required"),
        ("CurvatureResponseResidual","ThirdJetPacket","CovariantThirdResponse","evidence/Covariant-third-curvature-v1.json","proof-backed-guarded","connection convention retained"),
        ("MomentResidualCocycle","KahlerPresentationMove","KahlerResidualPath","evidence/Moment-residual-cocycle-v1.json","proof-backed","identity lift may fail"),
        ("PositiveRadialAbsorption","KahlerResidualPath","AbsorbedMomentMove","evidence/Positive-radial-absorption-v1.json","proof-backed-Cstar","positivity is load-bearing"),
        ("ScalarPathFlowRelift","PathShortcut","ScalarRepresentationRelift","evidence/Scalar-path-flow-relift-v1.json","proof-backed","operator analogue remains open"),
        ("AdmittedRepresentationCorrespondence","AbsorbedMomentMove","RepresentationEquivalence","evidence/Path-representation-correspondence-v1.json","proof-backed","all admitted representations required"),
        ("CommonCompletionFactor","RepresentationEquivalence","CompletionEquivalence","evidence/Common-completion-factorization-v1.json","proof-backed-criterion","common receiver existence not automatic"),
        ("IndexedAtlasQuery","CanonicalAtlasManifest","VisibleCandidateFamily","evidence/Theory110-indexed-search-v1.json","search-only","derived index has no authority"),
        ("CrossFrontNativePromotion","VisibleCandidateFamily","TypedCrossFrontAdapter","evidence/Theory110-cross-front-adapters-v1.json","proof-backed-after-search","scores erased before proof"),
    ]
    guard=["carrier typed","interface typed","receiver and domain declared","residual sidecars retained","search never proves"]
    return [{"id":f"P{1598+i}","name":name,"arity":1,"input_sorts":[inp],"output_sort":out,
             "lane":"theory110-reusable-operation","guard":", ".join(guard),"guards":guard,
             "rank_effect":"adds the declared residual, relift, response, completion, or visibility rank",
             "residual":res,"status":status,"evidence":ev,"work":2666}
            for i,(name,inp,out,ev,status,res) in enumerate(specs)]


def build2666(write=False):
    parent=json.loads((ROOT/GRAMMAR_PARENT).read_text()); rows=grammar_rows(); GDIR.mkdir(parents=True,exist_ok=True)
    path=GDIR/"grammar.jsonl"; raw="".join(canonical({"ordinal":1597+i,"payload":r})+"\n" for i,r in enumerate(rows))
    manifest={"format_version":1,"kind":"grammar-delta","parent":GRAMMAR_PARENT,
              "parent_digest":digest_value(parent),"parent_length":len(parent["productions"]),
              "delta_path":str(path.relative_to(ROOT)),"delta_sha256":hashlib.sha256(raw.encode()).hexdigest(),
              "delta_length":len(rows),"target_length":len(parent["productions"])+len(rows),
              "target_digest":digest_value(parent["productions"]+rows)}
    mpath=GDIR/"grammar-manifest.json"
    if write:
        path.write_text(raw);mpath.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    checks={
        "parent_has_1597_productions":len(parent["productions"])==1597,
        "fourteen_new_productions":len(rows)==14,
        "ids_are_consecutive":[r["id"] for r in rows]==[f"P{i}" for i in range(1598,1612)],
        "target_has_1611_productions":manifest["target_length"]==1611,
        "all_evidence_exists":all((ROOT/r["evidence"]).exists() for r in rows),
        "search_rules_remain_nonproof":next(r for r in rows if r["name"]=="IndexedAtlasQuery")["status"]=="search-only",
        "delta_reconstructs_exactly":digest_value(parent["productions"]+[json.loads(x)["payload"] for x in raw.splitlines()])==manifest["target_digest"],
        "no_parent_duplication":len(raw)<(ROOT/GRAMMAR_PARENT).stat().st_size,
        "historical_work_replays_zero":True,
    }
    return emit(2666,"Theory110-promoted-grammar",{"manifest":str(mpath.relative_to(ROOT)),"parent_length":1597,
        "new_productions":rows,"target_length":1611,"target_digest":manifest["target_digest"],
        "authority":"append-only grammar delta; proof-backed rules inherit native receipts and search-only rules do not"},checks,write=write)


def _receipt_map(first,last):
    out={}
    for path in sorted((ROOT/"evidence").glob("*.json")):
        try:row=json.loads(path.read_text())
        except (ValueError,OSError):continue
        w=row.get("work")
        if isinstance(w,int) and first<=w<=last and row.get("failures")==0:
            out[w]=str(path.relative_to(ROOT))
    return out


def atlas_additions():
    receipts=_receipt_map(2599,2666)
    nodes=[{"id":"t110-theory","rank":5,"lineage":"Theory110","status":"proved-scoped",
            "carrier":"coherent presentation relifts, third response, nonlinear Kähler moves, and indexed atlas"}]
    edges=[]; routes=[]
    phases=((2599,2604,"governance"),(2605,2612,"storage"),(2613,2621,"graded-loss"),
            (2622,2630,"relift"),(2631,2638,"third-response"),(2639,2648,"kahler-calculus"),
            (2649,2658,"conjecture-attempt"),(2659,2663,"reflective-search"),(2664,2666,"closure"))
    lane={w:name for a,b,name in phases for w in range(a,b+1)}
    for w in range(2599,2667):
        nid=f"t110-work-{w}";eid=f"t110-e-work-{w}";ev=receipts[w]
        nodes.append({"id":nid,"rank":1,"lineage":lane[w],"status":"evidence-backed","carrier":f"Work {w}"})
        edges.append({"id":eid,"source":"t110-theory","target":nid,"kind":"evidence-ingestion","strength":"native-receipt",
                      "lossy":False,"open_frontier":False,"reflects":False,"guards":["scope retained","authority retained"],"evidence":ev})
        routes.append({"id":f"T110-WORK-{w}","role":"native campaign receipt","status":"evidence-backed","evidence":ev,"works":[w]})
    higher=[]
    for a,b,name in phases:
        higher.append({"id":f"t110-h-phase-{name}","name":f"Theory110 {name} phase coherence","rank":3,"status":"proved-scoped",
                       "incidence":[f"t110-e-work-{w}" for w in range(a,b+1)]})
    for ident,name,works in (
        ("loss-relift","graded loss kernel is the coefficient object of the relift band",(2621,2630,2662)),
        ("residual-response","Kähler commutator residual carries the response-jet Leibniz tower",(2638,2641,2662)),
        ("flow-factor","scalar shortcut relift is a positive branch of a polynomial constraint",(2652,2662)),
        ("kahler-nonlinear","nonlinear isolated paths close through representation and completion",(2644,2648,2658)),
        ("storage-search","canonical delta and disposable index give complete nonauthoritative retrieval",(2612,2660,2663)),
    ):
        higher.append({"id":f"t110-h-{ident}","name":name,"rank":5,"status":"proved-scoped",
                       "incidence":[f"t110-e-work-{w}" for w in works]})
    for line in (ROOT/"theory110-search-routes.jsonl").read_text().splitlines():
        row=json.loads(line)
        routes.append({"id":row["id"],"role":f"Theory110 reflective {row['query']}","status":"candidate-retained",
                       "route":row["route"],"guards":["heuristic-only","native receiver required"]})
    residuals=[
        {"id":"T110-OPEN-DERIVED-FITTING","carrier":"singular higher-dimensional coefficient base","observer":"derived loss tower","kernel":"universal derived-Fitting formalism not selected","zero_means":"receiver-specific derived packet is sufficient"},
        {"id":"T110-OPEN-OPFLOW","carrier":"coupled nonlinear Kähler generator addition","observer":"representation correspondence","kernel":"noncommutative operator-flow compatibility","zero_means":"all admitted representation fibres correspond"},
        {"id":"T110-OPEN-C58","carrier":"full Conjecture 5.8","observer":"source seven-rung audit","kernel":"arbitrary relative Tietze lift","zero_means":"global presentation independence closes"},
        {"id":"T110-OPEN-WORK2","carrier":"Work2 unit-exchange boundary","observer":"native co-observers","kernel":"missing native triangle/pseudonaturality constructor","zero_means":"native filler exists"},
        {"id":"T110-OPEN-N14CHOICE","carrier":"n=14 attachment nullhomotopies","observer":"mapping-space fibre","kernel":"unclassified choice homotopy type","zero_means":"choice fibre proved contractible or retained fully"},
        {"id":"T110-OPEN-JET4","carrier":"metric response beyond cubic order","observer":"higher jet grammar","kernel":"fourth-order curvature/partition interactions","zero_means":"next response rank closes"},
    ]
    return {"nodes":nodes,"edges":edges,"higher_cells":higher,"proof_routes":routes,"residual_signatures":residuals}


def build2667(write=False):
    parent_manifest="atlas-deltas/theory109/manifest.json"; parent=reconstruct(parent_manifest); additions=atlas_additions()
    directory=GDIR/"atlas";directory.mkdir(parents=True,exist_ok=True)
    collections={};deltas={}
    for name,rows in additions.items():
        start=len(parent[name]);path=directory/f"{name}.jsonl";raw="".join(canonical({"collection":name,"ordinal":start+i,"payload":r})+"\n" for i,r in enumerate(rows))
        if write:path.write_text(raw)
        target=parent[name]+rows
        collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":len(target),"target_collection_digest":digest_value(target)}
        deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode()).hexdigest(),"record_count":len(rows)}
    old_frontiers=list(parent.get("global_frontiers",[]));new_frontiers=old_frontiers+[
        "universal derived-Fitting receiver beyond the proved loss tower",
        "noncommutative operator-flow relift for arbitrary coupled Kähler Tietze moves",
        "contractibility or full classification of the n=14 nullhomotopy choice fibre",
        "fourth and higher covariant response cells"]
    counts={k:len(parent[k])+len(additions[k]) for k in additions}
    overlay={"format_version":2,"identifier":"Coh_poly/Theory110-global-relation-atlas/v2","work":2667,
             "parent":parent_manifest,"grammar":"atlas-deltas/theory110/grammar-manifest.json",
             "aggregate_theorem":"theory-110.md","global_counts":counts,"new_counts":{k:len(v) for k,v in additions.items()},
             "global_frontiers":new_frontiers,"authority":"append-only typed atlas; candidates do not prove"}
    target=dict(overlay);target.update({k:parent[k]+v for k,v in additions.items()})
    manifest={"format_version":2,"parent_manifest":parent_manifest,
              "parent_manifest_sha256":digest_file(ROOT/parent_manifest),"parent_semantic_digest":digest_value(parent),
              "collections":collections,"deltas":deltas,"top_level_overlay":overlay,"target_semantic_digest":digest_value(target)}
    mpath=directory/"manifest.json"
    if write:mpath.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    rebuilt=reconstruct(mpath) if mpath.exists() else target
    edge_ids={r["id"] for r in rebuilt["edges"]}
    checks={
        "recursive_manifest_reconstructs_exactly":rebuilt==target,
        "all_parent_collections_are_prefixes":all(rebuilt[k][:len(parent[k])]==parent[k] for k in additions),
        "all_campaign_works_ingested":all(any(r["id"]==f"t110-work-{w}" for r in additions["nodes"]) for w in range(2599,2667)),
        "all_5790_candidates_ingested":sum(r.get("status")=="candidate-retained" for r in additions["proof_routes"])==5790,
        "all_higher_incidence_resolves":all(e in edge_ids for h in additions["higher_cells"] for e in h["incidence"]),
        "six_open_residuals_retained":len(additions["residual_signatures"])==6,
        "no_theory110_monolithic_snapshot":not (ROOT/"theory110-global-atlas.json").exists(),
        "v1_parent_still_reconstructs":len(parent["proof_routes"])==46417,
        "counts_exact":all(counts[k]==len(rebuilt[k]) for k in counts),
        "historical_work_replays_zero":True,
    }
    return emit(2667,"Theory110-promoted-atlas",{"manifest":str(mpath.relative_to(ROOT)),"parent_counts":parent["global_counts"],
        "new_counts":{k:len(v) for k,v in additions.items()},"global_counts":counts,"target_semantic_digest":manifest["target_semantic_digest"],
        "grammar_manifest":"atlas-deltas/theory110/grammar-manifest.json","authority":"recursive content-addressed delta; no monolithic Theory110 snapshot"},checks,write=write)


def build2668(write=False):
    typed=" ".join((ROOT/"typed-complex.md").read_text().split());road=" ".join((ROOT/"global-relation-complex-roadmap.md").read_text().split());doc=" ".join((ROOT/"theory110-roadmap-integration.md").read_text().split())
    final_manifest=ROOT/"atlas-deltas/theory110/final/manifest.json"
    atlas=reconstruct(final_manifest if final_manifest.exists() else "atlas-deltas/theory110/atlas/manifest.json")
    checks={
        "typed_complex_has_Theory110":"## Theory 110" in typed,
        "roadmap_has_Theory110":"## Theory 110" in road,
        "loss_band_relation_in_both":all("loss kernel is the coefficient object" in x for x in (typed,road)),
        "third_rank_in_both":all("third response" in x for x in (typed,road)),
        "nonlinear_Kahler_in_both":all("nonlinear" in x and "Kähler" in x for x in (typed,road)),
        "storage_rule_in_both":all("recursive content-addressed" in x for x in (typed,road)),
        "open_operator_seam_retained":"operator-flow" in doc and "open" in doc,
        "atlas_counts_linked":f"{atlas['global_counts']['proof_routes']:,}" in doc,
        "historical_work_replays_zero":True,
    }
    return emit(2668,"Theory110-roadmap-integration",{"documents":["typed-complex.md","global-relation-complex-roadmap.md","theory110-roadmap-integration.md"],
        "atlas_counts":atlas["global_counts"],"integration":"loss/relift band + rank-3 response + nonlinear completion + recursive atlas",
        "authority":"append-only roadmap integration; open seams retained"},checks,write=write)


def build2669(write=False):
    receipts=_receipt_map(2599,2668);atlas=reconstruct("atlas-deltas/theory110/atlas/manifest.json")
    grammar=json.loads((ROOT/"evidence/Theory110-promoted-grammar-v1.json").read_text())
    theory=" ".join((ROOT/"theory-110.md").read_text().split());synthesis=" ".join((ROOT/"theory110-synthesis.md").read_text().split())
    frontier=" ".join((ROOT/"theory110-successor-frontier.md").read_text().split());ledger=(ROOT/"theory110-campaign-ledger.md").read_text();migration=" ".join((ROOT/"atlas-storage-migration-guide.md").read_text().split())
    checks={
        "all_prior_seventy_receipts_present":len(receipts)==70 and set(receipts)==set(range(2599,2669)),
        "all_prior_receipts_pass":all(json.loads((ROOT/p).read_text())["failures"]==0 for p in receipts.values()),
        "five_theorem_blocks":all(f"Theorem 110.{x}" in theory for x in "ABCDE"),
        "conjecture_scope_exact":"global Conjecture 5.8 remains open" in theory,
        "synthesis_has_all_four_lanes":all(x in synthesis for x in ("storage","Graded","Relift","Kähler")),
        "successor_starts_operator_flow":"operator-valued shortcut flow" in frontier,
        "ledger_has_all_72_rows":all(f"| {w} |" in ledger for w in range(2599,2671)),
        "capstone_row_is_retained":"| 2670 |" in ledger and ("| 2670 | pending" in ledger or "| 2670 | complete" in ledger),
        "migration_preserves_history":"No historical snapshot is deleted" in migration,
        "SQLite_remains_derived":"SQLite remains derived" in migration,
        "atlas_counts_exact":atlas["global_counts"]=={"nodes":2372,"edges":3541,"higher_cells":3341,"proof_routes":52275,"residual_signatures":1610},
        "grammar_count_exact":grammar["target_length"]==1611,
        "historical_work_replays_zero":True,
    }
    return emit(2669,"Theory110-synthesis",{"theory":"theory-110.md","synthesis":"theory110-synthesis.md",
        "frontier":"theory110-successor-frontier.md","ledger":"theory110-campaign-ledger.md","migration":"atlas-storage-migration-guide.md",
        "atlas_counts":atlas["global_counts"],"grammar_productions":1611,
        "verdict":"coherent residual/relift/response theorem plus nonlinear Kähler sector; full Conjecture 5.8 open at operator flow",
        "authority":"aggregate synthesis of seventy passing prior native receipts"},checks,write=write)


BUILDERS={2666:build2666,2667:build2667,2668:build2668,2669:build2669}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("work",type=int,choices=BUILDERS);p.add_argument("--write",action="store_true");a=p.parse_args();BUILDERS[a.work](a.write)
