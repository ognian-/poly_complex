"""Actual W1 absolute de Rham complex as finite free F3[t^3]-module."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;k=GF(3)
def complex_for(m):
 # t^i x^j for i=0,1,2 over k[t^3]. m not divisible by3 kills x^(m-1)dx.
 a0=[(i,j,0)for i in range(3)for j in range(m)]
 a1=[(i,j,1)for i in range(3)for j in range(m)]+[(i,j,2)for i in range(3)for j in range(m-(m%3!=0))]
 a2=[(i,j,3)for i in range(3)for j in range(m-(m%3!=0))]
 def diff(b,out):
  i,j,f=b;v=vector(k,len(out))
  if not f&1 and i and (i-1,j,f|1)in out:v[out.index((i-1,j,f|1))]+=i
  if not f&2 and j and (i,j-1,f|2)in out:v[out.index((i,j-1,f|2))]+=(-1 if f&1 else 1)*j
  return v
 d0=matrix(k,[diff(b,a1)for b in a0]).T;d1=matrix(k,[diff(b,a2)for b in a1]).T
 assert d1*d0==0
 # An explicit cohomology basis using the one-variable tensor decomposition.
 H0=[(0,j,0)for j in range(0,m,3)]
 H1=[(2,j,1)for j in range(0,m,3)]+[(0,j,2)for j in range(2,m-(m%3!=0),3)]
 H2=[(2,j,3)for j in range(2,m-(m%3!=0),3)]
 assert [len(H0),len(H1),len(H2)]==[len(a0)-d0.rank(),len(a1)-d1.rank()-d0.rank(),len(a2)-d1.rank()]
 return [a0,a1,a2],[d0,d1],[H0,H1,H2]
S,ds,hs=complex_for(10);T,dt,ht=complex_for(27)
maps=[]
for deg in range(3):
 M=matrix(k,len(T[deg]),len(S[deg]))
 for j,(i,e,f)in enumerate(S[deg]):
  if f&2:continue # de -> 3delta² ddelta =0, including dt wedge de
  out=(i,3*e,f)
  if out in T[deg]:M[T[deg].index(out),j]=1
 maps.append(M)
assert dt[0]*maps[0]==maps[1]*ds[0] and dt[1]*maps[1]==maps[2]*ds[1]
# Each coefficient-bearing generator d(t^i e^j) maps to d(t^i delta^(3j)); all dt terms are necessary.
checks=0
for i in range(3):
 for j in range(10):
  v=vector(k,len(S[0]));v[S[0].index((i,j,0))]=1
  assert maps[1]*ds[0]*v==dt[0]*maps[0]*v;checks+=1
# Hostile omission of dt fails already d(t)=dt.
v=vector(k,len(S[0]));v[S[0].index((1,0,0))]=1
assert maps[1]*ds[0]*v!=0
# Graded Cartan weights: d iota+iota d=w. Weight3 is0 and cannot be divided out.
assert k(3)==0 and k(2)!=0
# Map explicit H basis, check exact ranks modulo target boundaries.
hr=[]
for deg in range(3):
 cols=[]
 for b in hs[deg]:
  v=vector(k,len(S[deg]));v[S[deg].index(b)]=1;cols.append(maps[deg]*v)
 H=matrix(k,cols).T;bound=matrix(k,len(T[deg]),0)if deg==0 else dt[deg-1]
 rank=bound.augment(H).rank()-bound.rank();hr.append(int(rank))
assert hr==[3,3,0]
rows=[]
# Higher-length coefficient relation is reconstructed as a typed formal basic-form identity.
for a in [1,2,3,4]:
 for j in [1,2,4,5,7,8]:
  rows.append({'a':a,'j':j,'F_dV_ta_xj':f'{a}*[t]^{a-1}*[x]^{j}*d[t] + {j}*[t]^{a}*[x]^{j-1}*d[x]', 'coefficient_correction_required':True,'identity_authority':'Hesselholt4.2-IV plus Leibniz; no quotient order or complete higher-length basis asserted'})
out={'schema':'Theory417ActualBaseDtDeRham-v1','status':'PASS','receiver':'W1 absolute deRham of F3[t,e]/e10 -> F3[t,delta]/delta27, t->t,e->delta³; polynomial t is NOT truncated.','coefficient_ring':'F3[t³]; matrices are constant over this ring','source_module_ranks':list(map(len,S)),'target_module_ranks':list(map(len,T)),'source_cohomology_ranks':list(map(len,hs)),'target_cohomology_ranks':list(map(len,ht)),'cohomology_map_ranks':hr,'source_cohomology_basis':hs,'target_cohomology_basis':ht,'source_differentials':[list(map(list,M.rows()))for M in ds],'target_differentials':[list(map(list,M.rows()))for M in dt],'map_matrices':[list(map(list,M.rows()))for M in maps],'coefficient_differential_checks':checks,'hostile_dt_omission_rejected':True,'hostile_Euler_weight3_division_rejected':True,'higher_length_coefficient_identities':rows,'higher_length_V_correction':'For p=3, j coprime3, V([t]^a [x]^(j-1)d[x])=(3/j)dV([t]^a[x]^j)-(1/j)V(a[t]^(a-1)[x]^j d[t]); deleting the second term is invalid.','new_boundary':'A scalar-only W1 receiver loses nonzero dt classes. The full positive-length polynomial coefficient extension must retain coefficient-bearing basic forms and these corrections before FVR/d closure can be claimed.','nonclaims':['full positive-length polynomial Witt quotient and differential','identification of the seven negative cotangent classes with rank7 W1 H1','derived PD/Nygaard receiver','solid/infinite tower comparison'],'automatic_promotions':0,'native_composable':False}
(D/'witt-base-dt-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS W1 base dt ranks',hr,'sourceH',list(map(len,hs)))
