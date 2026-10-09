"""Actual one-atom polynomial fibre, differential field and inverse guard.

Symbolic checks supplement the written all-degree growth argument. They do
not decide analytic germ equality or import unital Wilkie completeness.
"""
import json
from pathlib import Path
import sympy as S
OUT=Path(__file__).resolve().parent
x=S.Symbol('x',positive=True);a,b=S.symbols('A B')
def D(q):return S.diff(q,x)+S.diff(q,b)/x+S.diff(q,a)*a*(b+1)
def actual(q):return q.subs({a:x**x,b:S.log(x)})
def main():
 fixtures=[(x+a)*(1+b)**2, (2+x*a+b*b)/(x*a*(1+b)), (a*a-x*b)/(x*x+b*b+1), (b+a/x)/(2+a+b*b)]
 rows=[]
 for q in fixtures:
  expected=S.diff(actual(q),x);transport=actual(D(q))
  assert S.simplify(expected-transport)==0
  rows.append(dict(raw_formal_operand=str(q),formal_differential=str(S.factor(D(q))),actual_positive_chart_function=str(actual(q)),independent_expected_derivative=str(expected),exact_calculus_square=True,domain='x>0 andliteral denominatornonzero'))
 # An actual new polynomial combination, with independently expanded formal
 #constant coefficients, not one derivative of a previously completed jet.
 p=(a+x*b+1)*(a-x*b+2)
 assert S.expand(p)==a*a+3*a-x*x*b*b+x*b+2
 out=dict(schema='Theory365ActualOneAtomDifferentialField-v1',automatic_promotions=0,
  actual_atom='A(x)=x^x onx>0',original_polynomial_receiver='R[x,A]',expanded_receiver='K=R(x,B,A),B(x)=logx',
  function_faithfulness='highestAdegree dominates; every nonzeropolynomial coefficient inx,logx has leadingc*x^d*(logx)^j',
  formal_derivation='Dx=1;DB=1/x;DA=A(B+1), extendedbyLeibniz/quotientrule',fixtures=rows,
  exact_polynomial_fibre_fixture=dict(input=str(p),expanded=str(S.expand(p)),actual=str(actual(p))),
  derivative_obstruction='A(B+1) isnot inR[x,A]; highestAdegree<=1 wouldforce apolynomial inx asymptotic tologx+1',
  marked_inverse=dict(function='I(t)>=1, I(t)^I(t)=t ont>=1',large_t_bounds='logt/loglogt <= I(t) <= logt forlarge t',asymptotic='I(t)~logt/loglogt',
    rational_receiver_obstruction='every nonzeroK(t) element has leadingc*(t^t)^m*t^d*(logt)^j withm,d,jintegers;nonecanmatchI',inverse_in_current_differential_field=False),
  exponential_inverse_obstruction='exp(x) isalso outsideK by the sameleadingform comparison;partialinversion ofB therefore genuinelyenlargesK',
  source_Wilkie_unital_theorem_imported=False,analytic_germ_decidability=False,
  nonclaims=['genericEMLclassification','operationclosureunderallrealpowers','complexbranchreceiver','originalglobalpolyobjectisomorphism'])
 (OUT/'real-atom-differential-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
 print('actual oneatom polynomial/differentialfield:4 literal calculus squares PASS; inverse obstruction written',flush=True)

if __name__=='__main__':main()
