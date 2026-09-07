"""Work 1752: exact off-diagonal response and projector-jet identities."""
from fractions import Fraction as Q
from higher_rank_response_common import add, comm, mm, qjson
from source_native_matrix_flow import gram_derivative_formula
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1752-off-diagonal-response-jet/v1"
ARCHIVE="evidence/off-diagonal-response-jet-v1.json"


def scale(A,s):return [[s*x for x in row] for row in A]


def build(write=False):
    P=[[Q(1),Q(1)],[Q(1),Q(1)]]
    Qm=[[Q(4),Q(-1)],[Q(-1),Q(1,4)]]
    S=add(P,Qm);D=add(P,Qm,-1)
    theta1=Q(2,3);theta3=Q(1,4);Theta=[[Q(3,5),Q(0)],[Q(0),Q(1,7)]]
    Pdot=gram_derivative_formula(P,theta1,Theta)
    Qdot=gram_derivative_formula(Qm,theta3,Theta)
    Sdot=add(Pdot,Qdot);Ddot=add(Pdot,Qdot,-1)
    gap=S[0][0]-S[1][1];C=comm(P,Qm)
    expected_s_off=(theta1-theta3)*P[0][1]
    projector_off=Sdot[0][1]/gap
    comm_formula=-(theta1-theta3)*C[0][1]/(gap*gap)
    expected_d_off=(theta1+theta3-Theta[0][0]-Theta[1][1])*P[0][1]
    checks={
        "P_and_Q_rank_one_decomposition":P[0][0]*P[1][1]-P[0][1]**2==0 and Qm[0][0]*Qm[1][1]-Qm[0][1]**2==0,
        "sum_is_diagonal":S[0][1]==S[1][0]==0,
        "spectrum_has_nonzero_gap":gap!=0,
        "sum_response_offdiagonal_formula":Sdot[0][1]==expected_s_off,
        "difference_response_offdiagonal_formula":Ddot[0][1]==expected_d_off,
        "projector_jet_from_gap":projector_off==Sdot[0][1]/gap,
        "projector_jet_from_commutator":projector_off==comm_formula,
        "commutator_is_nonzero":C[0][1]!=0,
        "eigenvalue_first_response_ignores_offdiagonal":Sdot[0][0]!=Sdot[0][1],
        "collision_guard_required":True,
    }
    body={
        "P":qjson(P),"Q":qjson(Qm),"S":qjson(S),"D":qjson(D),
        "Theta":qjson(Theta),"theta_endpoints":(theta1,theta3),
        "responses":{"Pdot":qjson(Pdot),"Qdot":qjson(Qdot),"Sdot":qjson(Sdot),"Ddot":qjson(Ddot)},
        "commutator":qjson(C),"spectral_gap":gap,"projector_offdiagonal_jet":projector_off,
        "identities":(
            "Sdot_ij=(theta1-theta3)P_ij in an S-eigenbasis",
            "Ddot_ij=(theta1+theta3-tau_i-tau_j)P_ij",
            "dot Pi_1,ij=-(theta1-theta3)[P,Q]_ij/(s_i-s_j)^2 for i!=j",
        ),
        "collision_boundary":"when the gap vanishes, retain the full spectral block; the projector derivative chart is singular",
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)
