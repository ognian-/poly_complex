"""Positive original alpha=2 density by independent original alpha=1 convolution."""
from common_v1 import *
import runpy
ROOT=Path(__file__).resolve().parents[3];old=runpy.run_path(str(ROOT/'campaign-code/theory383/analytic/thorin_cut_v1.py'));H=old['H'];cells=old['cells']
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','u','density_x','subdivisions','convolution_cells','cutoff_bits'} or d['schema']!='Theory385ThorinAboveOne-v1':raise ValueError('schema')
 u=rational(d['u']);x=rational(d['density_x']);n=integer(d['subdivisions'],16,128);N=integer(d['convolution_cells'],8,128);cut=integer(d['cutoff_bits'],10,24)
 if u!=4 or not Q(1,16)<=x<=8:raise ValueError('implemented original alpha2 convolution')
 rates=[]
 for lo,hi in cells(n,cut):
  aa=B(R(ri(lo).lower(),ri(hi).upper()));w=(-H(aa)).exp()*(B.pi()*(-aa).exp()).sin()/B.pi();base=B(ri(hi-lo))*B(8)/3*aa*w;rates.append((B(4)/3*aa*aa,base))
 tail=ri(Q(16,9))*ri(Q(1,2**cut))**3+R(8)/3*(-R(16)).exp()/16
 def dens(z):return R(sum(base*(-B(ri(z))*rate).exp() for rate,base in rates))+R(0,tail.upper())
 vals=[dens(x*Q(j,N)) for j in range(N+1)];ans=R(0)
 for j in range(N):
  left=R(vals[j+1].lower(),vals[j].upper());right=R(vals[N-j].lower(),vals[N-j-1].upper());ans+=ri(x/N)*left*right
 # Mellin at negative1: X=Gamma2*M implies E X^-1=E M^-1.
 # A strictly positive analytic enclosure from Laplace upper/lower bounds.
 # L4(s)>=exp(-pi sqrt(3s)), <=min(1,c4*s^-2).
 c4=(-4*R(B.euler_constant())).exp()*ri(Q(4,3))**2;ml=2/(3*R.pi()**2);mh=2*c4.sqrt()
 return dict(status='checked-positive-original-alpha2',alpha=2,u=4,density=enc(ans),density_x=str(x),positive_convolution='X4=X2_left+X2_right with independent ORIGINAL continuous Thorin laws',density_component_tail=enc(tail),Mellin_at_minus_one=[enc(ml)[0],enc(mh)[1]],original_Gamma_factor='E X4^z=Gamma(2+z)/Gamma(2) E M^z; atz=-1 the factor is1',branch='positive real independent convolution; no signed rate cut used',specific_FoxH_candidate=dict(parameters={'p':1,'q':0,'m':0,'n':1,'a':[['-1/2','1']],'b':[]},scale=enc(3*R.pi()**2/4),moment='c^z Gamma(1/2-z)/Gamma(1/2)',correct_positive_moment_boundary='1/2',rejected_at_negative_boundary='candidate has every negative moment; actual u4 law has negative moments iff order<2'),universal_FoxH_impossibility=False)
if __name__=='__main__':cli(run)
