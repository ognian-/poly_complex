"""Positive alpha=5/2 receiver and a distinct product-Gamma Fox-H candidate."""
from common_v1 import *
import runpy
old=runpy.run_path(str(ROOT/'campaign-code/theory383/analytic/thorin_cut_v1.py'));H,cells=old['H'],old['cells']
def run(d):
 strict(d,'schema x subdivisions convolution_cells endpoint_bits','Theory387ThorinAlpha-v1')
 x=rational(d['x']);n=integer(d['subdivisions'],8,32);N=integer(d['convolution_cells'],8,32);eb=integer(d['endpoint_bits'],8,16)
 if not Q(1,4)<=x<=4:raise ValueError('positive bounded density point')
 alpha=Q(5,2);u=Q(5);delta=x*Q(1,2**eb);cut=16;cache=[]
 for lo,hi in cells(n,cut):
  a=B(R(ri(lo).lower(),ri(hi).upper()));h=H(a);r=B(4)/3*a*a;step=B(ri(hi-lo))*B(8)/3*a
  cache.append((r,step*(-h).exp()*(B.pi()*(1-(-a).exp())).sin()/B.pi(),step*(-h/2).exp()*(B.pi()/2*(1-(-a).exp())).sin()/B.pi()))
 def dens(z,shape):
  zz=R(z)
  if zz.lower()<=0:
   if shape==1:return R(0,ri(Q(8,3)).upper())
   raise ValueError('singular endpoint forbidden')
  v=R(sum(row[shape]*(-B(zz)*row[0]).exp()for row in cache));aa=Q(1)if shape==1 else Q(1,2);tail=ri(Q(8,9)*aa)*ri(Q(1,2**cut))**3+R(16)**(-2*ri(aa))*(-zz*R(1024)/3).exp()/(R.pi()*zz)
  return v+R(0,tail.upper())
 def four(z):
  z=R(z);out=R(0)
  for j in range(N):
   v=R(ri(Q(j,N)).lower(),ri(Q(j+1,N)).upper());out+=z/N*dens(z*v,1)*dens(z*(1-v),1)
  return out
 grid=[delta];a=delta
 while a<x:
  b=min(2*a,x);grid +=[a+(b-a)*Q(j,N)for j in range(1,N+1)];a=b
 ans=R(0)
 for a,b in zip(grid,grid[1:]):ans+=ri(b-a)*dens(R(ri(a).lower(),ri(b).upper()),2)*four(R(ri(x-b).lower(),ri(x-a).upper()))
 cu=lambda u:(-ri(u)*R(B.euler_constant())).exp()*ri(Q(4,3))**ri(u/2)
 omit=ri(Q(8,3))*R(1).exp()*cu(Q(1))*ri(delta).sqrt();ans+=R(0,omit.upper())
 ga=lambda z:R(B(ri(z)).gamma());k=alpha+1;scale=(ga(alpha+Q(1,2))*ga(k-alpha)/(ga(Q(1,2))*ga(k)*cu(u)))**(1/ri(alpha));small=2*scale.sqrt()*ga(alpha+Q(1,2))/ga(alpha)*ga(k+Q(1,2))/ga(k);actual=ri(u)*R.pi()*R(3).sqrt()/4;diff=small-actual
 return dict(status='checked-positive-alpha-above-two',alpha=str(alpha),density=enc(ans),singular_endpoint_omission=enc(omit),positive_convolution='X5=X2+X2+X1 with independent positive source cuts',FoxH_Mellin_candidate='c^z Gamma(alpha+z) Gamma(1/2-z) Gamma(k+z)/(Gamma(alpha) Gamma(1/2) Gamma(k)), k=alpha+1',FoxH_list=dict(p=1,q=2,m=2,n=1,a=[['-1/2','1']],b=[['3/2','1'],['5/2','1']]),Mellin_strip=['-5/2','1/2'],both_endpoints_open=True,scale=enc(scale),large_s_leading_matched=True,small_s_coefficient_difference=enc(diff),candidate_rejected=bool(diff.upper()<0 or diff.lower()>0),interior_identity_status='not reached after exact endpoint-coefficient rejection; no identity or universal no-go inferred')
if __name__=='__main__':cli(run)
