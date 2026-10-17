"""Retained reciprocal-exponential bit cost with stopped dependence kept."""
from sage.all import *
from service_common_v1 import run,rational
R=RealBallField(224)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','alpha','selection_shape','global_error','attempt','tape'}or z['schema']!='Theory428ReciprocalBitsRequest-v1'or z['receiver']!='original-external-iid-Gamma-GEM-reciprocal-exponential':raise ValueError('exact external iid reciprocal mark receiver required')
 alpha=rational(z['alpha'],QQ,QQ(1)/8,4);a=rational(z['selection_shape'],QQ,QQ(1)/8,8);delta=rational(z['global_error'],QQ,QQ(1)/10**8,QQ(1)/10);j=z['attempt'];tape=z['tape']
 if type(j)is not int or not 1<=j<=32 or type(tape)is not str or not 1<=len(tape)<=512 or set(tape)-{'0','1'}:raise ValueError('attempt1..32 and binary tape<=512 required')
 val=0;rows=[];accepted=None
 for n,bit in enumerate(tape,1):
  val=2*val+int(bit);lo=QQ(val)/2**n;hi=QQ(val+1)/2**n
  if lo==0 or hi==1:continue
  lower=1/(-R(lo).log());upper=1/(-R(hi).log());width=upper-lower;rows.append(dict(bits=n,width=str(width)))
  if width.upper()<=QQ(1)/2**j:accepted=dict(bits=n,reciprocal_interval=[str(QQ(lower.lower())),str(QQ(upper.upper()))],retained_suffix=tape[n:]);break
 if accepted is None:raise ValueError('finite tape does not certify requested reciprocal width')
 q=QQ(1)/4;beta=min(a,QQ(1));C=R(alpha)*R(q).gamma();ratio=alpha/(alpha+q);den=(1/R(ratio)).log();c0=1+(C/R(delta)).log()/den;c1=(q+1)*R(2).log()/den
 K=1/R(a+1).gamma()if a<=1 else R(1) # density bound<=1 for Gamma(a),a>=1.
 M2=30/R(2).log()**2+108;kk=M2.sqrt()
 def series(r):return c0*kk/(1-r)+(c0+c1*kk)/(1-r)**2+c1*(1+r)/(1-r)**3
 stopped=(K*R(6)**beta).sqrt()*series(R(2)**(-R(beta)/2))+R(delta).sqrt()*series(R(2)**(-R(1)/2))
 return dict(schema='Theory428ReciprocalBitsOutput-v1',status='PASS',request=z,actual_prefix_comparisons=rows,accepted=accepted,source_bit_second_moment_bound=str(2*j*j+2*M2),all_attempt_stopped_reciprocal_acquisition_bound=str(stopped),pointwise_bound='For E=-log U and B_j minimal dyadic prefix certifying reciprocal width2^-j, B_j<=j+E/log2+2log2^+(1/E)+6 almost surely. Cell endpoint derivatives are bounded once its width<=U*min(1,E)/4.',second_moment_proof='E[E²]=2 and E[(log^+(1/E))²]<=integral_0^1 log²x dx=2. Thus E[K(E)²]<=30/(log2)²+108 and E[B_j²]<=2j²+2E[K²].',stopped_dependence_proof='At attempt j, at most n_j<=c0+c1j reciprocal marks are retained. Minkowski bounds their total acquisition L2 norm by n_j(j+sqrt(EK²)). Cauchy-Schwarz against1{J>=j}, together with the actual426 exponential stopping tail, gives the displayed convergent geometric-polynomial series. No independence between stopping and refinement cost is used.',hostile='E[1/E]=infinity. Multiplying cost by the inverse magnitude would wrongly destroy finite logarithmic acquisition moments; the actual derivative demands logarithmic precision, not expected output magnitude.',remaining='This controls the reciprocal-exponential source-bit port and its stopped dependence. Gamma-CDF rational arithmetic, transcendental evaluation bit complexity, Beta/log/power composition, native unbounded runtime and physical recorder clock remain separate.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
