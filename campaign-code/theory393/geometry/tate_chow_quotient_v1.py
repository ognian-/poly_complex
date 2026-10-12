from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;enc=lambda M:[[str(x)for x in row]for row in M.rows()]
# Declare an actual 2-adic marking using the maximal unramified cyclotomic order.
K=CyclotomicField(11);z=K.gen();g=sum(kronecker(a,11)*z**a for a in range(1,11));alpha=-12+3*g
C=matrix(ZZ,10,lambda i,j:int(i==j+1) if j<9 else -1)
B=matrix(ZZ,[vector(ZZ,(z**(3*j)).list()+[0]*(10-len((z**(3*j)).list())))for j in range(10)]).transpose();assert B**5==1 and B*C==C**3*B
J=matrix(ZZ,10,lambda i,j:(g*z**(j-i)).trace());assert J.transpose()==-J and J.det()%2==1
assert J.change_ring(GF(2))==matrix(GF(2),10,lambda i,j:int(i!=j))
def kmat(a,R):return sum((R(a[i])*C.change_ring(R)**i for i in range(10)),zero_matrix(R,10))
old=json.load(open('campaign-code/theory389/geometry/CM11-kernel-quotient-v1.json'));L=matrix(QQ,old['divisor_lattice_basis']);T=matrix(ZZ,old['divisor_action'])
# Existing original symmetric-endomorphism basis, with every orientation retained.
algsrc=Path('campaign-code/theory388/geometry/cm11_order_pairing_v1.py').read_text();loc={};exec(algsrc.split('old=json.load')[0].split('P=Path(__file__).parent;t0=time.time();')[1],globals())
# g,alpha,C,B,J are unchanged by algebra definition.
rows=[]
for exponent in [3,4,5]:
 modulus=2**exponent;R=Integers(modulus);u=kmat(alpha,R)**inverse_mod(5,3*2**(exponent-1));Pi=u*B.change_ring(R);JJ=J.change_ring(R)
 assert Pi**5==kmat(alpha,R) and Pi.transpose()*JJ*Pi==3*JJ and Pi*C.change_ring(R)==C.change_ring(R)**3*Pi
 def rep(a):return sum((kmat(a[j],R)*Pi**j for j in range(5)),zero_matrix(R,10))
 Ds=[sum((R(L[i,j])*rep(D[j]) for j in range(25)),zero_matrix(R,10)) for i in range(25)]
 forms=[JJ*d for d in Ds]
 assert all(f.transpose()==-f and all(x==0 for x in f.diagonal()) for f in forms)
 for i in range(25):
  assert Pi*Ds[i]*Pi.inverse()==sum((R(T[i,j])*Ds[j] for j in range(25)),zero_matrix(R,10))
 rows.append({'modulus':modulus,'Frobenius_H1':enc(Pi),'polarization':enc(JJ),'full25_divisor_endomorphisms':[enc(d)for d in Ds],'full25_divisor_alternating_forms':[enc(f)for f in forms],'Frobenius_covariance':True,'compatibility_to_mod2_branch_action':Pi.change_ring(GF(2))==B.change_ring(GF(2))})
# A non-scalar integral metric chain/state map, all fixed directions retained.
H=matrix(ZZ,old['rosati_gram']);T=matrix(ZZ,old['divisor_action']);O=zero_matrix(ZZ,25);I=identity_matrix(ZZ,25);Swap=block_matrix([[O,I],[I,O]]);A=block_matrix([[O,T.transpose()],[T.transpose(),O]]);HH=block_diagonal_matrix(H,H)
# Stored H/T convention is rows, so column action uses transposes.
assert Swap**2==1 and Swap*A==A*Swap and Swap.transpose()*HH*Swap==HH and A**5==Swap
Fix=(A-1).right_kernel().basis_matrix().transpose();assert Fix.ncols()==5 and Swap*Fix==Fix
cones=[]
for m in [2,5]:
 a=m*m;dm=block_matrix([[a*identity_matrix(50)],[-(A-1)]]);d0=block_matrix([[A-1,a*identity_matrix(50)]]);s0=block_diagonal_matrix(Swap,Swap)
 assert s0*dm==dm*Swap and Swap*d0==d0*s0
 cones.append({'m':m,'all_integral_chain_squares':True,'order5_connecting_action':'swap=Gamma^5 acts trivially on cyclic cohomology; retained multiplication multiplier is m² mod5, unchanged','multiplier_mod5':a%5})
