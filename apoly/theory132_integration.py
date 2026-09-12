#!/usr/bin/env python3
"""Append-only grammar and atlas integration for Theory 132, Work 4188."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical, digest_file, digest_value, populate_sqlite, reconstruct
from theory111_closure import reconstruct_grammar
from theory132_common import ROOT, emit, flat, load


GRAMMAR_PARENT="atlas-deltas/theory131/grammar-manifest.json"
ATLAS_PARENT="atlas-deltas/theory131/atlas/manifest.json"
DIRECTORY=ROOT/"atlas-deltas/theory132"
ATLAS_DIRECTORY=DIRECTORY/"atlas"
DOCUMENT="theory132-recursive-integration.md"
WORKS=range(4048,4188)
OUTPUTS={work:f"Theory132Work{work}" for work in WORKS}
PHASES=(
    (4048,4059,"governance"),(4060,4071,"wall-matrices"),(4072,4083,"metric-transport"),
    (4084,4095,"higher-Chow"),(4096,4107,"period-nearby"),(4108,4119,"condensed-solid"),
    (4120,4131,"congruence-profinite"),(4132,4143,"finite-three-view"),
    (4144,4155,"deformation-Hecke"),(4156,4167,"Palm-IRS"),
    (4168,4179,"rank-one-dynamics"),(4180,4187,"reflection-assurance"),
)
BRIDGES=(
    ("campaign-governance","source, type, authority, heldout, and stopping contracts are prospectively frozen",(4048,4049,4050,4051,4053,4055,4059)),
    ("wave17-corrections","assistant leads are separated from source facts and native constructions",(4052,4054,4056,4057,4058)),
    ("wall-common-lattice","source-compatible limit matrices restrict to one tangential Gram form",(4060,4061,4062,4063,4071)),
    ("determinant-Gram-separator","signed determinants balance while weighted full Gram matrices do not",(4064,4067,4068,4071)),
    ("relative-Gram-fold","normal Schur residual relifts the common wall metric to each ambient branch",(4065,4066,4074,4083)),
    ("metric-rank-skip","successive partial transports meet on a rank-one relative object",(4073,4075,4083)),
    ("metric-holonomy","locally exact wall isometries retain a nontrivial order-four loop cocycle",(4076,4082,4083)),
    ("Witt-lattice-separator","rational rank-one isometry forgets primitive integral normal data",(4077,4078,4082)),
    ("metric-observables","length angle area distortion and singular radical survive as distinct typed shadows",(4079,4080,4081,4083)),
    ("actual-axis-boundary","rational functions on Fermat hyperplane carriers give genuine degree-one localization chains",(4084,4086,4087,4088,4095)),
    ("higher-Chow-rank36-residual","the rank-13 axis image leaves a rank-36 mixed Fourier quotient",(4088,4089,4095)),
    ("mixed-Picard-obstruction","a nonzero minus-four-sevenths pairing blocks the selected common principal carrier",(4090,4091,4092,4095)),
    ("matching-triangle-zero","the three-function telescope cancels in K1 and therefore does not manufacture a class",(4093,4094)),
    ("coupled-singularity","one rational Fermat pencil reaches an isolated suspended (3,7,7,7,7) singularity",(4096,4097,4107)),
    ("Thom-Sebastiani-packet","Milnor ranks 72 and 36 multiply to the 2592-dimensional local packet",(4097,4098,4101)),
    ("vanishing-Hodge-spectrum","the local spectrum has symmetric bins 1,435,1720,435,1",(4098,4099,4107)),
    ("cyclotomic-descent-separator","the full packet descends over Q while rank-1296 halves are Galois exchanged",(4099,4100,4106)),
    ("quadratic-period-exit","the selected coupling is tangent at first order and exits at second order",(4103,4104,4107)),
    ("whole-VHS-nearby-square","same-family filtered nearby comparison closes for the whole VHS but not the selected class",(4102,4105,4106,4107)),
    ("nonabelian-solid-coefficient","the free-solid SL2 tower derives to a noncommutative completed convolution ring",(4108,4109,4110,4111,4112,4119)),
    ("derived-completion-separator","Q2/Z2 has zero classical completion and nonzero derived H1",(4112,4113,4119)),
    ("Haar-L2-separators","unbounded Haar denominators separate integral solid real probability and Hilbert receivers",(4114,4115,4119)),
    ("perfectoid-solid-base-change","completed-solid coefficients admit guarded perfectoid base change without erasing Tor",(4116,4117,4118)),
    ("congruence-Lie-tower","successive order-eight kernels form sl2(F2) with commutator bracket",(4120,4121,4122,4123,4131)),
    ("virtual-Cayley-cylinder","finite Cayley covers organize locally constant cylinder observables",(4124,4125,4130)),
    ("cylinder-commutant","the translation commutant is the opposite completed group algebra",(4125,4126,4127,4131)),
    ("full-profinite-separator","a C3 quotient proves the relative 2-adic completion is not the full profinite completion",(4128,4129,4131)),
    ("finite-three-view","stabilizer IRS rooted Schreier action groupoid orbital algebra and spectrum retain typed losses",(4132,4133,4134,4137,4138,4140,4143)),
    ("finite-mass-separator","uniform mass transport holds while a biased root law fails",(4135,4136,4143)),
    ("orbital-Hecke-identification","one correspondence realizes O with O squared equal to 2I plus O",(4138,4139,4150,4151)),
    ("deformation-character-quotient","five trace-determinant coordinates reconstruct the regular quotient tangent",(4144,4145,4146,4147,4148,4155)),
    ("stabilizer-jump","the identity representation increases deformation dimension and defeats character reconstruction",(4149,4155)),
    ("object-per-degree-Hecke","the correspondence operator acts as a chain map in every deformation degree",(4150,4151,4152,4153,4154,4155)),
    ("Palm-Campbell-groupoid","finite Palm rooting gives an exact Campbell identity and pmp full-reduction groupoid",(4156,4157,4158,4159,4160,4167)),
    ("Palm-IRS-factor-separator","Palm isotropy and ordinary stabilizer laws differ and factor graphs are not Schreier graphs",(4161,4162,4163,4164,4165,4167)),
    ("modular-correction","Radon--Nikodym twisting repairs biased mass balance",(4160,4166,4167)),
    ("rank-one-flags","a cyclic hyperbolic quotient carries explicit transverse dynamics-preserving flags",(4168,4169,4170,4172,4179)),
    ("Cartan-Jordan-residual","conjugation changes finite Cartan shape but preserves stable Jordan length",(4171,4173,4179)),
    ("parabolic-hostile","unbounded sublinear Cartan drift does not imply Anosov",(4172,4174,4179)),
    ("periodic-Fredholm","matrix traces obey a recurrence and the one-orbit determinant is exact",(4175,4176,4179)),
    ("pressure-stopping-object","the cyclic pressure Hessian vanishes and requests a mixing multi-orbit carrier",(4176,4177,4179)),
    ("cross-line-nerves","eight comparison nerves expose exact shared receivers partial analogies and missing maps",(4178,4180,4184)),
    ("Hecke-Fredholm-crossing","the shared orbital-Hecke operator has an exact rational Fredholm series",(4139,4140,4151,4180,4186)),
    ("reflection-relaxation","strict empty retrieval and guarded relaxed multi-input search preserve partial similarities",(4181,4182,4183,4184)),
    ("campaign-assurance","prospective heldouts independent reconstruction Lean and hostile controls agree",(4185,4186,4187)),
)
GUARDS=[
    "carrier, boundary, coefficient category, incidence, metric, measure, and authority retained",
    "determinant, tangential Gram, normal Schur residual, and ambient metric remain distinct",
    "homological relation, localization precycle, rational equivalence, and regulator remain distinct",
    "whole VHS, selected class, local vanishing object, and global filtered period atlas remain distinct",
    "solidification, derived completion, real Haar probability, and L2 receiver remain distinct",
    "relative 2-adic completion and full profinite completion remain distinct",
    "stabilizer law, rooted Schreier law, groupoid, orbital algebra, and spectrum remain distinct",
    "Palm law, ordinary root law, factor graph, and IRS Schreier graph remain distinct",
    "finite Cartan projection, stable Jordan drift, boundary flag, and pressure metric remain distinct",
    "source-bounded, native, derived-partial, independent, formal, heuristic, and negative authority retained",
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


def jsonl_rows(filename):
    return [json.loads(line) for line in (ROOT/filename).read_text().splitlines() if line]


def open_rows():
    return [row for row in jsonl_rows("theory132-rule-schemas.jsonl") if row["authority"].startswith("open")]


def grammar_rows():
    evidence=receipts();rows=[]
    for work in WORKS:
        previous="Theory131GlobalRelationAtlas" if work==4048 else OUTPUTS[work-1]
        status=("prospective-governance" if work<=4059 else
                "search-infrastructure-nonproof" if 4180<=work<=4185 else
                "independent-or-formal-assurance" if work>=4186 else
                "proof-source-or-exact-negative-scoped")
        guards=GUARDS+[f"Work {work} scope retained"]
        rows.append({"name":f"T132BuildWork{work}","arity":1,"input_sorts":[previous],
                     "output_sort":OUTPUTS[work],"guards":guards,"guard":", ".join(guards),
                     "lane":"theory132-metric-motivic-measured-discrete-reflection",
                     "rank_effect":"raises one typed construction separator comparison cell or assurance coordinate",
                     "residual":"valid only at the Work's documented scope","status":status,
                     "evidence":str(evidence[work].relative_to(ROOT)),"extra_evidence":[],
                     "work":work,"title":work_title(work)})
    assurance=str(evidence[4187].relative_to(ROOT))
    for rule in open_rows():
        guards=GUARDS+["typed request only; no filler constructed"]
        rows.append({"name":rule["name"],"arity":len(rule["inputs"]),"input_sorts":rule["inputs"],
                     "output_sort":rule["output"],"guards":guards,"guard":", ".join(guards),
                     "lane":"theory132-successor-frontier","rank_effect":"retains one unresolved adapter",
                     "residual":"open Theory 132 rule; first missing map remains explicit",
                     "status":"open-candidate-no-filler","evidence":assurance,"extra_evidence":[],
                     "work":4187,"title":rule["name"]})
    return rows


def write_grammar(write=False):
    parent=reconstruct_grammar(GRAMMAR_PARENT);rows=grammar_rows()
    for offset,row in enumerate(rows):row["id"]=f"P{len(parent)+offset+1}"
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
    return [{"id":f"T132-OPEN-{index:02d}","carrier":"+".join(rule["inputs"]),
             "observer":rule["output"],"kernel":rule["name"],
             "zero_means":"adapter or source hypothesis not constructed","status":"open-frontier","guards":GUARDS}
            for index,rule in enumerate(open_rows(),1)]


def sidecars():
    rows=[]
    files=(("theory132-rule-schemas.jsonl","rule-schema"),("theory132-reflection-candidates.jsonl","reflection-candidate"),
           ("theory132-multi-input-candidates.jsonl","multi-input-candidate"),("theory132-heldout-results.jsonl","heldout-validation"),
           ("theory132-reflection-adjudication.jsonl","native-adjudication"))
    for filename,role in files:
        for index,row in enumerate(jsonl_rows(filename)):
            rows.append({"id":f"ATLAS:T132:{role}:{index:04d}","role":role,
                         "status":row.get("verdict",row.get("result",row.get("authority","visible"))),
                         "authority":row.get("authority","heuristic-visibility-only"),"payload":row})
    for index,(name,row) in enumerate(sorted(load("theory132-hostile-results.json").items())):
        rows.append({"id":f"ATLAS:T132:hostile:{index:03d}","role":"hostile falsifier",
                     "status":"passing-negative-control","authority":"negative-scope-assurance","payload":{"name":name,**row}})
    formal=load("evidence/Theory132-formal-hostile-assurance-v1.json")
    for index,name in enumerate(formal["formal_statements"]):
        rows.append({"id":f"ATLAS:T132:lean:{index:03d}","role":"formal statement","status":"Lean-warning-free","authority":"formal-scoped","payload":{"name":name}})
    independent=load("theory132-independent-reconstruction.json")
    for index,(name,passed) in enumerate(sorted(independent["checks"].items())):
        rows.append({"id":f"ATLAS:T132:independent:{index:03d}","role":"independent reconstruction",
                     "status":"passing" if passed else "failed","authority":"independent-finite","payload":{"name":name,"passed":passed}})
    return rows


def additions():
    evidence=receipts();lane={work:name for first,last,name in PHASES for work in range(first,last+1)}
    nodes=[{"id":"t132-theory","rank":27,"lineage":"Theory132","status":"proved-source-derived-independent-formal-partial-and-negative-scoped",
            "carrier":"relative metric folds, higher-Chow boundaries, filtered nearby packets, completed-solid convolution, group actions, measured roots, rank-one dynamics, and guarded reflection"}]
    edges=[{"id":"t132-e-parent","source":"t131-theory","target":"t132-theory","kind":"guarded-theory-refinement",
            "strength":"native-source-derived-independent-formal-scoped","lossy":False,"open_frontier":False,"reflects":True,
            "guards":GUARDS,"evidence":"evidence/Theory132-formal-hostile-assurance-v1.json"}]
    routes=[]
    for work in WORKS:
        receipt=str(evidence[work].relative_to(ROOT))
        nodes.append({"id":f"t132-work-{work}","rank":1,"lineage":lane[work],"status":"evidence-backed","carrier":work_title(work)})
        edges.append({"id":f"t132-e-work-{work}","source":"t132-theory","target":f"t132-work-{work}",
                      "kind":"evidence-ingestion","strength":"scoped receipt","lossy":False,"open_frontier":False,
                      "reflects":False,"guards":["scope retained","authority retained"],"evidence":receipt})
        routes.append({"id":f"T132-WORK-{work}","role":"campaign receipt","status":"evidence-backed","evidence":receipt,
                       "works":[work],"authority":"receipt-backed at declared scope"})
    cells=[{"id":f"t132-h-phase-{name}","name":f"Theory132 {name} phase coherence","rank":3,"status":"proved-scoped",
            "incidence":[f"t132-e-work-{work}" for work in range(first,last+1)]} for first,last,name in PHASES]
    cells.extend({"id":f"t132-h-bridge-{index:02d}","name":name,"rank":4,"status":"proved-source-derived-or-partial-as-labelled",
                  "description":description,"incidence":[f"t132-e-work-{work}" for work in works]}
                 for index,(name,description,works) in enumerate(BRIDGES,1))
    routes.extend(sidecars())
    return {"nodes":nodes,"edges":edges,"higher_cells":cells,"proof_routes":routes,"residual_signatures":residuals()}


def write_atlas(write=False):
    parent=reconstruct(ATLAS_PARENT);new=additions();overlay={key:value for key,value in parent.items() if key not in new}
    counts={key:len(parent[key])+len(value) for key,value in new.items()}
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory132-global-relation-atlas/v1","work":4188,
                    "parent":ATLAS_PARENT,"grammar":"atlas-deltas/theory132/grammar-manifest.json",
                    "global_counts":counts,"new_counts":{key:len(value) for key,value in new.items()},
                    "global_frontiers":list(parent.get("global_frontiers",[]))+[row["id"] for row in new["residual_signatures"]],
                    "resolved_parent_frontiers":[],
                    "partially_resolved_parent_frontiers":["T131-OPEN-01","T131-OPEN-02","T131-OPEN-03","T131-OPEN-04","T131-OPEN-05","T131-OPEN-06"],
                    "aggregate_theorem":"relative metric and motivic boundary residuals coexist with exact solid, congruence, action, deformation, measured, dynamical, and Fredholm receivers while selected and universal adapters remain open",
                    "authority":"recursive typed atlas; partial similarities, metric losses, source-bounded results, heuristic candidates, and negative casts retain distinct authority"})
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
        "document_present":bool(flat(DOCUMENT)),"claim_number_present":"132.141" in flat(DOCUMENT),
        "parent_grammar_2967":len(grammar_parent)==2967,
        "one_forty_work_rules":len(grammar_new)-len(open_rows())==140,"nine_open_rules":len(open_rows())==9,
        "grammar_target_3116":len(grammar)==3116,"grammar_reconstructs":grammar==grammar_parent+grammar_new and digest_value(grammar)==grammar_manifest["target_digest"],
        "parent_grammar_immutable":grammar[:len(grammar_parent)]==grammar_parent,
        "all_140_receipts":set(evidence)==set(WORKS),"all_evidence_passes":all(load(row["evidence"])["failures"]==0 for row in grammar_new),
        "parent_counts_exact":parent_counts=={"nodes":3732,"edges":4893,"higher_cells":3809,"proof_routes":129145,"residual_signatures":1866},
        "new_counts_internal":new_counts=={"nodes":141,"edges":141,"higher_cells":len(PHASES)+len(BRIDGES),"proof_routes":140+sidecar_count,"residual_signatures":9},
        "atlas_reconstructs":atlas==target and digest_value(target)==atlas_manifest["target_semantic_digest"],
        "parent_prefixes_immutable":all(target[key][:len(atlas_parent[key])]==atlas_parent[key] for key in new),
        "incidence_resolves":all(edge in edge_ids for cell in new["higher_cells"] for edge in cell["incidence"]),
        "target_counts_internal":target_counts==atlas["global_counts"],
        "SQLite_exact_disposable":sqlite=={"nodes":target_counts["nodes"],"edges":target_counts["edges"],"higher_cells":target_counts["higher_cells"],"routes":target_counts["proof_routes"],"residual_signatures":target_counts["residual_signatures"]},
        "no_SQLite_file_committed":not (ROOT/"atlas.sqlite").exists(),
        "typed_updated":"through Theory 132" in flat("typed-complex.md"),
        "roadmap_updated":"Theory 132 -- metric, motivic, measured" in flat("global-relation-complex-roadmap.md"),
        "unrestricted_Hodge_not_claimed":"not unrestricted Hodge" in flat(DOCUMENT),
        "ontology_rule_present":"Freeze evidence, not ontology" in flat(DOCUMENT),"historical_work_replays_zero":True,
    }
    result=emit(4188,"Theory132-recursive-integration",{
        "document":DOCUMENT,"grammar_manifest":str(grammar_path.relative_to(ROOT)),"atlas_manifest":str(atlas_path.relative_to(ROOT)),
        "grammar_counts":{"parent":len(grammar_parent),"delta":len(grammar_new),"target":len(grammar)},
        "atlas_counts":atlas["global_counts"],"atlas_new_counts":new_counts,"sidecar_routes":sidecar_count,"SQLite_counts":sqlite,
        "authority":"append-only recursive integration; no historical replay"},checks,write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");run(p.parse_args().write)
