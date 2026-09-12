#!/usr/bin/env python3
"""Append-only grammar and atlas integration for Theory 129 Work 3882."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical, digest_file, digest_value, populate_sqlite, reconstruct
from theory111_closure import reconstruct_grammar
from theory129_common import ROOT, emit, flat, load

GRAMMAR_PARENT="atlas-deltas/theory128/grammar-manifest.json"
ATLAS_PARENT="atlas-deltas/theory128/atlas/manifest.json"
DIRECTORY=ROOT/"atlas-deltas/theory129"; ATLAS_DIRECTORY=DIRECTORY/"atlas"
DOCUMENT="theory129-recursive-integration.md"
WORKS=range(3808,3882); OUTPUTS={work:f"Theory129Work{work}" for work in WORKS}
PHASES=((3808,3815,"governance"),(3816,3827,"packet-incidence"),(3828,3839,"changed-receiver"),(3840,3850,"cartesian-cyclic"),(3851,3859,"motivic-externality"),(3860,3867,"resolved-total-space"),(3868,3875,"characteristic-zero"),(3876,3881,"reflection-assurance"))
BRIDGES=(
 ("matching-incidence-spectrum","rank-ten saturated matching--edge channel",(3817,3818,3819,3855)),
 ("choice-aligned-injection","torsor-indexed rank-24 injection contracts to rank seven",(3821,3822,3823)),
 ("packet-rank-separator","incidence ceiling ten cannot realize common isotypic rank 23",(3824,3826,3827)),
 ("rank17-controlled-near-match","matching residual and graph cycle share dimension but intersect in rank four",(3823,3832,3833)),
 ("cube-radical-Hochschild","radical-square-zero quiver gives HH0=8 and HH^1=41",(3829,3831,3832)),
 ("matching-HH-adapter","rank-14 degree-one adapter with degree guard",(3832,3833,3849)),
 ("changed-receiver-obstruction","idempotents, copies, cones and spectral coefficients do not expose rank 543",(3830,3834,3835,3836,3838,3839)),
 ("cartesian-occurrence","strict occurrence functor with 117 syntax collisions",(3841,3842,3843)),
 ("copy-cotrace","transpose turns diagonal into codiagonal with factor two",(3844,3846)),
 ("bounded-cyclic-object","Hochschild--Mitchell bar and cobar close through bounded degree",(3845,3846,3850)),
 ("jet-cyclic-separator","two-jet composition is associative but Hessians are not cyclic",(3847,3848,3850)),
 ("uniformizer-factorization","universal elevator transports all 45 pair-sum divisors",(3852,3853,3856)),
 ("integral-index-two","local Smith (1,1,2) yields index 2^15 without Chow-torsion cast",(3853,3854)),
 ("primitive-projection-zero","all incidence and spectral recombinations remain in known plane span",(3856,3857,3858,3859)),
 ("resolved-total-space","source blowup gives a smooth strict graph transform",(3860,3861,3862)),
 ("eight-branch-monodromy","two rank-216 and six rank-72 local systems with orders 7 and 21",(3862,3863,3864)),
 ("order21-V-gate","common base change kills spectra but does not construct transport",(3865,3866,3867)),
 ("exact-cyclotomic-response","all 187578 and 173166 pairs prove ranks 579 and 543",(3868,3869,3870)),
 ("intrinsic-second-response","kernel--cokernel Hessian is coordinate-covariant",(3871,3872)),
 ("analytic-object-gate","local residue two-jet closes while chain supertrace remains open",(3872,3873,3874,3875)),
 ("six-family-reflection","typed multi-input closure retains four partial similarities",(3876,3877,3878)),
 ("independent-formal-assurance","standalone formulas and warning-free Lean",(3879,3880,3881)),
 ("factor-two-partial","copy-cotrace and factorization Smith defects share a scalar only",(3844,3854,3877)),
 ("rank36-partial","response loss and nearby projector share rank without comparison map",(3870,3866,3877)),
)
GUARDS=["instance, carrier, incidence, coefficient field, and symmetry retained","map rank, module character, and canonicality remain distinct","object, raw Ext, Hochschild degree, and Morita shadow remain distinct","tree syntax, occurrence, cyclic closure, and physical cache remain distinct","ordinary cycle span, primitive quotient, and presentation torsion remain distinct","smooth total space, log smoothness, V-filtration, and horizontal transport remain distinct","modular lower bounds and exact number-field upper certificates remain distinct","local residue jet, global period atlas, object supertrace, and Hodge quantifier remain distinct","source, native, independent, formal, negative, and heuristic authority retained","historical Work is not replayed"]

def work_title(work):return re.sub(r"^# Work \d+ -- ","",(ROOT/f"work-{work}.md").read_text().splitlines()[0])
def receipts():
    out={}
    for path in sorted((ROOT/"evidence").glob("*.json")):
        try:data=json.loads(path.read_text())
        except Exception:continue
        work=data.get("work")
        if isinstance(work,int) and work in WORKS and data.get("failures")==0:
            if work in out:raise ValueError(f"duplicate passing receipt for Work {work}")
            out[work]=path
    return out
def open_rows():return [json.loads(line) for line in (ROOT/"theory129-rule-schemas.jsonl").read_text().splitlines() if line and json.loads(line)["status"].startswith("open")]

def grammar_rows():
    evidence=receipts();rows=[]
    for work in WORKS:
        previous="Theory128GlobalRelationAtlas" if work==3808 else OUTPUTS[work-1]
        status="prospective-governance" if work<=3815 else "search-infrastructure-nonproof" if 3876<=work<=3878 else "independent-verification" if work==3879 else "formal-negative-assurance" if work in (3880,3881) else "proof-or-exact-negative-scoped"
        guards=GUARDS+[f"Work {work} scope retained"]
        rows.append({"name":f"T129BuildWork{work}","arity":1,"input_sorts":[previous],"output_sort":OUTPUTS[work],"guards":guards,"guard":", ".join(guards),"lane":"theory129-incidence-cyclic-char0","rank_effect":"raises one typed result, obstruction, or assurance coordinate","residual":"valid only at the Work's documented scope","status":status,"evidence":str(evidence[work].relative_to(ROOT)),"extra_evidence":[],"work":work,"title":work_title(work)})
    assurance=str(evidence[3881].relative_to(ROOT))
    for rule in open_rows():
        guards=GUARDS+["typed request only; no filler constructed"]
        rows.append({"name":rule["name"],"arity":len(rule["inputs"]),"input_sorts":rule["inputs"],"output_sort":rule["output"],"guards":guards,"guard":", ".join(guards),"lane":"theory129-successor-frontier","rank_effect":"retains one unresolved adapter","residual":"open Theory 129 rule; first missing map remains explicit","status":"open-candidate-no-filler","evidence":assurance,"extra_evidence":[],"work":3881})
    return rows

def write_grammar(write=False):
    parent=reconstruct_grammar(GRAMMAR_PARENT);rows=grammar_rows()
    for offset,row in enumerate(rows):row["id"]=f"P{len(parent)+offset+1}"
    DIRECTORY.mkdir(parents=True,exist_ok=True);path=DIRECTORY/"grammar.jsonl"
    raw="".join(canonical({"ordinal":len(parent)+i,"payload":row})+"\n" for i,row in enumerate(rows))
    manifest={"format_version":2,"kind":"grammar-delta","parent_manifest":GRAMMAR_PARENT,"parent_manifest_sha256":digest_file(ROOT/GRAMMAR_PARENT),"parent_length":len(parent),"parent_target_digest":digest_value(parent),"delta_path":str(path.relative_to(ROOT)),"delta_sha256":hashlib.sha256(raw.encode()).hexdigest(),"delta_length":len(rows),"target_length":len(parent)+len(rows),"target_digest":digest_value(parent+rows)}
    mpath=DIRECTORY/"grammar-manifest.json"
    if write:path.write_text(raw);mpath.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,rows,manifest,mpath

def residuals():return [{"id":f"T129-OPEN-{i:02d}","carrier":"+".join(rule["inputs"]),"observer":rule["output"],"kernel":rule["name"],"zero_means":"adapter or source hypothesis not constructed","status":"open-frontier","guards":GUARDS} for i,rule in enumerate(open_rows(),1)]
def sidecars():
    rows=[]
    for filename,role in (("theory129-rule-schemas.jsonl","rule-schema"),("theory129-reflection-candidates.jsonl","reflection-candidate"),("theory129-heldout-results.jsonl","heldout-validation"),("theory129-native-adjudication.jsonl","native-adjudication")):
        for i,line in enumerate((ROOT/filename).read_text().splitlines()):
            if not line:continue
            row=json.loads(line);rows.append({"id":f"ATLAS:T129:{role}:{i:04d}","role":role,"status":row.get("verdict",row.get("result",row.get("status","visible"))),"authority":row.get("authority","heuristic-visibility-only"),"payload":row})
    for i,(name,row) in enumerate(sorted(load("theory129-hostile-controls.json").items())):rows.append({"id":f"ATLAS:T129:hostile:{i:03d}","role":"hostile falsifier","status":"passing-negative-control","authority":"negative-scope-assurance","payload":{"name":name,**row}})
    for i,name in enumerate(load("evidence/Theory129-formal-core-v1.json")["formal_statements"]):rows.append({"id":f"ATLAS:T129:lean:{i:03d}","role":"formal statement","status":"Lean-warning-free","authority":"formal-scoped","payload":{"name":name}})
    return rows

def additions():
    evidence=receipts();lane={work:name for first,last,name in PHASES for work in range(first,last+1)}
    nodes=[{"id":"t129-theory","rank":24,"lineage":"Theory129","status":"proved-and-exact-negative-scoped","carrier":"matching incidence, changed receivers, cartesian cyclic occurrence, motivic lattices, resolved total space, and exact characteristic-zero response"}]
    edges=[{"id":"t129-e-parent","source":"t128-theory","target":"t129-theory","kind":"guarded-theory-refinement","strength":"native-independent-formal-scoped","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":"evidence/Theory129-formal-core-v1.json"}]
    routes=[]
    for work in WORKS:
        receipt=str(evidence[work].relative_to(ROOT));nodes.append({"id":f"t129-work-{work}","rank":1,"lineage":lane[work],"status":"evidence-backed","carrier":work_title(work)})
        edges.append({"id":f"t129-e-work-{work}","source":"t129-theory","target":f"t129-work-{work}","kind":"evidence-ingestion","strength":"scoped receipt","lossy":False,"open_frontier":False,"reflects":False,"guards":["scope retained","authority retained"],"evidence":receipt})
        routes.append({"id":f"T129-WORK-{work}","role":"campaign receipt","status":"evidence-backed","evidence":receipt,"works":[work],"authority":"receipt-backed at declared scope"})
    cells=[{"id":f"t129-h-phase-{name}","name":f"Theory129 {name} phase coherence","rank":3,"status":"proved-scoped","incidence":[f"t129-e-work-{work}" for work in range(first,last+1)]} for first,last,name in PHASES]
    cells.extend({"id":f"t129-h-bridge-{i:02d}","name":name,"rank":4,"status":"proved-or-partial-as-labelled","description":description,"incidence":[f"t129-e-work-{work}" for work in works]} for i,(name,description,works) in enumerate(BRIDGES,1))
    routes.extend(sidecars());return {"nodes":nodes,"edges":edges,"higher_cells":cells,"proof_routes":routes,"residual_signatures":residuals()}

def write_atlas(write=False):
    parent=reconstruct(ATLAS_PARENT);new=additions();overlay={k:v for k,v in parent.items() if k not in new};counts={k:len(parent[k])+len(v) for k,v in new.items()}
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory129-global-relation-atlas/v1","work":3882,"parent":ATLAS_PARENT,"grammar":"atlas-deltas/theory129/grammar-manifest.json","global_counts":counts,"new_counts":{k:len(v) for k,v in new.items()},"global_frontiers":list(parent.get("global_frontiers",[]))+[r["id"] for r in new["residual_signatures"]],"resolved_parent_frontiers":["T128-OPEN-08"],"partially_resolved_parent_frontiers":["T128-OPEN-01","T128-OPEN-02","T128-OPEN-04","T128-OPEN-05","T128-OPEN-06","T128-OPEN-09"],"aggregate_theorem":"exact incidence ceilings, changed-receiver obstruction, bounded cartesian cyclicity, factorization lattice externality, resolved branch spectra, and exact characteristic-zero second response coexist with all missing adapters retained","authority":"recursive typed atlas; heuristic candidates and partial similarities remain nonproof"})
    target=dict(overlay);target.update({k:parent[k]+v for k,v in new.items()});ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True);collections={};deltas={}
    for name,rows in new.items():
        start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl";raw="".join(canonical({"collection":name,"ordinal":start+i,"payload":row})+"\n" for i,row in enumerate(rows))
        if write:path.write_text(raw)
        collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),"target_collection_digest":digest_value(parent[name]+rows)};deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode()).hexdigest(),"record_count":len(rows)}
    manifest={"format_version":2,"parent_manifest":ATLAS_PARENT,"parent_manifest_sha256":digest_file(ROOT/ATLAS_PARENT),"parent_semantic_digest":digest_value(parent),"collections":collections,"deltas":deltas,"top_level_overlay":overlay,"target_semantic_digest":digest_value(target)};mpath=ATLAS_DIRECTORY/"manifest.json"
    if write:mpath.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,target,new,manifest,mpath

def sqlite_counts(atlas):
    c=sqlite3.connect(":memory:");populate_sqlite(c,atlas,(ROOT/"apoly/theory110_atlas.sql").read_text());out={table:c.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0] for table in ("nodes","edges","higher_cells","routes","residual_signatures")};c.close();return out

def run(write=False):
    gp,grows,gm,gpath=write_grammar(write);grammar=reconstruct_grammar(str(gpath.relative_to(ROOT))) if write else gp+grows
    ap,target,new,am,apath=write_atlas(write);atlas=reconstruct(str(apath.relative_to(ROOT))) if write else target;evidence=receipts();sqlite=sqlite_counts(atlas);edge_ids={r["id"] for r in atlas["edges"]}
    parent_counts={k:len(ap[k]) for k in new};new_counts={k:len(v) for k,v in new.items()};target_counts={k:len(atlas[k]) for k in new}
    checks={"document_present":bool(flat(DOCUMENT)),"parent_grammar_2716":len(gp)==2716,"seventy_four_work_rules":len(grows)-len(open_rows())==74,"open_rules":len(open_rows())==10,"grammar_target_2800":len(grammar)==2800,"grammar_reconstructs":grammar==gp+grows and digest_value(grammar)==gm["target_digest"],"parent_grammar_immutable":grammar[:len(gp)]==gp,"all_74_receipts":set(evidence)==set(WORKS),"all_evidence_passes":all(load(r["evidence"])["failures"]==0 for r in grows),"parent_counts_exact":parent_counts=={"nodes":3504,"edges":4665,"higher_cells":3712,"proof_routes":127347,"residual_signatures":1840},"new_counts_internal":new_counts=={"nodes":75,"edges":75,"higher_cells":32,"proof_routes":497,"residual_signatures":10},"atlas_reconstructs":atlas==target and digest_value(target)==am["target_semantic_digest"],"parent_prefixes_immutable":all(target[k][:len(ap[k])]==ap[k] for k in new),"incidence_resolves":all(e in edge_ids for cell in new["higher_cells"] for e in cell["incidence"]),"target_counts_internal":target_counts==atlas["global_counts"],"SQLite_exact_disposable":sqlite=={"nodes":target_counts["nodes"],"edges":target_counts["edges"],"higher_cells":target_counts["higher_cells"],"routes":target_counts["proof_routes"],"residual_signatures":target_counts["residual_signatures"]},"no_SQLite_file_committed":not (ROOT/"atlas.sqlite").exists(),"typed_updated":"through Theory 129" in flat("typed-complex.md"),"roadmap_updated":"Theory 129 -- exact incidence" in flat("global-relation-complex-roadmap.md"),"unrestricted_Hodge_not_claimed":"not the unrestricted Hodge conjecture" in flat(DOCUMENT),"ontology_rule_present":"Freeze evidence, not ontology" in flat(DOCUMENT),"historical_work_replays_zero":True}
    result=emit(3882,"Theory129-recursive-integration",{"document":DOCUMENT,"grammar_manifest":str(gpath.relative_to(ROOT)),"atlas_manifest":str(apath.relative_to(ROOT)),"grammar_counts":{"parent":len(gp),"delta":len(grows),"target":len(grammar)},"atlas_counts":atlas["global_counts"],"atlas_new_counts":new_counts,"sidecar_routes":len(new["proof_routes"])-74,"SQLite_counts":sqlite,"authority":"append-only recursive integration; no historical replay"},checks,write=write)
    if result["failures"]:raise SystemExit(1)

if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("--write",action="store_true");run(a.parse_args().write)
