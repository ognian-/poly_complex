"""Actual p3 CM11 rational Frobenius tensor invariants; no integral marking inferred."""
from sage.all import ZZ,QQ,PolynomialRing,companion_matrix,matrix,identity_matrix
from itertools import combinations
import json
R=PolynomialRing(QQ,'x');x=R.gen();p=x**10+24*x**5+243
F=companion_matrix(p,format='bottom'); pairs=list(combinations(range(10),2))
W=matrix(QQ,45,45,lambda i,j: F[pairs[i][0],pairs[j][0]]*F[pairs[i][1],pairs[j][1]]-F[pairs[i][0],pairs[j][1]]*F[pairs[i][1],pairs[j][0]])
f=W.charpoly('x'); expected=(x**5-243)**5*(x**10-90*x**5+59049)**2
assert f==expected,(f.factor(),expected.factor())
ranks={}
for n in [1,2,3,4,5,6,10]:
 d=45-(W**n-3**n*identity_matrix(QQ,45)).rank();assert d==(25 if n%5==0 else 5);ranks[str(n)]=int(d)
# Symplectic exterior pairing independently gives theta^5=120 and contraction24.
def wedge(a,b):
 c={}
 for I,v in a.items():
  for J,w in b.items():
   if set(I)&set(J):continue
   sign=(-1)**sum(i>j for i in I for j in J);K=tuple(sorted(I+J));c[K]=c.get(K,0)+sign*v*w
 return {K:v for K,v in c.items() if v}
theta={(2*i,2*i+1):1 for i in range(5)}; power={():1}
for i in range(4):power=wedge(power,theta)
row=[wedge({I:1},power).get(tuple(range(10)),0) for I in pairs]
col=[theta.get(I,0) for I in pairs];norm=sum(a*b for a,b in zip(row,col));assert norm==120
M=matrix(QQ,45,45,lambda i,j:col[i]*row[j]);assert M*M==120*M
P=M/120;assert P*P==P
curve_row=[z//24 for z in row];assert all(z%24==0 for z in row)
N=matrix(QQ,45,45,lambda i,j:col[i]*curve_row[j]);assert N*N==5*N and N/5==P
out=dict(schema='Theory385CM11HigherTensorProbe-v1',status='PASS',automatic_promotions=0,actual_input_polynomial=str(p),rational_companion_only=True,exterior_square_characteristic=str(f.factor()),fixed_ranks=ranks,slope_multiset={'2/5':10,'1':25,'8/5':10},char0_NS_rank=5,geometric_special_NS_rank=25,extra_nonlifting_divisor_dimensions=20,polarization_power_top=120,contraction_row=row,theta_column=col,projector_denominator=int(P.denominator()),raw_product_cycle_composition=120,actual_Abel_Jacobi_curve_composition=5,actual_curve_contraction_row=curve_row,projector_integral_at3=True,projector_integral_at5=False,projector_rank=int(P.rank()),authority='Exact rational linear algebra and integral exterior pairing. Tate divisor theorem and accepted actual good reduction identify geometric interpretation; no integral Frobenius marking or explicit new special-fibre divisor equations.')
print(json.dumps(out,indent=2,sort_keys=True))
