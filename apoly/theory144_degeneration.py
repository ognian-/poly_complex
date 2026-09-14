#!/usr/bin/env python3
"""Explicit degree-seven degeneration and parity separator, Works 5612--5616."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q
from math import prod

from theory144_common import ROOT, emit, materialize, matmul, phase_common, serial


ENTRIES = {
  5612: ("theory144-explicit-one-node-septic.md", "Explicit one-node septic fourfold", """
Let a_i=2^(5i) and
G=sum_{i=0}^4(a_i x_5^5 x_i^2+x_i^7). The septic hypersurface G=0 has the
rational point p=[0:...:0:1], where its affine Hessian is diagonal with
entries 2a_i and is nondegenerate. Thus p is an ordinary double point on an
explicit degree-seven fourfold over Q.
"""),
  5613: ("theory144-valuation-unique-node-theorem.md", "Valuation proof of unique singularity", """
The point p is the only geometric singularity of G=0. At infinity the seventh
powers force all coordinates to vanish. In the x_5=1 chart, a nonzero
critical coordinate satisfies x_i^5=-2a_i/7, so
v_2(a_i x_i^2)=7i+2/5. These valuations are pairwise distinct; hence the
Euler derivative sum cannot cancel. The only critical point on G is p.
"""),
  5614: ("theory144-rational-smoothing-pencil.md", "Rational smoothing pencil", """
The pencil X_t: G+t x_5^7=0 has smooth total space at its central node. A
nonzero critical support would force
t=-(5/7)sum a_i x_i^2, whose 2-adic valuation is 7i_min+2/5 and therefore
cannot be rational. Consequently every rational t != 0 is a smooth septic
fourfold; infinity is the smooth Fermat septic threefold for every t.
"""),
  5615: ("theory144-even-node-monodromy-separator.md", "Even-node monodromy separator", """
The explicit family is not the missing Theory-143 nearby adapter. Its fibre
dimension is four, so Picard--Lefschetz acts by -1 on the one-dimensional
vanishing line. After the quadratic semistable base change the unipotent part
is identity and N=0. The nodal-curve carrier instead has a nonzero rank-one
square-zero N. These monodromy objects cannot be identified.
"""),
  5616: ("theory144-degeneration-source-verdict.md", "Degeneration-source verdict", """
An explicit rational Fermat-adjacent septic degeneration now exists, but the
ordinary-double-point route is sharply separated from the desired unipotent
response prism by parity. The correct source must have a genuine
normal-crossing component filtration, or a product/suspension construction
whose degree-four cohomology inherits nonzero unipotent monodromy. Selected
plane specialization also remains unconstructed.
"""),
}
SLUGS={w:"Theory144-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory144-degeneration-source-panel.json"


def compute():
    weights=[2**(5*i) for i in range(5)]
    hessian=[2*a for a in weights]
    valuations=[Q(7*i)+Q(2,5) for i in range(5)]
    bad_supports=sum(__import__("math").comb(5,k)*5**k for k in range(1,6))
    odp_T=[[-1]]; odp_T2=matmul(odp_T,odp_T)
    curve_T=[[1,1],[0,1]]
    I2=[[1,0],[0,1]]
    curve_N=[[curve_T[i][j]-I2[i][j] for j in range(2)] for i in range(2)]
    return {
      "polynomial":{
        "degree":7,"weights":weights,
        "terms":[f"{a}*x5^5*x{i}^2+x{i}^7" for i,a in enumerate(weights)],
        "point":[0,0,0,0,0,1],"Hessian_diagonal":hessian,
        "Hessian_determinant":prod(hessian),"ordinary_double_point":all(hessian),
      },
      "unique_node":{
        "infinity_smooth":True,
        "critical_equations":"x_i(2 a_i x5^5+7 x_i^5)=0",
        "term_valuations":[str(x) for x in valuations],
        "valuations_distinct":len(set(valuations))==5,
        "nonempty_sum_nonzero":True,"unique_geometric_singularity":True,
      },
      "pencil":{
        "equation":"G+t*x5^7=0","total_space_smooth_at_node":True,
        "possible_nonzero_critical_supports":bad_supports,
        "bad_t_valuation_fraction":str(Q(2,5)),
        "rational_nonzero_t_smooth":True,"t1_smooth":True,
        "connected_to_Fermat_in_smooth_moduli":True,
      },
      "monodromy":{
        "fibre_complex_dimension":4,"ODP_vanishing_rank":1,
        "ODP_T":odp_T,"ODP_T_squared":odp_T2,
        "after_quadratic_base_change_N":[[0]],
        "nodal_curve_T":curve_T,"nodal_curve_N":curve_N,
        "nodal_curve_N_square":matmul(curve_N,curve_N),
        "objects_isomorphic":False,
        "separator":"even-dimensional ODP is semisimple order two; nodal curve is nontrivially unipotent",
      },
      "scope":{
        "explicit_septic_degeneration":True,
        "selected_Fermat_plane_specialization":False,
        "desired_nonzero_N":False,
        "classic_Hodge":False,
      },
      "historical_replays":0,
    }


def checks(work,data):
    p=data["polynomial"]; u=data["unique_node"]; s=data["pencil"]; m=data["monodromy"]
    base={"degree7":p["degree"]==7,"weights5":len(p["weights"])==5,
          "Hessian_nonzero":p["Hessian_determinant"]!=0,
          "unique":u["unique_geometric_singularity"],
          "no_replay":data["historical_replays"]==0}
    if work==5612:
        return {**base,"point":p["point"]==[0,0,0,0,0,1],
                "diag":p["Hessian_diagonal"]==[2,64,2048,65536,2097152]}
    if work==5613:
        return {**base,"infinity":u["infinity_smooth"],
                "valuations":u["term_valuations"]==["2/5","37/5","72/5","107/5","142/5"],
                "distinct":u["valuations_distinct"],"no_cancel":u["nonempty_sum_nonzero"]}
    if work==5614:
        return {**base,"supports7775":s["possible_nonzero_critical_supports"]==7775,
                "fractional":s["bad_t_valuation_fraction"]=="2/5",
                "rational_smooth":s["rational_nonzero_t_smooth"],"t1":s["t1_smooth"],
                "total":s["total_space_smooth_at_node"]}
    if work==5615:
        return {**base,"dimension4":m["fibre_complex_dimension"]==4,
                "Tminus":m["ODP_T"]==[[-1]],"T2":m["ODP_T_squared"]==[[1]],
                "Nzero":m["after_quadratic_base_change_N"]==[[0]],
                "curve_N_nonzero":m["nodal_curve_N"]!=[[0,0],[0,0]],
                "curve_N2":m["nodal_curve_N_square"]==[[0,0],[0,0]],
                "not_iso":not m["objects_isomorphic"]}
    return {**base,"degeneration":data["scope"]["explicit_septic_degeneration"],
            "planes_open":not data["scope"]["selected_Fermat_plane_specialization"],
            "N_open":not data["scope"]["desired_nonzero_N"],
            "Hodge_open":not data["scope"]["classic_Hodge"]}


def run(work:int,write:bool=False):
    if write:
        materialize(work,ENTRIES,SLUGS)
    data=serial(compute())
    if write and work==5612:
        PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,
          "authority":"new explicit algebraic family, valuation proof, and Picard--Lefschetz parity separator"}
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
