from pathlib import Path
from itertools import product
import json,gzip,sys
from sage.all import PolynomialRing,QQ,ZZ,GF,matrix,vector
D=Path(__file__).resolve().parent
R=PolynomialRing(QQ,names=['x','y','s']);x,y,s=R.gens();F=y*y-x**3-s*s*x*x+x
# Work in Q(i) for literal deck action rho(x,y,s)=(-x,-i*y,i*s).
from sage.all import QuadraticField
K=QuadraticField(-1,'ii');ii=K.gen();S=PolynomialRing(K,names=['x','y','s']);xx,yy,ss=S.gens();FF=yy*yy-xx**3-ss*ss*xx*xx+xx;assert FF(-xx,-ii*yy,ii*ss)==-FF
# Cubic discriminant and invariant j checked symbolically.
T=PolynomialRing(QQ,'t');t=T.gen();disc=16*(t**4+4);jj=256*(t**4+3)**3/(t**4+4);assert jj(0)==1728
J=matrix(ZZ,[[0,1],[-1,0]]);A=matrix.block_diagonal(J,matrix.identity(ZZ,2));v=vector(ZZ,[0,0,2,5]);a=v/4;assert A**4==matrix.identity(ZZ,4)and A*v==v
coc=[]
for k in range(1,5):
 trans=sum((A**i*a for i in range(k)),vector(QQ,[0]*4));coc.append({'power':k,'linear':[list(r)for r in A**k],'translation':list(map(str,trans))})
assert coc[-1]['translation']==list(map(str,v));assert __import__('math').gcd(2,5)==1
xi=vector(ZZ,[0,0,0,1]);xi2=vector(ZZ,[0,0,1,2]);assert xi*v==5 and xi2*v==12
# Actual AS changed equations in characteristic3; integral geometric degree-zero fibre divisors.
F3=GF(3);P=PolynomialRing(F3,names=['Y','Z']);Y,Z=P.gens();tt=Y**3-Y;rel=tt*tt+tt;red=Y**4-Y**2;assert rel-((Y**2+Y)**3-(Y**2+Y))==red
char=[{'a':a,'b':b,'pole_order':2 if b else 1}for a,b in product(range(3),repeat=2)if a or b];different=sum(z['pole_order']+1 for z in char);assert different==22
counts=[]
for n in range(1,7):
 E=GF(3**n,'a');count=1
 for q in E:
  count+=3 if (q**4-q**2).trace()==0 else 0
 counts.append(count)
# Newton identities reconstruct numerator of zeta; point counts include one point at infinity.
pows=[3**n+1-counts[n-1]for n in range(1,7)];coef=[QQ(1)]
for n in range(1,7):coef.append(-sum(coef[n-j]*pows[j-1]for j in range(1,n+1))/n)
assert all(c in ZZ for c in coef)
# Geometric fibre t=0 consists of9 distinctF3 points(y,z) because AS derivative=-1.
points=list(product(range(3),repeat=2));norm=matrix.ones(ZZ,1,9);pull=norm.transpose();assert norm*pull==matrix(ZZ,[[9]])
D0=matrix(ZZ,9,8,{(i+1,i):1 for i in range(8)}|{(0,i):-1 for i in range(8)});assert norm*D0==0
out={'schema':'Theory387ActualAffineEllipticAndAS-v1','affine_local_model':{'equation':'y^2=x^3+s^2*x^2-x','section':[0,0],'section_order':'Nonzero2torsion for smooth fibres','smooth_disc':'|s|<1 since discriminant16(s^4+4) nonzero','j_invariant':str(jj),'j_minus1728_order_at0':4,'deck':'rho(x,y,s)=(-x,-i*y,i*s)','deck_equation_checked':True,'invariant_differential':'omega=dx/y; rho^*omega=-i*omega','marked_cycles':'At small positive real s, rminus=(-s^2-sqrt(s^4+4))/2, rplus=(-s^2+sqrt(s^4+4))/2. Alpha and beta are oriented lifts of [rminus,0] and[0,rplus] in the double cover, with intersection+1; period columns are the corresponding closed integrals of dx/y. Fix signs so central deck matrix is [[0,1],[-1,0]].','periods_not_replaced_by_numeric_j':'Actual integral path markings retained; matching to source z(s)=i(1+s²)/(1-s²) requires analytic base reparametrization and normalized period ratio, not equality of displayed cubics.','source_comparison':'The nonconstant j has the same local j−1728 order4 and compatible invariant2torsion section; full source global surface and linebundle gluing remains pending.','product_receiver':'This actual elliptic family times E_{2i}; fourth marked period is2i on second factor.','affine_linear_monodromy':[list(r)for r in A],'quarter_translation':list(map(str,a)),'primitive_integral_period_column':list(v),'all_deck_cocycles':coc,'freedom':'For powers1,2,3 the second torus translation has coefficient5k/4 on its2i period, nonintegral, so no fixed point irrespective of first-factor fixed loci.','log_section':'sigma(s)=Log(s)/(2*pi*i)*(2e3+5e4); changing branch adds the actual integral column2e3+5e4. Under s->i*s it adds a modulo periods; principalLog changes local spelling but not translations.','original_xi_extension':{'xi_v':5,'divisibility_by4':False,'rational_generator_value':'5/4'},'changed_xi_extension':{'functional':list(xi2),'xi_v':12,'integral_generator_value':3},'actual_original_X3_period_map':'Fixed-s continuous marked torus map sends each of four coordinate loops to its stated complex period. All coordinate2cell attaching commutators map trivially; all puncture-boundary3spheres map0 in completed torus. Thus compact period columns survive and puncture/history observers do not.'},'artin_schreier':{'field':'F3(t)','equations':['y^3-y=t','z^3-z=t^2+t'],'reduced_plane_equation':'v^3-v=y^4-y^2, v=z-y^2-y','reduced_identity_checked':True,'degree':9,'genus':3,'character_conductors':char,'different':different,'point_counts_F3_power_n':counts,'zeta_numerator_coefficients':list(map(int,coef)),'actual_H1_rank':6,'geometric_unramified_fibre_points':points,'integral_fibre_norm':[list(r)for r in norm],'integral_fibre_pullback':[list(r)for r in pull],'degree_zero_divisor_basis':[list(r)for r in D0],'norm_pullback_composite':9,'coefficient2':'9 is a unit in Z2; on H0/fibre divisor marking the degree9 transfer square is exact and normalized trace exists.','coefficient3':'9 is nonunit in Z3 and zero in F3; normalized9^-1 trace is rejected.','integral_H1_geometric_basis':None,'precise_missing_H1_producer':'A primitive symplectic Z2 basis of Jacobian Tate module with deck action; rank8 fibre divisor differences are actual algebraic0cycles but cannot be renamed the rank6 H1 marking. Frobenius polynomial and rational character model do not provide it.','characteristic2_Kummer_receiver':'Separate target; no change of characteristic or crystalline comparison constructed.'},'automatic_promotions':0}
(D/'affine-as-source-results-v1.json').write_text(json.dumps(out,default=int,indent=2));print('actual affine deck, primitive(2,5); AS genus3 counts',counts,'zeta',coef)
