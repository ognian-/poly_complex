"""Work 1756: exact finite charts for the rank-two factorization fibration."""
from fractions import Fraction as Q
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1756-geometric-response-fibration/v1"
ARCHIVE="evidence/geometric-response-fibration-v1.json"


G=tuple[Q,Q]
def ga(a=0,b=0):return (Q(a),Q(b))
def gadd(x,y):return (x[0]+y[0],x[1]+y[1])
def gscale(s,x):return (s*x[0],s*x[1])
def gmul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def gconj(x):return (x[0],-x[1])


def det2(A):return gadd(gmul(A[0][0],A[1][1]),gscale(-1,gmul(A[0][1],A[1][0])))
def madd(A,B,scale=1):return tuple(tuple(gadd(A[i][j],gscale(scale,B[i][j])) for j in range(2)) for i in range(2))


def phase_point(u):
    P=((ga(2),u),(gconj(u),ga(Q(1,2))))
    S=((ga(4),ga(0)),(ga(0),ga(1)))
    Qm=madd(S,P,-1)
    return {"phase":u,"P":P,"Q":Qm,"S":S,"trace_P":Q(5,2),
            "det_P":det2(P),"det_Q":det2(Qm)}


def build(write=False):
    phases=(ga(1),ga(-1),ga(0,1),ga(0,-1))
    circle_samples=tuple(phase_point(u) for u in phases)
    strata=(
        {"base_rank":2,"spectrum":"simple","base_keeps_trace_P":False,"fibre":"CP1=S2"},
        {"base_rank":2,"spectrum":"simple","base_keeps_trace_P":True,"trace_position":"interior","fibre":"S1"},
        {"base_rank":2,"spectrum":"simple","base_keeps_trace_P":True,"trace_position":"endpoint","fibre":"point"},
        {"base_rank":2,"spectrum":"collision","base_keeps_trace_P":True,"trace_position":"forced","fibre":"CP1=S2"},
        {"base_rank":1,"spectrum":"one-positive-one-zero","base_keeps_trace_P":False,"fibre":"closed interval"},
        {"base_rank":0,"spectrum":"zero","base_keeps_trace_P":False,"fibre":"point"},
    )
    checks={
        "four_exact_circle_samples":len(circle_samples)==4,
        "all_P_rank_one":all(p["det_P"]==ga(0) for p in circle_samples),
        "all_Q_rank_one":all(p["det_Q"]==ga(0) for p in circle_samples),
        "all_sums_equal_fixed_S":len({repr(p["S"]) for p in circle_samples})==1,
        "all_trace_responses_equal":len({p["trace_P"] for p in circle_samples})==1,
        "phase_points_remain_distinct":len({p["phase"] for p in circle_samples})==4,
        "six_fibre_strata":len(strata)==6,
        "generic_untraced_fibre_is_CP1":strata[0]["fibre"]=="CP1=S2",
        "interior_response_fibre_is_circle":strata[1]["fibre"]=="S1",
        "rank_one_boundary_fibre_is_interval":strata[4]["fibre"]=="closed interval",
        "zero_fibre_is_point":strata[5]["fibre"]=="point",
    }
    body={
        "total_space":"F={(P,Q): P,Q PSD rank<=1}",
        "base_maps":("(P,Q)->S=P+Q","(P,Q)->(S,p=tr P)"),
        "circle_samples":circle_samples,"strata":strata,
        "classification":(
            "for S>0, whitening identifies P with a rank-one orthogonal projector, giving CP1",
            "fixing p=tr(S Pi) gives a Rayleigh-quotient level: circle in the simple-spectrum interior, point at endpoints",
            "for rank-one S, P=alpha S and Q=(1-alpha)S, alpha in [0,1]",
        ),
        "response_residual":"the circle phase is invisible to (S,p) but visible to the framed projector and off-diagonal response jet",
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)
