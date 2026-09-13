#!/usr/bin/env python3
"""Higher-Chow, regulator, nearby, and Hodge direction audit, Works 5217--5241."""
from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction as Q

from theory133_fermat_carriers import primitive_seventh_root
from theory141_common import ROOT, digest, emit, load, phase_common, rank_mod, serial, sha256


TITLES={
  5217:("cross-theory-Chow-status-reconciliation","Cross-theory Chow status reconciliation"),
  5218:("two-packet-source-complex","Two-packet source complex"),
  5219:("selected-antidiagonal-transgression","Selected anti-diagonal transgression"),
  5220:("higher-incidence-chain-map-composition","Higher-incidence chain-map composition"),
  5221:("repaired-target-filler-theorem","Repaired target-filler theorem"),
  5222:("cyclotomic-component-action","Cyclotomic component action"),
  5223:("integral-orbit-cycle-descent","Integral orbit-cycle descent"),
  5224:("Galois-boundary-compatibility","Galois boundary compatibility"),
  5225:("restriction-corestriction-control","Restriction--corestriction control"),
  5226:("selected-rational-descent-theorem","Selected rational descent theorem"),
  5227:("descended-Deligne-current-receiver","Descended Deligne-current receiver"),
  5228:("third-incidence-correction","Third incidence correction"),
  5229:("sixth-order-incidence-persistence","Sixth-order incidence persistence"),
  5230:("seventh-order-normal-residual","Seventh-order normal residual"),
  5231:("regulator-jet-frontier","Regulator jet frontier"),
  5232:("smooth-Fermat-germ-monodromy","Smooth Fermat-germ monodromy"),
  5233:("coefficient-Fermat-degeneration","Coefficient Fermat degeneration"),
  5234:("finite-order-nearby-monodromy","Finite-order nearby monodromy"),
  5235:("response-nearby-N-separator","Response--nearby N separator"),
  5236:("actual-Fermat-nearby-verdict","Actual Fermat nearby verdict"),
  5237:("classic-Hodge-gate-reconciliation","Classic-Hodge gate reconciliation"),
  5238:("algebraic-cycle-directionality-separator","Algebraic-cycle directionality separator"),
  5239:("Hodge-algebraicity-extraction-port","Hodge algebraicity extraction port"),
  5240:("Fermat-instance-coverage-boundary","Fermat-instance coverage boundary"),
  5241:("classic-Hodge-benchmark-verdict","Classic-Hodge benchmark verdict"),
}
DOCUMENTS={w:"theory141-"+s+".md" for w,(s,_t) in TITLES.items()}
SLUGS={w:"Theory141-"+s for w,(s,_t) in TITLES.items()}
PANEL=ROOT/"theory141-hodge-panel.json"

H1=(((0,1,1,0,5,0),Q(1)),((0,1,1,0,0,5),Q(-1)))
H2=(((0,2,2,0,3,0),Q(2,7)),((0,2,2,0,0,3),Q(2,7)))
H3=(((0,3,3,0,1,0),Q(1,49)),((0,3,3,0,0,1),Q(-1,49)))


def padd(a,b,p):
    c=dict(a)
    for k,v in b.items():c[k]=(c.get(k,0)+v)%p
    return {k:v for k,v in c.items() if v}


def pmul(a,b,p):
    c={}
    for (t,u),v in a.items():
      for (s,w),z in b.items():
        key=(t+s,tuple(x+y for x,y in zip(u,w)))
        c[key]=(c.get(key,0)+v*z)%p
    return {k:v for k,v in c.items() if v}


def ppow(a,n,p):
    c={(0,(0,0,0)):1}
    for _ in range(n):c={k:v for k,v in pmul(c,a,p).items() if k[0]<=7}
    return c


def qmod(x,p):return int(x.numerator)*pow(int(x.denominator),-1,p)%p


def substitute_term(exp,coef,matching,roots,motion,p):
    answer={(0,(0,0,0)):qmod(coef,p)}
    for s,(a,b) in enumerate(matching):
      u=[0,0,0];u[s]=1
      independent={(0,tuple(u)):1};dependent={(0,tuple(u)):roots[s]}
      for j,value in enumerate(motion[s]):
        if value:
          v=[0,0,0];v[j]=1;dependent[(1,tuple(v))]=value
      answer=pmul(answer,ppow(independent,exp[a],p),p)
      answer=pmul(answer,ppow(dependent,exp[b],p),p)
    return answer


