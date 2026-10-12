"""Original u=2 Thorin branch-cut density and central Mellin factor enclosures.

Arb interval range integration; special functions remain trusted library arithmetic.
This is not a finite Fox-H identification or a numerical random-source certificate.
"""
from common_v1 import *
def H(a):
 return 2*a.log()-a.exp()*(-a).Ei()-(-a).exp()*a.Ei()+2*B.euler_constant()
def cells(n,cut):
 lo=Q(1,2**cut)
 while lo<16:
  hi=min(2*lo,Q(16));h=(hi-lo)/n
  for j in range(n):yield lo+j*h,lo+(j+1)*h
  lo=hi
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','density_x','ordinates','subdivisions','cutoff_bits'} or d['schema']!='Theory383ThorinCut-v1':raise ValueError('schema')
 x=rational(d['density_x']);n=integer(d['subdivisions'],8,512);cut=integer(d['cutoff_bits'],10,24)
 if not Q(1,16)<=x<=16:raise ValueError('positive density location')
 if not isinstance(d['ordinates'],list) or not 1<=len(d['ordinates'])<=6:raise ValueError('ordinates')
 ts=list(map(rational,d['ordinates']))
 if len(set(ts))!=len(ts) or not all(-16<=t<=16 for t in ts):raise ValueError('distinct bounded ordinates')
 density=B(0);mix=B(0);central=[C(0) for t in ts]
 for lo,hi in cells(n,cut):
  a=B(R(ri(lo).lower(),ri(hi).upper()));h=B(ri(hi-lo));r=B(4)/3*a*a
  w=(-H(a)).exp()*(B.pi()*(-a).exp()).sin()/B.pi()
  density+=h*B(8)/3*a*w*(-B(ri(x))*r).exp()
  base=2*w/a;mix+=h*base
  for j,t in enumerate(ts):central[j]+=C(h*base)*(-C(0,B(ri(t)))*C(r.log())).exp()
 eps=B(ri(Q(1,2**cut)));small_mass=4*eps;large_mass=2*(-B(16)).exp()/16**3
 err=small_mass+large_mass
 dens_tail=B(16)/9*eps**3+B(8)/3*(-B(16)).exp()/16
 density=R(density)+R(0,R(dens_tail).upper())
 rows=[]
 for t,z in zip(ts,central):
  z=C(R(z.real())+R(-R(err).upper(),R(err).upper()),R(z.imag())+R(-R(err).upper(),R(err).upper()))
  mellin=(C(1,B(ri(t)))).gamma()*z
  rows.append(dict(t=str(t),random_mean_factor_real=enc(z.real()),random_mean_factor_imag=enc(z.imag()),mellin_real=enc(mellin.real()),mellin_imag=enc(mellin.imag())))
 return dict(status='checked-original-law',clock=2,density_x=str(x),density=enc(density),mixing_mass=enc(R(mix)+R(0,R(err).upper())),central=rows,central_tail_error=enc(err),density_tail_error=enc(dens_tail),quadrature='dyadic Arb range enclosure; no floating midpoint equality',fox_h_parameters_supplied=False)
if __name__=='__main__':cli(run)
