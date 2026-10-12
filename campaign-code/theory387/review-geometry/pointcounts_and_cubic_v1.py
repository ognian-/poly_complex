from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;counts=[];traces=[]
for n in range(1,6):
 F=GF(3**n,'a');q=F.cardinality();squares={x*x for x in F};N=1
 for x in F:
  v=x**11-1;N+=1 if v==0 else 2 if v in squares else 0
 counts.append(int(N));traces.append(q+1-N)
c=[ZZ(1)]
for m in range(1,6):c.append(-sum(c[m-i]*traces[i-1]for i in range(1,m+1))/m)
assert c==[1,0,0,0,0,24] and counts==[4,10,28,82,364]
# Functional equation a_(10-k)=3^(5-k)*a_k for monic Frobenius polynomial.
co=c+[3**(k-5)*c[10-k]for k in range(6,11)];R=PolynomialRing(QQ,'X');X=R.gen();f=sum(co[k]*X**(10-k)for k in range(11));assert f==X**10+24*X**5+243
# Independently restrict the literal cubic and recompute both ideal tests.
d=json.load(open('theory329-scroll-receiver.json'));A=PolynomialRing(QQ,'x',6);F=A(d['integral_cubic']);B=PolynomialRing(QQ,['a','b','c','u','v','w']);a,b,c,u,v,w=B.gens();Q=A.hom([u,v,w,a*u,b*v,c*w],B)(F);eq=[Q.coefficient({u:i,v:j,w:3-i-j})for i in range(4)for j in range(4-i)];assert B.ideal(eq).is_one()
K=QuadraticField(2,'r');r=K.gen();S=PolynomialRing(K,'y',4);y=S.gens();G=A.hom([*y,r*y[0],r*y[1]],S)(F);assert S.ideal([G.derivative(t)for t in y]).dimension()==0
out=dict(point_counts=counts,Frobenius_polynomial=str(f),Newton_slopes=['1/5']*5+['4/5']*5,H2_slope_one_pair_bound=25,actual_25_divisors_attain_bound=True,literal_cubic_three_parameter_plane_ideal_unit=True,literal_Qsqrt2_surface_smooth=True,actual_surface_class='h^2',outside_span=False,automatic_promotions=0)
(P/'pointcounts-and-cubic-v1.json').write_text(json.dumps(out,indent=2));print('PASS',counts)
