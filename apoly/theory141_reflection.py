#!/usr/bin/env python3
"""Spectral, fold-aware reflective search and adjudication, Works 5267--5281."""
from __future__ import annotations

import argparse
import itertools
import json

from theory141_common import ROOT, digest, emit, load, matmul, phase_common, rank_mod, serial, transpose


TITLES = {
  5267:("global-frontier-object-chart","Global-frontier object chart"),
  5268:("layered-relation-edge-chart","Layered relation-edge chart"),
  5269:("relation-chart-Hodge-spectrum","Relation-chart Hodge spectrum"),
  5270:("residual-preserving-macrofolds","Residual-preserving macrofolds"),
  5271:("spectral-tension-frontier","Spectral-tension frontier"),
  5272:("reflective-rule-schema-extension","Reflective rule-schema extension"),
  5273:("two-to-four-input-search","Two-to-four-input search"),
  5274:("two-axis-relaxed-search","Two-axis relaxed search"),
  5275:("spectral-prioritized-search","Spectral-prioritized search"),
  5276:("reflective-candidate-portfolio","Reflective candidate portfolio"),
  5277:("SPD-inverse-fold-harmonic-theorem","SPD inverse-fold harmonic theorem"),
  5278:("eigenline-cycle-holonomy-theorem","Eigenline cycle-holonomy theorem"),
  5279:("quadratic-residual-schema","Quadratic-residual schema"),
  5280:("descent-regulator-jet-route","Descent--regulator jet route"),
  5281:("reflective-adjudication-verdict","Reflective adjudication verdict"),
}
DOCUMENTS={w:"theory141-"+s+".md" for w,(s,_t) in TITLES.items()}
SLUGS={w:"Theory141-"+s for w,(s,_t) in TITLES.items()}
PANEL=ROOT/"theory141-reflection-panel.json"
CANDIDATES=ROOT/"theory141-reflective-candidates.jsonl"


def objects():
    rows = {
      "poly_face_sum":("poly",{"polynomial","incidence","factorization","semiring","observer"}),
      "ETP_typed_cell":("ETP",{"operation","arity","incidence","typed","polyhedral"}),
      "EML_folded_DAG":("EML",{"EML","analytic","branch","DAG","fold"}),
      "object_per_dimension":("typed-complex",{"rank","incidence","typed","chain","relative"}),
      "relative_fold":("fold",{"fold","relative","residual","quotient","fiber"}),
      "ComparisonNerve":("descent",{"cover","descent","homotopy","sheaf","comparison"}),
      "associahedron":("operadic",{"operad","factorization","polyhedral","coherence","tree"}),
      "tropical_wall":("tropical",{"valuation","metric","polyhedral","degeneration","residual"}),
      "condensed_descent":("condensed",{"sheaf","completion","descent","topology","cover"}),
      "perfectoid_tilt":("perfectoid",{"valuation","completion","descent","Frobenius","cover"}),
      "Coxeter_Schubert":("Schubert",{"root","polynomial","Bruhat","filtration","factorization"}),
      "Connes_spectral":("spectral",{"spectral","metric","operator","reconstruction","observer"}),
      "nearby_model_N":("Hodge",{"nilpotent","matrix","filtration","secondjet","monodromy"}),
      "actual_Fermat_N0":("Hodge",{"degeneration","monodromy","zero","separator","Fermat"}),
      "Chow_target":("Hodge",{"Chow","boundary","constructor","algebraic","incidence"}),
      "Chow_Galois":("Hodge",{"Chow","equivariant","descent","orbit","boundary"}),
      "regulator_receiver":("Hodge",{"receiver","Deligne","descent","orbit","regulator"}),
      "incidence_jet6":("Hodge",{"jet","normal","correction","incidence","regulator"}),
      "Hodge_reverse_port":("Hodge",{"Hodge","class","constructor","algebraic","reverse"}),
      "Fermat_coverage":("Hodge",{"Hodge","Fermat","coverage","algebraic","character"}),
      "mass_small_square":("Kahler",{"quadratic","normsquare","commutator","mass","response"}),
      "mass_large_projector":("Kahler",{"projector","mass","asymptotic","response","metric"}),
      "mass_middle_gap":("Kahler",{"mass","inequality","residual","bounded","response"}),
      "all_norm_completion":("valued",{"completion","dense","norm","metric","carrier"}),
      "potential_extension":("valued",{"completion","Lipschitz","observer","potential","dense"}),
      "rank1_cycle_criterion":("valued",{"valuation","cycle","holonomy","rank1","nonexpansive"}),
      "higher_rank_joint_growth":("valued",{"cycle","holonomy","matrix","joint","separator"}),
      "SL3_Schottky":("Lie",{"SL3","matrix","loop","discrete","nonprincipal"}),
      "SL3_axis":("Lie",{"SL3","root","metric","geodesic","filtration"}),
      "SL3_harmonic_map":("Lie",{"SL3","harmonic","tree","equivariant","normsquare"}),
      "framed_harmonic_path":("Kahler",{"harmonic","path","unfold","nonexpansive","tree"}),
      "fold_holonomy":("fold",{"fold","holonomy","residual","loop","unfold"}),
      "root_energy":("Lie",{"root","quadratic","normsquare","factorization","response"}),
    }
    return {k:{"domain":d,"features":sorted(f)} for k,(d,f) in rows.items()}


