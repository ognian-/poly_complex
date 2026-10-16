"""Global four-parameter Gamma-Thorin separator from cusp and exact asymptotic moments."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=RealBallField(240);data=json.load(open(D/'selected-moments-probe-v1.json'));rows=[]
def rat2(k):return R(5*k).gamma()*R(k).gamma()/R(3*k).gamma()**2
def rat3(k):return R(7*k).gamma()*R(k).gamma()**2/R(3*k).gamma()**3
for row in data['rows']:
 alpha=QQ(row['alpha']);m=list(map(QQ,row['moments']));target2=m[2]*m[0]/m[1]**2;target3=m[3]*m[0]**2/m[1]**3
 lo=QQ(1)/1024;hi=QQ(1)
 assert rat2(lo).upper()<target2
 while rat2(hi).upper()<target2:hi*=2
 assert rat2(hi).lower()>target2
 for _ in range(100):
  mid=(lo+hi)/2;v=rat2(mid)
  if v.upper()<target2:lo=mid
  elif v.lower()>target2:hi=mid
  else:raise AssertionError('certified bisection undecided')
 k=R((lo+hi)/2,(hi-lo)/2);pred=rat3(k);gap=pred-R(target3);assert not gap.contains_zero()
 bp=R(m[0])*R(3*k).gamma()/R(k).gamma()/R(m[1])
 rows.append(dict(alpha=str(alpha),u=str(2*alpha),selection_shape='1',source_b='3/4',forced_alpha_prime=str(m[0]),forced_k_bracket=[str(lo),str(hi)],forced_k_display=str(k),forced_r_display=str(2*k),forced_b_display=str(bp),target_moment_ratio2=str(target2),target_moment_ratio3=str(target3),candidate_ratio3=str(pred),certified_nonzero_gap=str(gap),global_four_parameter_same_law_impossible=True))
proof=['The unselected family is L_(alpha,b,k,r)(s)=exp[-alpha E_(Y~Gamma(k,1))log(1+bs/Y^r)] with allfourparameterspositive.', 'Large-s decay forces alpha_prime=alpha+1 for actuala1selection. Its firstthreeeffectiveThorinmoments are exact formalasymptoticcoefficients retainedinselected-moments-probe-v1.json.', 'The selectedk1r2law has nonzero leading small-s cusp proportional sqrt(s). Every unselectedfamily has leading s^(k/r) ifk<r, s log(1/s) ifk=r, and s ifk>r. Hence equalityforcesr_prime=2k_prime.', 'The scale-free secondmoment ratio isR2(k)=Gamma(5k)Gamma(k)/Gamma(3k)^2. Its logderivative =[f(5k)+f(k)-2f(3k)]/k>0, wheref(x)=x digamma(x) and fsecond(x)=2sum_(n>=1)n/(n+x)^3>0. R2 risesfrom9/5 toinfinity. Therefore there is atmostonepossiblek, bracketedbycertifiedballs.', 'The thirdmoment ratio must then beR3(k)=Gamma(7k)Gamma(k)^2/Gamma(3k)^3. Certifiednonzerogaps rejecttheunique candidate. This excludes allpositivealpha_prime,b_prime,k_prime,r_prime for thethree statedselectedinputs, notmerelythe oldk1r2subfamily.']
(D/'selected-full-family-output-v1.json').write_text(json.dumps(dict(schema='Theory423SelectedFullGammaThorinSeparator-v1',status='PASS-EXACT-ASYMPTOTICS-AND-CERTIFIED-UNIQUE-CANDIDATE-REJECTION',rows=rows,proof=proof,hostile='A finite list ofpositive Hankeldeterminants does not establishGGCmembership or same-law equality; tenmoments and firstfiveHankels remain bounded controls only.',remaining='Other selectionshapes/parameters, global81chart injectivity and densityscore/Fisher/RKHS remain; this result is an obstruction atthreeactuala1selectedinputs, not a universal nonrepresentation theorem.',automatic_promotions=0,root_adjudicated=False,native_composable=False),indent=2)+'\n');print('PASS fullfamilysep',[(r['u'],r['forced_k_display'],r['certified_nonzero_gap'])for r in rows])
