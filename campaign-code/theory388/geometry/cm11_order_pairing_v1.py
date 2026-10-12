"""Exact declared endomorphism order and all its quadratic curve norms."""
from sage.all import *
from pathlib import Path
import json,time
P=Path(__file__).parent;t0=time.time();K=CyclotomicField(11);z=K.gen();bar=K.hom([z**-1]);sigmas=[K.hom([z**(3**i)]) for i in range(5)]
g=sum(kronecker(a,11)*z**a for a in range(1,11));alpha=-12+3*g
zero=lambda:[K(0)]*5
def sig(x,n):return sigmas[n%5](x)
def mon(i,j):
 a=zero();a[j%5]=z**i*alpha**(j//5);return a
def add(a,b):return [a[i]+b[i] for i in range(5)]
def mul(a,b):
 c=zero()
 for i in range(5):
  if a[i]:
   for j in range(5):
    if b[j]:c[(i+j)%5]+=a[i]*sig(b[j],i)*(alpha if i+j>=5 else 1)
 return c
def adj(a):
 c=zero();c[0]=bar(a[0])
 for j in range(1,5):c[5-j]+=3**j/alpha*sig(bar(a[j]),-j)
 return c
def coord(a):return vector(QQ,[a[j][i] for j in range(5) for i in range(10)])
def uncoord(v):return [sum(v[10*j+i]*z**i for i in range(10)) for j in range(5)]
def lattice(rows):
 M=matrix(QQ,rows);d=M.denominator();return (d*M).change_ring(ZZ).row_module().basis_matrix()/d
one=mon(0,0);pi=mon(0,1);V=adj(pi)
D=[one]+[add(mon(k,0),mon(-k,0)) for k in range(1,5)]
for j in [1,2]:
 for k in range(10):u=mon(k,j);D.append(add(u,adj(u)))
DC=matrix(QQ,[coord(x)for x in D]);piv=DC.pivots();INV=DC.matrix_from_columns(piv).inverse()
def dcoord(a):
 v=coord(a);r=vector(QQ,[v[i] for i in piv])*INV
 assert r*DC==v
 return r
old=json.load(open('campaign-code/theory387/geometry/CM11-special-orbits-v1.json'));G=matrix(ZZ,old['rosati_gram']);F=matrix(QQ,old['galois_matrix'])
# Exact finite spanning proof: commute zeta past pi and V, use pi V=3,
# pi^5=alpha, V^5=bar(alpha). Every word reduces to these90 generators.
gens=[];labels=[]
for j in range(5):
 for i in range(10):gens.append(coord(mon(i,j)));labels.append(f'z^{i} pi^{j}')
for j in range(1,5):
 for i in range(10):gens.append(coord([3**j*a for a in mon(i,-j)]));labels.append(f'z^{i} V^{j}')
O=lattice(gens);assert O.nrows()==50
E=[uncoord(r)for r in O];OI=O.inverse()
for a in E:
 assert (coord(adj(a))*OI).denominator()==1
 for b in [mon(1,0),pi,V]:assert (coord(mul(a,b))*OI).denominator()==1
print('order stable, rank50',time.time()-t0,flush=True)
# q(sum n_i e_i)=sum n_i^2q(e_i)+sum n_i n_j B(e_i,e_j).
# B is realized by (e_i+e_j)_*C-(e_i)_*C-(e_j)_*C.
ad=[adj(e)for e in E];norms=[];curve_labels=[]
for i,a in enumerate(E):
 norms.append(dcoord(mul(a,ad[i]))*G);curve_labels.append([i])
 for j in range(i):
  norms.append(dcoord(add(mul(a,ad[j]),mul(E[j],ad[i])))*G);curve_labels.append([i,j])
 assert all(r.denominator()==1 for r in norms)
 if i%10==0:print('norms',i,len(norms),time.time()-t0,flush=True)
W=lattice(norms).change_ring(ZZ);assert W.nrows()==25
Fc=W*F.inverse().transpose()*W.inverse();assert Fc.denominator()==1
Cfix=(Fc-1).change_ring(ZZ).left_kernel().basis_matrix()*W
Dfix=(F-1).change_ring(ZZ).left_kernel().basis_matrix()
N=sum([F**j for j in range(5)],zero_matrix(QQ,25));R=N/5
Aug=N.change_ring(ZZ).left_kernel().basis_matrix();B=Dfix.stack(Aug)
assert B.rank()==25 and Dfix*G*Aug.transpose()==0
fixed_smith=list(map(int,(Cfix*Dfix.transpose()).elementary_divisors()))
out={'schema':'theory388-CM11-order-pairing-v1','automatic_promotions':0,'field':'F243 with F3 Frobenius','convention':'Rows are images; divisor F and curve F^(-t).','order_generators':labels,'order_basis':[[str(x)for x in r]for r in O],'order_rank':50,'order_closed_under_generators_and_adjoint':True,'quadratic_norm_generators':len(norms),'quadratic_norm_curve_pairings':[list(map(int,r))for r in norms],'quadratic_norm_labels':curve_labels,'curve_pairing_lattice_basis':[list(map(int,r))for r in W],'full_pairing_smith':list(map(int,W.elementary_divisors())),'full_pairing_det':str(abs(W.det())),'curve_action':[[str(x)for x in r]for r in Fc],'curve_fixed_basis':[list(map(int,r))for r in Cfix],'curve_fixed_theta_degree_gcd':int(gcd(Cfix.column(0))),'divisor_fixed_basis':[list(map(int,r))for r in Dfix],'divisor_augmentation_basis':[list(map(int,r))for r in Aug],'fixed_augmentation_smith':list(map(int,B.elementary_divisors())),'fixed_augmentation_index':str(abs(B.det())),'rosati_gram':[list(map(int,r))for r in G],'divisor_action':[[str(x)for x in r]for r in F],'reynolds':[[str(x)for x in r]for r in R],'reynolds_denominator':int(R.denominator()),'fixed_curve_divisor_pairing':[list(map(int,r))for r in Cfix*Dfix.transpose()],'fixed_pairing_smith':fixed_smith,'fixed_gram':[list(map(int,r))for r in Dfix*G*Dfix.transpose()],'augmentation_gram':[list(map(int,r))for r in Aug*G*Aug.transpose()],'new_norm_lattice_contains_old':None,'seconds':time.time()-t0,'missing':'Independent integral NS/crystalline marking at3 and11; arbitrary curves outside O-pushforwards; Chow descent of functional relations.'}
oldW=matrix(ZZ,json.load(open('campaign-code/theory387/review-geometry/curve-span-completion-v1.json'))['new_lattice_basis']);assert (oldW*W.inverse()).denominator()==1
out['new_norm_lattice_contains_old']=True;out['old_in_new_index']=str(abs((oldW*W.inverse()).det()))
(P/'CM11-order-pairing-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print({k:out[k]for k in ['full_pairing_smith','curve_fixed_theta_degree_gcd','fixed_augmentation_index','fixed_pairing_smith','old_in_new_index','seconds']},flush=True)
