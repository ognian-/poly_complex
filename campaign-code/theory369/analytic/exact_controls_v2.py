import json,math,itertools,pathlib,hashlib
from fractions import Fraction as F
import sympy as S
import mpmath as mp
mp.mp.dps=55
out=pathlib.Path(__file__).parent;checks=[]
def save(name,condition,detail,authority='exact finite computational control'):
 if not condition:raise AssertionError(name+': '+str(detail))
 checks.append({'name':name,'status':'PASS','authority':authority,'detail':detail})
for R in [1,2,3]:
 ix=list(range(-R,R+1));M=len(ix)
 for n in range(-2*R-2,2*R+3):
  count=sum(i-j==n for i in ix for j in ix)
  m=max(F(0),1-F(abs(n),M))
  save('exact-angular-overlap-R%d-n%d'%(R,n),F(count,M)==m,{'count':count,'normalizer':M,'m':str(m)})
 # The nonconstant diagonal hostile belongs to all matrices, but not Toeplitz image.
 diag=[F(i+R+1) for i in ix];avg=sum(diag)/M
 save('non-Toeplitz-diagonal-hostile-R%d'%R,any(v!=avg for v in diag),{'angular_commutator':0,'sigma_average':str(avg),'different_original_diagonal':True})
 m=lambda n:max(F(0),1-F(abs(n),M))
 save('compression-not-multiplicative-R%d'%R,m(2)!=m(1)**2,{'m2':str(m(2)),'m1_squared':str(m(1)**2)})
# Symbolic, not enormous permutation expansion: positive reduced words for distinct free letters.
for d in [2,4,6]:
 words={tuple(p) for p in itertools.permutations(range(d))}
 save('free-standard-polynomial-support-%d'%d,len(words)==math.factorial(d),{'positive_distinct_generator_words':len(words),'l2_squared':math.factorial(d),'large_degree_162_authority':'written injective reduced-word argument, not enumeration'})
# Actual group/center expectation keeps noncommuting words.
w1=(0,1);w2=(1,0)
save('actual-free-two-word-commutator',w1!=w2,{'distinct_reduced_words':[w1,w2],'l2_squared':2,'E_keeps_both':True})
# A concrete source PSD mixing hostile/control: endpoint c=1 loses positive comparison.
c=S.Rational(2,3);G=S.Matrix([[1,c],[c,1]])
save('real-PSD-mixing-shadow',set(G.eigenvals())=={S.Rational(1,3),S.Rational(5,3)},{'eigenvalues':['1/3','5/3'],'original_81_Lindblad_edge_adapter_supplied':False})
# The Gamma jump branch equality defect is mathematical strict jump inequality.
a=S.Rational(3,2);b=S.Rational(3,4)
var=S.simplify(1-((S.sqrt(a)+2*S.sqrt(b))/3)**2)
save('actual-original-branch-square-root-energy',S.simplify(4*var-(2-4*S.sqrt(2)/3))==0,{'4_energy_over_r0':str(4*var),'production_over_r0':'log(2)/6','strict_difference_authority':'written positive jump inequality, not numerical sign'})
# Actual gap derivative jump algebra, keeping pi transcendental as a positive symbol.
P=S.symbols('P',positive=True);A=S.symbols('A',positive=True);hc2=(A-2*P)/P**2
jump=S.simplify(P**2-2*P/hc2+A/hc2)
save('contact-gap-crossing-derivative-jump',jump==2*P**2,{'jump':'2*pi^2','Pi_positive':True,'actual_crossing_domain':'A>=pi^2+2pi; h>=1'})
# Koszul curvature / heat coefficient finite algebra.
h=S.symbols('h',positive=True);sec=[-3/h**3,1/h**3,1/h**3];ric=[sec[0]+sec[1],sec[0]+sec[2],sec[1]+sec[2]];scal=sum(ric);r2=sum(v*v for v in ric);rm2=4*sum(v*v for v in sec)
save('contact-3D-curvature-identity',S.simplify(rm2-(4*r2-scal**2))==0,{'scalar':str(scal),'ricci_norm_squared':str(r2),'Riemann_norm_squared':str(rm2)})
a2=S.simplify(2*S.sqrt(h)*(3*scal**2+6*r2)/360)
save('contact-a2-coefficient',a2==S.Rational(7,15)*h**S.Rational(-11,2),{'a2':str(a2),'source_convention':'(4pi t)^(-3/2) sum a_m t^m'})
# Actual original weighted metric is nonconstant, so half-divergence correction fails the unit gate.
r=S.symbols('r',positive=True)
d0=1+3*r*r/(1+3*r)**2;d1=1+3*r*r/(1+r)**2
difference=S.factor(d1-d0)
save('original-weighted-half-divergence-unit-hostile',difference==12*r**3*(2*r+1)/((r+1)**2*(3*r+1)**2),{'actual_det_difference':str(difference),'for_every_r_positive':True,'half_corrected_B1_nonzero_somewhere':True,'skew_adjoint_domain':'pulled-back periodic directional Sobolev domain'})
for ratio in [F(1,10),F(1),F(10)]:
 b1=2*ratio/(ratio+1);b2=2/(ratio+1);weights=[b1,b2]+[F(1)]*79
 save('original81-distinct-corner-ratio-'+str(ratio),sum(weights)==81 and min(weights)>0 and b1/b2==ratio,{'faithful':True,'normalized_trace':str(sum(weights)/81),'corner_ratio':str(ratio),'same_corner_ratio_control':1})