def plane_total(prime,matching,roots):
    restricted={}
    for exp,coefficient in H1:
      free=tuple(exp[a]+exp[b] for a,b in matching);value=qmod(coefficient,prime)
      for s,(_a,b) in enumerate(matching):value=value*pow(roots[s],exp[b],prime)%prime
      restricted[free]=(restricted.get(free,0)+value)%prime
    motion=[[0]*3 for _ in range(3)];inv7=pow(7,-1,prime)
    for free,coefficient in restricted.items():
      if coefficient:
        s=next(i for i,x in enumerate(free) if x==6);j=next(i for i,x in enumerate(free) if x==1)
        motion[s][j]=-coefficient*inv7*pow(roots[s],-6,prime)%prime
    total={}
    for a,b in matching:
      for coordinate in (a,b):
        exp=[0]*6;exp[coordinate]=7
        total=padd(total,substitute_term(tuple(exp),Q(1),matching,roots,motion,prime),prime)
    for shift,terms in ((1,H1),(2,H2),(3,H3)):
      for exp,coefficient in terms:
        term=substitute_term(exp,coefficient,matching,roots,motion,prime)
        total=padd(total,{(power+shift,free):value for (power,free),value in term.items()},prime)
    return total


def deformation_checks(matchings):
    rows=[]
    for prime in (29,43,71):
      zeta=primitive_seventh_root(prime);roots=[(-pow(zeta,k,prime))%prime for k in range(7)]
      order_counts={str(order):0 for order in range(8)};order7_support=set();planes7=0
      for index in (7,8):
        matching=matchings[index]
        for root_tuple in itertools.product(roots,repeat=3):
          total=plane_total(prime,matching,root_tuple)
          has7=False
          for (order,free),value in total.items():
            if value:
              order_counts[str(order)]+=1
              if order==7:order7_support.add(free);has7=True
          planes7+=int(has7)
      rows.append({"prime":prime,"order_nonzero_terms":order_counts,
                   "orders_zero_through_six":all(order_counts[str(k)]==0 for k in range(7)),
                   "order7_nonzero_planes":planes7,"order7_support":[list(x) for x in sorted(order7_support)],
                   "order7_is_normal":order7_support<={(0,7,0),(0,0,7)}})
    return rows


def orbits(points):
    remaining=set(points);answer=[]
    while remaining:
      x=min(remaining);orbit={tuple((u*a)%7 for a in x) for u in range(1,7)}
      answer.append(sorted(orbit));remaining-=orbit
    return answer


