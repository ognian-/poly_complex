"""Actual81 head with infinite geometric type-I ancilla: compatible finite checks."""
from sage.all import *
from pathlib import Path
import ast
from service_common_v1 import run,rational,pin
R=RealBallField(224)
p=Path('campaign-code/theory416/analytic/quantum_haar_v1.py');nodes=[n for n in ast.parse(p.read_text()).body if isinstance(n,ast.FunctionDef)and n.name=='head'];ns=dict(globals());exec(compile(ast.Module(body=nodes,type_ignores=[]),str(p),'exec'),ns);pi,G,_,_=ns['head']()
classes=[[i for i in range(81)if(i>=40,i%3)==(b,j)]for b in [False,True]for j in range(3)];mu=vector(AA,[sum(pi[i]for i in ids)for ids in classes]);GH=matrix(AA,6,lambda a,b:sum(G[classes[a][0],j]for j in classes[b]));assert all(GH[a,b]==sum(G[i,j]for j in classes[b])for a in range(6)for b in range(6)for i in classes[a])
sig=vector(QQ,[QQ(1)/2,QQ(1)/4,QQ(1)/8,QQ(1)/16,QQ(1)/16]);S=diagonal_matrix(AA,sig)
def expect(A,m):
 Q=matrix(AA,5);Q[:m,:m]=A[:m,:m];mass=sum(A[j,j]for j in range(m,5));tail=sum(sig[m:])
 for j in range(m,5):Q[j,j]=mass*sig[j]/tail
 return Q
def logmat(A):
 L=matrix(R,5);B=A[:2,:2]
 if B[0,1]==0:
  L[0,0]=R(B[0,0]).log();L[1,1]=R(B[1,1]).log()
 else:
  u=(B[0,0]+B[1,1])/2;v=(((B[0,0]-B[1,1])/2)**2+B[0,1]**2).sqrt();assert u>v>0
  lo,hi=R(u-v).log(),R(u+v).log();L[:2,:2]=(lo+hi)/2*identity_matrix(R,2)+(hi-lo)/(2*R(v))*(B.change_ring(R)-R(u)*identity_matrix(R,2))
 for j in range(2,5):assert A[j,j]>0;L[j,j]=R(A[j,j]).log()
 return L
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','epsilon'}or z['schema']!='Theory426AncillaEntropyRequest-v1'or z['receiver']!='actual81-PF-head-typeI-geometric-ancilla':raise ValueError('exact schema and actual81/typeI ancillary receiver required')
 eps=rational(z['epsilon'],QQ,QQ(1)/1000000,QQ(1)/32)
 marker=vector(AA,[AA(1)if a<3 else -sum(mu[:3])/sum(mu[3:])for a in range(6)]);assert mu.dot_product(marker)==0
 H=diagonal_matrix(AA,[1,-1,2,-QQ(1)/2,-QQ(3)/2]);H[0,1]=H[1,0]=1
 states=[mu[i]*(S+eps*marker[i]*H)for i in range(6)]
 assert sum(A.trace()for A in states)==1
 for A in states:assert A[:2,:2].det()>0 and all(x>0 for x in A.diagonal())
 exact=0
 for m in [1,2,3,4]:
  assert expect(S,m)==S
  for i in range(5):
   for j in range(5):
    E=matrix(AA,5);E[i,j]=1;assert expect(E,m).trace()==E.trace()
    for n in range(m,5):assert expect(expect(E,n),m)==expect(E,m)and expect(expect(E,m),n)==expect(E,m);exact+=1
 rows=[]
 for m in [1,2,3,4]:
  A=[expect(x,m)for x in states];GA=[sum((GH[j,i]*A[j]for j in range(6)),matrix(AA,5))for i in range(6)]
  logs=[logmat(A[i])-diagonal_matrix(R,[R(mu[i]*s).log()for s in sig])for i in range(6)]
  ent=sum((A[i].change_ring(R)*logs[i]).trace()for i in range(6));prodct=sum((GA[i].change_ring(R)*logs[i]).trace()for i in range(6));assert ent.lower()>0 and prodct.lower()>0
  rows.append(dict(ancilla_head_cut=m,entropy=str(ent),production=str(prodct),production_ball=prodct))
 gaps=[rows[i+1]['production_ball']-rows[i]['production_ball']for i in range(3)];assert all(x.lower()>0 for x in gaps)
 for row in rows:del row['production_ball']
 wrong=matrix(AA,S);mass=sum(S[j,j]for j in range(1,5))
 for j in range(1,5):wrong[j,j]=mass/4
 assert wrong!=S
 return dict(schema='Theory426AncillaEntropyOutput-v1',status='PASS',request=z,receiver_detail='Actual81 PF head exactly lumped into its6 invariant classes; ancillary B(ell2) with faithful geometric reference sigma_j=2^-j. Controls have coherence only in first2basis states, different first4 diagonal densities and reference-proportional infinite tail.',rows=rows,strict_production_increments=list(map(str,gaps)),exact_matrix_unit_tower_checks=exact,wrong_uniform_tail_changes_reference=True,all_typeI_extension='For every separable typeI ancillary algebra with any faithful normal reference eta, spectral finite-corner plus eta-tail conditional expectations commute with the actual system semigroup. Diagonalizing the system and ancillary towers gives increasing production, finite-entropy AC and H(t)=H(0)-integral P_infty, as in the written proof.',authority='Exact sigma-preserving tower and certified finite controls; all-state infinite-typeI conclusion uses the written martingale/data-processing proof, not numerical extrapolation.',input_head=pin(p),remaining='Arbitrary nonhyperfinite ancillary von Neumann algebra, formal unbounded generator-log trace domain, sharp complete MLSI and physical clock remain.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
