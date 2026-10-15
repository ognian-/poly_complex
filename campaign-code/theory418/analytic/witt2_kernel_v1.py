from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;P=PolynomialRing(GF(3),names=('t','e'));t,e=P.gens();Q=PolynomialRing(GF(3),names=('t','d'));tt,d=Q.gens()
def trunc(f,n):return sum(c*t**ex[0]*e**ex[1]for ex,c in P(f).dict().items()if ex[1]<n)
def truncb(f):return sum(c*tt**ex[0]*d**ex[1]for ex,c in Q(f).dict().items()if ex[1]<27)
def add(a,b):return(trunc(a[0]+b[0],10),trunc(a[1]+b[1]-a[0]**2*b[0]-a[0]*b[0]**2,10))
def mul(a,b):return(trunc(a[0]*b[0],10),trunc(a[0]**3*b[1]+b[0]**3*a[1],10))
def image(a):return tuple(truncb(Q(P(f)(tt,d**3)))for f in a)
def addb(a,b):return(truncb(a[0]+b[0]),truncb(a[1]+b[1]-a[0]**2*b[0]-a[0]*b[0]**2))
def mulb(a,b):return(truncb(a[0]*b[0]),truncb(a[0]**3*b[1]+b[0]**3*a[1]))
# Untruncated t is symbolic; cases contain changed coefficient polynomials.
vals=[(t+e,t*t+e**8),(1+t*e,e**9),(t**4*e**9,t**7*e**9),(e**8+t,e+t**5),(e**9,0),(0,e**9)]
checks=0
for a in vals:
 for b in vals:
  assert image(add(a,b))==addb(image(a),image(b));assert image(mul(a,b))==mulb(image(a),image(b));checks+=2
kernel=[]
for j in range(10):
 for coord in range(2):
  z=[P(0),P(0)];z[coord]=e**j;kernel.append({'e_power':j,'coordinate':coord,'killed':image(z)==(0,0)})
assert sum(z['killed']for z in kernel)==2
# Pure kernel vector additive; V andF restrictions have exact behavior.
x=(t*e**9,t**2*e**9);y=(t**3*e**9,(t+1)*e**9);assert add(x,y)==(x[0]+y[0],x[1]+y[1]);assert trunc(x[0]**3,10)==0
# V is not A-linear under ordinary scalar action: [t]*V(e9)=V(t³e9).
v=(P(0),e**9);lhs=mul((t,P(0)),v);assert lhs==(0,t**3*e**9)and lhs!=(0,t*e**9)
out={'schema':'Theory418ActualWitt2Kernel-v1','status':'PASS','receiver':'W2(F3[t,e]/e10) -> W2(F3[t,d]/d27), t->t,e->d3; t untruncated','checks':checks,'basis_kernel_controls':kernel,'full_degreezero_kernel':'All Witt coordinates belong toI=(e9), so kernel=I x I as sets and additive groups; I²=0 kills all Witt addition corrections.','operations':'R(a0,a1)=a0; F(a0,a1)=a0³ henceFker=0; V(a)=(0,a); Teich[t] V(a)=V(t³a).','hostile_scalar_linearity':'[t]V(e9)=V(t³e9) differs fromV(te9); ordinary coefficient-linearV module presentation rejects.','source_mechanism':'Hesselholt basicWitt formulas and Witt coordinate polynomials, reconstructed for the actual singular quotient','remaining':['fullpositive-length differential and coefficient basicforms','length>=3 and FV R d compatible quotients','PD/Nygaard/solid comparison','separateAS3 integralglobalFrobenius deckmap'],'automatic_promotions':0,'native_composable':False}
(D/'witt2-kernel-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualW2 coefficient kernel and semilinearV hostile')