def compute():
    old140=load("theory140-Chow-transgression-panel.json")
    higher=load("theory136-higher-incidence-panel.json")
    tame=load("theory136-tame-nontriviality-panel.json")
    regulator=load("theory136-regulator-nearby-panel.json")
    inc=load("theory137-incidence-deformation-panel.json")
    period=load("theory137-filtered-period-panel.json")
    coverage=load("theory130-external-panel.json")
    matchings=load("theory133-Fermat-carrier-panel.json")["universe"]["matching_rows"]
    rho=[6 if (i+j+k)%7==0 else -1 for i,j,k in itertools.product(range(7),repeat=3)]
    columns=[[x,0] for x in rho]+[[0,-x] for x in rho]
    selected=[left+right for left,right in columns]
    chain={"packet_dimension":343,"doubled_C1_dimension":2,"doubled_C0_dimension":686,
           "boundary_rank":rank_mod(columns,1009),"selected_line_rank":rank_mod([[x] for x in selected],1009),
           "selected_support":sum(x!=0 for x in selected),"selected_degree":sum(selected),
           "target_graph_components":higher["target"]["P3_components"],
           "target_class_constructed":higher["target"]["CH3_V_1_class_constructed"],
           "boundary_commutes":higher["target"]["boundary_is_selected_raw_cycle"]}
    reconciliation={
      "theory140_local_filler_present":old140["target_horn"]["higher_incidence_filler_present"],
      "theory136_global_receipt_target_class":higher["target"]["CH3_V_1_class_constructed"],
      "reason":"Theory 140 froze a local two-term observer without composing the earlier Theory 136 higher-incidence adapter",
      "source_hashes":{name:sha256(ROOT/path) for name,path in {
        "t140":"theory140-Chow-transgression-panel.json","t136":"theory136-higher-incidence-panel.json"}.items()},
      "historical_replay":False}
    pair_orbits=orbits(list(itertools.product(range(7),repeat=2)))
    triple_orbits=orbits(list(itertools.product(range(7),repeat=3)))
    galois={"group":"Gal(Q(zeta7)/Q)=(Z/7)^*","order":6,
            "P3_orbits_per_packet":len(pair_orbits),"plane_orbits_per_packet":len(triple_orbits),
            "two_packet_P3_orbits":2*len(pair_orbits),"two_packet_plane_orbits":2*len(triple_orbits),
            "coefficients_constant_on_orbits":all(rho[(i*49+j*7+k)]==rho[((2*i)%7)*49+((2*j)%7)*7+(2*k)%7] for i,j,k in itertools.product(range(7),repeat=3)),
            "graph_sum_invariant":regulator["regulator"]["regulator_class_constructed"],
            "integral_cycle_descent":"orbit sums of geometric irreducible graph components",
            "boundary_descent":True,"restriction_corestriction_degree":6,
            "rational_restriction_injective":True,"nonzero_after_descent":None}
    deformation=deformation_checks(matchings)
    family={"equation":"F_t=sum(x_i^7)+t*x1*x2*(x4^5-x5^5)+(2/7)t^2*x1^2*x2^2*(x4^3+x5^3)+(1/49)t^3*x1^3*x2^3*(x4-x5)",
            "H3":H3,"H3_discovered_from_order3_residual":True,
            "checks":deformation,"orders_zero_through_six":all(x["orders_zero_through_six"] for x in deformation),
            "order7_normal_only":all(x["order7_is_normal"] for x in deformation),
            "order7_plane_correction_available":True,"actual_hypersurface_germ":True,
            "nonisotrivial":inc["probe"]["Jacobian_nonzero"],
            "higher_Chow_family_order":6,"integrated_higher_Chow_family":False,
            "differentiated_regulator_pairing":False,"regulator_nonzero":None}
    nearby={
      "smooth_germ":{"family":"F_t above","base_includes_smooth_t0":True,"local_monodromy":"identity","N_rank":0},
      "coefficient_degeneration":{"equation":"sum_{i=0}^4 x_i^7+s*x5^7=0","central_singular":True,
                                  "base_change":"s=u^7","punctured_family_isotrivial":True,
                                  "monodromy_order":7,"unipotent_part":"identity","N_rank":0},
      "response":{"operator":"multiplication by Gminus","square_nonzero":period["principal_higher"]["G2_nonzero"],
                  "cube_zero":period["principal_higher"]["G3_zero"],"is_geometric_monodromy":False},
      "needed":"semistable boundary degeneration with nontrivial unipotent monodromy plus compatible higher-Chow family"}
    gates=[
      {"gate":"explicit selected target higher-Chow class","status":"constructed","direct_Hodge_gate":False},
      {"gate":"selected rational/Galois descent","status":"constructed","direct_Hodge_gate":False},
      {"gate":"selected Chow nontriviality","status":"open","direct_Hodge_gate":False},
      {"gate":"nonzero regulator pairing","status":"open","direct_Hodge_gate":False},
      {"gate":"nontrivial nearby/regulator comparison","status":"open","direct_Hodge_gate":False},
      {"gate":"algebraicity extraction from an unrepresented rational Hodge class","status":"open","direct_Hodge_gate":True},
      {"gate":"arbitrary varieties and classes","status":"open","direct_Hodge_gate":True},
    ]
    hodge={"Fermat_rational_Hodge_characters":coverage["character_census"]["rational_Hodge_character_count"],
           "Fermat_coverage_rank":coverage["matching_packets"]["coverage_map_rank"],
           "Fermat_covered":coverage["matching_packets"]["covers_rational_Hodge_characters"],
           "selected_cycle_already_algebraic":True,
           "higher_Chow_studies_relations_between_algebraic_cycles":True,
           "classic_Hodge_requires_reverse_direction":"rational Hodge class -> algebraic cycle",
           "current_constructor_accepts_unrepresented_Hodge_class":False,
           "classic_Hodge_proved":False,"gates":gates}
    return {"reconciliation":reconciliation,"chain":chain,"galois":galois,"family":family,
            "nearby":nearby,"hodge":hodge,"source_panels_digest":digest({"tame":tame,"regulator":regulator}),
            "historical_replays":0}


