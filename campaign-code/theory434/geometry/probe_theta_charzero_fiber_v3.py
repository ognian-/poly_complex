from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();old=json.load(open('campaign-code/theory432/geometry/theta-algebraic-h2-output-v1.json'));P=PolynomialRing(QQ,'y');K=NumberField(P(old['coefficient_field']),'a');a=K.gen();R=PolynomialRing(K,'x');x=R.gen();FF=R.fraction_field();loc={'a':a,'x':x,'y':K(1)};parse=lambda s:sage_eval(s,locals=loc);ga4,ga6=map(parse,old['Gprime_coefficients'][3:]);fa4,fa6=map(parse,old['F_coefficients'][3:]);px,nx,py,ny=[FF(parse(old[k]))for k in ['psi_x','nu_x','psi_y','nu_y']];qp,qn=[R([parse(q)for q in old[k]])for k in ['kernel_psi_polynomial','kernel_nu_polynomial']];cp=K(px.derivative()/py);assert cp**2==-144
q=K(ga6);S=PolynomialRing(K,'b');b=S.gen()
if q.is_square():L=K;beta=q.sqrt()
else:L=K.extension(b*b-q,'b');beta=L.gen()
px,nx,py,ny=[r.numerator().change_ring(L)/r.denominator().change_ring(L)for r in [px,nx,py,ny]];qp,qn=[r.change_ring(L)for r in [qp,qn]];R=PolynomialRing(L,'x');x=R.gen();
def ev(r,z):return r.numerator()(z)/r.denominator()(z)
X=ev(nx,L(0));Y=beta*ev(ny,L(0));Z=ev(px,L(0));W=beta*ev(py,L(0));lam=(3*Z*Z+fa4)/(2*W);oldZ=Z;Z=lam*lam-2*Z;W=lam*(oldZ-Z)-W
print('charzeroactualpoint fielddegree',L.absolute_degree(),'seconds',time.time()-start,flush=True)
f=(nx.numerator()-X*nx.denominator()).monic();assert f.degree()==9 and f.is_squarefree();B=R.quotient(f,'t');t=B.gen();uy=9*Y/ev(nx.derivative(),t);assert uy**2==t**3+ga4*t+ga6;PP=(ev(px,t),uy*ev(py,t));assert PP[1]**2==PP[0]**3+fa4*PP[0]+fa6

def add(P,Q):
 xx,yy=P;zz,ww=Q;lam=(ww-yy)/(zz-xx);n=lam*lam-xx-zz;return n,lam*(xx-n)-yy
def dbl(P):
 xx,yy=P;lam=(3*xx*xx+fa4)/(2*yy);n=lam*lam-2*xx;return n,lam*(xx-n)-yy
def line(P,Q):
 xx,yy=P;zz,ww=Q;return ww-yy-(3*xx*xx+fa4)/(2*yy)*(zz-xx)
V=add(PP,(B(Z),B(W)));P2=dbl(PP);P4=dbl(P2);b8=line(PP,V)**4*line(P2,V)**2*line(P4,V)/((V[0]-P2[0])**4*(V[0]-P4[0])**2);EC=EllipticCurve(L,[fa4,fa6]);psi8=EC.division_polynomial(8,two_torsion_multiplicity=0);rig=psi8(PP[0])*2*PP[1]*b8*(-cp*uy*qp(t))**72/(9*qn(t))**63;print('actualrigidifierbuilt',time.time()-start,flush=True);inv=~rig;C=companion_matrix(f,format='right');tr=[L(9)]+[(C**j).trace()for j in range(1,9)]
def trace(b):return sum(c*tr[j]for j,c in enumerate(b.lift().list()))/9
basis=[(i,0)for i in range(5)]+[(i,1)for i in range(4)];values=[trace(V[0]**i*V[1]**j*inv)for i,j in basis];assert any(values)
out=dict(schema='Theory434CentralThetaCharacteristicZeroFiber-v1',status='PASS-ACTUAL-CHARACTERISTICZERO-SECTION-VALUES',field_degree=int(L.absolute_degree()),field='retainedK16 plus b^2=Gprime_a6 ifnecessary',target_point=list(map(str,[X,Y,Z,W])),fiber_polynomial=str(f),selected9_values=list(map(str,values)),actual_point_curves_checked=True,vertical_rigidifier_retained=True,denominators_invertible=True,remaining='Expandedrationalfunctions onfullGxF andproductequations, analyticnormalization/descent; this is an exactfiberrestriction, notfullglobalexpansion orDGR1,6output.',automatic_promotions=0,seconds=time.time()-start)
(D/'theta-charzero-fiber-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualcharzero9sectionvalues',time.time()-start,flush=True)
