"""Uniform full central spectral mass bounds on the actual fixed contact lattice."""
from common_v1 import *
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','h','delta','label_threshold','energy_threshold'} or d['schema']!='Theory385ContactMass-v1':raise ValueError('schema')
 h=rational(d['h']);de=rational(d['delta']);y=rational(d['label_threshold']);z=rational(d['energy_threshold'])
 if not h>=16 or not 0<de<=Q(1,2) or not 0<=y<=4 or not 1<=z<=8:raise ValueError('uniform critical window')
 u=3+de;p=ri(u)/2;cu=(-ri(u)*R(B.euler_constant())).exp()*ri(Q(4,3))**p;K=cu*R.pi()**(1-ri(u))/(ri(u)-2);main=K*ri(h)**(2-p)*R(B(1+ri(de)).zeta())
 # positive midpoint Riemann error <= first term; relative <= 2(p-1)/(pi*h²).
 central_rel=4*(p-1)/(R.pi()*ri(h)**2);clock=(4*ri(u)/(3*R.pi()**2*ri(h))).exp();cl=main*(1-central_rel)/clock;ch=main*(1+central_rel)
 # A_u lower via Psi(t)<=pi sqrt(3t)/4; upper via min(1,c_u*t^-p).
 Alo=8/(3*R.pi()**3*ri(u)**2);Ahi=cu**(1/p)*p/(4*R.pi()*(p-1))
 # Integral J=integral_0∞q_3(4pi²r²)dr bounded using split at1.
 c3=(-3*R(B.euler_constant())).exp()*ri(Q(4,3))**ri(Q(3,2));J=1+c3/(2*(4*R.pi()**2)**ri(Q(3,2)));mesh=1/(2*ri(h)).sqrt();be=2*R.pi()*mesh*J+R.pi()*mesh**2
 bl=max(R(0).lower(),(ri(h)*(Alo-be)).lower());bh=(ri(h)*(Ahi+be)).upper();masslo=cl/(cl+R(bh));masshi=ch/(ch+R(bl))
 target=(-ri(y)).exp()*ri(z)**(1-p);err=2*ri(de)+16/ri(h)**2+2*(clock-1);evlo=max(R(0).lower(),(target-err).lower());evhi=min(R(1).upper(),(target+err).upper())
 return dict(status='checked-whole-branch-mass',central_unnormalized=[enc(cl)[0],enc(ch)[1]],toral_including_zero_unnormalized=[str(bl.exact_rational()),str(bh.exact_rational())],central_probability=[enc(masslo)[0],enc(masshi)[1]],whole_law_joint_event=[enc(masslo*R(evlo))[0],enc(masshi*R(evhi))[1]],A_u_integral_enclosure=[enc(Alo)[0],enc(Ahi)[1]],uniform_toral_Riemann_error=enc(be),central_multiplicity='2n',full_original81_state_generator_map=False,actual_generator_hostile='contact shear pulls toral mode(0,1) to(2,1); horizontal energy factor5')
if __name__=='__main__':cli(run)
