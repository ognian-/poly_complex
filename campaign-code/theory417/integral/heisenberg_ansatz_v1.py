from sage.all import *
from pathlib import Path
from random import Random
from itertools import product
import json
D=Path(__file__).parent
src=Path('campaign-code/theory415/integral-history/heisenberg_diagonal_v1.py').read_text();ns={};exec(src[src.index('def mul('):src.index('Gs=')],ns)
alpha,theta,C,delta=[ns[k]for k in ['alpha','theta','primitive','delta']]
mons=[p for p in product(range(4),repeat=3) if sum(p)<=3]
def v(g):
 a=alpha(g[0],g[1])*alpha(g[2],g[3])*alpha(g[4],g[5]);ys=[g[2][1]+g[3][1],g[4][1]+g[5][1],g[6][1]]
 return vector(QQ,[a*prod(QQ(y)**e for y,e in zip(ys,m))for m in mons])
def dv(g):
 z=v(g[1:])+v(g[:-1])
 for i in range(7):z+=(-1)**(i+1)*v(g[:i]+(ns['mul'](g[i],g[i+1]),)+g[i+2:])
 return z
rng=Random(417);rows=[];rhs=[]
for k in range(150):
 g=tuple(tuple(rng.randint(-2,2)for _ in range(3))for _ in range(8));rows.append(dv(g));rhs.append(C(*g[:5])*theta(*g[5:])+theta(*g[:3])*C(*g[3:]))
M=matrix(QQ,rows);b=vector(QQ,rhs);r=M.rank();rr=M.augment(matrix(b).T).rank();out={'rank':r,'augmented_rank':rr,'monomials':mons}
if r==rr:
 sol=M.solve_right(b);print(sol,flush=True);out['solution']=list(map(str,sol));
 for k in range(1000):
  g=tuple(tuple(rng.randint(-5,5)for _ in range(3))for _ in range(8));assert dv(g)*sol==C(*g[:5])*theta(*g[5:])+theta(*g[:3])*C(*g[3:])
else:print('NO ANSATZ',r,rr,flush=True)
(D/'heisenberg-ansatz-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
