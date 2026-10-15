from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent
U=matrix(ZZ,[[1,0,0,0],[0,1,0,0],[-1,1,1,0],[-1,-1,0,1]])
assert U.det()==1
old=json.load(open('campaign-code/theory412/root/marking/geometric-dual-kernel-output-v1.json'))
K=old['kernel_points_in_e_coordinates'];images=sorted(tuple(int(x%3)for x in U*vector(ZZ,k))for k in K)
assert images==[(a,b,0,0)for a in range(3)for b in range(3)]
R=PolynomialRing(QQ,names=('x','y'));x,y=R.gens();L=R.fraction_field();xp=(x**3-4)/x**2;yp=y*(x**3+8)/x**3
assert (yp**2-xp**3-27).numerator().reduce(R.ideal(y*y-x**3+1))==0
assert (xp.derivative(x)/(yp/y))==1
wrong=(yp**2-xp**3+27).numerator().reduce(R.ideal(y*y-x**3+1));assert wrong!=0
# An actual changed curve y2=x3+b uses (x3+4b)/x2 and y(x3-8b)/x3.
changed=[]
for b in [-1,2,5]:
 X=(x**3+4*b)/x**2;Y=y*(x**3-8*b)/x**3
 assert (Y**2-X**3+27*b).numerator().reduce(R.ideal(y*y-x**3-b))==0
 changed.append(dict(b=b,target_b=-27*b,identity=True))
C=CyclotomicField(3);z=C.gen();E=EllipticCurve(C,[0,-1]);Ep=EllipticCurve(C,[0,27]);pts=[E(z**j,0)for j in range(3)]
def phi(P):
 if P.is_zero() or P[0]==0:return Ep(0)
 a,b=P.xy();return Ep((a**3-4)/a**2,b*(a**3+8)/a**3)
assert [tuple(phi(P).xy())for P in pts]==[(-3*z**j,C(0))for j in range(3)]
rows=[]
for lab,first,last in [('T1',1,0),('T2',2,2),('T0',0,1)]:
 ps=[pts[first],pts[first],pts[last],pts[last]]
 qs=[sum((int(U[i,j])*ps[j]for j in range(4)),E(0))for i in range(4)]
 assert qs==ps
 rows.append(dict(Eplus=lab,after_K3=[str(phi(qs[0])),str(phi(qs[1])),str(qs[2]),str(qs[3])],after_pair_difference=['same first Eprime point','O_Eprime','same first Eomega point','O_Eomega']))
# Over Q(sqrt(-3)), identify Eprime with E. On E[2], map of residual two E factors swaps1,z and fixesz2.
f=GF(4,'a');a=f.gen();non=[f(1),a,a*a];rho={f(1):a,a:f(1),a*a:a*a,f(0):f(0)}
assert all(rho[v]==a*v*v for v in f)
assert all(not all(rho[v]==c*v for v in f) for c in f)
# Nonzero F4-linear combination cannot kill both independent functions v and v^2.
ann=[(str(c),str(d))for c in f for d in f if all(c*v+d*rho[v]==0 for v in f)]
assert ann==[('0','0')]
out=dict(schema='Theory414MixedK3Quotient-v1',status='PASS',automatic_promotions=0,source_mechanism='2609.17233v3 triangular cancellation, instantiated directly on the actual finite subgroup; its connected-subgroup theorem is not applied to finite K3.',original_kernel=K,integral_coordinate_matrix=[list(map(int,r))for r in U],inverse_matrix=[list(map(int,r))for r in U.inverse()],K3_image=images,quotient_equations=['Eplus unchanged','Y1^2=X1^3+27','Y2^2=X2^3+27','Y3^2=X3^3-1','Y4^2=X4^3-1'],map=['Q1=P1','Q2=P2','Q3=P3-P1+P2','Q4=P4-P1-P2','Apply phi=( (x^3-4)/x^2, y*(x^3+8)/x^3 ) to Q1,Q2'],degree=9,kernel_exact=True,changed_valid=changed,pulled_differential='phi*(dX/Y)=dx/y',residual_K2=rows,unpolarized_product_reduction='After Q2prime-Q1prime and Q4-Q3, full quotient is Eprime x Eomega x (Eplus x Eprime x Eomega)/graph(K2). These are actual group automorphisms; the transported polarization need not be the product polarization.',relative_K2_map={'field':'F4=Z[zeta3]/2','formula':'rho(v)=a*v^2 after the declared nonzero-point labels','non_CM_linear':True,'CM_linear_annihilator':ann},hostiles=['Wrong target constant -27 fails equation; actualtarget is+27.','Replacing integral U by its rational inverse without checking determinant is forbidden.','Residual rho is not induced by an algebraic endomorphism of Eomega since End(Eomega)/2=F4 acts linearly.'],remaining=['Expand the threefold graph-K2 quotient and transport its actual polarization and original marking.','Global family/field descent, higher cochain and full134 comparison remain.'],authority='Explicit isogeny construction and exact checks; root review required.',native_composable=False)
(D/'mixed-K3-quotient-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS degree9 quotient and residual threefactor graph obstruction')
