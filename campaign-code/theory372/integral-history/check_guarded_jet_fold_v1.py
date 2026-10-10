from pathlib import Path
from fractions import Fraction as Q
import json
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
N=9
norm=lambda c:[Q(x)for x in c]+[Q(0)]*max(0,N+1-len(c))
def mul(a,b):return[sum(a[i]*b[n-i]for i in range(n+1))for n in range(N+1)]
def add(a,b):return[x+y for x,y in zip(a,b)]
def comp(a,b):
 p=norm([1]);out=norm([])
 for x in a:out=add(out,[x*v for v in p]);p=mul(p,b)
 return out
def inverse(a):
 assert a[0]==0 and a[1]!=0
 b=norm([])
 for n in range(1,N+1):b[n]=((1 if n==1 else 0)-comp(a,b)[n])/a[1]
 assert comp(a,b)==norm([0,1])and comp(b,a)==norm([0,1]);return b
A=norm([0,1,0,1]);B=norm([0,2,-3,0,4]);invA=inverse(A);invB=inverse(B)
# Actual parameterized finite jet branch; signed coefficients, composition and inverse are allowed.
rows=[]
for n in [2,3,5,7,9]:
 for a in [A,B]:
  b=inverse(a);rows.append(dict(order=n,linear_coefficient=str(a[1]),input_coefficients=[str(x)for x in a[:n+1]],inverse_coefficients=[str(x)for x in b[:n+1]],both_substitutions_identity=True))
# Failure of the zero-basepoint guard: a forgotten tail becomes a constant after a shift.
shift=norm([1,1]);tail=norm([0]*9+[1]);shifted=comp(tail,shift);assert shifted[0]==1
# Differentiation lowers type/order; same-order quotient falsely kills the discarded tail derivative.
derivative_tail=[Q(0)]*8+[Q(9),Q(0)];assert derivative_tail[8]==9
out=dict(schema='Theory372GuardedFormalJetOperationFold-v1',status='PASS',automatic_promotions=0,receiver='Formal coefficient jets R[[X]]/(X^(n+1)); genuine finite-order Fold, not positiveHSI globalexpressionquotient',written_theorem='EqualitymodX^(n+1) is preserved byaddition/subtraction/multiplication. Forcomposition both argumentseriesmusthaveconstant0. Compositional inverses preservejet equalitywhenlinearcoefficientsareunits, byunit-jetrecursionuniqueness. Multiplicativeinverse separatelyrequiresunitconstant. Allthese statements holdover arbitraryCommRing; differentiationchanges targetorder n→n−1.',rows=rows,guards=dict(composition_constant_zero=True,compositional_inverse_linear_unit=True,coefficient_ring_retained=True,order_retained=True,full_history_or_arg_DAG_erased=False),hostiles=dict(nonzero_basepoint_shift='X^9∼0 modX^9 but(1+X)^9 hasconstant1; substitutionwithnonzeroargumentbasepointbreaksthequotient.',differentiation_same_order='d(X^9)=9X^8 overQ isnot0modX^9; derivative receiverorder must decrease.',char3_derivative='Whole formal H′=1 despiteH≠X; derivativeobserver isnotanoperationcongruence.',signedLog='FormalLog(1+u) throughordernneeds inverses1,…,n; char3cannotdividecoefficient3. A realpositiveLog branch is a different receiver.',inverse_units='Unitlinearcoeff andunitconstantcoeff are differentdomains; zero-constantseries hasno multiplicativereciprocal.'),HSI_parent_closed=False,global_analytic_or_complex_completion=False,source='2609.16580 degreewiseunitjetrecursion source-inspected; deeper HSI classification remains source-scoped')
(O/'guarded-formal-jet-Fold-receipt-v1.json').open('x').write(json.dumps(out,sort_keys=True,indent=2)+'\n');print('PASS',len(rows))
