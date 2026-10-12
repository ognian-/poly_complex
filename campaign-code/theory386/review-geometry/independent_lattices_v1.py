"""Independent reconstruction of current geometry certificate inputs; no primary module imports."""
from sage.all import *
from pathlib import Path
from itertools import combinations, combinations_with_replacement, product
import json,gzip,time
P=Path(__file__).resolve().parent;G=P.parent/'geometry';out={};t0=time.time()
def get(n):return json.load(gzip.open(G/n,'rt')if n.endswith('.gz')else open(G/n))
def save():
 (P/'independent-lattices-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
def wedge(a,b):
 c={}
 for s,x in a.items():
  for t,y in b.items():
   if s&t:continue
   parity=sum((t&((1<<i)-1)).bit_count() for i in range(20)if s>>i&1)%2
   c[s|t]=c.get(s|t,0)+(-1 if parity else 1)*x*y
 return {k:v for k,v in c.items()if v}
# Reconstruct CM coefficients directly in the actual cyclotomic power basis.
K=CyclotomicField(11);z=K.gen();alpha=(z-1/z)/11
J=matrix(ZZ,[[(alpha*z**(i-j)).trace() for j in range(10)]for i in range(10)])
B=J.inverse().change_ring(ZZ)
def mul(x):return matrix(ZZ,10,10,lambda i,j:list(x*z**j)[i]if i<len(list(x*z**j))else 0)
D=[B]+[mul(1+z**k)*B*mul(1+z**k).transpose()-2*B for k in range(1,5)]
def form(d,s):return {(1<<(i+s))|(1<<(j+s)):int(d[i,j])for i,j in combinations(range(10),2)if d[i,j]}
ls=[form(d,0)for d in D];rs=[form(d,10)for d in D]
qs=[]
for k in range(10):
 q=B*mul(z**k).transpose();qs.append({(1<<i)|(1<<(10+j)):int(q[i,j])for i in range(10)for j in range(10)if q[i,j]})
cs=[wedge(wedge(x,y),z0)for x,y in combinations_with_replacement(ls,2)for z0 in rs]+[wedge(wedge(x,y),z0)for x in ls for y,z0 in combinations_with_replacement(qs,2)]
a=get('A2-42-matrix-v1.json.gz');cert=get('A2-42-coordinate-split-v1.json.gz');labels=[sum(1<<x for x in row)for row in a['labels']];loc={x:i for i,x in enumerate(labels)}
A=matrix(ZZ,len(labels),350,{(loc[k],j):v for j,c in enumerate(cs)for k,v in c.items()},sparse=True)
assert all(dict((j,int(v))for j,v in enumerate(A.row(i))if v)==dict(a['rows'][i])for i in range(len(labels)))
W=matrix(ZZ,cert['right_inverse']);M=A.matrix_from_rows(cert['selected_rows']);C=A*W
assert M*W==identity_matrix(ZZ,170) and C*M==A
# Count opposite torus weights without dependence on the primary row basis.
ws=lambda d:[tuple(int(i in s)-int(9-i in s)for i in range(5))for s in combinations(range(10),d)]
dim=sum(u==tuple(-x for x in v)for u in ws(4)for v in ws(2));assert dim==170
out['cm11']=dict(actual_coefficient_and_all_column_reconstruction=True,shape=[9450,350],full_integer_retraction=True,rank=dim,saturated=True,all_powers_claim=False);save();print('CM11 PASS',flush=True)
# Hermitian field/census, geometric intersections, radical and discriminant reconstructed.
F=GF(9,'a',modulus=PolynomialRing(GF(3),'x').gen()**2+1);els=list(F);lines=[];total=0
for piv in combinations(range(4),2):
 free=[(i,j)for i in range(2)for j in range(piv[i]+1,4)if j not in piv]
 for vals in product(els,repeat=len(free)):
  m=matrix(F,2,4)
  for i,j in enumerate(piv):m[i,j]=1
  for ij,x in zip(free,vals):m[ij]=x
  total+=1
  # Each coefficient of H(su+tv) must vanish.
  u,v=m.rows()
  if all(sum(x[j]*y[j]**3 for j in range(4))==0 for x,y in [(u,u),(u,v),(v,u),(v,v)]):lines.append(m)
assert total==7462 and len(lines)==112
h=get('hermitian-q3-r2-certificate-v1.json.gz')
linekeys=lambda ms:{tuple(tuple(tuple(int(z)for z in x.polynomial().list())for x in row)for row in m.rows())for m in ms}
assert linekeys(lines)=={tuple(tuple(tuple(x)for x in row)for row in m)for m in h['lines']}
# Certificate ordering is the enumerator ordering; independently match it first.
stored=[matrix(F,[[F(x)for x in row]for row in m])for m in h['lines']]
HG=matrix(ZZ,112,112,lambda i,j:-2 if i==j else 4-matrix(F,list(stored[i].rows())+list(stored[j].rows())).rank())
assert HG==matrix(ZZ,h['gram']);U=matrix(ZZ,h['unimodular_row_transform']);assert abs(U.det())==1
assert U[22:,:]*HG==0
Q=U[:22,:]*HG*U[:22,:].transpose();assert Q==matrix(ZZ,h['quotient_gram'])and Q.det()==-9 and all(Q[i,i]%2==0 for i in range(22))
# Enumerate dual cosets by inverse-column generation rather than stored labels/SNF transform.
Qi=Q.inverse();cosets={tuple([QQ(0)]*22)};pending=list(cosets)
while pending:
 v=vector(QQ,pending.pop())
 for w in Qi.columns():
  x=v+w;key=tuple(t-t.floor()for t in x)
  if key not in cosets:cosets.add(key);pending.append(key)
assert len(cosets)==9
qvalues=[]
for x in cosets:
 v=vector(QQ,x);q=v*Q*v;q=q-2*(q/2).floor();qvalues.append(str(q));assert bool(any(x))==bool(q)
out['hermitian']=dict(census=total,actual_lines=112,full_gram_reconstructed=True,integral_quotient_rank=22,quotient_determinant=-9,unimodular_radical_split=True,dual_cosets=9,nonzero_isotropic_cosets=0,quadratic_values=sorted(qvalues),conclusion='Full even NS lattice on this smooth characteristic3 K3; no general parameter theorem');save();print('HERMITIAN PASS',flush=True)
# K3: independent equation in the actual branch-star cochains, no hypothetical marking.
c1,c2=json.load(open(P.parent.parent/'theory385/geometry/k3-actual-curve-marking-v1.json'))['curves']
H=matrix(ZZ,c2['integral_H1_cochains']);bd=matrix(ZZ,c2['boundary1']);basis=matrix(QQ,list(bd.rows())+list(H.rows()));perm=list(range(2,12))+[0,1]
Rrows=[]
for row in H.rows():
 y=vector(QQ,[row[i]for i in perm]);sol=basis.transpose().solve_right(y);assert basis.transpose()*sol==y;Rrows.append(list(sol[-4:]))
R=matrix(ZZ,Rrows);J1=matrix(ZZ,c1['cup_matrix']);J2=matrix(ZZ,c2['cup_matrix']);D1=matrix(ZZ,c1['deck_pullback']);D2=matrix(ZZ,c2['deck_pullback'])*R**5
assert R**6==1 and R*J2*R.transpose()==J2
T=D1.tensor_product(D2);IK=(T.transpose()-1).right_kernel_matrix().change_ring(ZZ);GG=IK*(-J1.tensor_product(J2))*IK.transpose()
assert IK.nrows()==16 and abs(GG.det())==2**16*3**12
ss=GG.smith_form()[0];assert [abs(ss[i,i])for i in range(16)]==[2]*4+[6]*12
assert ZZ(6)**16*81/abs(GG.det())==3**8
out['k3']=dict(actual_rotation_and_kernel_reconstructed=True,kernel_rank=16,gram_smith=[2]*4+[6]*12,source_target_discriminant=81,source_discriminant_independently_reproved=False,index=81,cokernel_given_degree6_annihilator='(Z/3)^4',entrywise_K3_pullback_not_constructed=True);save();print('K3 PASS',flush=True)
# Primitive character projector: verify saved matrix and independent group-ring identity.
c=get('character-proper-projector-v1.json');T=matrix(ZZ,c['deck_H1']);N=2+T-T**2-2*T**3-T**4+T**5
assert T**6==1 and N==matrix(ZZ,c['primitive6_numerator'])and N*N==6*N and N.rank()==4
assert lcm(x.denominator()for x in (N/6).list())==6
R=PolynomialRing(QQ,'t');t=R.gen();p=2+t-t*t-2*t**3-t**4+t**5
assert (p*p-6*p)%(t**6-1)==0 and p%(t*t-t+1)==6 and p%(t-1)==0 and p%(t+1)==0 and p%(t*t+t+1)==0
out['character']=dict(full_matrix=True,group_ring_identity=True,rank=4,denominator=6,proper_graph_realization='written geometric argument; harmonic gauge not supplied');save();print('CHARACTER PASS',flush=True)
out['elapsed_seconds']=time.time()-t0;save()
