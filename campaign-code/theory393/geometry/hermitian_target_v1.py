from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;enc=lambda M:[[str(x)for x in r]for r in M.rows()]
K=CyclotomicField(3);w=K.gen();bar=K.hom([w**-1]);zero=[K(0),K(0)];one=[K(1),K(0)];pi=[K(0),K(1)]
def mul(a,b):return [a[0]*b[0]-2*a[1]*bar(b[1]),a[0]*b[1]+a[1]*bar(b[0])]
def conj(a):return [bar(a[0]),-a[1]]
coord=lambda a:vector(QQ,[a[0][0],a[0][1],a[1][0],a[1][1]])
un=lambda v:[K(list(v[:2])),K(list(v[2:]))]
def lat(rows):
 M=matrix(QQ,rows);d=M.denominator();return (d*M).change_ring(ZZ).row_module().basis_matrix()/d
h=[-1/(1-w),1/(1-w**2)];assert mul(h,[1-w,K(0)])==[-1,K(1)]
O=identity_matrix(QQ,4);gens=[[w,K(0)],pi,h,conj(h)];hist=[]
for k in range(8):
 rows=list(O.rows())
 for x in O:
  for y in gens:rows.append(coord(mul(un(x),y)))
 N=lat(rows);hist.append(str(abs((O*N.inverse()).det())))
 if N==O:break
 O=N
E=[un(v)for v in O];Tr=lambda x:x[0]+bar(x[0]);TG=matrix(QQ,4,lambda i,j:Tr(mul(E[i],E[j])));assert abs(TG.det())==4
Norm=matrix(ZZ,4,lambda i,j:Tr(mul(E[i],conj(E[j]))));G=block_diagonal_matrix(matrix(ZZ,[[0,1],[1,0]]),-Norm);assert G.det()==-4
A=matrix(QQ,[coord(mul(mul(pi,q),[0,-QQ(1)/2]))*O.inverse()for q in E]);assert A.denominator()==1 and A**2==1
Frob=block_diagonal_matrix(identity_matrix(ZZ,2),A)
old=json.load(open('campaign-code/theory390/geometry/secondary-geometry-probes-v1.json'))['Hermitian_contraction'];Q=matrix(ZZ,old['target_pullback_basis']);HX=matrix(ZZ,json.load(open('campaign-code/theory388/geometry/Hermitian-q2-v1.json'))['gram']);ell=vector(ZZ,old['contracted_line_marking']);M=HX*Q.transpose()*(Q*HX*Q.transpose()).inverse();assert M.denominator()==1 and Q*M==1 and ell*M==0
out={'schema':'Theory393HermitianActualTarget-v1','automatic_promotions':0,'target':'A=E×E overF4, E:y²+y=x³','actual_E_endomorphisms':['omega:(x,y)↦(omega x,y)','pi:2-Frobenius','h with h(1-omega)=pi-1, produced from actual order3 point(0,0) and quotient kernel'],'quaternion_relations':['omega²+omega+1=0','pi²=-2','pi omega=omega²pi'],'actual_full_End_basis':enc(O),'closure_indices':hist,'reduced_trace_discriminant':str(abs(TG.det())),'maximal_order_proof':'Quaternion algebra ramified only at2 andinfinity has maximal reduced discriminant2, hence trace discriminant4. Actual order reaches4 and equalsEndE.','NS_basis':['E×0','0×E']+['offdiagonal(%s)'%q for q in E],'actual_offdiagonal_divisors':'(pr1+q pr2)^*[0]−pr1^*[0]−deg(q)pr2^*[0], orientation chosen to match the stored Hermitian coordinate','full_NS_Gram':enc(G),'full_NS_discriminant':-4,'full_NS_sandwich':'Every line bundle gives a symmetric integral2x2 quaternion endomorphism; the two diagonal and four actual offdiagonal divisors generate all ofthem.','arithmetic_Frobenius2':enc(Frob),'arithmetic_Frobenius4':enc(identity_matrix(ZZ,6)),'source':'Actual split Hermitian cubic overF4 with retainedF2lineell','source_contracted_line':list(map(int,ell)),'source_ell_perp_basis':enc(Q),'actual_divisor_correspondence_NS7_to_NS6':enc(M),'kernel_rank':1,'surjective_integral_NS_map':True,'full_F4_Frobenius_square':True,'actual_cycle':'Sum_i source_dual_divisor_i × target_divisor_i; duals are integral because ell-perp is unimodular. Each summand is an actual algebraic codimension2cycle.','isometry_claimed':False,'H1_map':0,'original_char3_target_bridge':False,'remaining':'Bind an original same-characteristic benchmark target if requested; serialize any desiredF2descent and preserve the nonisometric full Gram comparison. This new abelian target does not replace the originalCM15/K3receiver.'}
P.joinpath('hermitian-actual-target-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualE² fullNS6 disc-4; quaternionmaximal; integralHermitianNS7→6 correspondence andF4square')
