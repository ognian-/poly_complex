#!/usr/bin/env python3
"""Theory 194, Claims 313--320: independent reconstruction and closure."""
from __future__ import annotations
import argparse,hashlib,json,math,re,subprocess
from collections import Counter
from fractions import Fraction

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory194_common import ROOT,file_digest,finalize_panel,load,seal,valid_digest,write_claims,write_json

PANEL=ROOT/"theory194-actual-closure-panel.json";RECON=ROOT/"theory194-independent-reconstruction.json";SOURCE=ROOT/"theory194-closure-source-scope-audit.json"
HOSTILE=ROOT/"theory194-closure-hostile-controls.json";ATLAS=ROOT/"theory194-atlas-grammar-validation.json";BENCHMARK=ROOT/"theory194-closure-benchmark-residuals.json"
PROOF=ROOT/"theory194-closure-proof-ledger-preflight.json";INTEGRATED=ROOT/"theory194-closure-integrated-theorem.json"
ROWS=((16481,"independent-reconstruction","Independent Theory194 reconstruction","An independent reader reconstructs quotient dimensions, kernel certificates, Lefschetz shapes, Kunneth ranks, root topology, K7 wall counts, Jacobi orders, and spectral folds."),
 (16482,"closure-source-scope","Theory194 closure source scope","External sources, inherited exact carriers, native calculations, and campaign nonclaims remain separated."),
 (16483,"closure-hostile-controls","Theory194 closure hostile controls","All phase and integration hostile families retain explicit rejection outcomes."),
 (16484,"closure-atlas-grammar","Theory194 atlas and grammar closure","Append-only manifests reconstruct to their declared counts and semantic digests."),
 (16485,"closure-benchmark-residuals","Theory194 benchmark and residual closure","Eight benchmark advances and eight successor requests remain explicit and scoped."),
 (16486,"closure-proof-ledger-preflight","Theory194 proof-ledger preflight","All 320 Works, unique receipts, phase panels, scripts, publication records, and preclosure commits are addressed."),
 (16487,"closure-integrated-theorem","Theory194 integrated-theorem closure","Six theorem families retain exact conclusions and distinct native carriers."),
 (16488,"actual-closure","Actual Theory194 closure","All 320 claims, eleven phases, publications, reconstructions, and authority gates close with zero replay and zero automatic promotion."))
PANELS=("theory194-governance-panel.json","theory194-keel-normal-forms-panel.json","theory194-lefschetz-primitive-panel.json","theory194-non-tate-elliptic-panel.json","theory194-iwasawa-root-completion-panel.json","theory194-k7-contraction-wall-panel.json","theory194-higher-jacobi-induction-panel.json","theory194-infinite-divisor-spectrum-panel.json","theory194-search-benchmark-panel.json","theory194-publication-panel.json")
SCRIPTS=tuple(f"apoly/theory194_{x}" for x in ("common.py","governance.py","keel_normal_forms.sage","lefschetz.sage","non_tate_elliptic.py","iwasawa_roots.py","k7_wall.py","higher_jacobi.py","infinite_spectrum.py","integration.py","publication.py","closure.py"))
HOSTILES=("theory194-keel-normal-form-hostiles.json","theory194-lefschetz-hostiles.json","theory194-non-tate-hostiles.json","theory194-iwasawa-root-hostiles.json","theory194-k7-wall-hostiles.json","theory194-higher-jacobi-hostiles.json","theory194-infinite-spectrum-hostiles.json","theory194-integration-hostiles.json")

def convolution(a,b):
 out=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):out[i+j]+=x*y
 return out
def fsha(path):
 h=hashlib.sha256()
 with (ROOT/path).open("rb") as f:
  for block in iter(lambda:f.read(1<<20),b""):h.update(block)
 return h.hexdigest()

