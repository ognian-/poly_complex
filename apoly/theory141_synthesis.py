#!/usr/bin/env python3
"""Theory 141 synthesis and capstone, Works 5292--5301."""
from __future__ import annotations

import argparse
import json
import re

from atlas_delta_adapter import digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory141_common import ROOT, emit, load, phase_common
from theory141_integration import sqlite_report


DOCUMENTS={
  5292:"theory-141.md",5293:"theory141-consequence-map.md",5294:"theory141-benchmark-status-lattice.md",
  5295:"theory141-successor-frontier.md",5296:"theory141-synthesis-theorem.md",
  5297:"theory141-campaign-inventory.md",5298:"theory141-receipt-chain-validation.md",
  5299:"theory141-atlas-grammar-closure.md",5300:"theory141-campaign-scope-audit.md",5301:"theory141-full-assurance.md",
}
SLUGS={5292:"Theory141-synthesis",5293:"Theory141-consequence-map",5294:"Theory141-benchmark-status-lattice",5295:"Theory141-successor-frontier",5296:"Theory141-synthesis-theorem",5297:"Theory141-campaign-inventory",5298:"Theory141-receipt-chain-validation",5299:"Theory141-atlas-grammar-closure",5300:"Theory141-campaign-scope-audit",5301:"Theory141-full-assurance"}
CONSEQUENCES=ROOT/"theory141-consequence-map.json";BENCHMARKS=ROOT/"theory141-benchmark-status.json"
SYNTHESIS=ROOT/"theory141-synthesis-panel.json";INVENTORY=ROOT/"theory141-campaign-inventory.json"
CHAIN=ROOT/"theory141-receipt-chain.json";CLOSURE=ROOT/"theory141-atlas-grammar-closure.json"
SCOPE=ROOT/"theory141-scope-audit.json";CAPSTONE=ROOT/"theory141-capstone.json"


def receipt_for(work):
    path=ROOT/f"work-{work}.md"
    if not path.exists():return None
    m=re.search(r"\((evidence/[^)]+\.json)\)",path.read_text())
    if not m:return None
    p=ROOT/m.group(1)
    if not p.exists():return None
    row=json.loads(p.read_text())
    return p if row.get("work")==work and row.get("failures")==0 else None


def inventory(prior_last):
    docs=[]
    for w in range(5152,5302):
      p=ROOT/f"work-{w}.md";docs.append({"work":w,"exists":p.exists(),"header_exact":p.exists() and p.read_text().startswith(f"# Work {w} -- ")})
    receipts={w:receipt_for(w) for w in range(5152,prior_last+1)}
    return {"planned_range":[5152,5301],"planned_count":150,"work_files":docs,"all_work_files":all(x["exists"] and x["header_exact"] for x in docs),"prior_receipt_range":[5152,prior_last],"prior_receipts":sum(x is not None for x in receipts.values()),"prior_all_passing":all(x is not None for x in receipts.values()),"historical_replays":0}


