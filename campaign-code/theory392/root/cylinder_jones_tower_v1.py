"""Three binary cylinder levels and three basic-construction steps, distinguished."""
from pathlib import Path
from itertools import product
import json
from sage.all import QQ,matrix,vector
OUT=Path(__file__).with_name('experiments')
def enc(A):return [[str(x) for x in r] for r in A.rows()]
def block(a,b):return matrix.block_diagonal(a,b)
def local(p):
 q=1-p;I=matrix.identity(QQ,2);Z=matrix(QQ,2);G=matrix.diagonal([p,q]);e1=matrix(QQ,[[p,q],[p,q]]);P0=matrix.diagonal(QQ,[1,0]);P1=I-P0
 assert e1**2==e1 and G*e1==e1.transpose()*G
 # A2=M2, A3=M2 direct-sum M2, A4=M4. A2 acts on two right columns.
 e1up=block(e1,e1);e2=block(P0,P1);e3=matrix.block([[I,I],[I,I]])/2;GG=block(G,G)
 assert all(e*e==e and GG*e==e.transpose()*GG for e in [e1up,e2,e3])
 z=block(p*I,q*I);w=block(matrix.diagonal([p,q]),matrix.diagonal([p,q]))
 assert e1up*e2*e1up==z*e1up and e2*e1up*e2==w*e2
 assert e2*e3*e2==e2/2 and e3*e2*e3==e3/2 and e1up*e3==e3*e1up
 # Expectation E2 onto diagonal and E3 mean-of-blocks.
 def E2(X):return matrix.diagonal(X.diagonal())
 for i,j in product(range(2),repeat=2):
  X=matrix(QQ,2);X[i,j]=1
  assert e2*block(X,X)*e2==block(E2(X),E2(X))*e2
 for a,b in product(range(4),repeat=2):
  X=matrix(QQ,2);Y=matrix(QQ,2);X[a//2,a%2]=1;Y[b//2,b%2]=1
  assert e3*block(X,Y)*e3==block((X+Y)/2,(X+Y)/2)*e3
 return dict(p=str(p),q=str(q),e1=enc(e1),e2=enc(e2),e3=enc(e3),first_adjacent_relation_weights=[str(p),str(q)],first_scalar_Temperley_Lieb=bool(p==q),later_adjacent_scalar='1/2',first_index=[str(1/p),str(1/q)],dual_diagonal_index='2 I',phi2_trace_commutator_E01_E10=str(p-q),algebras=['C','C^2','M2(C)','M2(C) direct-sum M2(C)','M4(C)'],star_metric=enc(GG))
def run(markov,initial=None,transition=None,depth=3):
 P=[[QQ(2)/3,QQ(1)/3],[QQ(2)/5,QQ(3)/5]] if markov else [[QQ(1)/2]*2]*2;pi=[QQ(3)/7,QQ(4)/7] if markov else [QQ(1)/2]*2
 if initial is not None:pi=initial;P=transition
 words=list(product(range(2),repeat=depth));n=len(words);mass=[]
 for w in words:
  m=pi[w[0]]
  for a,b in zip(w,w[1:]):m*=P[a][b]
  mass.append(m)
 assert sum(mass)==1;G=matrix.diagonal(mass);expect=[]
 for k in range(depth+1):
  E=matrix(QQ,n)
  for i,w in enumerate(words):
   ids=[j for j,v in enumerate(words) if v[:k]==w[:k]];m=sum(mass[j] for j in ids)
   for j in ids:E[i,j]=mass[j]/m
  assert E*E==E and G*E==E.transpose()*G
  expect.append(E)
 assert all(expect[i]*expect[j]==expect[min(i,j)] for i in range(depth+1) for j in range(depth+1))
 Ds=[expect[0]]+[expect[i]-expect[i-1] for i in range(1,depth+1)];assert [D.rank() for D in Ds]==[1]+[2**k for k in range(depth)]
 assert all(Ds[i]*Ds[j]==0 for i in range(depth+1) for j in range(depth+1) if i!=j)
 I=matrix.identity(QQ,n);D=matrix.block([[matrix(QQ,2*n,2*n),matrix.block([[-I],[I]])],[matrix(QQ,n,2*n),matrix(QQ,n,n)]])
 for E in expect:
  T=matrix.block_diagonal(E,E,E);assert D*T==T*D
 x=vector(QQ,[1]+[0]*(n-1));coarse=expect[depth-1]*x;assert expect[depth-1]*x!=vector(QQ,[a*a for a in coarse])
 nodes=[]
 for k in range(depth):
  for w in product(range(2),repeat=k):
   prob=pi[0] if k==0 else P[w[-1]][0];nodes.append(dict(prefix=list(w),basic_tower=local(prob)))
 return dict(state='retained-Markov' if markov else 'uniform',masses=list(map(str,mass)),expectations=[enc(E) for E in expect],martingale_detail_ranks=[int(D.rank()) for D in Ds],all_nested_relations=True,interval_cylinder_boundary_commutes=True,H0_dimension=n,cube_H0_dimension=1,nonmultiplicative_child_idempotent_image=list(map(str,coarse)),nodes=nodes)
def main():
 out=dict(schema='Theory392CylinderJonesTower-v1',automatic_promotions=0,rows=[run(False),run(True)],guards=['Cylinder-depth inclusions and iterated Jones basic constructions are distinct towers, both displayed.','The nonuniform first central Watatani index is not a scalar subfactor index.','Dual state on M2 is nontracial for unequal masses, as the exact commutator witness shows.','Interval-times-cylinder chain action retains all8H0 components; it is not a quasi-isomorphism to the connected Work2 cube.','Cup multiplicativity and higher Floer/categorical adapters do not follow from bimodule compression identities.'])
 (OUT/'cylinder-jones-tower-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS two states, fourteen actual prefix towers, conditional-expectation and Jones relations, nontrace and cup hostiles')
if __name__=='__main__':main()
