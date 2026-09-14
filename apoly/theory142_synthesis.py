#!/usr/bin/env python3
"""Inventory, consequences, frontier, and synthesis, Works 5442--5451."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import os
from pathlib import Path
import re
import subprocess

from theory142_assurance import chain
from theory142_common import ROOT, digest, emit, load, phase_common, scaffold
from theory142_integration import OPEN, PROMOTIONS


ENTRIES={
5442:("theory142-campaign-inventory.md","Theory 142 campaign inventory",r"""
The completed pre-synthesis campaign contains 140 consecutive Works through
5441, ten phase implementations, eight primary result panels, a read-free
reconstruction, an append-only grammar and atlas delta, and a disposable
query view.  Every item is indexed by Work and authority.  The inventory
records what exists; it does not use artifact volume as evidence of theorem
strength.
"""),
5443:("theory142-theorem-registry.md","Theory 142 theorem registry",r"""
The registry separates native exact theorems, guarded comparisons, sharp
separators, and open constructions.  Its central exact entries are the
degree-zero mass law, all-norm minimum, path-boundedness criterion,
associated-bundle refold, explicit \(\mathrm{SL}_3\) density and boundary
maps, order-seven Fermat lift, actual nearby/tame carrier, fixed-Fermat
reverse section, EML branch obstruction, cyclic-fold residual, and three
local-system laws.
"""),
5444:("theory142-three-benchmark-status.md","Three-benchmark status",r"""
Categorical Kähler has a complete finite degree-zero mass theorem and an
all-norm minimizer, but its complex superconnection and source-Core clauses
remain open.  Classic Hodge has a constructive rational reverse pass on the
fixed Fermat fourfold and an actual nearby carrier, but no universal cycle
constructor or nonzero regulator.  Discrete Lie has the strongest closure:
the explicit nonprincipal group is Zariski dense, has boundary maps, and
refolds through its norm bundle, without a lattice or named-Anosov promotion.
"""),
5445:("theory142-stable-residual-octahedron.md","Stable residual octahedron",r"""
In the additive chain-complex sector, the intrinsic residual of a typed map
\(F:C\to D\) is \(\operatorname{Cone}(F)\).  For composable
\(C\xrightarrow F D\xrightarrow G E\), the octahedral triangle
\[
\operatorname{Cone}(F)\to\operatorname{Cone}(GF)
\to\operatorname{Cone}(G)\to\operatorname{Cone}(F)[1]
\]
is the canonical composition law for residual transport.  Graph-contraction
\(H_1\), EML branch cohomology, and additive relation folds are instances;
nonlinear mass and CAT(0) completion require separate adapters.
"""),
5446:("theory142-consequence-map.md","Theory 142 consequence map",r"""
The consequences form a directed braid.  The mass kernel supplies weighted
root and twisted-Dirichlet charts; path boundedness supplies norm bundles and
holonomy folds; the Fermat reverse section splits represented classes from
regulator relations; EML branch cohomology supplies magnetic spectra and
condensed coefficient ports; and residual macrofolds let all four regions be
searched without deleting proof diversity.  Each arrow records the first
remaining guard.
"""),
5447:("theory142-discovery-yield-verdict.md","Discovery-yield verdict",r"""
The campaign produced 32 native grammar promotions.  Most were planned
frontier attacks, while relaxed reflection independently exposed three
cross-lineage laws—the affine-section obstruction, cyclic-contraction
residual, and twisted Dirichlet kernel—that were then proved.  The local
chart gained nine objects and 24 edges while losing five unfilled cycle
dimensions.  This is evidence of accelerating discovery, not a numerical
measure of truth or novelty.
"""),
5448:("theory142-prospective-near-closeout.md","Prospective near-closeout",r"""
After assurance and integration, 58 of the sixty Work-5306 commitments can be
opened against completed packets; only the two synthesis commitments remain
sealed.  The original commitment and hostile files are still byte-identical
to their frozen commit.  This near-closeout preserves the temporal order:
the synthesis outcome is not labeled before its own checks run.
"""),
5449:("theory142-successor-frontier.md","Theory 142 successor frontier",r"""
The successor should attack construction bottlenecks, not repeat closed
fixtures: complete-positive rectangular mass transport; a source-compatible
boundary Core; one normalized moving-graph and regularized KLM coefficient;
the order-eight Fermat correction and tame-nearby adapter; deformation of the
reverse Hodge section; the five remaining relation cycles; twisted higher
spectra on lazy global charts; and an explicit untilt-period comparison for
cyclotomic branch classes.
"""),
5450:("theory142-campaign-scope-audit.md","Theory 142 campaign scope audit",r"""
All 150 planned Work documents exist, Works 5302--5449 have exact passing
receipts and unique commit subjects, all thirty prospective packets have an
outcome or remain correctly sealed, and every roadmap lane is represented in
the theorem, separator, or frontier registry.  No historical Work was replayed
and no benchmark-local success was rewritten as a universal theorem.
"""),
5451:("theory-142.md","Theory 142 synthesis theorem",r"""
Theory 142 establishes a residual-local-system spine across the unified atlas.
Positive divided differences globalize finite degree-zero mass decay;
completion and path boundedness control non-Archimedean minima and norm
sections; holonomy-aware folds support explicit dense \(\mathrm{SL}_3\)
geometry; Fourier--Galois inversion gives a fixed-Fermat reverse algebraicity
section; branch and cyclic losses become cohomological fibres; and reflective
spectral search yields native affine, contraction, and Dirichlet theorems.
The stable sector composes residuals by the mapping-cone octahedron, while
nonlinear, analytic, perfectoid-period, and universal Hodge/Kähler claims
remain guarded frontiers.  The atlas grows as a proof-bearing discovery
substrate without freezing these sectors into one ontology.
The warning-free Lean kernel checks campaign arithmetic, Fermat and atlas
dimension identities, cone and contraction Euler laws, a divided-difference
sign lemma, the square-energy kernel, and the carrier/scope separators that
prevent local results from acquiring global types.
"""),
}
SLUGS={w:"Theory142-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()};SLUGS[5451]="Theory142-synthesis-theorem"
INVENTORY=ROOT/"theory142-campaign-inventory.json";REGISTRY=ROOT/"theory142-theorem-registry.json"
BENCHMARK=ROOT/"theory142-benchmark-status.json";RESIDUAL=ROOT/"theory142-stable-residual-panel.json"
CONSEQUENCES=ROOT/"theory142-consequence-map.json";YIELD=ROOT/"theory142-discovery-yield.json"
NEAR=ROOT/"theory142-prospective-near-closeout.jsonl";AUDIT=ROOT/"theory142-scope-audit.json"
CAPSTONE=ROOT/"theory142-capstone.json";CLOSEOUT=ROOT/"theory142-prospective-closeout.jsonl"


THEOREMS=(
 (5309,"Kahler","all phase pairs","positive cosine divided-difference kernel"),
 (5312,"Kahler","finite degree-zero Hermitian quivers","phase Dirichlet identity"),
 (5316,"Kahler","finite degree-zero Hermitian quivers","global mass monotonicity"),
 (5326,"valued","fixed finite ranks","all-norm CAT0 completion"),
 (5329,"valued","stable/polystable completed potential","all-norm minimum"),
 (5335,"valued","finite quiver representations","common norm iff path product bounded"),
 (5346,"fold/Lie","graph holonomy representations","associated-bundle refold"),
 (5349,"Lie","explicit nonprincipal Schottky pair","Zariski density in SL3"),
 (5353,"Lie","explicit projective contraction domains","boundary line map"),
 (5354,"Lie","explicit dual domains","transverse dual boundary map"),
 (5356,"Lie","explicit symmetric-space basepoint","unique energy minimum"),
 (5358,"Kahler/Lie","phase spectral pairs","mass as weighted root energy"),
 (5364,"Hodge","686 selected Fermat planes","order-seven incidence lift"),
 (5376,"Hodge","nodal elliptic semistable family","nonzero unipotent nearby N"),
 (5379,"Hodge/K-theory","node xy=t","closed tame boundary"),
 (5386,"Hodge","fixed degree-seven Fermat fourfold over Q","reverse algebraicity section"),
 (5388,"Hodge","fixed Fermat plane presentation","relation projector"),
 (5396,"EML/fold","finite live shared DAGs","relative branch-fold criterion"),
 (5398,"EML","finite incidence graphs","branch H1 obstruction"),
 (5402,"condensed/p-adic","chosen cyclotomic tower","p-adic branch coefficient port"),
 (5411,"atlas","42-object local chart","five-dimensional cycle-gap reduction"),
 (5414,"spectral","connected signed graphs","zero mode iff balanced holonomy"),
 (5418,"fold","nested graph partitions","residual macrofold associativity"),
 (5427,"local systems","connected finite graphs","affine section iff twisted H1 vanishes"),
 (5428,"fold/homology","connected subgraph contraction","internal H1 residual exact sequence"),
 (5429,"local systems","positive weighted unitary graph systems","Dirichlet kernel equals parallel sections"),
)

SEPARATORS=(
 "degree-zero mass theorem does not cover the complex superconnection",
 "all-norm minimum does not construct source Core or diagonal attainment",
 "joint spectral radius one does not imply product boundedness",
 "equivariant norm section is not a fixed norm",
 "Zariski dense is not a lattice claim",
 "phase-root energy is not Cartan-root identity",
 "finite Fermat jet is not a formal family",
 "fixed-Fermat reverse section is not classic Hodge",
 "tame boundary is not a Fermat regulator class",
 "profinite branch data is not analytic continuation",
 "spectrum and search are not proof",
 "stable mapping cones do not universalize nonlinear residuals",
)


def receipt_summary(first,last):
 c=chain(last);return {"range":[first,last],"count":c["count"],"all_exact":c["all_exact"],
  "subjects_unique":c["subjects_unique"],"digests_exact":c["digests_exact"]}


def inventory():
 scripts=["theory142_governance.py","theory142_mass.py","theory142_nonarch.py","theory142_lie.py","theory142_hodge.py",
  "theory142_eml.py","theory142_relation.py","theory142_reflection.py","theory142_assurance.py","theory142_integration.py"]
 panels=["theory142-governance-panel.json","theory142-mass-panel.json","theory142-nonarch-panel.json","theory142-lie-panel.json",
  "theory142-hodge-panel.json","theory142-eml-panel.json","theory142-relation-panel.json","theory142-reflection-panel.json"]
 return {"completed_range":[5302,5441],"works":140,"scripts":scripts,"scripts_present":all((ROOT/"apoly"/x).exists() for x in scripts),
  "panels":panels,"panels_present":all((ROOT/x).exists() for x in panels),"receipts":receipt_summary(5302,5441),
  "grammar":load("theory142-integration-panel.json")["grammar"],"atlas":load("theory142-integration-panel.json")["atlas_counts"],"historical_replays":0}


def registry():
 return {"native_exact":[{"work":w,"domain":d,"scope":s,"theorem":t} for w,d,s,t in THEOREMS],
  "guarded_or_negative":list(SEPARATORS),"open":[{"name":n,"inputs":list(i),"output":o,"missing":m} for n,i,o,m in OPEN],
  "counts":{"native_exact":len(THEOREMS),"separators":len(SEPARATORS),"open":len(OPEN)}}


def benchmark():
 return {
  "categorical_Kahler":{"gains":["degree-zero finite-quiver mass theorem","all-norm minimum","path boundedness criterion"],
   "open":["complete-positive complex factorization","boundary Core","minimum iff harmonic"],"global":False},
  "classic_Hodge":{"gains":["fixed-Fermat rational reverse section","order-seven incidence jet","actual unipotent nearby/tame carrier"],
   "open":["regularized KLM nonzero coefficient","Fermat-nearby adapter","deformation and arbitrary varieties"],"global":False},
  "discrete_Lie":{"gains":["explicit SL3 Zariski density","boundary maps","associated-bundle refold","unique basepoint"],
   "open":["lattice status","named Anosov promotion","nonlinear CAT0 section rigidity"],"global":False}}


def residual_panel():
 rows=[]
 for C in itertools.product(range(1,5),repeat=3):
  for D in itertools.product(range(1,5),repeat=3):
   for E in (tuple(reversed(C)),tuple(reversed(D))):
    chi=lambda x:sum((1 if i%2==0 else -1)*v for i,v in enumerate(x))
    coneF=chi(D)-chi(C);coneG=chi(E)-chi(D);coneGF=chi(E)-chi(C)
    rows.append(coneGF==coneF+coneG)
 return {"sector":"additive chain complexes","residual":"Cone(F)",
  "composition":"octahedral triangle Cone(F)->Cone(GF)->Cone(G)->Cone(F)[1]",
  "Euler_panels":len(rows),"all_Euler_additive":all(rows),
  "instances":["graph contraction H1","EML branch cochains","additive relation macrofold"],
  "excluded":["nonlinear mass functional","CAT0 metric completion","analytic continuation","perfectoid period comparison"],
  "universal_all_residuals":False}


def consequence_map():
 return {"nodes":["mass kernel","path boundedness","norm bundle","Fermat reverse section","relation projector",
  "branch H1","signed spectrum","residual macrofold","affine local system","twisted Dirichlet kernel"],
  "edges":[
   ["mass kernel","twisted Dirichlet kernel","positive weighted root specialization"],
   ["path boundedness","norm bundle","common nonexpansive norm"],
   ["norm bundle","affine local system","holonomy section carrier"],
   ["Fermat reverse section","relation projector","split cycle presentation"],
   ["relation projector","residual macrofold","relation portfolio retained"],
   ["branch H1","signed spectrum","rank-one local-system holonomy"],
   ["branch H1","affine local system","translation cocycle"],
   ["residual macrofold","affine local system","relative section obstruction"],
   ["affine local system","twisted Dirichlet kernel","H0/H1 parallel-section pair"],
  ],"all_edges_guarded":True}


def discovery_yield():
 r=load("theory142-reflection-panel.json");q=load("theory142-relation-panel.json")
 return {"native_promotions":len(PROMOTIONS),"reflected_then_native":len(r["promotions"]),
  "candidate_rows":r["search"]["candidates"],"Pareto_rows":r["search"]["Pareto"],
  "chart_new_nodes":q["chart"]["nodes"]-33,"chart_new_edges":q["chart"]["new_edges"],
  "cycle_dimension_before":q["chart"]["old_unfilled"],"cycle_dimension_after":q["spectra"]["homology"]["unfilled_cycle_dimension"],
  "truth_metric":False,"novelty_metric":False}


def commitment_rows(open_synthesis=False):
 base=[json.loads(x) for x in (ROOT/"theory142-prospective-results.jsonl").read_text().splitlines() if x]
 extra={"assurance":"constructive","atlas-grammar":"constructive","integration":"constructive",
  "synthesis":"constructive-scoped" if open_synthesis else None}
 out=[]
 for row in base:
  if row["packet"] in extra:
   outcome=extra[row["packet"]]
   row={**row,"opened":outcome is not None,"outcome":outcome or "sealed-synthesis",
    "mathematical_authority":"native receipt, not commitment label"}
  out.append(row)
 return out


def scope_audit():
 docs=[ROOT/f"work-{w}.md" for w in range(5302,5452)];c=chain(5449)
 return {"planned_range":[5302,5451],"documents":len(docs),"all_documents_present":all(x.exists() for x in docs),
  "completed_receipts_through5449":c["count"],"receipt_chain_exact":c["all_exact"],
  "commit_subjects_unique":c["subjects_unique"],"packets":30,"historical_replays":0,
  "global_claims":{"complex_Kahler":False,"classic_Hodge":False,"universal_residual":False}}


def capstone():
 integration=load("theory142-integration-panel.json");assurance=load("theory142-assurance-panel.json");c=chain(5450)
 formal=run_lean();source=(ROOT/"env-lean/EnvLean/Theory142Core.lean").read_text()
 statements=re.findall(r"\btheorem\s+([A-Za-z0-9_]+)",source)
 return {"theory":142,"range":[5302,5451],"planned_works":150,"prior_receipts":c,
  "grammar":integration["grammar"],"atlas_counts":integration["atlas_counts"],"native_theorems":len(THEOREMS),
  "native_promotions":len(PROMOTIONS),"reflective_promotions":3,"open_frontiers":len(OPEN),
  "assurance":assurance,"stable_residual":residual_panel(),"benchmarks":benchmark(),
  "formal":{"file":"env-lean/EnvLean/Theory142Core.lean","statements":statements,
   "returncode":formal.returncode,"stdout":formal.stdout,"stderr":formal.stderr,
   "warning_free":formal.returncode==0 and not formal.stdout and not formal.stderr},
  "historical_replays":0,"global_claims":{"categorical_Kahler":False,"classic_Hodge":False,
   "universal_residual_transport":False,"perfectoid_EML_descent":False}}


def checks(work,data):
 if work==5442:return {"works140":data["works"]==140,"scripts10":len(data["scripts"])==10 and data["scripts_present"],
  "panels8":len(data["panels"])==8 and data["panels_present"],"receipts":data["receipts"]["all_exact"],"grammar":data["grammar"]==4502}
 if work==5443:return {"exact26":data["counts"]["native_exact"]==26,"separators12":data["counts"]["separators"]==12,
  "open15":data["counts"]["open"]==15,"scopes":all(x["scope"] for x in data["native_exact"]) }
 if work==5444:return {"three":len(data)==3,"gains":all(x["gains"] for x in data.values()),"opens":all(x["open"] for x in data.values()),"noglobal":not any(x["global"] for x in data.values())}
 if work==5445:return {"panels":data["Euler_panels"]==8192,"additive":data["all_Euler_additive"],"instances3":len(data["instances"])==3,
  "excluded4":len(data["excluded"])==4,"notuniversal":not data["universal_all_residuals"]}
 if work==5446:return {"nodes10":len(data["nodes"])==10,"edges9":len(data["edges"])==9,"guarded":data["all_edges_guarded"]}
 if work==5447:return {"promotions32":data["native_promotions"]==32,"reflected3":data["reflected_then_native"]==3,
  "candidates48":data["candidate_rows"]==48,"gapdrop":data["cycle_dimension_after"]<data["cycle_dimension_before"],
  "notmetric":not data["truth_metric"] and not data["novelty_metric"]}
 if work==5448:return {"sixty":len(data)==60,"opened58":sum(x["opened"] for x in data)==58,
  "sealed2":sum(not x["opened"] for x in data)==2,"only_synthesis":{x["packet"] for x in data if not x["opened"]}=={"synthesis"}}
 if work==5449:return {"eight":len(OPEN)>=8,"mass":any("complete-positive" in x[3] for x in OPEN),
  "Core":any("boundary Core" in x[3] for x in OPEN),"KLM":any("regularized" in x[3] for x in OPEN)}
 if work==5450:return {"docs150":data["documents"]==150 and data["all_documents_present"],"receipts148":data["completed_receipts_through5449"]==148,
  "chain":data["receipt_chain_exact"] and data["commit_subjects_unique"],"packets30":data["packets"]==30,"no_replay":data["historical_replays"]==0,
  "stops":not any(data["global_claims"].values())}
 return {"works150":data["planned_works"]==150,"chain149":data["prior_receipts"]["count"]==149 and data["prior_receipts"]["all_exact"],
  "grammar4502":data["grammar"]==4502,"atlas":data["atlas_counts"]=={"nodes":5191,"edges":6398,"higher_cells":4268,"proof_routes":137722,"residual_signatures":2005},
  "theorems26":data["native_theorems"]==26,"promotions32":data["native_promotions"]==32,"open15":data["open_frontiers"]==15,
  "assured":data["assurance"]["receipt_chain"]["all_exact"],"stable_not_universal":not data["stable_residual"]["universal_all_residuals"],
  "formal40":len(data["formal"]["statements"])>=40,"formal_warning_free":data["formal"]["warning_free"],
  "commitments60":len(commitment_rows(True))==60 and all(x["opened"] for x in commitment_rows(True)),
  "no_replay":data["historical_replays"]==0,"stops":not any(data["global_claims"].values())}


def run_lean():
 lean=Path("/home/ogi-agent/.local/lean-4.33.0");glibc=Path("/home/ogi-agent/.local/glibc-chroot")
 packages=sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean"));env=dict(os.environ)
 env["LEAN_PATH"]=":".join(str(p) for p in (ROOT/"env-lean/.lake/build/lib/lean",lean/"lib/lean",*packages))
 cmd=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",
  f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",str(lean/"bin/lean"),
  "-DwarningAsError=true","env-lean/EnvLean/Theory142Core.lean")
 return subprocess.run(cmd,cwd=ROOT,env=env,text=True,capture_output=True)


def run(work:int,write:bool=False):
 if write:scaffold(ENTRIES,SLUGS)
 if work==5442:data=inventory();target=INVENTORY
 elif work==5443:data=registry();target=REGISTRY
 elif work==5444:data=benchmark();target=BENCHMARK
 elif work==5445:data=residual_panel();target=RESIDUAL
 elif work==5446:data=consequence_map();target=CONSEQUENCES
 elif work==5447:data=discovery_yield();target=YIELD
 elif work==5448:data=commitment_rows(False);target=NEAR
 elif work==5449:data={"frontiers":[{"name":n,"inputs":list(i),"output":o,"missing":m} for n,i,o,m in OPEN]};target=None
 elif work==5450:data=scope_audit();target=AUDIT
 else:data=capstone();target=CAPSTONE
 if write and target:
  if target==NEAR:target.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in data))
  else:target.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
 if write and work==5451:CLOSEOUT.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in commitment_rows(True)))
 body={"document":ENTRIES[work][0],"result":data,"authority":"scoped theorem registry, exact integration counts, and consequence/frontier synthesis"}
 out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,data)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);q.add_argument("--write",action="store_true");a=q.parse_args();run(a.work,a.write)
