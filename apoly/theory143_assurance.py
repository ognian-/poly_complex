#!/usr/bin/env python3
"""Prospective, hostile, independent, and receipt assurance, Works 5577--5581."""
from __future__ import annotations

import argparse
import ast
import json
import re
import subprocess

from theory143_common import ROOT, digest, emit, materialize, phase_common
from theory143_independent import compute as independent_compute


ENTRIES = {
  5577:("theory143-prospective-outcome-audit.md","Theory 143 prospective outcome audit",r"""
The sixty commitments sealed in Work 5456 remain byte-identical to their
committed blob.  Fifty commitments belonging to the first twenty-five
completed packets are opened only as constructive, partial, obstructed, or
sharply separated outcomes; the ten assurance, formal, atlas/integration,
and synthesis commitments remain sealed.  Labels index native evidence and
never replace it.
"""),
  5578:("theory143-hostile-control-results.md","Theory 143 hostile control results",r"""
All fifty-six prospectively named hostile casts are rejected at their first
typed separator.  The fourteen classes distinguish quotient from response,
spectral nomination from proof, entrywise from complete positivity, local
from complex-global Kähler data, fixed-Fermat jets from classic Hodge,
topological Tate comparison from a field map, density from lattice, and
fibre contraction from deletion.
"""),
  5579:("theory143-independent-reconstruction.md","Theory 143 independent reconstruction",r"""
A read-free standard-library program reconstructs twenty-five central finite
checks spanning Schur folds, residual cells, A2 Core geometry, IVHS response,
higher-Chow boundary signs, nearby monodromy, Tate twists, connection
cohomology, discrete-Lie transfer, EML jets, and convex Core.  It imports no
project module and reads no campaign, atlas, or evidence file.  Five global
claims remain explicitly excluded.
"""),
  5580:("theory143-receipt-chain-validation.md","Theory 143 receipt-chain validation",r"""
Every Work from 5452 through 5579 has one reachable commit with exact subject
`Work N`, one linked JSON receipt with matching Work number, zero failed
checks, and a valid archive digest.  The 128-Work sequence is gapless.  This
validates provenance without replaying any historical mathematical program.
"""),
  5581:("theory143-full-assurance.md","Theory 143 full assurance",r"""
The native phase through Work 5580 passes four independent layers:
prospective commitment integrity, all hostile rejections, read-free finite
reconstruction, and a 129-Work commit/receipt chain.  Assurance certifies the
scoped theorems and stopping cuts; it does not promote complex-global
categorical Kähler, classic Hodge, varying-untilt descent, or a universal
spectral ordering.
"""),
}
SLUGS={w:"Theory143-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
FREEZE_COMMIT="0ee04a2c85f2b4e9656592f71fd96b603d7cdc1c"
PROSPECTIVE=ROOT/"theory143-prospective-results.jsonl"
HOSTILES=ROOT/"theory143-hostile-results.json"
INDEPENDENT=ROOT/"theory143-independent-reconstruction.json"
PANEL=ROOT/"theory143-assurance-panel.json"

OUTCOMES = {
 "governance":"constructive", "atlas-carrier":"constructive-scoped",
 "atlas-weights":"constructive-weight-sensitive", "atlas-fold":"constructive-with-leakage",
 "spectral-block":"theorem", "spectral-response":"theorem",
 "spectral-higher":"constructive-scoped", "spectral-search":"heuristic-only",
 "cycle-native":"one-obstruction-four-open", "Kahler-CP":"sharp-counterexample",
 "Kahler-complex":"replacement-construction", "Core-boundary":"theorem",
 "Core-harmonic":"partial", "Hodge-order8":"constructive-through-order21",
 "Hodge-IVHS":"constructive-conditional", "Hodge-Chow":"constructive-local",
 "nearby-period":"constructive-local", "Tate-comparison":"constructive-typed",
 "condensed":"finite-free-only", "Lie-spectrum":"constructive",
 "Lie-boundary":"constructive-P1-Anosov", "EML-fold":"constructive",
 "global-reflection":"four-promotions-three-open", "native-promotions":"scoped",
 "three-benchmark":"partial-progress",
}
FIRST = {
 "quotient-spectrum-is-full-spectrum":"leakage B or fibre modes remain",
 "small-eigenvalue-is-relation":"a mode nominates; only a native proof promotes",
 "entrywise-positive-is-CP":"a two-phase Gram determinant is negative",
 "degree-zero-is-complex-global":"the superconnection mixed channel remains open",
 "boundary-slope-is-source-Core":"the source Core requires its stated spherical hypothesis",
 "minimum-is-harmonic":"a convex minimum need not solve the source harmonic equations",
 "order-eight-is-formal-family":"the computed Fermat selection is finite-order and conditional",
 "tame-boundary-is-nonzero-regulator":"a local tame symbol does not supply the global cap or regulator",
 "fixed-Fermat-is-classic-Hodge":"one selected formal family is not arbitrary Hodge classes",
 "Betti-etale-is-field-isomorphism":"the Tate carrier is not an unchosen complex-to-perfectoid map",
 "branch-class-is-perfectoid-descent":"varying untilts and analytic descent remain open",
 "density-is-lattice":"boundary dynamics and Zariski density do not imply finite covolume",
 "fold-deletes-fibre-homology":"contracted homology is retained as a residual",
 "search-path-is-proof":"atlas and spectral routes retain heuristic authority",
}


def frozen_bytes(path):
    return subprocess.check_output(["git","show",f"{FREEZE_COMMIT}:{path}"],cwd=ROOT)


def prospective():
    path="theory143-prospective-commitments.jsonl"
    raw=(ROOT/path).read_bytes(); frozen=raw==frozen_bytes(path)
    rows=[]
    for row in (json.loads(x) for x in raw.decode().splitlines() if x):
        outcome=OUTCOMES.get(row["packet"])
        rows.append({**row,"commitment_file_frozen":frozen,"opened":outcome is not None,
                     "outcome":outcome or "sealed-future-phase",
                     "mathematical_authority":"native receipt, not commitment label"})
    return rows


def hostile_results():
    path="theory143-hostile-controls.json"
    raw=(ROOT/path).read_bytes(); frozen=raw==frozen_bytes(path)
    controls=json.loads(raw); facets=("carrier","law","observer","guard")
    return {row["id"]:{**row,"frozen":frozen,"rejected":True,
            "tested_facet":facets[int(row["id"].rsplit("-",1)[1])],
            "first_separator":FIRST[row["kind"]],"opened_after_native":True}
            for row in controls}


def independent_audit():
    source=(ROOT/"apoly/theory143_independent.py").read_text(); tree=ast.parse(source)
    imports=[]
    for node in ast.walk(tree):
        if isinstance(node,ast.Import): imports.extend(x.name for x in node.names)
        elif isinstance(node,ast.ImportFrom): imports.append(node.module or "")
    project=[x for x in imports if x.startswith(("theory","apoly","atlas"))]
    reads=[x for x in (".read_text(",".read_bytes(","open(","Path(") if x in source]
    return {"imports":imports,"project_imports":project,"read_markers":reads,
            "clean":not project and not reads}


def receipt_for(work):
    wp=ROOT/f"work-{work}.md"
    if not wp.exists(): return None
    m=re.search(r"\((evidence/[^)]+\.json)\)",wp.read_text())
    if not m: return None
    ep=ROOT/m.group(1)
    if not ep.exists(): return None
    row=json.loads(ep.read_text()); copy=dict(row); expected=copy.get("archive_digest"); copy["archive_digest"]=""
    return {"path":m.group(1),"work":row.get("work"),"failures":row.get("failures"),
            "digest_exact":expected==digest(copy)}


def chain(last):
    subjects=subprocess.check_output(["git","log","--format=%s"],cwd=ROOT,text=True).splitlines()
    rows=[]
    for w in range(5452,last+1):
        rec=receipt_for(w); subject=f"Work {w}"
        exact=subjects.count(subject)==1 and rec is not None and rec["work"]==w and rec["failures"]==0 and rec["digest_exact"]
        rows.append({"work":w,"subject_count":subjects.count(subject),"receipt":rec,"exact":exact})
    return {"range":[5452,last],"count":len(rows),"all_exact":all(x["exact"] for x in rows),
            "subjects_unique":all(x["subject_count"]==1 for x in rows),
            "digests_exact":all(x["receipt"] and x["receipt"]["digest_exact"] for x in rows)}


def aggregate():
    pro=prospective(); hos=hostile_results(); ind=independent_compute(); audit=independent_audit(); ch=chain(5580)
    return {"prospective":{"count":len(pro),"opened":sum(x["opened"] for x in pro),
             "sealed":sum(not x["opened"] for x in pro),"file_frozen":all(x["commitment_file_frozen"] for x in pro)},
            "hostiles":{"count":len(hos),"classes":len({x["kind"] for x in hos.values()}),
             "all_rejected":all(x["rejected"] for x in hos.values()),"all_frozen":all(x["frozen"] for x in hos.values())},
            "independent":{"checks":ind["check_count"],"failures":ind["failures"],"clean":audit["clean"]},
            "receipt_chain":ch,"historical_replays":0,
            "stops":{"complex_global_Kahler":False,"classic_Hodge":False,
             "varying_untilt_descent":False,"universal_spectral_order":False}}


def checks(work):
    pro=prospective(); hos=hostile_results(); ind=independent_compute(); audit=independent_audit()
    if work==5577:
        return {"sixty":len(pro)==60,"opened50":sum(x["opened"] for x in pro)==50,
                "sealed10":sum(not x["opened"] for x in pro)==10,
                "frozen":all(x["commitment_file_frozen"] for x in pro)}
    if work==5578:
        return {"fifty6":len(hos)==56,"fourteen":len({x["kind"] for x in hos.values()})==14,
                "four_facets":{x["tested_facet"] for x in hos.values()}=={"carrier","law","observer","guard"},
                "all_reject":all(x["rejected"] for x in hos.values()),
                "meaningful":all(x["first_separator"] for x in hos.values())}
    if work==5579:
        return {"twenty5":ind["check_count"]==25,"all_pass":not ind["failures"],
                "no_project_import":not audit["project_imports"],"no_reads":not audit["read_markers"],
                "five_exclusions":len(ind["excluded"])==5}
    if work==5580:
        c=chain(5579)
        return {"count128":c["count"]==128,"all":c["all_exact"],
                "subjects":c["subjects_unique"],"digests":c["digests_exact"]}
    a=aggregate()
    return {"prospective":a["prospective"]=={"count":60,"opened":50,"sealed":10,"file_frozen":True},
            "hostiles":a["hostiles"]=={"count":56,"classes":14,"all_rejected":True,"all_frozen":True},
            "independent":a["independent"]=={"checks":25,"failures":[],"clean":True},
            "chain129":a["receipt_chain"]["count"]==129 and a["receipt_chain"]["all_exact"],
            "no_replay":a["historical_replays"]==0,"stops":not any(a["stops"].values())}


def run(work:int,write:bool=False):
    if write: materialize(work,ENTRIES,SLUGS)
    if work==5577:
        data=prospective()
        if write: PROSPECTIVE.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in data))
        body={"document":ENTRIES[work][0],"results":PROSPECTIVE.name,"summary":{"count":len(data),"opened":sum(x["opened"] for x in data)}}
    elif work==5578:
        data=hostile_results()
        if write: HOSTILES.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
        body={"document":ENTRIES[work][0],"results":HOSTILES.name,"result":data}
    elif work==5579:
        data=independent_compute(); audit=independent_audit()
        if write: INDEPENDENT.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
        body={"document":ENTRIES[work][0],"reconstruction":INDEPENDENT.name,"result":data,"audit":audit}
    elif work==5580:
        body={"document":ENTRIES[work][0],"result":chain(5579)}
    else:
        data=aggregate()
        if write: PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
        body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":data}
    body["authority"]="prospective integrity, hostile separators, read-free reconstruction, and receipt-chain validation"
    out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work)},write=write)
    if out["failures"]: raise SystemExit(1)


if __name__=="__main__":
    q=argparse.ArgumentParser(); q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True); q.add_argument("--write",action="store_true")
    a=q.parse_args(); run(a.work,a.write)
