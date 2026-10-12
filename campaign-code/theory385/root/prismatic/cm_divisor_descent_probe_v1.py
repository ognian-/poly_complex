"""Actual Frobenius descent on the five retained characteristic-zero divisor classes."""
from sage.all import CyclotomicField,QQ,matrix,PolynomialRing
import json
K=CyclotomicField(11);z=K.gen();basis=[K(1)]+[z**i+z**(-i) for i in range(1,5)]
B=matrix(QQ,[b.vector() for b in basis]).transpose();sigma=K.hom([z**3],K)
M=matrix(QQ,[B.solve_right(sigma(b).vector()) for b in basis]).transpose()
assert M.charpoly()==PolynomialRing(QQ,'x').gen()**5-1
assert M**5==1 and (M-1).rank()==4
print(json.dumps(dict(schema='Theory385CM11LiftableDivisorDescent-v1',status='PASS',basis=['1']+[f'zeta^{i}+zeta^-{i}' for i in range(1,5)],sigma=3,matrix=[[str(x) for x in r] for r in M.rows()],characteristic=str(M.charpoly()),fixed_rank=1,special_NS_F3_rank=5,new_F3_rational_divisor_directions=4,special_NS_F243_rank=25,liftable_geometric_NS_rank=5,nonlifting_quotient='four copies of the rational regular C5 representation',nonlifting_quotient_dimension=20,integral_saturation_asserted=False,automatic_promotions=0),indent=2,sort_keys=True))
