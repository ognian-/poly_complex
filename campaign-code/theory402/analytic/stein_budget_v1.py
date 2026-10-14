"""Both damped original-law legs on the new requested-error perpetuity tapes."""
from sage.all import QQ,RealBallField,ComplexBallField,RealIntervalField
from pathlib import Path
import json
D=Path(__file__).parent;B=RealBallField(300);C=ComplexBallField(300);R=RealIntervalField(220)
src=json.load(open(D/'law-family-output-v1.json'));plan=src['requested_error_plans'][1];tapes=src['changed_tapes'];rows=[]
enc=lambda x:[str(R(x).lower().exact_rational()),str(R(x).upper().exact_rational())]
for c in [QQ(1)/3,QQ(3)/2]:
 z=C(0,1)*B(3*c/4).sqrt();A=5*(z*z.exp()*z.exp_integral_e(1)).real()/(2*c)
 assert R(A).lower()>0 and R(A).upper()<QQ(5)/(2*c)
 sup=R(A)+1/(R(1).exp()*c);lip=1+c*R(A)+1/R(1).exp()
 error=R(QQ(plan['combined_good_event_error_upper']));failure=R(*map(QQ,plan['combined_failure_probability_upper']))/2
 factor_error=lip*error+2*sup*failure;product_error=2*sup*factor_error
 hs=[]
 for t in tapes:
  x=R(*map(QQ,t['interval']));hs.append((x-R(A))*(-c*x).exp())
 rows.append({'damping':str(c),'original_A_c':enc(A),'changed_two_factor_values':[enc(x)for x in hs],
  'changed_product_interval':enc(hs[0]*hs[1]),'uniform_factor_expectation_error':enc(factor_error),
  'uniform_independent_product_expectation_error':enc(product_error),'same_N_and_denominator_budget':plan['terms']})
out={'schema':'Theory402RequestedErrorDampedSteinComposition-v1','rows':rows,'mathematical_source':'The exact original time-five transform and damped Stein identity; both independent perpetuity legs and safe-cell budgets are current402 producers.',
 'expectation_scope':'Uniform error bounds compare the stochastic finite-grid product law with the original independent whole laws. Displayed deterministic test inputs verify evaluation only and are not empirical expectations.',
 'remaining':'Actual seven-rule native admission, full KSD/Fisher objective identity or global optimum, original prescribed physical observation and clock.',
 'automatic_promotions':0,'native_ports':0}
(D/'stein-budget-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('two changed original Stein dampings',len(rows))
