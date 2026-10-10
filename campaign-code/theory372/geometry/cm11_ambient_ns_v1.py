"""Full actual CM11 pair NS saturation from integral Hodge endomorphisms."""
import json,pathlib,hashlib,math
from sage.all import ZZ,QQ,matrix
P=pathlib.Path(__file__).parent
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def rows(M):return [list(map(int,r))for r in M]
S=matrix(ZZ,10,10);J=matrix(ZZ,10,10)
for i in range(9):S[i+1,i]=1;J[i,i+1]=1;J[i+1,i]=-1
for i in range(10):S[i,9]=-1
Cup=-J.inverse();assert J.det()==1 and S.transpose()*J*S==J
graphs=matrix(ZZ,[(-J*(S**(-k))).list()for k in range(10)])
# Build the integer commutant independently, one equation per(i,j).
eq=matrix(ZZ,100,100)
for i in range(10):
 for j in range(10):
  r=10*i+j
  for k in range(10):eq[r,10*i+k]+=S[k,j];eq[r,10*k+j]-=S[i,k]
K=eq.right_kernel_matrix();assert K.nrows()==10
monomials=matrix(ZZ,[(S**k).list()for k in range(10)]);pivs=list(monomials.change_ring(QQ).pivots());T=K.matrix_from_columns(pivs)*monomials.matrix_from_columns(pivs).inverse();assert T*monomials==K and abs(T.det())==1 and all(v.denominator()==1 for v in T.list())
gsmith=[abs(int(v))for v in graphs.smith_form(transformation=False).diagonal()];assert gsmith==[1]*10
for k,row in enumerate(graphs):
 Q=matrix(ZZ,10,10,list(row));assert Cup*Q==S**(-k)
# Every mixed Hodge class is an integralHodgehom ofH1, and fullHg's
# centralizer isQ(zeta11). Thus the integralcommutant calculated above is
# the fullmixedNS; it is not inferred fromS-invariance orGramdet.
full=matrix(ZZ,12,102)
full[0,0]=1;full[1,1]=1
for i,row in enumerate(graphs):
 for j0,v in enumerate(row):full[i+2,j0+2]=v
fsmith=[abs(int(v))for v in full.smith_form(transformation=False).diagonal()];assert fsmith==[1]*12
gram=matrix(ZZ,10,10)
for a,va in enumerate(graphs):
 A=matrix(ZZ,10,10,list(va))
 for b,vb in enumerate(graphs):
  B=matrix(ZZ,10,10,list(vb));gram[a,b]=-sum(A[i,j]*B[k,l]*Cup[i,k]*Cup[j,l]for i in range(10)for j in range(10)for k in range(10)for l in range(10)if A[i,j]and B[k,l]and Cup[i,k]and Cup[j,l])
expected=matrix(ZZ,10,10,lambda i,j: -10 if i==j else 1);assert gram==expected
G=matrix(ZZ,12,12);G[0,1]=G[1,0]=1
for i in range(10):
 for j0 in range(10):G[i+2,j0+2]=gram[i,j0]
assert G.det()==-11**9
out=dict(schema='Theory372CM11FullAmbientNSAndGraphSaturation-v1',status='PASS',question=pin(P/'CM11-ambient-NS-question-before-probe-v1.json'),necessary_full_Hg_and_integral_marking=pin('campaign-code/theory370/geometry/CM11-Hodge-marking-target-proof-v1.md'),actual_carrier='smooth projective C11:y²=x11-1 timesitself overC',NS_decomposition='Z[F1] plusZ[F2] plus End(JacC11)=Z[zeta11], actualintegral mixedH1tensor marking',NS_rank=12,mixed_NS_rank=10,graph_cycles='D_k=Graph(sigma^k)-F1-F2, k0..9',graph_mixed_coefficients=rows(graphs),mixed_graph_ambient_smith=gsmith,full_NS_cycle_basis=rows(full),full_NS_ambient_smith=fsmith,graph_index_in_actual_mixed_NS=1,full_cycle_basis_index_in_actual_NS=1,mixed_graph_Gram=rows(gram),mixed_discriminant=11**9,full_NS_Gram=rows(G),full_NS_discriminant=-11**9,integral_commutant_equation_matrix=rows(eq),integral_commutant_basis=rows(K),commutant_basis_in_Z_sigma=rows(T.change_ring(ZZ)),proof_of_order='Since e0,S e0,...,S^9e0 areactualZ10basis, a commutingintegralmatrix is the uniqueintegerpolynomialinS prescribed byitsfirstcolumn. FullHg centralizerisK, hence thiscommutantisthewholeEndorder.',S_invariance_alone_not_a_Hodge_certificate=True,old_Gram_calculation_not_replayed_as_discovery=True,native_original_integral_receivers_supplied=False,automatic_promotions=0)
(P/'CM11-full-ambient-NS-graph-saturation-v1.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps(dict(status='PASS',full_NS_rank=12,mixed_rank=10,graph_integral_index=1,full_discriminant=-11**9,pin=pin(P/'CM11-full-ambient-NS-graph-saturation-v1.json'))))