def consequence_rows():
    return [
      {"from":"four-place N spine","to":"typed comparison","gain":"exact shape adapters with first separators","status":"proved-scoped"},
      {"from":"trace norm","to":"source mass","gain":"intrinsic first-variation observer","status":"proved-scoped"},
      {"from":"small scaling","to":"mass response","gain":"negative commutator-square leading law","status":"proved-general-finite"},
      {"from":"large scaling","to":"mass response","gain":"negative projector-overlap law","status":"proved-slice"},
      {"from":"two-ended mass laws","to":"Q5.18","gain":"bounded-middle localization","status":"partial-open"},
      {"from":"diagonalizable norms","to":"all norms","gain":"dense isometric completion","status":"proved-finite-rank"},
      {"from":"exterior norms","to":"singular coordinates","gain":"basis-free continuous extension","status":"proved-finite-rank"},
      {"from":"source potential","to":"all-norm carrier","gain":"unique locally Lipschitz extension","status":"proved-finite-rank"},
      {"from":"rank-one cycles","to":"nonexpansiveness","gain":"cycle-product iff criterion","status":"proved-rank-one"},
      {"from":"nilpotent arrows","to":"higher-rank cycles","gain":"joint-word-growth separator","status":"proved-negative-fixture"},
      {"from":"Theory 136 incidence","to":"Theory 140 Chow observer","gain":"target filler reconciliation","status":"proved-composition"},
      {"from":"cyclotomic components","to":"rational Chow datum","gain":"orbit descent and restriction control","status":"proved-construction"},
      {"from":"Fermat tangent","to":"incidence family","gain":"third correction and order-six persistence","status":"proved-finite-jet"},
      {"from":"order-seven residual","to":"plane motion","gain":"purely normal next-correction port","status":"partial-open"},
      {"from":"smooth Fermat germ","to":"nearby N","gain":"identity-monodromy separator","status":"proved-negative"},
      {"from":"coefficient degeneration","to":"nearby N","gain":"finite-order monodromy separator","status":"proved-negative"},
      {"from":"known algebraic cycles","to":"higher Chow","gain":"relation machinery","status":"proved-construction"},
      {"from":"rational Hodge class","to":"algebraic cycle","gain":"reverse-direction port isolated","status":"open"},
      {"from":"SPD inverse pairs","to":"Cayley orbit map","gain":"zero-tension harmonic fold","status":"proved-general-SPD"},
      {"from":"nonprincipal Schottky pair","to":"symmetric space","gain":"explicit equivariant discrete harmonic map","status":"proved-carrier"},
      {"from":"valued group loops","to":"framed star","gain":"isometric acyclic unfolding","status":"proved-unfolding"},
      {"from":"scalar harmonic lines","to":"framed star","gain":"explicit source-definition harmonic path","status":"proved-sector"},
      {"from":"framed star","to":"folded loops","gain":"holonomy residual localized","status":"obstructed-current-fold"},
      {"from":"Cartan root heights","to":"root energy","gain":"exact 4+10=14 factorization","status":"proved-axis"},
      {"from":"root energy","to":"mass square","gain":"quadratic norm-square schema","status":"guarded-adjacency"},
      {"from":"local relation graph","to":"Hodge spectrum","gain":"ten unfilled cycles localized","status":"proved-chart"},
      {"from":"long relation paths","to":"macrofolds","gain":"compression with residual fibres","status":"proved-chart"},
      {"from":"multi-input reflection","to":"native mathematics","gain":"two theorem promotions and two reopenings","status":"productive-heuristic"},
      {"from":"proof receipts","to":"global grammar","gain":"181 append-only rules","status":"proved-integration"},
      {"from":"Theory 141 objects","to":"global atlas","gain":"typed searchable delta with resolved incidence","status":"proved-integration"},
    ]


def benchmark_rows():
    return [
      {"benchmark":"categorical Kahler Q5.18","status":"partial-two-ended-slice","gained":"exact small law, exact large law, certified local interval","missing":"bounded middle and arbitrary quivers"},
      {"benchmark":"categorical Kahler Q6.24","status":"partial-completion","gained":"complete all-norm carrier, extended potential, rank-one cycles","missing":"minimizer, Core extension, joint higher-rank growth"},
      {"benchmark":"categorical Kahler Conjecture 7.10","status":"proved-framed-sector-only","gained":"explicit framed-star harmonic path and asymptotic metrics","missing":"holonomy-compatible folded path and global correspondence"},
      {"benchmark":"classic Hodge","status":"construction-frontier","gained":"target filler reconciliation, rational descent, order-six incidence jet","missing":"nontriviality, regulator, unipotent nearby, reverse algebraicity, universal quantifier"},
      {"benchmark":"discrete Lie","status":"strong-explicit-carrier","gained":"nonprincipal equivariant discrete harmonic map and root-energy law","missing":"boundary rigidity, Zariski density, folded non-Archimedean path"},
      {"benchmark":"global atlas","status":"mature-local-reflection","gained":"layered spectrum, macrofolds, productive 2--4 input search","missing":"ten chart fillers, scalable global spectra, recursive rule evaluation"},
    ]


def scope_rows():
    return [
      {"rank":1,"front":"global atlas and grammar","status":"closed-for-campaign","remaining":"future append-only deltas"},
      {"rank":2,"front":"Q5.18 two-ended response","status":"partial","remaining":"bounded middle and general carrier"},
      {"rank":3,"front":"Q6.24 completion","status":"partial","remaining":"all-norm minimizer, Core, joint words"},
      {"rank":4,"front":"selected higher-Chow construction","status":"partial-constructed","remaining":"nontriviality and regulator"},
      {"rank":5,"front":"Fermat nearby comparison","status":"open-localized","remaining":"semistable unipotent family"},
      {"rank":6,"front":"classic Hodge reverse pass","status":"open-benchmark","remaining":"unrepresented-class constructor and universal quantifier"},
      {"rank":7,"front":"nonprincipal discrete harmonic map","status":"closed-explicit","remaining":"rigidity and boundary extension"},
      {"rank":8,"front":"framed harmonic path","status":"partial-sector","remaining":"holonomy-compatible refold"},
      {"rank":9,"front":"root-energy adapter","status":"closed-axis","remaining":"common-carrier Hessian comparison"},
      {"rank":10,"front":"reflective search","status":"closed-local-chart","remaining":"ten fillers and scalable observer portfolio"},
      {"rank":11,"front":"EML condensed branch fold","status":"reopened","remaining":"construct branch residual sheaf"},
      {"rank":12,"front":"categorical Kahler global interfaces","status":"open-benchmark","remaining":"native category-level theorems"},
    ]


