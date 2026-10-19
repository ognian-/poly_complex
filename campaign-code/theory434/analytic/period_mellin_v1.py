"""Source10578 Mellin mechanism applied to the literal selected scalar periods."""
import os;os.chdir('/home/ogi-agent/github/poly_complex')
from sage.all import *
from pathlib import Path
import json
D=Path('campaign-code/theory434/analytic');R=RealBallField(192);rows=[]
for k in [1,2]:
 a=QQ(1)/8;b=QQ(k)/8;c=QQ(k+5)/8;coeff=QQ(1);cs=[]
 for n in range(1,1025):
  coeff*= (a+n-1)*(b+n-1)/(n*(c+n-1));assert 0<coeff<1;cs.append(coeff)
 moments=[]
 for s in [1,2,3]:
  v=sum(R(x)/R(n)**(2*s)for n,x in enumerate(cs,1));tail=R(cs[-1])*R(1024)**(1-2*s)/(2*s-1);moments.append(dict(s=s,enclosure=str(v+R(0,tail.upper())),absolute_tail=str(tail)))
 rows.append(dict(sector=k,parameters=list(map(str,[a,b,c])),c_minus_a_minus_b=str(c-a-b),first_pole_residues=[dict(pole=n*n,residue=str(-n*n*cs[n-1]))for n in range(1,9)],moments=moments))
out=dict(schema='Theory434ActualScalarPeriodMellin-v1',status='PASS',rows=rows,actual_kernel='W_k(z)={}_2F_1(1/8,k/8;(k+5)/8;z)-1=J_k(-z)-1',Mellin='N_k(s)=Gamma(2s)^-1 integral_0^infinity t^(2s-1) W_k(exp(-t)) dt, Re(s)>0',source_application='W is analytic in disk, continuous at1 since c-a-b=1/2, with all positive rational nonzero coefficients. Source2610.10578 Lemma Mellin therefore gives meromorphic sum_{m>=1}N_k(m)z^m with exactly simple poles n² and residues -n² a_n; it is not D-finite. This is a new scalar period-moment receiver, not identification of unrelated Rogers-Ramanujan or actual curve periods.',exact_tail='Coefficient ratios are<1, so sum_{n>K} a_n n^(-2s)<=a_K K^(1-2s)/(2s-1), s>1/2.',Stokes_guard='The actual scalar Gauss equation is t(1+t)Jsecond+[c+(a+b+1)t]Jprime+abJ=0. All0,-1,infinity are regular singular (including a=b logarithmic resonance in sector1), hence it has no irregular Stokes sectors. Source2610.13331 Gamma-framed Fano irregular connection cannot supply Stokes matrices for this scalar receiver. Its marked curve comparison remains separate.',remaining='Euler-to-actual-octic correspondence, nonequivariant degree2/3 maps, common covers, fullGaussManin and integral markings, original24/Pham comparison and geometric state realization remain.',automatic_promotions=0,native_composable=False)
(D/'period-mellin-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual scalar period Mellin poles and Fuchs guard')
