from sage.all import ZZ, QQ, matrix, vector
import json
from pathlib import Path
G=[(a,b) for b in range(2) for a in range(4)]
def mul(x,y):
 a,b=x;c,d=y
 return((a+(-1)**b*c)%4,(b+d)%2)
def product(x,y):
 z=[ZZ(0)]*8
 for i,a in enumerate(x):
  for j,b in enumerate(y):z[G.index(mul(G[i],G[j]))]+=a*b
 return vector(ZZ,z)
aug=[]
for i in range(1,8):
 z=[0]*8;z[i]=1;z[0]=-1;aug.append(vector(ZZ,z))
from sage.modules.free_module_integer import IntegerLattice
from sage.all import FreeModule
M=FreeModule(ZZ,8)
A=M.submodule(aug)
out=[]
for degree in range(1,9):
 den=[i for i in range(8) if vector(ZZ,[-1 if j==0 else (1 if j==i else 0) for j in range(8)]) in A] # identity separately
 den=[0]+[i for i in range(1,8) if aug[i-1] in A]
 print('n',degree,'rank',A.rank(),'D',[(G[i]) for i in den],flush=True)
 nxt=M.submodule([product(x,y) for x in A.basis() for y in aug])
 # quotient invariants via coordinate basis
 rel=matrix(ZZ,[A.coordinate_vector(v) for v in nxt.basis()])
 inv=rel.smith_form(transformation=False).diagonal()
 print('grades',list(inv),flush=True)
 out.append({'n':degree,'basis':[list(map(int,v)) for v in A.basis()],'dimension_subgroup_indices':den,'graded_smith_diagonal':list(map(int,inv))})
 A=nxt
Path('campaign-code/theory360/group-higher/d8-exploration.json').write_text(json.dumps(out,indent=2)+'\n')
