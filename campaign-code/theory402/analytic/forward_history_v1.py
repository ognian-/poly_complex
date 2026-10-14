"""Forward original-density event observation and retained weighted extraction."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import importlib.util,json
D=Path(__file__).parent
p=Path('campaign-code/theory402/integral-history/binary_tape_machine_v1.py');sp=importlib.util.spec_from_file_location('t402_binary',p);machine=importlib.util.module_from_spec(sp);sp.loader.exec_module(machine)
src=Path('campaign-code/theory401/analytic/native_arithmetic_v1.py').read_text();ns={'__file__':str(D/'forward_history_v1.py')};exec(src[:src.index('rows=[];allnodes=[]')],ns)
Tape=ns['Tape']
def forward_event(t1,t3):
 if not isinstance(t1,F)or not isinstance(t3,F)or not 0<t1<1 or not 0<t3<1:raise ValueError('interior exact sourcecoordinates')
 T=Tape();x=T.rat(t1);powers={1:x}
 for j in range(2,6):powers[j]=T.rmul(powers[j-1],x)
 a=T.rmul(T.rat(6),powers[5]);b=T.rmul(T.rat(-15),powers[4]);c=T.rmul(T.rat(10),powers[3]);y=T.radd(T.radd(a,b),c)
 vals,receipt=machine.execute_tape(T.nodes);Y=F(vals[y[0]],vals[y[1]]);assert Y==6*t1**5-15*t1**4+10*t1**3
 first=int(9*Y);third=int(9*t3);event=first<4 and third>=4
 # The first nine-cell digit of eachforwarduniform is retained alongside its tail.
 tails=[9*Y-first,9*t3-third];assert 0<=min(tails)and max(tails)<1
 return {'source_coordinates':[str(t1),str(t3)],'forward_uniform':str(Y),'retained_nine_cell_prefixes':[first,third],
  'retained_uniform_tails':list(map(str,tails)),'event':event,'binary_tape':receipt,'nodes':T.nodes,
  'event_integer_comparison':'9*num(F)-4*den(F)<=0 and9*num(t3)-4*den(t3)>0; boundaries are null under source law'}
rows=[forward_event(F(2,5),F(7,9)),forward_event(F(1,2),F(7,9)),forward_event(F(47,100),F(8,9)),forward_event(F(3,5),F(1,3))]
# Changed source law: exact weightedBernoulli4/9, retained rejected pairs.
q=F(4,9);hist=[]
for cap in [2,4,6]:
 accept={0:F(0),1:F(0)};fail=F(0)
 for bits in product([0,1],repeat=2*cap):
  mass=F(1)
  for b in bits:mass*=q if b else 1-q
  found=False
  for j in range(cap):
   a,b=bits[2*j:2*j+2]
   if a!=b:accept[a]+=mass;found=True;break
  if not found:fail+=mass
 assert accept[0]==accept[1] and fail==F(41,81)**cap and sum(accept.values())+fail==1
 hist.append({'pair_cap':cap,'accepted_bit_masses':list(map(str,accept.values())),'failure_mass':str(fail),'rejected_pairs_retained':True})
# Actual jointsource correction: no independent labels can remove this correlation.
tilt={bits:(q if bits[0]else 1-q)*(q if bits[1]else 1-q)*(1+F(1,2)*(1 if bits[0]==bits[1]else-1)) for bits in product([0,1],repeat=2)}
Z=sum(tilt.values());tilt={k:v/Z for k,v in tilt.items()};p1=sum(v for k,v in tilt.items()if k[0]);p2=sum(v for k,v in tilt.items()if k[1]);defect=tilt[(1,1)]-p1*p2;assert defect!=0
# Feed changed original-law primitives through peer's actual bit-level interpreter.
primitive=[]
for x in [F(17,81),F(101,243)]:
 lo,hi,nodes,meta=ns['logpair'](x,terms=19);values,receipt=machine.execute_tape(nodes);assert all(str(v)==n['value']for v,n in zip(values,nodes))
 roots,steps=machine.fifth_root_tape(x,53);primitive.append({'source_midpoint':str(x),'log_interval':[str(lo),str(hi)],'tape':receipt,'fifth_root_interval':roots,'root_comparisons':len(steps)})
out={'schema':'Theory402ForwardDensityRetainedHistory-v1','actual_density':'30t1^2(1-t1)^2 *6t2(1-t2),t3uniform, onunitcube; source399 pinned productcoordinates',
 'forward_map':['6t1^5-15t1^4+10t1^3','3t2^2-2t2^3','t3'],'event_probability':'20/81',
 'new_observer_result':'Given originalsourcecoordinates, the corrected event is decided by polynomial signs; no inversequintic is required for this forwardobservation. Pullbacksampling fromauniformtarget stillrequires theinversebranch.',
 'exact_stream_semantics':'Retain firsttwo ternarydigits ofU1=F(t1) andU3=t3. Event uses cells0..3 inU1 and4..8 inU3. Their remaining tails andU2 are independent uniforms, independent ofthe eventprefix under theactualproductdensity. Disjoint digitaddress subsequences give the requestedfinite productstreams.',
 'changed_forward_machine_runs':rows,'weighted_fair_extraction':hist,'correlated_tilt_hostile':{'normalizer':str(Z),'joint_minus_product':str(defect)},'changed_original_law_primitives_lowered':primitive,
 'authority':'Exact originaldensity forwardobservation and productdigit law; separately callable declaredbinarytape implementation. No originalseven-rule nativeadmission, physicalforce or unchangedclock follows.',
 'automatic_promotions':0,'native_ports':0}
(D/'forward-history-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('originalforwardobservers',len(rows),'changedlawbitprimitives',len(primitive),'weightedextractioncaps',len(hist))
