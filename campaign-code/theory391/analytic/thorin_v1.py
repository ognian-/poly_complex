"""Literal-law Mellin full strip and original-law objective Hessian."""
import json,math,sys
from sage.all import QQ,RealIntervalField,RealBallField,matrix
import sympy as S
R=RealIntervalField(192);B=RealBallField(192)
def enc(x):x=R(x);return[str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def run(refine=1):
 u=QQ(5);ell=QQ(2)**(-20-4*refine);cut=QQ(24+8*refine);eps=QQ(2)**(-24);big=QQ(2)**(128+64*refine);per=16*refine;xs=[];a=ell
 while a<cut:
  b=min(2*a,cut);xs +=[a+(b-a)*QQ(i)/per for i in range(per)];a=b
 xs.append(cut);ws=[(-R(a)).exp()-(-R(b)).exp()for a,b in zip(xs,xs[1:])]
 def psi(c,j=0):
  f=(lambda x:(1+R(QQ(3)*c/4)/R(x)**2).log())if j==0 else(lambda x:(R(QQ(3)/4)/(R(x)**2+QQ(3)*c/4))**j)
  lo=sum(w*f(b)for w,b in zip(ws,xs[1:]));hi=sum(w*f(a)for w,a in zip(ws,xs[:-1]));tails=R(ell)*(f(ell)+2)+(-R(cut)).exp()*f(cut)if j==0 else R(ell)/R(c)**j+(-R(cut)).exp()*f(cut)
  ans=R(u)/2*R(lo.lower(),(hi+tails).upper())
  if j:ans*=math.factorial(j-1)*((-1)**(j-1))
  return ans
 c0=R(B.euler_constant())+R(QQ(3)/4).log()/2;shape=u/2;grid=[];a=eps
 while a<big:
  b=min(2*a,big);grid +=[a+(b-a)*QQ(i)/(8*refine)for i in range(8*refine)];a=b
 grid.append(big)
 # At large c the exact asymptotic bound is much sharper than quadrature.
 def lap(c):
  if c>=64:
   lo=R(u)*(c0+R(c).log()/2);hi=lo+R(u)*QQ(4)/(3*c);return R((-hi).exp().lower(),(-lo).exp().upper())
  return(-psi(c)).exp()
 ls=[lap(c)for c in grid];out=[]
 for p in [QQ(12)/5]:
  lo=R(0);hi=R(0)
  for a,b,la,lb in zip(grid,grid[1:],ls,ls[1:]):
   mass=(R(b)**p-R(a)**p)/p;lo+=mass*R(lb.lower());hi+=mass*R(la.upper())
  small=R(eps)**p/p;tail=(-u*c0).exp()*R(big)**(p-shape)/(shape-p);gam=R(B(p).gamma());out.append(dict(p=str(p),moment=enc(R(lo.lower(),(hi+small+tail).upper())/gam),small_tail=enc(small/gam),large_tail=enc(tail/gam)))
 w,s,t=S.symbols('w s t');vs=[w,s,t];point={w:S.Rational(3,7),s:S.Rational(2,3),t:S.Rational(5,2)};H=matrix(R,3);rows=[]
 for c in [QQ(1)/3,QQ(2)/3,QQ(4)/3]:
  kap=w*s/(1+S.Rational(c)*s)+(1-w)*t/(1+S.Rational(c)*t);kv=R(QQ(str(kap.subs(point))));gv=[R(QQ(str(S.diff(kap,v).subs(point))))for v in vs];hv=matrix(R,[[R(QQ(str(S.diff(kap,v,z).subs(point))))for z in vs]for v in vs]);m=psi(2*c,1);L=lap(2*c)
  H+=2*L*(matrix(R,3,3,lambda i,j:gv[i]*gv[j])+(kv-m)*hv);rows.append(dict(c=str(c),original_L_2c=enc(L),original_mean_under_tilt=enc(m),model_kappa=enc(kv)))
 return dict(refinement=refine,atoms=len(ws),mellin_cells=len(grid)-1,cutoffs=dict(xlow=str(ell),xupper=str(cut),csmall=str(eps),clarge=str(big)),moments=out,exact_negative_moment_strip='0<p<u/2; p>=u/2 diverges by literal clock asymptotic',objective='F(theta)=sum_c E_original[exp(-2cX)*(X-kappa_theta(c))²]; kappa=w*s/(1+c*s)+(1-w)*t/(1+c*t)',hessian_formula='2sum L(2c)[grad(kappa)grad(kappa)^T+(kappa-psi_u_prime(2c))*Hess(kappa)]',point=['3/7','2/3','5/2'],original_law_rows=rows,Hessian=[[enc(v)for v in row]for row in H],Hessian_det=enc(H.det()),fixed_support_weight_hessian=enc(H[0,0]),authority='advisory-certified-interval-computation',automatic_promotions=0,native_composition=False)
if __name__=='__main__':print(json.dumps(run(int(sys.argv[1])),indent=2))
