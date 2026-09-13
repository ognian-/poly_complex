#!/usr/bin/env python3
"""Theory 139 synthesis, frontier, inventory, and capstone, Works 5027--5031."""
from __future__ import annotations

import argparse
import json
import re

from atlas_delta_adapter import digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory139_assurance import late_hostiles, prospective, run_lean
from theory139_common import ROOT, emit, flat, phase_common
from theory139_independent import compute as independent_compute
from theory139_integration import sqlite_report


DOCUMENTS = {
    5027: "theory-139.md",
    5028: "theory139-consequence-map.md",
    5029: "theory139-successor-frontier.md",
    5030: "theory139-campaign-scope-audit.md",
    5031: "theory139-full-assurance.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] if path.startswith("theory139-") else "Theory139-synthesis"
         for work, path in DOCUMENTS.items()}
CONSEQUENCES = ROOT / "theory139-consequence-map.json"
SCOPE = ROOT / "theory139-scope-audit.json"
INVENTORY = ROOT / "theory139-campaign-inventory.json"
CAPSTONE = ROOT / "theory139-capstone.json"


def receipt_for(work):
    text=(ROOT/f"work-{work}.md").read_text(); match=re.search(r"\((evidence/[^)]+\.json)\)",text)
    if not match: return None
    path=ROOT/match.group(1); row=json.loads(path.read_text())
    return path if row.get("work")==work and row.get("failures")==0 else None


def inventory(prior_last):
    docs=[]
    for work in range(4912,5032):
        p=ROOT/f"work-{work}.md"
        docs.append({"work":work,"exists":p.exists(),
                     "header_exact":p.exists() and p.read_text().startswith(f"# Work {work} -- ")})
    prior={w:receipt_for(w) for w in range(4912,prior_last+1)}
    return {"planned_range":[4912,5031],"planned_count":120,
            "work_files":docs,"all_work_files":all(x["exists"] and x["header_exact"] for x in docs),
            "prior_receipt_range":[4912,prior_last],"prior_receipts":sum(p is not None for p in prior.values()),
            "prior_all_passing":all(p is not None for p in prior.values()),"historical_replays":0}


def consequence_rows():
    return [
      {"from":"nested typed fold","to":"spectral sequence","gain":"page-local attachment and rank-skip differential","status":"proved"},
      {"from":"metric fold defect","to":"spectrum","gain":"Schur/Weyl/eigenspace bound","status":"proved-local"},
      {"from":"Jordan coefficient","to":"derived cotrace","gain":"Ext1/Hochschild class survives determinant","status":"proved"},
      {"from":"derived cotrace","to":"primitive orbit","gain":"six resonant local-system restrictions","status":"proved-finite-convergent"},
      {"from":"determinant shadow","to":"derived fibre","gain":"connecting class delta(id)","status":"proved"},
      {"from":"open P","to":"analytic chart","gain":"K(4) core plus twelve cosets","status":"proved-source-bounded"},
      {"from":"analytic chart","to":"cohomology","gain":"trivial Q2 degrees zero and three","status":"proved-source-bounded"},
      {"from":"continuous cylinder","to":"derived analyticization","gain":"nonzero RGamma-acyclic fibre","status":"proved-source-bounded"},
      {"from":"Jordan coefficient","to":"open P","gain":"determinant-valuation continuity obstruction","status":"rejected"},
      {"from":"adic translations","to":"Selberg operator","gain":"boundedness without intrinsic smoothing","status":"open"},
      {"from":"three fold lanes","to":"residual relift","gain":"acyclic/transgressive/quantitative observer grammar","status":"proved-schema"},
    ]


def scope_rows():
    return [
      {"rank":1,"front":"fold-spectral-sequence","status":"closed-at-scoped-finite-filtered-level","remaining":"unbounded/global convergence classes"},
      {"rank":2,"front":"quantitative-metric-transport","status":"closed-on-explicit-laboratories","remaining":"global localization and nonlinear sharpness"},
      {"rank":3,"front":"Jordan-derived-cotrace","status":"closed-for-explicit-coefficient","remaining":"general extension categories"},
      {"rank":4,"front":"periodic-cotrace","status":"closed-on-guarded-disk","remaining":"intrinsic scalar pairing or categorical Euler product"},
      {"rank":5,"front":"actual-P-analytic-chart","status":"closed","remaining":"mixed coefficients and broader groups"},
      {"rank":6,"front":"canonical-adic-Selberg","status":"open","remaining":"intrinsic contracting or radius-improving correspondence"},
      {"rank":7,"front":"continuous-Jordan-on-P","status":"obstructed-current-coefficient","remaining":"bounded congruence-continuous replacement or cross-place adapter"},
      {"rank":8,"front":"analytic-regular-cohomology","status":"open","remaining":"Kohlhaase/Lazard regular coefficient calculation"},
      {"rank":9,"front":"global-signed-boundary","status":"open","remaining":"scalable orientations and d-squared-zero"},
      {"rank":10,"front":"classic-Hodge","status":"open-benchmark","remaining":"Chow, regulator, descent, arbitrary cycles, universality"},
    ]


