"""Fresh reviewer quadrature/carry routes; never executes analytic producers."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;A=D.parent/'analytic';R=RealBallField(180);C=ComplexBallField(180);gam=R.euler_constant()
out=[]
# Direct y quadrature (producer uses t=log y), independent cutoff/tail budget.
small=R(QQ(1)/10**20);big=R(80);J=[]
for cc in [QQ(1)/4,QQ(1)/2,QQ(1),QQ(2)]:
 d=QQ(3)/4*cc;row=[];logcut=-small.log()
 h0=small;h1=small*(logcut+1);h2=small*(logcut**2+2*logcut+2)
 ellc=(1+R(d)).log()
 bounds=[ellc*h0+2*h1,h0,ellc*h1+2*h2+gam*(ellc*h0+2*h1),h1+gam*h0]
 for j in range(4):
  def f(y,analytic):
   if analytic and not y.real()>0:return C(NaN)
   logy=y.log(analytic=analytic);z=C(d)/(y*y);ell=(1+z).log(analytic=analytic);gg=z/(1+z)
   return QQ(5)/2*(-y).exp()*[-ell,-gg,-(logy+gam)*ell,(logy+gam)*gg][j]
  val=sum((C.integral(f,C(l),C(h),abs_tol=QQ(1)/10**20,rel_tol=QQ(1)/10**20,eval_limit=100000,depth_limit=60)for l,h in [(small,R(1)),(R(1),big)]),C(0))
  assert val.imag().contains_zero()
  tail=QQ(5)/2*bounds[j]+10*R(d)*(-big).exp();row.append(val.real()+R(0,tail.upper()))
 J.append(row)
mat=matrix(R,J);det=mat.det();assert det>0
N=max(sum(abs(x)for x in row)for row in mat.inverse().rows());assert N<4251
producer=json.load(open(A/'thorin-observers-output-v1.json'))['checks'][0]
assert det.overlaps(R(producer['determinant_ball']))
H=10**12;rho=QQ(1)/(64*H*4251);assert rho==QQ(1)/272064000000000000
out.append({'family':'original_four_observers','method':'Arb direct y quadrature, independent cutoffs 1e-20 and80, separately integrated elementary tails','determinant_ball':str(det),'inverse_norm_upper':str(N.upper()),'radius':str(rho),'guard':'K AND epsilon and original unrestricted fixed-window instability unchanged'})
print('PASS direct-y original observer determinant',det,flush=True)

# Rigorous direct negative-moment evaluation: no small-s subtraction coefficients.
# Deliberately compare existing genuinely complex input to simpler formula.
u=QQ(5);w=C(QQ(-1)/3,QQ(1)/2);lo=R(-80);hi=R(12);sqrtb=R(3).sqrt()/2
def ff(t,analytic):
 if analytic and not abs(t.imag())<R.pi()/2:return C(NaN)
 z=C(sqrtb)*(t/2).exp()
 psi=z.log(analytic=analytic)+gam-z.cos()*z.Ci()-z.sin()*(z.Si()-C.pi()/2)
 return (-w*t-u*psi).exp()
central=sum((C.integral(ff,C(a),C(b),abs_tol=QQ(1)/10**18,rel_tol=QQ(1)/10**20,eval_limit=200000,depth_limit=60)for a,b in [(-80,-30),(-30,-10),(-10,0),(0,6),(6,12)]),C(0))/(-w).gamma()
alpha=QQ(-1)/3;Acut=lo.exp();Scut=hi.exp();scale=abs((-w).gamma())
lower=Acut**(-alpha)/(-alpha)/scale
upper=R(QQ(4)/3)**(u/2)*(-u*gam).exp()*Scut**(-alpha-u/2)/(alpha+u/2)/scale
error=lower+upper;enclosure=central+C(R(0,error.upper()),R(0,error.upper()))
raw=json.load(open(A/'mellin-positive-output-v1.json'))['value_ball'];real,imag=raw.removesuffix('*I').split(' + ');saved=C(R(real),R(imag));assert enclosure.overlaps(saved)
out.append({'family':'complex_Mellin','method':'direct unsubtracted Laplace-Mellin integral with L<=1 lower tail and exact power upper tail, independent interval subdivision','w':'-1/3+i/2','u':'5','value_ball':str(enclosure),'lower_error':str(lower),'upper_error':str(upper),'producer_overlap':True,'authority':'rigorous Arb consistency at one supplied moment; written proof separately reviews continuation and subtraction'})
print('PASS independent rigorous unsubtracted Mellin',enclosure,flush=True)

# Fractional perpetuity budget checked independently via logarithmic solution.
p=QQ(1)/4;Ek=R(QQ(3)/4)**p*R(1+p).gamma()*R(1-2*p).gamma();checks=[]
for row in json.load(open(A/'gamma-perpetuity-output-v1.json'))['truncation_checks']:
 m=QQ(row['m']);ratio=m/(m+p);eps=QQ(row['epsilon']);delta=QQ(row['failure_probability']);N=row['terms']
 bound=Ek*R(ratio)**(N+1)/(1-ratio)/R(eps)**p
 prior=Ek*R(ratio)**N/(1-ratio)/R(eps)**p
 assert bound<delta and prior>=delta
 checks.append({'u':row['u'],'terms':N,'bound':str(bound),'preceding_bound_exceeds_request':True})
cs=list(map(QQ,['1/4','1/2','1','2']));ys=[1,2,3,4];kernel=matrix(QQ,[[cc/(cc+QQ(4)/3*y*y)for y in ys]for cc in cs]);assert kernel.det()>0
out.append({'family':'Gamma_perpetuity','budget_checks':checks,'Cauchy_kernel_determinant':str(kernel.det()),'guard':'same original infinite-mean law; p<1/2; probability-space construction with future retained, no native logarithm or real-power compilation'})
print('PASS perpetuity budgets',flush=True)
(D/'independent-analytic-output-v1.json').write_text(json.dumps({'schema':'Theory409IndependentAnalyticReview-v1','checks':out,'automatic_promotions':0},indent=2)+'\n')
