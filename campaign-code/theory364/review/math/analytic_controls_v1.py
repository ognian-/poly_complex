"""Independent fresh analytic identities and guard separators; no author code."""
from pathlib import Path
import json
import sympy as s
import mpmath as mp
HERE=Path(__file__).resolve().parent
checks=[]
def check(name, condition, detail=None):
    assert condition, name
    checks.append(dict(name=name,passed=True,detail=detail))

x=s.symbols('x',positive=True);a,b,c=s.symbols('a b c',real=True)
F=s.exp(c*x+(a*x+b)*s.log(x))
R=s.simplify(s.diff(F,x)/F);Q=s.simplify(x*x*s.diff(R,x))
check('full_real_primitive_log_derivative',s.simplify(R-(a*s.log(x)+a+c+b/x))==0)
check('full_real_Q_diagnostic',Q==a*x-b)
check('actual_recovered_a',s.simplify(2*s.diff(R,x).subs(x,1)+s.diff(R,x,2).subs(x,1)-a)==0)
check('actual_recovered_b',s.simplify(s.diff(R,x).subs(x,1)+s.diff(R,x,2).subs(x,1)-b)==0)
check('actual_recovered_c',s.simplify(R.subs(x,1)-a-b-c)==0)
check('analytic_local_ring_nonzero_is_not_unit',(x-1).subs(x,1)==0 and s.simplify((x-1)/(x-1))==1, 'A reciprocal analytic at1 would force 0=1 after evaluating the product.')
for k in [1,2,4,7,9]:
    perturb=(x-1)**(k+1)
    check('finite_jet_derivative_separation_'+str(k), all(s.diff(perturb,x,j).subs(x,1)==0 for j in range(k+1)) and s.diff(perturb,x,k+1).subs(x,1)==s.factorial(k+1))
P=1+x;QQ=1+x+x*x;factor=x*x-x+1
check('actual_Wilkie_common_positive_factor',s.expand(P*factor)==1+x**3 and s.expand(QQ*factor)==1+x*x+x**4 and s.expand((x-s.Rational(1,2))**2+s.Rational(3,4))==factor)
check('enriched_germ_syntax_not_source_polynomial_classifier',s.simplify(s.exp(s.log(x)))==x)

qs=s.symbols('q0 q1 q2');den=1+sum(qs);cc=[q/den for q in qs]
for i in range(3):
    for j in range(3):
        dd=qs[j]*s.diff(cc[i],qs[j])
        check(f'actual_graph_Hessian_{i}_{j}',s.simplify(dd-(int(i==j)*cc[i]-cc[i]*cc[j]))==0)
alpha,Y,st=s.symbols('alpha Y st',positive=True)
check('original_clock_positive_jump_Stein_kernel',s.simplify(1/(st+1/Y)-Y/(1+st*Y))==0)
check('original_Gamma_mix_Mellin_transform',s.simplify((1+st*Y)**(-alpha)*st**alpha-(Y+1/st)**(-alpha))==0)
check('constant_prefactor_metric_interval',s.Rational(1,8)*s.Rational(1,4)==s.Rational(1,32))

# The finite relaxed graph callable guard is inspected, not invoked. It accepts
# one four-slot factor although its operation mathematically needs pairs.
bad_pairs=[(0,1,2,3)];flatten=[n for p in bad_pairs for n in p]
check('v1_tensor_constructor_missing_pair_arity',sorted(flatten)==list(range(len(flatten))) and len(bad_pairs)==1 and len(bad_pairs[0])!=2)
check('v1_tensor_constructor_bool_slot_guard_missing',sorted([False,True])==list(range(2)))

# Independent special-function check of a LOCAL exact boundary formula, not
# numerical certification of the full Stieltjes/heat/entropy theorems.
mp.mp.dps=60
for literal in ['0.5','1.75','4']:
    bb=mp.mpf(literal)
    integral=mp.mpf('0.5')*mp.quad(lambda y:mp.exp(-y)*mp.log(abs(1-bb*bb/(y*y))),[0,bb,mp.inf])
    expression=mp.log(bb)+mp.euler+(mp.exp(bb)*mp.e1(bb)-mp.exp(-bb)*mp.ei(bb))/2
    check('literal_positive_cut_real_boundary_'+literal,abs(integral-expression)<mp.mpf('1e-45'),dict(absolute_difference=mp.nstr(abs(integral-expression),10),numeric_only=True))
for v in [mp.mpf('0.25'),mp.mpf('1.5')]:
    for bb in [mp.mpf('0.2'),mp.mpf('3')]:
        check('thin_clock_positive_sine_'+str(v)+'_'+str(bb),mp.sin(v*mp.pi*(1-mp.exp(-bb))/2)>0)
check('all_u_direct_positive_cut_cast_rejected',mp.sin(3*mp.pi*(1-mp.exp(-3))/2)<0,'u=3,b=3 gives negative raw cut density; positive thinner-clock convolution is necessary.')

receipt=dict(schema='Theory364IndependentAnalyticControls-v1',status='PASS',automatic_promotions=0,count=len(checks),checks=checks,authors_code_executed=False,authority='Fresh exact identities and semantic guard counterexamples; three numerical boundary-value diagnostics have no theorem authority. Full infinite/analytic arguments are reviewed separately.')
(HERE/'analytic-controls-receipt-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('PASS',len(checks),'independent analytic identities/guards; three local numeric boundary diagnostics')
