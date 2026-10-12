"""Two finite-prefix independent legs of the ORIGINAL u=2 Thorin law.

Exact producer: a~Exp(1), accept with (2w(a)/a)/(6 exp(-a));
then X=Exp(1)/(4a^2/3). Each coordinate has an independent fair-bit stream.
"""
from common_v1 import *
from thorin_cut_v1 import H
import runpy
ROOT=Path(__file__).resolve().parents[3]
jet=runpy.run_path(str(ROOT/'campaign-code/theory381/analytic/original_damped_stein_v1.py'))['jet']
def run(d):
 keys={'schema','bits','cut_bits','small_bits','attempts','left_prefixes','right_prefixes','observers','source_semantics'}
 if not isinstance(d,dict) or set(d)!=keys or d['schema']!='Theory383IndependentThorin-v1':raise ValueError('schema')
 if d['source_semantics']!='two-disjoint-product-fair-bit-stream-families-external-premise':raise ValueError('independence/fair-source premise')
 bits=integer(d['bits'],64,192);cut=integer(d['cut_bits'],8,28);small=integer(d['small_bits'],8,28);K=integer(d['attempts'],1,256);M=2**bits;eta=Q(1,2**cut);delta=Q(1,2**small)
 if bits<cut+3*small+12:raise ValueError('insufficient prefix precision for coupling')
 cs=d['observers']
 if not isinstance(cs,list) or not 1<=len(cs)<=4:raise ValueError('observers')
 cs=list(map(rational,cs))
 if len(set(cs))!=len(cs) or not all(Q(1,16)<=c<=16 for c in cs):raise ValueError('damping bounds')
 for name in ['left_prefixes','right_prefixes']:
  rows=d[name]
  if not isinstance(rows,list) or len(rows)!=K:raise ValueError('attempt rows')
  for row in rows:
   if not isinstance(row,list) or len(row)!=3:raise ValueError('three independent coordinates per row')
   for v in row:integer(v,0,M-1)
 L=ri(cut)*R(2).log();logwidth=ri(Q(1,M)/eta)
 # |H'| bound from E1<=1-log(delta), |Ei(a)| <= |Ei(delta)|+L exp(L)/delta.
 hp=(1-ri(delta).log())/ri(eta)+R(abs(B(ri(delta)).Ei()))+L/(ri(eta)*ri(delta))
 accept_lip=1+hp+R(4)/(3*ri(delta))
 beta=R(K)*(ri(2*delta+4*eta+Q(1,M))+2*accept_lip*logwidth+ri(Q(1,2**120)))+(R(5)/6)**K
 beta=R(min(R(1).lower(),beta.lower()),min(R(1).upper(),beta.upper()))
 xerr=R(3)/(4*ri(delta)**2)*logwidth+3*L/(2*ri(delta)**3)*logwidth
 def leg(rows):
  hist=[]
  for row in rows:
   u,v,z=row
   if Q(u,M)<eta or Q(z,M)<eta:hist.append('uniform-endpoint-stop');continue
   aa=-R(ri(Q(u,M)).lower(),ri(Q(u+1,M)).upper()).log()
   if aa.lower()<ri(delta).upper() or aa.upper()>L.lower():hist.append('small-rate-or-tail-stop');continue
   a=B(aa.center());w=(-H(a)).exp()*(B.pi()*(-a).exp()).sin()/B.pi();acc=R(w*2/a/(6*(-a).exp()));rad=accept_lip*R(aa.absolute_diameter())/2;acc+=R(-rad.upper(),rad.upper());vi=R(ri(Q(v,M)).lower(),ri(Q(v+1,M)).upper())
   if vi.upper()<acc.lower():
    ee=-R(ri(Q(z,M)).lower(),ri(Q(z+1,M)).upper()).log();xx=ee/(R(4)/3*aa**2);hist.append('accept');return xx,Q(str(xx.center().exact_rational())),hist
   if vi.lower()>=acc.upper():hist.append('reject')
   else:hist.append('unresolved-stop')
  return R(0),Q(0),hist
 left,x,lh=leg(d['left_prefixes']);right,y,rh=leg(d['right_prefixes']);rows=[];stat=R(0);bias=R(0)
 for c in cs:
  k=jet(c,Q(2),64,24)[1];hx=(ri(x)-k)*(-ri(c*x)).exp();hy=(ri(y)-k)*(-ri(c*y)).exp();stat+=hx*hy
  bound=1/(ri(c)*R(1).exp())+k;lip=2+ri(c)*k;legerr=lip*xerr+2*bound*beta;bias+=2*bound*legerr
  rows.append(dict(damping=str(c),k=enc(k),left=enc(hx),right=enc(hy),feature_bound=enc(bound),per_leg_bias_bound=enc(legerr)))
 return dict(status='checked-producer-and-observer',left_sample=str(x),right_sample=str(y),left_interval=enc(left),right_interval=enc(right),left_history=lh,right_history=rh,two_leg_statistic=enc(stat),features=rows,coupling_bad_probability_per_leg=enc(beta),good_event_absolute_sample_error=enc(xerr),expected_cross_error_bound=enc(bias),exact_original_law_cross_expectation=0,source_provenance='mathematical disjoint-coordinate product measure; literal words and fixture generator never certify physical independence',failed_stops_counted=True,same_words_in_distinct_streams_allowed=True)
if __name__=='__main__':cli(run)
