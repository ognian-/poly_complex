"""A small-shape Gamma law by bounded exponential rejection then an integer power."""
from common_v1 import *

def run(d):
 strict(d,'schema reciprocal_shape bits attempts cutoff_bits words source_port','Theory387GammaBoost-v1')
 m=integer(d['reciprocal_shape'],33,128);bits=integer(d['bits'],80,256);J=integer(d['attempts'],16,256);cut=integer(d['cutoff_bits'],8,32)
 if bits<cut+32 or d['source_port']!='independent-product-fair-bits:boost-uniforms-power-and-extra-exponential':raise ValueError('precision or independent product source port')
 M=2**bits;a=Q(1,m);eta=Q(1,2**cut);delta=eta;words=d['words']
 if type(words)is not list or len(words)!=3*J+1:raise ValueError('all independent source coordinates required')
 for w in words:integer(w,0,M-1)
 ui=lambda w:R(ri(Q(w,M)).lower(),ri(Q(w+1,M)).upper())
 c=ri(a)*((2*ri(a)).log()-1);p0=(-R(2)).exp()/2;Xmax=-2*ri(eta).log();dx=2/(ri(M)*ri(eta));lip=ri(a/delta)+R(QQ(1)/2)
 # P(U<eta), P(X<delta)<=delta/2, acceptance-strip ambiguity and exhaustion.
 per=ri(eta+delta/2+Q(2,M))+lip*dx+ri(Q(1,2**250))
 bad=J*per+(1-p0)**J;history=[];out=None
 for j in range(J):
  u,v,w=map(ui,words[3*j:3*j+3])
  if u.lower()<ri(eta).upper() or u.upper()>=1:history.append('endpoint-stop');continue
  x=-2*u.log()
  if x.lower()<ri(delta).upper():history.append('small-proposal-stop');continue
  accept=(ri(a)*x.log()-x/2-c).exp()
  if v.upper()<accept.lower():out=x*w**m;history.append('accepted');break
  history.append('rejected' if v.lower()>accept.upper() else 'ambiguity-stop')
 extra_u=ui(words[-1]);extra=-extra_u.log() if extra_u.lower()>0 else None
 if extra is None or extra_u.lower()<ri(eta).upper():bad+=ri(eta);extra=None
 err=dx+Xmax*ri(Q(m,M));rho=Q(1,256)
 # Extra Gamma(1) guarantees the denominator small-ball bound, independent of new shape.
 norm_bad=bad+ri(eta+2*rho);p=None
 if out is not None and extra is not None and (out+extra).lower()>=ri(rho).upper():p=out/(out+extra)
 good=2*(err+1/(ri(M)*ri(eta)))/ri(rho)
 return dict(status='accepted-interval' if p is not None else 'bounded-stop',shape=str(a),Gamma_interval=None if out is None else enc(out),simplex_first=None if p is None else enc(p),history=history,acceptance_probability_lower=enc(p0),unconditional_sample_bad_bound=enc(bad),unconditional_normalized_bad_bound=enc(norm_bad),good_simplex_l1_error=enc(good),Fisher_error_at_total1=enc(4*(good+norm_bad)),bit_cost=(3*J+1)*bits,power_multiplications_bound=2*m.bit_length(),source_law='Gamma(1+a) from Exp(rate1/2) rejection, then independent U^(1/a); independent Gamma(1) second leg',law_proved=True,physical_randomness=False,normalizer_evaluated=False)
if __name__=='__main__':cli(run)
