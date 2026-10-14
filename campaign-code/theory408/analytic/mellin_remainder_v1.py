"""Effective log-analytic coefficients on actual original clock; 365 pole theorem is input."""
from sage.all import QQ,RealBallField,ComplexBallField,PowerSeriesRing,factorial
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent;B=RealBallField(200);C=ComplexBallField(200);ii=C.gen(0);c=B(3).sqrt()/2
rows=[]
for u in [QQ(5),QQ(7)/3]:
 for N in [2,4,6]:
  P=PowerSeriesRing(C,'y',default_prec=2*N+1);y=P.gen();b=C(c)*y
  Fplus=sum((-ii*b)**k/(k*factorial(k))for k in range(1,2*N+1))
  Fminus=sum((ii*b)**k/(k*factorial(k))for k in range(1,2*N+1))
  S=-(ii*b).exp()*Fplus-(-ii*b).exp()*Fminus
  A=C(B.euler_constant()+c.log())*(1-b.cos())+C.pi()/2*b.sin()+S/2
  H=(1-b.cos())/2;E=(-u*A).exp()
  co=[]
  for j in range(N+1):
   Qj=E*(-u*H)**j/factorial(j)
   for k in range(2*N+1):
    z=Qj[k]
    if not z.is_zero():
     assert z.imag().contains_zero()
     co.append((k,j,z.real()))
  # Radius in y is1/2; evaluate y<=1/4.
  rad=B(QQ(1)/2);br=c*rad
  MA=abs(B.euler_constant()+c.log())*(br.cosh()-1)+B.pi()/2*br.sinh()+br.exp()*(br.exp()-1)
  MH=(br.cosh()-1)/2;ME=(u*MA).exp();tests=[]
  for s in [QQ(1)/100,QQ(1)/10000]:
   ys=B(s).sqrt();ell=B(s).log();poly=sum(z*ys**k*ell**j for k,j,z in co)
   analytic=ME*(ys/rad)**(2*N+1)/(1-ys/rad)*sum((u*MH*abs(ell))**j/factorial(j)for j in range(N+1))
   exponent=u*B(QQ(3)/16)*B(s)*abs(ell)
   logtail=(u*B(QQ(3)/16)/B(1).exp()).exp()*exponent**(N+1)/factorial(N+1)
   # E(s)=exp(-u*A(sqrt s)) may exceed1 because A need not positive;
   # the conservative factor ME bounds it in the discarded exponential tail.
   error=analytic+ME*logtail
   z=c*ys
   Psi=z.log()+B.euler_constant()-z.cos()*z.Ci()-z.sin()*(z.Si()-B.pi()/2)
   actual=(-u*Psi).exp()
   assert abs(actual-poly).upper()<=error.upper()
   tests.append({'s':str(s),'value':str(actual),'log_polynomial':str(poly),'absolute_error_bound':str(error.upper()),'direct_special_function_difference':str(abs(actual-poly))})
  rows.append({'u':str(u),'N':N,'coefficients':[{'sqrt_s_degree':k,'log_s_degree':j,'coefficient_ball':str(z)}for k,j,z in co],'tests':tests,'A_disk_bound':str(MA.upper()),'H_disk_bound':str(MH.upper())})
proof=Path('campaign-code/theory365/clock-object/finite-foxh-pole-obstruction-proof-v1.md')
out={'schema':'Theory408OriginalClockEffectiveLogRemainder-v1','automatic_promotions':0,'historical_completed_input':{'path':str(proof),'sha256':hashlib.sha256(proof.read_bytes()).hexdigest()},'checks':rows,
'new_result':'A supplied-order coefficient construction and explicit complex-disk Cauchy plus logarithmic-exponential remainder bound for L_u(s), tested at6 changed(u,N) pairs and12 positive s values. This operationalizes the historical all-order expansion; the pole exclusion is an input, not a new theorem.',
'exact_input':'Psi(s)=A(sqrt s)+H(s)log s, H(s)=(1-cos(sqrt(3s)/2))/2. For each j<=N, truncate B_j(y)=exp(-uA(y))(-uH(y²))^j/j! through y-degree2N.',
'remainder':'For R=1/2 and y=sqrt(s)<=R/2: analytic tail <=exp(u MA)*(y/R)^(2N+1)/(1-y/R)*sum_(j<=N)(u MH |log s|)^j/j!. Log-exponential tail <=exp(u MA+3u/(16e))*(3u s |log s|/16)^(N+1)/(N+1)!. MA,MH are explicit disk bounds in the code.',
'preserved_exclusion':'For actual original k1,r2 and incomplete-Gamma-selected laws, the365 exact moment-continuation poles have order n at w=n, excluding finite Gamma quotients and finite sums of ordinary finite-parameter Fox-H under the nonempty common Mellin-strip, scale and real-power/prefactor guards. General positive(k,r), broader multivariate/nonlinear/infinite representations and positive mixtures are separate.',
'guards':['Continuation outside -u/2<Re(w)<1/2 is not a finite moment.','This constructs coefficients and pointwise Laplace remainder certificates; a supplied-complex-w complete Mellin continuation quadrature with both tails is still required.','No native EML/random sampler, density/TV/score or finite atom-law equality follows from the local expansion.'],'native_composable':False}
(D/'mellin-remainder-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS6 effective original-clock log expansions and12 certified remainder controls')
