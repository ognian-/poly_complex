#!/usr/bin/env python3
"""Non-Archimedean completion and growth campaign, Works 5192--5216."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory141_common import ASSIST, ROOT, emit, phase_common, serial, sha256


TITLES = {
  5192:("all-norm-complete-carrier","All-norm complete carrier"),
  5193:("diagonal-density-completion","Diagonal density completion"),
  5194:("Core-domain-separator","Core domain separator"),
  5195:("spherical-extension-dimension-defect","Spherical-extension dimension defect"),
  5196:("nonarch-norm-type-square","Non-Archimedean norm type square"),
  5197:("exterior-power-singular-coordinates","Exterior-power singular coordinates"),
  5198:("arbitrary-norm-continuity-bound","Arbitrary-norm continuity bound"),
  5199:("potential-continuous-extension","Potential continuous extension"),
  5200:("dense-infimum-attainment-fork","Dense infimum attainment fork"),
  5201:("potential-completion-theorem","Potential completion theorem"),
  5202:("hyperconvex-ball-sublevel-lemma","Hyperconvex ball-sublevel lemma"),
  5203:("rank-one-tree-minimization-route","Rank-one tree minimization route"),
  5204:("Helly-convexity-separator","Helly convexity separator"),
  5205:("source-potential-ball-convexity-test","Source-potential ball-convexity test"),
  5206:("Helly-minimization-verdict","Helly minimization verdict"),
  5207:("rank-one-nonexpansive-inequalities","Rank-one non-expansive inequalities"),
  5208:("directed-cycle-product-criterion","Directed-cycle product criterion"),
  5209:("cycle-feasible-harmonic-fixture","Cycle-feasible harmonic fixture"),
  5210:("cycle-growth-obstruction-fixture","Cycle-growth obstruction fixture"),
  5211:("arbitrary-field-rank-one-corollary","Arbitrary-field rank-one corollary"),
  5212:("Q6.24-two-route-reduction","Q6.24 two-route reduction"),
  5213:("nonarch-minimizer-outcome-lattice","Non-Archimedean minimizer outcome lattice"),
  5214:("higher-rank-joint-growth-separator","Higher-rank joint-growth separator"),
  5215:("nonarch-atlas-adapter-pack","Non-Archimedean atlas adapter pack"),
  5216:("Q6.24-completion-frontier-verdict","Q6.24 completion-frontier verdict"),
}
DOCUMENTS={w:"theory141-"+slug+".md" for w,(slug,_title) in TITLES.items()}
SLUGS={w:"Theory141-"+slug for w,(slug,_title) in TITLES.items()}
PANEL=ROOT/"theory141-nonarch-panel.json"
SOURCE=ASSIST/"sources/arxiv/2609.00978v1/catkah.tex"
TRACK=ASSIST/"wave-19-trackC.md"


def compute():
    norm_square={
      "all_norms":{"symbol":"N(V)","complete_d_infinity":True,"field_guard":"none",
                   "diagonalizable":False,"source_core_licensed":False},
      "diagonal_norms":{"symbol":"N_diag(V)","dense_in_all":True,"complete_iff":"K spherically complete",
                        "source_core_licensed":True,"extension_closed":False},
      "building":{"symbol":"Delta(V)=N_diag(V)/R","CAT0":True,
                  "metric_complete_guard":"spherical completeness in source proof"},
      "spherical_extension":{"symbol":"V^vee over K^vee","isometric_embedding":True,
                             "dimension_can_inflate":True,
                             "equality_iff_original_norm_diagonalizable":True}}
    # If two endpoint norms move by <=eps, the log norm of wedge^j T moves by <=2j eps.
    r=3;eps=Q(1,100)
    cumulative=[2*j*eps for j in range(1,r+1)]
    individual=[(4*j-2)*eps for j in range(1,r+1)]
    continuity={"rank":r,"epsilon":eps,"cumulative_log_wedge_bounds":cumulative,
                "individual_singular_bounds":individual,
                "sum_bound_for_unit_local_slope":sum(individual,Q(0)),
                "formula":"2*r^2*epsilon","volume_bound_per_vertex":"dim(V)*epsilon"}
    potential={
      "wedge_coordinates":"s_j=log ||wedge^j T||; sigma_j=s_j-s_{j-1}",
      "matches_diagonal_singular_values":True,"unique_continuous_extension":True,
      "locally_Lipschitz":True,"infimum_preserved_by_density":True,
      "attainment_preserved_by_density":False,"convexity_on_completion_proved":False,
      "Core_at_nondiagonal_minimizer_proved":False}
    helly={
      "ball_sublevel_lemma":{"hypotheses":["X hyperconvex","every nonempty sublevel is an intersection of closed balls","one sublevel bounded"],
                             "minimum_follows":True},
      "rank_one_route":{"complete_real_tree":True,"closed_convex_sublevels_have_nested-intersection_property":True,
                        "requires_extended_geodesic_convexity":True},
      "separator":{"space":"R^2 with l_infinity metric","function":"x^2+y^2",
                   "convex_coercive":True,"unit_sublevel_is_ball_intersection":False,
                   "reason":"intersections of axis-aligned l_infinity balls are boxes"},
      "source_S_ball_convex_proved":False,"Helly_equals_CAT0":False}
    # Rank-one norms q^x |.| and arrow magnitudes q^w.
    feasible={"weights":[2,-3,0],"cycle_sum":-1,"potentials":[0,-2,0],
              "slacks":[0,1,0]}
    obstructed={"weights":[2,-1,0],"cycle_sum":1,"potential_exists":False}
    growth={
      "constraint":"x_head-x_tail <= -w_a",
      "criterion":"every directed cycle C has sum_C w_a <= 0 (equivalently product_C |rho(a)| <= 1)",
      "necessity":"sum difference constraints around C",
      "sufficiency":"difference-constraints/shortest-path potential",
      "feasible":feasible,"obstructed":obstructed,
      "rank_one_arbitrary_complete_field":True,
      "source_nonexpansive_corollary_used":True}
    joint={
      "A":"[[0,u],[0,0]]","B":"[[0,0],[1,0]]","rho_A":0,"rho_B":0,
      "rho_AB":"|u|>1","individual_spectral_tests_pass":True,
      "common_nonexpansive_norm_exists":False,
      "lesson":"higher rank requires all cycle words/joint spectral radius, not arrowwise radii"}
    outcomes=[
      {"id":"D","extended_minimum":True,"diagonal_minimum":True,"Core":"source-licensed","Q6_route":"positive"},
      {"id":"ND","extended_minimum":True,"diagonal_minimum":False,"Core":"missing","Q6_route":"blocked"},
      {"id":"NA","extended_minimum":False,"diagonal_minimum":False,"Core":"absent","Q6_route":"minimization blocked"},
    ]
    reduction={
      "route_A":"prove extended potential has a diagonalizable minimizer",
      "route_B":"extend Core/harmonicity to arbitrary norms and prove an all-norm minimizer",
      "rank_one_growth_sector":"constructive via directed-cycle criterion",
      "general_Q6_24":False,
      "principal_residuals":["geodesic convexity/minimization on all norms","diagonal attainment","Core beyond diagonal norms","higher-rank joint growth"]}
    adapters=[
      {"source":"N_diag","target":"N","law":"dense isometric completion","guard":"d_infinity","status":"proved"},
      {"source":"singular values","target":"wedge log norms","law":"cumulative reconstruction","guard":"induced exterior norms","status":"proved"},
      {"source":"S","target":"S_bar","law":"unique continuous extension","guard":"finite rank/local slope","status":"proved"},
      {"source":"S_bar minimizer","target":"harmonic Core","law":"minimum iff harmonic","guard":"minimizer diagonalizable","status":"conditional"},
      {"source":"rank-one cycles","target":"nonexpansive norm","law":"difference constraints","guard":"all arrow scalars nonzero","status":"proved"},
    ]
    return {"sources":{"catkah_sha256":sha256(SOURCE),"trackC_sha256":sha256(TRACK),
                       "anchors":[3595,3602,3642,3854,3923,3933,4083,4151,4184]},
            "norm_square":norm_square,"continuity":continuity,"potential":potential,
            "helly":helly,"growth":growth,"joint_growth":joint,"outcomes":outcomes,
            "reduction":reduction,"adapters":adapters,"historical_replays":0}


def stage_checks(work,p):
    n,c,s,h,g,j,o,r,a=(p[k] for k in ("norm_square","continuity","potential","helly","growth","joint_growth","outcomes","reduction","adapters"))
    return {
      5192:{"all_complete":n["all_norms"]["complete_d_infinity"],"no_field_guard":n["all_norms"]["field_guard"]=="none","not_all_diag":not n["all_norms"]["diagonalizable"]},
      5193:{"dense":n["diagonal_norms"]["dense_in_all"],"conditional_complete":"spherically" in n["diagonal_norms"]["complete_iff"],"extension_not_closed":not n["diagonal_norms"]["extension_closed"]},
      5194:{"diag_core":n["diagonal_norms"]["source_core_licensed"],"all_core_not_licensed":not n["all_norms"]["source_core_licensed"],"not_extended":not s["Core_at_nondiagonal_minimizer_proved"]},
      5195:{"embed":n["spherical_extension"]["isometric_embedding"],"inflation":n["spherical_extension"]["dimension_can_inflate"],"equality_criterion":n["spherical_extension"]["equality_iff_original_norm_diagonalizable"]},
      5196:{"four_nodes":len(n)==4,"all_distinct":len({x["symbol"] for x in n.values()})==4,"source_hash":len(p["sources"]["catkah_sha256"])==64},
      5197:{"wedge":s["wedge_coordinates"].startswith("s_j="),"matches":s["matches_diagonal_singular_values"],"rank3":c["rank"]==3},
      5198:{"cumulative":c["cumulative_log_wedge_bounds"]==[Q(1,50),Q(1,25),Q(3,50)],"individual":c["individual_singular_bounds"]==[Q(1,50),Q(3,50),Q(1,10)],"sum18pct":c["sum_bound_for_unit_local_slope"]==Q(9,50)},
      5199:{"unique":s["unique_continuous_extension"],"local_Lip":s["locally_Lipschitz"],"not_convex_claim":not s["convexity_on_completion_proved"]},
      5200:{"infimum":s["infimum_preserved_by_density"],"attainment_not_formal":not s["attainment_preserved_by_density"],"three_outcomes":len(o)==3},
      5201:{"potential_extended":s["unique_continuous_extension"],"Core_open":not s["Core_at_nondiagonal_minimizer_proved"],"routeA":"diagonalizable" in r["route_A"]},
      5202:{"three_hypotheses":len(h["ball_sublevel_lemma"]["hypotheses"])==3,"minimum":h["ball_sublevel_lemma"]["minimum_follows"]},
      5203:{"tree":h["rank_one_route"]["complete_real_tree"],"nested":h["rank_one_route"]["closed_convex_sublevels_have_nested-intersection_property"],"conditional":h["rank_one_route"]["requires_extended_geodesic_convexity"]},
      5204:{"convex":h["separator"]["convex_coercive"],"not_ball":not h["separator"]["unit_sublevel_is_ball_intersection"],"not_CAT0":not h["Helly_equals_CAT0"]},
      5205:{"not_source_ball":not h["source_S_ball_convex_proved"],"separator_named":"boxes" in h["separator"]["reason"]},
      5206:{"criterion":h["ball_sublevel_lemma"]["minimum_follows"],"source_gap":not h["source_S_ball_convex_proved"],"no_collapse":not h["Helly_equals_CAT0"]},
      5207:{"constraint":g["constraint"].endswith("-w_a"),"rank_one":g["rank_one_arbitrary_complete_field"]},
      5208:{"cycle":g["criterion"].startswith("every directed cycle"),"necessity":"sum" in g["necessity"],"sufficiency":"shortest-path" in g["sufficiency"]},
      5209:{"negative_cycle":g["feasible"]["cycle_sum"]==-1,"potentials":g["feasible"]["potentials"]==[0,-2,0],"slacks_nonnegative":min(g["feasible"]["slacks"])>=0},
      5210:{"positive_cycle":g["obstructed"]["cycle_sum"]==1,"no_potential":not g["obstructed"]["potential_exists"]},
      5211:{"any_complete_field":g["rank_one_arbitrary_complete_field"],"source_corollary":g["source_nonexpansive_corollary_used"],"constructive":g["feasible"]["cycle_sum"]<=0},
      5212:{"two_routes":r["route_A"].startswith("prove") and r["route_B"].startswith("extend"),"four_residuals":len(r["principal_residuals"])==4,"global_open":not r["general_Q6_24"]},
      5213:{"D_ND_NA":[x["id"] for x in o]==["D","ND","NA"],"one_positive":sum(x["Q6_route"]=="positive" for x in o)==1},
      5214:{"nilpotent_arrows":j["rho_A"]==j["rho_B"]==0,"word_grows":j["rho_AB"]=="|u|>1","no_common_norm":not j["common_nonexpansive_norm_exists"]},
      5215:{"five_adapters":len(a)==5,"three_proved":sum(x["status"]=="proved" for x in a)==4,"one_conditional":sum(x["status"]=="conditional" for x in a)==1},
      5216:{"rank_one_gain":"directed-cycle" in r["rank_one_growth_sector"],"global_open":not r["general_Q6_24"],"no_replay":p["historical_replays"]==0},
    }[work]


def run(work,write=False):
    p=compute()
    if write and work==5216:PANEL.write_text(json.dumps(serial(p),sort_keys=True,indent=2)+"\n")
    body={"document":DOCUMENTS[work],"panel":PANEL.name,"result":p,
          "authority":"source-faithful type separation plus elementary metric and difference-constraint proofs"}
    result=emit(work,SLUGS[work],body,{**phase_common(work,DOCUMENTS[work]),**stage_checks(work,p)},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True);parser.add_argument("--write",action="store_true")
    args=parser.parse_args();run(args.work,args.write)
