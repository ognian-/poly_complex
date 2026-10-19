"""Exact a=3 isogeny and the two-dimensional Chow-projector correction algebra."""
from sage.all import QQ, PolynomialRing, matrix
from pathlib import Path
import json

P=Path(__file__).resolve().parent
R=PolynomialRing(QQ,'x'); x=R.gen(); F=R.fraction_field()
U=x+F(6)/(x+1)-F(3)/(x+1)**2
multiplier=1-F(6)/(x+1)**2+F(6)/(x+1)**3
assert U.derivative()==multiplier
residual=(x**3+QQ(1)/4)*multiplier**2-U**3+30*U-QQ(253)/4
assert residual==0
wrong=(x**3+QQ(1)/4)*multiplier**2-U**3+30*U+QQ(253)/4
assert wrong!=0
G_A=matrix(QQ,[[-6,3],[3,-6]])
G_S=12*G_A
assert G_S.det()==3888 and G_S*G_S.inverse()==1
# For e=sum G^-1_ij D_i x D_j, composition contracts the middle intersection G.
coeff=G_S.inverse(); assert coeff*G_S*coeff==coeff
out={
  'schema':'Theory435CMIsogenyAndProjectorCorrection-v1',
  'parameter':'a=3, c=2',
  'source_curve':'E0: y^2=x^3+1/4',
  'target_curve':'Eplus_3: N^2=U^3-30U+253/4',
  'x_map':str(U),'y_map':'y * ('+str(multiplier)+')',
  'equation_residual':str(residual),'incorrect_target_constant_rejected':True,
  'differential_multiplier':1,
  'degree':3,
  'degree_authority':'Written: nonconstant pointed elliptic morphism; x-coordinate has degree3 as rational function of x',
  'kernel':'{0,(-1,+sqrt(-3)/2),(-1,-sqrt(-3)/2)}',
  'Eomega_comparison':'Choose beta^6=-1/4; (x,y)=(beta^2 X,beta^3 Y) maps Eomega to E0',
  'graph_pair':'psi and psi composed alpha, alpha(X,Y)=(zeta3 X,Y)',
  'mixed_graph_Gram':list(map(list,G_A)),
  'K3_divisor_Gram_conditional_on_written_Chow_identity':list(map(list,G_S)),
  'algebraic_projector_coefficients':[[str(z) for z in row]for row in coeff],
  'matrix_idempotence':True,
  'transcendental_correction':'P_T=P-e_alg; written use of P D_i=D_i and transpose gives orthogonal subtraction',
  'not_certified':['global exceptional resolution by CAS','novelty','ordered primitive integral basis'],
  'automatic_promotions':0,
}
(P/'receipts/cm-isogeny-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
print('PASS a=3 rational degree-three isogeny; mixed Gram; exact algebraic projector coefficients')
