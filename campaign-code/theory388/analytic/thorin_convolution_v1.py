"""Original positive convolution with independently bounded square-root endpoint substitution."""
from common_v1 import *
import runpy,math
old=runpy.run_path(str(ROOT/'campaign-code/theory383/analytic/thorin_cut_v1.py'));H,cells=old['H'],old['cells']
def run(d):
 strict(d,'schema x spectral_cells convolution_cells endpoint_bits','Theory388ThorinConvolution-v1');x=rational(d['x']);n=integer(d['spectral_cells'],8,32);N=integer(d['convolution_cells'],8,32);eb=integer(d['endpoint_bits'],18,28)
 a0,b0=math.isqrt(x.numerator),math.isqrt(x.denominator)
 if not Q(1,4)<=x<=4 or a0*a0!=x.numerator or b0*b0!=x.denominator:raise ValueError('positive rational-square endpoint for exact substitution grid')
 upper=Q(a0,b0);eps=Q(1,2**eb);cache=[]
 for lo,hi in cells(n,16):
  a=B(R(ri(lo).lower(),ri(hi).upper()));h=H(a);r=B(4)/3*a*a;step=B(ri(hi-lo))*B(8)/3*a;cache.append((r,step*(-h).exp()*(B.pi()*(1-(-a).exp())).sin()/B.pi(),step*(-h/2).exp()*(B.pi()/2*(1-(-a).exp())).sin()/B.pi()))
 def dens(z,shape):
  zz=R(z)
  if zz.lower()<=0:
   if shape==1:return R(0,ri(Q(8,3)).upper())
   raise ValueError('singular endpoint requires transformed guard')
  v=R(sum(row[shape]*(-B(zz)*row[0]).exp()for row in cache));aa=Q(1)if shape==1 else Q(1,2);tail=ri(Q(8,9)*aa)*ri(Q(1,2**16))**3+R(16)**(-2*ri(aa))*(-zz*R(1024)/3).exp()/(R.pi()*zz);return R(max(R(0).lower(),v.lower()),(v+tail).upper())
 def four(z):
  z=R(z);out=R(0)
  for j in range(N):
   v=R(ri(Q(j,N)).lower(),ri(Q(j+1,N)).upper());out+=z/N*dens(z*v,1)*dens(z*(1-v),1)
  return out
 grid=[eps];left=eps
 while left<upper:
  right=min(2*left,upper);grid +=[left+(right-left)*Q(j,N)for j in range(1,N+1)];left=right
 ans=R(0)
 for left,right in zip(grid,grid[1:]):
  z=R(ri(left).lower(),ri(right).upper());yy=z*z;comp=R(max(R(0).lower(),(ri(x)-yy).lower()),(ri(x)-yy).upper());ans+=ri(right-left)*2*z*dens(yy,2)*four(comp)
 c1=(-R(B.euler_constant())).exp()*ri(Q(4,3)).sqrt();endpoint=ri(Q(16,3))*R(1).exp()*c1*ri(eps);ans+=R(0,endpoint.upper())
 return dict(status='checked-original-convolution-transformed-endpoint',density=enc(ans),x=str(x),endpoint_omission=enc(endpoint),endpoint_integrand_uniform_bound=enc(ri(Q(16,3))*R(1).exp()*c1),substitution='y=z²; f5(x)=int_0^sqrtx 2z f1(z²)f4(x-z²)dz',source_law_unchanged=True,singular_f1_at_zero_evaluated=False,endpoint_independent_proof='f1 decreasing; f1(y)<=e L1(1/y)/y<=e c1/sqrt y;f4<=8/3',FoxH_identity=False)
if __name__=='__main__':cli(run)
