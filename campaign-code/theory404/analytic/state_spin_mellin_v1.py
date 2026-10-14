from sage.all import QQ,RealIntervalField,matrix,vector,factorial,QuadraticField
from pathlib import Path
import importlib.util,json
D=Path(__file__).parent;R=RealIntervalField(180)
# Original81-state source: the source Doob state cannot replace its stationary trace.
p=Path('campaign-code/theory403/root-cantor/integer_filter_v1.py');sp=importlib.util.spec_from_file_location('fl',p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);A,q,h=m.transition();P=matrix(QQ,A)/q
# Use the exact rational killed-kernel reference ratio9:10 as a changed original81state.
w=vector(QQ,[9 if i<40 else 10 for i in range(81)]);w/=sum(w);defect=P*w-w;assert defect!=0
state=dict(actual_original_transition_denominator=q,changed_faithful_reference=list(map(str,w)),stationarity_defect=list(map(str,defect)),nonzero_coordinates=sum(x!=0 for x in defect),L1_defect=str(sum(abs(x)for x in defect)),ancillary_guard='Tensoring a faithfulancilla state preserves the marginal defect; a statepreservingretraction tooriginal81cannot make this reference stationarywithout changing generator orstate.')
K=QuadraticField(1609,'r');rr=K.gen();lam=(67+rr)/150;other=(67-rr)/150
Qkill=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]])
hh=(Qkill-other*matrix.identity(K,2))*vector(K,[1,1])/(lam-other)
wD=vector(K,[9*hh[0]**2 if i<40 else 10*hh[1]**2 for i in range(81)]);wD/=sum(wD)
defD=P.change_ring(K)*wD-wD;assert defD!=0
state['actual_Doob_state_lift']={'partition_sizes':[40,41],'unnormalized_group_densities':[str(9*hh[0]**2),str(10*hh[1]**2)],'nonzero_defect_coordinates':sum(x!=0 for x in defD),'defect_in_Qsqrt1609':list(map(str,defD)),'guard':'This is an explicitly supplied groupwise lift of actual2stateDoobdensity, not a canonical81stateidentification.'}
# Four actual spin structures of standard Heisenberg lattice, pullback bydelta_d.
spin=[]
for d in [2,3,4]:
 for s in [0,1]:
  for t in [0,1]:
   target=(d*s%2,d*t%2);toral_floor=QQ(target[0]**2+target[1]**2)/4
   spin.append(dict(d=d,degree=d**4,base_spin=[s,t],pullback_spin=list(target),lowest_zero_charge_momentum_square=str(toral_floor),trivialized=target==(0,0),horizontal_clock=d*d,central_clock=d**4))
# New explicit remainder (theleadingcoefficientitself wasalreadyTheory400).
rem=[];alpha=QQ(5)/2;b=QQ(3)/4
for ss in [QQ(1)/100,QQ(1)/10000,QQ(1)/10**8]:
 u=(R(b)*ss).sqrt();Jerr=u*R(1+1/u**2).log()/2+u.arctan();leading=alpha*R.pi()*u;err=2*alpha*u*Jerr
 assert err.upper()<leading.lower()
 rem.append(dict(s=str(ss),negative_log_L_interval=[str((leading-err).lower()),str(leading.upper())],absolute_error_upper=str(err.upper()),leading_sqrt_term=[str(leading.lower()),str(leading.upper())]))
out=dict(schema='Theory404StateSpinAndOriginalMellinGuards-v1',automatic_promotions=0,original_state_test=state,spin_cover_tests=spin,
 spin_proof='The standardHeisenberglattice has[a,b]=c. EveryZ2spincharacter is trivialonc andspecifiedbys,t ona,b. Pullbackbydelta_d sends(s,t)→(ds,dt)mod2. Thus actualoddD3 preservesallfour, whileevenD2 killsbothsigns. Zerocharge hasmomenta(p+s/2,q+t/2), and thegeometricDirac shift remains-1/4 onthe pulledbackmetric. Sameunscaledmetric hasseparate horizontal d² andcentral d4heatclocks.',
 original_mellin_new_bounds=rem,
 original_transform_derivation='Fororiginalk1,r2law, u=sqrt(bs), J(u)=integral_0^infinity exp(-ut)/(1+t²)dt and -logL=2alpha integral_0^u J(v)dv by positiveFubini. Splittingat1/u gives0<=pi/2-J(u)<=u/2 log(1+u^-2)+arctan(u). Thisupperbound is increasing, so integrationgives the displayed2alpha u timesbound error. Hence explicit O(slog(1/s)) error aroundthe alreadyknown alpha*pi*sqrt(bs).',
 two_parameter_identification='For fixedk1,r2, lim_s→infinity[-logL(s)]/log(s)=alpha, while lim_s→0[-logL(s)]/sqrt(s)=alpha*pi*sqrt(b). These twoobservablelimits identifyalphaandb separately. Thelarge-s constant isalpha(logb+2EulerGamma). This doesnot certify recoveryfrom finitelymanynoisyobservations.',
 guards=['FulloriginalRKHS/Fisherpullback or allk,r,alpha branchclassification remains.','Theoriginalfirstmoment diverges andneitherthis asymptoticremainder nor identifying two parameters yields awhole-lawFoxH gamma-product.','Fullcoverheat mustinclude allspinsectors/centralmultiplicities; a subspacepullback isnotisospectrality.'],native_ports=0)
(D/'state-spin-mellin-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS original81reference defect,12spinpullbacks and3neworiginaltransformremainderbounds')
