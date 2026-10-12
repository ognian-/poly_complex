"""Genuine geometric 11-isogeny quotient endomorphism, then exact norm lattices."""
from sage.all import *
from pathlib import Path
import json,time
P=Path(__file__).parent;t0=time.time()
oldpath=Path('campaign-code/theory388/geometry/cm11_order_pairing_v1.py')
exec(oldpath.read_text().split("old=json.load")[0].split('P=Path(__file__).parent;t0=time.time();')[1])
old=json.load(open('campaign-code/theory388/geometry/CM11-order-pairing-v1.json'));O=matrix(QQ,old['order_basis']);G=matrix(QQ,old['rosati_gram']);F=matrix(QQ,old['divisor_action'])
# h*(1-z)=pi+1, since pi a=sigma(a)pi.
h=zero();h[0]=1/(1-z);h[1]=1/(1-z**3)
assert mul(h,add(one,[-x for x in mon(1,0)]))==add(one,pi)
assert (coord(h)*O.inverse()).denominator()==11
newgens=[mon(1,0),pi,V,h,adj(h)];hist=[]
for step in range(12):
 rows=list(O.rows())
 for r in O:
  a=uncoord(r)
  rows.append(coord(adj(a)))
  for b in newgens:rows.append(coord(mul(a,b)))
 OO=lattice(rows);idx=abs((O*OO.inverse()).det());hist.append(str(idx));print('round',step,'index',idx,'sec',time.time()-t0,flush=True)
 if OO==O:break
 O=OO
else:raise RuntimeError('order not closed in budget')
E=[uncoord(r)for r in O];ad=[adj(x)for x in E];norms=[]
for i,a in enumerate(E):
 norms.append(dcoord(mul(a,ad[i]))*G)
 for j in range(i):norms.append(dcoord(add(mul(a,ad[j]),mul(E[j],ad[i])))*G)
W=lattice(norms);assert W.denominator()==1;W=W.change_ring(ZZ)
L=W*G.inverse();H=L*G*L.transpose();T=L*F*L.inverse();assert H.denominator()==T.denominator()==1
Cact=W*F.inverse().transpose()*W.inverse();assert Cact.denominator()==1
Cfix=(Cact-1).change_ring(ZZ).left_kernel().basis_matrix()*W
Dfix=(T-1).change_ring(ZZ).left_kernel().basis_matrix();N=sum([T**j for j in range(5)],zero_matrix(QQ,25));Aug=N.change_ring(ZZ).left_kernel().basis_matrix();fixedaug=Dfix.stack(Aug)
oldW=matrix(QQ,old['curve_pairing_lattice_basis']);oldL=oldW*G.inverse()
assert (oldW*W.inverse()).denominator()==1 and (oldL*L.inverse()).denominator()==1
out={'schema':'Theory389CM11KernelQuotient-v1','authority':'exact computation plus geometric factorization proof pending root review','automatic_promotions':0,'geometric_producer':{'curve':'y²=x¹¹−1 over algebraic closure F3','point':'P=(0,i), i²=-1; infinity unique','divisor':'D=P-infinity has exact order11 because div(y-i)=11D and D nonzero by genus5','kernel':'ker(1-zeta)=<D> since degree(1-zeta)=11 and D fixed byzeta','Frobenius':'pi(D)=-D since i³=-i and P+conjugate(P)-2infinity principal','quotient':'h=(pi+1)/(1-zeta), h composed(1-zeta)=pi+1','factorization':'pi+1 kills finite etale kernel, so it descends uniquely through quotient isogeny1-zeta as actual abelian variety morphism','new_geometric_not_arbitrary_metric':True},'new_endomorphism_coordinates':[str(x)for x in coord(h)],'old_order_denominator':11,'closure_step_indices':hist,'order_basis':[[str(x)for x in r]for r in O],'old_order_index':str(abs((matrix(QQ,old['order_basis'])*O.inverse()).det())),'quadratic_norm_generators':len(norms),'curve_pairing_lattice_basis':[list(map(int,r))for r in W],'old_curve_index':str(abs((oldW*W.inverse()).det())),'curve_smith':list(map(int,W.elementary_divisors())),'curve_fixed_theta_degree_gcd':int(gcd(Cfix.column(0))),'curve_fixed_basis':[list(map(int,r))for r in Cfix],'divisor_lattice_basis':[[str(x)for x in r]for r in L],'old_divisor_index':str(abs((oldL*L.inverse()).det())),'rosati_gram':[list(map(int,r))for r in H],'rosati_determinant':str(H.det()),'divisor_action':[list(map(int,r))for r in T],'fixed_divisor_coordinate_basis':[list(map(int,r))for r in Dfix],'fixed_plus_augmentation_smith':list(map(int,fixedaug.elementary_divisors())),'fixed_pairing_smith':list(map(int,(Cfix*L.transpose()*Dfix.transpose()).change_ring(ZZ).elementary_divisors())),'reynolds_denominator':int((N/5).denominator()),'seconds':time.time()-t0,'nonclaims':['Full geometric endomorphism order or NS marking at3','Arbitrary curve classification','Fixed numerical equality as Chow descent','CM15 rationalH1 supplied']}
(P/'CM11-kernel-quotient-v1.json').write_text(json.dumps(out,indent=2)+'\n');print({k:out[k]for k in ['old_order_index','old_curve_index','curve_smith','curve_fixed_theta_degree_gcd','old_divisor_index','rosati_determinant','fixed_pairing_smith','seconds']},flush=True)
