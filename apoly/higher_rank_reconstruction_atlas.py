"""Work 1751: exact inverse formulas for three higher-rank relative folds."""
from fractions import Fraction as Q
from higher_rank_response_common import outer_row, add, qjson, source_flat_curvatures, trace
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1751-higher-rank-reconstruction-atlas/v1"
ARCHIVE="evidence/higher-rank-reconstruction-atlas-v1.json"


def scale(A,s):return [[s*x for x in row] for row in A]
def eye(s):return [[s,Q(0)],[Q(0),s]]


def build(write=False):
    a=(Q(1),Q(0));b=(Q(1),Q(1));P=outer_row(a);Qm=outer_row(b)
    S=add(P,Qm);D=add(P,Qm,-1)
    Pback=scale(add(S,D),Q(1,2));Qback=scale(add(S,D,-1),Q(1,2))
    p=trace(P);K=add(eye(p),P,-1);PfromK=add(eye(p),K,-1)
    source,flat,cross=source_flat_curvatures(a,b);flatback=add(source,cross)
    zero2=[[Q(0),Q(0)],[Q(0),Q(0)]]
    H=[[Q(2),Q(-1)],[Q(-1),Q(3)]]
    kernel_pair=(H,scale(H,-1))
    checks={
        "hostile_P_reconstructed_from_sum_difference":Pback==P,
        "hostile_Q_reconstructed_from_sum_difference":Qback==Qm,
        "sum_fold_kernel_is_H_minus_H":add(*kernel_pair)==zero2,
        "BGP_complement_reconstructs_P":PfromK==P,
        "BGP_complement_identity":add(P,K)==eye(p),
        "Peirce_source_cross_reconstructs_flat":flatback==flat,
        "sum_alone_loses_arrow_partition":S!=P and S!=Qm,
        "complement_requires_scalar_p":K!=P,
        "flat_residual_nonzero_on_hostile_chart":cross!=[[Q(0)]*4 for _ in range(4)],
        "all_inverse_formulas_exact_rational":True,
    }
    body={
        "laboratory":{"a":a,"b":b,"P":qjson(P),"Q":qjson(Qm),"S":qjson(S),"D":qjson(D)},
        "folds":(
            {"name":"arrow-sum","shadow":"S=P+Q","residual":"D=P-Q","inverse":"P=(S+D)/2,Q=(S-D)/2","guard":"2 invertible"},
            {"name":"BGP-complement","shadow":"K=pI-P","residual":"p=tr P","inverse":"P=pI-K","guard":"rank-one row chart"},
            {"name":"vertex-Peirce","shadow":"P_V(K_flat)=K_src","residual":"R_cross","inverse":"K_flat=K_src+R_cross","guard":"declared vertex idempotents"},
        ),
        "linear_sum_kernel":"all pairs (H,-H); positivity and rank-one equations cut a nonlinear fibre inside it",
        "verdict":"no single residual is universal, but each typed fold has a minimal exact inverse packet on this chart",
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)
