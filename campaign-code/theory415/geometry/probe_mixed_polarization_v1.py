from sage.all import *
import json,pathlib,hashlib
O=pathlib.Path('campaign-code/theory415/geometry')
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def mat(M):return [[int(x)if x in ZZ else str(x)for x in row]for row in M]
a='campaign-code/theory413/root/marking/mixed-torsion-points-output-v1.json';b='campaign-code/theory410/analytic/curve-ribbon-output-v1.json'
T=matrix(ZZ,json.load(open(a))['transfer_matrix']);J=matrix(ZZ,json.load(open(b))['intersection_matrix'])
S=T.transpose().row_module().saturation().basis_matrix().transpose();A=S.solve_right(T).change_ring(ZZ);Q=S.transpose()*J*S
assert S*A==T and abs(A.det())==36
j=matrix(ZZ,[[0,1],[-1,0]]);expected=block_diagonal_matrix([8*j,6*j,6*j,6*j,6*j]);assert T.transpose()*J*T==expected and A.transpose()*Q*A==expected
D,U,V=Q.smith_form();sf=[int(abs(x))for x in D.diagonal()];assert sf==[1,1,1,1,2,2,6,6,24,24]
typeq=sf[::2];assert prod(typeq)==288 and 36*288==8*6**4
# Kernel recovered in original domain as exact rational classes A^-1Z^10/Z^10.
Da,Ua,Va=A.smith_form();asf=[int(abs(x))for x in Da.diagonal()];assert prod(asf)==36
# Rational adjoint + exact restriction show descent, without guessed product polarization.
M=matrix(ZZ,[[1,0,0,0],[0,1,0,0],[-1,1,1,0],[-1,-1,0,1]]);H=6*M.inverse().transpose()*M.inverse();assert H==H.transpose() and H.det()==6**4
K=CyclotomicField(3);z=K.gen();pi=-(1+2*z);DD=diagonal_matrix(K,[pi,pi,1,1]);HH=DD.conjugate().transpose().inverse()*H*DD.inverse()
assert all(x in K.ring_of_integers()for x in HH.list())
P=matrix(ZZ,[[1,0,0,0],[-1,1,0,0],[0,0,1,0],[0,0,-1,1]])
HH2=P.inverse().transpose()*HH*P.inverse();assert HH2[0,1]!=0 and HH2[2,3]!=0
# Independent changed-basis reconstruction.
C=identity_matrix(ZZ,10);C[0,1]=3;C[3,8]=-2;assert C.det()==1
Sc=S*C;Ac=C.inverse()*A;Qc=Sc.transpose()*J*Sc
assert Sc*Ac==T and Ac.transpose()*Qc*Ac==expected
assert [int(abs(x))for x in Qc.smith_form()[0].diagonal()]==sf
wrong=block_diagonal_matrix([j,j,j,j,j]);assert A.transpose()*wrong*A!=expected
out={'schema':'Theory415MixedActualPolarization-v1','status':'PASS','source_inputs':[pin(a),pin(b)],'source_mechanism':'2610.06518 covolume and saturated image lattice of an abelian homomorphism; direct lattice proof used, no automatic application of the source endomorphism degree-bound theorem.','receiver':'Actual five-dimensional image of the mixed sum-pullback Eplus x Eomega^4 → Jac(C6), in the original20-cycle marking','saturated_basis_columns':mat(S),'original_transfer_matrix':mat(T),'quotient_integral_matrix':mat(A),'polarization_Gram':mat(Q),'source_pullback_Gram':mat(expected),'quotient_degree':36,'quotient_kernel_Smith':asf,'polarization_type':typeq,'Euler_characteristic':288,'source_Euler_characteristic':8*6**4,'degree_identity':True,'K3_after_triangular_Hermitian':[[str(x)for x in row]for row in HH],'after_pair_difference_Hermitian':[[str(x)for x in row]for row in HH2],'CM_isogeny_in_identified_Eprime_coordinates':'pi=-(1+2*zeta3), since Eprime→E identification has differential -sqrt(-3)','split_coordinates_not_polarization_product':True,'changed_basis':mat(C),'changed_basis_validation':True,'wrong_product_polarization_rejected':True,'remaining':['Expanded actual threefold graph-K2 quotient equations and transport of the saturated polarization to those coordinate equations.','Original higher cochain/cup/deRham134 and Work2 comparison.','Integral family descent and non-CM/CM15/19 factor guards.'],'automatic_promotions':0}
(O/'mixed-polarization-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS degree36, actual type(1,1,2,6,24), original20 marking and changed basis')