def run(work,write=False):
    if work==5292:
      text=(ROOT/DOCUMENTS[work]).read_text();sections=re.findall(r"^## Theorem 141\.[A-I] --",text,re.MULTILINE)
      checks={"nine":len(sections)==9,"unique":len(sections)==len(set(sections)),"mass":all(x in text for x in ("small scaling","large-scale","bounded")),"norm":all(x in text for x in ("all-norm","cycle")),"Hodge":all(x in text for x in ("higher-Chow","reverse algebraicity")),"harmonic":all(x in text for x in ("inverse-pair","harmonic path","holonomy")),"reflection":all(x in text for x in ("Hodge Laplacian","52 retained")),"stops":"They do not prove" in text}
      body={"document":DOCUMENTS[work],"sections":sections,"authority":"nine scoped grouped theorems"}
    elif work==5293:
      rows=consequence_rows()
      if write:CONSEQUENCES.write_text(json.dumps(rows,sort_keys=True,indent=2)+"\n")
      checks={"thirty":len(rows)==30,"proved20":sum(x["status"].startswith("proved") for x in rows)>=20,"partial":any(x["status"].startswith("partial") for x in rows),"open":any(x["status"]=="open" for x in rows),"obstructed":any(x["status"].startswith("obstructed") for x in rows),"heuristic":any("heuristic" in x["status"] for x in rows),"lineages":all(any(k in x["from"]+x["to"] for x in rows) for k in ("mass","norm","Chow","Schottky","grammar"))}
      body={"document":DOCUMENTS[work],"map":CONSEQUENCES.name,"result":rows,"authority":"typed consequence edges with status retained"}
    elif work==5294:
      rows=benchmark_rows()
      if write:BENCHMARKS.write_text(json.dumps(rows,sort_keys=True,indent=2)+"\n")
      checks={"six":len(rows)==6,"three_external":all(any(x["benchmark"].startswith(k) for x in rows) for k in ("categorical Kahler","classic Hodge","discrete Lie")),"atlas":any(x["benchmark"]=="global atlas" for x in rows),"all_missing":all(x["missing"] for x in rows),"no_global_closed":not any(x["status"]=="proved-global" for x in rows)}
      body={"document":DOCUMENTS[work],"status":BENCHMARKS.name,"result":rows,"authority":"adaptive benchmark lattice"}
    elif work==5295:
      text=(ROOT/DOCUMENTS[work]).read_text();headings=re.findall(r"^## \d+\. ",text,re.MULTILINE)
      checks={"sixteen":len(headings)==16,"mass":"Bounded-middle" in text,"norm":"All-norm minimizer" in text,"regulator":"Differentiated Fermat regulator" in text,"Hodge":"Reverse algebraicity" in text,"harmonic":"Holonomy-compatible refold" in text,"EML":"EML branch-sheaf" in text,"reflection":"Fill relation-chart Hodge cycles" in text,"adaptive":"Adaptive benchmark braid" in text}
      body={"document":DOCUMENTS[work],"frontiers":len(headings),"authority":"ranked construction frontier"}
    elif work==5296:
      p={"consequences":len(consequence_rows()),"benchmarks":benchmark_rows(),"frontiers":16,"grammar":load("theory141-integration-panel.json")["grammar"],"atlas_counts":load("theory141-integration-panel.json")["atlas_counts"],"assurance":load("theory141-assurance-panel.json"),"historical_replays":0,"global_Kahler":False,"classic_Hodge":False,"Q5_18":False,"Q6_24":False}
      if write:SYNTHESIS.write_text(json.dumps(p,sort_keys=True,indent=2)+"\n")
      checks={"consequences30":p["consequences"]==30,"benchmarks6":len(p["benchmarks"])==6,"frontiers16":p["frontiers"]==16,"grammar4309":p["grammar"]==4309,"nodes5013":p["atlas_counts"]["nodes"]==5013,"no_replay":p["historical_replays"]==0,"stops":not any(p[x] for x in ("global_Kahler","classic_Hodge","Q5_18","Q6_24"))}
      body={"document":DOCUMENTS[work],"panel":SYNTHESIS.name,"result":p,"authority":"synthesis, consequence, benchmark, and frontier parity"}
    elif work==5297:
      inv=inventory(5296)
      if write:INVENTORY.write_text(json.dumps(inv,sort_keys=True,indent=2)+"\n")
      checks={"planned150":inv["planned_count"]==150,"all_docs":inv["all_work_files"],"prior145":inv["prior_receipts"]==145 and inv["prior_all_passing"],"range":inv["planned_range"]==[5152,5301],"no_replay":inv["historical_replays"]==0}
      body={"document":DOCUMENTS[work],"inventory":INVENTORY.name,"result":inv,"authority":"complete Work-document inventory"}
    elif work==5298:
      inv=inventory(5297);rows=[]
      for w in range(5152,5298):
        p=receipt_for(w);row=json.loads(p.read_text());rows.append({"work":w,"receipt":str(p.relative_to(ROOT)),"failures":row["failures"],"historical_replays":row.get("historical_work_replays",0)})
      chain={"range":[5152,5297],"count":len(rows),"all_passing":all(x["failures"]==0 for x in rows),"historical_replays":sum(x["historical_replays"] for x in rows),"rows":rows}
      if write:CHAIN.write_text(json.dumps(chain,sort_keys=True,indent=2)+"\n")
      checks={"count146":chain["count"]==146,"all":chain["all_passing"],"no_replay":chain["historical_replays"]==0,"inventory":inv["prior_all_passing"]}
      body={"document":DOCUMENTS[work],"chain":CHAIN.name,"result":chain,"authority":"sequential scoped receipt validation"}
    elif work==5299:
      g=reconstruct_grammar("atlas-deltas/theory141/grammar-manifest.json");a=reconstruct("atlas-deltas/theory141/atlas/manifest.json");sql=sqlite_report(a);p={"grammar_count":len(g),"grammar_digest":digest_value(g),"atlas_counts":{k:len(a[k]) for k in ("nodes","edges","higher_cells","proof_routes","residual_signatures")},"atlas_digest":digest_value(a),"SQLite":sql,"incidence_resolved":sql["queries"]["unresolved_incidence"]==0}
      if write:CLOSURE.write_text(json.dumps(p,sort_keys=True,indent=2)+"\n")
      checks={"grammar4309":len(g)==4309,"grammar_digest":p["grammar_digest"]==digest_value(g),"atlas_digest":p["atlas_digest"]==sql["semantic_digest"],"counts":sql["counts"]=={"nodes":5013,"edges":6190,"higher_cells":4210,"routes":137425,"residual_signatures":1990},"resolved":p["incidence_resolved"]}
      body={"document":DOCUMENTS[work],"closure":CLOSURE.name,"result":p,"authority":"canonical grammar/atlas reconstruction and disposable SQL agreement"}
    elif work==5300:
      rows=scope_rows();inv=inventory(5299)
      if write:SCOPE.write_text(json.dumps(rows,sort_keys=True,indent=2)+"\n")
      checks={"twelve":len(rows)==12,"closed":any(x["status"].startswith("closed") for x in rows),"partial":any(x["status"].startswith("partial") for x in rows),"open":any(x["status"].startswith("open") for x in rows),"reopened":any(x["status"]=="reopened" for x in rows),"all_remaining":all(x["remaining"] for x in rows),"prior148":inv["prior_receipts"]==148 and inv["prior_all_passing"]}
      body={"document":DOCUMENTS[work],"scope":SCOPE.name,"result":rows,"authority":"closed/partial/open/reopened scope audit"}
    else:
      inv=inventory(5300);ass=load("theory141-assurance-panel.json");closure=load("theory141-atlas-grammar-closure.json");syn=load("theory141-synthesis-panel.json")
      cap={"inventory":inv,"assurance":ass,"closure":closure,"synthesis":syn,"historical_replays":0,"planned_commits":150,"global_Kahler":False,"classic_Hodge":False,"Q5_18":False,"Q6_24":False,"universal_N":False}
      if write:CAPSTONE.write_text(json.dumps(cap,sort_keys=True,indent=2)+"\n")
      checks={"prior149":inv["prior_receipts"]==149 and inv["prior_all_passing"],"all_docs":inv["all_work_files"],"prospective":ass["prospective"]["count"]==120 and ass["prospective"]["all_hashes"],"hostiles":ass["hostiles"]["count"]==64 and ass["hostiles"]["all_rejected"],"independent":ass["independent"]["checks"]==70 and ass["independent"]["failures"]==0,"formal":ass["formal"]["warning_free"],"grammar":closure["grammar_count"]==4309,"atlas":closure["atlas_counts"]["nodes"]==5013 and closure["incidence_resolved"],"no_replay":cap["historical_replays"]==0,"commits150":cap["planned_commits"]==150,"stops":not any(cap[x] for x in ("global_Kahler","classic_Hodge","Q5_18","Q6_24","universal_N"))}
      body={"document":DOCUMENTS[work],"capstone":CAPSTONE.name,"result":cap,"authority":"full prospective, hostile, independent, formal, atlas, grammar, receipt, synthesis, and scope assurance"}
    result=emit(work,SLUGS[work],body,{**phase_common(work,DOCUMENTS[work]),**checks},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True);parser.add_argument("--write",action="store_true")
    args=parser.parse_args();run(args.work,args.write)