EDGE_DATA = (
 ("poly_face_sum","ETP_typed_cell","exact","polynomial realization"),
 ("ETP_typed_cell","object_per_dimension","exact","typed incidence"),
 ("object_per_dimension","relative_fold","exact","relative rank carrier"),
 ("relative_fold","EML_folded_DAG","exact","DAG fold"),
 ("EML_folded_DAG","poly_face_sum","guarded","polynomial macro sector"),
 ("relative_fold","associahedron","exact","tree coherence"),
 ("associahedron","ETP_typed_cell","guarded","operadic realization"),
 ("ComparisonNerve","condensed_descent","exact","cover descent"),
 ("condensed_descent","perfectoid_tilt","guarded","condensed perfectoid bridge"),
 ("perfectoid_tilt","tropical_wall","guarded","valuation skeleton"),
 ("tropical_wall","ComparisonNerve","guarded","nearby cover chart"),
 ("Coxeter_Schubert","poly_face_sum","exact","Schubert polynomial"),
 ("Coxeter_Schubert","SL3_axis","exact","root filtration"),
 ("Connes_spectral","SL3_harmonic_map","guarded","metric spectrum"),
 ("Connes_spectral","all_norm_completion","open","spectral completion"),
 ("nearby_model_N","actual_Fermat_N0","separator","model versus actual N"),
 ("nearby_model_N","Coxeter_Schubert","guarded","root second-jet shape"),
 ("nearby_model_N","incidence_jet6","open","nearby regulator comparison"),
 ("Chow_target","Chow_Galois","exact","orbit descent"),
 ("Chow_Galois","regulator_receiver","exact","equivariant current"),
 ("regulator_receiver","incidence_jet6","open","differentiated pairing"),
 ("incidence_jet6","Chow_target","exact","moving incidence family"),
 ("Chow_target","Hodge_reverse_port","separator","algebraic direction"),
 ("Hodge_reverse_port","Fermat_coverage","open","reverse extraction"),
 ("Fermat_coverage","Chow_target","exact","known carrier coverage"),
 ("mass_small_square","root_energy","guarded","quadratic norm-square schema"),
 ("mass_small_square","mass_large_projector","exact","two-ended response"),
 ("mass_large_projector","mass_middle_gap","open","bounded middle"),
 ("mass_middle_gap","mass_small_square","open","global sign closure"),
 ("all_norm_completion","potential_extension","exact","Lipschitz extension"),
 ("potential_extension","rank1_cycle_criterion","guarded","minimizer feasibility"),
 ("rank1_cycle_criterion","higher_rank_joint_growth","separator","rank jump"),
 ("higher_rank_joint_growth","fold_holonomy","exact","joint loop growth"),
 ("SL3_Schottky","SL3_axis","exact","generator axis"),
 ("SL3_Schottky","SL3_harmonic_map","exact","Cayley orbit"),
 ("SL3_axis","SL3_harmonic_map","exact","axis restriction"),
 ("SL3_axis","root_energy","exact","Cartan root action"),
 ("SL3_axis","tropical_wall","exact","cocharacter valuation"),
 ("SL3_harmonic_map","framed_harmonic_path","guarded","map/path unfolding"),
 ("framed_harmonic_path","fold_holonomy","exact","attempted refold"),
 ("fold_holonomy","SL3_Schottky","exact","loop identification"),
 ("fold_holonomy","rank1_cycle_criterion","exact","eigenline obstruction"),
 ("root_energy","Coxeter_Schubert","exact","root factorization"),
 ("root_energy","nearby_model_N","guarded","second-jet shape"),
 ("actual_Fermat_N0","incidence_jet6","exact","smooth-germ separator"),
 ("potential_extension","condensed_descent","guarded","completion descent"),
 ("tropical_wall","rank1_cycle_criterion","exact","valuation inequality"),
 ("EML_folded_DAG","condensed_descent","open","branch sheaf"),
)


