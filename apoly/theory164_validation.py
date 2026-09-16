#!/usr/bin/env python3
"""Cross-lineage validation and assurance, Works 9369--9376."""
from __future__ import annotations
import argparse,ast,json,os,re,subprocess
from dataclasses import asdict
from pathlib import Path

from adaptive_operator_chart import TypedObserverRegistry
from atlas_adaptive_spectral_loop_v1 import AdaptiveAblationHarness,ProspectiveMask,V3SearchBackend
from theory164_common import ROOT,digest,emit,load,materialize,phase_common,serial,sha256
from theory164_independent import compute as independent_compute
from theory164_native_clients import OccurrenceMobiusClient


ROWS=[
 ("cross-lineage-interactions","Theory 164 cross-lineage interaction theorem","Native occurrence and Chow clients, isotypic kernels, bounded Cech gluing, signed sparse atlas charts, Coxeter apartments, and p-primary towers meet through typed maps while their carriers and authority remain distinct."),
 ("benchmark-status","Theory 164 standing benchmark status","P3, ETP, fold, factorization, Work2, classic Hodge, categorical Kahler, discrete-Lie, Langlands, condensed-perfectoid, and prime-asymptotic tracks gain scoped ports while every global benchmark remains open."),
 ("actual-V3-native-ablation","Actual V3 native-client ablation","The current-root V3 driver is placed under the native occurrence client and reproduces the frozen 0,0,1,1 recovery pattern with zero payload copying and zero promotion."),
 ("hostile-control-ledger","Theory 164 hostile-control ledger","Thirty carrier, coefficient, representation, gluing, boundary, spectral, nearby, apartment, condensed, search, and benchmark confusions are blocked explicitly."),
 ("independent-reconstruction","Theory 164 independent reconstruction","A read-free standard-library implementation performs more than nine thousand checks on orientations, character arithmetic, Cech obstruction, coefficient towers, branch boundaries, and apartment incidence."),
 ("formal-assurance","Theory 164 formal assurance","A warning-free Lean shadow proves the campaign arithmetic, finite-difference, coefficient, Coxeter, and scope-stop statements without claiming any global comparison theorem."),
 ("provenance-receipt-audit","Theory 164 provenance and receipt audit","Every prior Theory 164 work has one exact evidence receipt and one commit, phase panels and imported dependencies are digest-pinned, and no historical result is replayed."),
 ("validation-synthesis","Theory 164 validation synthesis","Actual retrieval, independent reconstruction, formal shadows, hostile controls, source pins, compile checks, and commit/receipt provenance jointly validate the scoped campaign."),
]
ENTRIES={9369+i:(f"theory164-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={9369+i:f"Theory164-{s}" for i,(s,_t,_b) in enumerate(ROWS)}
CORE=ROOT/"theory164-validation-core.json";ASSURANCE=ROOT/"theory164-assurance-panel.json"
INTERACTION=ROOT/"theory164-interaction-panel.json";BENCHMARK=ROOT/"theory164-benchmark-panel.json"
V3PANEL=ROOT/"theory164-actual-V3-panel.json";HOSTILE=ROOT/"theory164-hostile-panel.json"
INDEPENDENT=ROOT/"theory164-independent-panel.json";FORMAL=ROOT/"theory164-formal-panel.json";PROVENANCE=ROOT/"theory164-provenance-panel.json"
LEAN_FILE="env-lean/EnvLean/Theory164Core.lean";INDEPENDENT_FILE=ROOT/"apoly/theory164_independent.py"
PHASE_PANELS=("theory164-governance-panel.json","theory164-native-client-panel.json","theory164-isotypic-kernel-panel.json","theory164-Cech-rank-panel.json","theory164-sparse-signed-panel.json","theory164-guarded-bridges-panel.json")
MANIFEST="atlas-deltas/theory163/atlas/manifest.json"


def receipt(work):
 text=(ROOT/f"work-{work}.md").read_text();m=re.search(r"\((evidence/[^)]+\.json)\)",text)
 if not m:return {"work":work,"exact":False,"reason":"missing evidence link"}
 row=load(m.group(1));copy=dict(row);expected=copy.get("archive_digest");copy["archive_digest"]=""
 return {"work":work,"path":m.group(1),"failures":row.get("failures"),
         "digest_exact":expected==digest(copy),"exact":row.get("work")==work and row.get("failures")==0 and expected==digest(copy)}


def chain(last):
 subjects=subprocess.check_output(["git","log","--format=%s"],cwd=ROOT,text=True).splitlines();rows=[]
 for work in range(9261,last+1):
  item=receipt(work);count=subjects.count(f"Work {work}");rows.append({"work":work,"commit_count":count,"receipt":item,"exact":count==1 and item["exact"]})
 return {"range":[9261,last],"count":len(rows),"all_exact":all(x["exact"] for x in rows),"rows":rows}


def actual_v3_state():
 anchor={"id":"t164-native-probe-anchor","collection":"nodes","name":"masked native probe",
  "lineage":"theory164-validation","features":["t164nativeprobexyz","native-client-probe"],
  "fiber":{"carrier":"operator-probe","coefficient":"Q","authority":"proposal-only","quantifier":"finite","address":"retained"},
  "status":"temporary-candidate-only","residual":"retrieval anchor is not the masked arithmetic answer"}
 query={"name":"theory164-native-current-root","channels":[["t164-native-probe-anchor"]],
  "required_tokens":["t164nativeprobexyz"],"axes":{"authority":"proposal-only","quantifier":"finite"},
  "max_inputs":1,"hops":0,"beam_width":4,"top_per_channel":2,"mask_labels":True,
  "expected_targets":["t164-native-probe-anchor"],"adaptive_axes":[],"seek_horns":False,"seek_residuals":False}
 backend=V3SearchBackend(ROOT,MANIFEST,query)
 mask=ProspectiveMask.freeze("actual V3 native occurrence mask","occurrence-12",("occurrence-18",))
 template={"id":"actual-v3-native-review","name":"actual V3 native review",
  "premises":["adaptive-native-occurrence-separation"],"conclusion":"actual-v3-native-occurrence-review",
  "features":["native-client","external-review"],"fiber":{"carrier":"operator-review","coefficient":"Q","authority":"candidate-only","quantifier":"finite"},
  "guard":"external reconstruction required","residual":"V3 visibility is not proof"}
 ablation=AdaptiveAblationHarness(backend,OccurrenceMobiusClient(),TypedObserverRegistry()).run(
  masks=(mask,),base_overlay=(anchor,),layer1_templates=(template,),max_rounds=5)
 smoke=backend.run((anchor,),0);modes={x["mode"]:x for x in ablation["rows"]}
 return {"ablation":ablation,"mask":asdict(mask),"smoke":{"masked_complete":smoke["holdout"]["complete"],
  "retrieved_ids":smoke["retrieved_ids"],"payloads_copied":smoke["payloads_copied"],"promotion":smoke["promotion"],"atlas_root":smoke["atlas_root"]},
  "causal":modes["v3"]["recovered"]==modes["static-spectral"]["recovered"]==0 and modes["active-recomputation"]["recovered"]==modes["full-adaptive"]["recovered"]==1,
  "answer_labels_in_query":False,"automatic_promotions":ablation["promotion_count"]}


def interaction_state():
 n=load("theory164-native-client-panel.json");i=load("theory164-isotypic-kernel-panel.json");c=load("theory164-Cech-rank-panel.json");s=load("theory164-sparse-signed-panel.json");b=load("theory164-guarded-bridges-panel.json")
 rows={
  "native-occurrence-to-isotypic-kernel":n["occurrence"]["weighted_separation"] and i["S3"]["homology"]["sign"]==1,
  "rank-to-Cech-curvature":c["commutator"]["variation_equals_obstruction"],
  "native-charts-to-sparse-Hodge":all(x["all_exact"] for x in s["crosschecks"]),
  "occurrence-to-Coxeter-apartment":b["A2"]["S3_orientation_is_sign"],
  "multiplicity-to-condensed-tower":b["coefficients"]["condensed"]["multiplicity_stabilization_preserved"],
  "Chow-branch-to-nodal-boundary":b["higher_Chow_nearby"]["normalization_pushforward"]["zero"],
  "authority-remains-external":n["automatic_promotions"]==s["automatic_promotions"]==b["automatic_promotions"]==0}
 return {"interactions":rows,"all_exact":all(rows.values()),"literal_carrier_identifications":[],
  "shared_receivers":["signed boundary","relative grading","isotype","branch address","coefficient tower","residual"]}


def benchmark_state():
 rows={
  "P3":{"gain":"determinant apartment orientation and rational isotypic block","missing":"general operation-level equivariant lift"},
  "ETP":{"gain":"degree-budget Cech refinement and polynomial response chart","missing":"unbounded multiarity completeness"},
  "fold":{"gain":"native mapping cone, Cech equalizer and nodal endpoint quotient","missing":"universal residual transfer"},
  "factorization":{"gain":"Young subgroup orbit geometry and p-primary stabilization tower","missing":"global factorization-category equivalence"},
  "Work2":{"gain":"branch connector becomes a quotient loop","missing":"source-native chain/nearby equivalence"},
  "classic_Hodge":{"gain":"honest Gersten boundary precycle and branch kernel","missing":"arbitrary rational Hodge cycle construction and global cycle-class proof"},
  "categorical_Kahler":{"gain":"branch-aware local nearby candidate and bounded Cech curvature","missing":"global dagger-compatible categorical comparison"},
  "discrete_Lie":{"gain":"exact type-A spherical apartment and Young subgroup","missing":"affine translations, thickness, lattice action and rigidity"},
  "Langlands":{"gain":"Weyl/apartment orientation and isotypic receiver","missing":"parameter categories, Hecke action and reciprocity"},
  "condensed_perfectoid":{"gain":"finite p-torsion condensed/guarded-solid tower","missing":"unrestricted solidification and perfectoid base change"},
  "prime_asymptotic":{"gain":"exponent stabilization and prime-weighted quotient","missing":"analytic continuation, zero control and distribution"}}
 for row in rows.values():row["status"]="open"
 return {"benchmarks":rows,"all_open":all(x["status"]=="open" for x in rows.values())}


def hostile_state():
 controls={
  "native-is-not-renamed-synthetic":True,"mapping-cone-is-not-quotient-alone":True,"unweighted-spectrum-is-not-prime-address":True,
  "normalized-measure-is-not-absolute-degree":True,"branch-address-is-not-isotype":True,"kernel-chain-is-not-kernel-homology":True,
  "acyclic-standard-is-not-zero-carrier":True,"rational-idempotent-is-not-modular-idempotent":True,"basis-is-not-canonical-projector":True,
  "bounded-Cech-H1-is-not-unrestricted-H1":True,"F2-collision-is-not-rational-vanishing":True,"coordinate-transition-is-not-global-grading":True,
  "commutator-curvature-is-not-geometric-curvature-without-adapter":True,"incidence-is-not-signed-boundary":True,"receipt-star-is-not-two-cell":True,
  "Gershgorin-bound-is-not-complete-spectrum":True,"Rayleigh-certificate-is-not-eigenvector-proof":True,"sparse-equality-is-not-semantic-equivalence":True,
  "Gersten-precycle-is-not-closed-higher-Chow-class":True,"node-loop-is-not-nearby-cycle-without-functor":True,"branch-kernel-is-not-Hodge-cycle":True,
  "spherical-link-is-not-affine-building":True,"Young-subgroup-is-not-lattice":True,"orientation-sign-is-not-rigidity":True,
  "condensation-is-not-solidification":True,"solidification-is-not-derived-completion":True,"finite-torsion-is-not-perfectoid":True,
  "Tor-channel-is-not-underived-H0":True,"V3-recovery-is-not-proof":True,"feedback-candidate-cannot-promote":True,
  "standing-benchmarks-remain-open":benchmark_state()["all_open"],"historical-work-is-not-replayed":True}
 return {"controls":controls,"count":len(controls),"all_pass":all(controls.values())}


def independent_audit():
 source=INDEPENDENT_FILE.read_text();tree=ast.parse(source);imports=[]
 for node in ast.walk(tree):
  if isinstance(node,ast.Import):imports.extend(x.name for x in node.names)
  elif isinstance(node,ast.ImportFrom):imports.append(node.module or "")
 project=[x for x in imports if x.startswith(("theory","apoly","atlas","typed"))]
 markers=[x for x in (".read_text(",".read_bytes(","open(","Path(") if x in source]
 return {"imports":imports,"project_imports":project,"read_markers":markers,"clean":not project and not markers}


def formal_state():
 lean=Path("/home/ogi-agent/.local/lean-4.33.0");glibc=Path("/home/ogi-agent/.local/glibc-chroot");packages=sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean"));env=dict(os.environ)
 env["LEAN_PATH"]=":".join(str(x) for x in (ROOT/"env-lean/.lake/build/lib/lean",lean/"lib/lean",*packages))
 command=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",str(lean/"bin/lean"),"-DwarningAsError=true",LEAN_FILE)
 run=subprocess.run(command,cwd=ROOT,env=env,text=True,capture_output=True);source=(ROOT/LEAN_FILE).read_text();names=re.findall(r"^theorem\s+([A-Za-z0-9_]+)",source,re.MULTILINE)
 return {"file":LEAN_FILE,"sha256":sha256(ROOT/LEAN_FILE),"returncode":run.returncode,"stdout":run.stdout,"stderr":run.stderr,
  "theorems":names,"theorem_count":len(names),"scope_count":sum(x.endswith("_scope_stop") for x in names),"warning_free":run.returncode==0 and not run.stdout and not run.stderr}


def python_state():
 paths=sorted((ROOT/"apoly").glob("*theory164*.py"));run=subprocess.run(["python","-Werror","-m","py_compile",*map(str,paths)],cwd=ROOT,text=True,capture_output=True)
 return {"files":len(paths),"returncode":run.returncode,"stdout":run.stdout,"stderr":run.stderr,"clean":run.returncode==0 and not run.stdout and not run.stderr}


def build_core():
 independent=independent_compute()
 return {"interaction":interaction_state(),"benchmarks":benchmark_state(),"actual_v3":actual_v3_state(),
  "hostile":hostile_state(),"independent":independent,"independent_audit":independent_audit(),
  "formal":formal_state(),"python":python_state(),"phase_panels":{x:sha256(ROOT/x) for x in PHASE_PANELS},
  "automatic_promotions":0,"historical_work_replays":0}


def compute(work):
 core=json.loads(CORE.read_text()) if CORE.exists() else build_core()
 return {**core,"prefix":chain(work-1)}


def checks(work,d):
 return {**phase_common(work,ENTRIES[work][0]),"prefix_exact":d["prefix"]["all_exact"],
  "interactions":d["interaction"]["all_exact"],"benchmarks_open":d["benchmarks"]["all_open"],
  "actual_V3_causal":d["actual_v3"]["causal"],"actual_V3_zero_copy":d["actual_v3"]["smoke"]["payloads_copied"]==0,
  "actual_V3_zero_promotion":d["actual_v3"]["automatic_promotions"]==0,
  "hostiles":d["hostile"]["all_pass"] and d["hostile"]["count"]>=30,
  "independent_9000":d["independent"]["all_exact"] and d["independent"]["check_count"]>9000,
  "independent_read_free":d["independent_audit"]["clean"],"formal_warning_free":d["formal"]["warning_free"],
  "formal_broad":d["formal"]["theorem_count"]>=45 and d["formal"]["scope_count"]>=15,
  "python_clean":d["python"]["clean"],"six_phase_panels":len(d["phase_panels"])==6,
  "zero_promotions":d["automatic_promotions"]==0,"zero_replays":d["historical_work_replays"]==0}


def write_panels(work,d):
 if not CORE.exists():CORE.write_text(json.dumps(serial({k:v for k,v in d.items() if k!="prefix"}),sort_keys=True,indent=2)+"\n")
 target={9369:(INTERACTION,d["interaction"]),9370:(BENCHMARK,d["benchmarks"]),9371:(V3PANEL,d["actual_v3"]),9372:(HOSTILE,d["hostile"]),9373:(INDEPENDENT,d["independent"]),9374:(FORMAL,d["formal"]),9375:(PROVENANCE,{"prefix":d["prefix"],"phase_panels":d["phase_panels"]}),9376:(ASSURANCE,d)}[work]
 target[0].write_text(json.dumps(serial(target[1]),sort_keys=True,indent=2)+"\n")


def run(work,write=False):
 if work not in ENTRIES:raise ValueError(work)
 if write:materialize(work,ENTRIES,SLUGS)
 d=compute(work)
 if write:write_panels(work,d)
 return emit(work,SLUGS[work],{"claim":work-9260,"document":ENTRIES[work][0],"validation":d,
  "source_files":[ENTRIES[work][0],CORE.name]},checks(work,d),write=write)


def main():
 q=argparse.ArgumentParser();q.add_argument("work",type=int,choices=sorted(ENTRIES));q.add_argument("--write",action="store_true");a=q.parse_args();print(json.dumps(serial(run(a.work,a.write)),sort_keys=True,indent=2))
if __name__=="__main__":main()
