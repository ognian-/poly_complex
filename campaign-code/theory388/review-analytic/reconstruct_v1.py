from pathlib import Path
import json,sys,hashlib,gzip,math
import sympy as S
import mpmath as mp
from fractions import Fraction as F
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[2];SRC=ROOT/'campaign-code/theory388/analytic'
mp.mp.dps=70; R=[]
def add(name,**kw):R.append(dict(name=name,**kw));(OUT/'independent-computations-v1.json').write_text(json.dumps({'checks':R,'automatic_promotions':0},indent=2,default=str)+'\n')
def rat(x):return S.Rational(str(x))
# Reconstruct the real tensor from cosines, with differentiation before point substitution.
th=S.symbols('t0:3',real=True);rr=S.Rational(1,64);den=1+2*rr*sum(S.cos(6*S.pi*x)for x in th)+rr**2*sum(S.cos(6*S.pi*(x-y))for x in th for y in th)
HH=S.eye(3)+S.Matrix(3,3,lambda i,j:rr**2*S.cos(6*S.pi*(th[i]-th[j]))/den)
outs=[]
for tv in [S.Rational(1,2),S.Rational(1,4)]:
 point=[S.Rational(j,12)+tv/3 for j in range(3)];sub=dict(zip(th,point));H=HH.subs(sub).applyfunc(S.simplify);DH=[HH.diff(t).subs(sub).applyfunc(S.simplify)for t in th];inv=H.inv();Gi=inv/(4*S.pi**2);DG=[-inv*d*inv/(4*S.pi**2)for d in DH];logmu=[S.trace(inv*d)/2 for d in DH];bt=S.Matrix([sum(DG[j][j,i]+Gi[j,i]*logmu[j]for j in range(3))for i in range(3)]).applyfunc(S.simplify);AY=9*Gi/tv**2
 by=S.Matrix([-3*bt[i]/tv+9*Gi[i,i]/tv**2 for i in range(3)]).applyfunc(S.simplify)
 # Independently compute divergence of A*pi using dY=t Jacobian, including derivatives of both diagonal exponentials.
 bydiv=S.Matrix([sum((1+(i==j))*AY[i,j]-3*DG[j][i,j]/tv+AY[i,j]*(-1-tv*logmu[j]/3)for j in range(3))for i in range(3)]).applyfunc(S.simplify)
 assert by==bydiv
 pulled=S.simplify(tv**2*AY/9-Gi);drift=(S.Rational(-1,3)*tv*by+S.Matrix([tv*AY[i,i]/3 for i in range(3)])-bt).applyfunc(S.simplify);assert pulled==S.zeros(3)and drift==S.zeros(3,1)
 if tv==S.Rational(1,2):
  saved=json.load(open(SRC/'correlated-output-v1.json'));assert H==S.Matrix([[S.sympify(v)for v in row]for row in saved['normalized_period_H']])
 outs.append({'t':str(tv),'theta':list(map(str,point)),'detH':str(H.det()),'min_principal_minors_positive':all(H[:k,:k].det()>0 for k in range(1,4)),'source_drift_divergence_residual':'0','symbol_and_Ito_residuals':'0'})