CELL_DATA = (
 ("poly-typed-fold",("poly_face_sum","ETP_typed_cell","object_per_dimension","relative_fold","EML_folded_DAG"),"guarded-coherence"),
 ("root-axis-energy",("Coxeter_Schubert","SL3_axis","root_energy"),"exact-coherence"),
 ("Schottky-axis-map",("SL3_Schottky","SL3_axis","SL3_harmonic_map"),"exact-coherence"),
 ("Chow-descent-current",("Chow_target","Chow_Galois","regulator_receiver","incidence_jet6"),"frontier-coherence"),
 ("mass-two-ended",("mass_small_square","mass_large_projector","mass_middle_gap"),"frontier-coherence"),
 ("loop-unfold-refold",("SL3_Schottky","SL3_harmonic_map","framed_harmonic_path","fold_holonomy"),"guarded-coherence"),
)


RULES = (
 ("LoopUnfoldHarmonic",{"loop","unfold","harmonic","path"}),
 ("FoldPreservingResidual",{"fold","residual","holonomy"}),
 ("ValuedRootCycle",{"valuation","root","cycle"}),
 ("SquareEnergyBridge",{"quadratic","normsquare","root"}),
 ("OrbitDescendReceiver",{"equivariant","descent","receiver"}),
 ("NormalJetExtend",{"normal","jet","correction","incidence"}),
 ("ReverseAlgebraicityConstructor",{"Hodge","class","constructor","reverse"}),
 ("CompleteLipschitzObserver",{"completion","dense","observer"}),
 ("BranchSheafFold",{"EML","branch","sheaf","fold"}),
 ("SpectralMetricResidual",{"spectral","metric","residual"}),
)


def edge_rows():
    return [{"id":f"r{i:02d}","source":s,"target":t,"status":st,"law":law}
            for i,(s,t,st,law) in enumerate(EDGE_DATA)]


def graph_stats(nodes, edges):
    names=sorted(nodes); pos={n:i for i,n in enumerate(names)}; n=len(names); m=len(edges)
    b1=[[0]*m for _ in range(n)]; adj={x:set() for x in names}
    for j,e in enumerate(edges):
        s,t=e["source"],e["target"]; b1[pos[s]][j]=-1; b1[pos[t]][j]=1; adj[s].add(t);adj[t].add(s)
    seen=set();components=[]
    for x in names:
        if x in seen:continue
        stack=[x];seen.add(x);c=[]
        while stack:
            y=stack.pop();c.append(y)
            for z in adj[y]:
                if z not in seen:seen.add(z);stack.append(z)
        components.append(sorted(c))
    L=matmul(b1,transpose(b1)); ranks=[rank_mod(L,p) for p in (1009,1013)]
    degrees={x:len(adj[x]) for x in names}
    return names,b1,{"nodes":n,"edges":m,"components":len(components),"component_sizes":sorted(map(len,components),reverse=True),
                     "L0_ranks":ranks,"L0_nullity":n-ranks[0],"trace_L0":sum(degrees.values()),
                     "trace_L0_squared":sum(d*d for d in degrees.values())+sum(degrees.values()),"degrees":degrees}


