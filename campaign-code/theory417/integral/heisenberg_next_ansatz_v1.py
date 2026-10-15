from sage.all import *
from pathlib import Path
from random import Random
from itertools import product
import json
D=Path(__file__).parent;ns={};p=Path(D/'heisenberg_coherence_v1.py').read_text();exec(p[p.index('def mul('):p.index('P=PolynomialRing')],ns);alpha,theta,C,D7,mul= [ns[k]for k in ['alpha','theta','C','primitive','mul']]
mons=[p for p in product(range(5),repeat=4)if sum(p)<=4]
def v(g):
 a=prod(alpha(g[2*i],g[2*i+1])for i in range(4));ys=[g[2][1]+g[3][1],g[4][1]+g[5][1],g[6][1]+g[7][1],g[8][1]]
 return vector(QQ,[a*prod(QQ(y)**e for y,e in zip(ys,m))for m in mons])
def dv(g):
 z=v(g[1:])+v(g[:-1])
 for i in range(9):z+=(-1)**(i+1)*v(g[:i]+(mul(g[i],g[i+1]),)+g[i+2:])
 return z
def obs(g):return D7(*g[:7])*theta(*g[7:])+C(*g[:5])*C(*g[5:])+theta(*g[:3])*D7(*g[3:])
rng=Random(4171);rows=[];rhs=[]
for k in range(180):
 g=tuple(tuple(ZZ(rng.randint(-2,2))for _ in range(3))for _ in range(10));rows.append(dv(g));rhs.append(obs(g))
M=matrix(QQ,rows);b=vector(QQ,rhs);r=M.rank();rr=M.augment(matrix(b).T).rank();out={'rank':r,'augmented_rank':rr,'monomials':mons};print('ranks',r,rr,flush=True)
if r==rr:
 sol=M.solve_right(b);out['solution']=list(map(str,sol));print([(m,str(c))for m,c in zip(mons,sol)if c],flush=True)
 for k in range(300):
  g=tuple(tuple(ZZ(rng.randint(-5,5))for _ in range(3))for _ in range(10));assert dv(g)*sol==obs(g)
(D/'heisenberg-next-ansatz-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
