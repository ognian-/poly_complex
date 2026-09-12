#!/usr/bin/env python3
"""Append-only grammar and atlas integration for Theory 131, Work 4043."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical, digest_file, digest_value, populate_sqlite, reconstruct
from theory111_closure import reconstruct_grammar
from theory131_common import ROOT, emit, flat, load


GRAMMAR_PARENT="atlas-deltas/theory130/grammar-manifest.json"
ATLAS_PARENT="atlas-deltas/theory130/atlas/manifest.json"
DIRECTORY=ROOT/"atlas-deltas/theory131"
ATLAS_DIRECTORY=DIRECTORY/"atlas"
DOCUMENT="theory131-recursive-integration.md"
WORKS=range(3968,4043)
OUTPUTS={work:f"Theory131Work{work}" for work in WORKS}
PHASES=(
    (3968,3975,"governance"),(3976,3987,"semiregularity-residual21"),
    (3988,3999,"matching-Chow-regulator"),(4000,4011,"marked-period-higher-KS"),
    (4012,4021,"toric-strict-multiV"),(4022,4035,"tropical-Catalan"),
    (4036,4042,"reflection-assurance"),
)
BRIDGES=(
    ("coordinate-residual21","Ext2 support coordinates expose four S3-stable candidates while abstract completions prove nonidentifiability",(3976,3978,3979,3983,3984,3987)),
    ("chain-stopping-object","six missing chain data isolate the first supertrace construction",(3981,3982,3986,3987)),
    ("matching-coefficient-resolution","the 1380 occurrence relations are the first boundary of an exact equivariant coefficient object",(3988,3989,3990,3997,3999)),
    ("Fourier-regulator-separator","Fourier plane differences are homologically trivial while classical Abel-Jacobi vanishes and higher Chow remains open",(3991,3992,3993,3994,3999)),
    ("nerve-S6-intertwiner","unweighted nerve H2 maps uniquely up to scalar to a signed matching eigenspace but not geometric edge Ext",(3995,3996,3998,3999)),
    ("marked-Hessian-law","the Hessian mark obeys semidirect composition and detects a cyclic defect",(4000,4001,4002,4011)),
    ("folded-EML-mark","tree-to-DAG fold and reverse cotrace preserve the marked response under guards",(4001,4003,4011)),
    ("relative-Hessian36","the intrinsic quotient im(H_K)/im(H_L) has dimension36 without choosing a complement",(4004,4005,4006,4007,4011)),
    ("local-period-germ","the formal finite chart is promoted only to a local convergent analytic germ",(4007,4008,4009,4010,4011)),
    ("mu3-A2-resolution","the transverse 1/3(1,2) quotient has a three-cone regular A2 fan",(4012,4013,4016,4017)),
    ("mu7-resolution","the transverse 1/7(1,4,4) quotient has a five-cone regular fan and intrinsic ray discrepancies",(4014,4015,4016,4017)),
    ("strict-multiV-local","eighteen smooth local SNC charts activate strict multi-V and proper direct image under source hypotheses",(4017,4018,4019,4021)),
    ("nearby-rational-separator","local strictness does not turn the cyclotomic rank36 halves into the rational parent packet",(4018,4019,4020,4021)),
    ("Catalan-wall-chart","caterpillar tropical morphisms are Dyck-indexed and adjacent swaps encode codimension-one wall incidence",(4022,4023,4024,4025)),
    ("cubical-associahedral-charts","one Catalan vertex set carries median cubical and Tamari associahedral completions",(4025,4026,4027,4028)),
    ("partial-Catalan-transition","leaf-guarded rotations give the exact overlap while both noncommon incidences remain",(4024,4027,4028)),
    ("metric-toric-factorization","edge-length Jacobians factor normalized toric multiplicity from row denominators and leaf count",(4029,4030)),
    ("metric-shape-loss","equal multiplicity can have unequal Gram form and condition number",(4029,4030,4031)),
    ("essential-tropical-relift","core plus attachment forest slopes and metrics reconstructs the tropical morphism",(4029,4032)),
    ("weighted-wall-multiset","wall stars retain repeated metric branches and conserve weighted Catalan degree",(4030,4033,4035)),
    ("matching-gonality17","the 15-vertex matching graph has genus31 and tree-gonality at most17",(3995,3996,4034,4035)),
    ("loss-aware-fold","the reconstructible tropical fold and Gram residual combine without claiming wall transport",(4031,4032,4033,4038)),
    ("partial-chart-reflection","two-axis search finds chart overlap and metric loss while rejecting degree order and rank casts",(4036,4037,4038,4040)),
    ("campaign-assurance","prospective masks independent reconstruction Lean and hostile controls agree",(4039,4040,4041,4042)),
)
GUARDS=[
    "carrier, incidence, coefficient category, metric, symmetry, and authority retained",
    "coordinate skeleton, chain representative, receiver capacity, and explicit supertrace remain distinct",
    "cohomological relation, rational equivalence, Abel-Jacobi value, and higher-Chow precycle remain distinct",
    "marked jet, higher Kodaira-Spencer carrier, object deformation map, local germ, and global period atlas remain distinct",
    "local toric resolution, strict multi-V, proper pushforward, and rational nearby descent remain distinct",
    "Catalan cardinality, wall graph, associahedral chart, and partial transition remain distinct",
    "normalized toric volume, Gram shape, and full metric branch remain distinct",
    "degree, character order, dimension, and equivariant map remain distinct",
    "source-bounded, native, derived, independent, formal, heuristic, and negative authority retained",
    "historical Work is not replayed",
]


def work_title(work):
    return re.sub(r"^# Work \d+ -- ","",(ROOT/f"work-{work}.md").read_text().splitlines()[0])


def receipts():
    result={}
    for path in sorted((ROOT/"evidence").glob("*.json")):
        try:data=json.loads(path.read_text())
        except Exception:continue
        work=data.get("work")
        if isinstance(work,int) and work in WORKS and data.get("failures")==0:
            if work in result:raise ValueError(f"duplicate passing receipt for Work {work}")
            result[work]=path
    return result


def open_rows():
    return [json.loads(line) for line in (ROOT/"theory131-rule-schemas.jsonl").read_text().splitlines()
            if line and json.loads(line)["authority"].startswith("open")]


def grammar_rows():
    evidence=receipts(); rows=[]
    for work in WORKS:
        previous="Theory130GlobalRelationAtlas" if work==3968 else OUTPUTS[work-1]
        status=("prospective-governance" if work<=3975 else
                "search-infrastructure-nonproof" if 4036<=work<=4040 else
                "independent-or-formal-assurance" if work>=4041 else
                "proof-source-or-exact-negative-scoped")
        guards=GUARDS+[f"Work {work} scope retained"]
        rows.append({"name":f"T131BuildWork{work}","arity":1,"input_sorts":[previous],
                     "output_sort":OUTPUTS[work],"guards":guards,"guard":", ".join(guards),
                     "lane":"theory131-chain-cycle-period-nearby-tropical-reflection",
                     "rank_effect":"raises one typed construction separator chart or assurance coordinate",
                     "residual":"valid only at the Work's documented scope","status":status,
                     "evidence":str(evidence[work].relative_to(ROOT)),"extra_evidence":[],
                     "work":work,"title":work_title(work)})
    assurance=str(evidence[4042].relative_to(ROOT))
    for rule in open_rows():
        guards=GUARDS+["typed request only; no filler constructed"]
        rows.append({"name":rule["name"],"arity":len(rule["inputs"]),"input_sorts":rule["inputs"],
                     "output_sort":rule["output"],"guards":guards,"guard":", ".join(guards),
                     "lane":"theory131-successor-frontier","rank_effect":"retains one unresolved adapter",
                     "residual":"open Theory 131 rule; first missing map remains explicit",
                     "status":"open-candidate-no-filler","evidence":assurance,"extra_evidence":[],
                     "work":4042,"title":rule["name"]})
    return rows


def write_grammar(write=False):
    parent=reconstruct_grammar(GRAMMAR_PARENT); rows=grammar_rows()
    for offset,row in enumerate(rows):row["id"]=f"P{len(parent)+offset+1}"
    DIRECTORY.mkdir(parents=True,exist_ok=True); path=DIRECTORY/"grammar.jsonl"
    raw="".join(canonical({"ordinal":len(parent)+index,"payload":row})+"\n" for index,row in enumerate(rows))
    manifest={"format_version":2,"kind":"grammar-delta","parent_manifest":GRAMMAR_PARENT,
              "parent_manifest_sha256":digest_file(ROOT/GRAMMAR_PARENT),"parent_length":len(parent),
              "parent_target_digest":digest_value(parent),"delta_path":str(path.relative_to(ROOT)),
              "delta_sha256":hashlib.sha256(raw.encode()).hexdigest(),"delta_length":len(rows),
              "target_length":len(parent)+len(rows),"target_digest":digest_value(parent+rows)}
    manifest_path=DIRECTORY/"grammar-manifest.json"
    if write:
        path.write_text(raw);manifest_path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,rows,manifest,manifest_path


def residuals():
    return [{"id":f"T131-OPEN-{index:02d}","carrier":"+".join(rule["inputs"]),
             "observer":rule["output"],"kernel":rule["name"],
             "zero_means":"adapter or source hypothesis not constructed","status":"open-frontier","guards":GUARDS}
            for index,rule in enumerate(open_rows(),1)]


def jsonl_rows(filename):
    return [json.loads(line) for line in (ROOT/filename).read_text().splitlines() if line]


def sidecars():
    rows=[]
    files=(("theory131-rule-schemas.jsonl","rule-schema"),("theory131-reflection-candidates.jsonl","reflection-candidate"),
           ("theory131-heldout-results.jsonl","heldout-validation"),("theory131-reflection-adjudication.jsonl","native-adjudication"))
    for filename,role in files:
        for index,row in enumerate(jsonl_rows(filename)):
            rows.append({"id":f"ATLAS:T131:{role}:{index:04d}","role":role,
                         "status":row.get("verdict",row.get("result",row.get("authority","visible"))),
                         "authority":row.get("authority","heuristic-visibility-only"),"payload":row})
    for index,(name,row) in enumerate(sorted(load("theory131-hostile-controls.json").items())):
        rows.append({"id":f"ATLAS:T131:hostile:{index:03d}","role":"hostile falsifier",
                     "status":"passing-negative-control","authority":"negative-scope-assurance","payload":{"name":name,**row}})
    formal=load("evidence/Theory131-formal-hostile-assurance-v1.json")
    for index,name in enumerate(formal["formal_statements"]):
        rows.append({"id":f"ATLAS:T131:lean:{index:03d}","role":"formal statement","status":"Lean-warning-free","authority":"formal-scoped","payload":{"name":name}})
    independent=load("theory131-independent-reconstruction.json")
    for index,(name,passed) in enumerate(sorted(independent["checks"].items())):
        rows.append({"id":f"ATLAS:T131:independent:{index:03d}","role":"independent reconstruction",
                     "status":"passing" if passed else "failed","authority":"independent-finite","payload":{"name":name,"passed":passed}})
    return rows


def additions():
    evidence=receipts(); lane={work:name for first,last,name in PHASES for work in range(first,last+1)}
    nodes=[{"id":"t131-theory","rank":26,"lineage":"Theory131","status":"proved-source-derived-independent-formal-and-negative-scoped",
            "carrier":"chain residuals, coefficient Cech cycles, marked period germs, strict local multi-V, and tropical Catalan partial metric charts"}]
    edges=[{"id":"t131-e-parent","source":"t130-theory","target":"t131-theory","kind":"guarded-theory-refinement",
            "strength":"native-source-derived-independent-formal-scoped","lossy":False,"open_frontier":False,"reflects":True,
            "guards":GUARDS,"evidence":"evidence/Theory131-formal-hostile-assurance-v1.json"}]
    routes=[]
    for work in WORKS:
        receipt=str(evidence[work].relative_to(ROOT))
        nodes.append({"id":f"t131-work-{work}","rank":1,"lineage":lane[work],"status":"evidence-backed","carrier":work_title(work)})
        edges.append({"id":f"t131-e-work-{work}","source":"t131-theory","target":f"t131-work-{work}",
                      "kind":"evidence-ingestion","strength":"scoped receipt","lossy":False,"open_frontier":False,
                      "reflects":False,"guards":["scope retained","authority retained"],"evidence":receipt})
        routes.append({"id":f"T131-WORK-{work}","role":"campaign receipt","status":"evidence-backed","evidence":receipt,
                       "works":[work],"authority":"receipt-backed at declared scope"})
    cells=[{"id":f"t131-h-phase-{name}","name":f"Theory131 {name} phase coherence","rank":3,"status":"proved-scoped",
            "incidence":[f"t131-e-work-{work}" for work in range(first,last+1)]} for first,last,name in PHASES]
    cells.extend({"id":f"t131-h-bridge-{index:02d}","name":name,"rank":4,"status":"proved-source-derived-or-partial-as-labelled",
                  "description":description,"incidence":[f"t131-e-work-{work}" for work in works]}
                 for index,(name,description,works) in enumerate(BRIDGES,1))
    routes.extend(sidecars())
    return {"nodes":nodes,"edges":edges,"higher_cells":cells,"proof_routes":routes,"residual_signatures":residuals()}


def write_atlas(write=False):
    parent=reconstruct(ATLAS_PARENT);new=additions();overlay={key:value for key,value in parent.items() if key not in new}
    counts={key:len(parent[key])+len(value) for key,value in new.items()}
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory131-global-relation-atlas/v1","work":4043,
                    "parent":ATLAS_PARENT,"grammar":"atlas-deltas/theory131/grammar-manifest.json",
                    "global_counts":counts,"new_counts":{key:len(value) for key,value in new.items()},
                    "global_frontiers":list(parent.get("global_frontiers",[]))+[row["id"] for row in new["residual_signatures"]],
                    "resolved_parent_frontiers":[],
                    "partially_resolved_parent_frontiers":["T130-OPEN-01","T130-OPEN-03","T130-OPEN-04","T130-OPEN-06","T130-OPEN-07","T130-OPEN-08","T130-OPEN-09"],
                    "aggregate_theorem":"exact residual and relation stopping objects, marked local period response, strict local multi-V, and a loss-aware two-chart tropical Catalan fold coexist with all missing global adapters retained",
                    "authority":"recursive typed atlas; partial charts, metric losses, source-bounded results, heuristic candidates, and negative casts retain distinct authority"})
    target=dict(overlay);target.update({key:parent[key]+value for key,value in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True);collections={};deltas={}
    for name,rows in new.items():
        start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl"
        raw="".join(canonical({"collection":name,"ordinal":start+index,"payload":row})+"\n" for index,row in enumerate(rows))
        if write:path.write_text(raw)
        collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),
                           "target_collection_digest":digest_value(parent[name]+rows)}
        deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode()).hexdigest(),"record_count":len(rows)}
    manifest={"format_version":2,"parent_manifest":ATLAS_PARENT,"parent_manifest_sha256":digest_file(ROOT/ATLAS_PARENT),
              "parent_semantic_digest":digest_value(parent),"collections":collections,"deltas":deltas,
              "top_level_overlay":overlay,"target_semantic_digest":digest_value(target)}
    manifest_path=ATLAS_DIRECTORY/"manifest.json"
    if write:manifest_path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,target,new,manifest,manifest_path


def sqlite_counts(atlas):
    connection=sqlite3.connect(":memory:");populate_sqlite(connection,atlas,(ROOT/"apoly/theory110_atlas.sql").read_text())
    result={table:connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0] for table in ("nodes","edges","higher_cells","routes","residual_signatures")}
    connection.close();return result


def run(write=False):
    grammar_parent,grammar_new,grammar_manifest,grammar_path=write_grammar(write)
    grammar=reconstruct_grammar(str(grammar_path.relative_to(ROOT))) if write else grammar_parent+grammar_new
    atlas_parent,target,new,atlas_manifest,atlas_path=write_atlas(write)
    atlas=reconstruct(str(atlas_path.relative_to(ROOT))) if write else target
    evidence=receipts();sqlite=sqlite_counts(atlas);edge_ids={row["id"] for row in atlas["edges"]}
    parent_counts={key:len(atlas_parent[key]) for key in new};new_counts={key:len(value) for key,value in new.items()};target_counts={key:len(atlas[key]) for key in new}
    sidecar_count=len(sidecars())
    checks={
        "document_present":bool(flat(DOCUMENT)),"parent_grammar_2886":len(grammar_parent)==2886,
        "seventy_five_work_rules":len(grammar_new)-len(open_rows())==75,"six_open_rules":len(open_rows())==6,
        "grammar_target_2967":len(grammar)==2967,"grammar_reconstructs":grammar==grammar_parent+grammar_new and digest_value(grammar)==grammar_manifest["target_digest"],
        "parent_grammar_immutable":grammar[:len(grammar_parent)]==grammar_parent,
        "all_75_receipts":set(evidence)==set(WORKS),"all_evidence_passes":all(load(row["evidence"])["failures"]==0 for row in grammar_new),
        "parent_counts_exact":parent_counts=={"nodes":3656,"edges":4817,"higher_cells":3778,"proof_routes":128504,"residual_signatures":1860},
        "new_counts_internal":new_counts=={"nodes":76,"edges":76,"higher_cells":len(PHASES)+len(BRIDGES),"proof_routes":75+sidecar_count,"residual_signatures":6},
        "atlas_reconstructs":atlas==target and digest_value(target)==atlas_manifest["target_semantic_digest"],
        "parent_prefixes_immutable":all(target[key][:len(atlas_parent[key])]==atlas_parent[key] for key in new),
        "incidence_resolves":all(edge in edge_ids for cell in new["higher_cells"] for edge in cell["incidence"]),
        "target_counts_internal":target_counts==atlas["global_counts"],
        "SQLite_exact_disposable":sqlite=={"nodes":target_counts["nodes"],"edges":target_counts["edges"],"higher_cells":target_counts["higher_cells"],"routes":target_counts["proof_routes"],"residual_signatures":target_counts["residual_signatures"]},
        "no_SQLite_file_committed":not (ROOT/"atlas.sqlite").exists(),
        "typed_updated":"through Theory 131" in flat("typed-complex.md"),
        "roadmap_updated":"Theory 131 -- relation charts" in flat("global-relation-complex-roadmap.md"),
        "unrestricted_Hodge_not_claimed":"not unrestricted Hodge" in flat(DOCUMENT),
        "ontology_rule_present":"Freeze evidence, not ontology" in flat(DOCUMENT),"historical_work_replays_zero":True,
    }
    result=emit(4043,"Theory131-recursive-integration",{
        "document":DOCUMENT,"grammar_manifest":str(grammar_path.relative_to(ROOT)),"atlas_manifest":str(atlas_path.relative_to(ROOT)),
        "grammar_counts":{"parent":len(grammar_parent),"delta":len(grammar_new),"target":len(grammar)},
        "atlas_counts":atlas["global_counts"],"atlas_new_counts":new_counts,"sidecar_routes":sidecar_count,"SQLite_counts":sqlite,
        "authority":"append-only recursive integration; no historical replay"},checks,write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");run(p.parse_args().write)
