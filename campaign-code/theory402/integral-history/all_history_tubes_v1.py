from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
from sage.all import QQ,vector,matrix
import json,gzip,runpy
D=Path(__file__).parent;V=runpy.run_path('campaign-code/theory384/integral-history/source376_validator_v1.py');M=json.load(open('campaign-code/theory384/integral-history/validator-m1-rule1-input-v1.json'))['machine'];*_,symbols,digits,controls=V['machine'](M);B=2*len(symbols)+1;kap=Q(1,32*len(controls));centres={c:Q(1,8)+2*i*kap for i,c in enumerate(c for c in controls if c!='S:h')}|{'S:h':Q(3,4)};blank=('0','E',0);tail=Q(digits[blank],B-1)
def code(seq):
 a=tail
 for sym in reversed(seq):a=(digits[sym]+a)/B
 return a
def phys(T,h,c):return vector(QQ,[centres[c]+kap*code([T.get(k,blank)for k in range(h-1,-40,-1)]),Q(3,8)+kap*code([T.get(k,blank)for k in range(h,40)])])
old=json.load(gzip.open('campaign-code/theory388/integral-history/five-fibre-partition-v1.json.gz','rt'));six=json.load(open('campaign-code/theory389/integral-history/cylinder-tube-realization-v1.json'));records=[]
for j,r in enumerate(six['six_cylinders']):records.append({'id':f'old389-{j}','fibre':r['fibre'],'conditions':r['initial_conditions'],'mass':r['mass']})
for path,lab in [('campaign-code/theory399/integral-history/history-original-event-route-extension-v1.json','new399')]+[(f'campaign-code/theory400/integral-history/history-route-fibre{i}-v1.json',f'new400-{i}')for i in range(5)]:
 r=json.load(open(path));records.append({'id':lab,'fibre':r['original_five_fibre'],'conditions':r['literal_initial_conditions'],'mass':r['new_positive_mass']})
ends=[]
for r in records:
 s=old['five_disjoint_cylinders'][r['fibre']]['fine_state'];initial={int(k):v for k,v in r['conditions'].items()};work={int(k):v for k,v in s['work'].items()};hist={int(k):v for k,v in s['history'].items()};marks={int(k):v for k,v in s['marks'].items()};T={k:(str(work.get(k,initial.get(k,0))),hist.get(k,'E'),marks.get(k,0))for k in set(work)|set(initial)|set(hist)|set(marks)};a=phys(T,s['head'],s['control']);tr=V['transition'](M,s['control'],list(T.get(s['head'],blank)));T[s['head']]=tuple(tr['symbol']);b=phys(T,s['head']+tr['direction'],tr['control']);ends.extend([a,b]);r['head']=s['head'];r['native_rule']=tr
assert len(set(map(tuple,ends)))==24
src=Path('campaign-code/theory401/integral-history/simultaneous_tubes_v1.py').read_text();ns={};exec(src[src.index('def distance('):src.index('paths=[]')],{'QQ':QQ,'matrix':matrix,'vector':vector},ns);distance,pointdist=ns['distance'],ns['pointdist'];paths=[]
for i in range(12):
 a,b=ends[2*i:2*i+2]
 for k in range(1,1001):
  m=vector(QQ,[QQ(k%19+1)/23,QQ(k%17+1)/29])
  if all(pointdist(x,y,z)>0 for x,y in[(a,m),(m,b)]for j,z in enumerate(ends)if j not in[2*i,2*i+1]):break
 else:raise AssertionError('midpoint')
 h=QQ(i+1)/40;paths.append([vector(QQ,[*a,0]),vector(QQ,[*a,h]),vector(QQ,[*m,h]),vector(QQ,[*b,h]),vector(QQ,[*b,0])])
checks=[]
for i,j in combinations(range(12),2):
 v=min(distance(a,b,c,d)for a,b in zip(paths[i],paths[i][1:])for c,d in zip(paths[j],paths[j][1:]));assert v>0;checks.append({'pair':[i,j],'min_squared':str(v)})
sep=min(QQ(r['min_squared'])for r in checks);radius=min(QQ(1),sep)/1000;assert 16*radius**2<sep
for r in records:
 L=1
 while 2*kap*Q(1,B**L)>=Q(str(radius))/4:L+=1
 ini={int(k):v for k,v in r['conditions'].items()};extra=set(range(r['head']-L,r['head']+L))-set(ini);r['refined_conditions']={str(k):v for k,v in sorted((ini|{k:0 for k in extra}).items())};r['refined_mass']=str(Q(r['mass'])*Q(5,9)**len(extra));r['refined_depth']=L
mass=sum(Q(r['refined_mass'])for r in records);assert 0<mass<Q(20,81)
out={'schema':'Theory402AllTwelveActualInitializedTubes-v1','all_original_sources':['sixTheory389cylinders','Theory399bit4=1bit5=0','fiveTheory400bit4=5=1'],'records':records,'paths':[[list(map(str,p))for p in ps]for ps in paths],'pairwise_clearances':checks,'all1056_segment_comparisons':True,'radius':str(radius),'refined_covered_mass':str(mass),'remaining_original_event_mass':str(Q(20,81)-mass),'source_force_probe':{'actual_source_force':'(0,x) ontheopenstrip, consumedfromTheory402analytic/contact-force-output-v1.json','curl':1,'compact_zero_drift_pressure_test':'IfcompactD3equivarianceforcesdrift0, itsstationaryforcingmustbeagradient. curl(0,x)=1excludesthissourceforceonthereceiver. Thisdoesnotexcludeanopenstripnonzerodriftsolution.','remaining':'SolveoriginalnonlinearforcedPDEwiththeactualtwelveendpoint/collarandinitialdata, orproduceacompatibledomain/timecomparison.'},'guards':['Alltwelveactualcylindersareroutedsimultaneously afterdeclaringathirdspatialcoordinate,withfurtherpositive-massrefinement.','DisjointHamiltonianlocalizationconstructsachosenfield, nottheprescribedsourceforce.','Wholeeventrouting,original2Dfield,clockandphysicalstatecomparisonremainopen.'],'automatic_promotions':0};(D/'all-history-tubes-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('DONE12tubes 1056segmentchecks,positiveoriginalmass')
