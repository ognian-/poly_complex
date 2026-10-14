"""Rational Gaussian brackets for the actual retained initialized streams."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json
D=Path(__file__).resolve().parent
def atan_bounds(x,N):
 s=sum(((-1)**k*x**(2*k+1)/Q(2*k+1) for k in range(N+1)),Q(0));t=(-1)**(N+1)*x**(2*N+3)/Q(2*N+3)
 return min(s,s+t),max(s,s+t)
a,b=atan_bounds(Q(1,5),60);c,d=atan_bounds(Q(1,239),60);plo,phi=16*a-4*d,16*b-4*c
def sqrt_bounds(x,bits=170):
 lo=Q(0);hi=max(Q(1),x)
 for _ in range(bits):
  m=(lo+hi)/2
  if m*m<x:lo=m
  else:hi=m
 return lo,hi
cl=1/sqrt_bounds(2*phi)[1];ch=1/sqrt_bounds(2*plo)[0]
def Phi(x,N=160):
 if x<0:
  lo,hi=Phi(-x,N);return 1-hi,1-lo
 poly=sum((Q((-1)**k)*x**(2*k+1)/Q(2**k*factorial(k)*(2*k+1)) for k in range(N+1)),Q(0))
 term=Q((-1)**(N+1))*x**(2*N+3)/Q(2**(N+1)*factorial(N+1)*(2*N+3))
 low,high=min(poly,poly+term),max(poly,poly+term)
 return Q(1,2)+cl*low,Q(1,2)+ch*high
def inverse(p,tol=Q(1,10**6)):
 lo,hi=Q(-8),Q(8);calls=0
 assert Phi(lo)[1]<p<Phi(hi)[0]
 while hi-lo>tol:
  m=(lo+hi)/2;l,h=Phi(m);calls+=1
  if h<p:lo=m
  elif l>p:hi=m
  else:raise ValueError('CDF series precision exhausted')
 return lo,hi,calls
rows=[]
for depth,k in [(8,17),(8,222),(8,4000),(8,6400),(9,9123)]:
 n=3**depth;assert 0<k<n-1
 l,_,c1=inverse(Q(k,n));_,h,c2=inverse(Q(k+1,n))
 rows.append({'ternary_depth':depth,'prefix_integer':k,'uniform_interval':[str(Q(k,n)),str(Q(k+1,n))],'normal_bracket':[str(l),str(h)],'bracket_width':str(h-l),'rational_Phi_calls':c1+c2,'retained_prefix_and_unused_tail':True})
out={'schema':'Theory409InitializedRationalGaussianBrackets-v1','automatic_promotions':0,'actual_initialization':'Use the actual20/81 event U1<=4/9,U3>4/9; retain its4x5 prefix label, U2, and both unused tails. The407 Cantor-pair/axis address map supplies each disjoint ternary stream.','changed_checks':rows,'construction':'Machin pi enclosure uses16atan(1/5)-4atan(1/239) and rational alternating remainders. Rational square-root bisection encloses1/sqrt(2pi). Integrating the exponential series throughN160 gives rationalPhi enclosures for|x|<=8; after that index the alternating terms decrease. Monotonic bisection encloses the inverse at both ends of a supplied ternary cylinder.','source_probability_guard':'At depthm, prefixes0 and3^m-1 are unresolved extreme-tail cylinders, with total probability2/3^m. ForM requested disjoint normal streams the union bound is2M/3^m. They are retained/censored, not silently resampled or discarded.','bridge_error_transport':'If every selected Gaussian coefficient is approximated withineta, dyadic Brownian recursion gives grid error<=3eta per axis, hence radial error<8eta. Add the408 unresolved bridge tube error delta: total radial error<=delta+8eta. On the same stopped horizon withZ>=a>delta+8eta, the physical clock error<=8T(delta+8eta)/(a-delta-8eta)^3. The upper stopping threshold remains censored if not hit.','finite_native_status':'Every displayed arithmetic certificate is rational and finite; the actual seven-rule recorder has not compiled the variable-loop Phi/quantile constructor. This is a separately executable arithmetic construction, not native sampling or exact Gaussian inversion.','hostile_controls':[{'prefix':0,'status':'retain unresolved negative tail; no finite exact normal endpoint'},{'prefix':'3^m-1','status':'retain unresolved positive tail'},{'change':'reuse one axis stream','status':'reject covariance independence'},{'change':'sample an independent clock after path sampling','status':'reject actual same-path physical clock'}],'guards':['No finite cylinder gives an exact Gaussian value or exact Brownian path.','Actual initialized labels, all untouched tails and extreme-tail statuses survive.','No force/pressure solution or original EML instruction compilation follows.'],'native_composable':False}
(D/'cir-quantile-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS5 changed rational normal brackets with initialized-tail guards')