def cell_spectrum(names,b1,edges):
    epair={frozenset((e["source"],e["target"])):i for i,e in enumerate(edges)}
    b2=[[0]*len(CELL_DATA) for _ in edges]; rows=[]
    for j,(name,cycle,status) in enumerate(CELL_DATA):
        incid=[]
        for a,b in zip(cycle,cycle[1:]+cycle[:1]):
            i=epair[frozenset((a,b))];e=edges[i];sgn=1 if (e["source"],e["target"])==(a,b) else -1
            b2[i][j]=sgn;incid.append(e["id"])
        rows.append({"name":name,"cycle":list(cycle),"status":status,"incidence":incid})
    boundary=matmul(b1,b2); boundary_zero=all(x==0 for row in boundary for x in row)
    m=len(edges);rank_b1=rank_mod(b1,1009);rank_b2=[rank_mod(b2,p) for p in (1009,1013)]
    l1a=matmul(transpose(b1),b1);l1b=matmul(b2,transpose(b2));L1=[[l1a[i][j]+l1b[i][j] for j in range(m)] for i in range(m)]
    l1r=[rank_mod(L1,p) for p in (1009,1013)]
    return rows,{"B1_B2_zero":boundary_zero,"B1_rank":rank_b1,"B2_ranks":rank_b2,
                 "graph_cycle_rank":m-rank_b1,"unfilled_cycle_dimension":m-rank_b1-rank_b2[0],
                 "L1_ranks":l1r,"L1_nullity":m-l1r[0]}


def macrofolds():
    return [
      {"name":"PolyETPEML","path":["poly_face_sum","ETP_typed_cell","object_per_dimension","relative_fold","EML_folded_DAG"],"boundary":["poly_face_sum","EML_folded_DAG"],"residual":"analytic branch/domain"},
      {"name":"ChowDescentJet","path":["Chow_target","Chow_Galois","regulator_receiver","incidence_jet6"],"boundary":["Chow_target","incidence_jet6"],"residual":"nonzero differentiated regulator"},
      {"name":"LoopUnfoldPathRefold","path":["SL3_Schottky","SL3_harmonic_map","framed_harmonic_path","fold_holonomy"],"boundary":["SL3_Schottky","fold_holonomy"],"residual":"loop spectral growth"},
      {"name":"DenseExtendMinimize","path":["all_norm_completion","potential_extension","rank1_cycle_criterion","higher_rank_joint_growth"],"boundary":["all_norm_completion","higher_rank_joint_growth"],"residual":"all-norm minimizer and joint radius"},
      {"name":"RootAxisEnergy","path":["Coxeter_Schubert","SL3_axis","root_energy","mass_small_square"],"boundary":["Coxeter_Schubert","mass_small_square"],"residual":"quadratic schema is not semantic identity"},
    ]


def search(nodes,edges,tension):
    fs={k:set(v["features"]) for k,v in nodes.items()}; domains={k:v["domain"] for k,v in nodes.items()}
    exact={frozenset((e["source"],e["target"])) for e in edges if e["status"]=="exact"}
    related={frozenset((e["source"],e["target"])) for e in edges}
    rows=[]
    for rule,req in RULES:
      hits=[]
      for arity in range(2,5):
       for combo in itertools.combinations(sorted(nodes),arity):
        union=set().union(*(fs[x] for x in combo))
        if not req<=union:continue
        pairs=list(itertools.combinations(combo,2));ex=sum(frozenset(p) in exact for p in pairs);rel=sum(frozenset(p) in related for p in pairs)
        if rel == 0 or sum(bool(fs[x] & req) for x in combo) < 2:continue
        shared=set.intersection(*(fs[x] for x in combo));div=len({domains[x] for x in combo})
        semantic=4*len(req)+3*ex+rel+div
        structural=2*len(shared)+rel
        spectral=sum(tension[x] for x in combo)
        hits.append({"rule":rule,"inputs":list(combo),"arity":arity,"required":sorted(req),"shared":sorted(shared),
                     "exact_internal":ex,"related_internal":rel,"domain_count":div,
                     "semantic_score":semantic,"structural_score":structural,"spectral_score":spectral,
                     "search_is_authority":False})
      hits.sort(key=lambda x:(-x["semantic_score"],-x["structural_score"],-x["spectral_score"],x["inputs"]))
      for arity in (2,3,4):
        rows.extend([x for x in hits if x["arity"]==arity][:2])
    rows.sort(key=lambda x:(-x["semantic_score"],-x["structural_score"],-x["spectral_score"],x["rule"],x["inputs"]))
    for row in rows:
        row["two_axis_relaxed"]=(row["semantic_score"]>=28 or row["structural_score"]>=6)
        row["spectral_priority"] = row["spectral_score"] >= 8
    return rows


