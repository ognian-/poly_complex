from pathlib import Path
from itertools import product
from collections import defaultdict
import json,sys
sys.dont_write_bytecode=True
R=Path.cwd(); O=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly')); import theory348_integral as C
def tidy(x):return {k:v for k,v in x.items() if v}
def circle(m,r,degree):
 a=[[0]*3 for _ in range(3)]
 for v in range(3):
  if degree==0:a[(m*v)%3][v]=r**((m*v)//3)
  elif m>=0:
   for t in range(m*v,m*(v+1)):a[t%3][v]+=r**(t//3)
  else:
   for t in range(m*(v+1),m*v):a[t%3][v]-=r**(t//3)
 return a
def mm(a,b):return [[sum(a[i][k]*b[k][j] for k in range(3)) for j in range(3)]for i in range(3)]
def D(r):
 a=[[-int(i==j)for j in range(3)]for i in range(3)]
 for v in range(3):a[(v+1)%3][v]+=r if v==2 else 1
 return a
def d(n,c,rho):
 z=defaultdict(int)
 for a,w in c.items():
  v,I=C.decode_cell(n,a)
  for k,ax in enumerate(I):
   J=I[:k]+I[k+1:];vv=tuple((x+int(j==ax))%3 for j,x in enumerate(v));s=(-1)**k
   z[C.cell_address(vv,J)]+=w*s*(rho[ax]if v[ax]==2 else 1);z[C.cell_address(v,J)]-=w*s
 return tidy(z)
def F(n,c,m,rho):
 tables=[circle(m[a],rho[a],int(a in I))for a in range(4)for I in []]
 z=defaultdict(int)
 for a,w in c.items():
  v,I=C.decode_cell(n,a);ts=[circle(m[j],rho[j],int(j in I))for j in range(4)]
  opts=[[(u,ts[j][u][v[j]])for u in range(3)if ts[j][u][v[j]]]for j in range(4)]
  for row in product(*opts):
   vv=tuple(x[0]for x in row);b=w
   for _,x in row:b*=x
   z[C.cell_address(vv,I)]+=b
 return tidy(z)
rho=(-1,1,1,1);circle_checks=[]
for m,n,r in product(range(-5,6),range(-5,6),[-1,1]):
 for deg in [0,1]:assert mm(circle(m,r,deg),circle(n,r**m,deg))==circle(m*n,r,deg)
 assert mm(D(r),circle(m,r,1))==mm(circle(m,r,0),D(r**m))
 circle_checks.append(dict(m=m,n=n,target_character=r,source_character=r**(m*n),orientation='reverse'if m<0 else 'constant'if m==0 else 'forward'))
vectors=[(-2,3,0,1),(0,0,0,0),(-1,-1,-1,-1),(2,2,2,2),(3,-2,1,-1)]
native=[]
for m in vectors:
 source=tuple(r**k for r,k in zip(rho,m));count=0
 for n in range(1,4):
  for a in range(C.CELL_COUNTS[n]):
   assert d(n,F(n,{a:1},m,rho),rho)==F(n-1,d(n,{a:1},source),m,rho);count+=1
 native.append(dict(multidegree=m,source_character=source,all_native_column_checks=count))
compositions=[]
for m,n in [((-2,1,2,1),(3,-1,0,2)),((2,2,2,2),(-1,-1,-1,-1)),((0,0,0,0),(3,2,1,-1))]:
 middle=tuple(r**k for r,k in zip(rho,m));mn=tuple(a*b for a,b in zip(m,n));count=0
 for degree in range(4):
  for a in range(C.CELL_COUNTS[degree]):
   assert F(degree,F(degree,{a:1},n,middle),m,rho)==F(degree,{a:1},mn,rho);count+=1
 compositions.append(dict(first=n,second=m,composite=mn,all_native_column_checks=count))
# Actual cube-boundary spheres in universal cover; no fourth cell attached.
def sphere(v):
 z={}
 for a in range(4):
  I=tuple(j for j in range(4)if j!=a);vv=tuple(x+int(j==a)for j,x in enumerate(v));z[(vv,I)]=(-1)**a;z[(v,I)]=-(-1)**a
 return z
def universal_d(c):
 z=defaultdict(int)
 for (v,I),w in c.items():
  for k,a in enumerate(I):
   J=I[:k]+I[k+1:];vv=tuple(x+int(j==a)for j,x in enumerate(v));z[(vv,J)]+=w*(-1)**k;z[(v,J)]-=w*(-1)**k
 return tidy(z)
B=sphere((0,0,0,0));TB=sphere((1,0,0,0));difference=defaultdict(int,TB)
for k,v in B.items():difference[k]-=v
difference=tidy(difference);assert difference and not universal_d(difference)
def project(c,rho):
 z=defaultdict(int)
 for (v,I),w in c.items():
  b=w
  for a in range(4):b*=rho[a]**(v[a]//3)
  z[C.cell_address(tuple(x%3 for x in v),I)]+=b
 return tidy(z)
# One full axis loop translates by THREE subcells, not one.
LB=sphere((3,0,0,0));LD=defaultdict(int,LB)
for k,v in B.items():LD[k]-=v
LD=tidy(LD);assert LD and not universal_d(LD)
assert project(LD,(1,1,1,1))=={}
assert project(LB,rho)=={a:-v for a,v in project(B,rho).items()}
fixed_even_defect=[[a-b for a,b in zip(x,y)]for x,y in zip(mm(D(-1),circle(2,-1,1)),mm(circle(2,-1,0),D(-1)))];assert any(any(row)for row in fixed_even_defect)
out=dict(schema='Theory370MarkedCharacterIntegralPowers-v1',status='PASS',automatic_promotions=0,circle_rows=circle_checks,actual_native_column_maps=native,actual_native_composition_maps=compositions,all_integer_proof='Integer directed intervals concatenate and reverse with the local-system deck factor r^floor(t/3); partitioning degree mn into n directed degree-m paths proves F_m(r)F_n(r^m)=F_mn(r) for every m,n in Z. Tensor products retain increasing-axis orientations.',fixed_character_even_defect=fixed_even_defect,whisker=dict(actual_base_loop='three subcells on axis0',universal_nonzero_difference=[dict(vertex=v,axes=I,coefficient=c)for (v,I),c in LD.items()],ordinary_projection_zero=True,signed_projection='-2B0',based_pi3_not_ordinary_homology=True,native_square_debt='Actual chosen Q return/marked path transport and non-scalar three-cell insertions; these X maps alone do not repair naive Q scalar naturality.'),no_C4_attached=True,full95_return_constructed=False,native_interpreter_supplied=False)
(O/'marked-powers-receipt-v1.json').open('x').write(json.dumps(out,sort_keys=True,indent=2)+'\n');print('PASS character-indexed allinteger proof; five fullnative powers; three fullnative compositions; actual basedwhisker separation')
