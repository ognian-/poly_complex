"""Actual Q2-building closed star with the original parahoric sign."""
from pathlib import Path
from itertools import product
from collections import Counter
import json
from sage.all import matrix,vector,GF
D=Path(__file__).resolve().parent;F=GF(2);V=[v for v in product(range(2),repeat=3)if any(v)];ix={v:i for i,v in enumerate(V)};apex=14
cells={0:[(i,)for i in range(15)],1:[(i,7+j)for i,v in enumerate(V)for j,w in enumerate(V)if sum(a*b for a,b in zip(v,w))%2==0]+[(14,i)for i in range(14)]};cells[2]=[(14,*e)for e in cells[1]if 14 not in e];indices={k:{c:i for i,c in enumerate(v)}for k,v in cells.items()}
G=[]
for a in product(range(2),repeat=9):
 M=matrix(F,3,3,a)
 if M.det()!=1 or tuple(map(int,M.column(0)))!=(1,0,0):continue
 W=[(1,0),(0,1),(1,1)];perm=[W.index(tuple(map(int,M[1:3,1:3]*vector(F,w))))for w in W];sg=(-1)**sum(perm[i]>perm[j]for i in range(3)for j in range(i+1,3));vp=[ix[tuple(map(int,M*vector(F,v)))]for v in V]+[7+ix[tuple(map(int,M.inverse().transpose()*vector(F,v)))]for v in V]+[14];G.append((M,sg,vp))
assert len(G)==24 and set(sg for _,sg,_ in G)=={-1,1}
def bd(c):return {c[:i]+c[i+1:]:(-1)**i for i in range(len(c))}if len(c)>1 else{}
def h(c):return {}if 14 in c else{(14,*c):1}
def plus(*zs):
 d=Counter()
 for z,a in zs:
  for c,v in z.items():d[c]+=a*v
 return{k:v for k,v in d.items()if v}
checks=0
for k,cs in cells.items():
 for c in cs:
  lhs=plus(*[(bd(x),v)for x,v in h(c).items()],*[(h(x),v)for x,v in bd(c).items()]);rhs={c:1}if k else plus(({c:1},1),({(14,):1},-1));assert lhs==rhs;checks+=1
  for _,sg,vp in G:
   action=tuple(vp[v]for v in c)
   assert {tuple(vp[v]for v in x):sg*v for x,v in h(c).items()}=={x:sg*v for x,v in h(action).items()}
orbits=[]
for k,cs in cells.items():
 todo=set(cs);out=[]
 while todo:
  c=min(todo);orb={tuple(vp[v]for v in c)for _,_,vp in G};torsion=any(tuple(vp[v]for v in c)==c and sg==-1 for _,sg,vp in G);todo-=orb;out.append(dict(representative=c,size=len(orb),Z_module='Z/2'if torsion else'Z'))
 orbits.append(dict(degree=k,orbits=out))
out=dict(schema='Theory386ActualSignedBuildingStar-v1',source='ClosedstaroflatticeZ2^3intheaffineSL3(Q2)building;linkistheFano sphericalbuilding',stabilizer_reduction='FirstcolumnparabolicinSL3(F2)',group_order=24,character='SignofGL2(F2)permutationofthree nonzerovectors',cell_counts={k:len(v)for k,v in cells.items()},cone_contraction_checks=checks,contraction='h[sigma]=[apex,sigma]unlessapexalreadyoccurs;dh+hd=Id-sectionaugmentation;equivariantwithretainedsign',coinvariant_chain_modules=orbits,homology_over_Z=['Z/2',0,0],changed_coefficients=[dict(ring='Z/14',H0='Z/2',higher=0,transpose7_kernel=0,transpose7_cokernel=0),dict(ring='F7',H0=0,higher=0,transpose7_kernel=0,transpose7_cokernel=0),dict(ring='F2',H0='F2',higher=0,transpose7_kernel=0,transpose7_cokernel=0)],scalar_Z14_hostile='Abstractmultiplication7onZ14haskernelorder7;thatmoduleisnottheactualsignedbuildingstarcoinvariantH0.',whole_building_nonclaim='Theexplicitcheckeristheinvariantclosedstar. Extendingtheequivariantcontractiontotheentireunboundedbuildingrequiresitsowncellularcomparison.',arithmetic_functor='Theframedcocharacterdiag(z,z^-1,1)alreadydefinedoverQextendsalongz=2^n directlytoQ2latticesdiag(2^n,2^-n,1)Z2^3;thisisarestrictedQ-modelconstructor,notbasechanginganarbitrarycomplexbundle.',automatic_promotions=0,native_composable=False)
(D/'building-cone-v1.json').write_text(json.dumps(out,indent=2));print('actualstar',checks,'cells; coinvariantH0=Z/2')
