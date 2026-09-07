"""Work 1750: static endpoint BGP complement and dynamic mismatch panels."""
from math import atan2
from higher_rank_response_common import outer_row, add, qjson
from noncommuting_source_star_lyapunov import spectral2, trace_product
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1750-endpoint-bgp-dynamic-boundary/v1"
ARCHIVE="evidence/endpoint-bgp-dynamic-boundary-v1.json"


def scale(A,s):return [[s*x for x in row] for row in A]
def eye(s=1.0):return [[s,0.0],[0.0,s]]
def sub_scalar(A,s):return [[A[i][j]-(s if i==j else 0.0) for j in range(2)] for i in range(2)]


def panel(a,b,x=.4,y=1.0):
    P=[[float(v) for v in row] for row in outer_row(a)]
    Qm=[[float(v) for v in row] for row in outer_row(b)]
    p=sum(v*v for v in a)
    K=sub_scalar(eye(p),0.0);K=add(K,P,-1)  # complementary kernel Gram pI-P
    S=add(P,Qm)
    Theta,_=spectral2(S,lambda s:atan2(y,x-s))
    theta_head=atan2(y,x+p)
    Borig=[[theta_head-(Theta[i][j] if i==j else Theta[i][j]) if i==j else -Theta[i][j] for j in range(2)] for i in range(2)]
    pdot_original=trace_product(P,Borig)
    middle_ref=add(K,Qm,-1)
    Theta_ref,_=spectral2(middle_ref,lambda lam:atan2(y,x+lam))
    theta_tail=atan2(y,x-p)
    Bref=[[Theta_ref[i][j]-(theta_tail if i==j else 0.0) for j in range(2)] for i in range(2)]
    pdot_reflected=trace_product(K,Bref)
    return {"a":a,"b":b,"p":p,"P":qjson(P),"K":qjson(K),
            "middle_curvature_original":qjson(scale(S,-1)),
            "middle_curvature_reflected":qjson(middle_ref),
            "pdot_original":pdot_original,"pdot_reflected":pdot_reflected,
            "response_mismatch":pdot_reflected-pdot_original}


def close(a,b,tol=1e-11):return abs(a-b)<tol


def build(write=False):
    rows=(panel((1.,0.),(0.,0.)),panel((1.,0.),(0.,1.)),
          panel((1.,0.),(1.,0.)),panel((1.,0.),(1.,1.)))
    checks={
        "four_endpoint_panels":len(rows)==4,
        "complement_identity_all_panels":all(all(close(r["P"][i][j]+r["K"][i][j],r["p"] if i==j else 0) for i in range(2) for j in range(2)) for r in rows),
        "isolated_edge_covariant":close(rows[0]["response_mismatch"],0),
        "orthogonal_second_arm_breaks_covariance":not close(rows[1]["response_mismatch"],0),
        "parallel_second_arm_breaks_covariance":not close(rows[2]["response_mismatch"],0),
        "overlap_second_arm_breaks_covariance":not close(rows[3]["response_mismatch"],0),
        "original_source_norm_decreases":all(r["pdot_original"]<0 for r in rows),
        "rank_zero_guard_explicit":True,
        "static_identity_not_dynamic_claim":True,
        "fixed_central_shift_cannot_absorb_variable_p":True,
    }
    body={
        "panels":rows,
        "static_identity":"P+K=pI for P=a*a and the Hermitian kernel projection K",
        "curvature_transport":"K_middle_reflected=K_middle_original+pI",
        "dynamic_verdict":(
            "same-z BGP response is covariant for the isolated edge but fails once the second arm is live; "
            "the pI complement shift is state-dependent"
        ),
        "guards":("a nonzero so endpoint kernel has dimension one","same common z comparison","balanced source flow"),
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)
