from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent
sources=[Path('../poly-assist/sources/arxiv/2609.30236v1/source/'+x)for x in ['1st-de-rham.tex','global-frobenius.tex','algebraic-cup-products.tex']]
for p in sources:p.read_text()
L=LaurentSeriesRing(QQ,'t',default_prec=100);t=L.gen();w=t**4
for i in range(12):w=w-(w-w**3-t**4+t**2*w**2)/(1-3*w**2+2*t**2*w)
w=w.add_bigoh(80);assert (w-w**3-t**4+t**2*w**2).valuation()>=80
y=t/w;v=1/w;omega=y.derivative()/(3*v*v-1);fs=[omega,y*omega,v*omega,y*y*omega,y*v*omega,y*y*v*omega]
def integ(f):
 assert f[-1]==0
 return sum(f[i]/(i+1)*t**(i+1)for i in range(f.valuation(),30)if i!=-1)
Q=matrix(QQ,6,6,lambda i,j:(integ(fs[i])*fs[j])[-1]);assert Q+Q.T==0;assert Q.rank()==6
print('cup',Q,flush=True)
for i,f in enumerate(fs):print(i,f.add_bigoh(8),flush=True)
# At the unique pole, integral principal primitives require each coefficient divided by exponent in Z3.
for i,f in enumerate(fs):print('primitive poles',i,[(j+1,str(f[j]/(j+1)),(f[j]/(j+1)).valuation(3))for j in range(f.valuation(),-1)if f[j]],flush=True)
(D/'as3-polar-basis-v1.json').write_text(json.dumps({'schema':'Theory417AS3ActualCharacteristicZeroPolarBasis-v1','status':'PASS','automatic_promotions':0,'actual_curve':'v³−v=y⁴−y²','basis':['dy/(3v²−1)','y dy/(3v²−1)','v dy/(3v²−1)','y² dy/(3v²−1)','yv dy/(3v²−1)','y²v dy/(3v²−1)'],'cup':[[str(z)for z in row]for row in Q],'determinant':str(Q.det()),'Laurent_precision':80,'principal_parts':[[[j,str(f[j])]for j in range(f.valuation(),0)if f[j]]for f in fs],'sources':[{'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}for p in sources],'authority':'Characteristic-zero rational second-kind basis only; determine the saturated Z3 polar-integral lattice separately.'},indent=2)+'\n')
