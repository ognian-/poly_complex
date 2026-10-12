"""Finite cellular harmonic and centered gauges on the actual genus2 character."""
from fractions import Fraction as Q
import math,sys
from service_common_v1 import main
SCHEMA='Theory384CharacterEnergyInput-v1'
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def mul(x,y):
 a,b=x;c,d=y;return(a*c-b*d,a*d+b*c+b*d)
def neg(x):return tuple(-v for v in x)
def conj(x):return(x[0]+x[1],-x[1])
def inv(x):
 n=mul(x,conj(x))[0];return tuple(v/n for v in conj(x))
def scale(x,q):return tuple(q*v for v in x)
def fmt(x):return list(map(str,x))
def parse(q):
 if type(q)!=str or len(q)>20:raise ValueError('small exact rational strings required')
 v=Q(q)
 if v<=0 or abs(v.numerator)>10000 or v.denominator>10000:raise ValueError('positive bounded rational weights')
 return v
def run(x):
 if set(x)!={'schema','measure','energy_weights','character','requested_geometry'}or x['schema']!=SCHEMA:raise ValueError('exact schema fields required')
 if x['character']!='zeta6,1,-1,1' or x['requested_geometry']!='cellular-local-system':raise ValueError('actual declared character and cellular energy required; smooth metric is not inferred')
 if type(x['measure'])is not list or type(x['energy_weights'])is not list or len(x['measure'])!=4 or len(x['energy_weights'])!=4:raise ValueError('four measure and energy weights required')
 mu=list(map(parse,x['measure']));w=list(map(parse,x['energy_weights']));assert len(mu)==4
 if sum(mu)!=1:raise ValueError('probability measure must sum to1')
 zero=(Q(0),Q(0));one=(Q(1),Q(0));chi=[(Q(0),Q(1)),one,(-Q(1),Q(0)),one];sigma=[one,zero,zero,zero];u=[add(c,neg(one))for c in chi]
 ec=zero;es=zero;num=zero;den=Q(0)
 for p,c,s,e,v in zip(mu,chi,sigma,w,u):ec=add(ec,scale(c,p));es=add(es,scale(s,p));num=add(num,scale(mul(conj(v),s),e));den+=e*mul(conj(v),v)[0]
 ac=mul(es,inv(add(one,neg(ec))));ah=scale(num,-1/den)
 def representative(a):return[add(s,mul(v,a))for s,v in zip(sigma,u)]
 def mean(ss):return tuple(sum(p*s[j]for p,s in zip(mu,ss))for j in range(2))
 def normal(ss):
  out=zero
  for e,v,s in zip(w,u,ss):out=add(out,scale(mul(conj(v),s),e))
  return out
 sc,sh=representative(ac),representative(ah);assert mean(sc)==zero and normal(sh)==zero
 # Relator differential d1=(0,zeta-1,0,-2); both representatives remain cocycles.
 for ss in [sigma,sc,sh]:assert add(mul(u[0],ss[1]),mul(u[2],ss[3]))==zero
 denoms=lambda ss:sorted(set(v.denominator for s in ss for v in s))
 return dict(schema='Theory384CharacterEnergyOutput-v1',status='checked',surface_genus=2,character=x['character'],centered_gauge=fmt(ac),harmonic_gauge=fmt(ah),centered_values=list(map(fmt,sc)),harmonic_values=list(map(fmt,sh)),centered_mean=fmt(mean(sc)),harmonic_normal_equation=fmt(normal(sh)),centered_energy_normal_residual=fmt(normal(sc)),harmonic_measure_mean=fmt(mean(sh)),harmonic_energy_hessian=str(2*den),centered_coefficient_denominators=denoms(sc),harmonic_coefficient_denominators=denoms(sh),same_twisted_cohomology_class=True,energy_kind='Positive Hermitian diagonal form on cellular C1 of the marked genus2 CW complex',smooth_Riemannian_Hodge_metric_constructed=False,target_correspondence_constructed=False,native_ports=0,automatic_promotions=0)
if __name__=='__main__':sys.exit(main(run))
