from sage.all import *
import json
from pathlib import Path
P=PolynomialRing(QQ,names=('a','z','xi','W','eta'));a,z,xi,W,eta=P.gens();F=P.fraction_field()
D=a*a-1;h=(a*a+1)/D;u=D*z**3+1+a*a;d=u*u-4*a*a;e=u-1-a*a
xp=-d*z*z*xi;yp=-d*D*z**3*W*eta
R=F(yp*yp-xp**3-d**3*e**2/D**2).numerator()
I=P.ideal([D*W*W-D*z**6-2*(a*a+1)*z**3-D,eta*eta-1+xi**3])
rem=I.reduce(R);assert rem==0
wrong=I.reduce(F(yp*yp-xp**3+d**3*e**2/D**2).numerator());assert wrong!=0
res={'symbolic_rational_h_tilde_identity':str(rem),'wrong_sign_rejected':bool(wrong!=0),'note':'Exact polynomial reduction only; degree, smooth compactification and correspondence authority require proof.'}
Path(__file__).with_name('twist-probe-v1.json').write_text(json.dumps(res,indent=2)+'\n');print(res)
