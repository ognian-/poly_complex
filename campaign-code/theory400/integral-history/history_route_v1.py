"""Fresh positive-mass original-event cylinder with literal native branch and route."""
from pathlib import Path
from fractions import Fraction as Q
import json,gzip,runpy
D=Path(__file__).parent
# Definitions only; avoid inherited probes/output mutation.
code=Path('campaign-code/theory384/integral-history/source376_validator_v1.py').read_text();V=runpy.run_path('campaign-code/theory384/integral-history/source376_validator_v1.py');M=json.load(open('campaign-code/theory384/integral-history/validator-m1-rule1-input-v1.json'))['machine'];*_,symbols,digits,controls=V['machine'](M);B=2*len(symbols)+1;kap=Q(1,32*len(controls));centres={c:Q(1,8)+2*i*kap for i,c in enumerate(c for c in controls if c!='S:h')}|{'S:h':Q(3,4)};blank=('0','E',0);tail=Q(digits[blank],B-1)
old=json.load(gzip.open('campaign-code/theory388/integral-history/five-fibre-partition-v1.json.gz','rt'));six=json.load(open('campaign-code/theory389/integral-history/cylinder-tube-realization-v1.json'));fibre=int(__import__('os').environ.get('T400_FIBRE','0'));s=old['five_disjoint_cylinders'][fibre]['fine_state'];initial={int(k):v for k,v in s['initial'].items()};assert 4 not in initial;initial[4]=1;assert 5 not in initial;initial[5]=1
work={int(k):v for k,v in s['work'].items()};history={int(k):v for k,v in s['history'].items()};marks={int(k):v for k,v in s['marks'].items()};assert 4 not in work and 4 not in history and 4 not in marks
T={k:(str(work.get(k,initial.get(k,0))),history.get(k,'E'),marks.get(k,0))for k in set(work)|set(initial)|set(history)|set(marks)};head=s['head'];control=s['control']
def code(seq):
 a=tail
 for sym in reversed(seq):a=(digits[sym]+a)/B
 return a
def phys(T,h,c):return(centres[c]+kap*code([T.get(k,blank)for k in range(h-1,-40,-1)]),Q(3,8)+kap*code([T.get(k,blank)for k in range(h,40)]))
a=phys(T,head,control);tr=V['transition'](M,control,list(T.get(head,blank)));T[head]=tuple(tr['symbol']);b=phys(T,head+tr['direction'],tr['control']);obstacles=[tuple(map(Q,r['source_representative']))for r in old['five_disjoint_cylinders']]+[tuple(map(Q,r['target_representative']))for r in old['five_disjoint_cylinders']]
def d2(a,b,c):
 v=[b[i]-a[i]for i in range(2)];w=[c[i]-a[i]for i in range(2)];den=sum(x*x for x in v);t=max(Q(0),min(Q(1),sum(x*y for x,y in zip(v,w))/den))if den else Q(0);return sum((a[i]+t*v[i]-c[i])**2 for i in range(2))
for k in range(1,1001):
 mid=(Q(k,13),Q(k+7,11));clear=min(d2(x,y,z)for x,y in[(a,mid),(mid,b)]for z in obstacles)
 if clear>0:break
assert clear>0
r=min(Q(1),clear)/(1000*B);assert(80*B*r)**2<clear
L=1
while 2*kap*Q(1,B**L)>=r:L+=1
extra=sorted(set(range(head-L,head+L))-set(initial));conditions=initial|{k:0 for k in extra};mass=Q(old['five_disjoint_cylinders'][fibre]['unconditional_mass'])*Q(4,9)**2*Q(5,9)**len(extra)
assert all(int(row['initial_conditions'].get('4',row['initial_conditions'].get(4)))==0 for row in six['six_cylinders'])
prior=json.load(open('campaign-code/theory399/integral-history/history-original-event-route-extension-v1.json'));assert prior['literal_initial_conditions']['5']==0;oldmass=Q(prior['disjoint_union_covered_mass']);assert oldmass<oldmass+mass<Q(20,81)
# Contravariant affine preimage: common initial cylinder pulls back via exact literal branch; output-only/control-only loses the distinguishing bit.
out={'schema':'Theory400OriginalEventCylinderRouteExtension-v1','original_event_mass':'20/81','changed_unread_initial_bits':[[4,1],[5,1]],'original_five_fibre':fibre,'literal_initial_conditions':conditions,'native_rule':tr,'source_center':list(map(str,a)),'target_center':list(map(str,b)),'polygonal_route':[list(map(str,p))for p in[a,mid,b]],'clearance_squared':str(clear),'tube_radius':str(r),'required_prefix_depth':L,'odd_digit_tail_radius':str(2*kap*Q(1,B**L)),'new_positive_mass':str(mass),'prior_covered_mass':str(oldmass),'disjoint_union_covered_mass':str(oldmass+mass),'remaining_positive_mass':str(Q(20,81)-oldmass-mass),'disjointness':'Every inherited six cylinder fixes initial bit4=0; new cylinder fixes4=1,5=1; the Theory399extra cylinder fixes5=0. This is inside the actual positive uncovered remainder.','component_decoration':'Retain one separate component vertex for this new tube, its own ordered source/target faces and literal branch, plus the inherited six component labels. Erasing labels merges cylinders whose full conditional history differs; a plain interval endpoint collapse is not this semisimplicial map.','actual_affine_preimage':'The new fixed digit constraints apply to the initialized source tape before the true seven-rule transition. They pull back contravariantly from its affine source/target branch, retaining digit/denominator/control guards. A public whole-compiler constraint constructor and all-box coverage are not supplied.','physical_scope':'Actual local polygonal tube with positive clearance around the ten old endpoint representatives, certified full new cylinder by odd-digit bound. It is not a simultaneous fixed-force realization of all seven tubes, and avoids no untested original force/collar constraint.','automatic_promotions':0}
(D/('history-route-fibre'+str(fibre)+'-v1.json')).write_text(json.dumps(out,indent=2)+'\n');print('new cylinder in original20/81 remainder;depth',L,'mass',mass)
