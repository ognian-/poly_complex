"""Joint original central-label/relative-energy test with uniform explicit error."""
from common_v1 import *
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','h','delta','label_threshold','energy_threshold'} or d['schema']!='Theory384ContactJoint-v1':raise ValueError('schema')
 h=rational(d['h']);delta=rational(d['delta']);y=rational(d['label_threshold']);z=rational(d['energy_threshold']);u=3+delta
 if not h>=4 or not 0<delta<=Q(1,2) or not 0<=y<=4 or not 1<=z<=8:raise ValueError('uniform central-window guards')
 target=(-ri(y)).exp()*ri(z)**(1-ri(u)/2);err=2*ri(delta)+16/ri(h)**2+2*((4*ri(u)/(3*R.pi()**2*ri(h))).exp()-1)
 lo=max(R(0).lower(),(target-err).lower());hi=min(R(1).upper(),(target+err).upper());hc=(4-2/R.pi()).sqrt()
 return dict(status='checked-joint-central-observer',actual_event='delta log n > y and lambda_nj/(pi^2 n^2 h)>z, conditional on central spectral branch',target=enc(target),probability_enclosure=[str(lo.exact_rational()),str(hi.exact_rational())],uniform_error=enc(err),critical_parameter=enc(ri(delta)*ri(h).sqrt()),central_multiplicity='2n retained',physical_gap_branch='toral at these h>=4; separate corner occurs at hc',crossing_h=enc(hc),left_gap_derivative=enc(4*R.pi()**2/hc**2-8*R.pi()/hc**4),right_gap_derivative=enc(-16*R.pi()**2/hc**4),original81_map='contact quotient kills original marked H1 and original H3; no faithful state/Dirichlet-form inverse follows',fixed_label_mass_retained=False)
if __name__=='__main__':cli(run)
