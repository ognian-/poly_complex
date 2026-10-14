"""Actual genus-ten curve: algebraic de Rham, Hodge filtration and connection."""
from sage.all import QQ, PolynomialRing, matrix, prod
from pathlib import Path
import json
D=Path(__file__).resolve().parent
L=PolynomialRing(QQ,'l');l=L.gen();K=L.fraction_field();T=PolynomialRing(K,'t');t=T.gen()
vel=list(map(QQ,['0','1/10','-1/10','1/5','0']))
P=prod(t-i-l*vel[i] for i in range(5));Pt=P.derivative();Pl=T([a.derivative() for a in P.list()])
disc=P.discriminant(); bez=Pt.inverse_mod(P)
blocks=[]; basis=[]; old=[]
for q in range(1,6):
 cols=[];cert=[]
 for j in range(4):
  N=-QQ(q)/6*t**j*Pl; B=(t**j*Pl*bez)%P
  A,rem=(N+QQ(q)/6*B*Pt).quo_rem(P);assert rem==0
  red=A-B.derivative();assert red.degree()<=3
  assert N==red*P+B.derivative()*P-QQ(q)/6*B*Pt
  cols.append([red[i] for i in range(4)])
  cert.append({'j':j,'primitive_numerator':str(B),'reduced_polynomial':str(red),'exact_polynomial_identity':True})
  order=5*q-6*j-7
  basis.append({'q':q,'j':j,'form':f't^{j} dt/v^{q}','infinity_order':order,'holomorphic':order>=0,'deck_character':f'zeta^(-{q})'})
 M=matrix(K,cols).transpose()
 blocks.append({'q':q,'columns_are_derivatives':True,'matrix':[[str(x)for x in row]for row in M.rows()],'exact_certificates':cert,'specializations':[{'lambda':str(a),'matrix':[[str(x(a))for x in row]for row in M.rows()]}for a in[QQ(0),QQ(1)/30,-QQ(1)/15]]})
 # Reduce historical b3 form ((t-2)/2)^j v dt into the q5 basis.
 if q==5:
  for j in range(4):
   f=((t-2)/2)**j*P; original=f; primitive=T(0)
   while f.degree()>=4:
    m=f.degree()-4;c=f.leading_coefficient()/(m+QQ(5)/6)
    h=c*t**m; primitive+=h
    f-=h.derivative()*P+QQ(1)/6*h*Pt
   assert original==f+primitive.derivative()*P+QQ(1)/6*primitive*Pt
   old.append({'old_b':3,'j':j,'q5_basis_coefficients':[str(f[i])for i in range(4)],'primitive_h_times_v':str(primitive),'exact_identity':True})
assert sum(b['holomorphic']for b in basis)==10
# The four q5 classes exhaust H^{1,0} of that character; the conjugate q1
# character has no holomorphic forms. This is useful for actual Work2 maps.
out={'schema':'Theory410ActualCurveDeRham-v1','automatic_promotions':0,'curve':str(P),'parameter':'lambda=l, |l|<=1/10','discriminant':str(disc),'basis':basis,'basis_count':20,'holomorphic_count':10,'connection_blocks':blocks,'historical_b3_reduction':old,'integral_betti_input':'campaign-code/theory409/analytic/period-transport-output-v1.json','new_result':'An explicit twenty-dimensional algebraic de Rham basis, ten-dimensional Hodge filtration, five exact Gauss–Manin blocks, and exact reductions of the historical b3 forms are supplied for the actual curve family.','work2_character_application':'Any complex Betti class in the primitive sixth-root character zeta^(-5)=zeta is automatically of Hodge type(1,0), because that character has total dimension4 and all4 q5 basis forms are holomorphic. Its conjugate q1 character is(0,1). Thus the peer rational rank4 deck-stable subspace supported only in q1/q5 is a rational Hodge substructure of this actual curve H1; an algebraic abelian quotient then exists by the polarizable rational Hodge correspondence, but explicit quotient equations, integral polarization and a family marking remain separate.','hostile_controls':[{'change':'b1 forms called holomorphic','reject':'all q1 infinity orders are negative'},{'change':'b3 v dt declared already holomorphic','reject':'its exact primitive must be subtracted; direct vdt has pole order12 at infinity'},{'change':'omit exact primitive in Gauss–Manin formula','reject':'polynomial numerator identity fails'},{'change':'lambda=5','reject':'r1=r2=3/2, discriminant vanishes'}],'guards':['Characteristic0, actual smooth five-root curve, one point at infinity and declared ordered real chamber.','Algebraic de Rham comparison is over C after choosing the retained sheet; basis coefficients are rational inlambda, not integral Betti coordinates.','No K3/full134/octics or specified surface quotient follows.','The rank4 Hodge-substructure conclusion requires the peer exact deck-stability and character support; a naked H1-surjection is insufficient.','No cup-preserving higher comparison follows from affine graph cochains alone.'],'native_composable':False}
(D/'curve-derham-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS exact20 deRham basis,10 holomorphic forms,20 GM columns,4 historical reductions')
