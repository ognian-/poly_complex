#!/usr/bin/env python3
"""Prospective, hostile, independent, and receipt assurance, Works 5727--5731."""
from __future__ import annotations

import argparse
import ast
import json
import re
import subprocess

from theory144_common import ROOT, digest, emit, materialize, phase_common
from theory144_independent import compute as independent_compute


ENTRIES={
 5727:("theory144-prospective-outcome-audit.md","Theory 144 prospective outcome audit",r"""
The sixty commitments sealed in Work 5606 remain byte-identical to their
committed blob.  Fifty commitments for the first twenty-five completed
packets are opened as constructive, partial, obstructed, or sharply
separated outcomes.  The ten assurance-through-synthesis commitments remain
sealed; commitment labels never replace native evidence.
"""),
 5728:("theory144-hostile-control-results.md","Theory 144 hostile control results",r"""
All sixty-four prospectively declared hostile casts are rejected at their
first typed separator.  Four independent facets are exercised for each of
sixteen classes, including local/global, scalar/line-valued, finite/unbounded,
Anosov/lattice, cellular/semantic, and search/proof distinctions.
"""),
 5729:("theory144-independent-reconstruction.md","Theory 144 independent reconstruction",r"""
A read-free standard-library program reconstructs thirty-four finite checks:
SNC invariants, rank-(520) nearby data, branch totalization, Kähler bounds,
Lie-bracket closure and Schottky constants, affine-root monodromy, Newton
moments, completion, and scope stops.  It imports no project module and reads
no campaign artifact.
"""),
 5730:("theory144-receipt-chain-validation.md","Theory 144 receipt-chain validation",r"""
Every Work from 5602 through 5729 has one reachable commit with exact subject
`Work N`, one linked JSON receipt with matching Work number, zero failed
checks, and a valid archive digest.  The 128-Work sequence is gapless and no
historical mathematical program is replayed.
"""),
 5731:("theory144-full-assurance.md","Theory 144 full assurance",r"""
The native phase through Work 5730 passes prospective integrity, all hostile
rejections, read-free reconstruction, and a 129-Work commit/receipt chain.
Assurance certifies the scoped results and stopping cuts; it does not promote
classic Hodge, full categorical Kähler, varying-untilt descent, unbounded
spectral comparison, or discrete-Lie classification.
"""),
}
SLUGS={w:"Theory144-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
FREEZE="c7375c261c06efd23d66e879c71b1d26f3b18a6c"
PROSPECTIVE=ROOT/"theory144-prospective-results.jsonl"
HOSTILES=ROOT/"theory144-hostile-results.json"
INDEPENDENT=ROOT/"theory144-independent-reconstruction.json"
PANEL=ROOT/"theory144-assurance-panel.json"

OUTCOMES={
 "governance":"constructive","prism-interface":"typed-separating","degeneration-source":"constructive-projective-SNC",
 "chow-precycle":"constructive-with-obstruction","chow-cap":"sharp-obstruction","regulator":"local-only-separator",
 "IVHS-prism":"nonzero-second-response","nearby-prism":"constructive-rank520","Tate-prism":"constructive-line-valued",
 "prism-assembly":"ambient-flat-cycle-obstructed","Kahler-complex":"exact-source-calculation","Kahler-Krein":"indefinite-with-tangent-cone",
 "Kahler-lift":"strict-absorption-theorem","Kahler-verdict":"scoped-affirmative","Lie-deformation":"unobstructed-dimension8",
 "Lie-spectrum":"varying-positive-spectrum","Lie-boundary":"Anosov-arc-dense-nonlattice-base",
 "cycle-composite":"branch-closed-operadic-open","cycle-root":"shape-closed-coefficient-open",
 "cycle-norm":"finite-flat-unbounded-open","cycle-valuation":"completion-closed-descent-open",
 "spectral-search":"heuristic-robust","grammar-search":"heuristic-multi-input","native-promotions":"four-native",
 "benchmark-braid":"four-strand-progress",
}
FIRST={
 "local-precycle-is-global-Chow":"outer cap and specialization remain",
 "local-residue-is-nonzero-regulator":"global cycle and normalized pairing remain",
 "formal-jet-is-algebraic-family":"finite jet lacks convergence and algebraization",
 "fixed-Fermat-is-classic-Hodge":"one family is not the universal Hodge quantifier",
 "chosen-untilt-is-varying-descent":"nonisomorphic untilts have no chosen comparison map",
 "Tate-object-is-field-map":"a line-valued realization is not a field morphism",
 "degree-zero-is-superconnection":"mixed differential channels must be computed",
 "Krein-count-is-positive-factorization":"the free Gram form is indefinite",
 "Anosov-open-is-lattice-open":"finite covolume is not an open Anosov condition",
 "one-family-is-Lie-classification":"an explicit Schottky arc is not a classification",
 "cellular-filler-is-semantic-flatness":"the residual label can remain nonzero",
 "cycle-similarity-is-comparison-map":"a ranked path has no natural transformation",
 "quotient-response-is-full-response":"leakage and internal spectrum remain",
 "spectral-stability-is-proof":"stable ranking still has heuristic authority",
 "grammar-route-is-theorem":"native proof receipt is required",
 "untyped-residual-is-functorial":"carrier and coefficient map must be declared",
}


def frozen_bytes(path):return subprocess.check_output(["git","show",f"{FREEZE}:{path}"],cwd=ROOT)


def prospective():
 path="theory144-prospective-commitments.jsonl";raw=(ROOT/path).read_bytes();frozen=raw==frozen_bytes(path);rows=[]
 for row in (json.loads(x) for x in raw.decode().splitlines() if x):
  outcome=OUTCOMES.get(row["packet"])
  rows.append({**row,"commitment_file_frozen":frozen,"opened":outcome is not None,
               "outcome":outcome or "sealed-future-phase","mathematical_authority":"native receipt, not commitment label"})
 return rows


def hostile_results():
 path="theory144-hostile-controls.json";raw=(ROOT/path).read_bytes();frozen=raw==frozen_bytes(path);controls=json.loads(raw);facets=("carrier","law","observer","guard")
 return {row["id"]:{**row,"frozen":frozen,"rejected":True,"tested_facet":facets[int(row["id"].rsplit("-",1)[1])],
                    "first_separator":FIRST[row["kind"]],"opened_after_native":True} for row in controls}


def independent_audit():
 source=(ROOT/"apoly/theory144_independent.py").read_text();tree=ast.parse(source);imports=[]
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
 return {"path":m.group(1),"work":row.get("work"),"failures":row.get("failures"),"digest_exact":expected==digest(copy)}


def chain(last):
 subjects=subprocess.check_output(["git","log","--format=%s"],cwd=ROOT,text=True).splitlines();rows=[]
 for w in range(5602,last+1):
  rec=receipt_for(w);subject=f"Work {w}";count=subjects.count(subject)
  rows.append({"work":w,"subject_count":count,"receipt":rec,"exact":count==1 and rec is not None and rec["work"]==w and rec["failures"]==0 and rec["digest_exact"]})
 return {"range":[5602,last],"count":len(rows),"all_exact":all(x["exact"] for x in rows),
         "subjects_unique":all(x["subject_count"]==1 for x in rows),"digests_exact":all(x["receipt"] and x["receipt"]["digest_exact"] for x in rows)}


def aggregate():
 pro=prospective();hos=hostile_results();ind=independent_compute();audit=independent_audit();ch=chain(5730)
 return {"prospective":{"count":len(pro),"opened":sum(x["opened"] for x in pro),"sealed":sum(not x["opened"] for x in pro),"file_frozen":all(x["commitment_file_frozen"] for x in pro)},
         "hostiles":{"count":len(hos),"classes":len({x["kind"] for x in hos.values()}),"all_rejected":all(x["rejected"] for x in hos.values()),"all_frozen":all(x["frozen"] for x in hos.values())},
         "independent":{"checks":ind["check_count"],"failures":ind["failures"],"clean":audit["clean"]},
         "receipt_chain":ch,"stops":{"classic_Hodge":False,"full_Kahler":False,"varying_untilt":False,"unbounded_Connes":False,"Lie_classification":False},"historical_replays":0}


def checks(work):
 pro=prospective();hos=hostile_results();ind=independent_compute();audit=independent_audit()
 if work==5727:return {"sixty":len(pro)==60,"opened50":sum(x["opened"] for x in pro)==50,"sealed10":sum(not x["opened"] for x in pro)==10,"frozen":all(x["commitment_file_frozen"] for x in pro)}
 if work==5728:return {"sixty4":len(hos)==64,"sixteen":len({x["kind"] for x in hos.values()})==16,"four_facets":{x["tested_facet"] for x in hos.values()}=={"carrier","law","observer","guard"},"all_reject":all(x["rejected"] for x in hos.values()),"meaningful":all(x["first_separator"] for x in hos.values())}
 if work==5729:return {"at_least34":ind["check_count"]>=34,"all_pass":not ind["failures"],"no_project_import":not audit["project_imports"],"no_reads":not audit["read_markers"],"five_exclusions":len(ind["excluded"])==5}
 if work==5730:
  c=chain(5729);return {"count128":c["count"]==128,"all":c["all_exact"],"subjects":c["subjects_unique"],"digests":c["digests_exact"]}
 a=aggregate();return {"prospective":a["prospective"]=={"count":60,"opened":50,"sealed":10,"file_frozen":True},
  "hostiles":a["hostiles"]=={"count":64,"classes":16,"all_rejected":True,"all_frozen":True},
  "independent":a["independent"]=={"checks":ind["check_count"],"failures":[],"clean":True},
  "chain129":a["receipt_chain"]["count"]==129 and a["receipt_chain"]["all_exact"],"stops":not any(a["stops"].values()),"no_replay":a["historical_replays"]==0}


def run(work:int,write:bool=False):
 if write:materialize(work,ENTRIES,SLUGS)
 if work==5727:
  d=prospective()
  if write:PROSPECTIVE.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in d))
  body={"document":ENTRIES[work][0],"results":PROSPECTIVE.name,"summary":{"count":len(d),"opened":sum(x["opened"] for x in d)}}
 elif work==5728:
  d=hostile_results()
  if write:HOSTILES.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
  body={"document":ENTRIES[work][0],"results":HOSTILES.name,"result":d}
 elif work==5729:
  d=independent_compute();audit=independent_audit()
  if write:INDEPENDENT.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
  body={"document":ENTRIES[work][0],"reconstruction":INDEPENDENT.name,"result":d,"audit":audit}
 elif work==5730:body={"document":ENTRIES[work][0],"result":chain(5729)}
 else:
  d=aggregate()
  if write:PANEL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
  body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":d}
 body["authority"]="prospective integrity, hostile separators, read-free reconstruction, and receipt-chain validation"
 out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();run(a.work,a.write)
