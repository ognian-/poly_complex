"""Global Gysin CDGA for the actual81point CM3 blowup and original cochain comparison."""
from sage.all import *
from pathlib import Path
from itertools import product,combinations
import json,sys
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(R/'apoly'));import theory348_integral as C
N=81
basis=[('t',m)for m in range(16)]+[(q,i)for q in['u','e','v']for i in range(N)]
def deg(a):return int(a[1]).bit_count()if a[0]=='t'else dict(u=1,e=2,v=3)[a[0]]
def mul(a,b):
 if a==('t',0):return (1,b)
 if b==('t',0):return (1,a)
 qa,i=a;qb,j=b
 if qa==qb=='t':
  if i&j:return None
  sg=(-1)**sum(bool(i&(1<<x))and bool(j&(1<<y))for x in range(4)for y in range(x))
  return(sg,('t',i|j))
 if i==j and qa==qb=='e':return(-1,('t',15))
 if i==j and{qa,qb}=={'u','e'}:return(-1,('v',i))
 return None

def diff(a):
 q,i=a
 if q=='u':return(1,('e',i))
 if q=='v':return(1,('t',15))
 return None

def scale(t,s):return None if t is None or s==0 else(t[0]*s,t[1])
def mm(t,a,left=False):return None if t is None else scale(mul(a,t[1])if left else mul(t[1],a),t[0])
def dd(t):return None if t is None else scale(diff(t[1]),t[0])
def asdict(*ts):
 z={}
 for t in ts:
  if t:z[t[1]]=z.get(t[1],0)+t[0]
 return{k:v for k,v in z.items()if v}
checks=0
for a,b in product(basis,repeat=2):
 assert mul(a,b)==scale(mul(b,a),(-1)**(deg(a)*deg(b)))
 assert asdict(dd(mul(a,b)))==asdict(mm(diff(a),b),scale(mm(diff(b),a,True),(-1)**deg(a)))
 checks+=1
# Only totaldegree<=4 can have nonzero products; all higher products vanish.
ass=0
positive=[x for x in basis if deg(x)>0]
for a,b,c in product(positive,repeat=3):
 if deg(a)+deg(b)+deg(c)>4:continue
 assert mm(mul(a,b),c)==mm(mul(b,c),a,True),(a,b,c);ass+=1
bydeg={k:[x for x in basis if deg(x)==k]for k in range(5)}
dm={k:matrix(ZZ,len(bydeg[k+1]),len(bydeg[k]),lambda i,j:int(diff(bydeg[k][j])==(1,bydeg[k+1][i])))for k in range(4)}
ranks=[dm[k].rank()for k in range(4)];betti=[len(bydeg[k])-(ranks[k-1]if k else 0)-(ranks[k]if k<4 else 0)for k in range(5)];assert betti==[1,4,6,84,0]
# Comparison to the actual original retained cubical complex, all coefficients explicit.
# Compact torus forms are constant dx_i/3, each has period1.
log=json.load(open(R/'campaign-code/theory431/integral-history/log-blowup-output-v2.json'))
Beta=matrix(QQ,log['actual_cochain_F2_basis'][2:]);assert Beta.nrows()==80 and Beta.ncols()==324
counts=C.CELL_COUNTS[:4]
def image(a):
 k=deg(a)
 if k==4:return vector(QQ,0)
 out=vector(QQ,counts[k]);q,i=a
 if q=='t':
  axes=tuple(j for j in range(4)if i&(1<<j))
  for j in range(counts[k]):
   v,aa=C.decode_cell(k,j)
   if tuple(aa)==axes:out[j]=QQ(-1 if i&1 else 1)/3**k
 elif q=='v'and i>0:out=-Beta.row(i-1)
 return out
bound={k:matrix(QQ,counts[k-1],counts[k],{(i,j):v for j,col in enumerate(C.boundary_columns(k))for i,v in col.items()},sparse=True)for k in[1,2,3]}
for a in basis:
 k=deg(a)
 if k>=4:continue
 lhs=bound[k+1].T*image(a)if k<3 else vector(QQ,0);da=diff(a);rhs=da[0]*image(da[1])if da else zero_vector(QQ,len(lhs));assert lhs==rhs
