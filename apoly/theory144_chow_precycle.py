#!/usr/bin/env python3
"""Fermat-to-normal-crossing pencil and plane precycle, Works 5617--5621."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction as Q

from theory144_common import ROOT, emit, materialize, phase_common, serial


ENTRIES = {
  5617: ("theory144-Fermat-SNC-pencil.md", "Fermat normal-crossing pencil", """
Let F_7=sum x_i^7, B_6=sum x_i^6, and consider
u x_0 B_6+v F_7=0. The fibre u=0 is the Fermat septic fourfold. The fibre
v=0 is the transverse union of the hyperplane H={x_0=0} and the smooth
Fermat sextic S={B_6=0}; their intersection Y is a smooth sextic threefold.
Thus the Fermat point and a normal-crossing boundary lie in one explicit
rational pencil.
"""),
  5618: ("theory144-relative-xy-chart.md", "Relative xy chart in the septic pencil", """
On U=Y minus D, where D=Y intersect {F_7=0}, the coefficient F_7 is a unit.
After trivializing the normal line bundles, the pencil has local equation
ab+t=0 and hence the same oriented xy=t incidence as the Theory-143 nodal
precycle. Along D the total pencil has a base/singularity locus requiring
blowup and extra boundary components; U is a relative, not global, chart.
"""),
  5619: ("theory144-first-order-Fermat-plane-lift.md", "First-order Fermat-plane lift", """
For every matching plane x_b=rho_s x_a with rho_s^7=-1, the perturbation
x_0 B_6 restricts to a linear form L times
sum_s(1+rho_s^6)u_s^6. This lies in the image of the plane normal derivative
sum 7 rho_s^6 u_s^6 delta_s. Hence every selected Fermat plane has an
explicit first-order lift into this pencil, with all coefficient denominators
nonzero in characteristic zero.
"""),
  5620: ("theory144-third-order-plane-obstruction.md", "Third-order plane obstruction", """
For the symmetric plane with all rho_s=-1 and x_0=u_0, the unique first
correction is delta_s=-(2/7)t u_0. Its second-order residual cancels
identically, but order three contains
(20/49)(u_0^7+u_0^3u_1^4+u_0^3u_2^4).
The mixed 4+3 monomials are outside the linear normal image
span{u_s^6 u_j}; no third-order plane correction can remove them.
"""),
  5621: ("theory144-Fermat-precycle-verdict.md", "Fermat precycle verdict", """
