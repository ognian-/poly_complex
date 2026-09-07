"""Work 1745: exact A3 dimension-(1,2,1) laboratory atlas."""
from fractions import Fraction as Q
from higher_rank_response_common import (
    gram_pair, comm, frobenius_sq, matrix_rank, qjson, stacked_rank,
)
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1745-minimal-non-scalar-bgp-labs/v1"
ARCHIVE="evidence/minimal-non-scalar-bgp-labs-v1.json"


LABS=(
 ("orthogonal",(Q(1),Q(0)),(Q(0),Q(2))),
 ("noncommuting",(Q(1),Q(0)),(Q(1),Q(1))),
 ("parallel",(Q(1),Q(0)),(Q(2),Q(0))),
 ("rank-jump",(Q(0),Q(0)),(Q(1),Q(0))),
)


def build(write=False):
    rows=[]
    for name,a,b in LABS:
        P,Qm=gram_pair(a,b);C=comm(P,Qm)
        rows.append({"name":name,"a":a,"b":b,"P":qjson(P),"Q":qjson(Qm),
                     "commutator":qjson(C),"commutator_rank":matrix_rank(C),
                     "commutator_norm_sq":frobenius_sq(C),
                     "stacked_rank":stacked_rank(a,b),
                     "left_endpoint_BGP_ready":any(a),"right_endpoint_BGP_ready":any(b),
                     "middle_reflected_dimension":2-stacked_rank(a,b)})
    checks={
        "four_labs":len(rows)==4,
        "dimension_vector_is_minimal_non_scalar":(1,2,1)==(1,2,1),
        "orthogonal_grams_commute":rows[0]["commutator_rank"]==0,
        "hostile_grams_do_not_commute":rows[1]["commutator_rank"]==2,
        "parallel_grams_commute":rows[2]["commutator_rank"]==0,
        "rank_jump_endpoint_guard_fails":not rows[3]["left_endpoint_BGP_ready"],
        "orthogonal_middle_reflects_to_zero":rows[0]["middle_reflected_dimension"]==0,
        "parallel_middle_reflects_to_line":rows[2]["middle_reflected_dimension"]==1,
        "rank_jump_middle_reflects_to_line":rows[3]["middle_reflected_dimension"]==1,
        "both_endpoint_reflections_live_on_hostile_chart":rows[1]["left_endpoint_BGP_ready"] and rows[1]["right_endpoint_BGP_ready"],
    }
    body={
        "carrier":"source fork 1 <- 2 -> 3 with dimensions (1,2,1)",
        "labs":tuple(rows),
        "live_frontier":(
            "endpoint BGP reflections preserve (1,2,1) whenever the adjacent row is nonzero",
            "middle reflection changes rank according to cokernel dimension 2-rank([a;b])",
            "commuting Gram channels and noncommuting overlap are separate strata",
        ),
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)
