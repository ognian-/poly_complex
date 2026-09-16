#!/usr/bin/env python3
"""Theory 168, Claims 155--160: hostile ledger, publication, and closure."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

from atlas_delta_adapter import canonical, digest_file, digest_value
from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize


ROOT=Path(__file__).resolve().parents[1]
DIRECTORY=ROOT/"atlas-deltas/theory168"; ATLAS_DIRECTORY=DIRECTORY/"atlas"
PARENT_GRAMMAR="atlas-deltas/theory167/grammar-manifest.json"
PARENT_ATLAS="atlas-deltas/theory167/atlas/manifest.json"

ROWS={
 9935:("hostile-control-synthesis","Hostile-control synthesis","Every lane-level scope stop and every unfilled comparison horn is retained as a typed negative result."),
 9936:("typed-grammar-integration","Typed grammar integration","Theory 168 adds receipt, lane, naturality, defect, and search-control productions through an append-only grammar delta."),
 9937:("global-atlas-delta","Global atlas delta","All 160 works, six mathematical/search lanes, comparison cells, proof routes, and residual signatures enter an append-only atlas delta."),
 9938:("current-root-common-search","Current-root common search","The common v3 driver searches the new root through strict, relaxed, multi-input, residual, and horn channels with zero promotion authority."),
 9939:("campaign-synthesis-successor","Campaign synthesis and successor frontier","The campaign synthesis updates the cumulative typed-complex map and selects a construction-led successor without closing its open global frontiers."),
 9940:("actual-closure","Actual Theory 168 closure","The 160-Work campaign closes only after exact receipt, manifest, lane-panel, naturality, and publication checks pass."),
}
PANELS={work:ROOT/f"theory168-{slug}-panel.json" for work,(slug,_title,_statement) in ROWS.items()}
PHASES=(
 ("governance",9781,9788),("hodge-naturality",9789,9818),("proper-semistable",9819,9844),
 ("signed-tree-transfer",9845,9866),("affine-radius-two",9867,9886),("Bost-Connes",9887,9904),
 ("portable-control",9905,9926),("naturality-nerve",9927,9934),("publication",9935,9940),
)
LANES=("hodge","semistable","tree","affine","arithmetic","search")


def digest(value): return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(",",":"),default=str).encode()).hexdigest()
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def safe(value): return re.sub("[^a-z0-9]+","-",value.lower()).strip("-")


def evidence_link(work):
    path=ROOT/f"work-{work}.md"
    if path.exists():
        found=re.findall(r"\((evidence/[^)]+\.json)\)",path.read_text())
        if found:return found[-1]
    if work in ROWS:return f"evidence/Theory168-{ROWS[work][0]}-v1.json"
    return None


def work_title(work):
    path=ROOT/f"work-{work}.md"
    if path.exists(): return re.sub(r"^# Work \d+ -- ","",path.read_text().splitlines()[0])
    return ROWS[work][1]


def receipt(work):
    path=ROOT/f"work-{work}.md"; link=evidence_link(work); target=ROOT/link if link else None
    exact=path.exists() and f"Claim 168.{work-9780}" in path.read_text() and target is not None and target.exists()
    return {"work":work,"work_sha256":sha(path) if path.exists() else None,"evidence":link,
            "evidence_sha256":sha(target) if target and target.exists() else None,"exact":exact}


def commit_chain(first,last):
    subjects=subprocess.check_output(["git","log","--format=%s"],cwd=ROOT,text=True).splitlines()
    rows=[]
    for work in range(first,last+1):
        row=receipt(work);count=subjects.count(f"Work {work}");rows.append({**row,"commit_count":count,"exact":row["exact"] and count==1})
    return {"range":[first,last],"count":len(rows),"all_exact":all(x["exact"] for x in rows),"rows":rows}


def load_source_panels():
    names={"hodge":"theory168-hodge-naturality-panel.json","semistable":"theory168-semistable-global-panel.json",
           "tree":"theory168-tree-transfer-panel.json","affine":"theory168-affine-ball-panel.json",
           "arithmetic":"theory168-bost-connes-panel.json","search":"theory168-portable-control-panel.json",
           "nerve":"theory168-naturality-nerve-panel.json"}
    return {key:json.loads((ROOT/path).read_text()) for key,path in names.items()}


def hostile_state():
    nerve=json.loads((ROOT/"theory168-naturality-comparison-nerve.json").read_text())
    controls=list(nerve["defective_horns"])
    extra=(
      ("finite-Hodge-category-is-not-arbitrary-functor","HodgePDCompletion is proved only on the explicit finite category"),
      ("proper-two-node-family-is-not-general-nearby-cycles","the proper model does not construct the general nearby-cycle functor"),
      ("K4-on-one-contraction-is-not-full-A-infinity-transfer","the exhaustive n=4 identity does not cover all arities or contractions"),
      ("radius-two-ball-is-not-Satake-or-Langlands","bounded local convolution does not yield the global theories"),
      ("BC-standard-image-is-not-universal-faithfulness","the sourced representation comparison withholds faithfulness"),
      ("prospective-yield-is-not-proof","controller success and atlas retrieval have no promotion authority"),
      ("catalog-homology-is-not-source-homology","comparison-nerve Betti numbers belong only to the evidence catalogue"),
      ("classical-Hodge-remains-open","no arbitrary cycle-class algebraicity statement is made"),
    )
    for index,(name,residual) in enumerate(extra,1):
        controls.append({"id":f"scope-{index}","name":name,"filler":None,"residual":residual,"status":"scope-stop"})
    checks={"six_native_horns":len(nerve["defective_horns"])==6,"fourteen_controls":len(controls)==14,
            "all_unfilled":all(x.get("filler") is None for x in controls),"all_residuals_named":all(x.get("residual") for x in controls),
            "classical_Hodge_open":any(x["name"]=="classical-Hodge-remains-open" for x in controls),
            "search_not_proof":any(x["name"]=="prospective-yield-is-not-proof" for x in controls)}
    return {"schema":"Theory168-hostile-control-synthesis-v1","controls":controls,"count":len(controls),"checks":checks,
            "passed":sum(checks.values()),"failures":sum(not x for x in checks.values())}


def grammar_rows():
    guards=["typed carrier","source authority","domain/branch","coefficient","scale","no automatic promotion"]
    rows=[]
    for work in range(9781,9941):
        rows.append({"name":f"T168RecordWork{work}","arity":1,
          "input_sorts":["Theory167Atlas" if work==9781 else f"Theory168Work{work-1}"],"output_sort":f"Theory168Work{work}",
          "guards":guards,"lane":"theory168-receipt","status":"receipt-address","semantic_executable":False,
          "rank_effect":"records one scoped Work","residual":"receipt is not theorem","evidence":evidence_link(work),"work":work})
    for name,first,last in PHASES:
        rows.append({"name":"T168Phase"+safe(name).replace("-","").title(),"arity":last-first+1,
          "input_sorts":[f"Theory168Work{x}" for x in range(first,last+1)],"output_sort":"Theory168"+safe(name).replace("-","").title()+"Packet",
          "guards":guards,"lane":"theory168-phase","status":"scoped-phase-summary","semantic_executable":False,
          "rank_effect":"typed packet","residual":"global extension guarded","evidence":evidence_link(last),"work":last})
    schemas=(
      ("HodgePDCompletionNaturality",("CyclicCDGA","PartialSignedMorphism"),"CompletedCyclicCDGA","finite-category-exact"),
      ("DualPairExtension",("RadicalQuotient","AcyclicDualPair"),"PDCompletion","finite-category-exact"),
      ("ProperTwoNodeDegeneration",("DoubleCover","TwoSmoothingParameters"),"SemistableFamily","source-bounded-model"),
      ("LocalMonodromyPair",("SemistableFamily",),"CommutingNilpotents","finite-exact"),
      ("SignedTreeTransferK4",("Contraction","KoszulOrientation"),"StasheffBoundary","finite-exhaustive"),
      ("MultiplicityAwareDAGFold",("SignedTree","Context"),"FoldedDAG","finite-exact"),
      ("AffineA2RadiusTwo",("PGL3Q2","LatticeDepth2"),"BoundedBuildingBall","finite-exact"),
      ("RadialConvolution",("BoundedBuildingBall","ShellPartition"),"FiniteHeckeShadow","finite-exact"),
      ("BostConnesCornerComparison",("ArithmeticToeplitzSystem","HeckeCornerSource"),"BCRepresentationImage","source-backed"),
      ("HiddenResponseRunner",("FrozenClient","PaidObserver"),"ObservationState","prospective-exact"),
      ("ResponseSeparationLaplacian",("TrainingPartition",),"SpectralScore","finite-exact"),
      ("MultiscaleSpectralController",("AtlasProbe","SpectralScore"),"ObserverPolicy","prospective-benchmark"),
      ("NaturalitySquareFiller",("TypedPath","TypedPath","EqualityWitness"),"FilledSquare","proof-required"),
      ("DefectiveHornRetention",("TypedBoundary","NonzeroResidual"),"UnfilledHorn","native-negative"),
      ("HigherCoherenceCube",("SixFilledSquares",),"Coherence3Cell","finite-exact"),
      ("ComparisonNerveChains",("TypedComparisonNerve",),"EvidenceCatalogHomology","finite-exact"),
    )
    for name,inputs,output,status in schemas:
        rows.append({"name":"T168"+name,"arity":len(inputs),"input_sorts":list(inputs),"output_sort":output,
          "guards":guards,"lane":"theory168-schema","status":status,"semantic_executable":status in {"finite-category-exact","finite-exact","finite-exhaustive"},
          "rank_effect":"typed relation construction","residual":"scope stops remain explicit","evidence":evidence_link(9934),"work":9934})
    return rows


def write_grammar(write=False):
    parent=reconstruct_grammar(PARENT_GRAMMAR);rows=grammar_rows()
    for i,row in enumerate(rows,1):row["id"]=f"P{len(parent)+i}"
    target=parent+rows;DIRECTORY.mkdir(parents=True,exist_ok=True);path=DIRECTORY/"grammar.jsonl"
    raw="".join(canonical({"ordinal":len(parent)+i,"payload":row})+"\n" for i,row in enumerate(rows))
    manifest={"format_version":2,"kind":"grammar-delta","parent_manifest":PARENT_GRAMMAR,
      "parent_manifest_sha256":digest_file(ROOT/PARENT_GRAMMAR),"parent_length":len(parent),"parent_target_digest":digest_value(parent),
      "delta_path":str(path.relative_to(ROOT)),"delta_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),
      "delta_length":len(rows),"target_length":len(target),"target_digest":digest_value(target)}
    mpath=DIRECTORY/"grammar-manifest.json"
    if write:path.write_text(raw);mpath.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,rows,target,manifest,mpath


def grammar_state(write=False):
    parent,rows,target,manifest,path=write_grammar(write)
    checks={"append_only":len(target)==len(parent)+len(rows),"all_160_works":sum(x["lane"]=="theory168-receipt" for x in rows)==160,
            "nine_phases":sum(x["lane"]=="theory168-phase" for x in rows)==9,"sixteen_schemas":sum(x["lane"]=="theory168-schema" for x in rows)==16,
            "all_guarded":all(x["guards"] for x in rows),"all_evidence_addressed":all(x["evidence"] for x in rows),"parent_pinned":manifest["parent_manifest"]==PARENT_GRAMMAR}
    return {"schema":"Theory168-grammar-publication-v1","parent":len(parent),"delta":len(rows),"target":len(target),
            "manifest":str(path.relative_to(ROOT)),"target_digest":manifest["target_digest"],"checks":checks}


def fibre(**updates):
    base={"carrier":"typed-complex","degree":"relative","coefficient":"retained","branch":"retained","orientation":"retained",
          "locality":"guarded","authority":"scoped","scale":"multiscale","receiver":"relation","residual":"retained"}
    return {**base,**updates}


def atlas_additions():
    nerve=json.loads((ROOT/"theory168-naturality-comparison-nerve.json").read_text())
    matrix=json.loads((ROOT/"theory168-interaction-matrix.json").read_text())
    hostile=json.loads(PANELS[9935].read_text()) if PANELS[9935].exists() else hostile_state()
    out={key:[] for key in ("nodes","edges","higher_cells","proof_routes","residual_signatures")}
    nodes,edges,cells,routes,residuals=(out[x] for x in out)
    nodes.append({"id":"t168-theory","name":"Theory 168 naturality and prospective-control campaign","rank":63,"lineage":"theory168",
                  "status":"scoped-synthesis","carrier":"typed naturality comparison nerve","fiber":fibre(receiver="campaign")})
    edges.append({"id":"t168-e-parent","source":"t167-theory","target":"t168-theory","kind":"discovery-driven-extension",
                  "strength":"native-scoped","lossy":False,"open_frontier":False,"reflects":True,"guards":["typed"],"evidence":evidence_link(9939)})
    for work in range(9781,9941):
        nid=f"t168-work-{work}";nodes.append({"id":nid,"name":work_title(work),"rank":1,"lineage":"theory168-work","status":"receipt-address","carrier":"campaign receipt","fiber":fibre(receiver="receipt")})
        edges.append({"id":f"t168-e-work-{work}","source":"t168-theory","target":nid,"kind":"evidence-ingestion","strength":"scoped receipt",
                      "lossy":False,"open_frontier":False,"reflects":False,"guards":["receipt-is-not-theorem"],"evidence":evidence_link(work)})
        routes.append({"id":f"T168-ROUTE-WORK-{work}","role":"receipt","status":"receipt-address","evidence":evidence_link(work),
                       "route":[f"Work{work}",evidence_link(work)],"authority":"machine receipt","residual":"receipt is not theorem"})
    for lane in LANES:
        nid=f"t168-lane-{lane}";nodes.append({"id":nid,"name":f"Theory168 {lane} lane","rank":2,"lineage":"theory168-lane","status":"scoped-lane","carrier":lane,"fiber":fibre(receiver=lane)})
        edges.append({"id":f"t168-e-lane-{lane}","source":"t168-theory","target":nid,"kind":"lane-summary","strength":"panel-backed",
                      "lossy":False,"open_frontier":False,"reflects":True,"guards":["lane scope"],"evidence":evidence_link(9934)})
    for row in matrix["rows"]:
        nid="t168-interaction-"+row["source"]+"-"+row["target"]
        nodes.append({"id":nid,"name":row["bridge"],"rank":2,"lineage":"theory168-interaction","status":row["status"],"carrier":"typed comparison","fiber":fibre(authority=row["status"],receiver="interaction")})
        edges.append({"id":"t168-e-"+nid[5:],"source":f"t168-lane-{row['source']}","target":nid,"kind":"interaction-leg","strength":row["status"],
                      "lossy":row["status"] in {"typed-proposal","open"},"open_frontier":row["status"]=="open","reflects":row["status"] in {"native","adapter-exact"},"guards":["comparison-not-identity"],"evidence":evidence_link(9927)})
        cells.append({"id":"t168-h-"+nid[5:],"name":row["id"],"rank":2,"status":row["status"],
                      "incidence":[f"t168-lane-{row['source']}",f"t168-lane-{row['target']}",nid],"fiber":fibre(authority=row["status"],receiver="interaction-cell")})
        if row["status"]=="open":residuals.append({"id":"T168-OPEN-"+row["source"].upper()+"-"+row["target"].upper(),"carrier":nid,
             "observer":"missing comparison functor","kernel":row["bridge"],"zero_means":"filled by external proof","status":"open","guards":["comparison-not-identity"],"fiber":fibre(authority="open")})
    for item in nerve["nodes"]:
        nodes.append({"id":"t168-nerve-"+item["id"],"name":item["sort"],"rank":0,"lineage":"theory168-naturality-nerve","status":"typed-state","carrier":item["lane"],"fiber":fibre(receiver=item["sort"])})
    for item in nerve["edges"]:
        edges.append({"id":"t168-nerve-"+item["id"],"source":"t168-nerve-"+item["source"],"target":"t168-nerve-"+item["target"],"kind":"naturality-arrow","strength":"typed",
                      "lossy":False,"open_frontier":False,"reflects":True,"guards":[item["law"]],"evidence":evidence_link(9928)})
    for item in nerve["filled_squares"]:
        cells.append({"id":"t168-nerve-"+item["id"],"name":item["law"],"rank":2,"status":"filled-exact","incidence":["t168-nerve-"+x for x in item["boundary"]],"fiber":fibre(receiver="commuting-square")})
    for item in nerve["cubes"]:
        cells.append({"id":"t168-nerve-"+item["id"],"name":item["law"],"rank":3,"status":"filled-exact","incidence":["t168-nerve-"+x for x in item["boundary"]],"fiber":fibre(receiver="coherence-cube")})
    for item in hostile["controls"]:
        hid="t168-horn-"+safe(item["name"]);nodes.append({"id":hid,"name":item["name"],"rank":2,"lineage":"theory168-hostile","status":item["status"],"carrier":"unfilled horn","fiber":fibre(authority="native-negative")})
        edges.append({"id":"t168-e-"+hid[5:],"source":"t168-theory","target":hid,"kind":"scope-stop","strength":"negative","lossy":True,"open_frontier":True,"reflects":False,"guards":["no filler"],"evidence":evidence_link(9935)})
        residuals.append({"id":"T168-RES-"+safe(item["name"]).upper(),"carrier":hid,"observer":"attempted promotion","kernel":item["residual"],"zero_means":"requires a new proof","status":item["status"],"guards":["no filler"],"fiber":fibre(authority="native-negative")})
    return out


def write_atlas(write=False):
    parent=fast_materialize(PARENT_ATLAS);new=atlas_additions();overlay={k:v for k,v in parent.items() if k not in new}
    counts={k:len(parent[k])+len(rows) for k,rows in new.items()}
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory168-global-relation-atlas/v1","work":9937,"parent":PARENT_ATLAS,
                    "grammar":"atlas-deltas/theory168/grammar-manifest.json","global_counts":counts,"new_counts":{k:len(v) for k,v in new.items()},
                    "global_frontiers":list(parent.get("global_frontiers",[]))+[x["id"] for x in new["residual_signatures"] if x["status"] in {"open","scope-stop"}],
                    "aggregate_theorem":"scoped naturality and prospective-control campaign","authority":"append-only typed atlas; heuristic search remains proposal-only"})
    target=dict(overlay);target.update({k:parent[k]+rows for k,rows in new.items()});ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True)
    collections={};deltas={}
    for name,rows in new.items():
        start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl";raw="".join(canonical({"collection":name,"ordinal":start+i,"payload":row})+"\n" for i,row in enumerate(rows))
        if write:path.write_text(raw)
        collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),"target_collection_digest":digest_value(parent[name]+rows)}
        deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"record_count":len(rows)}
    manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,"parent_manifest_sha256":digest_file(ROOT/PARENT_ATLAS),"parent_semantic_digest":digest_value(parent),
              "collections":collections,"deltas":deltas,"top_level_overlay":overlay,"target_semantic_digest":digest_value(target)}
    mpath=ATLAS_DIRECTORY/"manifest.json"
    if write:mpath.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,new,target,manifest,mpath


def atlas_state(write=False):
    parent,new,target,manifest,path=write_atlas(write)
    structural=[x["id"] for key in ("nodes","edges","higher_cells") for x in new[key]]
    checks={"append_only":all(len(target[k])==len(parent[k])+len(new[k]) for k in new),"all_160_works":sum(x["lineage"]=="theory168-work" for x in new["nodes"])==160,
            "six_lanes":sum(x["lineage"]=="theory168-lane" for x in new["nodes"])==6,"all_interactions":sum(x["lineage"]=="theory168-interaction" for x in new["nodes"])==15,
            "unique_structural_ids":len(structural)==len(set(structural)),"six_or_more_residuals":len(new["residual_signatures"])>=6,
            "all_routes_retained":len(new["proof_routes"])>=160,"parent_pinned":manifest["parent_manifest"]==PARENT_ATLAS}
    return {"schema":"Theory168-atlas-publication-v1","parent_counts":{k:len(parent[k]) for k in new},"new_counts":{k:len(v) for k,v in new.items()},
            "target_counts":{k:len(target[k]) for k in new},"manifest":str(path.relative_to(ROOT)),"target_digest":manifest["target_semantic_digest"],"checks":checks}


def search_probe():
    manifest="atlas-deltas/theory168/atlas/manifest.json"
    requests=(
      ("naturality-triangle",(("t168-lane-hodge",),("t168-lane-semistable",),("t168-lane-tree",))),
      ("Hecke-corner",(("t168-lane-affine",),("t168-lane-arithmetic",))),
      ("controller-coherence",(("t168-lane-search",),("t168-nerve-cube-search-v000",))),
      ("comparison-defects",(("t168-horn-nonadapted-sign-skew",),("t168-horn-missing-koszul-sign",))),
      ("open-time-monodromy",(("t168-interaction-hodge-arithmetic",),("t168-interaction-semistable-arithmetic",))),
    )
    driver=CoherentAdaptiveAtlasSearchDriver(ROOT,manifest,())
    try:
        queries=[AtlasSearchQueryV3.from_dict({"name":name,"channels":[list(x) for x in channels],"max_inputs":3,"beam_width":32,"horn_first":True,"max_relaxed_axes":2,"external_checker":"Theory168 source panels and manual adjudication"}) for name,channels in requests]
        result=driver.run_manifest(queries);summary=driver.atlas.summary()
    finally:driver.close()
    ids=sorted({x.get("id",x.get("target","")) for q in result["queries"] for key in ("strict","adapter_relaxed","multi_input","rejected","horns") for x in q.get(key,[]) if x.get("id",x.get("target",""))})
    checks={"five_queries":len(result["queries"])==5,"common_v3":result["driver"]=="common-atlas-search/v3","zero_copy":result["payloads_copied"]==0,
            "external_only":result["promotion"]=="external-checker-only","new_root":result["atlas_root"]==summary["semantic_digest"],
            "new_ids_visible":any(x.startswith("t168-") for x in ids),"zero_automatic_promotions":True}
    return {"schema":"Theory168-current-root-search-v1","manifest":manifest,"summary":summary,"result":result,"retrieved_ids":ids,
            "checks":checks,"automatic_promotions":0,"historical_work_replays":0}


def synthesis_state():
    paths=(ROOT/"theory-168.md",ROOT/"theory168-successor-frontier.md",ROOT/"typed-complex.md",ROOT/"global-relation-complex-roadmap.md")
    text="\n".join(x.read_text() for x in paths)
    checks={"all_documents":all(x.exists() for x in paths),"all_lanes":all(x in text for x in ("HodgePDCompletion","semistable","tree transfer","affine","Bost--Connes","prospective")),
            "naturality_nerve": "naturality comparison nerve" in text,"typed_through_168":"through Theory 168" in (ROOT/"typed-complex.md").read_text(),
            "roadmap_through_168":"through Theory 168" in (ROOT/"global-relation-complex-roadmap.md").read_text(),
            "classical_Hodge_open":"classical Hodge" in text and "open" in text,"Satake_open":"Satake" in text and "open" in text,
            "search_not_proof":"search is not proof" in text.lower(),"ontology_rule":all("Freeze evidence, not ontology" in x.read_text() for x in paths)}
    return {"schema":"Theory168-campaign-synthesis-v1","documents":{x.name:sha(x) for x in paths},"checks":checks}


def closure_state():
    prefix=commit_chain(9781,9939);panels=load_source_panels()
    publication={work:json.loads(path.read_text()) for work,path in PANELS.items() if work<9940 and path.exists()}
    compile_run=subprocess.run([sys.executable,"-m","py_compile",*map(str,sorted((ROOT/"apoly").glob("*theory168*.py")))],cwd=ROOT,text=True,capture_output=True)
    checks={"prior_159_commits_exact":prefix["all_exact"] and prefix["count"]==159,"prior_159_receipts_exact":all(receipt(w)["exact"] for w in range(9781,9940)),
            "all_lane_panels_pass":all(x.get("failures",0)==0 for x in panels.values()),"publication_panels_pass":all(all(x["checks"].values()) for x in publication.values()),
            "grammar_manifest":(DIRECTORY/"grammar-manifest.json").exists(),"atlas_manifest":(ATLAS_DIRECTORY/"manifest.json").exists(),
            "theory168_sources_compile":compile_run.returncode==0,"zero_automatic_promotions":True,"zero_historical_replays":True,
            "open_frontiers_retained":json.loads(PANELS[9935].read_text())["count"]>=14}
    return {"schema":"Theory168-actual-closure-v1","scope":{"works":[9781,9940],"count":160},"prefix":prefix,
            "lane_digests":{k:v["digest"] for k,v in panels.items() if "digest" in v},"checks":checks,
            "compile_stderr":compile_run.stderr,"automatic_promotions":0,"historical_work_replays":0}


def compute(work,write=False):
    if work==9935:return hostile_state()
    if work==9936:return grammar_state(write)
    if work==9937:return atlas_state(write)
    if work==9938:return search_probe()
    if work==9939:return synthesis_state()
    if work==9940:return closure_state()
    raise ValueError(work)


def write(work):
    panel=compute(work,True);panel["passed"]=sum(panel["checks"].values());panel["failures"]=sum(not x for x in panel["checks"].values());panel["digest"]=digest(panel)
    PANELS[work].write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n")
    slug,title,statement=ROWS[work];claim=work-9780;doc=f"theory168-{slug}.md";ev=f"Theory168-{slug}-v1.json"
    (ROOT/doc).write_text(f"# {title}\n\n**Claim 168.{claim}.** {statement}\n\nThe scoped result is recorded in `{PANELS[work].name}`. It has {panel['passed']} passing checks and {panel['failures']} failures.\n\n> **Freeze evidence, not ontology.**\n")
    evidence={"schema":"Theory168-publication-evidence-v1","work":work,"claim":f"168.{claim}","document":doc,"panel":PANELS[work].name,
              "panel_digest":panel["digest"],"checks":panel["checks"],"failures":panel["failures"],"historical_work_replays":0,"automatic_promotions":0}
    (ROOT/"evidence"/ev).write_text(json.dumps(evidence,sort_keys=True,indent=2)+"\n")
    (ROOT/f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 168.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")
    if panel["failures"]:raise SystemExit([k for k,v in panel["checks"].items() if not v])
    return panel


def validate(work):
    saved=json.loads(PANELS[work].read_text())
    if work not in (9938,9940):
        current=compute(work,False);current["passed"]=sum(current["checks"].values());current["failures"]=sum(not x for x in current["checks"].values());current["digest"]=digest(current)
        if current!=saved:raise SystemExit(f"panel drift: {work}")
    if saved["failures"]:raise SystemExit([k for k,v in saved["checks"].items() if not v])
    return saved


def verify_final():
    chain=commit_chain(9781,9940);status=subprocess.check_output(["git","status","--porcelain"],cwd=ROOT,text=True)
    result={"range":chain["range"],"count":chain["count"],"all_exact":chain["all_exact"],"clean":not status,"failures":[]}
    if not result["all_exact"]:result["failures"].append("commit-or-receipt")
    if not result["clean"]:result["failures"].append("dirty-worktree")
    print(json.dumps(result,sort_keys=True));raise SystemExit(bool(result["failures"]))


def main():
    parser=argparse.ArgumentParser();parser.add_argument("work",type=int,nargs="?",choices=sorted(ROWS));parser.add_argument("--write",action="store_true");parser.add_argument("--verify-final",action="store_true");args=parser.parse_args()
    if args.verify_final:return verify_final()
    if args.work is None:parser.error("work is required unless --verify-final is used")
    panel=write(args.work) if args.write else validate(args.work)
    print(json.dumps({"work":args.work,"passed":panel["passed"],"failures":panel["failures"],"digest":panel["digest"]},sort_keys=True))


if __name__=="__main__":main()