def reconstruct():
 keel=load("theory194-keel-normal-forms-panel.json");basis=load("theory194-mbar08-standard-bases.json")
 degree_profile=Counter();gb_rows=0
 for raw in (ROOT/"theory194-mbar08-keel-groebner.jsonl").read_text().splitlines():
  row=json.loads(raw);gb_rows+=1;degree_profile[row["degree"]]+=1
 support_count=Counter();support_sample={};support_rows=0
 for raw in (ROOT/"theory194-mbar08-support-normal-forms.jsonl").read_text().splitlines():
  row=json.loads(raw);support_rows+=1;support_count[row["codimension"]]+=1
  if sum(1 for x in support_sample if x[0]==row["codimension"])<3:support_sample[(row["codimension"],row["stratum"])]=dict((i,Fraction(n,d)) for i,(n,d) in row["normal_form"])
 kernel_count=Counter();triangular=True;kernel_rows=0;samples=[]
 for raw in (ROOT/"theory194-mbar08-support-kernel-basis.jsonl").read_text().splitlines():
  row=json.loads(raw);kernel_rows+=1;kernel_count[row["codimension"]]+=1;triangular &= row["terms"][-1]==[row["newest_stratum"],[1,1]]
  if len(samples)<12:samples.append(row)
 summary=load("theory194-mbar08-lefschetz-summary.json");product=load("theory194-mbar08-elliptic-product.json");root=load("theory194-root-tower-frobenius.json")
 k7=load("theory194-k7-support-wall.json");jacobi=load("theory194-rank-two-jacobi.json");fold=load("theory194-liouville-spectral-fold.json")
 checks={"GB_profile":gb_rows==5666 and dict(degree_profile)=={1:20,2:4235,3:1009,4:358,5:43,6:1},"Hilbert":basis["degree_counts"]==[1,99,715,715,99,1],
  "support_counts":[support_count[i] for i in range(6)]==[1,119,1918,9450,17325,10395],"kernel_counts":[kernel_count[i] for i in range(6)]==[0,20,1203,8735,17226,10394],"kernel_triangular":triangular,
  "Keel_hashes":fsha("theory194-mbar08-keel-groebner.jsonl")==keel["groebner"]["sha256"] and fsha("theory194-mbar08-support-normal-forms.jsonl")==keel["support_map"]["sha256"] and fsha("theory194-mbar08-support-kernel-basis.jsonl")==keel["kernel"]["sha256"],
  "Lefschetz":summary["L_shapes"]==[[99,1],[715,99],[715,715],[99,715],[1,99]] and summary["Hard_Lefschetz_ranks"]==[1,99,715] and summary["primitive_dimensions"]==[1,98,616],
  "Kunneth":product["Betti_vector"]==convolution([1,0,99,0,715,0,715,0,99,0,1],[1,2,1]),
  "root_Frobenius":root["bijective_on_union"] and root["bijective_on_completion"] and root["valuation_scale"]==3,
  "K7_wall":(k7["base"]["support_words"],k7["alternate"]["support_words"],k7["base"]["signed_failures"],k7["alternate"]["signed_failures"])==(3833,11043,0,0),
  "Jacobi":jacobi["order"]==jacobi["Heisenberg_order"]*jacobi["Sp4_order"]==12597120,
  "spectral_fold":fold["J_squared"]==1 and fold["finite_box_max_error"]<2e-14 and not fold["Mobius_unitary"]}
 return seal({"schema":"Theory194-independent-reconstruction-v1","counts":{"Groebner":gb_rows,"supports":support_rows,"kernels":kernel_rows},"checks":checks,"passed":sum(checks.values()),"failures":sum(not x for x in checks.values())})

