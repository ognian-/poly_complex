from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;m=11;g=(m-1)//2;E=CyclotomicField(m);zeta=E.gen();L=LaurentPolynomialRing(E,'z');z=L.gen();Z=z+1/z;Q=PolynomialRing(QQ,'t');t=Q.gen();d0,d1=Q(2),t
for _ in range(2,m+1):d0,d1=d1,t*d1-d0
A=((d1-2)//(t-2)).sqrt();assert A.leading_coefficient()==1
# Literal quotient equation and differential pullback.
w2=z**(2*m)+6*z**m+1;Wfactor=(z-1)/z**(g+1)
assert Wfactor**2*w2==(Z-2)*(d1(Z)+6)
assert (1-z**(-2))/Wfactor==(z+1)*z**(g-1)
pulls=[Z**i*(z+1)*z**(g-1)for i in range(g)];B=matrix(E,[[p[j]for j in range(2*g)]for p in pulls])
# Pair basis is constructed independently, rather than solving the producer pull/push system.
P=matrix(E,g,2*g,lambda i,j:int(j in [i,2*g-1-i]));C=B[:,:g];assert C*P==B and C.det()!=0
lambdas=[zeta**(j+1)+zeta**(-j-1)for j in range(g)];T=C*diagonal_matrix(E,lambdas)*C.inverse();q=Q(lambdas[0].minpoly());assert list(T.charpoly())==list(q) and list(T.minpoly())==list(q) and q.degree()==g
Rho=diagonal_matrix(E,[zeta**(j+1)for j in range(2*g)]);reverse=matrix(E,2*g,2*g,lambda i,j:int(i+j==2*g-1));assert B*reverse==B and T*B==B*Rho*(1+reverse)
assert B*Rho.inverse()*(1+reverse)==T*B and B*Rho*(1-reverse)!=0
unit=-(q-q[0])//t/q[0];assert q[0] in [-1,1]and unit(T)*T==1 and T*T!=1
# The affine correspondence equations follow directly from the actual map and are F-rational.
a=zeta+1/zeta;V=zeta*z+1/(zeta*z)
assert V**2-a*Z*V+Z**2+a*a-4==0
assert A(Z)*Wfactor==(z**m-1)/z**m
assert A(V)*(zeta*z-1)/(zeta*z)**(g+1)==A(Z)*Wfactor
# Complex conjugation changes rho to rho^-1; precomposing by iota leaves pi and changes the other leg back.
assert (1/z+z)==Z
# On w, iota multiplies by -z^-m; verify pi rho^-1 iota and pi rho have the same second coordinate.
left=(zeta**(-1)/z-1)*(-z**(-m))/(zeta**(-1)/z)**(g+1)
right=(zeta*z-1)/(zeta*z)**(g+1)
assert left==right
# Explicit hostile scalar/normalization controls.
assert list((T/2).charpoly())!=list(q) and T*T!=identity_matrix(E,g)
out={'schema':'Theory427CM19IndependentFollowup-v2','status':'PASS','m':m,'genus':g,'q':str(q),'independent_pair_change_basis_determinant':str(C.det()),'actual_quotient_and_basis':True,'trace_without_half_normalization':True,'Rosati_reversed_leg_same_action':True,'real_field_cycle_descent_via_iota':True,'affine_correspondence_equations_on_actual_image':True,'unit_inverse_polynomial':str(unit),'not_principal_polarization_preserving':True,'original_marked_H1_or_full_CM_claim':False,'source_qualification':'Use Smith pull/push adjunction and characteristic-zero faithfulness; no general scalar-Rosati-norm inference for arbitrary Jacobian isogenies.','automatic_promotions':0}
(D/'cm19-independent-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent changedm11 literal map, pair-basis trace, field descent, unit and polarization hostile')
