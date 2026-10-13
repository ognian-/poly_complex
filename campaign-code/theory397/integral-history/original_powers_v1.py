from pathlib import Path
from itertools import product,combinations
from collections import defaultdict
from fractions import Fraction as Q
import sys,json,gzip
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).parent
chars=list(product([-1,1],repeat=4))
def clean(a):return{k:v for k,v in a.items()if v}
def reducecell(v,axes,chi):
 sign=1
 for a,c in zip(v,chi):sign*=c**(a//3)
 return C.cell_address(tuple(a%3 for a in v),axes,C.COMPLETED),int(sign)
def bd(k,z,chi):
 out=defaultdict(int)
 if k==0:return {}
 for a,q in z.items():
  v,axes=C.decode_cell(k,a,C.COMPLETED)
  for j,i in enumerate(axes):
   ax=tuple(t for t in axes if t!=i);vv=list(v);vv[i]+=1;b,s=reducecell(vv,ax,chi);out[b]+=q*s*(-1)**j;b,s=reducecell(v,ax,chi);out[b]-=q*s*(-1)**j
 return clean(out)
def power(k,z,m,chi):
 out=defaultdict(int)
 for a,q in z.items():
  v,axes=C.decode_cell(k,a,C.COMPLETED);choices=[]
  for i in range(4):
   if i not in axes:choices.append([m*v[i]])
   elif m>0:choices.append(list(range(m*v[i],m*(v[i]+1))))
   else:choices.append(list(range(m*(v[i]+1),m*v[i])))
  for vv in product(*choices):b,s=reducecell(vv,axes,chi);out[b]+=q*s*((-1)**k if m<0 else 1)
 return clean(out)
checks=0;maps=[];labels=C.top_labels();dual=C.top_dual();basis=C.top_basis()
for m in[-2,-1,2,3]:
 for chi in chars:
  source=tuple(x**m for x in chi)
  for k in[1,2,3,4]:
   for a in range(C.CELL_COUNTS[k]):assert bd(k,power(k,{a:1},m,chi),chi)==power(k-1,bd(k,{a:1},source),m,chi);checks+=1
 P=[[C.evaluate(dual[l],power(3,basis[b],m,(1,)*4))for b in labels]for l in labels]
 # Primitive torus triples scale m³; residue can contribute to a torus column depending on chosen representative.
 for j,b in enumerate(labels):
  if b[0]=='boundary':assert all(P[i][j]==0 for i,l in enumerate(labels)if l[0]=='torus')
 for i,l in enumerate(labels):
  if l[0]=='torus':assert [P[i][j]for j,b in enumerate(labels)if b[0]=='torus']==[m**3*int(l==b)for b in labels if b[0]=='torus']
 maps.append(dict(m=m,top84=P,lower_cohomology_scalar=[1,m,m*m],geometric_multiplication_preimage_punctures=81*abs(m)**4,extra_preimages=81*(abs(m)**4-1)))
# Composition is literal on universal oriented intervals, survives every character.
for m,n in[(2,3),(-1,2),(-2,-1)]:
 for chi in chars:
  for k in range(4):
   for a in [0,C.CELL_COUNTS[k]-1]:
    lhs=power(k,power(k,{a:1},n,tuple(x**m for x in chi)),m,chi);rhs=power(k,{a:1},m*n,chi);assert lhs==rhs
out=dict(schema='Theory397OriginalFullSignedGeometricPower-v1',tests=[2,3,7,16,39,42,46,55],all_signed_cell_boundary_checks=checks,full_graded_maps=maps,actual_U_map='U --r--> X --cellular P_m--> X --i--> U. Since ri=id_X, these maps compose strictly for integral nonzero powers at the topological receiver. Every original signed attaching boundary is checked in degrees1..4 with target chi and source chi^m.',geometric_guard='The algebraic isogeny[m] does not restrict U->U when |m|>1: its preimage of81punctures has81|m|^4points, many lying inside U. Thus this actual topological map must not be relabelled the restriction of[m] or a smooth algebraic U endomorphism.',nonunit_factorization='On pi1=Z4 the map is multiplication m. The identity factorization through e0 and-e0 has no lift when |m|>1; higher chain validity does not repair this Conduche obstruction.',cup='The topological map induces a cup-ring map. Lower torus exterior classes scale m^k; all80 residue columns retain the exact full84matrix. An independent metric/domain comparison is needed because iP_mr is piecewise continuous rather than a smooth isometry.',automatic_promotions=0)
with gzip.open(D/'original-full-signed-powers-v1.json.gz','wt')as f:json.dump(out,f,sort_keys=True)
print('signedcellchecks',checks,'full84maps',len(maps),flush=True)