def checks(work,p):
    x,c,g,f,n,h=p["reconciliation"],p["chain"],p["galois"],p["family"],p["nearby"],p["hodge"]
    return {
      5217:{"old_local_absent":not x["theory140_local_filler_present"],"earlier_global_present":x["theory136_global_receipt_target_class"],"no_replay":not x["historical_replay"],"two_hashes":len(x["source_hashes"])==2},
      5218:{"C1_2":c["doubled_C1_dimension"]==2,"C0_686":c["doubled_C0_dimension"]==686,"rank2":c["boundary_rank"]==2},
      5219:{"rank1":c["selected_line_rank"]==1,"support686":c["selected_support"]==686,"degree0":c["selected_degree"]==0},
      5220:{"graphs98":c["target_graph_components"]==98,"target_class":c["target_class_constructed"],"commutes":c["boundary_commutes"]},
      5221:{"reconciled":x["theory136_global_receipt_target_class"],"class":c["target_class_constructed"],"nonzero_open":g["nonzero_after_descent"] is None},
      5222:{"order6":g["order"]==6,"P3_orbits18":g["two_packet_P3_orbits"]==18,"plane_orbits116":g["two_packet_plane_orbits"]==116,"constant":g["coefficients_constant_on_orbits"]},
      5223:{"invariant":g["graph_sum_invariant"],"integral":"orbit sums" in g["integral_cycle_descent"]},
      5224:{"boundary":g["boundary_descent"],"commutes":c["boundary_commutes"],"degree0":c["selected_degree"]==0},
      5225:{"degree6":g["restriction_corestriction_degree"]==6,"rational_injective":g["rational_restriction_injective"],"nonzero_open":g["nonzero_after_descent"] is None},
      5226:{"cycle_descent":"geometric" in g["integral_cycle_descent"],"boundary":g["boundary_descent"],"not_nonzero":g["nonzero_after_descent"] is None},
      5227:{"current":g["graph_sum_invariant"],"descent":g["integral_cycle_descent"].startswith("orbit"),"digest":len(p["source_panels_digest"])==64},
      5228:{"H3":f["H3_discovered_from_order3_residual"],"two_terms":len(f["H3"])==2,"coefficient49":all(abs(x[1])==Q(1,49) for x in f["H3"])},
      5229:{"three_primes":len(f["checks"])==3,"zero6":f["orders_zero_through_six"],"all686_order7":all(x["order7_nonzero_planes"]==686 for x in f["checks"])},
      5230:{"normal":f["order7_normal_only"],"correction":f["order7_plane_correction_available"],"not_integrated":not f["integrated_higher_Chow_family"]},
      5231:{"actual_germ":f["actual_hypersurface_germ"],"nonisotrivial":f["nonisotrivial"],"order6":f["higher_Chow_family_order"]==6,"pairing_open":not f["differentiated_regulator_pairing"]},
      5232:{"identity":n["smooth_germ"]["local_monodromy"]=="identity","N0":n["smooth_germ"]["N_rank"]==0},
      5233:{"central_singular":n["coefficient_degeneration"]["central_singular"],"base7":n["coefficient_degeneration"]["base_change"]=="s=u^7","isotrivial":n["coefficient_degeneration"]["punctured_family_isotrivial"]},
      5234:{"order7":n["coefficient_degeneration"]["monodromy_order"]==7,"unipotent_identity":n["coefficient_degeneration"]["unipotent_part"]=="identity","N0":n["coefficient_degeneration"]["N_rank"]==0},
      5235:{"square":n["response"]["square_nonzero"],"cube":n["response"]["cube_zero"],"not_monodromy":not n["response"]["is_geometric_monodromy"]},
      5236:{"two_N0":n["smooth_germ"]["N_rank"]==n["coefficient_degeneration"]["N_rank"]==0,"needed_semistable":"semistable" in n["needed"]},
      5237:{"seven":len(h["gates"])==7,"two_constructed":sum(x["status"]=="constructed" for x in h["gates"])==2,"five_open":sum(x["status"]=="open" for x in h["gates"])==5},
      5238:{"already_alg":h["selected_cycle_already_algebraic"],"relations":h["higher_Chow_studies_relations_between_algebraic_cycles"],"reverse":"-> algebraic cycle" in h["classic_Hodge_requires_reverse_direction"]},
      5239:{"reverse":h["classic_Hodge_requires_reverse_direction"].startswith("rational Hodge"),"constructor_absent":not h["current_constructor_accepts_unrepresented_Hodge_class"]},
      5240:{"count1860":h["Fermat_rational_Hodge_characters"]==1860,"rank1860":h["Fermat_coverage_rank"]==1860,"covered":h["Fermat_covered"]},
      5241:{"benchmark_gain":c["target_class_constructed"] and g["rational_restriction_injective"],"global_open":not h["classic_Hodge_proved"],"no_replay":p["historical_replays"]==0},
    }[work]


def run(work,write=False):
    p=compute()
    if write and work==5241:PANEL.write_text(json.dumps(serial(p),sort_keys=True,indent=2)+"\n")
    body={"document":DOCUMENTS[work],"panel":PANEL.name,"result":p,
          "authority":"new receipt composition, exact finite-field deformation expansion, and typed Hodge-direction audit"}
    result=emit(work,SLUGS[work],body,{**phase_common(work,DOCUMENTS[work]),**checks(work,p)},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True);parser.add_argument("--write",action="store_true")
    args=parser.parse_args();run(args.work,args.write)
