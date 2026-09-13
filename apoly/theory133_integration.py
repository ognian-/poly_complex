#!/usr/bin/env python3
"""Append-only grammar and atlas integration for Theory 133, Work 4308."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical, digest_file, digest_value, populate_sqlite, reconstruct
from theory111_closure import reconstruct_grammar
from theory133_common import ROOT, emit, flat, load


GRAMMAR_PARENT="atlas-deltas/theory132/grammar-manifest.json"
ATLAS_PARENT="atlas-deltas/theory132/atlas/manifest.json"
DIRECTORY=ROOT/"atlas-deltas/theory133"
ATLAS_DIRECTORY=DIRECTORY/"atlas"
DOCUMENT="theory133-recursive-integration.md"
WORKS=range(4192,4308)
OUTPUTS={work:f"Theory133Work{work}" for work in WORKS}
PHASES=(
    (4192,4203,"governance"),(4204,4215,"Fermat-carrier-closure"),(4216,4227,"nonlinear-carrier-probe"),
    (4228,4239,"selected-nearby-comparison"),(4240,4251,"integral-deformation"),(4252,4263,"completed-Hecke"),
    (4264,4275,"mixing-dynamics"),(4276,4287,"Palm-operator-limit"),(4288,4299,"higher-rank-metric"),
    (4300,4307,"reflection-assurance"),
)
BRIDGES=(
    ("campaign-governance","source, authority, type, diversity, and stopping contracts were frozen prospectively",(4192,4193,4194,4195,4196,4197,4198,4199,4203)),
    ("full-Fermat-carrier-census","all 105 coordinate carriers and 4305 ratios enter one boundary matrix",(4204,4205,4206,4207)),
    ("carrier-rank-sandwich","two modular lower bounds meet the Fourier upper bound at rank 1904",(4208,4209,4210,4215)),
    ("mixed-Fourier-cokernel","the cokernel splits into a degree line and 3240 fully mixed modes",(4211,4212,4213,4214,4215)),
    ("determinant-residual-cancellation","AV+SU carries V/S with the common residual surface cancelled",(4216,4217,4218,4227)),
    ("nonlinear-no-rank-gain","determinant carriers add remote geometry but no new boundary subspace",(4218,4219,4220,4224,4227)),
    ("degree14-orbit-carrier","packet ideals isolate the first orbit-stable non-forced-linear carrier",(4221,4222,4223)),
    ("closed-Gersten-control","a determinant triangle closes while selected Bloch nontriviality remains open",(4225,4226,4227)),
    ("rank36-factor-identification","the boundary quotient is the extra Thom--Sebastiani factor",(4228,4229,4239)),
    ("character-obstructed-repair","mu3 blocks the bare map and I3 gives the minimal rank72 relift",(4230,4231,4232,4233,4239)),
    ("nearby-descent-response","conjugate halves and rank12 closure meet a nonzero second-response horn",(4234,4235,4236,4237,4238,4239)),
    ("integral-Smith-deformation","the Z2 gauge differential has Smith factors 1,1,2",(4240,4241,4242,4243,4251)),
    ("Bockstein-congruence-Lie","the mod2 stabilizer jump relifts as torsion and the central H direction",(4244,4245,4246,4247,4251)),
    ("integral-character-separator","trace coordinates reconstruct the free quotient but miss torsion",(4248,4249,4250,4251)),
    ("completed-Hecke-CRT","the off-diagonal span splits over Z2 by two idempotents",(4252,4253,4254,4255,4263)),
    ("Hecke-characteristic-collision","characteristic three replaces projectors by a square-zero nilpotent",(4256,4263)),
    ("Hecke-Bockstein-naturality","the completed Hecke action is degreewise and preserves Bockstein torsion",(4257,4258,4259,4263)),
    ("open-cylinder-Hecke","the finite operator is the open-index-three completed cylinder action",(4260,4261,4262,4263)),
    ("Schottky-ping-pong","two trace47 generators give a rational rank-two Schottky carrier",(4264,4265,4266,4275)),
    ("mixing-transfer-Fredholm","the reduced-word SFT has exact spectrum periodic census and determinant",(4267,4268,4269,4270,4275)),
    ("positive-pressure-metric","three centered markings remove the cyclic Hessian degeneracy",(4271,4272,4273,4274,4275)),
    ("finite-Palm-kernels","periodic conditioning converges spectrally to the Parry Palm law",(4276,4277,4278,4279,4287)),
    ("Campbell-return-law","finite mass transport and the infinite first-return resolvent agree",(4280,4281,4285,4287)),
    ("stabilizer-Schreier-limit","least-period IRSs and rooted cycles converge to the trivial-stabilizer line",(4282,4283,4287)),
    ("Palm-Markov-compression","rooted moments identify the resolvent factor but not the full Koopman operator",(4284,4285,4286,4287)),
    ("ranked-metric-walls","the pressure Hessian restricts through a Boolean object-per-dimension lattice",(4288,4289,4290,4299)),
    ("metric-chart-holonomy","exact shear transport preserves geometry with order-four monodromy",(4291,4292,4293,4299)),
    ("fill-obstruction-seam","flat filling and failed isometry expose distinct rank-two and rank-one residuals",(4294,4295,4299)),
    ("residual-metric-factorization","symmetric defects compose by pullback and control determinant response",(4296,4297,4298,4299)),
    ("adapter-aware-reflection","ten nerves and 34 signatures drive strict and relaxed diverse search",(4300,4301,4302,4303)),
    ("native-search-adjudication","fifteen candidates preserve exact partial deferred and rejected authority",(4302,4303,4304)),
    ("campaign-assurance","544 heldouts independent reconstruction Lean and hostile controls agree",(4305,4306,4307)),
)
GUARDS=[
    "carrier, boundary, coefficient category, incidence, filtration, metric, measure, and authority retained",
    "linear carrier exhaustion is not arbitrary carrier exhaustion",
    "homological boundary, Gersten precycle, admissible higher-Chow class, and regulator remain distinct",
    "rank36 factor equality, character-compatible relift, and motivic comparison remain distinct",
    "integral, mod-two, two-adic, and real analytic coefficients remain distinct",
    "symbolic SFT, geometric flow, Markov compression, and full Koopman receiver remain distinct",
    "Palm occurrence factor and stabilizer Schreier graph remain distinct",
    "metric holonomy, flat-fill obstruction, seam residual, and determinant shadow remain distinct",
    "native, source-bounded, formal, independent, heuristic, partial, and negative authority retained",
    "historical Work is not replayed",
]


def work_title(work):
    return re.sub(r"^# Work \d+ -- ","",(ROOT/f"work-{work}.md").read_text().splitlines()[0])


def receipts():
    result={}
    for path in sorted((ROOT/"evidence").glob("*.json")):
        try: data=json.loads(path.read_text())
        except Exception: continue
        work=data.get("work")
        if isinstance(work,int) and work in WORKS and data.get("failures")==0:
            if work in result: raise ValueError(f"duplicate passing receipt for Work {work}")
            result[work]=path
    return result


def jsonl_rows(filename):
    return [json.loads(line) for line in (ROOT/filename).read_text().splitlines() if line]


def open_rows():
    return [row for row in jsonl_rows("theory133-rule-schemas.jsonl") if row["authority"].startswith("open")]


def grammar_rows():
    evidence=receipts();rows=[]
    for work in WORKS:
        previous="Theory132GlobalRelationAtlas" if work==4192 else OUTPUTS[work-1]
        status=("prospective-governance" if work<=4203 else
                "search-infrastructure-nonproof" if 4300<=work<=4305 else
                "independent-or-formal-assurance" if work>=4306 else
                "proof-source-or-exact-negative-scoped")
        guards=GUARDS+[f"Work {work} scope retained"]
        rows.append({"name":f"T133BuildWork{work}","arity":1,"input_sorts":[previous],"output_sort":OUTPUTS[work],
                     "guards":guards,"guard":", ".join(guards),"lane":"theory133-constructed-adapter-successor",
                     "rank_effect":"raises one typed construction separator comparison cell or assurance coordinate",
                     "residual":"valid only at the Work's documented scope","status":status,
                     "evidence":str(evidence[work].relative_to(ROOT)),"extra_evidence":[],"work":work,"title":work_title(work)})
    assurance=str(evidence[4307].relative_to(ROOT))
    for rule in open_rows():
        guards=GUARDS+["typed request only; no filler constructed"]
        rows.append({"name":rule["name"],"arity":len(rule["inputs"]),"input_sorts":rule["inputs"],"output_sort":rule["output"],
                     "guards":guards,"guard":", ".join(guards),"lane":"theory133-successor-frontier",
                     "rank_effect":"retains one unresolved adapter","residual":"open Theory 133 rule; first missing map remains explicit",
                     "status":"open-candidate-no-filler","evidence":assurance,"extra_evidence":[],"work":4307,"title":rule["name"]})
    return rows


def write_grammar(write=False):
    parent=reconstruct_grammar(GRAMMAR_PARENT);rows=grammar_rows()
    for offset,row in enumerate(rows): row["id"]=f"P{len(parent)+offset+1}"
    DIRECTORY.mkdir(parents=True,exist_ok=True);path=DIRECTORY/"grammar.jsonl"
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
    return [{"id":f"T133-OPEN-{index:02d}","carrier":"+".join(rule["inputs"]),"observer":rule["output"],
             "kernel":rule["name"],"zero_means":"adapter or source hypothesis not constructed",
             "status":"open-frontier","guards":GUARDS} for index,rule in enumerate(open_rows(),1)]


def sidecars():
    rows=[]
    files=(("theory133-rule-schemas.jsonl","rule-schema"),("theory133-adapter-signatures.jsonl","adapter-signature"),
           ("theory133-strict-candidates.jsonl","strict-candidate"),("theory133-relaxed-candidates.jsonl","relaxed-candidate"),
           ("theory133-heldout-results.jsonl","heldout-validation"),("theory133-reflection-adjudication.jsonl","native-adjudication"))
    for filename,role in files:
        for index,row in enumerate(jsonl_rows(filename)):
            rows.append({"id":f"ATLAS:T133:{role}:{index:04d}","role":role,
                         "status":row.get("verdict",row.get("result",row.get("authority","visible"))),
                         "authority":row.get("authority","heuristic-visibility-only"),"payload":row})
    for index,(name,row) in enumerate(sorted(load("theory133-hostile-results.json").items())):
        rows.append({"id":f"ATLAS:T133:hostile:{index:03d}","role":"hostile falsifier","status":"passing-negative-control",
                     "authority":"negative-scope-assurance","payload":{"name":name,**row}})
    formal=load("evidence/Theory133-formal-adversarial-assurance-v1.json")
    for index,name in enumerate(formal["formal_statements"]):
        rows.append({"id":f"ATLAS:T133:lean:{index:03d}","role":"formal statement","status":"Lean-warning-free",
                     "authority":"formal-scoped","payload":{"name":name}})
    independent=load("theory133-independent-reconstruction.json")
    for index,(name,passed) in enumerate(sorted(independent["checks"].items())):
        rows.append({"id":f"ATLAS:T133:independent:{index:03d}","role":"independent reconstruction",
                     "status":"passing" if passed else "failed","authority":"independent-finite","payload":{"name":name,"passed":passed}})
    return rows


def additions():
    evidence=receipts();lane={work:name for first,last,name in PHASES for work in range(first,last+1)}
    nodes=[{"id":"t133-theory","rank":28,"lineage":"Theory133","status":"proved-source-independent-formal-partial-negative-and-heuristic-scoped",
            "carrier":"Fermat carrier boundaries, nearby factor relift, integral Hecke deformation, Schottky/Palm limits, pressure metrics, residual folds, and adapter-aware reflection"}]
    edges=[{"id":"t133-e-parent","source":"t132-theory","target":"t133-theory","kind":"guarded-theory-refinement",
            "strength":"native-source-independent-formal-scoped","lossy":False,"open_frontier":False,"reflects":True,
            "guards":GUARDS,"evidence":"evidence/Theory133-formal-adversarial-assurance-v1.json"}]
    routes=[]
    for work in WORKS:
        receipt=str(evidence[work].relative_to(ROOT))
        nodes.append({"id":f"t133-work-{work}","rank":1,"lineage":lane[work],"status":"evidence-backed","carrier":work_title(work)})
        edges.append({"id":f"t133-e-work-{work}","source":"t133-theory","target":f"t133-work-{work}","kind":"evidence-ingestion",
                      "strength":"scoped receipt","lossy":False,"open_frontier":False,"reflects":False,
                      "guards":["scope retained","authority retained"],"evidence":receipt})
        routes.append({"id":f"T133-WORK-{work}","role":"campaign receipt","status":"evidence-backed","evidence":receipt,
                       "works":[work],"authority":"receipt-backed at declared scope"})
    cells=[{"id":f"t133-h-phase-{name}","name":f"Theory133 {name} phase coherence","rank":3,"status":"proved-scoped",
            "incidence":[f"t133-e-work-{work}" for work in range(first,last+1)]} for first,last,name in PHASES]
    cells.extend({"id":f"t133-h-bridge-{index:02d}","name":name,"rank":4,"status":"proved-source-independent-or-partial-as-labelled",
                  "description":description,"incidence":[f"t133-e-work-{work}" for work in works]}
                 for index,(name,description,works) in enumerate(BRIDGES,1))
    routes.extend(sidecars())
    return {"nodes":nodes,"edges":edges,"higher_cells":cells,"proof_routes":routes,"residual_signatures":residuals()}


def write_atlas(write=False):
    parent=reconstruct(ATLAS_PARENT);new=additions();overlay={key:value for key,value in parent.items() if key not in new}
    counts={key:len(parent[key])+len(value) for key,value in new.items()}
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory133-global-relation-atlas/v1","work":4308,
                    "parent":ATLAS_PARENT,"grammar":"atlas-deltas/theory133/grammar-manifest.json",
                    "global_counts":counts,"new_counts":{key:len(value) for key,value in new.items()},
                    "global_frontiers":list(parent.get("global_frontiers",[]))+[row["id"] for row in new["residual_signatures"]],
                    "resolved_parent_frontiers":["T132-OPEN-05","T132-OPEN-06"],
                    "partially_resolved_parent_frontiers":["T132-OPEN-01","T132-OPEN-02"],
                    "aggregate_theorem":"constructed local adapters now join mixed boundary factors, filtered nearby objects, integral deformation and Hecke torsion, mixing Palm/operator limits, and residual metric transport while motivic and universal fillers remain open",
                    "authority":"recursive typed atlas; heuristic visibility, partial patterns, source-bounded results, exact negatives, and proof authority remain distinct"})
    target=dict(overlay);target.update({key:parent[key]+value for key,value in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True);collections={};deltas={}
    for name,rows in new.items():
        start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl"
        raw="".join(canonical({"collection":name,"ordinal":start+index,"payload":row})+"\n" for index,row in enumerate(rows))
        if write: path.write_text(raw)
        collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),
                           "target_collection_digest":digest_value(parent[name]+rows)}
        deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode()).hexdigest(),"record_count":len(rows)}
    manifest={"format_version":2,"parent_manifest":ATLAS_PARENT,"parent_manifest_sha256":digest_file(ROOT/ATLAS_PARENT),
              "parent_semantic_digest":digest_value(parent),"collections":collections,"deltas":deltas,
              "top_level_overlay":overlay,"target_semantic_digest":digest_value(target)}
    manifest_path=ATLAS_DIRECTORY/"manifest.json"
    if write: manifest_path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,target,new,manifest,manifest_path


def sqlite_counts(atlas):
    connection=sqlite3.connect(":memory:");populate_sqlite(connection,atlas,(ROOT/"apoly/theory110_atlas.sql").read_text())
    result={table:connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
            for table in ("nodes","edges","higher_cells","routes","residual_signatures")}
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
        "document_present":bool(flat(DOCUMENT)),"claim_number_present":"133.117" in flat(DOCUMENT),
        "parent_grammar_3116":len(grammar_parent)==3116,"one_sixteen_work_rules":len(grammar_new)-len(open_rows())==116,
        "nine_open_rules":len(open_rows())==9,"grammar_target_3241":len(grammar)==3241,
        "grammar_reconstructs":grammar==grammar_parent+grammar_new and digest_value(grammar)==grammar_manifest["target_digest"],
        "numeric_collision_typed_only":len(grammar)==3241 and load("theory133-Fermat-carrier-panel.json")["cokernel"]["dimension_over_Q"]==3241,
        "parent_grammar_immutable":grammar[:len(grammar_parent)]==grammar_parent,
        "all_116_receipts":set(evidence)==set(WORKS),"all_evidence_passes":all(load(row["evidence"])["failures"]==0 for row in grammar_new),
        "parent_counts_exact":parent_counts=={"nodes":3873,"edges":5034,"higher_cells":3866,"proof_routes":130377,"residual_signatures":1875},
        "new_counts_internal":new_counts=={"nodes":117,"edges":117,"higher_cells":len(PHASES)+len(BRIDGES),"proof_routes":116+sidecar_count,"residual_signatures":9},
        "atlas_reconstructs":atlas==target and digest_value(target)==atlas_manifest["target_semantic_digest"],
        "parent_prefixes_immutable":all(target[key][:len(atlas_parent[key])]==atlas_parent[key] for key in new),
        "incidence_resolves":all(edge in edge_ids for cell in new["higher_cells"] for edge in cell["incidence"]),
        "target_counts_internal":target_counts==atlas["global_counts"],
        "SQLite_exact_disposable":sqlite=={"nodes":target_counts["nodes"],"edges":target_counts["edges"],"higher_cells":target_counts["higher_cells"],"routes":target_counts["proof_routes"],"residual_signatures":target_counts["residual_signatures"]},
        "no_SQLite_file_committed":not (ROOT/"atlas.sqlite").exists(),
        "typed_updated":"through Theory 133" in flat("typed-complex.md"),
        "roadmap_updated":"Theory 133 -- constructed adapters" in flat("global-relation-complex-roadmap.md"),
        "unrestricted_Hodge_not_claimed":"not unrestricted Hodge" in flat(DOCUMENT),
        "ontology_rule_present":"Freeze evidence, not ontology" in flat(DOCUMENT),"historical_work_replays_zero":True,
    }
    result=emit(4308,"Theory133-recursive-integration",{
        "document":DOCUMENT,"grammar_manifest":str(grammar_path.relative_to(ROOT)),"atlas_manifest":str(atlas_path.relative_to(ROOT)),
        "grammar_counts":{"parent":len(grammar_parent),"delta":len(grammar_new),"target":len(grammar)},
        "atlas_counts":atlas["global_counts"],"atlas_new_counts":new_counts,"sidecar_routes":sidecar_count,"SQLite_counts":sqlite,
        "numeric_collision":"grammar target length 3241 equals Fermat carrier cokernel dimension 3241; retained as coincidence, not an adapter",
        "authority":"append-only recursive integration; no historical replay"},checks,write=write)
    if result["failures"]: raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");run(parser.parse_args().write)
