from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();K=QuadraticField(2,'a');a=K.gen();R=PolynomialRing(K,6,'x');x0,x1,x2,x3,x4,x5=R.gens();A=x0*x1;B=x3*x4;U=x0**4+x1**4;V=x3**4+x4**4;C=x2**4;F=x0**8+x1**8-x2**8+x3**8+x4**8-x5**8
I=R.ideal([A*x5*x5-B*x2*x2,a*A*A*U-C*V,2*A**4-V*V+2*B**4]).saturation(R.ideal(prod(R.gens())))[0];print('saturation',time.time()-start,flush=True)
ss=R._singular_();ss.set_ring();si=I._singular_();ff=singular(F);print(singular.eval('qring qr=std('+ff.name()+'); ideal Ii=imap('+ss.name()+','+si.name()+'); resolution rr=mres(Ii,8); size(rr);'),flush=True)
print(singular.eval('betti(rr);'),flush=True)
for j in range(1,9):print(j,singular.eval('nrows(matrix(rr['+str(j)+'])); ncols(matrix(rr['+str(j)+']));'),flush=True)
(D/'octic-matrixfactor-output-v1.json').write_text(json.dumps(dict(status='RESOLUTION-COMPUTED',resolution=str(singular.eval('rr;')),seconds=time.time()-start,automatic_promotions=0),indent=2)+'\n')