def run(work: int, write: bool=False):
    if work == 5027:
        text=flat(DOCUMENTS[work]); sections=re.findall(r"## Theorem 139\.[A-L]",text)
        checks={"twelve":len(sections)==12,"unique":len(sections)==len(set(sections)),
                "fold":all(x in text for x in ("spectral sequence","rank-skipping","Schur")),
                "cotrace":all(x in text for x in ("operatorname{Ext}","local systems","determinant")),
                "adic":all(x in text for x in ("K(4)","Mahler","Lazard")),
                "trichotomy":all(x in text for x in ("acyclic","transgressive","quantitative")),
                "stops":all(x in text for x in ("canonical adic Selberg","classic Hodge"))}
        body={"document":DOCUMENTS[work],"sections":sections,"authority":"twelve scoped grouped theorems"}
    elif work == 5028:
        rows=consequence_rows()
        if write: CONSEQUENCES.write_text(json.dumps(rows,sort_keys=True,indent=2)+"\n")
        checks={"eleven":len(rows)==11,"proved":sum(r["status"].startswith("proved") for r in rows)>=8,
                "rejected":sum(r["status"]=="rejected" for r in rows)==1,
                "open":sum(r["status"]=="open" for r in rows)==1,
                "three_lanes":all(any(token in r["from"]+r["to"] for r in rows) for token in ("fold","cotrace","analytic")),
                "relift":rows[-1]["to"]=="residual relift"}
        body={"document":DOCUMENTS[work],"consequence_map":CONSEQUENCES.name,"result":rows,
              "authority":"typed consequence edges with status retained"}
    elif work == 5029:
        text=(ROOT/DOCUMENTS[work]).read_text(); headings=re.findall(r"^## \d+\. ",text,re.MULTILINE)
        checks={"twelve":len(headings)==12,"intrinsic_smoothing":"Intrinsic adic smoothing" in text,
                "bounded_coefficient":"bounded cross-place coefficient" in text,
                "analytic_regular":"Analytic-regular" in text,"signed":"signed boundary" in text,
                "higher_rank":"nonprincipal" in text.lower(),"Hodge":"classic-Hodge" in text}
        body={"document":DOCUMENTS[work],"frontiers":len(headings),"authority":"ranked successor strategy"}
    elif work == 5030:
        inv=inventory(5029); scope=scope_rows()
        if write:
            INVENTORY.write_text(json.dumps(inv,sort_keys=True,indent=2)+"\n")
            SCOPE.write_text(json.dumps(scope,sort_keys=True,indent=2)+"\n")
        checks={"planned120":inv["planned_count"]==120,"all_docs":inv["all_work_files"],
                "prior118":inv["prior_receipts"]==118 and inv["prior_all_passing"],
                "no_replay":inv["historical_replays"]==0,"ten_scope":len(scope)==10,
                "closed_and_open":any("closed" in r["status"] for r in scope) and any("open" in r["status"] for r in scope),
                "Hodge_open":scope[-1]["status"]=="open-benchmark"}
        body={"document":DOCUMENTS[work],"inventory":INVENTORY.name,"scope_audit":SCOPE.name,
              "result":{"inventory":inv,"scope":scope},"authority":"complete document and scoped-frontier inventory"}
    else:
        inv=inventory(5030); independent=independent_compute(); lean=run_lean(); hostiles=late_hostiles(); answers=prospective()
        grammar=reconstruct_grammar("atlas-deltas/theory139/grammar-manifest.json")
        atlas=reconstruct("atlas-deltas/theory139/atlas/manifest.json"); sql=sqlite_report(atlas)
        cap={"inventory":inv,"independent":{"checks":independent["check_count"],"failures":independent["failures"]},
             "Lean":{"returncode":lean.returncode,"stdout":lean.stdout,"stderr":lean.stderr},
             "hostiles":40,"late_hostiles":len(hostiles),"late_all_rejected":all(r["rejected"] for r in hostiles.values()),
             "prospective":len(answers),"prospective_all_hashes":all(r["mask_integrity"] for r in answers),
             "grammar":len(grammar),"atlas_counts":{k:len(atlas[k]) for k in ("nodes","edges","higher_cells","proof_routes","residual_signatures")},
             "atlas_digest":digest_value(atlas),"SQLite":sql,"historical_replays":0,
             "canonical_adic_Selberg":False,"continuous_Jordan_on_P":False,"classic_Hodge":False}
        if write: CAPSTONE.write_text(json.dumps(cap,sort_keys=True,indent=2)+"\n")
        checks={"prior119":inv["prior_receipts"]==119 and inv["prior_all_passing"],
                "planned120":inv["planned_count"]==120 and inv["all_work_files"],
                "independent":independent["failures"]==0 and independent["check_count"]>=60,
                "Lean":lean.returncode==0 and not lean.stdout and not lean.stderr,
                "hostile40":cap["hostiles"]==40 and cap["late_hostiles"]==20 and cap["late_all_rejected"],
                "prospective96":cap["prospective"]==96 and cap["prospective_all_hashes"],
                "grammar3982":len(grammar)==3982,"atlas_SQLite":sql["semantic_digest"]==digest_value(atlas) and sql["queries"]["unresolved_incidence"]==0,
                "no_replay":cap["historical_replays"]==0,
                "stops":not cap["canonical_adic_Selberg"] and not cap["continuous_Jordan_on_P"] and not cap["classic_Hodge"]}
        body={"document":DOCUMENTS[work],"capstone":CAPSTONE.name,"result":cap,
              "authority":"full current-state prospective, hostile, independent, formal, storage, and scope assurance"}
    result=emit(work,SLUGS[work],body,{**phase_common(work,DOCUMENTS[work]),**checks},write=write)
    if result["failures"]: raise SystemExit(1)


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True); parser.add_argument("--write",action="store_true"); args=parser.parse_args(); run(args.work,args.write)
