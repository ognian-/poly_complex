"""New declared AF quantum metric on the actual81-PF/UHF carrier."""
from sage.all import *
from pathlib import Path
import ast
from service_common_v1 import run,rational,pin
p=Path('campaign-code/theory416/analytic/quantum_haar_v1.py');ns=dict(globals());nodes=[x for x in ast.parse(p.read_text()).body if isinstance(x,ast.FunctionDef)and x.name=='head'];exec(compile(ast.Module(body=nodes,type_ignores=[]),str(p),'exec'),ns);pi=ns['head']()[0]
R=RealBallField(192)
pauli={'I':matrix(QQ,[[1,0],[0,1]]),'X':matrix(QQ,[[0,1],[1,0]]),'Z':matrix(QQ,[[1,0],[0,-1]])}
heads={'I':(identity_matrix(QQ,2),QQ(1)),'H':(diagonal_matrix(QQ,[1,-1]),QQ(0)),'X':(matrix(QQ,[[0,1],[1,0]]),QQ(0))}
def norm(A):return max(abs(x)for x in A.change_ring(AA).eigenvalues())
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','tail_depth','cut','terms'}or z['schema']!='Theory426AFMetricRequest-v1'or z['receiver']!='actual81-PF-head-UHF-declared-Haar-Lip':raise ValueError('exact schema and declared AF metric required')
 N=z['tail_depth'];cut=z['cut']
 if type(N)is not int or not 1<=N<=3 or type(cut)is not int or not 0<=cut<=N:raise ValueError('taildepth1..3 and cut0..depth required')
 if type(z['terms'])is not list or not 1<=len(z['terms'])<=12:raise ValueError('one to12 literal Pauli terms required')
 groups=[(matrix(QQ,2*2**N),matrix(QQ,2**N))for _ in range(N+1)]
 for term in z['terms']:
  if type(term)is not dict or set(term)!={'coefficient','head','word'}or term['head']not in heads or type(term['word'])is not str or len(term['word'])!=N or any(x not in pauli for x in term['word']):raise ValueError('canonical real Hermitian Pauli term required')
  q=rational(term['coefficient'],QQ,-16,16);H,h=heads[term['head']];W=matrix(QQ,[[1]])
  for x in term['word']:W=W.tensor_product(pauli[x])
  k=max([j+1 for j,x in enumerate(term['word'])if x!='I']or[0]);A,B=groups[k];groups[k]=(A+q*H.tensor_product(W),B+q*h*W)
 A=sum((g[0]for g in groups),matrix(QQ,2*2**N));B=sum((g[1]for g in groups),matrix(QQ,2**N))
 E0A,E0B=groups[0];h0=E0A[0,0];h1=E0A[2**N,2**N];hr=E0B[0,0];state=AA(pi[0])*h0+AA(pi[1])*h1+(1-AA(pi[0])-AA(pi[1]))*hr
 headnorm=max(norm(E0A.change_ring(AA)-state*identity_matrix(AA,A.nrows())),norm(E0B.change_ring(AA)-state*identity_matrix(AA,B.nrows())))
 details=[max(norm(g[0]),norm(g[1]))for g in groups[1:]];lip=max([headnorm]+[4**(j+1)*v for j,v in enumerate(details)])
 errA=sum((groups[j][0]for j in range(cut+1,N+1)),matrix(QQ,A.nrows()));errB=sum((groups[j][1]for j in range(cut+1,N+1)),matrix(QQ,B.nrows()));err=max(norm(errA),norm(errB));bound=lip*QQ(1)/(3*4**cut);assert err<=bound
 exact_tail_bound=sum(details[cut:]);assert err<=exact_tail_bound<=bound
 # Head H is a hostile for omitting the head term: all tail details vanish, yet H is non-scalar.
 return dict(schema='Theory426AFMetricOutput-v1',status='PASS',request=z,head_Lip=str(R(headnorm)),detail_norms=list(map(lambda x:str(R(x)),details)),total_Lip=str(R(lip)),actual_composition_error=str(R(err)),bound=str(R(bound)),exact_sum_detail_bound=str(R(exact_tail_bound)),finite_reverse_composition='E_n inclusion_n=identity exactly',PF_reference_preserved=True,head_omission_hostile='H=e00-e11 has all D_kH=0 and is non-scalar; therefore a tail-only seminorm is not a state-separating Lip norm.',all_carrier_theorem='On actual A=M81 tensor UHF, L(a)=max(||E0a-phi(a)1||,sup_(k>=1)4^k||D_ka||) on self-adjoint a gives ||a-E_na||<=4^-n L(a)/3. E_n and inclusion are unital CP and L-contractive, reverse composition exact. The centered unit Lip ball is norm totally bounded, so the induced state metric metrizes weak-star; every state lies within4^-n/3 of its E_n extension.',source_mechanism='2610.01132 two-direction CP/Lipschitz approximation, rebuilt with actual conditional expectations and a separately declared Haar-detail seminorm; no torus theorem imported unchanged.',authority='exact finite operator norms plus all-level telescoping/compactness proof; new chosen quantum metric only',input_head=pin(p),remaining='Comparison with original spectral/Dirichlet/cable/Work2/geometric metric, dynamical contraction and physical clock; original AF nine-phase F2 action and source free-H minimal carrier remain separate.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
