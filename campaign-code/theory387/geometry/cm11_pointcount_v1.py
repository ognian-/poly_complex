from sage.all import *
from pathlib import Path
import json
counts=[];traces=[]
for n in range(1,6):
 K=GF(3**n,'a');N=1+sum(1 if y==0 else 2 if y.is_square()else 0 for x in K for y in [x**11-1]);counts.append(int(N));traces.append(3**n+1-N)
c=[QQ(1)]
for m in range(1,6):c.append(-sum(c[m-i]*traces[i-1]for i in range(1,m+1))/m)
R=PolynomialRing(QQ,'X');X=R.gen();poly=sum(c[i]*X**(10-i)for i in range(6))+sum(3**(5-i)*c[i]*X**i for i in range(5));assert poly==X**10+24*X**5+243
Path(__file__).with_name('CM11-fresh-polynomial-input-v1.json').write_text(json.dumps(dict(actual_curve='y^2=x^11-1',field='F3',point_counts_n1_through5=counts,H1_traces=list(map(int,traces)),Newton_coefficients=list(map(str,c)),functional_equation='c[10-i]=3^(5-i)c[i]',polynomial=str(poly),new_proof_need='Upper bound on rational geometricNS for newly produced25divisors',Newton_slopes=['1/5 multiplicity5','4/5 multiplicity5'],Tate_twisted_H2_slope0_dimension=25,geometric_NS_upper_bound=25,argument='Only products of one slope1/5 and one slope4/5 have slope1, so no same-slope pair becomes Tate after finite extension; cycle classes inject rational NS.',automatic_promotions=0),indent=2))
print('PASS',counts,poly)
