from sage.all import *
import time,json,gzip
from pathlib import Path
P=PolynomialRing(QQ,'z');F=NumberField(P.gen()**2+P.gen()+1,'z');P=PolynomialRing(F,'c');K=F.extension(P.gen()**3-3,'c');A=K.absolute_field('a');toK,fromK=A.structure();z=K(F.gen());c=K.gen();a=(z+2)*c*c+(3*z-1)*c+5; b=(2*z-1)*c*c+(7*z+1)*c+3;aa=fromK(a);bb=fromK(b);assert toK(aa)==a;res=[]
for field,x,y in [(K,a,b),(A,aa,bb)]:
 t=time.time()
 for j in range(5000):r=x*y+x/y
 res.append(dict(field=str(field),seconds=time.time()-t))
print(json.dumps(dict(bench=res,absolute_polynomial=str(A.polynomial()),maps=[str(toK(A.gen())),str(fromK(K.gen())),str(fromK(z))]),indent=2))
