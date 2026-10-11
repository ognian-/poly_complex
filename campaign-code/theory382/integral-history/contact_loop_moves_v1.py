"""Actual free-graph palindromic Nielsen moves and marked-contact quotients."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import json
D=Path(__file__).resolve().parent

def reduce(w):
 z=[]
 for x in w:
  if z and z[-1]==-x:z.pop()
  else:z.append(x)
 return z
def subst(w,m):return reduce([z for x in w for z in(m[x]if x>0 else[-v for v in m[-x][::-1]])])
def mul(x,y):return(x[0]+y[0],x[1]+y[1],x[2]+y[2]+x[0]*y[1])
def inverse(x):return(-x[0],-x[1],-x[2]+x[0]*x[1])
def evaluate(w):
 z=(0,0,0)
 for x in w:
  q=(1,0,0)if abs(x)==1 else(0,1,0);z=mul(z,q if x>0 else inverse(q))
 return z
def mm(A,B):return[[sum(A[i][k]*B[k][j]for k in range(2))for j in range(2)]for i in range(2)]
def lift(M,z):
 A,B=M[0];C,E=M[1];a,b,c=z
 return(A*a+B*b,C*a+E*b,c+Q(A*C*a*a+B*E*b*b,2)+B*C*a*b)
def metric(M,ab=(Q(2),Q(3))):return[[sum(M[k][i]*ab[k]*M[k][j]for k in range(2))for j in range(2)]for i in range(2)]
L={1:[2,1,2],2:[2]};Li={1:[-2,1,-2],2:[2]};U={1:[1],2:[1,2,1]};Ui={1:[1],2:[-1,2,-1]};ML=[[1,0],[2,1]];MU=[[1,2],[0,1]];checks=0
for m,mi,M in[(L,Li,ML),(U,Ui,MU)]:
 for k in [1,2]:assert subst(subst([k],m),mi)==[k]and subst(subst([k],mi),m)==[k]
 for n in range(5):
  for w in product([1,-1,2,-2],repeat=n):assert evaluate(subst(w,m))==lift(M,evaluate(w));checks+=1
for z in product(range(-2,3),repeat=3):assert lift(mm(ML,MU),z)==lift(ML,lift(MU,z));assert lift(mm(MU,ML),z)==lift(MU,lift(ML,z))
assert mm(ML,MU)!=mm(MU,ML)
out=dict(schema='Theory382NativeGraphContactMoves-v1',original_graph_receiver='Inherited Q=(R570 x T3)^(3), G=F570 x Z3; use marked first two free loops a=x1,e=x2 from actual diamond source F(a,e)xZ(c) embedding.',loop_moves=[dict(generator_images=L,inverse=Li,abelianization=ML,legal_steps=['left Nielsen a <- e a','right Nielsen a <- a e']),dict(generator_images=U,inverse=Ui,abelianization=MU,legal_steps=['left Nielsen e <- a e','right Nielsen e <- e a'])],all_other_568_free_and_three_central_generators_fixed=True,actual_cellular_map='Map selected graph edges to the displayed based paths, all other graph edges identically; product identity on T3 preserves the three-skeleton.',nilpotent_quotient='Map a->(1,0,0),e->(0,1,0), all other free and torus generators->identity in integral H3. Both graph moves descend to canonical contact lifts. This quotient is surjective and nonfaithful.',quotient_checks=checks,commutator_word=[1,2,-1,-2],commutator_image=evaluate([1,2,-1,-2]),central_period=1,contact_form='theta=dc-a db; both pullbacks exactly theta',ordered_products=[mm(ML,MU),mm(MU,ML)],horizontal_metric_original=[[2,0],[0,3]],horizontal_metrics_pulled_back=[[[str(x)for x in r]for r in metric(M)]for M in(ML,MU,mm(ML,MU),mm(MU,ML))],full_metric='Horizontal pullback M^T diag(A,B)M plus C theta^2, A,B,C>0; retained cross terms required.',Gamma='For pulled metric F_M^*g, Gamma_pull(f composed F_M,h composed F_M)=Gamma_g(f,h) composed F_M by inverse tensor chain rule. Fixed original diagonal metric is not intertwined.',source_clique_tree_elimination_or_AC_sequence=False,faithful_Heisenberg_into_G=False,original_X3_to_H_nonabelian_identification=False,automatic_promotions=0)
(D/'contact-loop-moves-v1.json').write_text(json.dumps(out,indent=2));print(checks,'actual freegraph moves, contact quotient, noncommuting fullmetrics')
