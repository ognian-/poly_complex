"""Effective incomplete-Gamma selection at a=1,2, with score and oldTVbudget."""
from density_inversion_v1 import evaluate,R,C,QQ
from pathlib import Path
import json
D=Path(__file__).resolve().parent;rows=[]
for u,x,a in[(10,QQ(1),1),(12,QQ(3)/2,2)]:
 req={'schema':'Theory410OriginalDensityRequest-v1','receiver':'original-k1-r2-clock','u':str(u),'x':str(x),'derivative':0,'absolute_error':'1/100000'}
 f=evaluate(req);req1=dict(req,derivative=1);fp=evaluate(req1)
 f0=R(f['value_ball']);f1=R(fp['value_ball']);assert f0.lower()>0
 # Genuine L(1), derivative evaluated from the same analytic originalPsi.
 z=R(QQ(3)/4).sqrt();psi=z.log()+R.euler_constant()-z.cos()*z.Ci()-z.sin()*(z.Si()-R.pi()/2)
 psip=(z.sin()*z.Ci()-z.cos()*(z.Si()-R.pi()/2))*z/2
 L=(-u*psi).exp();Lp=-u*psip*L
 Z=1-L if a==1 else 1-L+Lp
 w=1-(-R(x)).exp() if a==1 else 1-(1+x)*(-R(x)).exp()
 wp=(-R(x)).exp() if a==1 else R(x)*(-R(x)).exp()
 assert Z.lower()>0 and w.lower()>0
 density=w*f0/Z;derivative=(wp*f0+w*f1)/Z;score=wp/w+f1/f0
 # Completed365 TV theorem applied with new effective normalization.
 p=QQ(1)/4;m=QQ(u)/2;ca=R(m)**m*(-R(m)).exp()/R(m).gamma()
 B=ca*m/p*R(p).gamma()*R(1-p).gamma()*R(1-2*p).gamma()*R(1+2*p).gamma();ratio=R(m/(m+p));N=1
 while (2*B*ratio**(N-1)/Z).upper()>QQ(1)/10000:N+=1
 rows.append({'u':u,'x':str(x),'selection_a':a,'normalization_ball':str(Z),'density_ball':str(density),'density_derivative_ball':str(derivative),'score_ball':str(score),'original_density_certificate':f,'original_derivative_certificate':fp,'completed365_selected_TV_application':{'target':'1/10000','GEM_terms':N,'bound':str(2*B*ratio**(N-1)/Z),'new_credit':'effective normalization/termselection only; inherited365TVtheorem not reproved'}})
out={'schema':'Theory410EffectiveSelectedDensity-v1','automatic_promotions':0,'rows':rows,'formula':'For integera=1,2, Z_a=1-sum_(j=0)^(a-1)(-1)^j L^(j)(1)/j!, and p=w_a f/Z_a, score=w_aprime/w_a+fprime/f. Actualoriginalclock, notsurrogateGamma.','guards':['Actualeffectivevalues foru10,a1,x1 andu12,a2,x3/2; arbitrarya numericalnormalization remains.','Scores are certifiedonlywhere thecomputedpositive densitylowerbound holds.','Completed365 all-a>0TV/channeltheorem isinput; no newgeneralTVclaim.','No nativeinverseCDF,physicalforceclock,or finiteFoxHrepresentation follows.'],'native_composable':False}
(D/'selected-density-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS2actualselecteddensity/score/normalization and inheritedTVeffectivebudgets')
