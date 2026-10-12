"""Positive original continuous-Thorin cut inversion for 0<u<=2."""
from common_v1 import *
import runpy
old=runpy.run_path(str(Path(__file__).resolve().parents[3]/'campaign-code/theory383/analytic/thorin_cut_v1.py'));H=old['H'];cells=old['cells']
def run(d):
 keys={'schema','u','density_x','subdivisions','cutoff_bits'}
 if not isinstance(d,dict) or set(d)!=keys or d['schema']!='Theory384GeneralThorin-v1':raise ValueError('schema')
 u=rational(d['u']);x=rational(d['density_x']);n=integer(d['subdivisions'],8,512);cut=integer(d['cutoff_bits'],10,24)
 if not 0<u<=2 or not Q(1,16)<=x<=16:raise ValueError('positive Stieltjes branch requires 0<u<=2')
 alpha=u/2;val=B(0);mass=B(0);central=C(0)
 for lo,hi in cells(n,cut):
  a=B(R(ri(lo).lower(),ri(hi).upper()));step=B(ri(hi-lo));r=B(4)/3*a*a;w=(-B(ri(alpha))*H(a)).exp()*(B.pi()*B(ri(alpha))*(1-(-a).exp())).sin()/B.pi()
  val+=step*B(8)/3*a*w*(-B(ri(x))*r).exp();mass+=step*2*w/a;central+=C(step*2*w/a)*(-C(0,1)*C(r.log())).exp()
 eps=ri(Q(1,2**cut));small_mass=2*ri(alpha)*eps
 # H>=2log a at a>=2, w<=a^-2alpha/pi. Exponential density tail.
 large_mass=R(16)**(-2*ri(alpha))/(ri(alpha)*R.pi())
 small_density=ri(Q(8,9))*ri(alpha)*eps**3
 large_density=R(16)**(-2*ri(alpha))*(-ri(x)*R(1024)/3).exp()/(R.pi()*ri(x))
 tail=small_mass+large_mass;central=C(R(central.real())+R(-tail.upper(),tail.upper()),R(central.imag())+R(-tail.upper(),tail.upper()));mellin=C(1,1).gamma()*central;mean=mellin*C(B(ri(alpha)).gamma())/C(B(ri(alpha)),1).gamma()
 return dict(central_Mellin_at_i=dict(real=enc(mellin.real()),imag=enc(mellin.imag())),original_Gamma_alpha_random_mean_at_i=dict(real=enc(mean.real()),imag=enc(mean.imag())),status='positive-original-cut',u=str(u),alpha=str(alpha),density=enc(R(val)+R(0,(small_density+large_density).upper())),mixing_mass=enc(R(mass)+R(0,(small_mass+large_mass).upper())),density_tail=enc(small_density+large_density),mixing_tail=enc(small_mass+large_mass),branch='principal L_u(-r+i0)=exp(-alpha H(a)-i pi alpha(1-exp(-a)))',representation='X is an exponential rate mixture; original independent Gamma(alpha) random-mean factor remains distinct',u_above_two_claim=False,finite_foxh_list=False)
if __name__=='__main__':cli(run)
