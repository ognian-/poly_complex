from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();R=PolynomialRing(QQ,'c');c=R.gen();K=NumberField(c**3-3,'c');c=K.gen();B=PolynomialRing(K,names=('T','Z'));T,Z=B.gens();E=B.fraction_field();P=PolynomialRing(E,'u');u=P.gen();Q=P.quotient(u*u-c*T*u+c*c,'u');u=Q.gen();v=Z*c*c*u*u/(u+c);x=(u**3+5+v)/2;ub=c*c/u;vb=3*v/u**3;xb=(ub**3+5+vb)/2
S=(x+xb).lift();N=(x*xb).lift();assert S.degree()==N.degree()==0;S=E(S[0]);N=E(N[0]);ell=Z*Z-(T+2)*(T**3-3*T+QQ(10)/3)
# Reduce rational base coefficients on actual Eplus; the displayed trace/norm
# are valid without imposing any formal-series truncation.
def emod(f):
 a=f.numerator().reduce(B.ideal(ell).groebner_basis());return E(a)/f.denominator()
S=emod(S);N=emod(N)
# Original x'=4(x−1)/(x−4) checked in the actual C function field already416.
# Algebraic etale factor cover: n²=N, tau²=S+2n; norm and trace are units near
# the four finite ramification branches. Build exact quadratic summand.
A=PolynomialRing(E,names=('n','tau','t'));n,ta,t=A.gens();I=A.ideal(n*n-A(N),ta*ta-A(S)-2*n);gb=[ta*ta-A(S)-2*n,n*n-A(N)]
factor=(t*t-ta*t+n)*(t*t+ta*t+n);assert (factor-(t**4-A(S)*t*t+A(N))).reduce(gb)==0
AA=A.fraction_field();rec=-t/n+ta/n;assert (t*rec-1).numerator().reduce([t*t-ta*t+n,ta*ta-A(S)-2*n,n*n-A(N)])==0
# The two-generator matrix for multiplication by t has exact reciprocal
# transition C; actual source2102 gauge chain maps inherit these coefficients.
C=matrix(AA,[[1,ta/n],[0,-1/n]]);assert C.det()==-1/n
# Four true finite branch values; n=x, tau=2t0.
L=QuadraticField(3,'a');a=L.gen();branches=[]
for es in [1,-1]:
 zz=es*8/a
 def ev(f):
  def pol(g):return sum(L(QQ(k))*2**e[0]*zz**e[1]for e,k in g.dict().items())
  return pol(f.numerator())/pol(f.denominator())
 ss=ev(S);nn=ev(N);x0=4+es*2*a;assert ss==2*x0 and nn==x0*x0
 for ts in [1,-1]:
  t0=ts*(a+1)if es==1 else ts*(a-1);assert t0*t0==x0
  assert x0!=0 and 2*t0!=0;branches.append(dict(T=2,Z=str(zz),t0=str(t0),n=str(x0),tau=str(2*t0),reciprocal_a=str(-1/x0),reciprocal_b=str(2*t0/x0),etale_cover_discriminants_units=True))
# A nonconstant C has dC*C^-1; calculate independent formal base derivatives
# modulo the two cover equations via implicit dn=dN/(2n), dta=(dS+2dn)/(2ta).
conn=[]
for b in [T,Z]:
 dn=A(N.derivative(b))/(2*n);dtau=(A(S.derivative(b))+2*dn)/(2*ta)
 dC=C.apply_map(lambda f:AA(f.derivative(n))*dn+AA(f.derivative(ta))*dtau)
 conn.append(dict(base_variable=str(b),matrix=[list(map(str,r))for r in dC*C.inverse()]))
out=dict(schema='Theory420SameWAlgebraicQuadratic-v1',status='PASS',actual_receiver='Same D→Eplus in same nonzero W, algebraic etale neighborhoods of all four finite ramification branches',Eplus_equation=str(ell),t_squared_trace=str(S),t_squared_norm=str(N),etale_factor_cover=['n²=N','tau²=S+2n'],quadratic_summand='t²−tau*t+n',reciprocal_generator='1/t=−t/n+tau/n',basis_change=[list(map(str,r))for r in C],connection=conn,branches=branches,exact_untruncated=True,hostiles=['T+2=0 is excluded from this rational presentation and requires another chart.','n=0 or tau=0 invalidates this etale factor cover and reciprocal gauge.','Etale local algebraic charts are not a complete global Cech complex.'],remaining='Construct T=-2 and t0/infinity charts, glue six old nonfree stalks, collision/eightdoublepoint restrictions and their ambient resolution maps; then Cech Hom/d2 and reduced semiregularity.',source='2102.05016v3 connection/Atiyah gauge;1101.5847v2 Cech-derived Hom requirement',automatic_promotions=0,seconds=time.time()-start)
(D/'same-W-algebraic-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS exact algebraic fourbranch cover',time.time()-start)