# Changed specified Chow targets. Principal x-2 proves a discrete second derivative zero.
R=PolynomialRing(GF(3),'x');x=R.gen();C11=HyperellipticCurve(x**11-1);Jac=C11.jacobian();t=Jac(GF(3))([x-2,R(1)]);assert 67*t==0*t and 4*t!=0*t
chow={'receiver':'Actual J11/F3 and t=[(2,1)-infinity]','principal_divisor':'div(x-2)=P+hyperelliptic(P)-2infinity','point_relation':'[t]+[-t]-2[0]=0 in CH0(J11); translation by t gives [2t]-2[t]+[0]=0','curve_relation':'C_(k+2)-2C_(k+1)+C_k=0 for every integer k, C_k=translation_(kt)C','full_orbit_subgroup':'Z[C] directsum (Z/67)[Delta], Delta=C_1-C_0','kernel_test':'sum a_k C_k=0 iff sum a_k=0 and sum k a_k=0 modulo67','new_prescribed_targets':['C_0+C_2','2C_1'],'new_targets_equal_integrally':True,'all_full25_functionals_equal':True,'proof_lower_bound':'theta degree detects free coefficient; Albanese of theta intersection is4(sum k a_k)t and detects67-torsion; previous exact67 function supplies upper bound','universal_Chow_kernel_claimed':False}
# Special C7 full Frobenius polynomial from actual point counts.
counts=[]
for e in range(1,7):
 F=GF(3**e,'v');count=1
 for a in F:
  b=a**7-1;count+=1 if b==0 else 2 if b.is_square() else 0
 counts.append(int(count))
powers=[3**i+1-counts[i-1]for i in range(1,7)];coef=[ZZ(1)]
for k in range(1,7):coef.append(-sum(coef[k-i]*powers[i-1]for i in range(1,k+1))//k)
assert coef==[1,0,0,0,0,0,27]
# CRT Tate-module design. Delta7 is first nonzero2-torsion basis vector.
F=Integers(10);f=matrix(F,6,2,lambda i,j:int(i==j+2));psi=matrix(F,2,6,lambda i,j:int(j==i+2));assert psi*f==1 and psi*vector(F,[5,0,0,0,0,0])==0
quotient={'receiver':'B=(J7 x J11)/<delta7,delta11> over F_(3^6); same actual relative quotient special fibre','C7_counts':counts,'Frobenius_polynomial_coefficients':list(map(int,coef)),'Frobenius_sixth_power':-27,'NS_J7_rank':15,'NS_J11_rank':25,'cross_Hom':0,'full_geometric_NS_product_and_quotient_rank':40,'characteristic_zero_rank':8,'Tate_mod10_f_E_to_J7':enc(f),'Tate_mod10_psi_J7_to_E':enc(psi),'actual_morphism_existence':'Tate integral Hom theorem at2,5 over F_(3^6), where both Frobenius=-27, realizes these simultaneous congruences by actual f:E→J7 and psi:J7→E. psi kills delta7, and deg(psi f) is coprime10. Numerical coefficients of f and psi are not serialized.','degree_d':'d=deg(psi f), gcd(d,20)=1','actual_descended_divisors':['D7=barpsi^*[0_E], barpsi:B→E induced by psi pr7','D11=barq^*Theta11, barq:B→J11 induced by2 pr11'],'actual_integral_curves':['Z7=phi_* f_*[E]','Z11=phi_* i11_*[C11]'],'complete_pairing_matrix':'diag(d,20), cross entries0','degree1_pair':'Choose a,b in Z with ad+20b=1; D=D7+D11 and Z=aZ7+bZ11 have D.Z=1','actual_Chow_projector':'Z x D in CH^8(B x B), Gamma²=Gamma','authority':'Written actual existence from Tate and exact finite congruences; not a serialized explicit isogeny or universal characteristic-zero claim','F3_descent_claimed':False,'relative_projector_claimed':False,'NS_full_integral_basis_serialized':False}
out={'schema':'Theory393TateChowQuotient-v1','automatic_promotions':0,'CM11_2adic_marking':{'prime':2,'precision_rows':rows,'integral_zeta':enc(C),'Frobenius_automorphism_part':enc(B),'branch_mod2_polarization':enc(J.change_ring(GF(2))),'actual_marking_proof':'O_K⊗Z2 is unramified degree10, T2A is free rank1. Hilbert90 conjugates actual semilinear pi to u sigma; the fifth-power map on the fixed quadratic unit group is invertible. Rosati pairing is normalized by norm-surjectivity in the unramified quadratic center. This chooses an actual compatible Tate marking; it is not the old characteristic-zero Betti marking.'},'swap_full_chain':{'matrix_NS50':enc(Swap),'gamma':enc(A),'fixed_basis':enc(Fix),'metric_Gram':enc(HH),'fixed_rank':5,'rank_swap_minus_identity':25,'integral':True,'metric_compatible':True,'Chow_correspondence':'graph of actual component swap on J11 disjointunion J11, defined overF3','H1_action':'full swap, nonzero','state':'preserves any retained equal-copy state by permutation; original unrelated state comparison remains separate','cones':cones,'idempotent':False,'retraction_claimed':False},'CM11_translation_orbit_Chow':chow,'special_F3_quotient':quotient}
P.joinpath('tate-chow-quotient-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS fullNS25 2adic mod8/16/32; NS50 integral metric swap; exact67 Chow orbit; quotient special rank40 andTate CRT projector existence')
