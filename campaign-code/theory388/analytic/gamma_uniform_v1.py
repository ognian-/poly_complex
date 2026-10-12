"""Parameter-uniform small-shape boost with precision depending explicitly on1/a."""
from common_v1 import *
import runpy

def run(d):
 strict(d,'schema shape bits attempts cutoff_bits words source_port','Theory388GammaUniform-v1');a=rational(d['shape']);B0=integer(d['bits'],96,512);J=integer(d['attempts'],16,512);cut=integer(d['cutoff_bits'],8,48);words=d['words'];M=2**B0;eta=Q(1,2**cut)
 if not 0<a<=Q(1,32) or a<Q(1,2**128) or B0<cut+32+(a.denominator//a.numerator).bit_length() or d['source_port']!='external-disjoint-product-fair-bits':raise ValueError('uniform family0<a<=1/32; explicit precision grows log(1/a); law port remains external')
 if type(words)is not list or len(words)!=3*J:raise ValueError('declared source coordinates')
 for w in words:integer(w,0,M-1)
 c=ri(a)*((2*ri(a)).log()-1);p0=(-R(2)).exp()/2;dx=2/(ri(M)*ri(eta));xmax=-2*ri(eta).log();bad=J*(ri(3*eta/2+Q(2,M))+(ri(a/eta)+R(QQ(1)/2))*dx+ri(Q(1,2**250)))+(1-p0)**J;out=None;trace=[]
 for j in range(J):
  us=[R(ri(Q(w,M)).lower(),ri(Q(w+1,M)).upper())for w in words[3*j:3*j+3]];u,v,w=us
  if u.lower()<ri(eta).upper()or u.upper()>=1:trace.append('endpoint-stop');continue
  x=-2*u.log()
  if x.lower()<ri(eta).upper():trace.append('proposal-stop');continue
  prob=(ri(a)*x.log()-x/2-c).exp()
  if v.upper()<prob.lower():
   # w^p is monotone even at w=0; evaluate endpoints rather than taking log0.
   lo=R(0)if w.lower()==0 else (R(w.lower()).log()/ri(a)).exp();hi=(R(w.upper()).log()/ri(a)).exp();out=x*R(lo.lower(),hi.upper());trace.append('accepted');break
  trace.append('rejected-or-ambiguous')
 good=dx+xmax/(ri(a)*ri(M));impl=runpy.run_path(str(P/'interval_lowering_v1.py'));dag=impl['reciprocal']([impl['beta']([impl['prepare']([dict(schema='Theory388EulerRequest-v1',a=str(a),b='1',n=64,bits=128,budget=5000)])['value']])['value']])
 return dict(status='accepted-interval'if out is not None else'bounded-stop',shape=str(a),Gamma_interval=None if out is None else enc(out),trace=trace,unconditional_sample_bad_bound=enc(bad),good_absolute_error=enc(good),acceptance_lower=enc(p0),bit_cost=3*J*B0,uniform_law='all rational0<a<=1/32 with explicit B>=cut+32+ceil(log2(1/a)); executable representational floor2^-128 is a resource guard only',cost_error='J=O(log1/eps),cut=O(log(J/eps)), B=O(log1/a+log(J/eps)); bit cost O(log1/eps*(log1/a+log1/eps)); good absolute error<=2^(1-B+cut)+(-2log eta)/(a2^B)',same_shape_shared_Euler_input=dag['value']['request'],same_shape_Dirichlet_normalization=dag['value']['interval'],normalization_arithmetic_nodes=dag['value']['arithmetic_nodes'],final_reciprocal_executed=True,independent_bit_law_port_constructed=False,external_source_premise=True)
if __name__=='__main__':cli(run)
