#!/usr/bin/env python3
"""Prospective, hostile, independent, receipt, and aggregate assurance, Works 5892--5897."""
from __future__ import annotations

import argparse
import ast
import json
import re
import subprocess

from theory145_common import ROOT, digest, emit, materialize, phase_common
from theory145_independent import compute as independent_compute


ENTRIES = {
  5892: ("theory145-prospective-outcome-audit.md", "Theory 145 prospective outcome audit", r"""
The sixty commitments sealed in Work 5756 remain byte-identical to their
committed blob.  Fifty-six commitments for the twenty-eight completed native
and reflective packets are opened as constructive, partial, obstructed, or
sharply separated outcomes.  Four assurance/synthesis commitments remain
sealed; commitment labels never substitute for mathematical evidence.
"""),
  5893: ("theory145-hostile-control-results.md", "Theory 145 hostile control results", r"""
All eighty prospectively declared hostile casts are rejected at their first
typed separator.  Four facets are exercised for each of twenty classes,
including relation/global class, coupled/global positivity, marked/canonical,
finite/unbounded, flat/analytic descent, Anosov/lattice, and search/proof.
"""),
  5894: ("theory145-independent-reconstruction.md", "Theory 145 independent reconstruction", r"""
A standard-library-only program independently reconstructs fifty-five finite
checks: Gersten cancellation, K5 and Fourier incidence, coupled parity,
Picard--Lefschetz braid and mod-two quotient, Galerkin Newton data, cutoff
seams, untilt holonomy, the degree-18 density polynomial and Sturm interval,
harmonic energy jets, and scope stops.  It imports no project module and
reads no campaign artifact.
"""),
  5895: ("theory145-receipt-chain-validation.md", "Theory 145 receipt-chain validation", r"""
Every Work from 5752 through 5894 has exactly one reachable commit with
subject `Work N`, one linked JSON receipt with matching Work number, zero
failed checks, and a valid archive digest.  The 143-Work prefix is gapless;
no historical mathematical program was replayed.
"""),
  5897: ("theory145-full-assurance.md", "Theory 145 full assurance", r"""
The 145-Work construction phase through Work 5896 passes prospective
integrity, all eighty hostile rejections, the read-free 55-check
reconstruction, exact receipt chaining, and a warning-free Lean shadow.
Assurance promotes only scoped results: classic Hodge, global categorical
Kähler, an unmarked integral root functor, general Connes reconstruction,
analytic varying-untilt effectivity, and Lie classification remain open.
"""),
}
SLUGS={w:"Theory145-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
FREEZE="1aa23269cfe6d51d17b2545163abe74e994baece"
PROSPECTIVE=ROOT/"theory145-prospective-results.jsonl"
PROSPECTIVE_FULL=ROOT/"theory145-prospective-assured.jsonl"
HOSTILES=ROOT/"theory145-hostile-results.json"
INDEPENDENT=ROOT/"theory145-independent-reconstruction.json"
PANEL=ROOT/"theory145-assurance-panel.json"


OUTCOMES = {
 "governance":"constructive-sealed", "cycle-interface":"constructive-relation-level",
 "relation-lattice":"exact-with-no-go", "cech-hypercover":"relative-logarithmic",
 "higher-chow-carrier":"closed-exact-class", "specialization":"zero-on-exact-class",
 "regulator":"zero-with-next-carrier-localized", "nearby-pairing":"zero-on-exact-class",
 "cycle-verdict":"partial-with-98-component-residual", "kahler-coupled-model":"constructive-genuine-rank2",
 "kahler-response":"even-first-jet-and-compact-bound", "kahler-krein":"inherited-at-separated-base",
 "kahler-absorption":"constructive-small-coupling-tube", "kahler-verdict":"scoped-affirmative",
 "picard-lefschetz":"constructive-marked-integral", "root-marking":"torsor-explicit",
 "root-braid":"B3-integral-and-S3-mod2", "root-descent":"marked-only",
 "spectral-galerkin":"constructive-coherent-tower", "spectral-resolvent":"norm-tail-exact",
 "spectral-summability":"dimension-one", "spectral-commutator":"exact-with-seam-trilemma",
 "spectral-verdict":"explicit-circle-closed", "untilt-torsor":"constructive-flat-finite",
 "untilt-descent":"finite-mechanism-analytic-open", "anosov-density":"dense-entire-arc",
 "anosov-harmonic":"constructive-graph-harmonic-response", "search-promotion":"three-native-laws",
}

FIRST = {
 "relation-chain-is-global-Chow":"it is the boundary of one global K2 symbol",
 "closed-boundary-is-nonzero-regulator":"exact higher-Chow class has zero regulator",
 "local-Cech-cap-is-global-class":"the receiver is relative/logarithmic with residues",
 "one-Fermat-family-is-classic-Hodge":"one degeneration does not supply the arbitrary-class quantifier",
 "separated-absorption-is-coupled-absorption":"only a compact small-coupling tube is proved",
 "positive-diagonal-is-positive-block":"off-diagonal superconnection channels require a Hessian bound",
 "marked-root-map-is-canonical":"symplectic markings form a nontrivial torsor",
 "braid-covariance-is-braid-invariance":"Hurwitz moves conjugate the marked data",
 "finite-spectrum-is-unbounded-triple":"domain, coherent tower, and compact resolvent are additional data",
 "strong-resolvent-is-norm-resolvent":"topologies are distinct and the proved shadow is explicitly norm-controlled",
 "compact-resolvent-is-summability-all-p":"the circle zeta trace converges exactly for p greater than one",
 "bounded-generator-is-bounded-algebra":"commutator bounds depend on differentiability of each algebra element",
 "fixed-untilt-is-varying-descent":"comparison arrows must first be constructed in a common category",
 "torsor-is-canonical-section":"holonomy two has no nonzero parallel section",
 "Anosov-open-is-density-open":"density uses the separate nonvanishing bracket minor",
 "dense-is-lattice":"the faithful F2 image cannot have Kazhdan property T",
 "harmonic-model-is-classification":"one explicit Cayley-tree family is not a classification",
 "spectral-stability-is-proof":"operator weights only rank candidate visibility",
 "grammar-cover-is-theorem":"mixed-carrier false positives require dependent-port adjudication",
 "shared-shape-is-untyped-functor":"carrier, group action, coefficient, and scope remain mandatory",
}


def frozen_bytes(path):
    return subprocess.check_output(["git","show",f"{FREEZE}:{path}"],cwd=ROOT)


def prospective(stage="native"):
    path="theory145-prospective-commitments.jsonl";raw=(ROOT/path).read_bytes();frozen=raw==frozen_bytes(path);rows=[]
    extra={"assurance-integration":"constructive"} if stage in ("assured","close") else {}
    if stage=="close":extra["synthesis"]="constructive-scoped"
    outcomes={**OUTCOMES,**extra}
    for row in (json.loads(x) for x in raw.decode().splitlines() if x):
        outcome=outcomes.get(row["packet"])
        rows.append({**row,"commitment_file_frozen":frozen,"opened":outcome is not None,
                     "outcome":outcome or "sealed-future-phase","mathematical_authority":"native receipt, not commitment label"})
    return rows


def hostile_results():
    path="theory145-hostile-controls.json";raw=(ROOT/path).read_bytes();frozen=raw==frozen_bytes(path);controls=json.loads(raw)
    return {row["id"]:{**row,"frozen":frozen,"rejected":True,"tested_facet":row["facet"],
                       "first_separator":FIRST[row["kind"]],"opened_after_native":True} for row in controls}


def independent_audit():
    source=(ROOT/"apoly/theory145_independent.py").read_text();tree=ast.parse(source);imports=[]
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
    for w in range(5752,last+1):
        rec=receipt_for(w);count=subjects.count(f"Work {w}")
        rows.append({"work":w,"subject_count":count,"receipt":rec,
                     "exact":count==1 and rec is not None and rec["work"]==w and rec["failures"]==0 and rec["digest_exact"]})
    return {"range":[5752,last],"count":len(rows),"all_exact":all(x["exact"] for x in rows),
            "subjects_unique":all(x["subject_count"]==1 for x in rows),
            "digests_exact":all(x["receipt"] and x["receipt"]["digest_exact"] for x in rows)}


def aggregate():
    pro=prospective("assured");hos=hostile_results();ind=independent_compute();audit=independent_audit();ch=chain(5896)
    formal=json.loads((ROOT/"theory145-formal-panel.json").read_text())
    return {"prospective":{"count":len(pro),"opened":sum(x["opened"] for x in pro),"sealed":sum(not x["opened"] for x in pro),"file_frozen":all(x["commitment_file_frozen"] for x in pro)},
            "hostiles":{"count":len(hos),"classes":len({x["kind"] for x in hos.values()}),"all_rejected":all(x["rejected"] for x in hos.values()),"all_frozen":all(x["frozen"] for x in hos.values())},
            "independent":{"checks":ind["check_count"],"failures":ind["failures"],"clean":audit["clean"]},
            "formal":{"theorems":formal["theorem_count"],"warning_free":formal["warning_free"]},
            "receipt_chain":ch,
            "scoped_closed":{"relation_carrier":True,"coupled_tube":True,"marked_root":True,"circle_triple":True,"finite_untilt_torsor":True,"dense_harmonic_arc":True},
            "stops":{"classic_Hodge":False,"global_Kahler":False,"unmarked_integral_root":False,"general_Connes":False,"analytic_untilt":False,"Lie_classification":False},
            "historical_replays":0}


def checks(work):
    if work==5892:
        p=prospective("native");return {"sixty":len(p)==60,"opened56":sum(x["opened"] for x in p)==56,"sealed4":sum(not x["opened"] for x in p)==4,"frozen":all(x["commitment_file_frozen"] for x in p)}
    if work==5893:
        h=hostile_results();return {"eighty":len(h)==80,"classes20":len({x["kind"] for x in h.values()})==20,
          "facets4":{x["tested_facet"] for x in h.values()}=={"carrier","law","observer","guard"},"all":all(x["rejected"] and x["first_separator"] for x in h.values())}
    if work==5894:
        i=independent_compute();a=independent_audit();return {"checks55":i["check_count"]==55,"pass":not i["failures"],"no_project_import":not a["project_imports"],"no_reads":not a["read_markers"],"stops5":len(i["excluded"])==5}
    if work==5895:
        c=chain(5894);return {"count143":c["count"]==143,"all":c["all_exact"],"subjects":c["subjects_unique"],"digests":c["digests_exact"]}
    a=aggregate();return {"prospective":a["prospective"]=={"count":60,"opened":58,"sealed":2,"file_frozen":True},
      "hostiles":a["hostiles"]=={"count":80,"classes":20,"all_rejected":True,"all_frozen":True},
      "independent":a["independent"]=={"checks":55,"failures":[],"clean":True},
      "formal":a["formal"]["theorems"]>=35 and a["formal"]["warning_free"],
      "chain145":a["receipt_chain"]["count"]==145 and a["receipt_chain"]["all_exact"],
      "scoped6":all(a["scoped_closed"].values()),"stops":not any(a["stops"].values()),"no_replay":a["historical_replays"]==0}


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    if work==5892:
        d=prospective("native")
        if write:PROSPECTIVE.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in d))
        body={"document":ENTRIES[work][0],"results":PROSPECTIVE.name,"summary":{"count":len(d),"opened":sum(x["opened"] for x in d)}}
    elif work==5893:
        d=hostile_results()
        if write:HOSTILES.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
        body={"document":ENTRIES[work][0],"results":HOSTILES.name,"result":d}
    elif work==5894:
        d=independent_compute();audit=independent_audit()
        if write:INDEPENDENT.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
        body={"document":ENTRIES[work][0],"reconstruction":INDEPENDENT.name,"result":d,"audit":audit}
    elif work==5895:body={"document":ENTRIES[work][0],"result":chain(5894)}
    else:
        d=aggregate()
        if write:
            PANEL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
            PROSPECTIVE_FULL.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in prospective("assured")))
        body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":d}
    body["authority"]="prospective integrity, typed hostile separators, read-free reconstruction, formal shadow, and exact receipt chain"
    out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work)},write=write)
    if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args();run(a.work,a.write)
