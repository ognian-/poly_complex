from fractions import Fraction as Q
from pathlib import Path
import json
D=Path(__file__).parent;rows=[]
for b in [1,2,4,8,12]:
 n=2**b
 for p in [1,2,3]:
  # Integral overeachuniformcell of(x-k/n)^p; exact rational sum.
  cost=n*Q(1,(p+1)*n**(p+1));assert cost==Q(1,(p+1)*n**p)
  rows.append({'bits':b,'p':p,'p_power_cost':str(cost),'atomless_target_TV':1})
out={'schema':'Theory413FiniteDigitalOriginalLawGuard-v1','status':'PASS','automatic_promotions':0,'canonical_blind_question':'t413-blind-digital-atomicity-continuous-law-guard','all_finite_stopping_theorem':'Any a.s.finitehalting finitealphabet numericaloutputhascountablesupport, henceTV1 against everyatomlesstarget, evenwithunboundedvariableprecision/stoppingtime.','changed_uniform_tail_checks':rows,'continuous_random_operand':'Infiniteindependentfairbitstream, equivalently independentcontinuousconditionaltailV inU=(K+V)/2^b. Neitheris suppliedbythe deterministicfinite recorder.','original_GEM':'CompletedoriginalcontinuousGEMTVresult remainsinput; thislaw/topologyobstruction applies onlytodecodedfinite/countabledigitalpointlaws.','original_fractional_cost':'If E[X^q]<=M_q and0<p<q, thecouplingXhat=delta floor(min(X,R)/delta) hasE|X-Xhat|^p<=delta^p+M_q R^(p-q). Forp<1 thisispowertransportcost, not standardWassersteinmetric.','remaining':'Actual originalprobabilitysource andretainedtail coupling into literalfiniteinstructions, ordeclarelazyrealstreamsemantics withoriginalevent/physicalclockmaps. Exactcontinuouslaw requiresgenuine non-atomicrandomness; finite arithmetic aloneis insufficient.'}
(D/'digital-topology-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS15rationalprefixcosts; allfinitehaltingatomicityguard retained')