# Pairing with actual original marked generators verifiesquasi-isomorphism without rank-only identification.
periods={}
for k in[0,1,2]:
 srcs=[('t',sum(1<<i for i in aa))for aa in combinations(range(4),k)];cycles=[C.coordinate_inclusion(k,{aa:1})for aa in combinations(range(4),k)]
 pp=matrix(QQ,[[sum(image(a)[j]*v for j,v in z.items())for z in cycles]for a in srcs]);assert pp==diagonal_matrix(QQ,[-1 if a[1]&1 else 1 for a in srcs]);periods[k]=[[str(x)for x in r]for r in pp]
labels=C.top_labels(0);cycles=C.top_basis(0);h3=[('t',m)for m in range(16)if int(m).bit_count()==3]+[('v',j)for j in range(1,N)]
PP=matrix(QQ,[[sum(image(a)[j]*v for j,v in cycles[l].items())for l in labels]for a in h3]);assert PP.rank()==84
# The source's degree3 representatives v_j-v_0 map to Beta_j becauseimage(v0)=0.
changed=[]
for seed in[7,19,31]:
 cc=vector(ZZ,[((seed*(i+1))%23)-11 for i in range(84)]);vals=cc*PP;assert bool(vals);changed.append(dict(seed=seed,source_H3_coefficients=list(cc),original84_periods=list(map(str,vals)),cochain_denominator=int(lcm([image(a).denominator()for a in h3]))))
hostile=mul(('u',1),('e',1));assert hostile==(-1,('v',1))and image(('u',1))==0 and image(('e',1))==0 and image(('v',1))!=0
out=dict(schema='Theory432ActualGlobalGysinCDGA-v1',status='PASS',source='Morgan1978 Theorem10.1;1986correction checked',receiver='Blowup of actual compactCM3 abelian surface atall81 originalpunctures, withdisjoint exceptionalP1 divisors',basis_dimensions=[len(bydeg[k])for k in range(5)],differential_ranks=ranks,betti=betti,all_basis_Leibniz_and_graded_commutativity_checks=checks,all_relevant_positive_basis_associativity_checks=ass,generators=dict(t='Exterior algebra on four compactdegree1 generators, topomega',u='81degree1 boundarygenerators',e='81degree2exceptionalclasses',v='81degree3 shiftedexceptionalpointclasses'),relations=['d u_i=e_i','d v_i=omega','e_i e_j=-delta_ij omega','u_i e_j=-delta_ij v_i','allotherpositiveexceptionalproductszero','u_i u_j=0'],integral_CDGA_formulas=True,orientation_guard="t1=-originaldx0, remainingti=originaldxi, henceomega haspositivecomplexorientation; sourcev_j-v0 maps to -Beta_j inoriginalresidueorientation",rational_geometric_model_authority='Noncanonical rational minimalmodel equivalence underMorgan10.1; integralformulas do not establish an integralhomotopy model.',original_cochain_comparison=dict(all_degrees_chain_map=True,compact_forms='constant(-1 ifaxis0present else1)/3^k; firstgenerator reversed to match the actualcomplexorientation',puncture_images='v0->0;vj->-Beta_j; complexresidueorientation is oppositeoriginalrealorientation',actual_marked_H3_period_matrix=[[str(x)for x in r]for r in PP],determinant=str(PP.det()),rank=84,changed_cochains=changed,quasi_isomorphism='Actualmarkedperiodpairing inallnonzero degrees and known torsionfree originalhomology',multiplicativity_hostile='u1*e1=-v1 maps to +Beta1!=0, while bothfactorimageszero',strict_DGA_map=False),remaining='Globalfiltered logCech/deRham zigzag to the original cubical cochains and coherent higherproducts; source rationalmodel is noncanonical. Doesnotidentify original95/V/C49/CM15mixedopen.',automatic_promotions=0)
(D/'gysin-model-output-v2.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS globalGysin',betti,'H3marked det',PP.det(),'pairs',checks,'triples',ass,flush=True)
