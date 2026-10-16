from sage.all import *
from pathlib import Path
import json,time,sys
D=Path(__file__).parent;start=time.time();precision=int(sys.argv[1])if len(sys.argv)>1 else 5
if precision not in [5,6,75,98]:raise ValueError('Explicit AS3 receiver, output precision5,6,75,98 only')
N=precision+1
while N-floor(log(4+36*N,3))<precision:N+=1
B=4+36*(N-1);top=2*B+80;Z=Zmod(3**N);L=LaurentSeriesRing(Z,'t',default_prec=3*B+120);t=L.gen();w=t**4
for _ in range(ceil(log(3*B+120,2))+2):w=(w-(w-w**3-t**4+t**2*w**2)/(1-3*w*w+2*t*t*w)).add_bigoh(3*B+120)
y=t/w;v=L(1)/w;om=-w/(1-3*w*w+2*t*t*w);fs=[om,y*om,v*om,y*y*om,y*v*om,y*y*v*om]
K=LaurentPolynomialRing(Z,'t');tt=K.gen()
def red(f):return K({k:f[k] for k in range(int(f.valuation()),top)if f[k]})
def trunc(z):return K({k:v for k,v in z.dict().items()if -3*B<k<top})
yy,vv=red(y),red(v);p=trunc(vv**3);target=trunc(yy**12-yy**6)
def invden(z):
 a=trunc(3*z*z);term=K(1);ans=term
 for j in range(1,N):term=trunc(term*a);ans+=term
 return trunc(ans)
for k in range(int(ceil(log(N,2)))+1):
 e=trunc(p**3-p-target);p=trunc(p+trunc(e*invden(p)));print('Newton',precision,k,time.time()-start,flush=True)
err=trunc(p**3-p-target);assert all(err[k]==0 for k in range(-B,20))
omega=trunc(-3*yy*yy*yy.derivative()*invden(p));forms=[omega,trunc(yy**3*omega),trunc(p*omega),trunc(yy**6*omega),trunc(yy**3*p*omega),trunc(yy**6*p*omega)]
Q=matrix(QQ,json.load(open('campaign-code/theory417/integral/as3-polar-basis-v1.json'))['cup']);cup=matrix(QQ,6)
for i in range(6):
 assert fs[i][-1]==0
 for j,F in enumerate(forms):
  val=QQ(0)
  for k,c in F.dict().items():
   n=-1-k
   if n!=0 and n-1>=fs[i].valuation() and n-1<fs[i].precision_absolute():val+=ZZ(c)*QQ(ZZ(fs[i][n-1]))/n
  cup[i,j]=val
M=(Q.inverse()*cup).change_ring(Zmod(3**precision));QQp=Q.change_ring(M.base_ring());V=QQp.inverse()*M.T*QQp
assert M.T*QQp*M==3*QQp and M*V==V*M==3*identity_matrix(M.base_ring(),6)
old=matrix(Zmod(9),json.load(open('campaign-code/theory418/integral/as3-mod9-fv-v1.json'))['Fmod9']);assert M.change_ring(Zmod(9))==old
out=dict(schema='Theory426AS3SourceFVPrecision-v1',status='PASS',precision=precision,working_precision=N,Laurent_top=top,pole_bound=B,F=[list(map(str,row))for row in M],V=[list(map(str,row))for row in V],cup=[list(map(str,row))for row in Q],tail_proof='Inherited actual global dagger lift bounds coefficient3^k pole by4+36k. Integration loses at mostfloor(log3(4+36k)); choose N so N-floor(log3(4+36N))>=requested precision, and the function is nondecreasing thereafter. Inputs retained beyond3B+120, intermediate window2B+80, final residue uses exponents throughB+5.',guard='Actual ordered417 AS3 six-form basis, not target-side substitute. Output still below75/98 unless explicitly computed. No normal-coefficient selection, polarized/filtered target map or original95 adapter inferred.',seconds=time.time()-start,automatic_promotions=0,root_adjudicated=False)
(D/f'as3-precision{precision}-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',precision,time.time()-start,flush=True)
