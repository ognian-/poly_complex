from pathlib import Path
import json,sys
from itertools import product
from sage.all import QQ,ZZ,CyclotomicField,matrix,vector
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'campaign-code/theory436/octic'))
import orbit_core_v1 as core
K,L,R,x,F,z,c,s,D,P=core.setup()
chars,seed=core.terms('S')
labels=list(product(range(2),repeat=3))
phases=[(0,u,0,0,v,w) for u,v,w in labels]
vs=[core.phase_vector('S',p) for p in phases]
def descend(t):
    t=L(t);assert t[1]==0
    return K(t[0])
flat=lambda v:vector(QQ,[descend(t)[j] for t in v for j in range(4)])
M=matrix(QQ,[flat(v) for v in vs]);assert M.rank()==8
actions={}
for a in [1,3,5,7]:
 sig=K.hom([K.gen()**a],K)
 images=[flat([sig(descend(t)) for t in v])for v in vs]
 T=matrix(ZZ,[M.solve_left(row)for row in images]);assert T*T.transpose()==matrix.identity(ZZ,8)
 actions[a]=T
 print('a',a,'trace',T.trace(),'rows',T.rows(),flush=True)
for a in actions:
 for b in actions:assert actions[a]*actions[b]==actions[(a*b)%8]
subgroups=[[1],[1,3],[1,5],[1,7],[1,3,5,7]]
for H in subgroups:
 N=sum((actions[a]for a in H),matrix(ZZ,8,8));I=matrix.identity(ZZ,8)
 constraints=matrix.block([[actions[a]-I for a in H]])
 fixed=constraints.left_kernel().basis_matrix()
 print('H',H,'fixed',fixed.rows(),'trace SNF',N.elementary_divisors(),flush=True)
print('individual class stabilizers',[(label,[a for a,T in actions.items()if T.row(i)==vector(ZZ,[int(j==i)for j in range(8)])])for i,label in enumerate(labels)])
# Exact necessary pairing lattice uses the inherited proved Aoki lattice.
d=json.loads((ROOT/'campaign-code/theory436/octic/orbit-lattice-output-v1.json').read_text())
B=matrix(ZZ,d['relative_saturation']['S_basis_in_Aoki_basis']);GA=matrix(ZZ,d['Aoki']['Gram'])
C=B*GA
from sage.all import gcd
print('cross Aoki Smith',C.elementary_divisors(), 'row gcds',[gcd(row) for row in C.rows()],flush=True)
