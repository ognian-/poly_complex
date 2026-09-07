"""Work 1746: exact source/flattened split on the (1,2,1) fork."""
from fractions import Fraction as Q
from higher_rank_response_common import (
    source_flat_curvatures, matrix_rank, qjson, trace, frobenius_sq,
)
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1746-higher-rank-source-flat-split/v1"
ARCHIVE="evidence/higher-rank-source-flat-split-v1.json"


def vertex_pinching(A):
    keep={(0,0),(1,1),(1,2),(2,1),(2,2),(3,3)}
    return [[A[i][j] if (i,j) in keep else Q(0) for j in range(4)] for i in range(4)]


def build(write=False):
    labs=(("orthogonal",(Q(1),Q(0)),(Q(0),Q(2))),
          ("overlap",(Q(1),Q(0)),(Q(1),Q(1))),
          ("parallel",(Q(1),Q(0)),(Q(2),Q(0))))
    rows=[]
    for name,a,b in labs:
        source,flat,cross=source_flat_curvatures(a,b)
        rows.append({"name":name,"source":qjson(source),"flat":qjson(flat),
                     "cross":qjson(cross),"cross_rank":matrix_rank(cross),
                     "cross_norm_sq":frobenius_sq(cross),
                     "pinched_flat":qjson(vertex_pinching(flat)),
                     "trace_source":trace(source),"trace_flat":trace(flat)})
    checks={
        "three_exact_labs":len(rows)==3,
        "pinching_recovers_source":all(r["pinched_flat"]==r["source"] for r in rows),
        "orthogonal_cross_vanishes":rows[0]["cross_rank"]==0,
        "overlap_cross_rank_two":rows[1]["cross_rank"]==2,
        "parallel_cross_rank_two":rows[2]["cross_rank"]==2,
        "source_curvatures_traceless":all(r["trace_source"]==0 for r in rows),
        "flat_curvatures_traceless":all(r["trace_flat"]==0 for r in rows),
        "residual_is_off_block":all(vertex_pinching([list(x) for x in r["cross"]])==[[Q(0)]*4 for _ in range(4)] for r in rows),
        "commuting_grams_do_not_force_cross_zero":rows[2]["cross_rank"]==2,
        "orthogonal_rows_force_cross_zero":rows[0]["cross_norm_sq"]==0,
    }
    body={
        "carrier":"A3 source fork with vertex blocks (1,2,1)","labs":tuple(rows),
        "theorem":"P_V(K_flat)=K_src and (1-P_V)(K_flat)=R_cross for every pair of rows a,b on this simple fork",
        "formula":{
            "source":"diag(||a||^2, -(a* a+b* b), ||b||^2) in vertex blocks",
            "cross":"endpoint off-diagonal block with <a,b> and its conjugate",
        },
        "new_separation":"Gram commutativity controls eigenchannels; row orthogonality controls flattened cross residual",
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)