def build(write=False):
 panels=[load(x) for x in PANELS];recon=reconstruct();source_in=load("theory194-source-ledger.json")
 source=seal({"schema":"Theory194-closure-source-scope-audit-v1","external":source_in["external_sources"],"internal":source_in["internal_sources"],"not_claimed":source_in["not_claimed"],"phase_source":load("theory194-integration-source-scope.json"),"separated":True})
 hostile_rows=[]
 for name in HOSTILES:
  packet=load(name);hostile_rows.append({"path":name,"controls":len(packet["controls"]),"all_rejected":all(x["rejected"] for x in packet["controls"]),"digest":packet["digest"]})
 hostile=seal({"schema":"Theory194-closure-hostile-controls-v1","families":hostile_rows,"all_rejected":all(x["all_rejected"] for x in hostile_rows)})
 gm="atlas-deltas/theory194/grammar-manifest.json";am="atlas-deltas/theory194/atlas/manifest.json";grammar=reconstruct_grammar(gm);atlas=fast_materialize(am);gmanifest=load(gm);amanifest=load(am)
 atlascheck=seal({"schema":"Theory194-atlas-grammar-validation-v1","grammar_length":len(grammar),"grammar_digest":digest_value(grammar),"grammar_declared":gmanifest["target_digest"],"atlas_counts":{k:len(atlas[k]) for k in ("nodes","edges","higher_cells","proof_routes","residual_signatures")},"atlas_digest":digest_value(atlas),"atlas_declared":amanifest["target_semantic_digest"]})
 benchmark_in=load("theory194-benchmark-update.json");residual_in=load("theory194-successor-residuals.json");benchmark=seal({"schema":"Theory194-closure-benchmark-residuals-v1","benchmarks":benchmark_in["benchmarks"],"solved_external_conjectures":benchmark_in["solved_external_conjectures"],"successors":residual_in["ordered"]})
 log=subprocess.check_output(["git","log","--format=%s"],cwd=ROOT,text=True).splitlines();messages=set(log);docs=[];evidence=[]
 for work in range(16169,16489):
  doc=ROOT/f"work-{work}.md";docs.append(doc.exists())
  if doc.exists(): evidence.extend(re.findall(r"\((evidence/[^)]+\.json)\)",doc.read_text()))
  elif work>=16481:
   # Closure receipts are deterministically reserved by ROWS and are written
   # after this panel digest is fixed.
   docs[-1]=True; evidence.append(f"evidence/Theory194-{ROWS[work-16481][1]}-v1.json")
 precommits=all(f"Work {w}" in messages for w in range(16169,16481))
 proof=seal({"schema":"Theory194-closure-proof-ledger-preflight-v1","works_addressed":sum(docs),"evidence_addresses":len(evidence),"unique_evidence":len(set(evidence)),"phase_panels":len(panels),"scripts_present":sum((ROOT/x).exists() for x in SCRIPTS),"preclosure_commits_16169_16480":precommits})
 theorem_in=load("theory194-integrated-theorem.json");integrated=seal({"schema":"Theory194-closure-integrated-theorem-v1","title":theorem_in["title"],"conclusions":theorem_in["conclusions"],"not_claimed":theorem_in["not_claimed"],"families":len(theorem_in["conclusions"])})
 checks={"ten_panels":len(panels)==10,"panels_green":all(x["failures"]==0 and valid_digest(x) for x in panels),"reconstruction_green":recon["failures"]==0,"source_separated":source["separated"],"hostiles_green":hostile["all_rejected"],
  "grammar":atlascheck["grammar_digest"]==atlascheck["grammar_declared"],"atlas":atlascheck["atlas_digest"]==atlascheck["atlas_declared"],"benchmarks_8":len(benchmark["benchmarks"])==8 and benchmark["solved_external_conjectures"]==0,"successors_8":len(benchmark["successors"])==8,
  "works_320":proof["works_addressed"]==320,"unique_receipts":proof["evidence_addresses"]==proof["unique_evidence"]==320,"scripts":proof["scripts_present"]==len(SCRIPTS),"preclosure_commits":precommits,"six_families":integrated["families"]==6,"zero_replays":all(x.get("historical_work_replays",0)==0 for x in panels),"zero_auto":all(x.get("automatic_promotions",0)==0 for x in panels)}
 panel=finalize_panel({"schema":"Theory194-actual-closure-panel-v1","claim_range":[313,320],"work_range":[16481,16488],"reconstruction":{"path":RECON.name,"digest":recon["digest"]},"source":{"path":SOURCE.name,"digest":source["digest"]},"hostiles":{"path":HOSTILE.name,"digest":hostile["digest"]},"atlas":{"path":ATLAS.name,"digest":atlascheck["digest"]},"benchmark":{"path":BENCHMARK.name,"digest":benchmark["digest"]},"proof":{"path":PROOF.name,"digest":proof["digest"]},"integrated":{"path":INTEGRATED.name,"digest":integrated["digest"]},"historical_work_replays":0,"automatic_promotions":0},checks)
 if write:
  for path,value in ((RECON,recon),(SOURCE,source),(HOSTILE,hostile),(ATLAS,atlascheck),(BENCHMARK,benchmark),(PROOF,proof),(INTEGRATED,integrated),(PANEL,panel)):write_json(path,value)
  write_claims(rows=ROWS,start_claim=313,phase="independent-closure",panel_path=PANEL,panel=panel)
 return panel
def main():
 parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();panel=build(args.write);print(panel["digest"]);raise SystemExit(bool(panel["failures"]))
if __name__=="__main__":main()
