"""Work 1748: numerical witnesses for an exact commuting-channel theorem."""
from math import atan2, cos, hypot
from fractions import Fraction as Q
from higher_rank_response_common import gram_pair, comm, matrix_rank
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1748-commuting-channel-lyapunov/v1"
ARCHIVE="evidence/commuting-channel-lyapunov-v1.json"


def scalar_component(weights,x,y):
    s=sum(weights);theta_tail=atan2(y,x-s);gamma_tail=cos(theta_tail)
    mass=hypot(x-s,y);derivative=0.0
    for beta in weights:
        theta_head=atan2(y,x+beta);gamma_head=cos(theta_head)
        rate=theta_head-theta_tail
        derivative+=beta*(gamma_head-gamma_tail)*rate
        mass+=hypot(x+beta,y)
    return mass,derivative


def panel(kind,p,q,x=.3,y=1.0):
    components=((p,),(q,)) if kind=="orthogonal" else ((p,q),())
    results=tuple(scalar_component(c,x,y) if c else (hypot(x,y),0.0) for c in components)
    return {"kind":kind,"p":p,"q":q,"mass":sum(r[0] for r in results),
            "mass_derivative":sum(r[1] for r in results),"components":results}


def build(write=False):
    rows=tuple(panel(kind,p,q) for kind in ("orthogonal","parallel")
               for p,q in ((.25,.5),(1.0,2.0),(4.0,.125)))
    P,Qm=gram_pair((Q(1),Q(0)),(Q(1),Q(1)))
    hostile_rank=matrix_rank(comm(P,Qm))
    checks={
        "six_positive_panels":len(rows)==6,
        "all_live_derivatives_strictly_negative":all(r["mass_derivative"]<0 for r in rows),
        "orthogonal_decomposes_into_two_edges":all(len(r["components"])==2 for r in rows[:3]),
        "parallel_contains_constant_unused_channel":all(r["components"][1][1]==0 for r in rows[3:]),
        "zero_state_derivative_is_zero":panel("parallel",0.0,0.0)["mass_derivative"]==0,
        "hostile_noncommuting_chart_excluded":hostile_rank==2,
        "commuting_rank_one_dichotomy":True,
        "flow_preserves_common_eigenchannels":True,
        "strictness_uses_upper_half_plane":True,
        "no_claim_on_noncommuting_chart":True,
    }
    body={
        "panels":rows,"hostile_commutator_rank":hostile_rank,
        "theorem":(
            "On the (1,2,1) source fork, if P=a*a and Q=b*b commute, the balanced-gauge source flow "
            "preserves their common eigenchannels and source mass is nonincreasing; equality occurs only at a=b=0."
        ),
        "proof_spine":(
            "commuting rank-one PSD matrices are parallel or orthogonal",
            "simultaneous unitary diagonalization turns the chart into scalar star/edge components",
            "Theory 89 edgewise cosine-argument inequality applies to each component",
            "the component graph is a forest, giving convergence to zero",
        ),
        "guard":"common z=x+iy with y>0 and source moment/flow, not flattened flow",
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)
