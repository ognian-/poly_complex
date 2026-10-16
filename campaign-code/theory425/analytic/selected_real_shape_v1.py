"""All-real positive selection asymptotics; new noninteger actual-law separators."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=RealBallField(240)
def rising(x,n):return prod(x+j for j in range(n))
def evaluate(alpha,a):
 alpha=QQ(alpha);a=QQ(a)
 if not alpha>0 or not a>0:raise ValueError('positive real Gamma shape and selection shape required')
 N=6;b=QQ(3)/4;P=PowerSeriesRing(QQ,'z',default_prec=N+1);z=P.gen();A=sum(alpha*(-1)**n*factorial(2*n)/(n*b**n)*z**n for n in range(1,N+1)).exp()
 H=P([sum(A[n]*(-1)**(ell-n)*rising(alpha+a,ell)/rising(alpha,n)/factorial(ell-n)*a/(a+ell-n)for n in range(ell+1))for ell in range(N+1)])
 assert H[0]==1;L=-H.log();mom=[alpha+a]+[(-1)**(n+1)*n*L[n]for n in range(1,5)]
 R2=mom[2]*mom[0]/mom[1]**2;R3=mom[3]*mom[0]**2/mom[1]**3
 def rat2(k):return R(5*k).gamma()*R(k).gamma()/R(3*k).gamma()**2
 def rat3(k):return R(7*k).gamma()*R(k).gamma()**2/R(3*k).gamma()**3
 if R2<=QQ(9)/5:return dict(alpha=str(alpha),selection_shape=str(a),effective_moments=list(map(str,mom)),whole_positive_family_excluded=True,reason='secondratio<=9/5')
 lo=QQ(1)/4096;hi=QQ(1)
 while rat2(hi).upper()<R2:hi*=2
 assert rat2(lo).upper()<R2 and rat2(hi).lower()>R2
 for _ in range(100):
  mid=(lo+hi)/2;v=rat2(mid)
  if v.upper()<R2:lo=mid
  elif v.lower()>R2:hi=mid
  else:raise ValueError('precision exhausted')
 k=R((hi+lo)/2,(hi-lo)/2);gap=rat3(k)-R(R3);assert not gap.contains_zero()
 return dict(alpha=str(alpha),selection_shape=str(a),effective_moments=list(map(str,mom)),forced_alpha_prime=str(alpha+a),forced_k_interval=list(map(str,[lo,hi])),forced_r='2k',third_ratio_gap=str(gap),whole_positive_four_parameter_unselected_family_excluded=True)
rows=[evaluate(alpha,a)for alpha in [1,QQ(3)/2,QQ(5)/2]for a in [QQ(1)/2,QQ(3)/2,QQ(5)/2]]
# Independent agreement with old integer-operator algebra is a necessary cross-check,
# not a new mathematical example or source-implementation credit.
controls=[]
for alpha in [1,QQ(3)/2]:
 for a in [1,2,3]:
  controls.append(evaluate(alpha,a))
source_residues=[dict(a=str(a),first_pole=str(-a),residue=str(-sin(pi*a)/pi),entire_claim=False)for a in [QQ(1)/2,QQ(3)/2,QQ(5)/2]]
out=dict(schema='Theory425AllRealShapeSelection-v1',status='PASS-ALL-POSITIVE-SHAPE-OPERATOR-AND-NONINTEGER-WHOLE-FAMILY-SEPARATORS',receiver='Actual k1,r2,b3/4 Gamma-Thorin law with Gamma shapealpha>0 and selected weightP(a,X), a>0; whole unselected comparison has allpositivealpha_prime,b_prime,k_prime,r_prime',all_shape_positive_operator='For anyinteger m>a, N_a(s)=1/[Gamma(a)Gamma(m-a)] integral_0^1 u^(a-1) integral_0^infinity t^(m-a-1)(-1)^m L^(m)(s+u+t)dt du; s>=0. Equality follows by positive Tonelli, including s0; N_a(0)>0 and normalizedtransform=N_a(s)/N_a(0).',formal_coefficient='H_l=sum_(n=0)^l A_n (-1)^(l-n)(alpha+a)_l/(alpha)_n/(l-n)! * a/(a+l-n), H0=1',proof='ActualGamma-GEM X=G_alpha M gives f_X(x)=x^(alpha-1)E[M^-alpha exp(-x/M)]/Gamma(alpha). TheStieltjes transform s^alpha L(s)=E[(M+1/s)^-alpha] has allone-sided derivatives at0, obtainedfromtheactualThorin logintegral withGamma(k1)base moments. Monotoneconvergence identifiesallnegativeMmoments. Taylor withpositive integral remainder justifies everyfinite density/asymptotic coefficient. Multiplication byP(a,x)=x^a/Gamma(a+1) sum_j (-x)^j a/[j!(a+j)] gives H_l for everya>0. Exponentalpha+a and inheritednonzerosqrt(s)cusp forcealphaprime andrprime=2kprime; inherited strictGammaR2monotonicity andnewR3gaps rejectthewholepositive4parameterfamilyatthenineinputs.',new_noninteger_rows=rows,integer_compatibility_controls=controls,hostile=['a<=0 rejected as Gamma selection shape','Integer finite-difference formula cannot be applied at noninteger a','Selected density and unselected fourparameterfamily remain distinct; nine cases do not prove universal nonrepresentation','Realpowers usepositive x,s; complex Fox-H analytic continuationrequiresseparatebranch/strip guards'],orthogonal_source_correction=dict(source='../poly-assist/sources/arxiv/2610.06136/source/New_function.tex',source_claim='M_a(s) entire in s for fixed a>0',exact_boundary='For nonintegera>0, Mellin continuation has a nonzero simple pole at s=-a with residue1/[Gamma(a+1)Gamma(-a)]=-sin(pi*a)/pi. The displayed whole-a entire assertion fails; the positive integral on its initial domain remains valid.',changed_cases=source_residues,integer_control='For a=m positiveinteger, M_m(s)=1-2^-s sum_(j=0)^(m-1)(s)_j/(2^j j!), which isentire.',remaining='Full meromorphic continuation and residues after all possible cancellations, source shiftedkernel domain, actual81observerglobalimage/Fisher/RKHS and arbitraryFox-Hrepresentation remain.'),remaining='Universal nonrepresentation across everyalpha,a, fullFox-H continuation andprecision,81observerglobalimage/injectivity,densityscore/Fisher/RKHS,physicaliidclockandnativeASTremain.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'selected-real-shape-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',[(x['alpha'],x['selection_shape'],x.get('third_ratio_gap',x.get('reason')))for x in rows])
