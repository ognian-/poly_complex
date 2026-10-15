from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();R=PolynomialRing(QQ,names=('s','p','U','B','H','a','b','c','a2','b2','c2'));s,p,U,B,H,a,b,c,a2,b2,c2=R.gens();K=R.fraction_field()
def resolution(s,p,U,B,H):
 P=matrix(K,[[U,p*B],[-B,U-s*B]]);d1=block_matrix([[P,H*identity_matrix(K,2)]]);d2=block_matrix([[-H*identity_matrix(K,2)],[P]]);return P,d1,d2
P,d1,d2=resolution(s,p,U,B,H);sp=a*s+2*b;pp=a*a*p+a*b*s+b*b;Up=a*U+b*B;Pp,e1,e2=resolution(sp,pp,Up,B,c*H)
C=matrix(K,[[1,b],[0,a]]);assert Pp==a*C.inverse()*P*C
g0=C.inverse();g1=block_diagonal_matrix(C.inverse()/a,C.inverse()/c);g2=C.inverse()/(a*c)
assert e1*g1==g0*d1 and e2*g2==g1*d2
G=block_diagonal_matrix(g2,g1,g0);d=matrix(K,8);d[2:6,:2]=d2;d[6:8,2:6]=d1;dn=G*d*G.inverse();assert dn*dn==0
hom=[]
for x in [s,p,U,B,H,a,b,c]:
 Q=G.apply_map(lambda f:f.derivative(x))*G.inverse();Aold=-d.apply_map(lambda f:f.derivative(x));Anew=-dn.apply_map(lambda f:f.derivative(x));assert Anew-G*Aold*G.inverse()==dn*Q-Q*dn;hom.append(dict(variable=str(x),connection=[list(map(str,row))for row in Q]))
C2=matrix(K,[[1,b2],[0,a2]]);Ct=matrix(K,[[1,a2*b+b2],[0,a2*a]]);assert C*C2==Ct
G2=block_diagonal_matrix(C2.inverse()/(a2*c2),C2.inverse()/a2,C2.inverse()/c2,C2.inverse());Gt=block_diagonal_matrix(Ct.inverse()/(a2*a*c2*c),Ct.inverse()/(a2*a),Ct.inverse()/(c2*c),Ct.inverse());assert G2*G==Gt
# Mobius transitions on an actual rank2 quadratic algebra, including reciprocal normalization chart.
T=PolynomialRing(QQ,names=('s','p','al','be','ga','de','z'));ss,pp,al,be,ga,de,z=T.gens();L=T.fraction_field();den=de*de+de*ga*ss+ga*ga*pp;aa=(al*de-be*ga)/den;bb=(al*ga*pp+be*de+be*ga*ss)/den
num=((aa*z+bb)*(ga*z+de)-(al*z+be)).numerator();assert num.reduce(T.ideal(z*z-ss*z+pp).groebner_basis())==0
out=dict(schema='Theory418SameWChart-v1',status='PASS',automatic_promotions=0,actual_receiver='Same finite rank2 ramified normalization summand of F; the old s=0,p=-q chart embeds in this universal quadratic algebra.',chart_transition=dict(z_new='a z+b',trace='a s+2b',norm='a²p+ab s+b²',U_new='aU+bB',H_new='cH',C=[list(map(str,r))for r in C],chain_maps={name:[list(map(str,row))for row in m]for name,m in [('G0',g0),('G1',g1),('G2',g2)]}),triple_composition_checked=True,Atiyah_gauge_homotopies=hom,mobius=dict(a=str(aa),b=str(bb),denominator=str(den),required_units=['ad-bc','Norm(gamma z+delta)','H-rescaling c'],reciprocal='s=0,p=-q; (alpha,beta,gamma,delta)=(0,1,1,0): a=1/q,b=0. Valid only on q invertible.'),hostiles=['a=0 collapses the normalization basis and is rejected.','Norm(gamma z+delta)=0 makes the Mobius chart change nonregular.','These exact chainmaps do not replace exceptional/collision chart resolutions.','d2 cannot be read from a local End complex or zero positive-degree supertrace.'],remaining=['Identify these a,b,c in every actual global chart overlap and supply transitions at six old nonfree stalks/t0/infinity/collisions/eightdoublepoints.','Assemble restriction modules and Cech differential before computing globalExt,d2 and reducedsemiregularity.'],source='2102.05016v3 connection Atiyah formula; actual universal quadratic change reconstructed here.',seconds=time.time()-start)
(D/'same-W-chart-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS non-scaling sameW transitions and triple coherence',time.time()-start)