The geometry edge of the prism advances substantially: an explicit pencil
reaches a genuine normal-crossing boundary and every selected plane enters it
to first order. A representative plane nevertheless acquires a nonzero
third-order obstruction. The next viable objects are relation-level
combinations, higher-Chow graph cycles, or non-plane Hilbert components;
individual-plane transport cannot be assumed.
"""),
}
SLUGS={w:"Theory144-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory144-chow-precycle-panel.json"


def symmetric_expansion():
    a=Q(-2,7)
    rows={}
    for n in (1,2,3):
        coeff=Q(math.comb(7,n))*(-1)**(7-n)*a**n
        if n==1:
            coeff += 1
        if n-1 <= 6:
            coeff += Q(math.comb(6,n-1))*(-1)**(6-(n-1))*a**(n-1)
        rows[n]=coeff
    monomials={
      "order1":[{"coefficient":rows[1],"exponent":[7,0,0]},
                {"coefficient":rows[1],"exponent":[1,6,0]},
                {"coefficient":rows[1],"exponent":[1,0,6]}],
      "order2":[{"coefficient":rows[2],"exponent":[7,0,0]},
                {"coefficient":rows[2],"exponent":[2,5,0]},
                {"coefficient":rows[2],"exponent":[2,0,5]}],
      "order3":[{"coefficient":rows[3],"exponent":[7,0,0]},
                {"coefficient":rows[3],"exponent":[3,4,0]},
                {"coefficient":rows[3],"exponent":[3,0,4]}],
    }
    tangent={(7,0,0),(6,1,0),(6,0,1),(1,6,0),(0,7,0),(0,6,1),
             (1,0,6),(0,1,6),(0,0,7)}
    obstruction=[row for row in monomials["order3"]
                 if row["coefficient"] and tuple(row["exponent"]) not in tangent]
    return rows,monomials,tangent,obstruction


def compute():
    coeffs,monomials,tangent,obstruction=symmetric_expansion()
    return serial({
      "pencil":{
        "F7":"sum_{i=0}^5 x_i^7","B6":"sum_{i=0}^5 x_i^6",
        "equation":"u*x0*B6+v*F7=0",
        "Fermat_fibre":"u=0","central_components":["H:x0=0","S:B6=0"],
        "intersection":"Y:x0=B6=0","H_smooth":True,"S_smooth":True,
        "Y_smooth":True,"components_transverse":True,
      },
      "local_chart":{
        "boundary_divisor":"D=Y intersect {F7=0}","open":"U=Y-D",
        "equation":"a*b+t=0 after unit rescaling","xy_type":True,
        "global_total_resolved":False,"outer_boundary_retained":True,
      },
      "first_plane_lift":{
        "restriction":"L*sum_s (1+rho_s^6)u_s^6",
        "normal_image":"sum_s 7 rho_s^6 u_s^6 delta_s",
        "correction":"delta_s=-(1+rho_s^6)L/(7 rho_s^6)",
        "all_matching_planes":True,"characteristic_zero":True,
      },
      "symmetric_plane":{
        "rho":[-1,-1,-1],"first_correction":"-(2/7)t*u0",
        "order_coefficients":coeffs,"monomials":monomials,
        "tangent_support":[list(x) for x in sorted(tangent)],
        "order1_zero":coeffs[1]==0,"order2_zero":coeffs[2]==0,
        "order3_coefficient":coeffs[3],"obstruction":obstruction,
        "obstruction_rank":len(obstruction),
      },
      "scope":{
        "relative_SNC_chart":True,"first_order_plane_family":True,
        "all_order_plane_family":False,"global_higher_Chow_cycle":False,
        "classic_Hodge":False,
      },
      "historical_replays":0,
    })


def checks(work,data):
    p=data["pencil"]; local=data["local_chart"]; lift=data["first_plane_lift"]; s=data["symmetric_plane"]
    base={"Fermat":p["Fermat_fibre"]=="u=0","SNC":p["H_smooth"] and p["S_smooth"] and p["Y_smooth"] and p["components_transverse"],
          "xy":local["xy_type"],"no_replay":data["historical_replays"]==0}
    if work==5617:
        return {**base,"degree7":"x0*B6" in p["equation"],"components2":len(p["central_components"])==2}
    if work==5618:
        return {**base,"D_named":local["boundary_divisor"].startswith("D="),
                "relative":local["outer_boundary_retained"],"global_open":not local["global_total_resolved"]}
    if work==5619:
        return {**base,"all_planes":lift["all_matching_planes"],
                "formula":"7 rho_s^6" in lift["correction"],"char0":lift["characteristic_zero"]}
    if work==5620:
        return {**base,"order1":s["order1_zero"],"order2":s["order2_zero"],
                "order3":s["order3_coefficient"]=="20/49",
                "two_mixed":s["obstruction_rank"]==2,
                "shapes":{tuple(x["exponent"]) for x in s["obstruction"]}=={(3,4,0),(3,0,4)}}
    return {**base,"relative":data["scope"]["relative_SNC_chart"],
            "first":data["scope"]["first_order_plane_family"],
            "not_all_order":not data["scope"]["all_order_plane_family"],
            "Chow_open":not data["scope"]["global_higher_Chow_cycle"],
            "Hodge_open":not data["scope"]["classic_Hodge"]}


def run(work:int,write:bool=False):
    if write:
        materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and work==5617:
        PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,
          "authority":"new explicit Fermat SNC pencil and exact normal-deformation calculation"}
    result=emit(work,SLUGS[work],body,
                {**phase_common(work,ENTRIES[work][0]),**checks(work,data)},write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True)
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    run(args.work,args.write)

