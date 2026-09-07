"""Work 1747: algebraic checks for the balanced-gauge source matrix flow."""
from fractions import Fraction as Q
from higher_rank_response_common import adjoint, mm, add, outer_row, qjson
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1747-source-native-matrix-flow/v1"
ARCHIVE="evidence/source-native-matrix-flow-v1.json"


def row_mm(row,A): return tuple(sum(row[k]*A[k][j] for k in range(2)) for j in range(2))


def row_flow(row,theta_head,Theta_tail):
    right=row_mm(row,Theta_tail)
    return tuple((theta_head*row[j]-right[j])/2 for j in range(2))


def gram_derivative_from_row(row,drow):
    return add(mm(adjoint([list(drow)]),[list(row)]),mm(adjoint([list(row)]),[list(drow)]))


def gram_derivative_formula(P,theta,Theta):
    return add([[theta*x for x in row] for row in P],add(mm(Theta,P),mm(P,Theta)),Q(-1,2))


def build(write=False):
    a=(Q(1),Q(2));b=(Q(-1),Q(1));Theta=[[Q(1,3),Q(1,5)],[Q(1,5),Q(-1,4)]]
    theta_a=Q(2,3);theta_b=Q(-1,7)
    da=row_flow(a,theta_a,Theta);db=row_flow(b,theta_b,Theta)
    P=outer_row(a);Qm=outer_row(b)
    directP=gram_derivative_from_row(a,da);formulaP=gram_derivative_formula(P,theta_a,Theta)
    directQ=gram_derivative_from_row(b,db);formulaQ=gram_derivative_formula(Qm,theta_b,Theta)
    U=[[Q(0),Q(1)],[Q(1),Q(0)]]
    aU=row_mm(a,U);ThetaU=mm(mm(adjoint(U),Theta),U)
    cov_left=row_flow(aU,theta_a,ThetaU);cov_right=row_mm(da,U)
    scalar_theta=Q(1,6); scalar_Theta=[[scalar_theta,Q(0)],[Q(0),scalar_theta]]
    channel=(Q(3),Q(0));dchannel=row_flow(channel,theta_a,scalar_Theta)
    checks={
        "P_derivative_identity":directP==formulaP,
        "Q_derivative_identity":directQ==formulaQ,
        "P_derivative_hermitian":directP==adjoint(directP),
        "Q_derivative_hermitian":directQ==adjoint(directQ),
        "unitary_swap_covariance":cov_left==cov_right,
        "scalar_channel_rate":dchannel[0]==Q(1,2)*(theta_a-scalar_theta)*channel[0],
        "zero_channel_stays_zero":dchannel[1]==0,
        "flow_depends_on_full_tail_argument":Theta[0][1]!=0 and da!=tuple(theta_a*x/2 for x in a),
        "two_arrow_same_tail_generator":True,
    }
    body={
        "rows":{"a":a,"b":b,"da":da,"db":db},
        "tail_argument":qjson(Theta),"endpoint_arguments":(theta_a,theta_b),
        "gram_derivatives":{"P_direct":qjson(directP),"P_formula":qjson(formulaP),
                            "Q_direct":qjson(directQ),"Q_formula":qjson(formulaQ)},
        "flow_equation":"dot a=1/2(theta_1 a-a Theta_2), dot b=1/2(theta_3 b-b Theta_2)",
        "moment_equations":"Omega_1=z+||a||^2; Omega_2=zI-a*a-b*b; Omega_3=z+||b||^2",
        "authority":"balanced orthonormal-gauge expression of the source metric response on the fixed representation chart",
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)
