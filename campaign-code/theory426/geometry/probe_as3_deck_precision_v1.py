from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();precision=98;N=precision+1
while N-floor(log(14+8*N,3))<precision:N+=1
B=14+8*(N-1);top=2*B+80;Z=Zmod(3**N);L=LaurentSeriesRing(Z,'t',default_prec=3*B+120);t=L.gen();w=t**4
for _ in range(ceil(log(3*B+120,2))+2):w=(w-(w-w**3-t**4+t**2*w**2)/(1-3*w*w+2*t*t*w)).add_bigoh(3*B+120)
y=t/w;v=L(1)/w;om=-w/(1-3*w*w+2*t*t*w);fs=[om,y*om,v*om,y*y*om,y*v*om,y*y*v*om];K=LaurentPolynomialRing(Z,'t');tt=K.gen()
def red(f):return K({k:f[k]for k in range(int(f.valuation()),top)if f[k]})
def trunc(z):return K({k:v for k,v in z.dict().items()if -3*B<k<top})
yy,vv=red(y),red(v);p=vv+1;target=trunc(vv**3-vv)
def invden(z):
 a=trunc(3*z*z);term=K(1);ans=term
 for j in range(1,N):term=trunc(term*a);ans+=term
 return trunc(ans)
for k in range(int(ceil(log(N,2)))+1):p=trunc(p+trunc(trunc(p**3-p-target)*invden(p)))
assert all(trunc(p**3-p-target)[k]==0 for k in range(-B,20))
omega=-trunc(yy.derivative()*invden(p));forms=[omega,trunc(yy*omega),trunc(p*omega),trunc(yy*yy*omega),trunc(yy*p*omega),trunc(yy*yy*p*omega)]
Q=matrix(QQ,json.load(open('campaign-code/theory417/integral/as3-polar-basis-v1.json'))['cup']);cup=matrix(QQ,6)
for i in range(6):
 for j,F in enumerate(forms):
  val=QQ(0)
  for k,c in F.dict().items():
   n=-1-k
   if n!=0 and n-1>=fs[i].valuation()and n-1<fs[i].precision_absolute():val+=ZZ(c)*QQ(ZZ(fs[i][n-1]))/n
  cup[i,j]=val
T=(Q.inverse()*cup).change_ring(Zmod(3**precision));QQp=Q.change_ring(T.base_ring());Fs=matrix(T.base_ring(),json.load(open(D/'as3-precision98-output-v1.json'))['F']);assert T**3==1 and T*T+T+1==0 and T.T*QQp*T==QQp and T*Fs==Fs*T
old=matrix(Zmod(9),json.load(open('campaign-code/theory419/integral-history/as3-deck-v1.json'))['rows'][-1]['deck_mod9']);assert T.change_ring(Zmod(9))==old
out=dict(schema='Theory426AS3DeckPrecision98-v1',status='PASS',precision=precision,working_precision=N,T=[list(map(str,row))for row in T],pole_bound=B,Laurent_top=top,tail_proof='Actual special-fiber translation Hensel-lifts with fixed y; coefficient3^k pulledback forms pole<=14+8k. Primitive residues lose<=floorlog3(14+8k); chosenN bounds all omitted coefficients. Windows exceed2B+80 with input3B+120.',guard='Actual special-fiber crystalline deck, not a characteristic-zero proper automorphism. All98-digit matrices checked cyclotomic norm, order3, cup preservation and F commutation.',seconds=time.time()-start,root_adjudicated=False,automatic_promotions=0)
(D/'as3-deck98-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS AS3 deck98',time.time()-start)
