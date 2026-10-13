from sage.all import *
from sage.libs.gap.libgap import libgap
from itertools import product
from pathlib import Path
import json
D=Path(__file__).parent;F=GF(5);G=[matrix(F,2,2,x)for x in product(range(5),repeat=4)if (x[0]*x[3]-x[1]*x[2])%5==1];keys=[tuple(map(int,g.list()))for g in G];ix={k:i for i,k in enumerate(keys)}
key=lambda g:tuple(map(int,g.list()));A=matrix(F,[[1,2],[0,1]]);B=matrix(F,[[1,0],[2,1]]);C=diagonal_matrix(F,[2,3]);I=identity_matrix(F,120)
L=lambda g:matrix(F,120,120,{(ix[key(g*h)],j):1 for j,h in enumerate(G)})
# Right C4 averaging commutes with the literal left regular action.
e=matrix(F,120,120)
for j,h in enumerate(G):
 for k in range(4):e[ix[key(h*C**k)],j]+=F(4)**-1
assert e*e==e and e.rank()==30
E=e.column_space().basis_matrix().transpose();acts=[E.solve_right(L(g)*E)for g in[A,B]]
assert all(L(g)*E==E*a for g,a in zip([A,B],acts))
module=libgap.GModuleByMats([a.transpose()for a in acts],F)
print('decomposing30',flush=True);dec=libgap.eval("MTX.Indecomposition")(module)
print('decomposition',[(len(z[0]),str(z[1]))[:1]for z in dec],flush=True)
rows=[]
H=diagonal_matrix(F,[1,-1]);coord=lambda z:vector(F,[z[0,0],z[0,1],z[1,0]]);q=matrix(F,[coord(g*H*g.inverse())for g in G]).transpose()
for z in dec:
 Z=matrix(F,z[0].sage()).transpose();inc=E*Z;qs=q*inc
 rows.append(dict(dimension=inc.ncols(),qrank=qs.rank(),basis=[[int(x)for x in r]for r in inc.rows()]))
print([(z['dimension'],z['qrank'])for z in rows],flush=True)
(D/'sl2-projective-decomposition-v1.json').write_text(json.dumps(dict(rows=rows,group=[list(k)for k in keys]),indent=2,default=int)+'\n')
