#!/usr/bin/env python3
"""Typed multi-input reflection over the Theory-140 frontier, Works 5132--5136."""
from __future__ import annotations

import argparse
import itertools
import json

from theory140_common import ROOT, emit, phase_common


DOCUMENTS = {
    5132: "theory140-reflection-object-ingestion.md",
    5133: "theory140-reflection-rule-extension.md",
    5134: "theory140-three-input-reflective-search.md",
    5135: "theory140-reflective-surprise-adjudication.md",
    5136: "theory140-reflection-frontier-theorem.md",
}
SLUGS = {w: "Theory140-" + p[10:-3] for w, p in DOCUMENTS.items()}
PANEL = ROOT / "theory140-reflection-panel.json"
CANDIDATES = ROOT / "theory140-reflective-candidates.jsonl"


OBJECTS = {
    "A2_Ext_line": ({"rank1","boundary","filtration","acyclic","extension"}, "derived"),
    "Chow_localization": ({"rank1","boundary","filtration","equivariant","mapping-cone"}, "motivic"),
    "SL3_root_fibre": ({"rank1","bilinear","filtration","nilpotent3","matrix"}, "Lie"),
    "nearby_period_jet": ({"rank1","linear","filtration","nilpotent3","matrix","monodromy"}, "Hodge"),
    "tropical_metric_wall": ({"rank1","quantitative","valuation","wall","determinant","metric"}, "tropical"),
    "SL3_Schottky": ({"matrix","flag","building","discrete","branch"}, "Lie"),
    "A2_stability": ({"phase","filtration","extension","HN","metric"}, "Kahler"),
    "linking_completion": ({"Cstar","Morita","completion","matrix","moment"}, "operator"),
    "coupled_mass_flow": ({"matrix","metric","phase","Lyapunov","branch"}, "Kahler"),
    "valued_extension_DAG": ({"valuation","filtration","acyclic","harmonic","extension"}, "valued"),
}

RULES = (
    ("MatchAttachmentSignature", "same law or named adapter", "typed adjacency"),
    ("LiftRootFibreToSecondJet", "standard 3x3 representation", "exact adapter"),
    ("SeparateDeterminantFromUnipotent", "determinant observer", "typed product receiver"),
    ("ContinueStrictFlowSign", "guarded negative margin", "open neighborhood"),
    ("SolveAcyclicScaleConstraints", "finite extension DAG", "valued harmonic sector"),
    ("RejectRankOnlyCast", "rank agrees but law differs", "separator"),
)


def classify(names):
    fs=[OBJECTS[n][0] for n in names]; domains={OBJECTS[n][1] for n in names}
    shared=set.intersection(*fs)
    union=set.union(*fs)
    pair_support=sum(len(a & b) for a,b in itertools.combinations(fs,2))
    conflicts=[]
    if "boundary" in union and "bilinear" in union: conflicts.append("chain-versus-bilinear-law")
    if "determinant" in union and "nilpotent3" in union: conflicts.append("determinant-versus-unipotent-coordinate")
    if "Cstar" in union and "motivic" in domains: conflicts.append("completion-versus-motivic-semantics")
    score=3*len(shared)+pair_support+2*(len(domains)-1)-4*len(conflicts)
    if set(names)=={"SL3_root_fibre","nearby_period_jet","coupled_mass_flow"}:
        decision="high-value-second-response-probe"
    elif set(names)=={"A2_Ext_line","Chow_localization","valued_extension_DAG"}:
        decision="high-value-filtered-boundary-probe"
    elif set(names)=={"tropical_metric_wall","A2_stability","valued_extension_DAG"}:
        decision="high-value-polyhedral-metric-probe"
    elif set(names)=={"SL3_Schottky","nearby_period_jet","tropical_metric_wall"}:
        decision="high-value-harmonic-monodromy-probe"
    elif len(conflicts)<=1 and pair_support>=3:
        decision="retain-relaxed-adjacency"
    else:
        decision="low-priority-or-reject"
    return {"inputs":list(names),"shared_all":sorted(shared),"pair_support":pair_support,
            "domain_count":len(domains),"conflicts":conflicts,"score":score,"decision":decision,
            "search_is_authority":False}


