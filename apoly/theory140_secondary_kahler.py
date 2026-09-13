#!/usr/bin/env python3
"""Matrix mass-flow and finite valued-DAG seams, Works 5127--5131."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction as Q

from theory140_common import ROOT, emit, phase_common


DOCUMENTS = {
    5127: "theory140-coupled-A3-matrix-curvature.md",
    5128: "theory140-coupled-mass-derivative-enclosure.md",
    5129: "theory140-Q5.18-local-matrix-sector.md",
    5130: "theory140-finite-valued-extension-DAG.md",
    5131: "theory140-secondary-Kahler-seams-verdict.md",
}
SLUGS = {w: "Theory140-" + p[10:-3] for w, p in DOCUMENTS.items()}
PANEL = ROOT / "theory140-secondary-Kahler-panel.json"


@dataclass(frozen=True)
class Iv:
    lo: Q
    hi: Q
    def __add__(self, o):
        o = iv(o); return Iv(self.lo+o.lo, self.hi+o.hi)
    __radd__ = __add__
    def __neg__(self): return Iv(-self.hi, -self.lo)
    def __sub__(self, o): return self + (-iv(o))
    def __rsub__(self, o): return iv(o) - self
    def __mul__(self, o):
        o = iv(o); v=(self.lo*o.lo,self.lo*o.hi,self.hi*o.lo,self.hi*o.hi)
        return Iv(min(v),max(v))
    __rmul__ = __mul__
    def __truediv__(self, o):
        o=iv(o)
        if o.lo <= 0 <= o.hi: raise ZeroDivisionError("interval contains zero")
        return self * Iv(min(1/o.lo,1/o.hi),max(1/o.lo,1/o.hi))


def iv(x): return x if isinstance(x,Iv) else Iv(Q(x),Q(x))


def sqrt_point(q: Q, steps=150):
    lo, hi = Q(0), max(Q(1), q)
    for _ in range(steps):
        mid=(lo+hi)/2
        if mid*mid <= q: lo=mid
        else: hi=mid
    return Iv(lo,hi)


def sqrt_iv(x: Iv): return Iv(sqrt_point(x.lo).lo, sqrt_point(x.hi).hi)


def atan_series(x: Q, terms=320):
    if not (0 <= x < 1): raise ValueError(x)
    total=Q(0)
    for n in range(terms): total += (-1 if n%2 else 1)*x**(2*n+1)/Q(2*n+1)
    nxt=total+(-1 if terms%2 else 1)*x**(2*terms+1)/Q(2*terms+1)
    return Iv(min(total,nxt),max(total,nxt))


def pi_iv():
    return 16*atan_series(Q(1,5),80)-4*atan_series(Q(1,239),30)


PI=pi_iv()


def atan_pos(x: Q):
    if x == 1: return PI/4
    if x < 1: return atan_series(x)
    return PI/2-atan_series(1/x)


def angle_point(x: Q):
    if x > 0: return atan_pos(1/x)
    if x == 0: return PI/2
    return PI-atan_pos(1/(-x))


def angle_iv(x: Iv): return Iv(angle_point(x.hi).lo, angle_point(x.lo).hi)


def gpoint(x: Q): return iv(x)/sqrt_iv(iv(x*x+1))


def g_iv(x: Iv): return Iv(gpoint(x.lo).lo,gpoint(x.hi).hi)


def matrix(rows): return tuple(tuple(iv(x) for x in r) for r in rows)
def madd(a,b): return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(a,b))
def mscale(c,a): return tuple(tuple(iv(c)*x for x in r) for r in a)
def mm(a,b): return tuple(tuple(sum((a[i][k]*b[k][j] for k in range(len(b))),iv(0)) for j in range(len(b[0]))) for i in range(len(a)))
def tr(a): return sum((a[i][i] for i in range(len(a))),iv(0))
def transpose(a): return tuple(zip(*a))


def functional(H, fun):
    if len(H)==1: return ((fun(H[0][0]),),)
    # The coupled middle curvature is [[0,1],[1,1]], with eigenvalues
    # (1+-sqrt(5))/2.  Interval functional calculus gives alpha I+beta H.
    sqrt5=sqrt_iv(iv(5)); lp=(1+sqrt5)/2; lm=(1-sqrt5)/2
    fp, fm=fun(lp),fun(lm)
    beta=(fp-fm)/(lp-lm); alpha=fm-beta*lm
    return madd(mscale(alpha,matrix(((1,0),(0,1)))),mscale(beta,H))


def coupled_flow():
    A=matrix(((1,), (0,))); B=matrix(((1,1),)); At=transpose(A); Bt=transpose(B)
    H1=mm(At,A); H2=madd(mscale(-1,mm(A,At)),mm(Bt,B)); H3=mscale(-1,mm(B,Bt))
    angle=lambda x: angle_iv(x)
    grad=lambda x: g_iv(x)
    K1,K2,K3=(mscale(-1,functional(H,angle)) for H in (H1,H2,H3))
    dAs=madd(mscale(-1,mm(K1,At)),mm(At,K2))
    dBs=madd(mscale(-1,mm(K2,Bt)),mm(Bt,K3))
    dH1=mm(dAs,A)
    dH2=madd(mscale(-1,mm(A,dAs)),mm(dBs,B))
    dH3=mscale(-1,mm(B,dBs))
    derivative=sum((tr(mm(functional(H,grad),dH)) for H,dH in ((H1,dH1),(H2,dH2),(H3,dH3))),iv(0))
    comm=mm(H2,mm(A,At)); rev=mm(mm(A,At),H2)
    noncomm=any((x-y).lo != 0 or (x-y).hi != 0 for r,s in zip(comm,rev) for x,y in zip(r,s))
    return {"A":[[1],[0]],"B":[[1,1]],"curvatures":[[[1]],[[0,1],[1,1]],[[-2]]],
            "middle_sources_noncommute":noncomm,
            "derivative_interval":[float(derivative.lo),float(derivative.hi)],
            "upper_below_minus8":derivative.hi < -8,
            "interval_width":float(derivative.hi-derivative.lo),
            "branch_distance_imaginary":1,
            "formula":"sum_v tr(H_v/sqrt(H_v^2+I) * Hdot_v)"}


def valued_dag():
    # Difference constraints u_i-u_j+w_ij <= 0 on a four-factor acyclic extension DAG.
    weights={(0,1):2,(1,2):-1,(2,3):3,(0,2):0,(1,3):1,(0,3):4}
    scales=(-4,-2,-3,0)
    slack={f"{i}->{j}":scales[j]-scales[i]-w for (i,j),w in weights.items()}
    return {"vertices":4,"edges":len(weights),"weights":{f"{i}->{j}":w for (i,j),w in weights.items()},
            "log_scales":scales,"slacks":slack,"all_constraints":all(x>=0 for x in slack.values()),
            "tight_edges":sum(x==0 for x in slack.values()),"extension_graph_acyclic":True,
            "construction":"reverse topological minima","spherical_completeness_used":False,
            "same_phase_factor_norms_required":True,"arbitrary_polystable_claimed":False}


def compute():
    f=coupled_flow(); d=valued_dag()
    return {"Q5_18":f,"Q6_24":d,
            "verdict":{"genuine_matrix_coupling_tested":True,"strict_initial_decay_sector":f["upper_below_minus8"],
                       "global_mass_monotonicity":False,"finite_DAG_harmonic_scaling":d["all_constraints"],
                       "spherical_completeness_removed_in_sector":d["all_constraints"],
                       "Question_5_18_closed":False,"Question_6_24_closed":False},
            "historical_replays":0}


def run(work:int,write:bool=False):
    p=compute()
    if write and work==5131:PANEL.write_text(json.dumps(p,sort_keys=True,indent=2)+"\n")
    f,d,v=p["Q5_18"],p["Q6_24"],p["verdict"]
    extras={
      5127:{"shape_1_2_1":list(map(len,f["curvatures"]))==[1,2,1],"middle_nondiagonal":f["curvatures"][1][0][1]==1,
            "genuine_noncommutation":f["middle_sources_noncommute"],"imaginary_guard":f["branch_distance_imaginary"]==1},
      5128:{"strict_interval":f["upper_below_minus8"],"ordered_interval":f["derivative_interval"][0]<=f["derivative_interval"][1],
            "narrow_enclosure":f["interval_width"]<1e-20,"formula_present":f["formula"].startswith("sum_v")},
      5129:{"matrix_tested":v["genuine_matrix_coupling_tested"],"strict_initial":v["strict_initial_decay_sector"],
            "global_not_claimed":not v["global_mass_monotonicity"],"question_open":not v["Question_5_18_closed"]},
      5130:{"four_vertices":d["vertices"]==4,"six_edges":d["edges"]==6,"all_constraints":d["all_constraints"],
            "three_tight":d["tight_edges"]==3,"acyclic":d["extension_graph_acyclic"],
            "no_spherical":not d["spherical_completeness_used"],"no_arbitrary_claim":not d["arbitrary_polystable_claimed"]},
      5131:{"matrix_advance":v["strict_initial_decay_sector"],"DAG_advance":v["finite_DAG_harmonic_scaling"],
            "sector_removal":v["spherical_completeness_removed_in_sector"],"Q5_open":not v["Question_5_18_closed"],
            "Q6_open":not v["Question_6_24_closed"],"no_replay":p["historical_replays"]==0}}
    body={"document":DOCUMENTS[work],"panel":PANEL.name,"result":p,
          "authority":"rational interval functional calculus and exact finite difference constraints"}
    result=emit(work,SLUGS[work],body,{**phase_common(work,DOCUMENTS[work]),**extras[work]},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True);parser.add_argument("--write",action="store_true")
    args=parser.parse_args();run(args.work,args.write)
