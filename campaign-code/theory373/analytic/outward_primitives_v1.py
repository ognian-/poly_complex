"""Pinned MPFI definitions used as inputs for NEW Theory373 probes.

Run with the installed Sage Python through glibc-local-run. No Gamma oracle,
special-function clock oracle, enormous node word, or native atlas port is used.
"""
import hashlib,json,math,time
from fractions import Fraction
from pathlib import Path
from sage.all import RealIntervalField,QQ
O=Path(__file__).resolve().parent;FIELD=RealIntervalField(160)
def R(*values):
 return FIELD(*(QQ(v.numerator)/v.denominator if isinstance(v,Fraction) else v for v in values))
R.pi=FIELD.pi
counts=dict(simpson_panels=0,integrand_values=0,clock_calls=0,clock_cache_hits=0,atom_log_values=0,gamma_calls=0)
def enc(x):
 if not isinstance(x,str) and hasattr(x,'lower') and hasattr(x,'upper'):
  lo=x.lower().exact_rational();hi=x.upper().exact_rational()
  return dict(lower=str(lo),upper=str(hi),decimal_display=str(x),rigorous_endpoints='exact binary rational MPFI bounds')
 if isinstance(x,dict):return {k:enc(v) for k,v in x.items()}
 if isinstance(x,(list,tuple)):return [enc(v) for v in x]
 if isinstance(x,Fraction):return str(x)
 return x
def widen(v,e):return v+R(-e.upper(),e.upper())
def integrate(f,deriv4,T,tol):
 total=R(0);error=R(0);stack=[(Fraction(0),Fraction(T))];panels=0
 while stack:
  a,b=stack.pop();h=R(b-a);m=(a+b)/2;M=deriv4(R(a),R(b));err=h**5*M/2880
  # Proportional local budgets sum to at most the declared tolerance.
  if err.upper()> (R(tol)*h/R(T)).lower():
   stack.append((m,b));stack.append((a,m));continue
  val=h*(f(R(a))+4*f(R(m))+f(R(b)))/6
  counts['integrand_values']+=3;counts['simpson_panels']+=1;panels+=1;total+=val;error+=err
 assert error.upper()<=R(tol).upper()
 return widen(total,error),dict(panels=panels,certified_total_Simpson_error=error)
def gamma_rational(r,tol=Fraction(1,10**8)):
 r=Fraction(r);assert r>0;counts['gamma_calls']+=1;p,q=r.numerator,r.denominator
 # t=y^q removes the rational-power endpoint singularity.
 P={p-1:1}
 for _ in range(4):
  Q={}
  for d,c in P.items():
   if d:Q[d-1]=Q.get(d-1,0)+d*c
   Q[d+q-1]=Q.get(d+q-1,0)-q*c
  P={d:c for d,c in Q.items() if c}
 T=1
 while True:
  beta=R(q)*R(T)**(q-1)-R(p-1)/T
  if beta.lower()>0:
   tail=R(q)*R(T)**(p-1)*(-R(T)**q).exp()/beta
   if tail.upper()<=R(tol/2).lower():break
  T+=1
 f=lambda y:R(q)*y**(p-1)*(-y**q).exp()
 bound=lambda a,b:R(q)*(-a**q).exp()*sum(R(abs(c))*b**d for d,c in P.items())
 value,receipt=integrate(f,bound,T,tol/2);value+=R(0,tail.upper())
 assert value.lower()>0
 return value,dict(input_r=str(r),substitution='t=y^q',T=T,tail_bound=tail,receipt=receipt,Gamma_oracle_calls=0)
N=2048;H=sum((R(1)/k for k in range(1,N+1)),R(0))
euler=H-R(N).log()-R(1)/(2*N)+R(0,R(1)/(8*N*N))
clock_cache={};clock_receipts=[]
def clock(lam,tol=Fraction(1,10**6)):
 lam=R(lam);key=(lam.lower().exact_rational(),lam.upper().exact_rational())
 if key in clock_cache:counts['clock_cache_hits']+=1;return clock_cache[key]
 counts['clock_calls']+=1
 if lam.upper()==0:clock_cache[key]=R(0);return R(0)
 assert lam.lower()>0;a=3*lam/4;T=16
 while ((-R(T)).exp()/T).upper()>R(tol/4).lower():T+=1
 tail=(-R(T)).exp()/T
 f=lambda t:(-t).exp()*t/(t*t+a)
 def bound(l,h):
  k=(a+l*l).sqrt()
  return (-l).exp()*sum(R(math.comb(4,j)*math.factorial(j))/k**(j+1) for j in range(5))
 J,receipt=integrate(f,bound,T,tol/2)
 value=euler+a.log()/2+J+R(0,tail.upper());assert value.lower()>0
 clock_cache[key]=value
 clock_receipts.append(dict(lambda_input=lam,clock_interval=value,T=T,tail_bound=tail,receipt=receipt))
 return value
