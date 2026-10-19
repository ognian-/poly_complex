from sage.all import *
from itertools import permutations
from pathlib import Path
import json
R=PolynomialRing(QQ,names=('r','s','t','v','w'));r,s,t,v,w=R.gens()
rs=(r,s,-r-s);ts=(t,v,-t-v)
p=sum(rs[i]*rs[j] for i in range(3) for j in range(i+1,3));q=-prod(rs)
P=sum(ts[i]*ts[j] for i in range(3) for j in range(i+1,3));Q=-prod(ts)
Delta=-4*p**3-27*q**2;Del=-4*P**3-27*Q**2
actual=prod(w-sum(rs[i]*ts[j] for i,j in enumerate(perm)) for perm in permutations(range(3)))
formula=(w**3-3*p*P*w-QQ(27)/2*q*Q)**2-Delta*Del/4
assert actual==formula
K=PolynomialRing(QQ,names=('A','B','x','y'));A,B,x,y=K.gens();J=K.ideal(y*y+A*x*y+B*y-x**3);F=K.fraction_field()
x1=-B*y/x**2;y1=-B**2*y/x**3
rem=J.reduce(F(y1*y1+A*x1*y1+B*y1-x1**3).numerator());assert rem==0
x2=B*x/y;y2=-B*x**3/y**2
assert J.reduce(F(x1.subs({x:x1,y:y1})-x2).numerator())==0
# Simultaneous substitution done by fraction homomorphism rather than nested substituting.
assert J.reduce(F((-B*y1/x1**2)-x2).numerator())==0
assert J.reduce(F((-B**2*y1/x1**3)-y2).numerator())==0
assert J.reduce(F((-B*y2/x2**2)-x).numerator())==0
assert J.reduce(F((-B**2*y2/x2**3)-y).numerator())==0
rr=(y/x,B/x,-x*x/y)
assert J.reduce(F(sum(rr)+A).numerator())==0
assert prod(rr)==-B
out={'universal_sextic_resolvent_identity':True,'tate_translation_preserves_equation':True,'translation_exact_order3':True,'cyclic_coordinates_sum_minus_A_product_minus_B':True,'authority':'Exact symbolic identities; quotient function-field generation proved separately.'}
Path(__file__).with_name('quotient-probe-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
