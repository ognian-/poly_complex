"""Certified degree-k original CIR fraction two-time coefficient; not a semigroup."""
from common_v1 import *
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','shape','rate','time','degree','terms'} or d['schema']!='Theory383HigherMemory-v1':raise ValueError('schema')
 A,b,t=map(rational,[d['shape'],d['rate'],d['time']]);k=integer(d['degree'],1,12);N=integer(d['terms'],1,4096)
 if not Q(1,64)<=A<=64 or not Q(1,64)<=b<=64 or not 0<=t<=64:raise ValueError('positive shape/rate and time bounds')
 if t==0:return dict(status='checked',coefficient=['1','1'],degree=k,semigroup_claim=False)
 r=(-ri(b*t)).exp();term=r**k
 for j in range(k):term*=ri((A+j)/(A+k+j))
 total=R(0)
 # ratio r*(k+n)^2/((n+1)*(A+2*k+n)); for k>1 its maximum may exceed r.
 for n in range(N):
  total+=term;term*=r*ri(Q((k+n)**2,1)/((n+1)*(A+2*k+n)))
 # ratio decreases to r when k^2>A+2k; otherwise a conservative max bound.
 # For n>=N, (k+n)^2/((n+1)(A+2k+n)) <= 1 + max(0,k^2-A-2k)/(N+1)^2.
 ratio=r*(1+ri(max(Q(0),Q(k*k)-A-2*k))/R(N+1)**2)
 if ratio.upper()>=1:return dict(status='partial-tail-unresolved',partial_sum=enc(total),next_term=enc(term),degree=k,semigroup_claim=False)
 tail=term/(1-ratio)
 return dict(status='checked',coefficient=enc(R(total.lower(),(total+tail).upper())),tail_upper=enc(tail),degree=k,semigroup_claim=False,formula='(A)_k/(A+k)_k r^k 2F1(k,k;A+2k;r)',boundary='A>0 includes coordinate-derived resets; no fraction at total zero')
if __name__=='__main__':cli(run)