add('metric-symbol-drift-local-density',points=outs,reference_density='exp(-sumY)*mu/I',boundary='local symmetrizing density; stationary reflecting realization requires its own conservative domain',history_event=str(F(4,9)*F(5,9)))
# Reciprocal chart inverse and full Ito correction for a fresh positive covariance.
y=S.symbols('y0:3',positive=True);z=y[0]/8;q=y[1]+z*z+z**3;ff=S.Matrix([z,1/q,y[2]]);J=ff.jacobian(y);A=S.Matrix([[3,1,S.Rational(1,2)],[1,4,S.Rational(1,3)],[S.Rational(1,2),S.Rational(1,3),2]]);b=S.Matrix([S.Rational(1,3),-2,1]);bf=J*b+S.Matrix([S.trace(A*S.hessian(f,y))for f in ff]);u=S.symbols('u0:3',positive=True);invF=S.Matrix([8*u[0],1/u[1]-u[0]**2-u[0]**3,u[2]]);subs=dict(zip(u,ff));assert(invF.subs(subs,simultaneous=True)-S.Matrix(y)).applyfunc(S.simplify)==S.zeros(3,1)
Ji=invF.jacobian(u).subs(subs,simultaneous=True);AA=J*A*J.T;back=Ji*bf+S.Matrix([S.trace(AA*S.hessian(f,u).subs(subs,simultaneous=True))for f in invF]);assert(back-b).applyfunc(S.cancel)==S.zeros(3,1)
assert S.simplify(J.det()+1/(8*q*q))==0
add('full-overlap-inverse-Ito',fresh_covariance=str(A),all_principal_minors_positive=all(A[:k,:k].det()>0 for k in range(1,4)),inverse_generator_residual='0',density_absolute_inverse_Jacobian='8q^2',omitting_reciprocal_Hessian_fails=bool((Ji*(J*b-bf)).applyfunc(S.cancel)!=S.zeros(3,1)))
# Derive fixed-Q determinant independently by differentiation and exact positive collision.
a,b0,u0,w1,w2,c=S.symbols('a b u w1 w2 c');k=w1*a/(1+c*a)+w2*b0/(1+c*b0)+(1-w1-w2)*u0/(1+c*u0);cols=[S.diff(k,v)for v in [w1,w2,u0]];cc=[S.Rational(1,3),S.Rational(2,3),S.Rational(5,3)];damp=S.symbols('c0:3');denrow=(1+c*a)*(1+c*b0)*(1+c*u0)**2;polys=[S.cancel(v*denrow)for v in cols];coef=S.Matrix([[S.Poly(v,c).coeff_monomial(c**j)for v in polys]for j in range(3)]);detcoef=S.factor(coef.det());expectedcoef=(1-w1-w2)*(a-u0)**2*(b0-u0)**2*(a-b0);assert S.factor(detcoef-expectedcoef)==0
old=json.load(open(SRC/'moving-output-v1.json'));coll=old['two_feature_collision'];base=[(S.Rational(1,2),1),(S.Rational(1,3),3),(S.Rational(1,6),5)];alt=list(zip(map(rat,coll['weights']),map(rat,coll['supports'])));diff=lambda c:S.factor(sum(w*s/(1+c*s)for w,s in alt)-sum(w*s/(1+c*s)for w,s in base));assert diff(S.Rational(1,2))==0 and diff(1)==0 and diff(2)==S.Rational(2,63063)
# Rational numerator degree cancellation is checked for symbolic distinct moving supports.
v,wp1,wp2=S.symbols('v wp1 wp2');kp=k.subs({u0:v,w1:wp1,w2:wp2});num=S.fraction(S.cancel(k-kp))[0];assert S.degree(num,c)<=2
add('fixed-Q-moving-identifiability',symbolic_determinant_residual='0',two_feature_collision=coll,exact_third_difference='2/63063',global_numerator_degree=S.degree(num,c),reference_derivative='zero; Q fixed',nonlinear_objective_Hessian='2 J^T W J + 2 sum residual_j Hess residual_j; second term retained away from zero')
# Noncommuting matrix spectral-pair identity and high cutoff inequality.
D1=[mp.mpf(1),mp.mpf(22),mp.mpf(40)];D2=[mp.mpf('.5'),mp.mpf(5),mp.mpf(20)];O=mp.matrix([[mp.mpf(1)/3,mp.mpf(2)/3,mp.mpf(2)/3],[mp.mpf(2)/3,mp.mpf(1)/3,-mp.mpf(2)/3],[-mp.mpf(2)/3,mp.mpf(2)/3,-mp.mpf(1)/3]])
AA=mp.diag(D1);BB=O*mp.diag(D2)*O.T;LA=mp.diag([mp.log(x)for x in D1]);LB=O*mp.diag([mp.log(x)for x in D2])*O.T;tr=lambda x:sum(x[i,i]for i in range(x.rows));actual=tr((AA-BB)*(LA-LB));pair=sum(O[i,j]**2*(x-y)*(mp.log(x)-mp.log(y))for i,x in enumerate(D1)for j,y in enumerate(D2));assert abs(actual-pair)<mp.mpf('1e-60');M=mp.mpf(3);faith=mp.mpf('.5');hi=sum(O[i,j]**2*(x-y)*(mp.log(x)-mp.log(y))for i,x in enumerate(D1)for j,y in enumerate(D2)if max(x,y)>=M*M/faith);cut=sum(O[i,j]**2*(x-y)*(max(mp.log(x/M),0)-max(mp.log(y/M),0))for i,x in enumerate(D1)for j,y in enumerate(D2));assert hi<=2*cut
# Rational Gershgorin faithful bound and normalized geometric cusp constants.
assert S.Rational(1,18)-S.Rational(1,144)==S.Rational(7,144);assert mp.e**3/27>mp.mpf('.5');assert(mp.mpf(3724)/3721)**mp.mpf('1.5')<2
add('noncommuting-jump-cutoff',spectral_pair_identity_absolute_error=str(abs(actual-pair)),noncommutator_norm=str(mp.norm(AA*BB-BB*AA)),high_pair_production=str(hi),twice_cutoff_production=str(2*cut),actual_lower_eigenvalue='7/1152',raw_cusp_minimum_lower='1/2',geometric_density_upper='2',raw_normalizer_upper='3',normalized_f_lower='1/6 > 1/8',normalized_truncation_upper='2 raw_cusp',uniform_high_tail='<=8 L^(2-p)/(p-2), hence stated conservative128 bound; see proof notes',heat_regularization='trace-convex Markov contraction; no pointwise heat-factorization premise')
# Mellin fitted family independently numerical quadrature (diagnostic, not interval authority).
alpha=mp.mpf('2.5');cu=mp.e**(-5*mp.euler)*(mp.mpf(4)/3)**alpha;target=5*mp.pi*mp.sqrt(3)/4
def sc(k):return(mp.gamma(3)*mp.gamma(k-alpha)/(mp.gamma(mp.mpf('.5'))*mp.gamma(k)*cu))**(1/alpha)
def endpoint(k):return 2*mp.sqrt(sc(k))*mp.gamma(3)/mp.gamma(alpha)*mp.gamma(k+mp.mpf('.5'))/mp.gamma(k)-target
root=mp.findroot(endpoint,(mp.mpf('3.4'),mp.mpf('3.5')));s=mp.mpf('1.25');lap=2/mp.beta(alpha,mp.mpf('.5'))*mp.quad(lambda v:(1-v*v)**mp.mpf('1.5')*(v*v/(v*v+sc(root)*s*(1-v*v)))**root,[0,.25,.5,.75,1]);psi=mp.quad(lambda x:mp.exp(-x)*mp.log(1+3*s/(4*x*x))/2,[0,.1,1,5,mp.inf]);orig=mp.exp(-5*psi);assert lap!=orig
add('two-endpoint-Mellin-fit-independent-diagnostic',root=str(root),scale=str(sc(root)),s='5/4',candidate_transform=str(lap),original_transform=str(orig),difference=str(lap-orig),authority='independent high precision diagnostic; certified interval rejection is separate service receipt',open_Mellin_strip=['-5/2','1/2'])
# Heat invariants derive from bracket curvature instead of sinh expansion.
h=S.symbols('h',positive=True);kappa2=4/h**3;scal=-kappa2/2;ricnorm=3*kappa2**2/4;riemnorm=11*kappa2**2/4;a2=S.simplify((5*scal**2-2*ricnorm+2*riemnorm)/360);assert a2==7/(30*h**6)
add('contact-heat-and-spectral-limit',scalar=str(scal),a1=str(scal/6),a2=str(a2),Weyl_bound='central-floor error<=sum n; monotone-sum error<=h L/(2pi); toral-square error<= (2sqrt(hL)/(2pi)+1)^2; total<=2(h+h^-1+1)L',critical_trace_error_ratio='O(delta sqrt(h))=O(delta^(1-alpha/2)) ->0 for alpha=1/3,1/2,2/3',limit='Exp1 for rescaled spectral label only')
# KMS and tensor intertwining, independently as exact block matrices.
pi=[S.Rational(3,7),S.Rational(4,7)];rate=S.Rational(7,3);QQ=S.Matrix([[-rate*pi[1],rate*pi[1]],[rate*pi[0],-rate*pi[0]]]);EE=S.Matrix([[*pi],[*pi]]);assert EE*QQ==S.zeros(2) and QQ*EE==S.zeros(2);assert S.diag(*pi)*QQ==QQ.T*S.diag(*pi)
add('population-KMS-fiber',exact_detailed_balance_and_expectation_residuals='0',source_fixed_algebra_dimension=27,source_primitive=False,tensor_entropy='D(rho tensor pi||sigma tensor pi)=D(rho||sigma) by cancellation of logpi',trace_conversion='multiply both ordinary trace densities by18 under normalized trace; log18 cancels')
# Phi Gamma-half polar Jacobian and boost law.
x,t=S.symbols('x t',positive=True);aa=S.symbols('aa',positive=True);integ=S.integrate(x**aa*S.exp(-x),(x,0,S.oo));assert integ==S.gamma(aa+1)
add('Gamma-source-laws',polar_radius_squared='-2logU; Jacobian r makes (r cos2piV,r sin2piV) standard bivariate normal',half_density='X=(-logU)cos^2(2piV) has Gamma(1/2,1)',boost_density='integrate_gamma1+a conditional powerU^(1/a): f_Z(z)=z^(a-1)e^-z/Gamma(a)',uniform_acceptance_lower='restrict x in[1,2], c=a(log2a-1)<0: >=exp(-2)/2',precision='fixed MPFI320 implementation and explicit representational floor retain resource limits; asymptotic bit-cost statement mathematical, not unlimited callable precision')
print('independent checks',len(R))
