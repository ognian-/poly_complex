from sage.all import *
from pathlib import Path
from itertools import product
import json
D=Path(__file__).parent
rows=[]
for name,N,d in [('actual-AS3-A5',24,4),('actual-AS3-J7',12,6)]:
 bound=N*d+ZZ(factorial(d)).valuation(3);rows.append(dict(receiver=name,extension_degree=N,target_rank=d,coefficient_choice='c=c0+3*sum a_j beta_j; a_j>=0, sum a_j<=rank',candidate_count=int(binomial(N+d,d)),minor_valuation_bound=int(bound),sufficient_absolute_precision=int(bound+1),cokernel_O_length_upper_bound=int(bound),old_grid_count=int((d+1)**N),input_guard='Actual integral F,V and rank-d X with unit d-minor; original scalar return and coefficient Frobenius retained. Original actual F,V matrices must be produced at stated precision.'))
# Direct finite-difference identity, including mixed coefficients and sharp p denominators.
R=PolynomialRing(ZZ,names=('a','b','c'));a,b,c=R.gens();samples=[]
for P,beta in [(3**5*a**3+3**7*a*b+2,(3,0,0)),(3**8*a*a*b+3**10*c**3-a,(2,1,0)),(3**4*a*b*c+3**5*a*a+1,(1,1,1))]:
 val=ZZ(0);evaluations=[]
 for ii in product(*(range(k+1)for k in beta)):
  z=ZZ(P(*ii));coef=prod((-1)**(beta[j]-ii[j])*binomial(beta[j],ii[j])for j in range(3));val+=coef*z;evaluations.append(z)
 coeff=P.monomial_coefficient(prod(R.gen(j)**beta[j]for j in range(3)));target=coeff*prod(factorial(k)for k in beta);assert val==target
 minimum=min(z.valuation(3)for z in evaluations if z);assert minimum<=target.valuation(3)
 samples.append(dict(polynomial=str(P),beta=list(beta),finite_difference=str(val),top_coefficient=str(coeff),factorial_loss=int(ZZ(prod(factorial(k)for k in beta)).valuation(3)),minimum_evaluation_valuation=int(minimum)))
# Exact changed semilinear model with an input rank-one map: cannot claim rank two.
R=PolynomialRing(QQ,'z');z=R.gen();K=NumberField(z*z-2,'z');z=K.gen();sig=K.hom([-z],K);F=matrix(K,[[0,3],[1,0]]);X=matrix(K,[[1,2],[3,7]]);c0=1+z;selected=[]
for a0 in range(3):
 for a1 in range(3-a0):
  cc=c0+3*(a0+a1*z);Y=3*X*cc+F*X*F*sig(cc);assert F*Y.apply_map(sig)==Y*F
  det=Y.det();selected.append(dict(a=[a0,a1],c=str(cc),determinant=str(det),rank=int(Y.rank())))
assert all(r['rank']==2 for r in selected)
out=dict(schema='Theory424QuantitativeCrystallineSelection-v1',status='PASS',source='1212.5694 coefficient formula, adapted to integral finite differences and actual crystalline minors',actual_receivers=rows,finite_difference_checks=samples,changed_semilinear_model=selected,proof='Highest degree coefficient in conjugate coordinates has valuation d(N-1). Integral conjugate-basis change has unit determinant, so some highest coefficient after c=c0+3Ba has valuation<=Nd. For |beta|=d, Delta^beta P(0)=beta! coefficient_beta. The value uses only simplex |a|<=d, and v_p(beta!)<=v_p(d!). One candidate minor has valuation<=Nd+v_p(d!).',hostile='No rank conclusion for X without a unit maximal minor, no declared precision lower than bound+1, no replacement of actual geometric F,V by equal characteristic polynomials.',remaining='Produce actual high-precision geometric F,V and run at most20475/18564 original candidates, then original Smith/kernel/polarization/filtered and95 comparisons.',automatic_promotions=0)
(D/'quantitative-crystalline-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',rows)
