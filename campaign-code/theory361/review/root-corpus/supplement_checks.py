"""Independent algebraic-graph/jet checks; no root constructor imports."""
import hashlib
import json
from pathlib import Path
import sympy as s

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
t,a,b,r=s.symbols('t a b r',positive=True)
inverse=sum((-1)**k*s.binomial(3*k,k)/(2*k+1)*a**k/b**(3*k+1)*t**(2*k+1)
            for k in range(6))
residual=s.Poly(s.expand(a*inverse**3+b*inverse-t),t)
jet_pass=all(s.simplify(residual.nth(k))==0 for k in range(12))
reported=json.loads((ROOT/'campaign-code/theory361/root-eml-stein/algebraic-eml-output.json').read_text())
fixture_coefficients=[str(s.Poly(inverse.subs({a:1,b:1}),t).nth(k)) for k in range(8)]
fixture_pass=fixture_coefficients==reported['inverse_series_through7']
denom=3*a*r*r+b
first=1/denom
second=s.simplify(s.diff(first,r)*first)
third=s.simplify(s.diff(second,r)*first)
deriv_pass=(s.simplify(second+6*a*r/denom**3)==0
            and s.simplify(third-(90*a*a*r*r-6*a*b)/denom**5)==0)

# Track auxiliary graphs rather than assuming every substituted relation stays
# nonzero. A generic admissible composition has block triangular Jacobian.
x,h,z,w=s.symbols('x h z w')
graph=s.Matrix([z**3+z-x,w**3+w-z])
jac=graph.jacobian([z,w])
graph_pass=s.factor(jac.det())==(3*z*z+1)*(3*w*w+1)

# At the real points the diagonal graph denominators are positive; extracting
# either composed value is algebraic even on a constant/dependent input chart.
u,v,X,Y=s.symbols('u v X Y')
inv_graph=s.Matrix([X-u,Y+X**2-v])
inv_jac=inv_graph.jacobian([X,Y])
noncritical_pass=inv_jac.det()==1 and (v-u*u).subs({u:t,v:t*t})==0

# A deliberately bad certificate vanishes under a dependent substitution. The
# valid analytic primitive graph and its Jacobian remain explicit.
bad_relation=h*(z*z-1-x)
bad_pass=bad_relation.subs(h,0)==0 and s.diff(z*z-1-x,z).subs({x:0,z:1})==2

packet={'schema':'Theory361AlgebraicEMLSupplementIndependentValidation-v1',
        'automatic_promotions':0,'root_constructor_calls':0,'root_checker_replays':0,
        'question_sha256':hashlib.sha256((HERE/'supplement-questions-before-experiments.json').read_bytes()).hexdigest(),
        'checks':[
         {'id':'Lagrange-inverse-jets-through11','passed':jet_pass,
          'coefficient_formula':'(-1)^k binom(3k,k)/(2k+1) * a^k/b^(3k+1)',
          'fixture_coefficients_through11':[str(s.Poly(inverse.subs({a:1,b:1}),t).nth(k))for k in range(12)]},
         {'id':'frozen-root-fixture-jet-comparison','passed':fixture_pass},
         {'id':'inverse-derivative-rational-closure','passed':deriv_pass,
          'r_prime':str(first),'r_second':str(second),'r_third':str(third)},
         {'id':'composed-cubic-auxiliary-graph','passed':graph_pass,'jacobian_determinant':str(s.factor(jac.det()))},
         {'id':'noncritical-inverse-dependent-chart','passed':noncritical_pass,
          'map':'(X,Y)->(X,Y+X^2)','inverse':'(u,v)->(u,v-u^2)','dependent_input':'(t,t^2)'},
         {'id':'degenerate-chosen-certificate-hostile','passed':bad_pass,
          'bad_relation':'h*(z^2-1-x)=0','substitution':'h=0',
          'retained_good_graph':'z^2-1-x=0 at (x,z)=(0,1)','good_graph_jacobian_at_basepoint':2}
        ],
        'authority':'exact finite algebraic checks; written closure/analytic/transcendence proof separate',
        'formal_analytic_claims':False}
packet['passed']=all(c['passed']for c in packet['checks'])
(HERE/'supplement-validation-v1.json').write_text(json.dumps(packet,indent=2)+'\n')
print(json.dumps({'passed':packet['passed'],'families':len(packet['checks'])}))
