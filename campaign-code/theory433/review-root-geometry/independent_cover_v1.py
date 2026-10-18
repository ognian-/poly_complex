from sage.all import *
from itertools import product
from pathlib import Path
import json,time
D=Path(__file__).resolve().parent;R=D.parent/'root';start=time.time()
K=CyclotomicField(12);i=K.gen()**3;z=K.gen()**4;I=identity_matrix(K,2)
q0=diagonal_matrix(K,[i,-i]);q1=matrix(K,[[0,1],[-1,0]]);q2=-q0*q1
q=[I,q0,q1,q2];h=(-I+q0+q1+q2)/2
def freeze(A):
 A=matrix(K,2,2,A.list(),sparse=False);A.set_immutable();return A
forms=list(product((1,-1),range(-1,3),range(3),range(3),range(2)))
mats=[freeze(s*q[j+1]*h**e*z**c*i**f)for s,j,e,c,f in forms]
idx={a:n for n,a in enumerate(mats)};assert len(idx)==144
mult=[[idx[freeze(a*b)]for b in mats]for a in mats];one=idx[freeze(I)]
inv=[idx[freeze(a.inverse())]for a in mats]
def cc(n):return {mult[mult[g][n]][inv[g]]for g in range(144)}
def power(n,k):
 r=one
 for _ in range(k):r=mult[r][n]
 return r
def order(n):return next(k for k in range(1,145)if power(n,k)==one)
def generated(gs):
 seen={one};todo=[one]
 while todo:
  a=todo.pop()
  for b in gs:
   c=mult[a][b]
   if c not in seen:seen.add(c);todo.append(c)
 return seen
branches=[idx[freeze(a)]for a in [h,z*h**2,i*q0,z**2*i*q0]]
classes=list(map(cc,branches));assert list(map(len,classes))==[4,4,6,6]
assert list(map(order,branches))==[3,3,2,6]
for b,C in zip(branches,classes):
 assert C=={n for n,g in enumerate(forms)if g[2:]==forms[b][2:]and order(n)==order(b)}
tuples=[]
for a,b,c in product(*classes[:3]):
 d=inv[mult[mult[a][b]][c]]
 if d in classes[3]:
  assert len(generated([a,b,c]))==144;tuples.append((a,b,c,d))
remaining=set(tuples);sizes=[]
while remaining:
 t=min(remaining);orbit={tuple(mult[mult[g][a]][inv[g]]for a in t)for g in range(144)}
 assert orbit<=remaining;sizes.append(len(orbit));remaining-=orbit
assert len(tuples)==72 and sizes==[12]*6
# GAP builds its own irreducible table from a faithful permutation representation.
gens=[idx[freeze(a)]for a in [q0,q1,h,z*I,i*I]]
P=PermutationGroup([Permutation([mult[g][j]+1 for j in range(144)])for g in gens])
tab=P.character_table();degrees=sorted(int(x)for x in tab.column(0))
assert degrees==[1]*18+[2]*18+[3]*6
# Independently compute all named characters from matrix traces and the adjoint trace.
characters={}
for a,b,eps in product(range(3),range(3),(1,-1)):
 lin=[z**(a*e+b*c)*eps**f for s,j,e,c,f in forms]
 characters[f'linear-a{a}-b{b}-phi{eps}']=(1,lin)
 spin=[z**(a*e+(b-1)*c)*eps**f*A.trace()for A,(s,j,e,c,f)in zip(mats,forms)]
 characters[f'spin-a{a}-b{b}-phi{eps}i']=(2,spin)
for b,eps in product(range(3),(1,-1)):
 characters[f'tetra-b{b}-phi{eps}']=(3,[z**(b*c)*eps**f*(A.trace()**2/A.det()-1)for A,(s,j,e,c,f)in zip(mats,forms)])
assert all(sum(x*y.conjugate()for x,y in zip(v[1],w[1]))==144*(n==m)for n,v in characters.items()for m,w in characters.items())
old=json.loads((R/'cover-hodge-character-output-v1.json').read_text());topo=[]
for g in range(144):
 fixed=0
 for b in branches:
  cyc={power(b,k)for k in range(order(b))}
  fixed+=sum(mult[mult[inv[x]][g]][x]in cyc for x in range(144))//len(cyc)
 topo.append(2+288*(g==one)-fixed)
cw={};all_spectra=0
for row in old['irreducibles']:
 d,ch=characters[row['id']];spec=[];m=QQ(row['id']=='linear-a0-b0-phi1')-d
 for b in branches:
  e=order(b);r=K.gen()**(12//e)
  ns=[ZZ(sum(ch[power(b,t)]*r**(-k*t)for t in range(e))/e)for k in range(e)]
  spec.append(list(map(int,ns)));m+=sum((1-QQ(k)/e)*ns[k]for k in range(1,e))
 assert spec==row['inertia_spectra']and m==row['canonical_multiplicity'];all_spectra+=4
 hm=sum(t*c.conjugate()for t,c in zip(topo,ch))/144
 assert hm==row['H1_complex_multiplicity'];cw[row['id']]=int(m)
assert sum(characters[n][0]*m for n,m in cw.items())==49
factors=json.loads((R/'cover-rational-factors-output-v1.json').read_text())['factors']
active=[];seen=set();spectral_tests=0
for f in factors:
 ids=f['complex_ids'];seen.update(ids);d=f['complex_dimension']
 co=[QQ(x)for x in f['central_projector']]
 expected=[QQ(d)*sum(characters[n][1][inv[g]]for n in ids)/144 for g in range(144)]
 assert co==expected
 # Central element scalar on every irreducible: exact 19x42 full spectrum check.
 for n,(dd,ch)in characters.items():
  scalar=sum(c*x for c,x in zip(co,ch))/dd
  assert scalar==(n in ids);spectral_tests+=1
 multH=old['irreducibles'][next(j for j,r in enumerate(old['irreducibles'])if r['id']==ids[0])]['H1_complex_multiplicity']
 assert f['minimal_factor_dimension']==len(ids)*multH/2
 if multH:active.append({k:v for k,v in f.items()if k!='central_projector'})
assert seen==set(characters) and len(active)==12
assert sum(x['isotypic_abelian_dimension']for x in active)==49
assert [x['character_field']for x in active if x['minimal_factor_dimension']==4]==['Q(zeta12)']*2
F=CyclotomicField(15);T=PolynomialRing(F,'T').gen();assert not(T*T+1).roots()
units=[u for u in range(15)if gcd(u,15)==1];typ={1,2,4,7}
assert [u for u in units if {u*t%15 for t in typ}==typ]==[1]
out=dict(status='INDEPENDENT-EXACT-COVER-CHECKS',construction='Faithful2x2 matrices generate multiplication; GAP permutation-group character table independently confirms degrees. No author normal-form code imported.',group_order=144,GAP_degrees=degrees,inertia_sizes=list(map(len,classes)),product_one_generating=72,inner_orbit_sizes=sizes,checked_inertia_spectra=all_spectra,projector_irreducible_spectral_checks=spectral_tests,active_factors=active,CM15_type_stabilizer=[1],CM15_contains_i=False,source_formula='CandeloriThm3.1 source pullback convention; elliptic cubic sign witness described in advisory',Schur_index_argument='Every spin character contains i via phi trace and any needed zeta3 via eta/z traces; explicit spin matrices therefore lie in the exact character field. Linear and adjoint models also descend.',seconds=time.time()-start,automatic_promotions=0)
(D/'independent-cover-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k not in['active_factors','GAP_degrees']}),flush=True)
