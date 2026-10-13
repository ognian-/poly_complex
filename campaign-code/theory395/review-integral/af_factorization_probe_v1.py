from pathlib import Path
import sys,json
from itertools import product
from math import gcd
from functools import reduce
from sage.all import matrix,ZZ,QQ,vector,DiGraph
sys.path.insert(0,'campaign-code/theory393/root');from phase_prefix_inclusions_v1 import ros,mass,lam
D=Path(__file__).parent
verts=list(product(ros[0][0],ros[1][0]));ix={v:i for i,v in enumerate(verts)};A=matrix(ZZ,35)
for v in verts:
 for e in ros[0][1]:
  for f in ros[1][1]:
   if e[0]==v[0] and f[0]==v[1]:A[ix[v],ix[e[1],f[1]]]+=1
C=A**3; comps=sorted(DiGraph(C).strongly_connected_components(),key=lambda x:min(x));out=[]
for ids in comps:
 ids=sorted(ids);B=C.matrix_from_rows_and_columns(ids,ids);row=B.row(0);q=reduce(gcd,map(int,row));s=vector(ZZ,[a//q for a in row]);r=vector(ZZ,[B[i,0]//s[0] for i in range(len(ids))]);assert matrix(ZZ,len(ids),len(ids),lambda i,j:r[i]*s[j])==B and r*s==6
 m=[mass[0][verts[i][0]]*mass[1][verts[i][1]] for i in ids];rat=[m[i]/r[i] for i in range(len(ids))];assert len(set(rat))==1
 out.append(dict(vertex_indices=ids,vertices=[verts[i] for i in ids],r=list(r),s=list(s),dot=int(r*s),constant_PF_mass_over_r=str(rat[0]),finite_center_mixing=B!=6*matrix.identity(ZZ,len(ids)),block=list(map(list,B.rows()))))
(D/'af-factorization-probe-v1.json').write_text(json.dumps(dict(schema='Theory395AFRankOneInterleavingProbe-v1',phase_blocks=out,guard='Exact multiplicity factorization only; actual path-bijection matrix units and conditional-state insertion not constructed here.',automatic_promotions=0),indent=2,default=str)+'\n');print([(len(x['r']),x['r'],x['s']) for x in out])
