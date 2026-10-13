"""Weight-five quotient symbols on changed actual nonlinear triple overlaps."""
from sage.all import QQ,PolynomialRing,matrix,vector
from pathlib import Path
import json
D=Path(__file__).parent
P=PolynomialRing(QQ,names=['v0','v1','v2','b0','b1','b2']);v=P.gens()[:3];b=P.gens()[3:]
symbols=[v[l]*(v[i]*b[j]-v[j]*b[i])for i,j in [(0,1),(0,2),(1,2)]for l in range(3)]
mons=sorted(set(m for f in symbols for m in f.monomials()),key=str);M=matrix(QQ,[[f.monomial_coefficient(m)for m in mons]for f in symbols]);assert M.rank()==8
ids=list(M.pivots()) # pivot columns, choose independent rows separately
rowids=list(M.transpose().pivots());basis=[symbols[i]for i in rowids];B=matrix(QQ,[[f.monomial_coefficient(m)for m in mons]for f in basis]);assert len(basis)==8
relation=M.left_kernel().basis()[0];assert sum(relation[i]*symbols[i]for i in range(9))==0
# Nonlinear Jacobians at three rational chart points, derivative of F=(x/(1-x/7),y+x²,z+xy).
def action(J):
 vv=J*vector(P,v);bb=J*vector(P,b);sub=dict(zip(P.gens(),list(vv)+list(bb)))
 rhs=matrix(QQ,[[f.subs(sub).monomial_coefficient(m)for m in mons]for f in basis]);return B.transpose().solve_right(rhs.transpose()).transpose()
rows=[]
G0=matrix.identity(QQ,8)
for x,y in [(QQ(1)/3,QQ(2)/5),(QQ(2)/7,QQ(-1)/4),(QQ(-1)/2,QQ(3)/8)]:
 J=matrix(QQ,[[1/(1-x/7)**2,0,0],[2*x,1,0],[y,x,1]])
 C=action(J);G=C.transpose()*G0*C
 assert C.det()==J.det()**8 and G.det()==J.det()**16
 assert G.is_positive_definite()
 rows.append({'point':[str(x),str(y)],'Jacobian_determinant':str(J.det()),'rank8_action_determinant':str(C.det()),'induced_metric_determinant':str(G.det()),'Gaussian_normalizer_ratio':str(abs(J.det())**-8),'dual_coefficient_action_determinant':str(J.det()**-8),'dual_metric_determinant_ratio':str(J.det()**-16),'dual_Gaussian_normalizer_ratio':str(abs(J.det())**8),'identity_detSchur_equals_detJ_power8':True})
out={'schema':'Theory401ThirdJetMetricGammaDensity-v1','tests':[52,10,13,64],'rows':rows,'representation':'The actual rank8weight5 polynomial-symbol substitution space carries Schur(2,1) of the rank3 Jacobian. In the saved substitution convention detC=(detJ)^8 and det(C^T C)=(detJ)^16. Coefficients of geometric jet differentials transform contragrediently by C^(-T), with determinant(detJ)^(-8); the two variances are recorded separately.','normalizer':'For the rank8Gaussian integral Z(G)=(2pi)^4/sqrt(detG), the exact change-of-coordinate factor is|detJ|^-8. Its logarithm is-8log|detJ|. In the dual coefficient convention the normalizer ratio is|detJ|^8. This is a concrete object-per-dimension/Jacobian/metric/Gamma-normalizer relation on the existing quotient.','fulljet_guard':'Lower third-jet terms Jb+3H(v,a)+C(v,v,v) survive outside the quotient. Positive local Gram determinants and GaussianGamma normalization do not create global holomorphicgluing, integralHodgecyclesororiginalRDIC/Fox-Hlaw equality.','source_guard':'The source obstructionuses theactual quotientandrank; a nonample subobjectwouldnot suffice. A Jacobian determinantisnot a primitive cycleclass or globalamplenesscertificate.','next':'Construct a connection and globaltransitiondata for the full lower-plus-top jetextension, then compare its determinantline and localGaussian density with the original markedmetric and K3 periods without equating theirstates.','automatic_promotions':0,'native_ports':0}
(D/'metric-gamma-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('metric Gamma determinant rows',len(rows))
