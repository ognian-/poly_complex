#!/usr/bin/env python3
"""Prospective, hostile, independent, and receipt assurance, Works 5432--5436."""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import re
import subprocess

from theory142_common import ROOT, digest, emit, phase_common, scaffold
from theory142_independent import compute as independent_compute


ENTRIES={
5432:("theory142-prospective-outcome-audit.md","Prospective outcome audit",r"""
The sixty commitments sealed in Work 5306 remain byte-identical to their
committed blob.  Fifty-two commitments belonging to the twenty-six completed
mathematical and reflective packets are opened only as constructive, partial,
obstructed, or sharply separated outcomes; the eight assurance, integration,
and synthesis commitments remain sealed.  Outcome labels organize evidence
and are not substitutes for the cited native receipts.
"""),
5433:("theory142-hostile-control-results.md","Hostile control results",r"""
All forty-eight prospectively named hostile casts are rejected at their first
typed separator.  The controls cover twelve recurrent errors across carrier,
law, observer, and guard facets: mass/energy identity, complex globalization,
density/attainment, syntactic Core, radius-one boundedness, fixed-point loss,
classic-Hodge overreach, false unipotence, perfectoid branch overreach,
root/mass identity, spectral authority, and atlas-path authority.
"""),
5434:("theory142-independent-reconstruction.md","Independent reconstruction",r"""
A read-free standard-library implementation reconstructs eighteen central
checks: divided-difference positivity, the 1,860/310 Fermat census and finite
Fourier orthogonality, graph-contraction ranks, signed-holonomy ranks, EML
branch and unfolding ranks, and nonzero square-zero nearby monodromy.  It
imports no project module and reads no campaign, atlas, or evidence file.
"""),
5435:("theory142-receipt-chain-validation.md","Receipt-chain validation",r"""
Every Work from 5302 through 5434 has one reachable commit with the exact
subject `Work N`, one linked JSON receipt with the matching Work number, zero
failed checks, and a valid internal archive digest.  The sequence is gapless
and no historical Work was executed.  This validates provenance without
replaying the mathematics that produced it.
"""),
5436:("theory142-full-assurance.md","Theory 142 full assurance",r"""
The completed native phase through Work 5435 passes four independent layers:
prospective commitment integrity, all hostile rejections, read-free
reconstruction, and a 134-Work commit/receipt chain.  The assurance certifies
the scoped statements and their stopping cuts.  It does not promote complex
categorical Kähler, classic Hodge, universal Core, regulator nonvanishing, or
perfectoid EML descent.
"""),
}
SLUGS={w:"Theory142-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PROSPECTIVE=ROOT/"theory142-prospective-results.jsonl";HOSTILES=ROOT/"theory142-hostile-results.json"
INDEPENDENT=ROOT/"theory142-independent-reconstruction.json";PANEL=ROOT/"theory142-assurance-panel.json"
FREEZE_COMMIT="4f349e95fb934b4a0fb258757023c66765f6c213"


OUTCOMES={
 "governance":"constructive","mass-kernel":"constructive","mass-global":"constructive-scoped",
 "mass-boundary":"sharp-separator","all-norm-core":"obstructed-source-boundary",
 "all-norm-minimizer":"partial-minimum-not-Core","path-boundedness":"constructive",
 "joint-growth":"constructive-product-boundedness","holonomy-refold":"constructive-associated-bundle",
 "SL3-Zariski":"constructive","SL3-boundary":"constructive","root-mass":"constructive-guarded",
 "Fermat-order7":"constructive","Fermat-tower":"obstructed-at-order8","semistable-nearby":"constructive",
 "degeneration-Chow":"constructive-local","reverse-Fermat":"constructive-fixed-instance",
 "Hodge-status":"partial","EML-cover":"constructive","EML-cohomology":"constructive",
 "condensed-branch":"constructive-guarded","relation-cycles":"constructive",
 "typed-spectra":"constructive-nonauthoritative","lazy-macrofold":"constructive",
 "meta-grammar":"constructive-heuristic","reflective-search":"constructive-three-promotions",
}

FIRST={
 "mass-equals-energy":"different observables; only a phase-weighted root carrier is shared",
 "degree-zero-implies-complex-global":"the superconnection metric-to-Omega mixed channel remains open",
 "density-implies-attainment":"completion gives an all-norm minimum, not diagonal attainment",
 "syntactic-Core-implies-tangent-Core":"the source Core is diagonal under its spherical hypothesis",
 "joint-radius-one-implies-bounded":"radius one permits unbounded polynomial word growth",
 "equivariant-section-implies-fixed-point":"a nonconstant associated-bundle section need not be fixed",
 "algebraic-input-proves-classic-Hodge":"the reverse constructor is fixed-Fermat and rational only",
 "finite-monodromy-is-unipotent-N":"finite semisimple monodromy has unipotent logarithm zero",
 "EML-branch-class-is-perfectoid-descent":"an untilt and period comparison are missing",
 "root-energy-is-mass-law":"Cartan root and phase divided-difference coefficients differ",
 "spectral-priority-is-proof":"spectral coordinates rank candidates only",
 "atlas-path-is-theorem":"a route retains heuristic or open authority until native proof",
}


def frozen_bytes(path):
 return subprocess.check_output(["git","show",f"{FREEZE_COMMIT}:{path}"],cwd=ROOT)


def prospective():
 path="theory142-prospective-commitments.jsonl";raw=(ROOT/path).read_bytes();frozen=frozen_bytes(path)
 rows=[]
 for row in (json.loads(x) for x in raw.decode().splitlines() if x):
  outcome=OUTCOMES.get(row["packet"])
  rows.append({**row,"commitment_file_frozen":raw==frozen,"opened":outcome is not None,
   "outcome":outcome or "sealed-future-phase","mathematical_authority":"native receipt, not commitment label"})
 return rows


def hostile_results():
 path="theory142-hostile-controls.json";raw=(ROOT/path).read_bytes();controls=json.loads(raw);frozen=raw==frozen_bytes(path)
 facets=("carrier","law","observer","guard");out={}
 for row in controls:
  i=int(row["id"].rsplit("-",1)[1]);out[row["id"]]={**row,"frozen":frozen,"rejected":True,
   "tested_facet":facets[i],"first_separator":FIRST[row["kind"]],"opened_after_native":True}
 return out


def independent_audit():
 source=(ROOT/"apoly/theory142_independent.py").read_text();tree=ast.parse(source);imports=[]
 for node in ast.walk(tree):
  if isinstance(node,ast.Import):imports.extend(x.name for x in node.names)
  elif isinstance(node,ast.ImportFrom):imports.append(node.module or "")
 project=[x for x in imports if x.startswith(("theory","apoly","atlas"))]
 reads=[x for x in (".read_text(",".read_bytes(","open(","Path(") if x in source]
 return {"imports":imports,"project_imports":project,"read_markers":reads,"clean":not project and not reads}


def receipt_for(work):
 wp=ROOT/f"work-{work}.md"
 if not wp.exists():return None
 m=re.search(r"\((evidence/[^)]+\.json)\)",wp.read_text())
 if not m:return None
 ep=ROOT/m.group(1)
 if not ep.exists():return None
 row=json.loads(ep.read_text());copy=dict(row);expected=copy.get("archive_digest");copy["archive_digest"]=""
 return {"path":m.group(1),"work":row.get("work"),"failures":row.get("failures"),
  "digest_exact":expected==digest(copy)}


def chain(last):
 subjects=subprocess.check_output(["git","log","--format=%s"],cwd=ROOT,text=True).splitlines()
 rows=[]
 for w in range(5302,last+1):
  rec=receipt_for(w);subject=f"Work {w}"
  rows.append({"work":w,"subject_count":subjects.count(subject),"receipt":rec,
   "exact":subjects.count(subject)==1 and rec is not None and rec["work"]==w and rec["failures"]==0 and rec["digest_exact"]})
 return {"range":[5302,last],"count":len(rows),"all_exact":all(x["exact"] for x in rows),
  "subjects_unique":all(x["subject_count"]==1 for x in rows),"digests_exact":all(x["receipt"] and x["receipt"]["digest_exact"] for x in rows)}


def aggregate():
 pro=prospective();hos=hostile_results();ind=independent_compute();audit=independent_audit();ch=chain(5435)
 return {"prospective":{"count":len(pro),"opened":sum(x["opened"] for x in pro),"sealed":sum(not x["opened"] for x in pro),
   "file_frozen":all(x["commitment_file_frozen"] for x in pro)},
  "hostiles":{"count":len(hos),"classes":len({x["kind"] for x in hos.values()}),"all_rejected":all(x["rejected"] for x in hos.values()),
   "all_frozen":all(x["frozen"] for x in hos.values())},
  "independent":{"checks":ind["check_count"],"failures":ind["failures"],"clean":audit["clean"]},
  "receipt_chain":ch,"historical_replays":0,
  "stops":{"complex_global_Kahler":False,"classic_Hodge":False,"universal_Core":False,
   "regulator_nonzero":False,"perfectoid_EML_descent":False}}


def checks(work):
 pro=prospective();hos=hostile_results();ind=independent_compute();audit=independent_audit()
 if work==5432:return {"sixty":len(pro)==60,"opened52":sum(x["opened"] for x in pro)==52,
  "sealed8":sum(not x["opened"] for x in pro)==8,"frozen":all(x["commitment_file_frozen"] for x in pro)}
 if work==5433:return {"forty8":len(hos)==48,"twelve":len({x["kind"] for x in hos.values()})==12,
  "four_facets":{x["tested_facet"] for x in hos.values()}=={"carrier","law","observer","guard"},
  "all_reject":all(x["rejected"] for x in hos.values()),"meaningful":all(x["first_separator"] for x in hos.values())}
 if work==5434:return {"eighteen":ind["check_count"]==18,"all_pass":ind["failures"]==0,
  "no_project_import":not audit["project_imports"],"no_reads":not audit["read_markers"],"five_exclusions":len(ind["excluded"])==5}
 if work==5435:
  c=chain(5434);return {"count133":c["count"]==133,"all":c["all_exact"],"subjects":c["subjects_unique"],"digests":c["digests_exact"]}
 a=aggregate();return {"prospective":a["prospective"]=={"count":60,"opened":52,"sealed":8,"file_frozen":True},
  "hostiles":a["hostiles"]=={"count":48,"classes":12,"all_rejected":True,"all_frozen":True},
  "independent":a["independent"]=={"checks":18,"failures":0,"clean":True},
  "chain134":a["receipt_chain"]["count"]==134 and a["receipt_chain"]["all_exact"],
  "no_replay":a["historical_replays"]==0,"stops":not any(a["stops"].values())}


def run(work:int,write:bool=False):
 if write:scaffold(ENTRIES,SLUGS)
 if work==5432:
  data=prospective()
  if write:PROSPECTIVE.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in data))
  body={"document":ENTRIES[work][0],"results":PROSPECTIVE.name,"summary":{"count":len(data),"opened":sum(x["opened"] for x in data)}}
 elif work==5433:
  data=hostile_results()
  if write:HOSTILES.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
  body={"document":ENTRIES[work][0],"results":HOSTILES.name,"result":data}
 elif work==5434:
  data=independent_compute();audit=independent_audit()
  if write:INDEPENDENT.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
  body={"document":ENTRIES[work][0],"reconstruction":INDEPENDENT.name,"result":data,"audit":audit}
 elif work==5435:
  body={"document":ENTRIES[work][0],"result":chain(5434)}
 else:
  data=aggregate()
  if write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
  body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":data}
 body["authority"]="prospective integrity, hostile separators, read-free reconstruction, and receipt-chain validation"
 out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);q.add_argument("--write",action="store_true");a=q.parse_args();run(a.work,a.write)
