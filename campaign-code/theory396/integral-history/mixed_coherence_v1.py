from pathlib import Path
from itertools import product,combinations
from collections import defaultdict
import json
D=Path(__file__).parent
# Universal1D maps in unswapped factor-pair order; A=DeltaP, B=(P tensorP)Delta.
def factor(kind,degree,address,m):
 s=m*address
 if degree==0:return {}if kind=='H'else{((0,s),(0,s)):1}
 if kind=='H':return {((1,s+p),(1,s+q)):1 for p in range(m)for q in range(p+1,m)}
 out={}
 for j in range(m):
  keys=[((0,s+j),(1,s+j)),((1,s+j),(0,s+j+1))]if kind=='A'else[((0,s),(1,s+j)),((1,s+j),(0,s+m))]
  for k in keys:out[k]=out.get(k,0)+1
 return out
def clean(z):return{k:v for k,v in z.items()if v}
def boundary(z):
 out=defaultdict(int)
 for key,c in z.items():
  parity=0
  for i,(d,a)in enumerate(key):
   if d:
    for b,sg in[(a+1,1),(a,-1)]:kk=list(key);kk[i]=(0,b);out[tuple(kk)]+=c*sg*(-1)**parity
   parity+=d
 return clean(out)
def add(a,b,sg=1):
 out=defaultdict(int,a)
 for k,v in b.items():out[k]+=sg*v
 return clean(out)
def evaluate(kinds,cell,m):
 out={():1};parity=0;sg=1
 for kind,(degree,addr)in zip(kinds,cell):
  if kind=='H':sg*=(-1)**parity
  parity+=degree;f=factor(kind,degree,addr,m)
  out={a+b:c*d for a,c in out.items()for b,d in f.items()}
 return {a:c*sg for a,c in out.items()}
def inputboundary(cell):
 return boundary({cell:1})
def homd(kinds,cell,m):
 z=boundary(evaluate(kinds,cell,m));degree=kinds.count('H')
 for c,sg in inputboundary(cell).items():z=add(z,evaluate(kinds,c,m),-(-1)**degree*sg)
 return z
def cubefaces(kinds,cell,m):
 z={};j=0
 for i,k in enumerate(kinds):
  if k=='H':
   for v,sg in[('A',1),('B',-1)]:q=list(kinds);q[i]=v;z=add(z,evaluate(q,cell,m),(-1)**j*sg)
   j+=1
 return z
def reduce(z,chars):
 out=defaultdict(int)
 for key,c in z.items():
  out[tuple((d,a%3)for d,a in key)]+=c*__import__('math').prod(chars[i]**(a//3)for i,(d,a)in enumerate(key))
 return clean(out)
checks=0;third=[];fourth=[]
for m in[2,3]:
 for degrees in product([0,1],repeat=4):
  if sum(degrees)>3:continue
  cell=tuple(zip(degrees,[0,1,2,0]))
  for kinds in product('ABH',repeat=4):
   lhs=homd(kinds,cell,m);rhs=cubefaces(kinds,cell,m);assert lhs==rhs;checks+=1
   if kinds.count('H')>=3 and sum(degrees)==3:
    for signs in product([-1,1],repeat=4):
     chars=tuple(v for sg in signs for v in[sg,-sg]);assert reduce(lhs,chars)==reduce(rhs,chars)
    if lhs:third.append(dict(m=m,kinds=kinds,input_degrees=degrees,output_terms=len(evaluate(kinds,cell,m)),six_face_terms=len(lhs)))
# Parameter4cube exists even though H^4 evaluates0 on original<=3cells; its Hom differential has four-face3coherenceexactly.
for c in product([0,1],repeat=4):
 if sum(c)<=3:
  cell=tuple(zip(c,[0,1,2,0]));assert homd(('H',)*4,cell,2)==cubefaces(('H',)*4,cell,2)=={};fourth.append(c)
out=dict(schema='Theory396Tensor4MixedCoherence-v1',tests=[16,46,53],differential_checks=checks,actual_third_comparisons=third,degree4_parameter_checks=len(fourth),formula='For each faceword in{A,B,H}^4 use thegradedtensor ofthefour literal1D maps, withKoszul sign(-1)^(sum_{i:kind_i=H}sum_{j<i}inputdegree_j). Its Homdifferentialis thealternatingcubeboundary replacing eachH byA-B. Thus anadjacent-ordering differenceisdelta(H_i tensorH_j), andthethirdmixedhomotopyhasthesix actualsecondcomparisons asboundary.',coefficient_guard='Each pair outputfactor retains itsindependent signcharacter; theinputcharacteris theproduct raisedtom. Reduction ontheuniversalcover is performed onlyaftertheintegeridentity. Productcharacterand even-power sourcechange arekept.',fourth_guard='Onliteral3skeleton theH^4 component vanishes bydegree, whileits third-faceboundaryvanishes exactly. This proves thisparametercube coherence; itdoesnotclaim arbitrarybar3associativity or allA_infinityoperations.',hostile='Replacing H by0 fails alreadytheinherited0cup1example; forgetting theKoszul factor flipsmixeddegree2/3faces.',actual_original_marks='Theconstructionusestheoriginaladdressedcellchains. Pair withtheliteral84integraldualsafterthemiddleshuffle; no newgeometricperiods are inferredfromcoordinatecounts.',automatic_promotions=0)
(D/'mixed-third-coherence-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(checks,'Homdifferential identities, nonzero third',len(third))
