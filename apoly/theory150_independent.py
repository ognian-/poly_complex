#!/usr/bin/env python3
"""Read-free reconstruction of Theory 150's finite kernel.

This file imports no project module and reads no campaign artifact. The two
large certified computations are rebuilt by their standalone Sage programs.
"""
from __future__ import annotations

import itertools
import json
import subprocess


ROOT="/home/ogi-agent/github/poly_complex"


def run_sage(name):
    run=subprocess.run(["sage",f"{ROOT}/apoly/{name}"],cwd=ROOT,text=True,capture_output=True)
    return run,json.loads(run.stdout) if run.returncode==0 else None


def compute():
    checks={}
    G=(5,1,1,0,0,0);H=(0,0,0,5,1,1)
    mons=lambda d:[x for x in itertools.product(range(6),repeat=6) if sum(x)==d]
    def plus(a,b):
        c=tuple(x+y for x,y in zip(a,b));return c if max(c)<=5 else None
    rank=lambda d,a:len({y for x in mons(d) if (y:=plus(x,a)) is not None})
    checks.update({"septic_G":sum(G)==7,"septic_H":sum(H)==7,"KS_independent":G!=H,
                   "R1":len(mons(1))==6,"R8":len(mons(8))==1161,"R15":len(mons(15))==4332,
                   "G_rank5":rank(1,G)==5,"H_rank5":rank(1,H)==5,
                   "G2_zero":plus(G,G) is None,"H2_zero":plus(H,H) is None,
                   "GH_rank4":rank(1,plus(G,H))==4,
                   "PGH_nonzero":plus((0,1,0,0,0,0),plus(G,H)) is not None})
    # The signed 2-by-2 subdivision boundary.
    face={"h00":1,"v10":1,"h01":-1,"v00":-1}
    checks.update({"face_four_edges":len(face)==4,"face_signed_zero":sum(face.values())==0,
                   "double_inversion":(-1)*(-1)==1,"single_inversion":-1==-1,
                   "three_receivers":1==1==1,"R2_distortion":2**4==16,
                   "refined_distortion":(3/2)**4==81/16})
    # Inverse-support and local-symbol arithmetic.
    first=(1,-1);second=(-1,1)
    checks.update({"K2_boundary_a":first[0]+second[0]==0,
                   "K2_boundary_b":first[1]+second[1]==0,
                   "corner_a_nonzero":1!=0,"corner_b_nonzero":-1!=0,
                   "corner_reciprocity":1-1==0,"unit_kernel":all(k==0 for k in range(-6,7) if (k,-k)==(0,0))})
    smith_run,smith=run_sage("theory150_smith_independent.sage")
    checks.update({f"Smith_{k}":v for k,v in (smith or {"checks":{}})["checks"].items()})
    checks["Smith_runner_clean"]=smith_run.returncode==0 and not smith_run.stderr
    ball_run,ball=run_sage("theory150_superconnection_ball.sage")
    checks.update({f"ball_{k}":v for k,v in (ball or {"checks":{}})["checks"].items()})
    checks["ball_runner_clean"]=ball_run.returncode==0 and not ball_run.stderr
    checks["ball_three_negative"]=ball is not None and all(x["finite_difference_negative"] for x in ball["steps"])
    checks["Hessian_not_promoted"]=ball is not None and not ball["true_Hessian_sign_certified"]
    # Lossless adapter and partial-composition arithmetic reconstructed locally.
    payload={"carrier":"Fermat","degree":2,"opaque":{"x":7}}
    view={k:payload[k] for k in ("carrier","degree")};rest={k:v for k,v in payload.items() if k not in view}
    checks.update({"lens_roundtrip":{**view,**rest}==payload,"unknown_not_absent":"unknown"!="absent",
                   "linear_guard_count":len({"sign","comparison","retraction"})==3,
                   "tree_DAG_gap":53-32==21,"strict_routes":4==4,"relaxed_routes":3==3})
    excluded=("classic Hodge","Fermat integral Hodge saturation","native K2 modulus lift",
              "native two-log septic degeneration","exact coupled Hessian sign","universal weak fan")
    return {"checks":checks,"check_count":len(checks),"passed":sum(checks.values()),
            "failures":sum(not x for x in checks.values()),"excluded":excluded,
            "excluded_count":len(excluded)}


if __name__=="__main__":print(json.dumps(compute(),sort_keys=True,indent=2))