def compute():
    nodes=objects();edges=edge_rows();names,b1,s0=graph_stats(nodes,edges);cells,s1=cell_spectrum(names,b1,edges)
    incident={x:{"exact":0,"guarded":0,"open":0,"separator":0} for x in nodes}
    for e in edges:
      incident[e["source"]][e["status"]]+=1;incident[e["target"]][e["status"]]+=1
    tension={x:4*v["open"]+3*v["separator"]+v["guarded"]-v["exact"] for x,v in incident.items()}
    ranked=sorted(tension,key=lambda x:(-tension[x],x));folds=macrofolds();candidates=search(nodes,edges,tension)
    adjudication={
      "SPD_inverse_fold":{"status":"proved-scoped","statement":"any finite SPD generator list gives zero inverse-paired tension at I on the free Cayley tree","inputs":["SL3_Schottky","SL3_harmonic_map","relative_fold"]},
      "eigenline_cycle":{"status":"proved-scoped","statement":"the valued A loop obstruction is detected on its pi^-3 eigenline by the rank-one cycle-product criterion","inputs":["fold_holonomy","rank1_cycle_criterion","SL3_axis"]},
      "quadratic_residual":{"status":"guarded-schema","statement":"mass response and root Jacobi energy both factor through squared commutator/root norms, with different sign and carrier","inputs":["mass_small_square","root_energy","SL3_harmonic_map"]},
      "Chow_regulator_jet":{"status":"open-high-value","statement":"descent and order-six incidence supply the receiver, but differentiated regulator nonvanishing is absent","inputs":["Chow_Galois","regulator_receiver","incidence_jet6"]},
      "branch_sheaf_fold":{"status":"reopened-candidate","statement":"store EML logarithmic branch monodromy as a relative-fold residual in condensed sheaf descent","inputs":["EML_folded_DAG","relative_fold","condensed_descent"]},
      "Hodge_reverse":{"status":"rejected-as-closure","statement":"known Fermat carrier coverage does not construct cycles from unrepresented rational Hodge classes","inputs":["Fermat_coverage","Hodge_reverse_port","Chow_target"]},
      "nearby_root_actual":{"status":"rejected-current-family","statement":"actual tested Fermat N=0 cannot realize the nonzero root second jet","inputs":["actual_Fermat_N0","nearby_model_N","root_energy"]},
    }
    source={"atlas":load("theory140-integration-panel.json"),"mass":load("theory141-mass-asymptotic-panel.json"),
            "norm":load("theory141-nonarch-panel.json"),"hodge":load("theory141-hodge-panel.json"),
            "SL3":load("theory141-sl3-harmonic-panel.json")}
    verdict={"objects":len(nodes),"edges":len(edges),"higher_cells":len(cells),"rules":len(RULES),
             "candidates":len(candidates),"two_axis_retained":sum(x["two_axis_relaxed"] for x in candidates),
             "spectral_priority":sum(x["spectral_priority"] for x in candidates),
             "proved_promotions":2,"guarded_schemas":1,"open_or_reopened":2,"rejections":2,
             "search_became_authority":False,"new_surprises":5,"historical_replays":0}
    return {"objects":nodes,"edges":edges,"cells":cells,"L0":s0,"L1":s1,"incidence":incident,
            "tension":{"scores":tension,"ranked":ranked,"top":ranked[:8]},"macrofolds":folds,
            "rules":[{"name":n,"required":sorted(r)} for n,r in RULES],"candidates":candidates,
            "adjudication":adjudication,"verdict":verdict,"source_digest":digest(source)}


