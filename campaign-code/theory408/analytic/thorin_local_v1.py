"""Exact four-log-cumulant inverse certificate on the actual Thorin family."""
from fractions import Fraction as Q
from pathlib import Path
import json,hashlib
from sage.all import matrix,QQ
D=Path(__file__).resolve().parent
H=lambda n:sum((Q(1,j)for j in range(1,n+1)),Q(0))
# Euler's constant term in column4 is n*gamma and disappears by column2.
J=matrix(QQ,[[1,n,H(8-n)-H(8),-n*H(8-n)]for n in range(1,5)])
assert J.det()!=0
N=max(sum(abs(x)for x in row)for row in J.inverse().rows())
rho=QQ(1)/(32*N+10);q=9*N*rho
assert rho<QQ(1)/10 and q<QQ(1)/2
rows=[]
for alpha,b,k,r in [(Q(5,2),Q(3,4),9,1),(Q(7,3),Q(5,4),11,2),(Q(1,2),Q(3,4),1,2)]:
 if k<=4*r:rows.append({'parameters':list(map(str,(alpha,b,k,r))),'status':'rejected','guard':'k > 4r required for four finite cumulants'});continue
 from math import factorial
 vals=[alpha*b**n*Q(factorial(k-r*n-1),factorial(k-1)) for n in range(1,5)]
 rows.append({'parameters':list(map(str,(alpha,b,k,r))),'status':'finite-cumulants','kappa_n_over_factorial_n_minus_1':list(map(str,vals))})
out={'schema':'Theory408ThorinFourCumulantLocalInverse-v1','automatic_promotions':0,'coordinate_order':['log(alpha)','log(b)','k','r'],'center':['arbitrary finite A0','arbitrary finite B0','9','1'],
'features':'F_n=log(kappa_n/(n-1)!)=A+n B+log Gamma(k-nr)-log Gamma(k), n=1..4; k>4r.',
'exact_Jacobian_with_column4_Euler_term_removed':[list(map(str,row))for row in J.rows()],
'determinant':str(J.det()),'inverse_infinity_norm':str(N),'certified_supnorm_radius':str(rho),'preconditioned_Jacobian_defect_upper':str(q),'inverse_Lipschitz_constant':str(2*N),'noise_to_parameter_bound':'Both parameters in this box and each log-cumulant observation/fit error <= eta imply parameter error <=4 N eta.',
'proof':'For x>=4, trigamma(x)=sum_(m>=0)(x+m)^-2 <=1/x²+1/x<=5/16. On the rho<=1/10 box, every k-nr>=4.5. Row-sum variation of the last two Jacobian columns is <=(n²+2n+2)(5/16)rho<9rho. Thus ||J0^-1(J-J0)||_infty<=9 N rho<1/2. Integrate along the convex segment to obtain ||F(u)-F(v)||_infty>=(1/(2N))||u-v||_infty. The actual J0 differs in column4 by EulerGamma times column2; the recorded exact rational matrix uses the shear Btilde=B+EulerGamma*r. Its norm certificate is for this SHEARED coordinate; see coordinate correction below.',
'coordinate_correction':'Use coordinates (A, Btilde=B+EulerGamma*r, k, r). Then F_n=A+n Btilde+logGamma(k-nr)-logGamma(k)-n EulerGamma*r. The exact rational J is the derivative in these coordinates at (k,r)=(9,1). The same variation bound holds because EulerGamma is constant. All radii and inverse bounds are in this sheared coordinate, not unsheared log(b).',
'checks':rows,'guards':['This is a local four-CUMULANT theorem on an explicit small box around k9,r1, not the earlier finite Laplace-observer theorem and not a claim on all compact parameter boxes.','The original k1,r2 law has infinite moments and is explicitly rejected by this adapter.','Finite observer/margin existence on arbitrary positive compact K retains its dependence on K and chosen epsilon.','The fixed bounded Laplace-window hostile remains valid; these unbounded moment features are a different observation norm.','No Fisher/RKHS equality, global inverse, finite Gamma-product/Fox-H representation or native sampler is inferred.'],'native_composable':False}
out['coordinate_order']=['log(alpha)','log(b)+EulerGamma*r','k','r']
(D/'thorin-local-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',J.det(),N,rho,q)
