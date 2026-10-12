"""Scale-normalized radial CIR excursion height intensity and angular mark moment."""
from common_v1 import *
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','shapes','rate','height','local_time','mark_powers','terms'} or d['schema']!='Theory384CIRExcursion-v1':raise ValueError('schema')
 aa=list(map(rational,d['shapes']));A=sum(aa);b=rational(d['rate']);h=rational(d['height']);ell=rational(d['local_time']);N=integer(d['terms'],16,512)
 if not 2<=len(aa)<=8 or not all(a>0 for a in aa) or not 0<A<1 or not 0<b<=4 or not 0<h<=4 or not 0<=ell<=16:raise ValueError('accessible radial zero regime')
 pp=d['mark_powers']
 if not isinstance(pp,list) or len(pp)!=len(aa):raise ValueError('mark powers')
 pp=[integer(k,0,8) for k in pp];terms=[];t=R(1)
 for n in range(N):
  terms.append(t/ri(n+1-A));t*=ri(b*h)/ri(n+1)
 if b*h>=N+1:raise ValueError('series ratio')
 tail=t/ri(N+1-A)/(1-ri(b*h)/ri(N+1));scale=ri(h)**ri(1-A)*(sum(terms)+R(0,tail.upper()))
 moment=Q(1);k=sum(pp)
 for a,j in zip(aa,pp):
  for z in range(j):moment*=a+z
 for z in range(k):moment/=A+z
 intensity=1/scale
 return dict(status='checked-scale-normalized-marked-height-intensity',scale=enc(scale),excursion_height_intensity=enc(intensity),local_time_count_mean=enc(ri(ell)*intensity),dirichlet_mark_moment=str(moment),marked_intensity=enc(ri(moment)*intensity),local_time_normalization='n(T_h<zeta)=1/s(h), s(0)=0, sprime=x^-A exp(bx)',mark='P at first radial hitting h in each height-h excursion; law Dirichlet(alpha)',radius_duration_retained=True,independent_successive_zero_times=False,fraction_markov_claim=False)
if __name__=='__main__':cli(run)