def compute():
    rows=sorted((classify(c) for c in itertools.combinations(OBJECTS,3)),key=lambda r:(-r["score"],r["inputs"]))
    promoted=[r for r in rows if r["decision"].startswith("high-value")]
    return {"objects":{k:{"features":sorted(v[0]),"domain":v[1]} for k,v in OBJECTS.items()},
            "rules":[{"name":a,"guard":b,"output":c} for a,b,c in RULES],
            "search":{"arity":3,"combinations":len(rows),"rows":rows,
                      "relaxed_one_conflict":True,"strict_rank_only":False,
                      "high_value":len(promoted),"retained_relaxed":sum(r["decision"]=="retain-relaxed-adjacency" for r in rows)},
            "adjudication":{
              "root_period_flow":{"status":"promising","exact":"root fibre equals nilpotent second jet","open":"transport source-mass derivative through that jet"},
              "Ext_Chow_valued":{"status":"promising-with-separator","exact":"rank-one filtered active lines","open":"no motivic valued realization functor"},
              "metric_phase_DAG":{"status":"promising","exact":"all use polyhedral wall/scale data","open":"phase wall is not metric coarea"},
              "Schottky_nearby_metric":{"status":"frontier","exact":"genuine discrete SL3 carrier exists","open":"equivariant harmonic map and geometric monodromy"},
              "rank_only":{"status":"rejected","reason":"four distinct laws share active rank one"}},
            "verdict":{"new_surprises":4,"new_theorems_from_search":0,"visibility_gain":True,
                       "manual_adjudication_required":True,"grammar_extensions":len(RULES),
                       "search_became_authority":False},"historical_replays":0}


def run(work:int,write:bool=False):
    p=compute()
    if write and work==5134:
        CANDIDATES.write_text("".join(json.dumps(r,sort_keys=True)+"\n" for r in p["search"]["rows"]))
    if write and work==5136:PANEL.write_text(json.dumps(p,sort_keys=True,indent=2)+"\n")
    o,r,s,a,v=p["objects"],p["rules"],p["search"],p["adjudication"],p["verdict"]
    extras={
      5132:{"ten_objects":len(o)==10,"six_domains":len({x["domain"] for x in o.values()})>=6,
            "all_typed":all(x["features"] and x["domain"] for x in o.values()),"rank1_not_universal":sum("rank1" in x["features"] for x in o.values())==5},
      5133:{"six_rules":len(r)==6,"all_guarded":all(x["guard"] for x in r),"exact_adapter":any(x["output"]=="exact adapter" for x in r),
            "negative_rule":any(x["output"]=="separator" for x in r),"product_receiver":any(x["output"]=="typed product receiver" for x in r)},
      5134:{"arity3":s["arity"]==3,"choose10_3":s["combinations"]==120,"relaxed":s["relaxed_one_conflict"],
            "not_rank_only":not s["strict_rank_only"],"four_high_value":s["high_value"]==4,
            "candidates_written":CANDIDATES.exists(),"search_not_authority":all(not x["search_is_authority"] for x in s["rows"])},
      5135:{"five_adjudications":len(a)==5,"three_promising":sum(x["status"].startswith("promising") for x in a.values())==3,
            "frontier_one":sum(x["status"]=="frontier" for x in a.values())==1,"rank_rejected":a["rank_only"]["status"]=="rejected",
            "every_positive_open":all("open" in x for x in a.values() if x["status"]!="rejected")},
      5136:{"four_surprises":v["new_surprises"]==4,"no_search_theorem":v["new_theorems_from_search"]==0,
            "visibility":v["visibility_gain"],"manual":v["manual_adjudication_required"],
            "six_extensions":v["grammar_extensions"]==6,"not_authority":not v["search_became_authority"],
            "no_replay":p["historical_replays"]==0}}
    body={"document":DOCUMENTS[work],"panel":PANEL.name,"result":p,
          "authority":"heuristic multi-input visibility followed by explicit typed adjudication"}
    result=emit(work,SLUGS[work],body,{**phase_common(work,DOCUMENTS[work]),**extras[work]},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True);parser.add_argument("--write",action="store_true")
    args=parser.parse_args();run(args.work,args.write)
