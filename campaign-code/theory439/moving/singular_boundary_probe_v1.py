from pathlib import Path
import json
from sage.all import *
H=Path(__file__).resolve().parent
R=PolynomialRing(QQ,names=('u','a','b','c','d'));u,a,b,c,d=R.gens()
records=[]
for t in [QQ(0),QQ(1),QQ(3)/2]:
 f=u*u-a**8+b**8+c**8+t*b**4*c**4-d**8
 J=R.ideal([f.derivative(v)for v in R.gens()])
 assert J.dimension()==0
 length=J.vector_space_dimension();assert length==2401
 records.append(dict(other_parameter=str(t),jacobian_colength=int(length),isolated=True))
for t in [QQ(2),QQ(-2)]:
 f=u*u-a**8+b**8+c**8+t*b**4*c**4-d**8;J=R.ideal([f.derivative(v)for v in R.gens()]);assert J.dimension()==1
 records.append(dict(other_parameter=str(t),jacobian_dimension=int(J.dimension()),isolated=False))
P=PolynomialRing(QQ,'ell');ell=P.gen();D=ell**2-3;M=(ell-3)*(2*ell+3);A=ell**2+12*ell+9
q2=-D**4/(4*(ell+1)**3*M)
assert q2.numerator().valuation(D)==4 and gcd(D,q2.denominator())==1
assert gcd(D,A)==1 and gcd(D,M)==1
out=dict(schema='Theory439MovingSingularBoundary-v1',status='PASS',simple_boundary='s=+/-2,t^2!=4',singular_points=4,etale_local_equation='u^2-a^8+b^8+c^8+t*b^4*c^4-d^8=0',checks=records,generic_colength=2401,actual_parameter_factor='q^2=s^2-4=-(ell^2-3)^4/(4*(ell+1)^3*(ell-3)*(2ell+3))',order_of_smoothing_at_D_zero=4,semistable_model_constructed=False,specialized_cycle_computed=False,successor='Resolve this explicit ramified boundary family and compute specialization of compressed cycles; smooth inverse64 resolution does not supply a singular model.',automatic_promotions=0)
(H/'singular-boundary-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
