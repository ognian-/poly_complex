from sage.all import *
from pathlib import Path
import json, hashlib
P=Path(__file__).parent
src=Path('campaign-code/theory388/geometry/cm11_order_pairing_v1.py').read_text()
exec(src.split('old=json.load')[0].split('P=Path(__file__).parent;t0=time.time();')[1])
d=json.load(open('campaign-code/theory389/geometry/CM11-kernel-quotient-v1.json'))
old=json.load(open('campaign-code/theory388/geometry/CM11-order-pairing-v1.json'))
L=matrix(QQ,d['divisor_lattice_basis']);G=matrix(QQ,old['rosati_gram']);F=matrix(QQ,old['divisor_action']);T=matrix(QQ,d['divisor_action'])
c=vector(QQ,G.row(0));cf=c*L.transpose()
h=add([1/(1-z)]+[K(0)]*4,[K(0),1/(1-z**3),K(0),K(0),K(0)])
assert mul(h,add(one,[-x for x in mon(1,0)]))==add(pi,one)
hf=dcoord(mul(h,adj(h)))*G
n=sum((hf*(F**(-j)).transpose() for j in range(5)),vector(QQ,[0]*25))
norm=n*L.transpose();target=20*cf;delta=norm-target
assert list(delta)==[0]*5+[15]+[0]*19
theta=vector(QQ,[1]+[0]*24)*L.inverse();B=vector(QQ,[0,-1]+[0]*23)*L.inverse()
assert theta.denominator()==B.denominator()==1
assert sum((B*T**j for j in range(5)),vector(QQ,[0]*25))==theta
assert B*cf==1 and theta*cf==5 and theta*delta==0
witness=L.row(5); witness_norm=norm[5];witness_target=target[5]
assert witness_norm==15 and witness_target==0
# Actual [m] maps on the complete reducing complex. Cone(f) for f=m²I on
# C^0 --(T-I)--> C^1 has degrees -1,0,1 and the displayed signs.
D=T-1;cones=[]
for m in [2,5]:
 a=m*m;dm=block_matrix(QQ,[[a*identity_matrix(25)],[-D]])
 d0=block_matrix(QQ,[[D,a*identity_matrix(25)]])
 assert d0*dm==0
 # Since a is injective termwise, cone is quasi-isomorphic to C/aC.
 # Its middle cohomology equals ker(D mod a), endpoint coker(D mod a).
 S=matrix(ZZ,D).smith_form()[0];diags=[abs(ZZ(S[i,i])) for i in range(25)]
 kernel_order=prod(a if b==0 else gcd(a,b) for b in diags)
 tors=[int(a if b==0 else gcd(a,b)) for b in diags if (a if b==0 else gcd(a,b))>1]
 cones.append({'multiplication':m,'NS_scalar':a,'degree_minus_one_rank':25,'degree_zero_rank':50,'degree_one_rank':25,'boundary_square_zero':True,'H_minus_one':0,'H_zero_and_one_elementary_orders':tors,'H_zero_and_one_order':str(kernel_order),'order5_connecting_multiplier':a%5,'integral_retraction':False,'actual_geometric_trace_on_NS':'[m]_* = m^8 I in dimension5; [m]_* [m]^* = m^10 I','push_NS_scalar':int(m**8),'push_pull_degree':int(m**10),'fixed_Reynolds_pull_scalar':a,'fixed_Reynolds_push_scalar':int(m**8)})
out={'schema':'Theory391CM11FullFunctionalCone-v1','automatic_promotions':0,'full_basis_convention':'rows of L are actual integral divisors in inherited old symmetric-endomorphism coordinates','actual_cycles':['Z0=p_* h_*[C_F243]','Z1=20[C_F3]'],'full_norm_pairing':list(map(int,norm)),'full_target_pairing':list(map(int,target)),'full_difference':list(map(int,delta)),'theta_degrees':[100,100],'separating_divisor_index_zero_based':5,'separating_divisor_old_coordinates':list(map(str,witness)),'separating_pairings':[15,0],'rational_equivalence_rejected':True,'proof':'Intersection with an actual integral divisor factors through rational equivalence; a difference15 rejects even numerical equivalence. Equal theta degree is insufficient.','actual_equivariant_inputs':{'T':[list(map(int,r)) for r in T],'theta':list(map(int,theta)),'B':list(map(int,B)),'Abel_functional':list(map(int,cf)),'normB_equals_theta':True,'Abel_B':1},'actual_multiplication_cones':cones,'native_composable':False,'full_chow_kernel_comparison_needed_here':False,'remaining':'An arbitrary prescribed target cycle remains separate; no integral F3 theta-degree1 cycle and no original CM15 map.'}
P.joinpath('CM11-comparison-cones-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS full25 difference 15 at divisor5; actual [2]/[5] cone and geometric trace')