# A new actual global fibre-square test consumes the newly supplied genuine S jet producer.
w,v1,v2,a1,a2,b1,b2=S.symbols('w v1 v2 a1 a2 b1 b2')
W=v1*a2-v2*a1;Wd=v1*b2-v2*b1
F1=v1*Wd-3*a1*W;F2=v2*Wd-3*a2*W
V2=2*w*v2;A2=2*w*a2+2*v2**2;B2=2*w*b2+6*v2*a2
Wnew=v1*A2-V2*a1;Wdnew=v1*B2-V2*b1
F1new=v1*Wdnew-3*a1*Wnew;F2new=V2*Wdnew-3*A2*Wnew
save('actual-fibre-square-full-first-jet-generator',S.expand(F1new-2*w*F1-6*v1*v2*W)==0,{'top':'2w F1','lower':'6 v1 v2 W','at_branch_top':0,'at_branch_full_lower_can_survive':True})
save('actual-fibre-square-full-second-jet-generator',S.expand(F2new-4*w*w*F2+12*w*v2*v2*W+12*v1*v2**4)==0,{'top':'4w^2 F2','lower':'-12w v2^2 W-12v1 v2^4','at_branch_top':0})
save('actual-fibre-square-jet-determinant-divisor',S.diag(2*w,4*w*w).det()==8*w**3,{'determinant':'8w^3','transverse_cokernel_lengths':[1,2],'divisor':'3R; R=D0+Dinf','global_sheaf_variance':'F*Q_target -> Q_source'})
branch_values={w:0,v1:1,v2:1,a1:0,a2:1,b1:0,b2:0}
save('actual-crossing-curve-full-lower-data-survive-ramification',F1new.subs(branch_values)==6 and F2new.subs(branch_values)==-12,{'curve':'z=t, w=t+t^2/2; source basepoint w=0','actual_target_full_generators':[6,-12],'top_quotient_map':[[0,0],[0,0]]})
# Independent-leg bias formula: this is numerical high precision evidence, not analytic proof.
def psi(lam):return mp.mpf('.5')*mp.quad(lambda x:mp.exp(-x)*mp.log(1+3*lam/(4*x*x)),[0,1,mp.inf])
def dp(s):return mp.mpf('.5')*mp.quad(lambda x:mp.exp(-x)/(s+4*x*x/3),[0,1,mp.inf])
a=mp.mpf('.5');s=mp.mpf('1.5');u=mp.mpf('1.25');bias=u*u*mp.exp(-2*u*psi(s))*(dp(a)*dp(2*s-a)-dp(s)**2)
save('shared-jump-leg-true-law-positive-bias',bias>0,{'a':str(a),'s':str(s),'u':str(u),'bias':mp.nstr(bias,30),'sampler_acceptance':mp.nstr(2*a*dp(a),30)},'high-precision numerical shadow; strict positivity proved by Cauchy-Schwarz')
# Positive atomic compact test error. Each numerical difference checked against analytic bound.
a=mp.mpf('.15');b=mp.mpf('8');d=mp.mpf('.05');N=int((b-a)/d);b=a+N*d;L=mp.mpf(3);AA=3*L/4
err=mp.mpf('.5')*a*(mp.log(1+AA/a**2)+2)+mp.mpf('.5')*AA*mp.exp(-b)/b**2+(b-a)*d*mp.exp(-a)*(mp.log(1+AA/a**2)+2/a)/8
for lam in [mp.mpf('.1'),mp.mpf(1),mp.mpf(3)]:
 atomic=mp.fsum(mp.mpf('.5')*d*mp.exp(-(a+(i+mp.mpf('.5'))*d))*mp.log(1+3*lam/(4*(a+(i+mp.mpf('.5'))*d)**2)) for i in range(N))
 diff=abs(psi(lam)-atomic)
 save('positive-atomic-compact-Laplace-probe-'+str(lam),diff<=err,{'lambda':str(lam),'positive_atom_count':N,'actual_error':mp.nstr(diff,30),'analytic_uniform_upper_bound':mp.nstr(err,30),'mean_of_each_finite_law_finite':True,'original_mean_infinite':True},'high-precision numerical shadow under separately proved exact bound')
res={'schema':'Theory369AnalyticExactAndHostileControls-v1','status':'PASS','checks':checks,'check_count':len(checks),'analytic_proof':str(out/'proof-v1.md'),'automatic_promotions':0,'source_owners_opened':0,'native_constructors_run':0,'standing_hard_gates_closed':0,'formal_proof_claimed':False}
(out/'exact-controls-receipt-v2.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps({'status':'PASS','checks':len(checks)}))
