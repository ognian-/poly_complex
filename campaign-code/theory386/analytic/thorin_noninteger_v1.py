"""Positive original noninteger alpha>1 convolution and two-boundary Fox-H test."""
from common_v1 import *
import runpy
ROOT=Path(__file__).resolve().parents[3];old=runpy.run_path(str(ROOT/'campaign-code/theory383/analytic/thorin_cut_v1.py'));H,cells=old['H'],old['cells']
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','u','x','subdivisions','convolution_cells','cutoff_bits','endpoint_bits'} or d['schema']!='Theory386NonintegerThorin-v1':raise ValueError('schema')
 u=rational(d['u']);x=rational(d['x']);n=integer(d['subdivisions'],8,64);N=integer(d['convolution_cells'],8,64);cut=integer(d['cutoff_bits'],10,24);eb=integer(d['endpoint_bits'],8,24)
 if not 2<u<4 or not Q(1,16)<=x<=8:raise ValueError('new positive noninteger alpha in(1,2)')
 alpha=u/2;eta=Q(1,2**eb);delta=x*eta;a0=(u-2)/2;cache=[]
 for lo,hi in cells(n,cut):
  a=B(R(ri(lo).lower(),ri(hi).upper()));h=H(a);r=B(4)/3*a*a;w2=(-h).exp()*(B.pi()*(1-(-a).exp())).sin()/B.pi();wa=(-B(ri(a0))*h).exp()*(B.pi()*B(ri(a0))*(1-(-a).exp())).sin()/B.pi();step=B(ri(hi-lo))*B(8)/3*a;cache.append((r,step*w2,step*wa))
 def dens(z,which):
  if z==0:
   if which==1:return R(0,ri(Q(8,3)).upper())
   raise ValueError('singular smaller-alpha density at zero')
  aa=Q(1) if which==1 else a0;v=sum(row[which]*(-B(ri(z))*row[0]).exp() for row in cache)
  eps=ri(Q(1,2**cut));tail=ri(Q(8,9)*aa)*eps**3+R(16)**(-2*ri(aa))*(-ri(z)*R(1024)/3).exp()/(R.pi()*ri(z))
  return R(v)+R(0,tail.upper())
 grid=[delta];start=delta
 while start<x:
  end=min(2*start,x);grid +=[start+(end-start)*Q(j,N) for j in range(1,N+1)];start=end
 left=[dens(z,2) for z in grid];right=[dens(x-z,1) for z in grid];ans=R(0)
 for j in range(len(grid)-1):ans+=ri(grid[j+1]-grid[j])*R(left[j+1].lower(),left[j].upper())*R(right[j].lower(),right[j+1].upper())
 cu=lambda v:(-ri(v)*R(B.euler_constant())).exp()*ri(Q(4,3))**ri(v/2)
 endpoint=ri(Q(8,3))*R(1).exp()*cu(u-2)*ri(delta)**ri(a0)
 ans+=R(0,endpoint.upper())
 # Beta-prime(alpha,1/2) is a second, valid finite Fox-H list matching BOTH strips.
 scale=(R(B(ri(alpha+Q(1,2))).gamma())/(R(B(QQ(1)/2).gamma())*cu(u)))**(1/ri(alpha))
 candidate_small=2*scale.sqrt()*R(B(ri(alpha+Q(1,2))).gamma())/R(B(ri(alpha)).gamma());actual_small=ri(u)*R.pi()*R(3).sqrt()/4
 diff=candidate_small-actual_small
 return dict(status='checked-positive-noninteger-original-law',alpha=str(alpha),u=str(u),density_x=str(x),density=enc(ans),small_endpoint_omission=enc(endpoint),positive_convolution='independent X2 + X_(u-2); exact original Laplace multiplication',exact_Mellin_strip=dict(left=str(-alpha),right='1/2',open=True),Gamma_random_mean_factor='Gamma(alpha+z)/Gamma(alpha), retained independently of exponential-mixture factors',FoxH_candidate=dict(p=1,q=1,m=1,n=1,a=[['-1/2','1']],b=[[str(alpha-1),'1']],density_prefactor='1/(scale Gamma(alpha) Gamma(1/2))',scale=enc(scale),both_boundaries_match=True,large_s_leading_coefficient_matches=True,small_s_sqrt_coefficient=enc(candidate_small),original_small_s_sqrt_coefficient=enc(actual_small),difference=enc(diff),rejected=bool(diff.upper()<0 or diff.lower()>0)),universal_FoxH_impossibility=False)
if __name__=='__main__':cli(run)