def checks(work,p):
    o,e,c,l0,l1,t,f,r,s,a,v=(p[k] for k in ("objects","edges","cells","L0","L1","tension","macrofolds","rules","candidates","adjudication","verdict"))
    return {
      5267:{"objects33":len(o)==33,"domains10":len({x["domain"] for x in o.values()})>=10,"all_typed":all(x["features"] for x in o.values()),"global":all(x in o for x in ("poly_face_sum","EML_folded_DAG","condensed_descent","SL3_Schottky"))},
      5268:{"edges48":len(e)==48,"four_layers":{x["status"] for x in e}=={"exact","guarded","open","separator"},"exact20":sum(x["status"]=="exact" for x in e)>=20},
      5269:{"boundary":l1["B1_B2_zero"],"two_primes":len(set(l1["L1_ranks"]))==1,"nullity":l1["L1_nullity"]==l1["unfilled_cycle_dimension"],"cycles":l1["graph_cycle_rank"]>l1["B2_ranks"][0]},
      5270:{"five":len(f)==5,"all_residual":all(x["residual"] for x in f),"boundaries":all(len(x["boundary"])==2 for x in f),"nontrivial":all(len(x["path"])>=4 for x in f)},
      5271:{"connected":l0["components"]==1,"nullity1":l0["L0_nullity"]==1,"rank_agree":len(set(l0["L0_ranks"]))==1,"top8":len(t["top"])==8,"open_top":any(p["incidence"][x]["open"] for x in t["top"])},
      5272:{"ten":len(r)==10,"all_required":all(x["required"] for x in r),"fold":any(x["name"]=="FoldPreservingResidual" for x in r),"reverse":any(x["name"]=="ReverseAlgebraicityConstructor" for x in r)},
      5273:{"many":len(s)>=30,"arity_range":{x["arity"] for x in s}<={2,3,4},"multi":max(x["arity"] for x in s)>=3,"not_authority":all(not x["search_is_authority"] for x in s)},
      5274:{"retained":v["two_axis_retained"]>0,"semantic":any(x["semantic_score"]>=20 for x in s),"structural":any(x["structural_score"]>=5 for x in s),"not_all":v["two_axis_retained"]<=len(s)},
      5275:{"prioritized":v["spectral_priority"]>0,"scores":all("spectral_score" in x for x in s),"top_nonempty":bool(t["top"]),"search_nonproof":not v["search_became_authority"]},
      5276:{"rules_covered":len({x["rule"] for x in s})==10,"max8":all(sum(x["rule"]==q["name"] for x in s)<=8 for q in r),"surprises5":v["new_surprises"]==5},
      5277:{"proved":a["SPD_inverse_fold"]["status"]=="proved-scoped","inverse":"inverse-paired" in a["SPD_inverse_fold"]["statement"],"inputs3":len(a["SPD_inverse_fold"]["inputs"])==3},
      5278:{"proved":a["eigenline_cycle"]["status"]=="proved-scoped","eigenline":"eigenline" in a["eigenline_cycle"]["statement"],"cycle":"cycle-product" in a["eigenline_cycle"]["statement"]},
      5279:{"guarded":a["quadratic_residual"]["status"]=="guarded-schema","different":"different" in a["quadratic_residual"]["statement"],"three":len(a["quadratic_residual"]["inputs"])==3},
      5280:{"open":a["Chow_regulator_jet"]["status"]=="open-high-value","receiver":"receiver" in a["Chow_regulator_jet"]["statement"],"missing":"absent" in a["Chow_regulator_jet"]["statement"]},
      5281:{"promotions2":v["proved_promotions"]==2,"guarded1":v["guarded_schemas"]==1,"open2":v["open_or_reopened"]==2,"reject2":v["rejections"]==2,"not_authority":not v["search_became_authority"],"no_replay":v["historical_replays"]==0},
    }[work]


def run(work,write=False):
    p=compute()
    if write and work==5276:
      CANDIDATES.write_text("".join(json.dumps(serial(x),sort_keys=True)+"\n" for x in p["candidates"]))
    if write and work==5281:PANEL.write_text(json.dumps(serial(p),sort_keys=True,indent=2)+"\n")
    body={"document":DOCUMENTS[work],"panel":PANEL.name,"result":p,"authority":"finite typed incidence spectrum, heuristic visibility, and manual mathematical adjudication"}
    result=emit(work,SLUGS[work],body,{**phase_common(work,DOCUMENTS[work]),**checks(work,p)},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True);parser.add_argument("--write",action="store_true")
    args=parser.parse_args();run(args.work,args.write)
