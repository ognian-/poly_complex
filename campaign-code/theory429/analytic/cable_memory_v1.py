"""Literal324-edge constant-form Galerkin resolvent with retained Schur memory."""
from sage.all import *
from pathlib import Path
import json,itertools
from service_common_v1 import run,rational,pin
inp=Path('campaign-code/theory414/analytic/cable-labels-output-v1.json');data=json.load(open(inp));starts=data['edge_starts'];ends=data['edge_ends'];ells=list(map(QQ,data['lengths']))
B=matrix(QQ,81,324)
for e,(i,j)in enumerate(zip(starts,ends)):B[i,e]=-1;B[j,e]=1
V=[l/4-(1-1/(1+l))/4 for l in ells];K=B.transpose()*B+diagonal_matrix(V)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','vertex','laplace_parameter'}or z['schema']!='Theory429CableMemoryRequest-v1'or z['receiver']!='actual324-cable-constant-form-Galerkin-retained-edges':raise ValueError('exact declared Galerkin receiver required')
 v=z['vertex'];s=rational(z['laplace_parameter'],QQ,QQ(1)/2,4)
 if type(v)is not int or not 0<=v<81:raise ValueError('literal vertex required')
 inc=[e for e in range(324)if B[v,e]];assert len(inc)==8
 positives=[sum(1 for i in range(8)for j in range(i)if signs[i]*signs[j]>0)for signs in itertools.product([-1,1],repeat=8)];assert min(positives)==12
 P=[e for e in range(324)if starts[e]==v];Q=[e for e in range(324)if e not in P];assert len(P)==4
 BP=B.matrix_from_columns(P);BQ=B.matrix_from_columns(Q);D=diagonal_matrix([V[e]+s*ells[e]for e in range(324)]);di=D.inverse();T=(identity_matrix(QQ,81)+B*di*B.transpose()).inverse()
 full=di-di*B.transpose()*T*B*di;RP=full.matrix_from_rows_and_columns(P,P)
 dq=diagonal_matrix([1/(V[e]+s*ells[e])for e in Q]);Tq=(identity_matrix(QQ,81)+BQ*dq*BQ.transpose()).inverse();Hqinv=dq-dq*BQ.transpose()*Tq*BQ*dq
 C=K.matrix_from_rows_and_columns(P,Q);S=K.matrix_from_rows_and_columns(P,P)+s*diagonal_matrix([ells[e]for e in P])-C*Hqinv*C.transpose();assert S*RP==identity_matrix(QQ,4)
 memory0=C*diagonal_matrix([1/ells[e]for e in Q])*C.transpose();assert memory0!=0
 naive=(K.matrix_from_rows_and_columns(P,P)+s*diagonal_matrix([ells[e]for e in P])).inverse();gap=RP-naive;assert gap!=0 and gap.is_positive_definite()
 return dict(schema='Theory429CableMemoryOutput-v1',status='PASS',request=z,retained_edges=P,omitted_edges=320,signed_orthant_local_positive_pairs_minimum=12,signed_orthant_assignments_checked=256,all_orthant_proof='At a vertex with8 traces, conjugate the incidence signs by arbitrary edge signs. Among8 resulting signs at least12 pairs have positive product. Their disjoint endpoint hats violate cone positivity. Any three form a sign-product obstruction. Thus every edgewise signed orthant fails, including after positive multiplication and scalar shifts.',Schur_resolvent=[[str(x)for x in row]for row in RP.rows()],memory_kernel_at_zero=[[str(x)for x in row]for row in memory0.rows()],retained_resolvent_identity_exact=True,discarded_memory_error_nonzero=True,full_dimensional_receiver='Actual324-edge Hplus form restricted to edgewise constants: M=diag(ell),K=B^T B+diag(integral W). This is a finite Galerkin form, not an invariant full operator subspace.',memory_equation='M_P*xprime=-K_PP*x+integral_0^t K_PQ exp(-M_Q^-1 K_QQ*(t-u)) M_Q^-1 K_QP*x(u)du - K_PQ exp(-M_Q^-1 K_QQ*t)*y0. Eliminating y retains both memory and initial hidden data.',source=pin('../poly-assist/sources/arxiv/2609.33329/source/main.tex'),source_guard='Rebuild its scalar pivot/Schur elimination identity on this positive form pencil; no Morse cancellation theorem or differential-square-zero claim is imported.',remaining='Convergence to the full cable semigroup, degree0/other nonorthant cones, original PF/Work2 energy and state intertwiners, geometric metric and physical clock remain.',input=pin(inp),automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
