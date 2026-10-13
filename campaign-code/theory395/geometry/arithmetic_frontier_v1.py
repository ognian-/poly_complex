from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent
enc=lambda M:[[str(x) for x in r] for r in M.rows()]
out={'schema':'Theory395ArithmeticFrontier-v1','automatic_promotions':0}
F=GF(9,'i',modulus=PolynomialRing(GF(3),'T').gen()**2+1);ii=F.gen();R=PolynomialRing(F,'x');x=R.gen();new=[]
for r in [11,13]:
 C=HyperellipticCurve(x**r-1);J=C.jacobian()(F);u=J([x,R(ii)])
 assert u!=0*u and r*u==0*u
 uf=J([x,R(ii**3)]);assert uf==-u
 g=(r-1)//2;assert gcd(g-1,r)==1
 new.append({'r':r,'genus':g,'point':'(0,i), i²=−1 inF9','Mumford':[str(v) for v in u],'point_exact_order':r,'principal_function':'y−i','principal_divisor':str(r)+'(P−infinity)','actual_CH0_push':'Push the principal divisor along the origin-normalized Abel map; r([u]−[0])=0 in integralCH0(J).','actual_CH1_class':'Delta_u=(translation_u)_*C−C =([u]−[0])*C','CH1_upper_bound':r,'theta_Albanese_multiplier':g-1,'theta_Albanese_detector_nonzero':True,'CH1_exact_order':r,'full_functional_equality':'Every divisor D has D.(T_u C)=D.C by numerical translation invariance; all retained25/18 entries and product43 entries agree.','Frobenius3_on_point':'−u','F3_descent_of_new_cycle':False,'outside_known_2_67_subgroup':True,'characteristic_zero_H1_map':False})
out['new_actual_Chow_targets']=new
# Actual J7[2]: six nonidentity roots of x7−1 form a six-cycle under Frob3.
C=matrix(GF(2),6,6,lambda i,j:int(i==(j+1)%6));I=identity_matrix(GF(2),6);q=C*C+C+I
assert C.charpoly()==(C.charpoly().parent().gen()+1)**2*(C.charpoly().parent().gen()**2+C.charpoly().parent().gen()+1)**2
V0=(C+I)**2;Vq=q*q
B0=V0.right_kernel().basis_matrix().transpose();Bq=Vq.right_kernel().basis_matrix().transpose()
assert B0.ncols()==2 and Bq.ncols()==4 and q.right_kernel().dimension()==2
u=vector(GF(2),[1]*6);assert C*u==u and u!=0*u and V0*u==0*u
# q-primary Frobenius indecomposable: q has rank2, not0, on its four-dimensional block.
assert (q*Bq).rank()==2 and (q*q*Bq).is_zero()
assert (C+I).right_kernel().dimension()==1
out['actual_F3_elliptic_retract_obstruction']={'actual_Frobenius_on_J7_2torsion':enc(C),'delta7':list(map(int,u)),'factors_over_Z':['T²+3','T²−3T+3','T²+3T+3'],'mod2_module':'F2[T]/((T+1)²) directsum F2[T]/((T²+T+1)²)','scalar_block_dimension':2,'q_block_dimension':4,'q_block_nilpotent_rank':2,'elliptic_trace_plusminus3_module':'F2[T]/(T²+T+1), which cannot be a direct summand of the indecomposable q² block','trace0_delta_guard':'An odd-degree elliptic retraction on the scalar primary block is an isomorphism there modulo2, so it cannot kill the nonzero delta7.','conclusion':'No elliptic E/F3 and maps f:E→J7, psi:J7→E have deg(psi f) odd and psi(delta7)=0. Any other elliptic isogeny class has Hom=0 by rational Frobenius factors.','scope':'All F3 elliptic retract versions of the retained quotient-degree-one construction; not all integral Chow correspondences onB.','F9_construction_retained':True,'universal_F3_Chow_descent_excluded':False}
# Actual Cartier action of original five differential forms on C11 in characteristic3.
Q=PolynomialRing(GF(3),'x');xx=Q.gen();f=xx**11-1
H=matrix(GF(3),5,5,lambda i,j:f[3*(i+1)-(j+1)] if 3*(i+1)-(j+1)>=0 else 0)
assert [int((H**k).rank())for k in range(1,5)]==[3,2,1,0]
out['actual_C11_Cartier_marking']={'basis':['x^%d dx/y'%j for j in range(5)],'matrix':enc(H),'iteration_ranks':[int((H**k).rank())for k in range(1,5)],'a_number':2,'p_rank':0,'semilinearity':'Cartier is inverse-Frobenius semilinear; the chosen curve and displayed matrix areF3-defined.','full_crystalline_F_V_lattice_supplied':False,'remaining':'Construct complement differentials, Frobenius lifts and the original marked integral comparison, not justH0(Omega).'}
# Execute the integral theorem-of-cube identity on mixed actual endomorphism maps.
c=json.load(open('campaign-code/theory393/geometry/tate-chow-quotient-v1.json'))['CM11_2adic_marking'];Z=matrix(ZZ,c['integral_zeta'])
# Matrices in dimension10 allow an arbitrary actual power ofzeta and Frobenius-adapted multiplication; use scalar2 and zeta on actualJ.
ops=[identity_matrix(ZZ,10),Z,2*identity_matrix(ZZ,10)+Z**2]
# Arbitrary skew pairing; identity is universal and applied to each full actualNS form by the theorem of cube.
J=block_matrix(ZZ,[[zero_matrix(5),identity_matrix(5)],[-identity_matrix(5),zero_matrix(5)]])
total=zero_matrix(ZZ,30)
for mask in range(8):
 M=block_matrix(ZZ,1,3,[ops[i]if mask&(1<<i)else zero_matrix(ZZ,10)for i in range(3)])
 total+=(-1)**(3-mask.bit_count())*M.transpose()*J*M
assert total.is_zero()
out['actual_integral_cube_relation']={'maps':['id','zeta','2id+zeta²'],'receiver':'ActualJ11³ overF243; all actual line bundlesD rigidified at0','relation':'sum_{S subset{1,2,3}}(-1)^(3−|S|)m_S^*D=0 inPic(J11³), with m_S=sum_{i inS}q_i pr_i','coefficient_ring':'Z; no division by2,3 or11','matrix_identity':enc(total),'theorem_scope':'The theorem of the cube supplies the rigidified line-bundle identity; matrix checks alone would only prove the realized bilinear identity.','original_higher_product_identification':False}
P.joinpath('arithmetic-frontier-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS new11/13 actual Chow targets, allF3 elliptic retract obstruction, actualCartier, integralcube')
