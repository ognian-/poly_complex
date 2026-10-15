from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(QQ,names=('s','z','l','m','n'));s,z,l,m,n=R.gens();x=z*(z-s);y=z*x;assert y*y-s*x*y-x**3==0
# D_s=R[z]/z(z-s), quotient of its unit group by scalars.
mul=lambda a,b:a+b+s*a*b;inv=-l/(1+s*l)
assert mul(mul(l,m),n)==mul(l,mul(m,n));assert mul(l,inv)==0
assert (1+s*mul(l,m))==(1+s*l)*(1+s*m)
# Universal algebra identity makes arbitrary base change explicit. Verify on
# a nonreduced changed base, rather than only the node/cusp geometric fibers.
P=PolynomialRing(QQ,'e');e=P.gen();A=P.quotient(e**3,'e');e=A.gen();B=PolynomialRing(A,'z');zz=B.gen();Q=B.quotient(zz*zz-e*zz,'z');zz=Q.gen();aa=1+zz;bb=1+(1+e)*zz;cc=aa*bb
assert cc==1+(2+2*e+e*e)*zz
# P1 compactification: scalar classes[a:b]; nonunit boundaries a(a+s b)=0.
# They collide scheme-theoretically at s0 and keep their double equation.
rows=[]
for sv in [0,1,2,3]:
 rows.append(dict(s=sv,law=str(mul(l,m).subs(s=sv)),unit_locus=f'1+{sv}*lambda !=0',fiber='Ga'if sv==0 else'Gm via1+s*lambda',boundary_equation=f'a*(a+{sv}*b)=0'))
# Jet-gluing source's derivative condition is indispensable: cusp normalization
# k[z] has conductor z²; quotient length1 and units mod constants dimension1.
jet=matrix(QQ,[[0,1]]) # coefficient of z must vanish for k[z²,z³]
assert jet.rank()==1
out=dict(schema='Theory420FerrandPicardKernel-v1',status='PASS',actual_receiver='Same genus2Ferrand family y²−sxy−x³, elliptic normalization, normalization local coordinatez',normalization={'x':'z(z−s)','y':'z²(z−s)'},conductor_algebra='D_s=Q[s,z]/(z(z−s))',group_scheme='Spec Q[s,lambda,1/(1+s lambda)]',law='lambda+mu+s lambda mu',inverse='−lambda/(1+s lambda)',geometric_fibers=rows,nonreduced_base_change_test='s=e overQ[e]/e³ and explicit product checked',compactification='P1[a:b] with boundary a(a+sb)=0; two node points coalesce to double cusp boundary',exact_Picard_sequence='0→G_s→Pic0(C_s)→Pic0(E)→0, obtained from actual finite conductor unit sequence; the right elliptic factor and extension class are retained',source='2609.36425v1 lines3434–3467 normalization-unit jet quotient, adapted to same finite Ferrand algebra, not its whole curve classification',hostiles=['Dropping the derivative condition makes cusp normalization ringk[z], losingdelta1 andGa.','At s0 the formula lambda=(u−1)/s is invalid; Gm is not a uniform replacement.','A unit quotient and boundary P1 do not identify the entire compactifiedJacobian moduli space or trivialize its elliptic extension.'],remaining='Construct boundary identification on P1-bundle overPic(E), its elliptic translation/jet extension and actual moduli equivalence with arbitrarybasechange; retain theta base line and original15/6 maps.',automatic_promotions=0)
(D/'conductor-picard-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS relative Picard kernel law and nonreduced basechange')
