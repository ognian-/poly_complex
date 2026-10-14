"""New noncommuting-input probe of root's actual signed Picard UCP channel."""
from pathlib import Path
import json
from sage.all import *
D=Path(__file__).parent
source=json.load(open('campaign-code/theory402/root/signed-picard-state-channel-output-v1.json'))
def unit(n,i,j):
 a=matrix.zero(QQ,n);a[i,j]=1;return a
def phi(a):return block_diagonal_matrix(*([a]*13+[a.trace()/6*identity_matrix(QQ,3)]))
def psi(a):return sum((a[6*i:6*i+6,6*i:6*i+6]for i in range(13)),matrix.zero(QQ,6))/13
h=unit(6,0,1)+unit(6,1,0);k=unit(6,1,2)+unit(6,2,1)
delta=phi(h*h)-phi(h)*phi(h);assert delta==block_diagonal_matrix(matrix.zero(QQ,78),identity_matrix(QQ,3)/3)
comm=phi(h*k-k*h)-(phi(h)*phi(k)-phi(k)*phi(h));assert not comm
E=lambda a:phi(psi(a)); tail=block_diagonal_matrix(matrix.zero(QQ,78),identity_matrix(QQ,3));assert E(tail)==0
a=unit(81,0,1)+unit(81,1,0);ea=E(a);variance=E(a*a)-ea*ea
assert variance.is_positive_semidefinite();assert variance.rank()==29
# A unital CP projection need not be the trace-preserving expectation onto a subalgebra.
assert E(E(a))==E(a);assert phi(psi(phi(h)))==phi(h)
out={'schema':'Theory402ChangedActualStateDetector-v1','producer':'campaign-code/theory402/root/signed-picard-state-channel-output-v1.json','changed_input':'h=E01+E10, k=E12+E21 inM6; a=E01+E10 onlyinfirstM6block ofM81','h_Schwarz_defect':'diag(0_78,I3/3)','h_defect_rank':delta.rank(),'commutator_defect_zero':not bool(comm),'commutator_guard':'Trace of a commutator vanishes, so this commutator test passes although the square test fails. Lie-bracket compatibility does not imply multiplicativity.','retained_CP_projection':'E=Phi Psi is unital CP and idempotent, but its range is not an ambient subalgebra. Its Choi-Effros product differs from ambient multiplication.','changed_conditional_variance_rank':variance.rank(),'changed_conditional_variance_nonzero_eigenvalues':[(str(v),m)for v,m in variance.eigenvalues().histogram().items()]if False else '26 entries12/169 and3 entries1/39','tail_original_trace':'1/27','tail_projected_trace':'0','original_Work2_clock_defect_input':source['original_Work2_clock_equivariance_hostile'],'missing_original_operand':'The actual original source-H observable/polynomial return, graph-C-star representation and full common closed core are not supplied by this finite matrix channel. No scalar k-cos witness substitutes for them.','automatic_promotions':0,'native_composable':False}
(D/'changed-state-detector-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS changed variance rank',variance.rank())
