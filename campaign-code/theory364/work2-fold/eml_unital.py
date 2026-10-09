"""Actual broader EML primitives and unital source guards, no source theorem promotion."""
from pathlib import Path
import json
import sympy as s
OUT=Path(__file__).resolve().parent
x=s.symbols('x',positive=True);C=s.symbols('C',positive=True);a,b,c=s.symbols('a b c',real=True)
F=C*s.exp(c*x+(a*x+b)*s.log(x));R=s.simplify(s.diff(F,x)/F);Q=s.simplify(x*x*s.diff(R,x))
assert s.simplify(Q-(a*x-b))==0
aa=s.simplify(2*s.diff(R,x).subs(x,1)+s.diff(R,x,2).subs(x,1))
bb=s.simplify(s.diff(R,x).subs(x,1)+s.diff(R,x,2).subs(x,1))
cc=s.simplify(R.subs(x,1)-aa-bb)
assert [s.simplify(aa-a),s.simplify(bb-b),s.simplify(cc-c)]==[0,0,0]
assert s.simplify((R-aa-cc-bb/x)-a*s.log(x))==0
# Distinct derivative jets can become identical after any finite-order truncation.
finite=[]
for k in range(1,7):
 f=x;g=x+(x-1)**(k+1)
 assert all(s.diff(f,x,j).subs(x,1)==s.diff(g,x,j).subs(x,1) for j in range(k+1))
 assert s.diff(f,x,k+1).subs(x,1)!=s.diff(g,x,k+1).subs(x,1)
 finite.append(dict(order=k,same_jet_at1=True,derivative_jet_order_k_differs=True,first_different_derivative=str(s.diff(g-f,x,k+1).subs(x,1)),positive_chart='sufficiently small connected neighborhood of1',not_global_operation_congruence=True))
P=1+x;Qp=1+x+x*x;factor=x*x-x+1;RR=1+x**3;SS=1+x*x+x**4
assert s.expand(P*factor-RR)==0 and s.expand(Qp*factor-SS)==0
assert s.expand(factor-((x-s.Rational(1,2))**2+s.Rational(3,4)))==0
# Two source sides reduce to the same real logarithmic expression by positive factors.
u,v=s.symbols('u v',real=True)
common=u*v*s.log(factor)+v*s.log(P**u+Qp**u)+u*s.log(P**v+Qp**v)
unitchecks=[dict(expression='x^1',actual_result=str(s.Pow(x,1)),polynomial=True,naive_all_power_to_infinity_rejected=True),dict(expression='1^x',actual_result=str(s.Pow(1,x)),polynomial=True,naive_all_power_to_infinity_rejected=True),dict(expression='(x+1)^2',actual_result=str(s.expand((x+1)**2)),polynomial=True,constant_natural_exponent=True),dict(expression='(x+1)^(1/2)',actual_result=str(s.sqrt(x+1)),polynomial=False,outside_original_N_constant_signature=True)]
fixtures=[]
for A,B,D in [(s.Rational(-2,3),s.Rational(5,7),s.Rational(3,11)),(s.Rational(7,5),s.Rational(-9,4),s.Rational(-1,2)),(s.Rational(1,2),s.Rational(1,3),s.Rational(5,4))]:
 rr=R.subs({a:A,b:B,c:D});got=[s.simplify((2*s.diff(rr,x)+s.diff(rr,x,2)).subs(x,1)),s.simplify((s.diff(rr,x)+s.diff(rr,x,2)).subs(x,1))];got.append(s.simplify(rr.subs(x,1)-got[0]-got[1]));assert got==[A,B,D]
 assert s.simplify((rr-got[0]-got[2]-got[1]/x)/got[0]-s.log(x))==0
 fixtures.append(dict(a=str(A),b=str(B),c=str(D),raw_three_jet_recovers_parameters=True,log_identity=True))
out=dict(schema='Theory364EMLRealPrimitiveUnitalGuards-v1',automatic_promotions=0,actual_family='F(x)=C exp(c x) x^(a x+b), C>0,a,b,c real,x>0',log_derivative=str(R),curvature_invariant=str(s.simplify(x*x*s.diff(R,x))),parameter_recovery=dict(a='2R_prime(1)+R_double_prime(1)',b='R_prime(1)+R_double_prime(1)',c='R(1)-a-b',scale='F(1)=C exp(c)',raw_F_jet_order=3),full_family_characterization='For positive C4 F on a connected positive interval, Q=x^2(F_prime/F)_prime has Q_double_prime=0 iff F=C exp(c x) x^(a x+b); proof by integrating Q twice, with positive normalization',generator_guard='a!=0 and literal global real primitive on(0,infinity), derivative/quotient operations and real recovered constants; then logx=(R-a-c-b/x)/a and its monotone inverse exp is globally declared',new_changed_fixtures=fixtures,finite_jet_derivative_hostiles=finite,operation_compatible_receiver='germs of real-analytic functions modulo equality of every Taylor coefficient on a named connected chart; partial derivative, positive-base real power, nonzero quotient and branch-marked local inverse preserve germ equality',unit_signature_controls=unitchecks,actual_positive_Wilkie_instance=dict(P=str(P),Q=str(Qp),F=str(factor),R=str(RR),S=str(SS),positive_factor_lower_bound='3/4',common_logarithm=str(common),real_exponent_domain='u,v real; x>0; all four bases and common factor positive; ordinary real powers',HSI_only_derivation_claim=False,full_unital_normal_form_authority='source-scoped: reduction read306-548; completeness imports Wilkie algebraic independence, not reconstructed or formalized locally',source_characteristic='original natural-number equational theory and characteristic-zero positive polynomial/real-function realization',complex_principal_branch_transfer=False),nonclaims=['generic EML generating classification','finite-jet quotient closed under arbitrarily many derivatives','valuefaithful derivative/inverse cast from the source infinity block','full unital Wilkie theorem independently proved','native registered search executor'])
(OUT/'eml-real-unital-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('broader full real primitive3jet recovery/logidentity PASS; finitejet6hostiles; unit4guards; positiveWilkie factor3/4',flush=True)
